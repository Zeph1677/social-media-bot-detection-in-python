import argparse
import re
import warnings
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    matthews_corrcoef,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


RANDOM_STATE = 42


warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=UserWarning)


NUMERIC_COLUMNS = [
    "Retweet_Count",
    "Like_Count",
    "Previous_Tweet_Count",
    "Hours_Since_First_Tweet",
    "Average_Retweet_Count",
    "Average_Quote_Count",
    "Average_Like_Count",
]

CATEGORICAL_COLUMNS = [
    "Tweet_Type",
    "Tweet_Attachments",
    "Tweet_Possibly_Sensitive",
    "Tweet_Reply_Settings",
    "Tweet_Source",
    "Tweet_Has_Geo_Info",
    "Most_Common_Previous_Type",
    "Most_Common_Previous_Attachments",
    "Most_Common_Previous_Reply_Settings",
    "Most_Common_Previous_Source",
]

TEXT_COLUMN = "Tweet_Text"
TARGET_COLUMN = "User_Label"


def locate_workspace_root() -> tuple[Path, Path]:
    current = Path.cwd()
    candidate_roots = [current, current.parent]

    for root in candidate_roots:
        for candidate in [root, *root.parents]:
            matches = sorted(candidate.glob("Assignment_Training_Data*.xlsx"))
            if matches:
                return candidate, matches[0]

    for root in candidate_roots:
        matches = sorted(root.glob("**/Assignment_Training_Data*.xlsx"))
        if matches:
            best_match = next((p for p in matches if "Process check" not in p.parts), matches[0])
            return best_match.parent, best_match

    raise FileNotFoundError("No Assignment_Training_Data*.xlsx file was found.")


def clean_text(text: str) -> str:
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"@\w+", " ", text)
    text = re.sub(r"#", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\b(?:amp|rt)\b", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_text(value):
    if pd.isna(value):
        return np.nan
    return str(value).strip()


def normalize_binary_field(value):
    if pd.isna(value):
        return np.nan
    text = str(value).strip().lower()
    if text in {"1", "true", "yes", "y", "t", "sensitive", "geoinfo", "geo", "available"}:
        return "Yes"
    if text in {"0", "false", "no", "n", "f", "not sensitive", "unavailable"}:
        return "No"
    return str(value).strip()


def prepare_dataset(data_path: Path) -> tuple[pd.DataFrame, pd.Series]:
    df = pd.read_excel(data_path).copy(deep=True)
    df.columns = df.columns.astype(str).str.strip()
    df = df.loc[:, ~df.columns.str.contains(r"^Unnamed", case=False, regex=True)].copy()

    for col in [TEXT_COLUMN, TARGET_COLUMN] + CATEGORICAL_COLUMNS:
        if col in df.columns:
            df[col] = df[col].map(normalize_text)

    for col in ["Tweet_Possibly_Sensitive", "Tweet_Has_Geo_Info"]:
        if col in df.columns:
            df[col] = df[col].apply(normalize_binary_field)

    for col in NUMERIC_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if TARGET_COLUMN not in df.columns:
        raise KeyError(f"Missing required target column: {TARGET_COLUMN}")

    df = df[df[TARGET_COLUMN].isin(["Human", "Bot"])].copy()
    if df.empty:
        raise ValueError("No valid rows remain after filtering User_Label to Human/Bot.")

    if TEXT_COLUMN not in df.columns:
        raise KeyError(f"Missing required text column: {TEXT_COLUMN}")

    available_numeric = [col for col in NUMERIC_COLUMNS if col in df.columns]
    available_categorical = [col for col in CATEGORICAL_COLUMNS if col in df.columns]

    feature_columns = [TEXT_COLUMN] + available_numeric + available_categorical
    X = df[feature_columns].copy()
    y = df[TARGET_COLUMN].map({"Human": 0, "Bot": 1}).astype(int)

    return X, y


def build_pipeline(text_col: str, numeric_cols: list[str], categorical_cols: list[str]) -> Pipeline:
    text_transformer = Pipeline(
        steps=[
            (
                "tfidf",
                TfidfVectorizer(
                    preprocessor=clean_text,
                    stop_words="english",
                    max_features=8000,
                    ngram_range=(1, 2),
                    min_df=2,
                    sublinear_tf=True,
                ),
            ),
        ]
    )

    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler(with_mean=False)),
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocess = ColumnTransformer(
        transformers=[
            ("text", text_transformer, text_col),
            ("numeric", numeric_transformer, numeric_cols),
            ("categorical", categorical_transformer, categorical_cols),
        ],
        remainder="drop",
        sparse_threshold=0.3,
    )

    classifier = MLPClassifier(
        hidden_layer_sizes=(256, 128),
        activation="relu",
        solver="adam",
        alpha=1e-4,
        batch_size=64,
        learning_rate_init=1e-3,
        max_iter=40,
        early_stopping=True,
        validation_fraction=0.1,
        n_iter_no_change=5,
        random_state=RANDOM_STATE,
    )

    return Pipeline(steps=[("preprocess", preprocess), ("clf", classifier)])


def run_training(data_path: Path, workspace_root: Path) -> None:
    X, y = prepare_dataset(data_path)

    numeric_cols = [c for c in NUMERIC_COLUMNS if c in X.columns]
    categorical_cols = [c for c in CATEGORICAL_COLUMNS if c in X.columns]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    pipeline = build_pipeline(TEXT_COLUMN, numeric_cols, categorical_cols)
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    y_score = pipeline.predict_proba(X_test)[:, 1]

    metrics = {
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(y_test, y_pred, zero_division=0),
        "Recall": recall_score(y_test, y_pred, zero_division=0),
        "F1-score": f1_score(y_test, y_pred, zero_division=0),
        "ROC-AUC": roc_auc_score(y_test, y_score),
        "PR-AUC": average_precision_score(y_test, y_score),
        "Balanced Accuracy": balanced_accuracy_score(y_test, y_pred),
        "MCC": matthews_corrcoef(y_test, y_pred),
    }

    print("Neural network test metrics:")
    for key, value in metrics.items():
        print(f"- {key}: {value:.4f}")

    print("\nClassification report:")
    print(classification_report(y_test, y_pred, target_names=["Human", "Bot"], zero_division=0))

    artifact_dir = workspace_root / "Code" / "artifacts"
    report_dir = workspace_root / "Code" / "report_outputs"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    model_path = artifact_dir / "neural_network_bot_classifier.joblib"
    metrics_path = report_dir / "neural_network_test_metrics.csv"
    cm_path = report_dir / "neural_network_confusion_matrix.csv"

    joblib.dump(pipeline, model_path)

    pd.DataFrame([metrics], index=["MLP Neural Network"]).round(4).to_csv(metrics_path)

    cm = confusion_matrix(y_test, y_pred)
    pd.DataFrame(
        cm,
        index=["Actual Human", "Actual Bot"],
        columns=["Predicted Human", "Predicted Bot"],
    ).to_csv(cm_path)

    print(f"Saved model to: {model_path}")
    print(f"Saved test metrics to: {metrics_path}")
    print(f"Saved confusion matrix to: {cm_path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Standalone neural network bot/human classifier")
    parser.add_argument(
        "--data",
        type=str,
        default="",
        help="Optional absolute or relative path to Assignment_Training_Data*.xlsx",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.data:
        data_path = Path(args.data).resolve()
        if not data_path.exists():
            raise FileNotFoundError(f"Provided data path does not exist: {data_path}")
        workspace_root = Path.cwd()
    else:
        workspace_root, data_path = locate_workspace_root()

    print(f"Workspace root: {workspace_root}")
    print(f"Data file: {data_path}")

    run_training(data_path, workspace_root)


if __name__ == "__main__":
    main()

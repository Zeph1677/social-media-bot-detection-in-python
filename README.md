# Social Media Bot Detection in Python

Machine learning project for classifying social media accounts as Human or Bot using tweet text, metadata, and behavioural-history features.

## Project Contents

| Path | Purpose |
| --- | --- |
| `Code/49109706.ipynb` | Main exploratory analysis, feature engineering, model comparison, and evaluation workflow. |
| `Code/neural_network_bot_classifier.py` | Standalone MLP classifier script. |
| `Code/figures/` | Generated exploratory and evaluation figures. |
| `Code/report_outputs/` | Model metrics and analysis tables used by the report. |
| `Code/artifacts/` | Retained generated model artefacts. |
| `Paper/49109706.tex` | LaTeX source for the written report. |
| `Assignment_Training_Data(1).xlsx` | Private project training data. |
| `BISM3206 Description.pdf` and `BISM3206 Rubric V1(1).pdf` | Private course and assessment reference material. |
| `Process check/` | Retained private process-check material. |

## Methods

The project combines text preprocessing, TF-IDF vectorisation, feature engineering, logistic regression, XGBoost, a soft-voting ensemble, and a neural-network comparison.

## Requirements

The Python workflow uses Python 3 with `numpy`, `pandas`, `scikit-learn`, and `joblib`. The notebook additionally requires its listed plotting and modelling dependencies. The report source requires a LaTeX distribution with the packages declared in `Paper/49109706.tex`.

## Run the Standalone Classifier

From the repository root, run:

```bash
python Code/neural_network_bot_classifier.py --data "Assignment_Training_Data(1).xlsx"
```

The script writes its model and evaluation outputs under `Code/artifacts/` and `Code/report_outputs/`.

## Access and Attribution

This repository remains private because it includes course materials, assessment references, training data, generated artefacts, and student-identifying content. Do not redistribute its contents without the relevant permission.

## Source History

The committed source history is retained without squashing in the `archive-source/BISM3206-A1/` branches.

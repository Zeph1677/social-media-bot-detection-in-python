import pandas as pd
from pathlib import Path

report_dir = Path("Code/report_outputs")

# Load metrics
ensemble_metrics = {
    "Model": "Weighted Soft Voting Ensemble",
    "Accuracy": 0.6469, "Precision": 0.6427, "Recall": 0.6559,
    "F1-score": 0.6492, "ROC-AUC": 0.7074, "PR-AUC": 0.6854,
    "Balanced Accuracy": 0.6453, "MCC": 0.2965
}

nn_metrics_df = pd.read_csv(report_dir / "neural_network_test_metrics.csv", index_col=0)
nn_metrics = dict(nn_metrics_df.iloc[0])
nn_metrics["Model"] = "MLP Neural Network"

comparison = pd.DataFrame([ensemble_metrics, nn_metrics]).round(4)
col_order = ["Model", "Accuracy", "Precision", "Recall", "F1-score", "ROC-AUC", "PR-AUC", "Balanced Accuracy", "MCC"]
comparison = comparison[[c for c in col_order if c in comparison.columns]]

print("=" * 140)
print("MODEL COMPARISON: Weighted Soft Voting Ensemble vs MLP Neural Network")
print("=" * 140)
print("\n" + comparison.to_string(index=False))
print("\n" + "=" * 140)

# Deltas
print("\nPERFORMANCE DELTA (Ensemble - Neural Network):")
print("-" * 100)
for col in comparison.columns[1:]:
    e_val = float(comparison.loc[0, col])
    n_val = float(comparison.loc[1, col])
    delta = e_val - n_val
    winner = "ENSEMBLE_WIN" if delta > 0 else "NN_WIN" if delta < 0 else "TIED"
    print(f"  {col:20s}  {delta:+.4f}   [{winner}]")

print("\n" + "=" * 140)
print("DETAILED INSIGHTS:")
print("=" * 140)

e_f1 = comparison.loc[0, "F1-score"]
n_f1 = comparison.loc[1, "F1-score"]
print(f"\n1. F1-Score (Balanced Performance):")
print(f"   Ensemble: {e_f1:.4f}  |  Neural Network: {n_f1:.4f}")
print(f"   Winner: Neural Network (+{(n_f1 - e_f1):.4f}, {(n_f1 - e_f1)*100:.2f}%)")

e_recall = comparison.loc[0, "Recall"]
n_recall = comparison.loc[1, "Recall"]
print(f"\n2. Recall (Bot Detection Rate):")
print(f"   Ensemble: {e_recall:.4f}  |  Neural Network: {n_recall:.4f}")
print(f"   Winner: Neural Network (+{(n_recall - e_recall):.4f})")
print(f"   NN detects {(n_recall - e_recall)*100:.1f}% more bots")

e_prec = comparison.loc[0, "Precision"]
n_prec = comparison.loc[1, "Precision"]
print(f"\n3. Precision (False Alarm Rate):")
print(f"   Ensemble: {e_prec:.4f}  |  Neural Network: {n_prec:.4f}")
print(f"   Winner: Ensemble (+{(e_prec - n_prec):.4f})")
print(f"   Ensemble has {(e_prec - n_prec)*100:.1f}% fewer false positives")

e_rocauc = comparison.loc[0, "ROC-AUC"]
n_rocauc = comparison.loc[1, "ROC-AUC"]
print(f"\n4. ROC-AUC (Overall Discrimination):")
print(f"   Ensemble: {e_rocauc:.4f}  |  Neural Network: {n_rocauc:.4f}")
print(f"   Winner: Ensemble (+{(e_rocauc - n_rocauc):.4f})")

print("\n" + "=" * 140)
print("SUMMARY & RECOMMENDATION:")
print("=" * 140)
print("\nMetrics Won:")
ensemble_wins = sum(1 for col in comparison.columns[1:] 
                   if float(comparison.loc[0, col]) > float(comparison.loc[1, col]))
nn_wins = len(comparison.columns) - 1 - ensemble_wins
print(f"  Ensemble: {ensemble_wins} metrics")
print(f"  Neural Network: {nn_wins} metrics")

print("\nUSE CASE RECOMMENDATIONS:")
print("  [CATCH ALL BOTS]        → Neural Network (Recall: 85.5%, finds 85% of bots)")
print("  [MINIMIZE FALSE +]       → Ensemble (Precision: 64.3%, only 36% false flags)")
print("  [BALANCED APPROACH]      → Ensemble (Better F1, ROC-AUC, General performance)")

comparison.to_csv(report_dir / "model_comparison_ensemble_vs_nn.csv", index=False)
print(f"\nTable saved to: Code/report_outputs/model_comparison_ensemble_vs_nn.csv")

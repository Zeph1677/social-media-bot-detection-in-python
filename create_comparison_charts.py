import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

report_dir = Path("Code/report_outputs")
figure_dir = Path("Code/figures")

# Data
comparison_df = pd.read_csv(report_dir / "model_comparison_ensemble_vs_nn.csv")

# Metrics for visualization
metrics = ["Accuracy", "Precision", "Recall", "F1-score", "ROC-AUC", "PR-AUC", "Balanced Accuracy", "MCC"]
ensemble_vals = comparison_df.loc[comparison_df["Model"] == "Weighted Soft Voting Ensemble", metrics].values[0]
nn_vals = comparison_df.loc[comparison_df["Model"] == "MLP Neural Network", metrics].values[0]

# Create side-by-side bar chart
fig, ax = plt.subplots(figsize=(16, 8))
x = np.arange(len(metrics))
width = 0.35

bars1 = ax.bar(x - width/2, ensemble_vals, width, label="Weighted Soft Voting Ensemble", color="#55a868", alpha=0.85)
bars2 = ax.bar(x + width/2, nn_vals, width, label="MLP Neural Network", color="#c44e52", alpha=0.85)

ax.set_xlabel("Metrics", fontsize=13, fontweight="bold")
ax.set_ylabel("Score", fontsize=13, fontweight="bold")
ax.set_title("Bot/Human Classification: Ensemble vs Neural Network Comparison", fontsize=15, fontweight="bold", pad=20)
ax.set_xticks(x)
ax.set_xticklabels(metrics, rotation=45, ha="right", fontsize=11)
ax.legend(fontsize=12, loc="lower right")
ax.set_ylim([0, 1])
ax.grid(axis="y", alpha=0.3, linestyle="--")

# Add value labels on bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.02,
                f"{height:.3f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig(figure_dir / "model_comparison_ensemble_vs_nn.png", dpi=300, bbox_inches="tight")
print(f"Chart saved to: Code/figures/model_comparison_ensemble_vs_nn.png")

# Create a difference chart showing delta
fig, ax = plt.subplots(figsize=(14, 7))
deltas = ensemble_vals - nn_vals
colors = ["#55a868" if d > 0 else "#c44e52" for d in deltas]

bars = ax.barh(metrics, deltas, color=colors, alpha=0.8)
ax.axvline(x=0, color="black", linestyle="-", linewidth=1)
ax.set_xlabel("Performance Delta (Ensemble - Neural Network)", fontsize=12, fontweight="bold")
ax.set_title("Performance Advantage Analysis", fontsize=14, fontweight="bold", pad=20)
ax.grid(axis="x", alpha=0.3)

# Add value labels
for i, (bar, val) in enumerate(zip(bars, deltas)):
    label_x = val + (0.005 if val > 0 else -0.005)
    ax.text(label_x, bar.get_y() + bar.get_height()/2, f"{val:+.4f}",
            ha="left" if val > 0 else "right", va="center", fontsize=10, fontweight="bold")

# Legend for colors
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor="#55a868", alpha=0.8, label="Ensemble Advantage"),
                   Patch(facecolor="#c44e52", alpha=0.8, label="NN Advantage")]
ax.legend(handles=legend_elements, fontsize=11, loc="lower right")

plt.tight_layout()
plt.savefig(figure_dir / "model_comparison_delta_analysis.png", dpi=300, bbox_inches="tight")
print(f"Delta chart saved to: Code/figures/model_comparison_delta_analysis.png")

print("\nBoth visualization files created successfully!")

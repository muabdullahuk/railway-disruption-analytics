"""Render the published aggregates with Matplotlib 3.10.8."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
results = json.loads((root / "results.json").read_text())
plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "reference",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#b5c4ce",
    "axes.labelcolor": "#233950", "text.color": "#162d45",
    "xtick.color": "#364f63", "ytick.color": "#364f63",
    "font.size": 11, "axes.titleweight": "bold",
})
teal, blue, grey = "#00766d", "#3357ac", "#617585"
details = json.loads((root / "diagnostics.json").read_text())

fig, ax = plt.subplots(figsize=(9, 4.6))
months = sorted(details)
delta = [100*(details[m]["weather"]["average_precision"] -
              details[m]["station"]["average_precision"]) for m in months]
ax.bar(months, delta, width=.6, color=[teal if v > 0 else blue for v in delta])
ax.axhline(0, color=grey, lw=1)
ax.set(ylabel="Change in average precision (pp)", xlabel="Last month of the three-month holdout")

fig.suptitle("Does adding weather improve the ranking?", fontsize=16, fontweight="bold")
fig.tight_layout(pad=1.5)
fig.savefig(root / "figure.svg", metadata={"Date": None})

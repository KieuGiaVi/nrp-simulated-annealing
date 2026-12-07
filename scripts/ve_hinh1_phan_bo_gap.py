# Hình 1 (bản vòng 3): phân bố gap của SA, đợt chạy cùng phiên.
# Cách chạy: python scripts/ve_hinh1_phan_bo_gap.py nrp_sa_experiment/rerun_same_session/runs.csv hinh1.png
import sys, pandas as pd, numpy as np, matplotlib as mpl
mpl.use("Agg"); import matplotlib.pyplot as plt
d = pd.read_csv(sys.argv[1]); d = d[(d.method == "SA") & (d.feasible.astype(str) == "True")]
mpl.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300, "savefig.bbox": "tight"})
fig, (a, b) = plt.subplots(1, 2, figsize=(5.9, 1.95), gridspec_kw=dict(width_ratios=[4, 8]))
for ax, ins in [(a, range(1, 5)), (b, range(5, 13))]:
    data = [d[d.instance == i].gap.values for i in ins]
    ax.boxplot(data, widths=0.55, medianprops=dict(color="black", lw=1.2), boxprops=dict(lw=0.9),
               whiskerprops=dict(lw=0.9), capprops=dict(lw=0.9), flierprops=dict(marker="o", ms=3.5, mfc="white", mec="black", mew=0.8))
    rng = np.random.default_rng(0)
    for k, v in enumerate(data, start=1):
        ax.plot(k + rng.uniform(-0.12, 0.12, len(v)), v, ".", color="0.45", ms=3, zorder=0)
    ax.set_xticks(range(1, len(data) + 1)); ax.set_xticklabels([str(i) for i in ins])
    ax.set_xlabel("Instance"); ax.set_ylim(bottom=0)
    ax.grid(axis="y", lw=0.4, color="0.85")
a.set_ylabel("Gap so với BKS (%)")
b.set_ylim(0, 36)
big = d[(d.instance >= 5) & (d.gap > 36)]
for _, r in big.iterrows():
    x = r.instance - 4
    b.annotate(f"{r.gap:.1f}%".replace(".", ","), xy=(x, 35.5), xytext=(x - 0.9, 31), fontsize=7,
               arrowprops=dict(arrowstyle="->", lw=0.7))
fig.tight_layout(w_pad=1.5)
fig.savefig(sys.argv[2]); print("ok")

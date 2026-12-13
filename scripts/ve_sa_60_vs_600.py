# SA 60 s và 600 s (đợt bổ sung, Instance 6, 8, 10, 12), cùng cách lấy trung bình như Hình 2.
# Cách chạy: python scripts/ve_sa_60_vs_600.py nrp_sa_experiment/revision/traces_sa_budget.json sa_60_vs_600.png
import json, sys, numpy as np, matplotlib as mpl, warnings
mpl.use("Agg"); import matplotlib.pyplot as plt
warnings.simplefilter("ignore")
tr = json.load(open(sys.argv[1])); OUT = sys.argv[2]
BKS = {6: 1950, 8: 1300, 10: 4631, 12: 4040}
mpl.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "axes.labelsize": 8, "legend.fontsize": 7.5,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
    "savefig.dpi": 300, "savefig.bbox": "tight"})
grid = np.linspace(0, 100, 401)
def at(trace, tl):
    ts = np.array([p[0] for p in trace]) / tl * 100; cs = np.array([np.nan if p[1] is None else p[1] for p in trace], float)
    idx = np.searchsorted(ts, grid, side="right") - 1
    return np.where(idx >= 0, cs[np.clip(idx, 0, None)], np.nan)
fig, axes = plt.subplots(2, 4, figsize=(5.9, 2.45), sharex=True, gridspec_kw=dict(height_ratios=[2.0, 1]))
for j, i in enumerate([6, 8, 10, 12]):
    a, b = axes[0, j], axes[1, j]
    for tl, lab, col, ls in [(60, "SA 60 s", "#0072B2", "--"), (600, "SA 600 s", "#000000", "-")]:
        runs = np.array([at(tr[f"{i}|SA|{s}|{tl}"], tl) for s in range(5)])
        feas = ~np.isnan(runs)
        a.plot(grid, np.nanmean(np.where(feas, runs, np.nan), 0), color=col, ls=ls, lw=1.3, label=lab)
        b.plot(grid, 100 * feas.mean(0), color=col, ls=ls, lw=1.3)
    a.axhline(BKS[i], color="0.5", lw=0.7, ls=(0, (1, 2)), label="BKS")
    a.set_title(f"Instance {i}", fontsize=8.5)
    b.set_ylim(-3, 103); b.set_xlim(0, 100); b.set_xticks([0, 50, 100])
    b.set_xlabel("% thời gian cho phép")
    if j == 0:
        a.set_ylabel("Chi phí trung bình\ncủa lịch khả thi"); b.set_ylabel("Lần chạy\nkhả thi (%)")
fig.align_ylabels(axes[:, 0])
h, l = axes[0, 0].get_legend_handles_labels()
fig.tight_layout(h_pad=0.6, w_pad=0.6, rect=(0, 0, 1, 0.92))
fig.legend(h, l, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.0), handlelength=2.8)
fig.savefig(OUT); print("ok")

# Hình 2 (bản vòng 3): chi phí trung bình của lịch khả thi và tỷ lệ lần chạy khả thi theo thời gian, SA/HC/RR-HC, đợt chạy cùng phiên.
# Hàng trên lấy trung bình trên các lần chạy ĐÃ khả thi tại từng thời điểm, nên đường có thể tăng.
# Cách chạy: python scripts/ve_hinh2_hoi_tu.py nrp_sa_experiment/rerun_same_session hinh2.png
import json, sys, numpy as np, matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
D = sys.argv[1]; OUT = sys.argv[2]
tr = json.load(open(f"{D}/traces.json"))
BKS = {3: 1001, 5: 1143, 7: 1056, 9: 439}
mpl.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "axes.labelsize": 8, "legend.fontsize": 7.5,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
    "savefig.dpi": 300, "savefig.bbox": "tight"})
M = [("SA", "SA", "#000000", "-"), ("HC", "HC", "#D55E00", "--"), ("RRHC", "RR-HC", "#0072B2", ":")]
grid = np.linspace(0, 60, 481)
def at(trace):
    ts = np.array([p[0] for p in trace]); cs = np.array([np.nan if p[1] is None else p[1] for p in trace], float)
    idx = np.searchsorted(ts, grid, side="right") - 1
    v = np.where(idx >= 0, cs[np.clip(idx, 0, None)], np.nan)
    return v
fig, axes = plt.subplots(2, 4, figsize=(5.9, 2.6), sharex=True, gridspec_kw=dict(height_ratios=[2.1, 1]))
for j, i in enumerate([3, 5, 7, 9]):
    a, b = axes[0, j], axes[1, j]
    for key, lab, col, ls in M:
        runs = np.array([at(tr[f"{i}|{key}|{s}|60"]) for s in range(10)])
        feas = ~np.isnan(runs)
        share = 100 * feas.mean(0)
        with np.errstate(all="ignore"):
            import warnings; warnings.simplefilter("ignore")
            mean = np.nanmean(np.where(feas, runs, np.nan), 0)
        a.plot(grid, mean, color=col, ls=ls, lw=1.3, label=lab)
        b.plot(grid, share, color=col, ls=ls, lw=1.2)
    a.axhline(BKS[i], color="0.5", lw=0.7, ls=(0, (1, 2)))
    a.set_title(f"Instance {i}", fontsize=8.5)
    lo = BKS[i] * 0.97
    hi = np.nanpercentile(np.concatenate([np.array([at(tr[f"{i}|SA|{s}|60"]) for s in range(10)]).ravel()]), 95)
    a.set_ylim(lo, max(hi, BKS[i] * 1.6) * 1.05)
    b.set_ylim(-3, 103); b.set_xlim(0, 60); b.set_xticks([0, 20, 40, 60])
    b.set_xlabel("Thời gian (giây)")
    if j == 0:
        a.set_ylabel("Chi phí trung bình\ncủa lịch khả thi"); b.set_ylabel("Lần chạy\nkhả thi (%)")
fig.align_ylabels(axes[:, 0])
h, l = axes[0, 0].get_legend_handles_labels()
h.append(mpl.lines.Line2D([], [], color="0.5", lw=0.7, ls=(0, (1, 2)))); l.append("BKS")
fig.tight_layout(h_pad=0.6, w_pad=0.6, rect=(0, 0, 1, 0.93))
fig.legend(h, l, loc="upper center", ncol=4, frameon=False, bbox_to_anchor=(0.5, 1.0), handlelength=2.8)
fig.savefig(OUT)
print("saved", OUT)

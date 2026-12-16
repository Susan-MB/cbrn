import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/summary.csv")
for col in ["iptm_glue", "iptm_noglue", "rmsd_glue", "rmsd_noglue"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 1. Paired plot (ipTM and log-scale neosubstrate RMSD)
fig, ax = plt.subplots(1, 2, figsize=(9, 4))
for i, (g, n, t) in enumerate([
    ("iptm_glue", "iptm_noglue", "ipTM"),
    ("rmsd_glue", "rmsd_noglue", "Neosubstrate RMSD (Å)")
]):
    for _, r in df.iterrows():
        if pd.notna(r[g]) and pd.notna(r[n]):
            ax[i].plot([0, 1], [r[g], r[n]], "o-", label=r["pdb"])
    ax[i].set_xticks([0, 1])
    ax[i].set_xticklabels(["with glue", "no glue"])
    ax[i].set_title(t)
if ax[1].get_lines():
    ax[1].set_yscale("log")
    ax[1].legend(fontsize=7)
else:
    ax[1].text(0.5, 0.5, "No numeric RMSD pairs", ha="center", va="center", transform=ax[1].transAxes)
plt.tight_layout()
plt.savefig("results/paired.png", dpi=200)
plt.close(fig)

# 2. ipTM vs. neosubstrate RMSD colored by pre/post cutoff (glue & no-glue as separate points)
fig, ax = plt.subplots(figsize=(6, 4.5))
colors = {"pre_cutoff": "#1f77b4", "post_cutoff": "#d62728"}
plotted_any = False

for cutoff, grp in df.groupby("pre_post_cutoff"):
    c = colors.get(cutoff, "#555555")
    xs, ys, labels = [], [], []
    for _, r in grp.iterrows():
        for suffix, tag in [("glue", "g"), ("noglue", "ng")]:
            x, y = r[f"iptm_{suffix}"], r[f"rmsd_{suffix}"]
            if pd.notna(x) and pd.notna(y):
                xs.append(x)
                ys.append(y)
                labels.append((x, y, f"{r['pdb']}({tag})"))
    if xs:
        plotted_any = True
        ax.scatter(xs, ys, label=cutoff, color=c, alpha=0.85)
        for x, y, txt in labels:
            ax.annotate(txt, (x, y), fontsize=7, xytext=(3, 2), textcoords="offset points")

if plotted_any:
    ax.set_yscale("log")
    ax.legend(fontsize=8)
else:
    ax.text(0.5, 0.5, "Add ipTM values to results/summary.csv\nto plot ipTM vs. RMSD", ha="center", va="center", transform=ax.transAxes)

ax.set_xlabel("ipTM")
ax.set_ylabel("Neosubstrate RMSD (Å, log scale)")
ax.set_title("ipTM vs. Neosubstrate RMSD by Training Cutoff")
plt.tight_layout()
plt.savefig("results/iptm_vs_rmsd.png", dpi=200)
plt.close(fig)
print("Saved results/paired.png and results/iptm_vs_rmsd.png")

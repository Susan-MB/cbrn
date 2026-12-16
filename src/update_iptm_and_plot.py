import json
import re
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

RES = Path("/run/media/susan/UBUNTU 26_0/crbn-cofolding-benchmark/results")
SUMMARY_PATH = Path("results/summary.csv")

df = pd.read_csv(SUMMARY_PATH)
for col in ["iptm_glue", "iptm_noglue", "rmsd_glue", "rmsd_noglue"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

def find_iptm(pdb: str, cond: str):
    lc = pdb.lower()
    matches = list(RES.glob(f"boltz_{lc}_*/{cond}/**/*.json"))
    for p in matches:
        try:
            data = json.loads(p.read_text(encoding="utf-8", errors="ignore"))
        except Exception:
            continue
        if isinstance(data, dict):
            for k, v in data.items():
                if "iptm" in k.lower() and isinstance(v, (int, float)):
                    return float(v)
        # Fallback regex for nested or non-standard JSON
        m = re.search(r'"[^"]*iptm[^"]*"\s*:\s*([0-9]*\.?[0-9]+)', json.dumps(data), re.I)
        if m:
            return float(m.group(1))
    return None

for idx, row in df.iterrows():
    pdb = str(row["pdb"]).strip()
    g_val = find_iptm(pdb, "with_glue")
    ng_val = find_iptm(pdb, "no_glue")
    if g_val is not None:
        df.loc[idx, "iptm_glue"] = g_val
    if ng_val is not None:
        df.loc[idx, "iptm_noglue"] = ng_val

df.to_csv(SUMMARY_PATH, index=False)
print(df.to_string(index=False))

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
    if ax[i].get_lines():
        if i == 1:
            ax[i].set_yscale("log")
        ax[i].legend(fontsize=7)
    else:
        ax[i].text(0.5, 0.5, f"No {t} pairs found", ha="center", va="center", transform=ax[i].transAxes)
plt.tight_layout()
plt.savefig("results/paired.png", dpi=200)
plt.close(fig)

# 2. ipTM vs. neosubstrate RMSD colored by pre/post cutoff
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
    ax.text(0.5, 0.5, "No ipTM + RMSD pairs found", ha="center", va="center", transform=ax.transAxes)

ax.set_xlabel("ipTM")
ax.set_ylabel("Neosubstrate RMSD (Å, log scale)")
ax.set_title("ipTM vs. Neosubstrate RMSD by Training Cutoff")
plt.tight_layout()
plt.savefig("results/iptm_vs_rmsd.png", dpi=200)
plt.close(fig)
print("Updated results/summary.csv and regenerated plots.")

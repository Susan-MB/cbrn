import sys
import numpy as np
from Bio.PDB import MMCIFParser, Superimposer, NeighborSearch
from Bio.Align import PairwiseAligner
from Bio.SeqUtils import seq1

ref_path, pred_path, rc, rn, pc, pn, lig = sys.argv[1:8]
load = lambda p: MMCIFParser(QUIET=True).get_structure("x", p)[0]
ref, prd = load(ref_path), load(pred_path)

def residues(chain):
    return [r for r in chain if r.id[0] == " " and "CA" in r]

def pair(ref_res, prd_res):
    s1 = "".join(seq1(r.get_resname()) for r in ref_res)
    s2 = "".join(seq1(r.get_resname()) for r in prd_res)
    al = PairwiseAligner()
    al.mode = "global"
    al.match_score, al.mismatch_score = 2, -1
    al.open_gap_score, al.extend_gap_score = -5, -0.5
    a = al.align(s1, s2)[0]
    return [
        (ref_res[i + k], prd_res[j + k])
        for (i, i2), (j, _) in zip(*a.aligned)
        for k in range(i2 - i)
    ]

crbn_pairs = pair(residues(ref[rc]), residues(prd[pc]))
ns_pairs = pair(residues(ref[rn]), residues(prd[pn]))

lig_atoms = [a for r in ref[rc] if r.get_resname().strip() == lig for a in r]
ns_search = NeighborSearch(list(ref[rc].get_atoms()))
pocket = {
    a.get_parent().get_full_id()
    for la in lig_atoms
    for a in ns_search.search(la.coord, 10.0)
}
fit = [(r, p) for r, p in crbn_pairs if r.get_full_id() in pocket]

sup = Superimposer()
sup.set_atoms([r["CA"] for r, _ in fit], [p["CA"] for _, p in fit])
sup.apply(list(prd.get_atoms()))
print(f"pocket fit: {len(fit)} CA, RMSD {sup.rms:.2f} A")

d = np.array([r["CA"].coord - p["CA"].coord for r, p in ns_pairs])
print(
    f"neosubstrate CA RMSD after pocket fit (no refit): "
    f"{np.sqrt((d**2).sum(1).mean()):.2f} A over {len(ns_pairs)} residues"
)

pl = [
    a.coord
    for ch in prd
    for r in ch
    if r.id[0] != " " and r.get_resname().strip() not in ("HOH",)
    for a in r
]
if lig_atoms and pl:
    print(
        f"ligand centroid distance: "
        f"{np.linalg.norm(np.mean([a.coord for a in lig_atoms], 0) - np.mean(pl, 0)):.2f} A"
    )

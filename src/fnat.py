# src/fnat.py   usage: python src/fnat.py REF.cif PRED.cif REF_CRBN REF_NS PRED_CRBN PRED_NS
import sys
from Bio.PDB import MMCIFParser, NeighborSearch
from Bio.Align import PairwiseAligner
from Bio.SeqUtils import seq1

ref_path, pred_path, rc, rn, pc, pn = sys.argv[1:7]
load = lambda p: MMCIFParser(QUIET=True).get_structure("x", p)[0]
ref, prd = load(ref_path), load(pred_path)

def residues(chain):
    return [r for r in chain if r.id[0] == " " and "CA" in r]

def mapping(ref_res, prd_res):
    """dict: reference residue id -> predicted residue id, from a sequence alignment"""
    s1 = "".join(seq1(r.get_resname()) for r in ref_res)
    s2 = "".join(seq1(r.get_resname()) for r in prd_res)
    al = PairwiseAligner(); al.mode = "global"
    al.match_score, al.mismatch_score = 2, -1
    al.open_gap_score, al.extend_gap_score = -5, -0.5
    a = al.align(s1, s2)[0]
    return {ref_res[i + k].id: prd_res[j + k].id
            for (i, i2), (j, _) in zip(*a.aligned) for k in range(i2 - i)}

def contacts(model, c, n, cutoff=4.5):
    """set of (CRBN residue id, neosubstrate residue id) pairs within cutoff (heavy atoms)"""
    crbn_atoms = [a for r in model[c] if r.id[0] == " " for a in r]
    srch = NeighborSearch(crbn_atoms)
    return {(b.get_parent().id, a.get_parent().id)
            for r in model[n] if r.id[0] == " " for a in r
            for b in srch.search(a.coord, cutoff)}

mc = mapping(residues(ref[rc]), residues(prd[pc]))
mn = mapping(residues(ref[rn]), residues(prd[pn]))

native = contacts(ref, rc, rn)
native_mapped = {(mc[a], mn[b]) for a, b in native if a in mc and b in mn}
pred = contacts(prd, pc, pn)

hit = native_mapped & pred
print(f"native contacts (mappable): {len(native_mapped)} of {len(native)}")
print(f"predicted contacts:         {len(pred)}")
print(f"fnat (native recovered):    {len(hit) / max(len(native_mapped), 1):.2f}")
print(f"fraction non-native:        {1 - len(hit) / max(len(pred), 1):.2f}")

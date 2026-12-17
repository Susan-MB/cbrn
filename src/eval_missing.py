import argparse
from pathlib import Path
from Bio.PDB import MMCIFParser, Superimposer
from Bio.PDB.SASA import ShrakeRupley
import numpy as np


def poly_ca(chain):
    return [
        r["CA"]
        for r in chain
        if r.id[0] == " " and "CA" in r
    ]


def ca_rmsd_aligned(fixed_atoms, moving_atoms):
    n = min(len(fixed_atoms), len(moving_atoms))
    if n < 3:
        return float("nan"), None
    sup = Superimposer()
    sup.set_atoms(fixed_atoms[:n], moving_atoms[:n])
    return float(sup.rms), sup


def heavy_atoms_by_res(chain):
    out = {}
    for r in chain:
        if r.id[0] != " ":
            continue
        atoms = [
            a
            for a in r.get_unpacked_list()
            if a.element.strip().upper() not in ("H", "D", "")
        ]
        if atoms:
            out[r.id[1]] = atoms
    return out


def contact_pairs(chain_a, chain_b, cutoff=4.5):
    res_a = heavy_atoms_by_res(chain_a)
    res_b = heavy_atoms_by_res(chain_b)
    pairs = set()
    for i, aa in res_a.items():
        ca = np.array([a.get_coord() for a in aa])
        for j, ab in res_b.items():
            cb = np.array([b.get_coord() for b in ab])
            if np.min(np.linalg.norm(ca[:, None, :] - cb[None, :, :], axis=-1)) <= cutoff:
                pairs.add((i, j))
    return pairs


def ligand_centroid(model, exclude_chains):
    lig_coords = []
    for ch in model:
        if ch.id in exclude_chains:
            continue
        for r in ch:
            if r.id[0] not in (" ", "W"):
                for a in r.get_unpacked_list():
                    if a.element.strip().upper() not in ("H", "D", ""):
                        lig_coords.append(a.get_coord())
    return np.mean(lig_coords, axis=0) if lig_coords else None


def compute_bsa(cif_path, ch_a, ch_b):
    parser = MMCIFParser(QUIET=True)
    sr = ShrakeRupley()

    def sasa_for(keep):
        st = parser.get_structure("bsa", cif_path)
        m = st[0]
        for c in list(m):
            if c.id not in keep:
                m.detach_child(c.id)
        sr.compute(m, level="M")
        return float(m.sasa)

    sa = sasa_for({ch_a})
    sb = sasa_for({ch_b})
    sab = sasa_for({ch_a, ch_b})
    return sa + sb - sab


def evaluate_pair(label, ref_cif, pred_cif, rc, rn, pc, pn, pocket_rad=10.0, cutoff=4.5):
    parser = MMCIFParser(QUIET=True)
    ref_m = parser.get_structure("ref", ref_cif)[0]
    prd_m = parser.get_structure("prd", pred_cif)[0]

    r_crbn, r_sub = ref_m[rc], ref_m[rn]
    p_crbn, p_sub = prd_m[pc], prd_m[pn]

    # 1. Pocket-anchored fit (CRBN CA within pocket_rad of reference ligand centroid)
    lig_ref = ligand_centroid(ref_m, {rc, rn})
    lig_prd = ligand_centroid(prd_m, {pc, pn})
    lig_dist = float(np.linalg.norm(lig_ref - lig_prd)) if (lig_ref is not None and lig_prd is not None) else float("nan")

    r_ca_all = poly_ca(r_crbn)
    p_ca_all = poly_ca(p_crbn)
    if lig_ref is not None:
        pocket_idx = [
            i for i, a in enumerate(r_ca_all)
            if np.linalg.norm(a.get_coord() - lig_ref) <= pocket_rad
        ]
    else:
        pocket_idx = list(range(len(r_ca_all)))

    n_pocket = min(len(pocket_idx), len(p_ca_all))
    pocket_rms, pocket_sup = float("nan"), None
    if n_pocket >= 3:
        pocket_sup = Superimposer()
        pocket_sup.set_atoms(
            [r_ca_all[i] for i in pocket_idx[:n_pocket]],
            [p_ca_all[i] for i in pocket_idx[:n_pocket]],
        )
        pocket_rms = float(pocket_sup.rms)

    # Unfitted neosubstrate CA RMSD after pocket superposition
    r_sub_ca = poly_ca(r_sub)
    p_sub_ca = poly_ca(p_sub)
    n_sub = min(len(r_sub_ca), len(p_sub_ca))
    sub_rms = float("nan")
    if pocket_sup is not None and n_sub >= 3:
        # Apply pocket transform to predicted neosubstrate CA atoms
        rot, tran = pocket_sup.rotran
        p_coords = np.array([a.get_coord() for a in p_sub_ca[:n_sub]])
        r_coords = np.array([a.get_coord() for a in r_sub_ca[:n_sub]])
        transformed = p_coords @ rot + tran
        sub_rms = float(np.sqrt(np.mean(np.sum((transformed - r_coords) ** 2, axis=1))))

    # 2. Whole-complex & per-chain CA RMSD
    complex_rms, _ = ca_rmsd_aligned(r_ca_all + r_sub_ca, p_ca_all + p_sub_ca)
    chain_a_rms, _ = ca_rmsd_aligned(r_ca_all, p_ca_all)
    chain_b_rms, _ = ca_rmsd_aligned(r_sub_ca, p_sub_ca)

    # 3. Contacts, fnat, frac_nonnative, and BSA
    nat_pairs = contact_pairs(r_crbn, r_sub, cutoff=cutoff)
    prd_pairs = contact_pairs(p_crbn, p_sub, cutoff=cutoff)
    n_nat = len(nat_pairs)
    n_prd = len(prd_pairs)
    matched = len(nat_pairs & prd_pairs)
    fnat = (matched / n_nat) if n_nat else float("nan")
    frac_nonnative = ((n_prd - matched) / n_prd) if n_prd else float("nan")
    bsa = compute_bsa(pred_cif, pc, pn)

    print(f"=== {label} ===")
    print(f"  Pocket ({n_pocket} CA): {pocket_rms:.2f} Å | Sub ({n_sub} CA): {sub_rms:.2f} Å | Lig dist: {lig_dist:.2f} Å")
    print(f"  Complex RMSD: {complex_rms:.3f} Å | Chain A: {chain_a_rms:.3f} Å | Chain B: {chain_b_rms:.3f} Å")
    print(f"  Contacts: nat={n_nat}, prd={n_prd}, fnat={fnat:.2f}, frac_nonnative={frac_nonnative:.2f}, BSA={bsa:.1f} Å²")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--rc", required=True)
    ap.add_argument("--rn", required=True)
    ap.add_argument("--pc", required=True)
    ap.add_argument("--pn", required=True)
    args = ap.parse_args()
    evaluate_pair(args.label, args.ref, args.pred, args.rc, args.rn, args.pc, args.pn)

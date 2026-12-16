#!/usr/bin/env python3
"""Compute sequence-aligned C-alpha RMSD between a predicted structure and reference."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from Bio.Align import PairwiseAligner
from Bio.PDB import MMCIFParser, PDBParser, Superimposer
from Bio.PDB.Polypeptide import is_aa, protein_letters_3to1


def load_structure(path: Path):
    """Load a .cif or .pdb file using Biopython."""
    suffix = path.suffix.lower()
    if suffix in {".cif", ".mmcif"}:
        parser = MMCIFParser(QUIET=True)
    elif suffix in {".pdb", ".ent"}:
        parser = PDBParser(QUIET=True)
    else:
        raise ValueError(f"Unsupported structure format: {path}")
    return parser.get_structure(path.stem, str(path))


def get_chain_ca(structure, chain_id: str, model_idx: int = 0):
    """Return (sequence_str, list_of_ca_atoms) for standard amino acids in chain_id."""
    model = list(structure.get_models())[model_idx]
    if chain_id not in model:
        return "", []
    seq_chars = []
    ca_atoms = []
    for residue in model[chain_id]:
        if not is_aa(residue, standard=True) or "CA" not in residue:
            continue
        resname = residue.get_resname().strip().upper()
        if resname in protein_letters_3to1:
            seq_chars.append(protein_letters_3to1[resname])
            ca_atoms.append(residue["CA"])
    return "".join(seq_chars), ca_atoms


def align_chain_ca(pred_seq: str, pred_ca: list, ref_seq: str, ref_ca: list):
    """Align pred_seq to ref_seq and return matched (pred_atoms, ref_atoms)."""
    if not pred_seq or not ref_seq:
        return [], []
    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.match_score = 2.0
    aligner.mismatch_score = -1.0
    aligner.open_gap_score = -5.0
    aligner.extend_gap_score = -0.5

    alignment = next(iter(aligner.align(pred_seq, ref_seq)))
    p_blocks, r_blocks = alignment.aligned

    matched_pred = []
    matched_ref = []
    for (p_start, p_end), (r_start, r_end) in zip(p_blocks, r_blocks):
        length = min(p_end - p_start, r_end - r_start)
        for offset in range(length):
            matched_pred.append(pred_ca[p_start + offset])
            matched_ref.append(ref_ca[r_start + offset])
    return matched_pred, matched_ref


def kabsch_rmsd(mobile_atoms, fixed_atoms) -> tuple[float, np.ndarray, np.ndarray]:
    """Superpose mobile_atoms onto fixed_atoms and return (rms, rot, tran)."""
    if len(mobile_atoms) < 3 or len(mobile_atoms) != len(fixed_atoms):
        raise ValueError(f"Need at least 3 matched CA atoms; got {len(mobile_atoms)}")
    sup = Superimposer()
    sup.set_atoms(fixed_atoms, mobile_atoms)
    return float(sup.rms), sup.rotran[0], sup.rotran[1]


def apply_transform(coords: np.ndarray, rot: np.ndarray, tran: np.ndarray) -> np.ndarray:
    """Apply Biopython Superimposer transform (coords @ rot + tran)."""
    return coords @ rot + tran


def main():
    parser = argparse.ArgumentParser(description="Compute sequence-aligned C-alpha RMSD.")
    parser.add_argument("--pred", required=True, type=Path, help="Predicted .cif or .pdb file")
    parser.add_argument("--ref", required=True, type=Path, help="Reference .cif or .pdb file")
    parser.add_argument("--chains", nargs="+", default=None, help="Shared chain IDs for both pred and ref")
    parser.add_argument("--pred-chains", nargs="+", default=None, help="Chain IDs in predicted structure")
    parser.add_argument("--ref-chains", nargs="+", default=None, help="Chain IDs in reference structure")
    parser.add_argument(
        "--interface-cutoff",
        type=float,
        default=8.0,
        help="Interface CA distance cutoff in Angstroms",
    )
    args = parser.parse_args()

    if args.pred_chains or args.ref_chains:
        if not (args.pred_chains and args.ref_chains) or len(args.pred_chains) != len(args.ref_chains):
            raise ValueError("Provide equal-length --pred-chains and --ref-chains.")
        pred_chains = args.pred_chains
        ref_chains = args.ref_chains
    else:
        shared = args.chains if args.chains else ["A", "B"]
        pred_chains = shared
        ref_chains = shared

    pred_struct = load_structure(args.pred)
    ref_struct = load_structure(args.ref)

    all_pred = []
    all_ref = []
    chain_slices = {}

    for p_cid, r_cid in zip(pred_chains, ref_chains):
        p_seq, p_ca = get_chain_ca(pred_struct, p_cid)
        r_seq, r_ca = get_chain_ca(ref_struct, r_cid)
        m_pred, m_ref = align_chain_ca(p_seq, p_ca, r_seq, r_ca)
        start = len(all_pred)
        all_pred.extend(m_pred)
        all_ref.extend(m_ref)
        end = len(all_pred)
        chain_slices[f"{p_cid}->{r_cid}"] = (start, end)

    complex_rmsd, rot, tran = kabsch_rmsd(all_pred, all_ref)
    pred_aligned = apply_transform(np.array([a.get_coord() for a in all_pred], dtype=float), rot, tran)
    ref_coords = np.array([a.get_coord() for a in all_ref], dtype=float)

    print(f"Predicted : {args.pred}")
    print(f"Reference : {args.ref}")
    print(f"Matched CA: {len(all_pred)} atoms")
    print(f"Complex aligned CA RMSD: {complex_rmsd:.3f} A")

    for label, (start, end) in chain_slices.items():
        if end - start < 3:
            print(f"  Chain {label}: fewer than 3 matched CA atoms (n={end - start})")
            continue
        diff = pred_aligned[start:end] - ref_coords[start:end]
        rmsd_complex = float(np.sqrt(np.mean(np.sum(diff ** 2, axis=1))))
        self_rmsd, _, _ = kabsch_rmsd(all_pred[start:end], all_ref[start:end])
        print(
            f"  Chain {label} (n={end - start}): "
            f"under-complex RMSD = {rmsd_complex:.3f} A | "
            f"self-aligned RMSD = {self_rmsd:.3f} A"
        )

    if len(pred_chains) >= 2:
        chain_of = []
        for idx, (_, (start, end)) in enumerate(chain_slices.items()):
            chain_of.extend([idx] * (end - start))

        iface_idx = []
        for i, c_i in enumerate(chain_of):
            for j, c_j in enumerate(chain_of):
                if c_i != c_j and float(np.linalg.norm(ref_coords[i] - ref_coords[j])) <= args.interface_cutoff:
                    iface_idx.append(i)
                    break

        if iface_idx:
            iface_diff = pred_aligned[iface_idx] - ref_coords[iface_idx]
            iface_rmsd = float(np.sqrt(np.mean(np.sum(iface_diff ** 2, axis=1))))
            print(
                f"Interface CA RMSD (cutoff={args.interface_cutoff:.1f} A, n={len(iface_idx)}): "
                f"{iface_rmsd:.3f} A"
            )


if __name__ == "__main__":
    main()

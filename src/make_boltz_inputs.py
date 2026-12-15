import argparse
from pathlib import Path
import gemmi


def main() -> None:
    parser = argparse.ArgumentParser(description="Create with-glue and no-glue Boltz YAMLs.")
    parser.add_argument("pdb_id", help="4-character PDB ID, e.g., 7BQU")
    parser.add_argument("--ligand-ccd", required=True, help="CCD code for the glue ligand, e.g., EF2")
    parser.add_argument("--chains", nargs="+", required=True, help="Chain IDs to include, e.g., A B")
    parser.add_argument("--out-dir", type=Path, default=Path("inputs"))
    args = parser.parse_args()

    pdb_id = args.pdb_id.strip().upper()
    cif_path = Path("data/raw") / f"{pdb_id}.cif"
    st = gemmi.read_structure(str(cif_path))
    model = st[0]

    chain_map = {c.name: c for c in model}
    proteins = []
    for cid in args.chains:
        poly = chain_map[cid].get_polymer()
        seq = gemmi.one_letter_code([res.name for res in poly])
        proteins.append((cid, seq))

    out_sub = args.out_dir / pdb_id.lower()
    out_sub.mkdir(parents=True, exist_ok=True)

    prot_lines = ["version: 1", "sequences:"]
    for cid, seq in proteins:
        prot_lines.extend([
            "  - protein:",
            f"      id: {cid}",
            f"      sequence: {seq}",
        ])

    no_glue_path = out_sub / f"{pdb_id.lower()}_no_glue.yaml"
    no_glue_path.write_text("\n".join(prot_lines) + "\n")

    with_glue_lines = prot_lines + [
        "  - ligand:",
        "      id: L",
        f"      ccd: {args.ligand_ccd.strip().upper()}",
    ]
    with_glue_path = out_sub / f"{pdb_id.lower()}_with_glue.yaml"
    with_glue_path.write_text("\n".join(with_glue_lines) + "\n")

    print(f"Wrote {with_glue_path} and {no_glue_path}")


if __name__ == "__main__":
    main()

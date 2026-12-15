import sys
import pathlib
import requests
import gemmi


def normalize_pdb_id(raw_id: str) -> str:
    cleaned = raw_id.strip().upper()
    if cleaned.startswith("PDB_") and len(cleaned) == 12:
        return cleaned[-4:]
    return cleaned


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python src/inspect_structure.py <PDB_ID>")
        sys.exit(1)

    pdb_id = normalize_pdb_id(sys.argv[1])
    raw_dir = pathlib.Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    path = raw_dir / f"{pdb_id}.cif"

    if not path.exists():
        r = requests.get(f"https://files.rcsb.org/download/{pdb_id}.cif", timeout=60)
        r.raise_for_status()
        path.write_text(r.text)

    st = gemmi.read_structure(str(path))
    st.setup_entities()
    model = st[0]

    print(f"{pdb_id}: {len(model)} chains")
    for chain in model:
        polymer = chain.get_polymer()
        seq = gemmi.one_letter_code([res.name for res in polymer])
        ligands = sorted({
            res.name
            for res in chain
            if res.het_flag == "H" and res.name != "HOH"
        })
        print(
            f"chain {chain.name}: {len(polymer)} residues resolved, "
            f"ligands {ligands}, starts {seq[:25]}"
        )

    for ent in st.entities:
        if ent.entity_type == gemmi.EntityType.Polymer:
            full = gemmi.one_letter_code(list(ent.full_sequence))
            print(
                f"entity {ent.name}: chains {list(ent.subchains)}, "
                f"full length {len(full)}"
            )


if __name__ == "__main__":
    main()

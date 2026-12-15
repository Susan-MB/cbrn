from pathlib import Path
import pandas as pd
import requests


def normalize_pdb_id(raw_id: str) -> str:
    cleaned = raw_id.strip().upper()
    if cleaned.startswith("PDB_") and len(cleaned) == 12:
        return cleaned[-4:]
    return cleaned


def main() -> None:
    ids_path = Path("data/ids.txt")
    ids = [
        normalize_pdb_id(line)
        for line in ids_path.read_text().splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]

    rows = []
    for pdb_id in ids:
        r = requests.get(f"https://data.rcsb.org/rest/v1/core/entry/{pdb_id}", timeout=30)
        r.raise_for_status()
        d = r.json()
        res = d.get("rcsb_entry_info", {}).get("resolution_combined")
        rows.append({
            "pdb_id": pdb_id,
            "title": d["struct"]["title"],
            "release_date": d["rcsb_accession_info"]["initial_release_date"][:10],
            "method": d["exptl"][0]["method"],
            "resolution": res[0] if res else None,
        })

    out_csv = Path("data/structures.csv")
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows).sort_values("release_date")
    df.to_csv(out_csv, index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()

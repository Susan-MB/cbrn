import json
import urllib.request

PDB_IDS = ["7U8F", "7LPS", "8TZX", "9Q22", "9DWV", "10DW"]
CUTOFF = "2023-06-01"

def fetch_entry(pdb_id: str) -> dict:
    url = f"https://data.rcsb.org/rest/v1/core/entry/{pdb_id.upper()}"
    with urllib.request.urlopen(url, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

for pid in PDB_IDS:
    d = fetch_entry(pid)
    title = d.get("struct", {}).get("title", "")
    rel_date = (d.get("rcsb_accession_info", {}).get("initial_release_date") or "")[:10]
    methods = d.get("exptl", [])
    method = methods[0].get("method", "N/A") if methods else "N/A"

    res = None
    refine = d.get("refine", [])
    if refine and refine[0].get("ls_d_res_high") is not None:
        res = f"{refine[0]['ls_d_res_high']} Å"
    em = d.get("em_3d_reconstruction", [])
    if res is None and em and em[0].get("resolution") is not None:
        res = f"{em[0]['resolution']} Å"

    cutoff_flag = "Before cutoff" if rel_date and rel_date <= CUTOFF else "After cutoff"
    print(f"{pid} | rel={rel_date} ({cutoff_flag}) | {method} | res={res}")
    print(f"    title: {title}")

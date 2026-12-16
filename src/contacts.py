import sys
from Bio.PDB import MMCIFParser, NeighborSearch

f, c, n = sys.argv[1:4]
m = MMCIFParser(QUIET=True).get_structure("x", f)[0]
crbn = [a for r in m[c] if r.id[0] == " " for a in r]
ns   = [a for r in m[n] if r.id[0] == " " for a in r]
srch = NeighborSearch(crbn)
pairs = {
    (a.get_parent().id[1], b.get_parent().id[1])
    for a in ns
    for b in srch.search(a.coord, 4.5)
}
print(f"{len(pairs)} residue pairs within 4.5 A")


#Complex only formed with Glue

Glue sits in the CRBN's tri-Trp pocket - exposed part + neosubstrate's G-loop (beta hairpin with a key glycine)

# AI finds it hard

It is hard to train models to model such interactions becasue there is verly limited data to train.

# co-folding model

input - sequence + ligands
predicts - 3D structure of complex

# Hypothesis

Removal of glue would cause the ipTM and RMSD to drop sharply 
If it still remains high that would just mean the model has memorised the PDB complexes

#Samples chosen

pdb_00005hxb
pdb_00005fqd
pdb_00007lps
pdb_00009q22
pdb_00007bqu
pdb_00009dwv
pdb_000010dw
pdb_00009q2d
pdb_00008tzx
pdb_00007u8f

Chose these because they include all three CRBN neosubstrate and a glue

saved it to data/ids.txt

5HXB: 6 chains
chain X: 195 residues resolved, ligands [], starts IRLPIVDKYKDMGTVVLGKLESGSI
chain Y: 1080 residues resolved, ligands [], starts SYNYVVTAQKPTAVNGCVTGHFTSA
chain Z: 380 residues resolved, ligands ['85C', 'ZN'], starts NFDTSLPTSHTYLGADMEEFHGRTL
chain B: 1075 residues resolved, ligands [], starts SYNYVVTAQKPTAVNGCVTGHFTSA
chain C: 370 residues resolved, ligands ['85C', 'ZN'], starts NFDTSLPTSHTYLGADMEEFHGRTL
chain A: 196 residues resolved, ligands [], starts PIRLPIVDKYKDMGTVVLGKLESGS
entity 1: chains ['A', 'F'], full length 199
entity 2: chains ['B', 'D'], full length 1140
entity 3: chains ['C', 'E'], full length 406

5FQD: 6 chains
chain A: 789 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain B: 381 residues resolved, ligands ['LVY', 'ZN'], starts INFDTSLPTSHTYLGADMEEFHGRT
chain C: 294 residues resolved, ligands [], starts EFIVGGKYKLVRKIGSGSFGDIYLA
chain D: 790 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain E: 367 residues resolved, ligands ['LVY', 'ZN'], starts INFDTSLPTSHTYLGADMEEFHGRT
chain F: 294 residues resolved, ligands [], starts EFIVGGKYKLVRKIGSGSFGDIYLA
entity 1: chains ['A', 'D'], full length 856
entity 2: chains ['B', 'E'], full length 426
entity 3: chains ['C', 'F'], full length 341

7LPS: 12 chains
chain A: 781 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain B: 381 residues resolved, ligands ['RN9', 'ZN'], starts INFDTSLPTSHTYLGADMEEFHGRT
chain C: 29 residues resolved, ligands ['ZN'], starts GERPFHCNQCGASFTQKGNLLRHIK
chain D: 781 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain E: 381 residues resolved, ligands ['RN9', 'ZN'], starts INFDTSLPTSHTYLGADMEEFHGRT
chain F: 28 residues resolved, ligands ['ZN'], starts ERPFHCNQCGASFTQKGNLLRHIKL
chain G: 779 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain H: 381 residues resolved, ligands ['RN9', 'ZN'], starts INFDTSLPTSHTYLGADMEEFHGRT
chain I: 29 residues resolved, ligands ['ZN'], starts GERPFHCNQCGASFTQKGNLLRHIK
chain J: 779 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain K: 381 residues resolved, ligands ['RN9', 'ZN'], starts INFDTSLPTSHTYLGADMEEFHGRT
chain L: 28 residues resolved, ligands ['ZN'], starts ERPFHCNQCGASFTQKGNLLRHIKL
entity 1: chains ['A', 'D', 'G', 'J'], full length 1140
entity 2: chains ['B', 'E', 'H', 'K'], full length 390
entity 3: chains ['C', 'F', 'I', 'L'], full length 29

9Q22: 3 chains
chain A: 796 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain B: 385 residues resolved, ligands ['A1CNP', 'ZN'], starts NIINFDTSLPTSHTYLGADMEEFHG
chain C: 28 residues resolved, ligands ['ZN'], starts GERPFHCNQCGASFTQKGNLLRHIK
entity 1: chains ['A'], full length 856
entity 2: chains ['B'], full length 426
entity 3: chains ['C'], full length 31

7BQU: 2 chains
chain A: 109 residues resolved, ligands ['EF2', 'ZN'], starts CTSLCCKQCQETEITTKNEIFSLSL
chain B: 24 residues resolved, ligands ['ZN'], starts SFVCSVCGHRFTTKGNLKVHFHRH
entity 1: chains ['A'], full length 114
entity 2: chains ['B'], full length 28

9DWV: 3 chains
chain A: 796 residues resolved, ligands [], starts SYNYVVTAQKPTAVNGCVTGHFTSA
chain B: 341 residues resolved, ligands ['A1BC8', 'ZN'], starts SLPTSHTYLEEFDDDSCQVIPVLPQ
chain C: 74 residues resolved, ligands [], starts NVLFVCKLNPVTTDEDLEIIFSRFG
entity 1: chains ['A'], full length 1140
entity 2: chains ['B'], full length 444
entity 3: chains ['C'], full length 82

10DW: 3 chains
chain A: 264 residues resolved, ligands ['ZN'], starts SQRKAQVRGLPRAKKLEKLGVFSAC
chain C: 332 residues resolved, ligands ['A1C5C', 'ZN'], starts QVIPVLPQVMMILIPGQTLPLQLFH
chain B: 775 residues resolved, ligands [], starts SYNYVVTAQKPTAVNGCVTGHFTSA
entity 1: chains ['A'], full length 331
entity 2: chains ['B'], full length 485
entity 3: chains ['C'], full length 859

9Q2D: 3 chains
chain A: 26 residues resolved, ligands ['ZN'], starts PFQCNQCGASFTQKGNLLRHIKLHS
chain B: 368 residues resolved, ligands ['85C', 'ZN'], starts FDTSLPTSHTYLGADMEEFHGRTLH
chain C: 806 residues resolved, ligands [], starts MSYNYVVTAQKPTAVNGCVTGHFTS
entity 1: chains ['A'], full length 87
entity 2: chains ['B'], full length 467
entity 3: chains ['C'], full length 836

8TZX: 6 chains
chain A: 321 residues resolved, ligands ['SO4', 'U3I', 'ZN'], starts SCQVIPVLPQVMMILIPGQTLPLQL
chain B: 797 residues resolved, ligands ['EDO', 'SO4'], starts SYNYVVTAQKPTAVNGCVTGHFTSA
chain C: 26 residues resolved, ligands ['ZN'], starts SLTTCEVCGACFETRKGLSSHARSH
chain D: 341 residues resolved, ligands ['SO4', 'U3I', 'ZN'], starts DSCQVIPVLPQVMMILIPGQTLPLQ
chain E: 797 residues resolved, ligands ['SO4'], starts SYNYVVTAQKPTAVNGCVTGHFTSA
chain F: 26 residues resolved, ligands ['ZN'], starts SLTTCEVCGACFETRKGLSSHARSH
entity 1: chains ['A', 'D'], full length 373
entity 2: chains ['B', 'E'], full length 836
entity 3: chains ['C', 'F'], full length 30

7U8F: 6 chains
chain A: 374 residues resolved, ligands ['LWK', 'ZN'], starts GRTLHDDDSCQVIPVLPQVMMILIP
chain B: 826 residues resolved, ligands ['SO4'], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain C: 28 residues resolved, ligands ['ZN'], starts SERPFHCNQCGASFTQKGNLLRHIK
chain D: 374 residues resolved, ligands ['LWK', 'SO4', 'ZN'], starts GRTLHDDDSCQVIPVLPQVMMILIP
chain E: 826 residues resolved, ligands ['EPE', 'SO4'], starts MSYNYVVTAQKPTAVNGCVTGHFTS
chain F: 28 residues resolved, ligands ['ZN'], starts SERPFHCNQCGASFTQKGNLLRHIK
entity 1: chains ['A', 'D'], full length 405
entity 2: chains ['B', 'E'], full length 836
entity 3: chains ['C', 'F'], full length 28





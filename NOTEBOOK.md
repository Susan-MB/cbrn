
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

# Running boltz on one molecule 7bqu first
#with glue

Confidence score 0.972
ptm 0.948
iptm 0.942
ligand_iptm 0.973
protein_iptm 0.923
complex_plddt 0.980
complex_iplddt 0.983

#without glue

Confidence score 0.927
ptm 0.889
iptm 0.866
ligand_iptm 0.000
protein_iptm 0.886
complex_plddt 0.943
complex_iplddt 0.945

Obviously not too low. but the model could have just placed the chains in a shifted pose such that the its still non native

#comparing the predicted structures to the actual structure using Kabsch Alignment

with glue 

Aligned chain A Cα RMSD 0.68 Å
Chain B Cα RMSD 0.55 Å

without glue

Aligned chain A Cα RMSD 0.75  Å
Chain B Cα RMSD 0.99 Å

# running boltz on the next sample 9Q2D
# ran out of ram - ran on google collab T4 GPU(15GB RAM)
# moved to ROWAN boltz-2
with glue

Confidence score 0.960
ptm 0.943
iptm 0.977

average_LDDT 0.956
affinity probability 0.928
predicted pIC50 7.017
predicted IC50 96.2nM

#without glue

Confidence score 0.901
ptm 0.921
iptm 0.768
average_LDDT 0.934

# RMSD 9Q2D
with glue

Aligned chain A Cα RMSD 1.857 Å
Chain B Cα RMSD 1.139  Å

without glue

Aligned chain A Cα RMSD 1.992  Å
Chain B Cα RMSD 1.363 Å

#generated trimmed CRBN for 5FQD

5FQD - two copies of ternary complex with ligand LVY (lenalidomide)

Copy1 - Chain A, Chain B, Chain C
Copy 2 - Chain D, Chain E, Chain F

  Chain A: 789 AA residues | non-water/ion ligands: []
  Chain B: 381 AA residues | non-water/ion ligands: ['LVY']
  Chain C: 294 AA residues | non-water/ion ligands: []
  Chain D: 790 AA residues | non-water/ion ligands: []
  Chain E: 367 AA residues | non-water/ion ligands: ['LVY']
  Chain F: 294 AA residues | non-water/ion ligands: []

Going ahead with chain B and subchain C and glue = LVY

SMILES for LVY 

Nc1cccc2c1CN(C2=O)C1CCC(=O)NC1=O



with glue

Confidence score 0.960
ptm 0.870
iptm 0.851

average_LDDT 0.906
affinity probability 0.928
predicted pIC50 6.476
predicted IC50 334.2nM

#without glue

Confidence score 0.760
iptm 0.289
average_LDDT 0.877
pTM 0.646

# RMSD 5fqd

Predicted Chain A = CRBN
Predicted Chain B = CK1α (neosubstrate) 

with glue

Complex aligned Cα RMSD 1.626 Å
Aligned chain A--->B under complex RMSD 1.635 Å
Chain B-----> C Cα RMSD 1.615  Å

without glue

Complex aligned Cα RMSD 22.988 Å
Aligned chain A--->B under complex RMSD 24.127 Å
Chain B-----> C Cα RMSD 21.421 Å

Without glue, relative orientation is off with low iPTM.
Adding LVY locks the chain and the 21-residue interface into a native geometry.

# 5HXB

  Chain X: 195 AA residues | ligands: []
  Chain Y: 1080 AA residues | ligands: []
  Chain Z: 380 AA residues | ligands: ['85C']
  Chain B: 1075 AA residues | ligands: []
  Chain C: 370 AA residues | ligands: ['85C']
  Chain A: 196 AA residues | ligands: []

it has two ternary copies in the structure. 
Copy 1: Chain Z + Chain X
Copy 2: Chain C

Using CRBN_CHAIN = Z, SUB_CHAIN = X, and GLUE = 85C

SMILES CC1=C(Cl)C=C(NC(=O)NCC2=CC3=C(C=C2)C(=O)N(C3)C4CCC(=O)NC4=O)C=C1

#with glue

Confidence score 0.902
ptm 0.937
iptm 0.904

average_LDDT 0.901
affinity probability 0.971
predicted pIC50 7.479
predicted IC50 33.2nM

#without glue

Confidence score 0.724
iptm 0.216
average_LDDT 0.850
pTM 0.678

#with glue

Complex aligned Cα RMSD 1.654 Å
Aligned chain A--->Z under complex RMSD 1.742 Å
Chain B-----> X Cα RMSD 1.466  Å
Aligned chain B---> X under complex RMSD 1.466 Å


#without glue

Complex aligned Cα RMSD 31.256 Å
Aligned chain A--->B under complex RMSD 36.975 Å
Chain B-----> X Cα RMSD 14.712 Å

#7U8F

  Chain A: 374 AA residues | ligands: ['LWK']
  Chain B: 826 AA residues | ligands: []
  Chain C: 28 AA residues | ligands: []
  Chain D: 374 AA residues | ligands: ['LWK']
  Chain E: 826 AA residues | ligands: ['EPE']
  Chain F: 28 AA residues | ligands: []

7U8f has two ternary copies 

Copy 1: Chain A + Chain C
Copy 2: Chain D + Chain F

Going ahead with CRBN_CHAIN = A, SUB_CHAIN = C and GLUE_CCD = LWk

SMILES = O=C1CC[C@H](N2Cc3cc(ccc3C2=O)C4CCN(CC4)Cc5ccccc5)C(=O)N1

with glue

Confidence score 0.935
ptm 0.933
iptm 0.978
ligand_iptm —
protein_iptm —
complex_plddt 0.924
complex_iplddt —

#without glue

Confidence score 0.890
ptm 0.916
iptm 0.931
ligand_iptm —
protein_iptm —
complex_plddt 0.880
complex_iplddt —

# RMSD 7U8F

#with glue

Aligned chain A Cα RMSD 11.153 Å
Chain B Cα RMSD 15.750 Å

# without glue

Aligned chain A Cα RMSD 11.188 Å
Chain B Cα RMSD 15.823 Å

FLAG: RMSD high despite high iptm
I'll do pocket fit binding to superimpose strictly on CRBN C-alpha atoms within 10 Å
or reference glue ligand.


#7LPS 

  Chain A: 781 AA residues | ligands: []
  Chain B: 381 AA residues | ligands: ['RN9']
  Chain C: 29 AA residues | ligands: []
  Chain D: 781 AA residues | ligands: []
  Chain E: 381 AA residues | ligands: ['RN9']
  Chain F: 28 AA residues | ligands: []
  Chain G: 779 AA residues | ligands: []
  Chain H: 381 AA residues | ligands: ['RN9']
  Chain I: 29 AA residues | ligands: []
  Chain J: 779 AA residues | ligands: []
  Chain K: 381 AA residues | ligands: ['RN9']
  Chain L: 28 AA residues | ligands: []

7LPS has four copies of the ternary complex 

Copy 1: Chain B + Chain C
Copies 2-4 : E+F+H+I and K+L

SMILES : Cc1ccc(NC(=O)CCc2cccc(NC3=CC(=O)N([C@H]4CCC(=O)NC4=O)C3=O)c2)cc1Cl

with glue

Confidence score 0.969
ptm 0.955
iptm 0.982
ligand_iptm —
protein_iptm —
complex_plddt 0.966
complex_iplddt —

#without glue

Confidence score 0.893
ptm 0.900
iptm 0.709
ligand_iptm —
protein_iptm —
complex_plddt 0.939
complex_iplddt —

#RMSD

#with glue

Aligned chain A Cα RMSD 1.246 Å
Chain B Cα RMSD 0.749 Å
without glue

Aligned chain A Cα RMSD 1.440 Å
Chain B Cα RMSD 5.261 Å

# 8TZX

  Chain A: 321 AA residues | ligands: ['U3I']
  Chain B: 797 AA residues | ligands: []
  Chain C: 26 AA residues | ligands: []
  Chain D: 341 AA residues | ligands: ['U3I']
  Chain E: 797 AA residues | ligands: []
  Chain F: 26 AA residues | ligands: []

it had two ternary copies

Copy 1: Chain A + Chain C
Copy 2: Chain D + Chain F

with glue

Confidence score 0.916
ptm 0.923
iptm 0.971
ligand_iptm —
protein_iptm —
complex_plddt 0.902
complex_iplddt —

#without glue

Confidence score 0.916
ptm 0.859
iptm 0.897
ligand_iptm —
protein_iptm —
complex_plddt 0.920
complex_iplddt —


#with glue

Aligned chain A Cα RMSD 3.607 Å
Chain B Cα RMSD 2.098 Å

#without glue

Aligned chain A Cα RMSD 3.159 Å
Chain B Cα RMSD 1.490 Å

# 9DWV

  Chain A: 796 AA residues | ligands: []
  Chain B: 341 AA residues | ligands: ['A1BC8']
  Chain C: 74 AA residues | ligands: []

9DWV is the ternary complex of CRBN–DDB1–PPIL4 RRM domain with FPFT-2216 with one copy of each chain:

Chain B + Chain C 

Going ahead with CRBN_CHAIN = B, SUB_CHAIN = C, GLUE_CCD = A1BC8

SMILES: COc1cscc1c2cn(nn2)[C@H]3CCC(=O)NC3=O


with glue

Confidence score 0.834
ptm 0.816
iptm 0.684
ligand_iptm —
protein_iptm —
complex_plddt 0.871
complex_iplddt —

#without glue

Confidence score 0.747
ptm 0.786
iptm 0.338
ligand_iptm —
protein_iptm —
complex_plddt 0.849
complex_iplddt —

#with glue

Aligned chain A Cα RMSD 19.003 Å
Chain B Cα RMSD 47.184 Å
without glue

Aligned chain A Cα RMSD 25.325 Å
Chain B Cα RMSD 53.502 Å

# 9Q22 Chains 
  Chain A: 796 AA residues | ligands: []
  Chain B: 385 AA residues | ligands: ['A1CNP']
  Chain C: 28 AA residues | ligands: []
I chose CRBN_CHAIN=B, SUB_CHAIN=C, GLUE = A1CNP

SMILES: c1ccc(cc1)CN2CCC(CC2)(c3ccc4c(c3)CN(C4=O)C5CCC(=O)NC5=O)

with glue

Confidence score 0.960
ptm 0.949
iptm 0.981
ligand_iptm —
protein_iptm —
complex_plddt 0.954
complex_iplddt —


#without glue

Confidence score 0.924
ptm 0.916
iptm 0.932
ligand_iptm —
protein_iptm —
complex_plddt 0.922
complex_iplddt —

#with glue

Aligned chain A Cα RMSD 1.172 Å
Chain B Cα RMSD 1.086 Å
without glue

Aligned chain A Cα RMSD 1.262 Å
Chain B Cα RMSD 2.115 Å

#10DW Chains
  Chain A: 264 AA residues | ligands: []
  Chain C: 332 AA residues | ligands: ['A1C5C']
  Chain B: 775 AA residues | ligands: []
I chose CRBN_CHAIN= C, SUB_CHAIN = A, GLUE = A1C5C
SMILES :  CC(C)(C)N1CCN(C1=O)c2cc3c(c(n2)Nc4cccc5c4CN(C5=O)C6CCC(=O)NC6=O)ncn3C7CCCCO7

with glue

Confidence score 0.814
ptm 0.603
iptm 0.518
ligand_iptm —
protein_iptm —
complex_plddt 0.888
complex_iplddt —

#without glue

Confidence score 0.726
ptm 0.580
iptm 0.175
ligand_iptm —
protein_iptm —
complex_plddt 0.864
complex_iplddt —

#with glue

Aligned chain A Cα RMSD 24.279 Å
Chain B Cα RMSD 26.807 Å
without glue

Aligned chain A Cα RMSD 36.560 Å
Chain B Cα RMSD 23.753 Å


SO this RMSD calculation aligned the entire protein complex at once. CRBN has two domains - Lon and Thalidomide binding domain - capable of a little bit of rotation - might be skewing superposition.

Going to try aligning just the CRBN binding poscket to see whether neosubstrate lands without refitting it.

## also release dates of all the models

5FQD 2016-02-24
5HXB 2016-06-29
7BQU 2020-08-26
7LPS 2021-06-02
7U8F 2023-03-08
8TZX 2024-07-10
9DWV 2025-08-06
9Q22 2025-10-01
9Q2D 2025-10-01
10DW 2026-08-12


7U8F

   with_glue: pocket 41 CA, 0.22 Å | neosubstrate 0.92 Å (28 res) | ligand centroid 0.67 Å
   no_glue: pocket 41 CA, 0.22 Å | neosubstrate 1.86 Å (28 res)

7LPS

   with_glue: pocket 57 CA, 0.24 Å | neosubstrate 0.61 Å (29 res) | ligand centroid 0.37 Å
   no_glue: pocket 57 CA, 0.38 Å | neosubstrate 5.89 Å (29 res)

8TZX

   with_glue: pocket 41 CA, 1.12 Å | neosubstrate 2.22 Å (26 res) | ligand centroid 1.17 Å
   no_glue: pocket 41 CA, 1.11 Å | neosubstrate 1.71 Å (26 res)

9DWV

   with_glue: pocket 44 CA, 5.85 Å | neosubstrate 73.86 Å (74 res) | ligand centroid 2.45 Å
   no_glue: pocket 44 CA, 5.77 Å | neosubstrate 88.86 Å (74 res)

9Q22

   with_glue: pocket 59 CA, 0.26 Å | neosubstrate 1.14 Å (28 res) | ligand centroid 0.24 Å
   no_glue: pocket 59 CA, 0.36 Å | neosubstrate 2.19 Å (28 res)

10DW

   with_glue: pocket 49 CA, 0.53 Å | neosubstrate 52.08 Å (264 res) | ligand centroid 5.26 Å
   no_glue: pocket 49 CA, 0.60 Å | neosubstrate 81.11 Å (263 res)


## with_glue still misses out on 9DWV and 10DW
inspecting that further with contact counts before deeming it a failure

=== 9DWV reference (B vs C) ===
15 residue pairs within 4.5 A
=== 9DWV with_glue (A vs B) ===
32 residue pairs within 4.5 A
=== 9DWV no_glue (A vs B) ===
59 residue pairs within 4.5 A
=== 10DW reference (C vs A) ===
48 residue pairs within 4.5 A
=== 10DW with_glue (A vs B) ===
30 residue pairs within 4.5 A
=== 10DW no_glue (A vs B) ===
68 residue pairs within 4.5 A

##plots to study 9DWV and10DW further

iPTM increased with glue than without. sttepest drops without glue - 7LPS, 9DWV and 10DW.
the paired structural shifht is large in 9DWV and 10DW.

# RMSD by Training cutoff

Two distinct regimes

Both the failure complexes are psot-cutoff, whereas both pre_Cutoff complelxes suceed when glue is present.

Two post cut_off complexes also land inside the accurate bottom-right cluster showing that post-cutoff status alone does not cause failure.

Also an other point -  failures are large, folded neosubstrates while successes are about 26-29 reisdues zinc-finger fragments.
## for 8TZX

RMSD for without glue is better than with glue - 
i think it could be because eachc ondition was run with a random seed and it could be a result of sampling variance.

maybe I could check that out with using multiple random seeds and then comaring mean and std. of the poclet fit neosubstrate.

It could also be because of the protein design-

it coud have enough complenentary surface to dock near natively eve without U3I present. 
I could probably just compare the residue-levvel CRBM neosubstrate contacts and interface geometry between them.

memorisation or an MSA signal 

Obvious limitations - one seed, iPTM relation not tested statistically.


#fnat and frac_nonnative

7U8F with_glue | mappable=24/24   | pred=43  | fnat=0.96 | frac_nonnative=0.47
7U8F no_glue   | mappable=24/24   | pred=48  | fnat=0.92 | frac_nonnative=0.54
7LPS with_glue | mappable=20/20   | pred=40  | fnat=1.00 | frac_nonnative=0.50
7LPS no_glue   | mappable=20/20   | pred=47  | fnat=0.75 | frac_nonnative=0.68
8TZX with_glue | mappable=22/22   | pred=32  | fnat=0.91 | frac_nonnative=0.38
8TZX no_glue   | mappable=22/22   | pred=36  | fnat=1.00 | frac_nonnative=0.39
9DWV with_glue | mappable=15/15   | pred=32  | fnat=0.00 | frac_nonnative=1.00
9DWV no_glue   | mappable=15/15   | pred=59  | fnat=0.00 | frac_nonnative=1.00
9Q22 with_glue | mappable=38/38   | pred=40  | fnat=0.92 | frac_nonnative=0.12
9Q22 no_glue   | mappable=38/38   | pred=53  | fnat=0.89 | frac_nonnative=0.36
10DW with_glue | mappable=48/48   | pred=30  | fnat=0.00 | frac_nonnative=1.00
10DW no_glue   | mappable=48/48   | pred=68  | fnat=0.00 | frac_nonnative=1.00

**all the targets have all the native residue pairs mapped cleanly
high native recovery - 7U8F, 7LPS, 8TZX 9Q22
frac_nonnative between 0.12 and 0.68 preserved real interface while adding extra nearby.

non-native even on low RMSD could be because og the side chain rotamers or extra packing contacts arounf the rim that add the non-native pairs even whent he interface is right.

On 9DWV ad 10DW both give fnat =0.0 and frac_nonnative = 1.00 in with glue and hwithout

I can conclude that both 9DWV and 10Dw are wrong interface predictions.




# How sensitive are Boltz co-folding predictions of CRBN-neosubstrate complexes to the glue?

## Summary

I modeled CRBN–neosubstrate complexes with Boltz-2, with and without the molecular glue. I compared the confidence metrics between the two conditions and then analysed whether Boltz could still predict the complexes accurately without the glue. Before deeming a prediction a failure, I examined the discrepancies in detail (RMSD, native contacts, and non-native contacts).

## Background

Molecular glue degraders (MGDs) are small molecules that bind Cereblon (CRBN) and recruit another protein (such as a zinc finger), called a neosubstrate. The neosubstrate is then ubiquitinated and degraded [6,7]. 

The CRBN substrate receptor is composed of three domains: an N-terminal LON domain, a C-terminal CULT domain, and a central helical bundle [5].

Most MGD-dependent CRBN neosubstrates carry a structural motif that CRBN recognises: a β-hairpin turn containing a glycine (the G-loop) [6,7,8].

Molecular glue complexes are hard to predict for two reasons. First, standard models usually depend on multiple sequence alignments (MSAs) to detect co-evolutionary coupling, but the synthetic, glue-induced surfaces have none  [1]. Second, high-affinity natural complexes usually have large, deeply complementary interfaces with interlocking hydrophobic cores, whereas glue-mediated interfaces are small, flat, and polar. In addition, structure prediction usually aims for one static structure per complex, so it may fail to distinguish a non-productive binding mode from a degradation-competent one.

Boltz-2 is used to model ligand-mediated complexes. On benchmarks it is reported to run faster than AlphaFold3 and to give slightly better RMSD [1,3].

This project is a small, reproducible check on CRBN glue complexes. It adds a no-ligand control and a failure-mode analysis, using SMILES as the ligand input. Larger benchmarks of AlphaFold 3 and Boltz on PROTAC and glue ternary complexes already exist [1,2]; the sets, metrics, ligand inputs and sampling differ from mine, so the results are not directly comparable.

## Hypothesis 14-12-2026

Removal of the glue would cause the ipTM to drop and the RMSD to rise sharply. If the interface still forms without the glue, that could mean the model has memorised the PDB complexes, or that it relies on an MSA signal or a generic prior. This experiment cannot tell these explanations apart.

## Questions

1. Can Boltz predict ternary complexes in a no-glue control? If it cannot, what does the failure look like?
2. Is the training cutoff date a factor?

A prediction is labeled a failure based on the following criteria:

1. Low ipTM
2. High RMSD
3. Contact analysis shows too few native contacts between CRBN and the neosubstrate
4. A high fraction of non-native contacts

These criteria were applied qualitatively, with no thresholds set in advance. In practice, the two predictions I labeled failures (9DWV and 10DW) had no native contacts recovered (fnat = 0.00) and a neosubstrate more than 50 Å from its native position after pocket fit, in both conditions.

## Data

| PDB | Release Date | Cutoff (2023-06-01) | Neosubstrate / Domain (Res) | Glue (CCD) | Chosen CRBN / Sub Chain | Ligand Input |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **5FQD** | 2016-02-24 | Pre-cutoff | Folded CK1α (294) | LVY | B / C | Nc1cccc2c1CN(C2=O)C1CCC(=O)NC1=O |
| **5HXB** | 2016-06-29 | Pre-cutoff | Folded GSPT1 (195) | 85C | Z / X | CC1=C(Cl)C=C(NC(=O)NCC2=CC3=C(C=C2)C(=O)N(C3)C4CCC(=O)NC4=O)C=C1 |
| **7BQU** | 2020-08-26 | Pre-cutoff | Zinc finger (24) | EF2 | A / B | ccd: EF2 |
| **7LPS** | 2021-06-02 | Pre-cutoff | Helios / IKZF2 ZF2 (29) | RN9 | B / C | Cc1ccc(NC(=O)CCc2cccc(NC3=CC(=O)N([C@H]4CCC(=O)NC4=O)C3=O)c2)cc1Cl |
| **7U8F** | 2023-03-08 | Pre-cutoff | IKZF2 ZF2 (28) | LWK | A / C | O=C1CC[C@H](N2Cc3cc(ccc3C2=O)C4CCN(CC4)Cc5ccccc5)C(=O)N1 |
| **8TZX** | 2024-07-10 | Post-cutoff | WIZ ZF7 (26) | U3I | A / C | CCN1CCCC[C@@H]1[C@@H](C)OC1=CC=C2C(=O)N(C3CCC(=O)NC3=O)CC2=C1 |
| **9DWV** | 2025-08-06 | Post-cutoff | PPIL4 RRM (74) | A1BC8 | B / C | COc1cscc1c2cn(nn2)[C@H]3CCC(=O)NC3=O |
| **9Q22** | 2025-10-01 | Post-cutoff | Helios ZF2 (28) | A1CNP | B / C | c1ccc(cc1)CN2CCC(CC2)(c3ccc4c(c3)CN(C4=O)C5CCC(=O)NC5=O)|
| **9Q2D** | 2025-10-01 | Post-cutoff | Zinc finger (26) | 85C | B / A | Cc1ccc(NC(=O)NCc2ccc3c(c2)CN(C2CCC(=O)NC2=O)C3=O)cc1Cl |
| **10DW** | 2026-08-12 | Post-cutoff | KAT2A (264) | A1C5C | C / A | CC(C)(C)N1CCN(C1=O)c2cc3c(c(n2)Nc4cccc5c4CN(C5=O)C6CCC(=O)NC6=O)ncn3C7CCCCO7 |

Entries were chosen as CRBN molecular-glue ternary complexes containing CRBN, a neosubstrate partner, and a small-molecule glue ligand.

For each entry, I picked the CRBN chain that carries the glue ligand and its paired neosubstrate chain. Where an entry contained several copies of the complex, I used copy 1.

The large chains of about 775–1080 residues, which correspond to DDB1 in these assemblies (for example A/D/G/J in 7LPS or B in 10DW), were left out of the co-folding inputs.

The neosubstrates are not all of the same type. 7LPS, 7U8F and 9Q22 carry the same Helios ZF2 sequence, and 9Q2D carries Ikaros ZF2, which differs from it at one position in the region I compared. 9DWV (PPIL4) is a non-zinc-finger neosubstrate [15], and 10DW (KAT2A) is reported to be recruited independently of a G-loop degron [17].

## Methods

**Hardware and software.** Boltz-2 (v2.2.1) predictions were run via Rowan. Analysis was done locally on a Lenovo ThinkPad E14 Gen 7 (AMD Ryzen 7 250 with Radeon 780M Graphics, 12 GiB RAM, CPU only).

**Boltz-2 settings.** MSA server: yes.

**Paired conditions.** Each target was run under two conditions, using identical protein sequences and chain layout (version: 1 YAML inputs):

1. with_glue: the selected CRBN chain, the paired neosubstrate chain, and the small-molecule glue ligand.
2. no_glue: the exact same CRBN and neosubstrate chains, with the glue ligand omitted.

## Evaluation metrics

- Confidence scores (ipTM)
- Pocket-anchored superposition (10 Å CRBN pocket)
- Neosubstrate Cα RMSD after pocket fit
- Ligand centroid distance
- Contact count, fnat, and fraction non-native (4.5 Å cutoff)

**Training cutoff.** The cutoff date is 2023-06-01, the Boltz-training cutuoff [1]. Targets are split into pre-cutoff (on or before 2023-06-01) and post-cutoff (after 2023-06-01).

## Results

### 1. Boltz confidence scores

### 1. Boltz confidence scores

| PDB | Condition | Confidence | pTM | ipTM |
| :--- | :--- | :---: | :---: | :---: |
| 5FQD | glue | 0.960 | 0.870 | 0.851 |
| 5FQD | no glue | 0.760 | 0.646 | 0.289 |
| 5HXB | glue | 0.902 | 0.937 | 0.904 |
| 5HXB | no glue | 0.724 | 0.678 | 0.216 |
| 7BQU | glue | 0.972 | 0.948 | 0.942 |
| 7BQU | no glue | 0.927 | 0.889 | 0.866 |
| 7LPS | glue | 0.969 | 0.955 | 0.982 |
| 7LPS | no glue | 0.893 | 0.900 | 0.709 |
| 7U8F | glue | 0.935 | 0.933 | 0.978 |
| 7U8F | no glue | 0.890 | 0.916 | 0.931 |
| 8TZX | glue | 0.916 | 0.923 | 0.971 |
| 8TZX | no glue | 0.916 | 0.859 | 0.897 |
| 9DWV | glue | 0.834 | 0.816 | 0.684 |
| 9DWV | no glue | 0.747 | 0.786 | 0.338 |
| 9Q22 | glue | 0.960 | 0.949 | 0.981 |
| 9Q22 | no glue | 0.924 | 0.916 | 0.932 |
| 9Q2D | glue | 0.926 | 0.935 | 0.930 |
| 9Q2D | no glue | 0.903 | 0.915 | 0.902 |
| 10DW | glue | 0.814 | 0.603 | 0.518 |
| 10DW | no glue | 0.726 | 0.580 | 0.175 |

The global ipTM includes the ligand chain, so it is not directly comparable between the with-glue and no-glue conditions

### 2. Pocket fit

Method: fit on the CRBN Cα atoms within 10 Å of the ligand in the reference structure, then measure the neosubstrate Cα RMSD without refitting. The ligand centroid distance is a crude measure.

| PDB | Pocket Cα | Pocket RMSD, glue / no glue (Å) | Neosubstrate RMSD, glue / no glue (Å) | Residues | Ligand centroid distance, glue (Å) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 5FQD | 48 | 0.21 / 0.30 | 5.13 / 68.81 | 294 | 0.38 |
| 5HXB | 55 | 0.42 / 0.82 | 2.66 / 81.13 | 195 | 0.18 |
| 7BQU | 41 | 0.59 / 0.64 | 0.78 / 0.99 | 24 | 0.08 |
| 7LPS | 57 | 0.24 / 0.38 | 0.61 / 5.89 | 29 | 0.37 |
| 7U8F | 41 | 0.22 / 0.22 | 0.92 / 1.86 | 28 | 0.67 |
| 8TZX | 41 | 1.12 / 1.11 | 2.22 / 1.71 | 26 | 1.17 |
| 9DWV | 44 | 5.85 / 5.77 | 73.86 / 88.86 | 74 | 2.45 |
| 9Q2D | 62 | 0.64 / 0.72 | 1.88 / 10.95 | 26 | 1.04 |
| 9Q22 | 59 | 0.26 / 0.36 | 1.14 / 2.19 | 28 | 0.24 |
| 10DW | 49 | 0.53 / 0.60 | 52.08 / 81.11 | 264 | 5.26 |

### 3. Whole-complex fit

| PDB | Condition | Complex RMSD (Å) | Chain A (Å) | Chain B (Å) |
| :--- | :--- | :---: | :---: | :---: |
| 5FQD | glue | 1.626 | 1.635 | 1.615 |
| 5FQD | no glue | 22.988 | 24.127 | 21.421 |
| 5HXB | glue | 1.654 | 1.742 | 1.466 |
| 5HXB | no glue | 31.256 | 36.975 | 14.712 |
| 7BQU | glue | 0.651 | 0.680 | 0.550 |
| 7BQU | no glue | 11.601 | 0.750 | 0.990 |
| 7LPS | glue | 17.662 | 1.246 | 0.749 |
| 7LPS | no glue | 17.679 | 1.440 | 5.261 |
| 7U8F | glue | 11.533 | 11.153 | 15.750 |
| 7U8F | no glue | 11.571 | 11.188 | 15.823 |
| 8TZX | glue | 3.516 | 3.607 | 2.098 |
| 8TZX | no glue | 3.066 | 3.159 | 1.490 |
| 9DWV | glue | 23.284 | 19.003 | 47.184 |
| 9DWV | no glue | 23.292 | 25.325 | 53.502 |
| 9Q22 | glue | 16.983 | 1.172 | 1.086 |
| 9Q22 | no glue | 16.973 | 1.262 | 2.115 |
| 9Q2D | glue | 1.200 | 1.857 | 1.139 |
| 9Q2D | no glue | 2.971 | 1.992 | 1.363 |
| 10DW | glue | 29.119 | 24.279 | 26.807 |
| 10DW | no glue | 28.970 | 36.560 | 23.753 |

### 4. Non-native contacts

Cutoff: 4.5 Å, heavy atoms. Predicted contacts are raw counts.

| PDB | Condition | Mappable native contacts | Predicted contacts | fnat | frac_nonnative |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 5FQD | with_glue | 28/28 | 41 | 0.96 | 0.34 |
| 5FQD | no_glue | 28/28 | 97 | 0.00 | 1.00 |
| 5HXB | with_glue | 27/27 | 50 | 0.93 | 0.50 |
| 5HXB | no_glue | 27/27 | 55 | 0.00 | 1.00 |
| 7BQU | with_glue | 21/21 | 25 | 1.00 | 0.16 |
| 7BQU | no_glue | 21/21 | 29 | 1.00 | 0.28 |
| 7U8F | with_glue | 24/24 | 43 | 0.96 | 0.47 |
| 7U8F | no_glue | 24/24 | 48 | 0.92 | 0.54 |
| 7LPS | with_glue | 20/20 | 40 | 1.00 | 0.50 |
| 7LPS | no_glue | 20/20 | 47 | 0.75 | 0.68 |
| 8TZX | with_glue | 22/22 | 32 | 0.91 | 0.38 |
| 8TZX | no_glue | 22/22 | 36 | 1.00 | 0.39 |
| 9Q22 | with_glue | 38/38 | 40 | 0.92 | 0.12 |
| 9Q22 | no_glue | 38/38 | 53 | 0.89 | 0.36 |
| 9Q2D | with_glue | 25/25 | 39 | 1.00 | 0.36 |
| 9Q2D | no_glue | 25/25 | 42 | 0.08 | 0.95 |
| 9DWV | with_glue | 15/15 | 32 | 0.00 | 1.00 |
| 9DWV | no_glue | 15/15 | 59 | 0.00 | 1.00 |
| 10DW | with_glue | 48/48 | 30 | 0.00 | 1.00 |
| 10DW | no_glue | 48/48 | 68 | 0.00 | 1.00 |

### 5. Combined summary

| Target | Condition | Pocket Cα RMSD (n) | Sub Cα RMSD (n) | Ligand dist | fnat | frac_nonnative | Pred contacts | ipTM (Conf) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 5FQD | with_glue | 0.21 Å (48) | 5.13 Å (294) | 0.38 Å | 0.96 | 0.34 | 41 | 0.851 (0.960) |
| 5FQD | no_glue | 0.30 Å (48) | 68.81 Å (294) | — | 0.00 | 1.00 | 97 | 0.289 (0.760) |
| 5HXB | with_glue | 0.42 Å (55) | 2.66 Å (195) | 0.18 Å | 0.93 | 0.50 | 50 | 0.904 (0.902) |
| 5HXB | no_glue | 0.82 Å (55) | 81.13 Å (195) | — | 0.00 | 1.00 | 55 | 0.216 (0.724) |
| 7BQU | with_glue | 0.59 Å (41) | 0.78 Å (24) | 0.08 Å | 1.00 | 0.16 | 25 | 0.942 (0.972) |
| 7BQU | no_glue | 0.64 Å (41) | 0.99 Å (24) | — | 1.00 | 0.28 | 29 | 0.866 (0.927) |
| 7U8F | with_glue | 0.22 Å (41) | 0.92 Å (28) | 0.67 Å | 0.96 | 0.47 | 43 | 0.978 (0.935) |
| 7U8F | no_glue | 0.22 Å (41) | 1.86 Å (28) | — | 0.92 | 0.54 | 48 | 0.931 (0.890) |
| 7LPS | with_glue | 0.24 Å (57) | 0.61 Å (29) | 0.37 Å | 1.00 | 0.50 | 40 | 0.982 (0.969) |
| 7LPS | no_glue | 0.38 Å (57) | 5.89 Å (29) | — | 0.75 | 0.68 | 47 | 0.709 (0.893) |
| 8TZX | with_glue | 1.12 Å (41) | 2.22 Å (26) | 1.17 Å | 0.91 | 0.38 | 32 | 0.971 (0.916) |
| 8TZX | no_glue | 1.11 Å (41) | 1.71 Å (26) | — | 1.00 | 0.39 | 36 | 0.897 (0.916) |
| 9Q22 | with_glue | 0.26 Å (59) | 1.14 Å (28) | 0.24 Å | 0.92 | 0.12 | 40 | 0.981 (0.960) |
| 9Q22 | no_glue | 0.36 Å (59) | 2.19 Å (28) | — | 0.89 | 0.36 | 53 | 0.932 (0.924) |
| 9Q2D | with_glue | 0.64 Å (62) | 1.88 Å (26) | 1.04 Å | 1.00 | 0.36 | 39 | 0.930 (0.926) |
| 9Q2D | no_glue | 0.72 Å (62) | 10.95 Å (26) | — | 0.08 | 0.95 | 42 | 0.902 (0.903) |
| 9DWV | with_glue | 5.85 Å (44) | 73.86 Å (74) | 2.45 Å | 0.00 | 1.00 | 32 | 0.684 (0.834) |
| 9DWV | no_glue | 5.77 Å (44) | 88.86 Å (74) | — | 0.00 | 1.00 | 59 | 0.338 (0.747) |
| 10DW | with_glue | 0.53 Å (49) | 52.08 Å (264) | 5.26 Å | 0.00 | 1.00 | 30 | 0.518 (0.814) |
| 10DW | no_glue | 0.60 Å (49) | 81.11 Å (263) | — | 0.00 | 1.00 | 68 | 0.175 (0.726) |

## Conclusion so far as to why 9DWV and 10DW model predicition failed

9DWV-

Distorted Pocket - A pocket RMSD of 5.85  Å with glue and 5.77 without glue.

PPIL4 RPM neo substrate is off by 73.86  Å with glue and 88.86  Å with glue, with whole complex RMSD at 23.284 Å and 23.292 Å.

No native contacts recovered.

10DW - 

Here the pocket is modelled accurately which confirms that the tri-Trp pocket geometry itself is not broken but still the ligand centroid is off by 5.26 Å, largest ligand offset in the benchmark.

KAT2A sits 52.08 Å away from its native pose after pocket alignment, with a whole complex of 29.119  Å and WG iPTM of 0.518 Å.

Out of the 48 native contact pairs, 0 are recovered and all 30 predicted with glue are non native pairs. The model failed to position the glue and orient the bulky folded domain into a native ternary complex.

In this set of 10 CRBN complexes, Boltz-2's predictions depended strongly on the glue for two large neosubstrates (5FQD, 5HXB), moderately for one zinc-finger complex (7LPS), and little for 5  others, where the interface formed without the ligand. Two complexes (9DWV, 10DW) failed in both conditions. I cannot say whether the insensitive cases reflect memorisation, MSA signal or a generic prior, and results come from a single seed per condition and include closely related complexes.

##Further study -

Interface analysis 
Conservative residue study 


##Limitation
Only one seed used
Constructs trimmed, effect of missing DDB1 not known.
Small sample (n=10) 
The ligand centroid distance ignores orientation

## Reproduce

conda env create -f environment.yml
conda activate crbn

## Repository Layout

data/ – structure list and downloaded structures (raw files are not committed)
inputs/ – Boltz input YAML files
results/ – predictions, scores and tables
src/ – analysis scripts
NOTEBOOK.md – dated working notes, including corrections
environment.yml – Python environment

## Use of AI assistance

I used an AI assistant help with debugging. The analysis decisions and interpretation are my own.

References
1. Riepenhausen L, Sarnow A-C, Robaa D, Sippl W. AI-Based Prediction of PROTAC- and Molecular Glue-Mediated Ternary Complexes: A Comparative Evaluation of AlphaFold 3 and Boltz-2. Archiv der Pharmazie (Weinheim), 2026, 359(3), e70225. doi:10.1002/ardp.70225
2. Dunlop NW, Erazo F, Jalalypour F, Mercado R. Predicting PROTAC-mediated ternary complexes with AlphaFold3 and Boltz-1. Digital Discovery, 2025, 4(12), 3782. doi:10.1039/D5DD00300H
3. Passaro S, Corso G, Wohlwend J, et al. Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction. bioRxiv, 2025.
4. Abramson J, Adler J, Dunger J, et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature, 2024, 630, 493–500. doi:10.1038/s41586-024-07487-w
5. Fischer ES, Böhm K, Lydeard JR, et al. Structure of the DDB1–CRBN E3 ubiquitin ligase in complex with thalidomide. Nature, 2014, 512, 49–53. 
6. Petzold G, Fischer ES, Thomä NH. Structural basis of lenalidomide-induced CK1α degradation by the CRL4CRBN ubiquitin ligase. Nature, 2016, 532, 127–130. doi:10.1038/nature16979
7. Matyskiela ME, Lu G, Ito T, et al. A novel cereblon modulator recruits GSPT1 to the CRL4CRBN ubiquitin ligase. Nature, 2016, 535, 252–257. doi:10.1038/nature18611
8. Sievers QL, Petzold G, Bunker RD, et al. Defining the human C2H2 zinc finger degrome targeted by thalidomide analogs through CRBN. Science, 2018, 362, eaat0572. 
9. Cock PJA, Antao T, Chang JT, et al. Biopython: freely available Python tools for computational molecular biology and bioinformatics. Bioinformatics, 2009, 25, 1422–1423.
10. Berman HM, Westbrook J, Feng Z, et al. The Protein Data Bank. Nucleic Acids Research, 2000, 28, 235–242.
11. Furihata H, Yamanaka S, Honda T, et al. Structural bases of IMiD selectivity that emerges by 5-hydroxythalidomide. Nature Communications, 2020, 11, 4578. doi:10.1038/s41467-020-18488-4 
12. Wang ES, Verano AL, Nowak RP, et al. Acute pharmacological degradation of Helios destabilizes regulatory T cells. Nature Chemical Biology, 2021, 17, 711–717. doi:10.1038/s41589-021-00802-w
13. Bonazzi S, d'Hennezel E, Beckwith REJ, et al. Discovery and characterization of a selective IKZF2 glue degrader for cancer immunotherapy. Cell Chemical Biology, 2023, 30, 235–247. doi:10.1016/j.chembiol.2023.02.005 
14. Ting PY, Borikar S, Kerrigan JR, et al. A molecular glue degrader of the WIZ transcription factor for fetal hemoglobin induction. Science, 2024, 385, 91–99. doi:10.1126/science.adk6129 
15. Baek K, Metivier RJ, Roy Burman SS, et al. Unveiling the hidden interactome of CRBN molecular glues. Nature Communications, 2025, 16, 6831. doi:10.1038/s41467-025-62099-w 
16. Luchini G, Liu S, Powers HL, et al. Application of weighted interaction-fingerprints for rationalizing neosubstrate potency and selectivity of cereblon-based molecular glues. Journal of Medicinal Chemistry, 2025, 68, 20657–20674. doi:10.1021/acs.jmedchem.5c01919 
17. Ojeda S, Wang M, Baek K, et al. Degron-independent recruitment of KAT2A expands the target space of CRBN molecular glues. Science, 2026, 393, 188–194. doi:10.1126/science.aef5391 







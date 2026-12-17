# How sensitive are Boltz co-folding predictions of CRBN–neosubstrate complexes to the glue?

## Summary

I modeled CRBN–neosubstrate complexes with Boltz-2, with and without the molecular glue. I compared the confidence metrics between the two conditions and then analysed whether Boltz could still predict the complexes accurately without the glue. Before deeming a prediction a failure, I examined the discrepancies in detail (RMSD, interface contacts, and non-native contacts).

## Background

Molecular glue degraders (MGDs) are small molecules that bind Cereblon (CRBN) and recruit another protein (such as a zinc finger), called a neosubstrate. The neosubstrate is then ubiquitinated and degraded.

The CRBN substrate receptor is composed of three domains: an N-terminal LON domain, a C-terminal CULT domain, and a central helical bundle.

Most MGD-dependent CRBN neosubstrates carry a structural motif that CRBN recognises: a β-hairpin turn containing a glycine (the G-loop).

Molecular glue complexes are hard to predict for two reasons. First, standard models usually depend on multiple sequence alignments (MSAs) to detect co-evolutionary coupling, but the synthetic, glue-induced surfaces have none. Second, high-affinity natural complexes usually have large, deeply complementary interfaces with interlocking hydrophobic cores, whereas glue-mediated interfaces are small, flat, and polar. In addition, structure prediction usually aims for one static structure per complex, so it may fail to distinguish a non-productive binding mode from a degradation-competent one.

Boltz-2 is used to model ligand-mediated complexes. On benchmarks it is reported to run faster than AlphaFold3 and to give slightly better RMSD.

This project is a small, reproducible check on CRBN glue complexes. It adds a no-ligand control and a failure-mode analysis, using SMILES as the ligand input.

## Questions

1. Can Boltz predict ternary complexes in a no-glue control? If it cannot, what does the failure look like?
2. Is the training cutoff date a factor?

A prediction is labeled a failure based on the following criteria:

1. Low ipTM
2. High RMSD
3. Contact analysis shows too few native contacts between CRBN and the neosubstrate
4. A high fraction of non-native contacts

## Data

| PDB ID | Neosubstrate / Domain | Glue Ligand | Cutoff Status (2023-06-01) | Method & Resolution |
| :--- | :--- | :--- | :--- | :--- |
| 7U8F | IKZF2 (ZF2) | DKY709 | Before cutoff (2023-03-08) | X-ray diffraction, 3.15 Å |
| 7LPS | Helios / IKZF2 (ZF2) | ALV1 | Before cutoff (2021-06-02) | X-ray diffraction, 3.78 Å |
| 8TZX | WIZ (ZF7) | dWIZ-1 | After cutoff (2024-07-10) | X-ray diffraction, 3.15 Å |
| 9Q22 | Helios (ZF2) | I-19 | After cutoff (2025-10-01) | X-ray diffraction, 3.41 Å |
| 9DWV | PPIL4 (RRM domain) | FPFT-2216 | After cutoff (2025-08-06) | Electron microscopy, 3.50 Å |
| 10DW | KAT2A | Compound4 | After cutoff (2026-08-12) | Electron microscopy, 2.90 Å |

Entries were chosen as CRBN molecular-glue ternary complexes containing CRBN, a neosubstrate partner, and a small-molecule glue ligand.

For each entry, I picked the CRBN chain that carries the glue ligand and its paired neosubstrate chain. Where an entry contained several copies of the complex, I used copy 1.

| PDB ID | CRBN chain | Neosubstrate chain | Ligand |
| :--- | :---: | :---: | :---: |
| 7U8F | A | C | LWK |
| 7LPS | B | C | RN9 |
| 8TZX | A | C | U3I |
| 9Q22 | B | C | A1CNP |
| 9DWV | B | C | A1BC8 |
| 10DW | C | A | A1C5C |

The large chains of about 775–1080 residues, which correspond to DDB1 in these assemblies (for example A/D/G/J in 7LPS or B in 10DW), were left out of the co-folding inputs.

## Methods

**Hardware and software.** Boltz-2 (v2.2.1) predictions were run via Rowan. Analysis was done locally on a Lenovo ThinkPad E14 Gen 7 (AMD Ryzen 7 250 with Radeon 780M Graphics, 12 GiB RAM, CPU only).

**Boltz-2 settings.** MSA server: yes.

**Paired conditions.** Each target was run under two conditions, using identical protein sequences and chain layout (`version: 1` YAML inputs):

1. `with_glue`: the selected CRBN chain, the paired neosubstrate chain, and the small-molecule glue ligand.
2. `no_glue`: the exact same CRBN and neosubstrate chains, with the glue ligand omitted.

## Evaluation metrics

- Confidence scores (ipTM)
- Pocket-anchored superposition (10 Å CRBN pocket)
- Neosubstrate Cα RMSD after pocket fit
- Ligand centroid distance
- Contact count, `fnat`, and fraction non-native (4.5 Å cutoff)

**Training cutoff.** The cutoff date is 2023-06-01. Targets are split into pre-cutoff (on or before 2023-06-01) and post-cutoff (after 2023-06-01).

## Results

### 1. Boltz confidence scores

| PDB | Condition | Confidence | pTM | ipTM | Complex pLDDT |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 7LPS | glue | 0.969 | 0.955 | 0.982 | 0.966 |
| 7LPS | no glue | 0.893 | 0.900 | 0.709 | 0.939 |
| 7U8F | glue | 0.935 | 0.933 | 0.978 | 0.924 |
| 7U8F | no glue | 0.890 | 0.916 | 0.931 | 0.880 |
| 8TZX | glue | 0.916 | 0.923 | 0.971 | 0.902 |
| 8TZX | no glue | 0.916 | 0.859 | 0.897 | 0.920 |
| 9DWV | glue | 0.834 | 0.816 | 0.684 | 0.871 |
| 9DWV | no glue | 0.747 | 0.786 | 0.338 | 0.849 |
| 9Q22 | glue | 0.960 | 0.949 | 0.981 | 0.954 |
| 9Q22 | no glue | 0.924 | 0.916 | 0.932 | 0.922 |
| 10DW | glue | 0.814 | 0.603 | 0.518 | 0.888 |
| 10DW | no glue | 0.726 | 0.580 | 0.175 | 0.864 |

### 2. Pocket fit

Method: fit on the CRBN Cα atoms within 10 Å of the ligand in the reference structure, then measure the neosubstrate Cα RMSD without refitting. The ligand centroid distance is a crude measure.

| PDB | Pocket Cα | Pocket RMSD, glue / no glue (Å) | Neosubstrate RMSD, glue / no glue (Å) | Residues | Ligand centroid distance, glue (Å) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 7LPS | 57 | 0.24 / 0.38 | 0.61 / 5.89 | 29 | 0.37 |
| 7U8F | 41 | 0.22 / 0.22 | 0.92 / 1.86 | 28 | 0.67 |
| 8TZX | 41 | 1.12 / 1.11 | 2.22 / 1.71 | 26 | 1.17 |
| 9DWV | 44 | 5.85 / 5.77 | 73.86 / 88.86 | 74 | 2.45 |
| 9Q22 | 59 | 0.26 / 0.36 | 1.14 / 2.19 | 28 | 0.24 |
| 10DW | 49 | 0.53 / 0.60 | 52.08 / 81.11 | 264 | 5.26 |

### 3. Whole-complex fit

| PDB | Condition | Complex RMSD (Å) | Chain A (Å) | Chain B (Å) | Interface RMSD (Å) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 7U8F | glue | 11.533 | 11.153 | 15.750 | 16.180 |
| 7U8F | no glue | 11.571 | 11.188 | 15.823 | 16.264 |
| 7LPS | glue | 1.218 | 1.246 | 0.749 | 0.408 |
| 7LPS | no glue | 1.971 | 1.440 | 5.261 | 2.641 |
| 8TZX | glue | 3.516 | 3.607 | 2.098 | 1.824 |
| 8TZX | no glue | 3.066 | 3.159 | 1.490 | 1.645 |
| 9DWV | glue | 26.338 | 19.003 | 47.184 | 32.649 |
| 9DWV | no glue | 32.209 | 25.325 | 53.502 | 38.040 |
| 9Q22 | glue | 1.166 | 1.172 | 1.086 | 0.358 |
| 9Q22 | no glue | 1.337 | 1.262 | 2.115 | 1.043 |
| 10DW | glue | 25.432 | 24.279 | 26.807 | 32.278 |
| 10DW | no glue | 31.547 | 36.560 | 23.753 | 37.873 |

### 4. Non-native contacts

Cutoff: 4.5 Å, heavy atoms. Predicted contacts are raw counts.

| PDB | Condition | Mappable native contacts | Predicted contacts | fnat | frac_nonnative |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 7U8F | with_glue | 24/24 | 43 | 0.96 | 0.47 |
| 7U8F | no_glue | 24/24 | 48 | 0.92 | 0.54 |
| 7LPS | with_glue | 20/20 | 40 | 1.00 | 0.50 |
| 7LPS | no_glue | 20/20 | 47 | 0.75 | 0.68 |
| 8TZX | with_glue | 22/22 | 32 | 0.91 | 0.38 |
| 8TZX | no_glue | 22/22 | 36 | 1.00 | 0.39 |
| 9Q22 | with_glue | 38/38 | 40 | 0.92 | 0.12 |
| 9Q22 | no_glue | 38/38 | 53 | 0.89 | 0.36 |
| 9DWV | with_glue | 15/15 | 32 | 0.00 | 1.00 |
| 9DWV | no_glue | 15/15 | 59 | 0.00 | 1.00 |
| 10DW | with_glue | 48/48 | 30 | 0.00 | 1.00 |
| 10DW | no_glue | 48/48 | 68 | 0.00 | 1.00 |

### 5. Combined summary

| Target | Condition | Pocket Cα RMSD (n) | Sub Cα RMSD (n) | Ligand dist | fnat | frac_nonnative | Pred contacts | ipTM (Conf) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 7U8F | with_glue | 0.22 Å (41) | 0.92 Å (28) | 0.67 Å | 0.96 | 0.47 | 43 | 0.978 (0.935) |
| 7U8F | no_glue | 0.22 Å (41) | 1.86 Å (28) | — | 0.92 | 0.54 | 48 | 0.931 (0.890) |
| 7LPS | with_glue | 0.24 Å (57) | 0.61 Å (29) | 0.37 Å | 1.00 | 0.50 | 40 | 0.982 (0.969) |
| 7LPS | no_glue | 0.38 Å (57) | 5.89 Å (29) | — | 0.75 | 0.68 | 47 | 0.709 (0.893) |
| 8TZX | with_glue | 1.12 Å (41) | 2.22 Å (26) | 1.17 Å | 0.91 | 0.38 | 32 | 0.971 (0.916) |
| 8TZX | no_glue | 1.11 Å (41) | 1.71 Å (26) | — | 1.00 | 0.39 | 36 | 0.897 (0.916) |
| 9Q22 | with_glue | 0.26 Å (59) | 1.14 Å (28) | 0.24 Å | 0.92 | 0.12 | 40 | 0.981 (0.960) |
| 9Q22 | no_glue | 0.36 Å (59) | 2.19 Å (28) | — | 0.89 | 0.36 | 53 | 0.932 (0.924) |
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

n this set of 10 CRBN complexes, Boltz-2's predictions depended strongly on the glue for two large neosubstrates (5FQD, 5HXB), moderately for one zinc-finger complex (7LPS), and little for [N] others, where the interface formed without the ligand. Two complexes (9DWV, 10DW) failed in both conditions. I cannot say whether the insensitive cases reflect memorisation, MSA signal or a generic prior, and results come from a single seed per condition and include closely related complexes.

##Further study -

Interface analysis 
Conservative residue study 


##Limitation
Only one seed used
Constructs trimmed, effect of missing DDB1 not known.
Small sample (n=10) 





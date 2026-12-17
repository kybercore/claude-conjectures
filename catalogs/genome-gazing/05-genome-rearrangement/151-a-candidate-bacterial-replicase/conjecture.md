---
id: 151
title: "Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Chromosome biology", "Gene evolution", "Gene gain and loss", "Replication and repair", "Gene loss", "Microbiology", "DNA replication", "Candidate Phyla Radiation", "DNA polymerase", "metagenomics", "Uncultured Patescibacteria: Katanobacteria (WWE3), Woykebacterales", "Microbes", "Proteins", "Evolution", "Genomes", "DNA reads", "Structures", "Protein databases"]
related: [235, 146, 307, 320]
version: 1
released_at: "2026-12-17T16:20:30Z"
source: "https://conjectures.claude.com/genome-gazing/151"
---

# 151. Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE

## Teaser

Most genomes from two uncultured bacterial lineages lack a detectable gene for the standard replicative polymerase and carry a repair-type polymerase gene in its place.

## Significance if true

Bacteria are thought to copy their chromosomes with a single kind of replicase, a family C DNA polymerase (DnaE or PolC), whereas their family A polymerases, such as Pol I, mainly repair DNA and process Okazaki fragments. If the conjecture is correct, some uncultured bacteria would be an exception, using a family A enzyme as their replicase while retaining the usual helicase, primase, and sliding clamp. Even the central enzyme of bacterial replication would thus be replaceable during evolution.

## Summary

Surveys of complete bacterial genomes found a family C gene in every species examined [1][2]. However, DnaE is absent from two endosymbionts that presumably replicate with host proteins [3][4], and it is dispensable in *Escherichia coli* mutants that rely on Pol I [5]. One study also marked DnaE as underrepresented in the phylum Patescibacteria, without naming any lineage that lacks it [6]. Scans of near-complete genomes now single out two lineages of this phylum, Woykebacterales and Katanobacteria (Fig. 1a). A family C gene was nearly universal in their sister lineages but went undetected in all 23 Woykebacterales genomes and in 147 of 149 Katanobacteria genomes outside one *dnaE*-bearing subgroup (Fig. 1b). DnaE also remained undetected in single-cell genomes and in a more sensitive search of seven genomes. At the position where their relatives carry *dnaE*, both lineages usually encode a short family A polymerase instead (Fig. 1a, c). This enzyme may therefore replicate the chromosomes of sampled Woykebacterales and most Katanobacteria.

![Matched gene maps and replication forks show the usual replicase DnaE in related bacteria and, dashed, a repair-type family A polymerase in its place in sampled Woykebacterales and most Katanobacteria, above bars showing that a family C gene is rarely detected in these lineages and that a family A gene usually holds its position.](figures/figure.svg)

**Fig. 1.** A repair-type (family A) DNA polymerase may replicate the chromosomes of sampled Woykebacterales and most Katanobacteria, in which no *dnaE* was detected. (a) The family A gene usually lies between *gatB* and *rplS*, where related bacteria carry *dnaE*, which encodes the usual (family C) replicase, DnaE. Both Woykebacterales and Katanobacteria nearly always retain the helicase, primase, and sliding clamp. Solid outlines mark observed features, dashes mark the proposed role, and slashes mark intervening genes. (b) Among near-complete genomes, a family C gene was detected in 935 of 948 from related bacteria (sister lineages, control), 0 of 23 from Woykebacterales, and 2 of 149 from Katanobacteria outside one *dnaE*-bearing subgroup (9 if gene traces are counted). (c) The position between *gatB* and *rplS* contains *dnaE* in 102 of 107 related bacteria (other Microgenomatia, control), although a second count gave under 85%. This position contains a family A gene in 104 of 114 Woykebacterales and Katanobacteria species and *dnaE* in the other ten, all from the *dnaE*-bearing subgroup.

## Outcome

_None._

## Evidence

### E1. Genomes of sampled Woykebacterales and most Katanobacteria lack a detectable family C polymerase gene and usually carry a family A gene at the *dnaE* position.

Near-complete genomes of Woykebacterales, Katanobacteria and their sister lineages were scanned for a family C polymerase gene. All 23 Woykebacterales genomes lacked a detectable copy, compared with only 13 of 948 genomes from sister lineages (Fig. 2a). Katanobacteria included a *dnaE*-bearing subgroup, but outside it the gene went undetected in 147 of 149 genomes (or in 140 if even traces of the gene were counted as copies; Fig. 2a). Nevertheless, members of both lineages nearly always retained the helicase, primase, sliding clamp, and clamp loader. Most also encoded a short family A polymerase, from a group of unknown role already described in Katanobacteria [7], and the position of its gene pointed to this enzyme as a possible substitute for DnaE. In the rest of Microgenomatia, the class that includes Woykebacterales, 102 of 107 relatives carried *dnaE* between *gatB* and *rplS* (a second count put this share below the expected 85%). In the two lineages, by contrast, this position held a family A gene in 104 of the 114 species in which it could be assessed (Figs. 1c, 2b). The other ten species, all from the *dnaE*-bearing subgroup, carried *dnaE* there. This subgroup is excluded from the conjecture, as is a related subgroup whose recently released genomes encode both polymerases. Outside these two subgroups, gene order is consistent with replacement of DnaE by the family A polymerase.

![In a bar chart, the family C polymerase gene is not found in any of 23 Woykebacterales genomes or in 147 of 149 Katanobacteria genomes (one subgroup excluded), against 13 of 948 controls, and in two gene maps, the position between gatB and rplS holds dnaE in 102 of 107 related Microgenomatia and a family A polymerase gene in 104 of 114 Woykebacterales and Katanobacteria species.](figures/ev-census-chart.svg)

**Fig. 2.** The family C polymerase gene *dnaE* goes undetected in sampled Woykebacterales and most Katanobacteria, and a family A gene usually occupies its position. (a) Among near-complete genomes, *dnaE* was undetected in 13 of 948 from sister lineages (control), all 23 Woykebacterales, and 147 of 149 Katanobacteria outside the *dnaE*-bearing subgroup (140 if gene traces count as copies). (b) Maps compare the polymerase gene that lies between *gatB* and *rplS* in related Microgenomatia (control) and in both Woykebacterales and Katanobacteria, including the *dnaE*-bearing subgroup. Slashes mark omitted genes. A second count found *dnaE* at this position in under 85% of related Microgenomatia.

**Limitations.** The untested family A polymerase could be an ordinary Pol I, leaving replication to host proteins or an undetected replicase. In other phyla, 116 of 128 genera with close homologs also encode a family C polymerase.

- **Data:** GTDB; GenBank and RefSeq; Pfam; TIGRFAMs
- **Inputs:** The Genome Taxonomy Database (GTDB r232) provided 238 genomes from 134 species of Katanobacteria (class WWE3) and 25 genomes from 21 species of Woykebacterales. The *dnaE*-bearing subgroup is GTDB family 2-01-FULL-39-13, and the related subgroup is its sister family, JAQBTZ01. Newer genomes came from 34,731 GenBank and RefSeq assemblies of Patescibacteria and small unnamed bacteria (released September 4, 2025, to December 3, 2026), of which 32,977 were searched over at least 98% of their length. The family C profiles were Pfam PF07733.19, PF17657, and PF14579 and TIGRFAMs TIGR00594 and TIGR01405, and the family A profile was Pfam PF00476.
- **Method:** GTDB genomes (species representatives and others) were searched in all six reading frames with PF07733, PF17657, TIGR00594, and TIGR01405, and a match of at least 40 bits counted as a family C gene. Predicted proteins of newer assemblies were searched with the Pfam profiles, and the 140 assemblies classified to the two lineages (by GatB, L19, and PheS) were searched again in all six frames. A genome was counted as near-complete if its CheckM2 completeness was at least 90%, and the main family C count also required at most 5% contamination. Predicted GTDB proteins were searched separately with hmmsearch 3.4 (E-value 0.01), requiring 50 bits for DnaE or 100 bits for family A. The *dnaE* position was assessed when *gatB* and *rplS* lay on one contig, usually with other genes intervening before *rplS*. Docking of the clamp loader’s tail on the short family A enzyme was predicted with OpenDDE, using an exploratory threshold. Homologs of the enzyme were sought in those genera of other phyla that lack detectable family C, and the genes that flank *dnaE* were examined. The rule that counted traces as copies was specified in advance, as were the expected frequencies of *dnaE* at its position (85%) and of a homolog in these genera (75%).
- **Outputs:** Each genome was scored for its polymerase families and, where assessed, for the gene at its *dnaE* position and for predicted docking of the tail.

### E2. Seven nearly closed genomes lack detectable DnaE even when searched with a more sensitive method.

Because standard scans could miss a highly diverged DnaE, it was also sought by profile–profile comparison. This more sensitive method recognized all 40 known DnaE proteins tested, as well as nearly all simulated copies that retained about 25% identity or more (seven of eight copies at 25% identity, compared with three of eight for Pfam profiles alone; Fig. 3). It was applied to five Katanobacteria and two Woykebacterales genomes of one to three contigs each, including the closed chromosome of the Katanobacterium RAAC2 [8]. All seven genomes had a gene for the short family A polymerase (598–615 amino acids), but none of the 3,809 proteins examined matched the DnaE catalytic core. Chromosomal contigs of at least 500 kb, newly assembled from public long-read metagenomes, gave a similar result. A family C gene was found on 34 of 37 such contigs from related Microgenomatia, but not on any of the 14 from the two lineages (most of them from one taxonomic family). For the seven genomes at least, these results argue against an overlooked chromosomal copy with more than about 25% identity to known DnaE.

![Bars show that a sensitive search recognizes all 40 known DnaE proteins and seven of eight copies simulated at 25% identity, against three of eight for the same search on Pfam profiles alone, but none of the 3,809 proteins examined in five Katanobacteria and two Woykebacterales genomes, drawn as one closed and six gapped rings.](figures/ev-profiles-chart.svg)

**Fig. 3.** A sensitive search (profile–profile comparison) detects no DnaE polymerase in seven nearly closed genomes. Bars show the percentage of proteins recognized as DnaE. Among positive controls, this search recognized all 40 known DnaE proteins and seven of eight copies that were diverged to 25% identity by simulated substitutions, whereas the same search on Pfam profiles alone recognized three of eight. In five Katanobacteria and two Woykebacterales genomes (rings, unbroken for the one closed chromosome), the sensitive search matched none of the 3,809 proteins examined to the DnaE catalytic core. Copies below about 25% identity would escape detection.

**Limitations.** Similarity searches could miss an extremely diverged DnaE or a replicase of unknown family. Another replicase candidate is a family X polymerase, whose active site is intact in 54 of 59 genomes lacking detectable family C.

- **Data:** GTDB; Patescibacteria proteomes; Pfam
- **Inputs:** The seven GTDB r232 genomes were the Katanobacteria GCA_000503835.1 (RAAC2), GCA_001773215.1, GCA_014729135.1, GCA_049322215.1, and GCA_020631855.1 and the Woykebacterales GCA_965231125.1 and GCA_040876265.1. A genome of the *dnaE*-bearing subgroup, GCA_965230915.1, was a positive control, and proteins from GCA_041659805.1 and GCA_001029735.1 were negative controls. Alignments were built from 5,011 Patescibacteria proteomes, and the family C profiles included PF07733.19 and PF17657.
- **Method:** Proteins were predicted with Prodigal 2.6.3, and those of at least 200 amino acids were aligned to homologs with MMseqs2 (two iterations, E-value 10⁻⁴). Each alignment was compared by HHsearch 3.3.0 with three custom family C profiles and with 58 polymerase-related and 400 random Pfam families. A match required 80 core columns and either an HHsearch probability of at least 50 or an E-value below 0.001, and probabilities of 50–90 were treated as inconclusive. Substitutions were simulated with BLOSUM62. Separately, unbinned long-read contigs were searched for family C. The screens for family X and for a replicase of unknown family used criteria specified in advance, whereas the design of the profile-profile search, the inspection of its inconclusive matches, and the long-read threshold were exploratory.
- **Outputs:** The searches gave the family C core matches of each protein, the DNA polymerase families of each genome, and the number of simulated DnaE sequences recovered at each identity.

### E3. Six predicted structures attributed to Katanobacteria match the catalytic core of family C polymerases, but most come from other lineages or from known carriers of *dnaE*.

A diverged replicase might still be recognized by its fold, so AlphaFold models were compared with known family C structures. The structure of *E. coli* DnaE matched models from two control groups of Patescibacteria (51 hits in one group and 11 in the other), but it did not match any model labeled as Woykebacterales. Six models labeled as Katanobacteria, however, did match the catalytic core of DnaE or PolC (Fig. 4). These labels come from NCBI and can disagree with the Genome Taxonomy Database (GTDB) used for the genome scans, so the origins of the models were checked by sequence. Four of the six could each be traced to a GTDB genome, with at least 99.8% sequence identity. Two of these genomes lie outside both lineages, and a third genome belongs to the *dnaE*-bearing subgroup of Katanobacteria. The fourth is from a Katanobacterium in which the scans had already found *dnaE* on a phage-like contig, in addition to the family A gene. Thus, none of the four traced models pointed to a polymerase that the scans had overlooked.

![The predicted catalytic core of a protein labeled Katanobacteria is superposed on the solved core of E. coli DnaE, matching it with a TM-score of 0.86.](figures/ev-fold-structure.svg)

**Fig. 4.** A predicted structure labeled Katanobacteria matches the catalytic core of DnaE. The predicted core (orange, AlphaFold DB A0A0G1D4G7), one example of six structures with this label, is superposed on the solved core of *E. coli* DnaE (gray, PDB 2HNH). Unaligned parts are pale. The TM-score, a measure of structural similarity, is 0.86 when normalized by the length of the solved structure. Labels can disagree with genome taxonomy, and most of the six come from other lineages or known *dnaE* carriers.

**Limitations.** The structure search could have missed a polymerase because it covered only one representative per protein cluster. Six models labeled as Katanobacteria matched family C polymerases, and the origins of two remain uncertain.

- **Data:** AlphaFold Database AFDB50; NCBI Taxonomy; Protein Data Bank
- **Inputs:** Models came from AFDB50 (v6), a clustered set of 54 million AlphaFold Database models. The NCBI taxa searched were WWE3 (Katanobacteria), Woykebacteria (Woykebacterales), and, as positive controls, Microgenomates and Dojkabacteria. The query structures were *E. coli* DnaE (PDB 2HNH, residues 270–700), *Thermus aquaticus* DnaE (2HPI, residues 280–640), and PolC (3F2B).
- **Method:** Foldseek was run against each taxon for one iteration (E-value cutoff 10, sensitivity 7.5 or 6, without TM-align), keeping up to 500 hits. A model that matched the family C core was traced through its most similar Patescibacteria DnaE sequence.
- **Outputs:** The searches gave the number of family C core matches in each taxon, an E-value and TM-score for each model, and the closest genome and sequence identity for each traced model. The phage-like contig is from genome GCA_001773295.1, and the probable DnaE fragment (model A0A955LVL1) is from genome GCA_020429845.1.

### E4. Single-cell genomes of both lineages and metagenomes of five Katanobacteria species do not reveal a family C gene left out during binning.

If *dnaE* lay on a second replicon, it could be left out when contigs are sorted (binned) into genomes. Single-cell genomes were therefore searched together with their unbinned DNA. A family C gene was detected in 71 of 97 control cells from other Patescibacteria, close to the 72 expected. By contrast, it was not detected in any of the 14 cells from Woykebacterales and Katanobacteria, although about nine detections would be expected if the gene were present. Metagenomes provided a second test, because an unbinned gene should still appear in nearly every sequencing run that contains its species. Such co-occurrence was assessed for family C contigs with at least half the sequencing depth of the species. All eight control species co-occurred with their *dnaE*, whereas five Katanobacteria species did not co-occur with any such contig tested. This result agrees with the single-cell data and argues against a detectable unbinned family C gene in the five species.

**Limitations.** Co-occurrence in metagenomes is inconclusive because foreign DNA can also accompany a species. A phage-like element encoding full-length DnaE appeared in all three sequencing runs of one Woykebacterales species.

- **Data:** Logan SRA contigs; Swiss-Prot; IMG/VR
- **Inputs:** The single-cell genomes comprised 14 from the two lineages and 97 from other Patescibacteria. The main metagenome analysis used Logan v1.2 contigs from public SRA runs for 25 Katanobacteria, four Woykebacterales, and eight control Patescibacteria species. The five negative species were RAAC2 (90 contigs tested) and GCA_964387275.1, GCA_018896215.1, GCA_964540135.1, and GCA_964563965.1 (16–134 contigs each), and the species with the unassigned contig was GCA_012798115.1. The RAAC2 runs were SRR3309327 and 15 others from the Rifle aquifer, including two from one sample (SRR3309324 and SRR1658468). The queries were 21 DnaE or PolC proteins from Swiss-Prot and five DnaE proteins from Patescibacteria, and IMG/VR v4.1 was used to identify one phage.
- **Method:** In single-cell genomes, a family C match had to span at least 100 amino acids. In metagenomes, family C contigs were collected by 598 translated searches with a custom program (E-value 10⁻⁵). A species was tested if it occurred in at least three runs at ≥97% nucleotide identity and ≥8× depth. A candidate contig needed at least half the species’ depth and a match of 60 bits over 40 amino acids, 30 of them in the catalytic core. It was counted as co-occurring if one of six 31-mers was present in at least 90% of the species’ runs, and it was assigned to a source at ≥95% amino acid identity. For some species, the co-occurrence threshold was calibrated against their own genes. An unexplained contig counted against the conjecture if it co-occurred in three runs from two studies within fourfold of the species’ depth. The required overlap with the core, the addition of further runs, and the grouping of species by location were exploratory.
- **Outputs:** Each candidate contig was scored for the fraction of a species’ runs that contained it, and each co-occurring contig was scored for its relative depth and closest taxon.

## Validation

_None._

## Follow-ups

*If a repair-type DNA polymerase replicates the chromosomes of sampled Woykebacterales and most Katanobacteria…*

### Q1. Did the polymerase become a replicase by acquiring DnaE’s contacts with the clamp loader?

What makes a polymerase a replicase may be its partners more than its catalytic core. *Escherichia coli* Pol I copies far longer stretches [9] when a grafted phage T7 domain recruits a partner protein, but native Pol I already interacts with the sliding clamp [10] without being the replicase. Woykebacterales and Katanobacteria nearly always retain the clamp and its loader, so their polymerase may have gained docking sites for the loader. Identifying these sites could show how few steps separate a repair enzyme from a replicase.

### Q2. Does the polymerase that took DnaE’s place descend from a phage enzyme?

Cells may acquire even their most essential enzymes from viruses. In some Aquificae bacteria, a viral family A polymerase appears to have displaced Pol I [11], and some tailed phages have apparently swapped family A and C polymerase genes in place [12]. The family A gene of Woykebacterales and Katanobacteria likewise usually occupies the *dnaE* position. A phage ancestry could suggest how bacteria and archaea came to have unrelated replicases but related clamp loaders [13].

## Data sources

### D1. Near-closed genomes

GTDB r232 representatives of Katanobacteria (WWE3) and Woykebacterales with 1–3 contigs, plus a dnaE control

- [GCA_000503835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000503835.1/)
- [GCA_001773215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001773215.1/)
- [GCA_014729135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014729135.1/)
- [GCA_049322215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049322215.1/)
- [GCA_020631855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020631855.1/)
- [GCA_965231125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965231125.1/)
- [GCA_040876265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040876265.1/)
- [GCA_965230915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965230915.1/)

### D2. Family C profiles

Pfam DNA polymerase III alpha families and, for family A, PF00476, used as search profiles

- [PF07733](https://www.ebi.ac.uk/interpro/entry/pfam/PF07733/)
- [PF17657](https://www.ebi.ac.uk/interpro/entry/pfam/PF17657/)
- [PF14579](https://www.ebi.ac.uk/interpro/entry/pfam/PF14579/)
- [PF00476](https://www.ebi.ac.uk/interpro/entry/pfam/PF00476/)

### D3. Query structures

Crystal structures of bacterial family C polymerases used as structure queries

- [2HNH](https://www.rcsb.org/structure/2HNH)
- [2HPI](https://www.rcsb.org/structure/2HPI)
- [3F2B](https://www.rcsb.org/structure/3F2B)

### D4. WWE3 structure models

AlphaFold DB models labeled WWE3 matching the family C core

- [A0A0G1D4G7](https://www.uniprot.org/uniprotkb/A0A0G1D4G7)
- [A0A2M7X4C9](https://www.uniprot.org/uniprotkb/A0A2M7X4C9)
- [A0A955LKY4](https://www.uniprot.org/uniprotkb/A0A955LKY4)
- [A0A2M8EKP3](https://www.uniprot.org/uniprotkb/A0A2M8EKP3)
- [A0A1F4X3X6](https://www.uniprot.org/uniprotkb/A0A1F4X3X6)
- [A0A955LVL1](https://www.uniprot.org/uniprotkb/A0A955LVL1)

### D5. RAAC2 metagenome runs

Public Rifle aquifer sequencing runs in which the closed RAAC2 genome was tracked

- [SRR3309327](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3309327)
- [SRR3990172](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990172)
- [SRR3989430](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989430)
- [SRR3990168](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990168)
- [SRR3972149](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3972149)
- [SRR3989304](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989304)
- [SRR944699](https://www.ncbi.nlm.nih.gov/sra/?term=SRR944699)
- [SRR3989297](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989297)
- [SRR3989306](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989306)
- [SRR3500544](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3500544)
- [SRR3309152](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3309152)
- [SRR3990170](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990170)
- [SRR3309324](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3309324)
- [SRR3990171](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3990171)
- [SRR3989307](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3989307)
- [SRR1658468](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1658468)

### D6. Counter-case run

Public run holding the unassigned family C contig that tracked a Katanobacterium

- [SRR25435939](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25435939)

## References

1. Timinskas et al. 2014, Nucleic Acids Research. “Comprehensive analysis of DNA polymerase III α subunits and their homologs in bacterial genomes.” Surveyed 1877 complete bacterial genomes and found every one encoded at least one C-family DNA polymerase III α homolog, implying universal use for replication. [Link](https://doi.org/10.1093/nar/gkt900)
2. Timinskas et al. 2026, Nucleic Acids Research. “Diversity and distribution of bacterial DNA polymerases.” Surveyed DNA polymerase families across 3,070 complete representative bacterial genomes, finding C-family replicative polymerases in every species, A-family in about 96%, and Y-family in about 88%. [Link](https://doi.org/10.1093/nar/gkag133)
3. Williams et al. 2021, Frontiers in Microbiology. “Genome Analysis of a Verrucomicrobial Endosymbiont With a Tiny Genome Discovered in an Antarctic Lake.” This 158-kbp verrucomicrobial *Euplotes* endosymbiont genome lacked the DNA polymerase catalytic subunit DnaE, and replication was presumed to be carried out by host proteins. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8204192/)
4. Serra et al. 2020, Scientific Reports. “Morphology, ultrastructure, genomics, and phylogeny of Euplotes vanleeuwenhoeki sp. nov. and its ultra-reduced endosymbiont “Candidatus Pinguicoccus supinus” sp. nov.” Sequencing the 163-kbp genome of a *Euplotes* endosymbiont found no *dnaE* or other DNA polymerase catalytic gene, suggesting host-supplied proteins replicate its genome. [Link](https://doi.org/10.1038/s41598-020-76348-z)
5. Maki et al. 1989, Journal of Bacteriology. “Suppression of dnaE nonsense mutations by pcbA1.” Nonsense *dnaE* mutants of *Escherichia coli* lost temperature sensitivity with *pcbA1*, growing at 43 degrees C without detectable alpha subunit, relying on DNA polymerase I. [Link](https://doi.org/10.1128/jb.171.6.3139-3143.1989)
6. Méheust et al. 2019, Nature Communications. “The distinction of CPR bacteria from other bacteria based on protein family content.” Clustered the proteins of 3,598 genomes into families and found that family content separates the Candidate Phyla Radiation (2,321 genomes) from other bacteria (1,198); a supplementary table marks the DNA polymerase III alpha family as depleted in the radiation. [Link](https://doi.org/10.1038/s41467-019-12171-z)
7. Czernecki et al. 2023, Nucleic Acids Research. “Reclassification of family A DNA polymerases reveals novel functional subfamilies and distinctive structural features.” Reclassified all available family A DNA polymerase sequences into 19 major clusters, eight previously uncharacterized, and showed two new bacterial subfamilies contain functional enzymes. [Link](https://doi.org/10.1093/nar/gkad242)
8. Kantor et al. 2013, mBio. “Small Genomes and Sparse Metabolisms of Sediment-Associated Bacteria from Four Candidate Phyla.” Aquifer sediment metagenomes yielded complete or near-complete small genomes (0.7–1.2 Mbp) of SR1, WWE3, TM7, and OD1 bacteria lacking several biosynthetic pathways. [Link](https://doi.org/10.1128/mbio.00708-13)
9. Bedford et al. 1997, Proceedings of the National Academy of Sciences. “The thioredoxin binding domain of bacteriophage T7 DNA polymerase confers processivity on Escherichia coli DNA polymerase I.” Inserting the 76-residue thioredoxin-binding domain of phage T7 polymerase into *Escherichia coli* Pol I greatly increased its processivity, an effect that depended on binding thioredoxin. [Link](https://doi.org/10.1073/pnas.94.2.479)
10. Saro and O'Donnell 2001, Proceedings of the National Academy of Sciences. “Interaction of the β sliding clamp with MutS, ligase, and DNA polymerase I.” The *Escherichia coli* sliding clamp interacted with MutS, DNA ligase, and Pol I, suggesting roles beyond chromosomal replication. [Link](https://doi.org/10.1073/pnas.121009498)
11. Schoenfeld et al. 2013, Molecular Biology and Evolution. “Lateral Gene Transfer of Family A DNA Polymerases between Thermophilic Viruses, Aquificae, and Apicomplexa.” Genomic context, phylogeny, and biochemistry suggested that thermophilic viruses transferred family A polymerase genes to the ancestor of two Aquificae families, displacing its own *polA* gene. [Link](https://doi.org/10.1093/molbev/mst078)
12. Yutin et al. 2024, bioRxiv (Cold Spring Harbor Laboratory). “Jumping DNA polymerases in bacteriophages.” Four groups of tailed phages apparently swapped DNA polymerases repeatedly, in some cases between families A and C, without changing the organization of the surrounding genes. [Link](https://doi.org/10.1101/2024.04.26.591309)
13. Leipe et al. 1999, Nucleic Acids Research. “Did DNA replication evolve twice independently?” Sequence comparisons classified the replicative polymerases of bacteria as nonhomologous to those of archaea and eukaryotes, whereas clamp-loader ATPases were orthologous and highly conserved. [Link](https://doi.org/10.1093/nar/27.17.3389)

## Related conjectures

- [235. Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε](../../08-animals-and-humans/235-a-missing-polymerase-subunit-in-some-mites/conjecture.md)
- [146. The sole DNA polymerase δ gene of *Conidiobolus coronatus* may reside on extrachromosomal DNA](../../06-mobile-dna/146-fungal-dna-polymerase/conjecture.md)
- [307. Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements](../../06-mobile-dna/307-predicted-reppolymerase-fusion/conjecture.md)
- [320. A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements](../../02-gene-editors/320-guide-rnas-as-possible-primers/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/151

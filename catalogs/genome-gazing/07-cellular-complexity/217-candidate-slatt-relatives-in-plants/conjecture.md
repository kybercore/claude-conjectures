---
id: 217
title: "Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Plants", "Gene evolution", "Immunity and defense", "Protein structure", "Land plants", "Gene gain and loss", "Immunity", "Membrane proteins", "Protein folds", "Plant immunity", "Protein evolution", "SLATT", "PF14476", "anti-phage defense", "Plants and algae", "Proteins", "Evolution", "Protein databases", "RNA reads", "Mass spectra"]
related: [166, 223, 317, 278]
version: 1
released_at: "2026-12-17T16:21:05Z"
source: "https://conjectures.claude.com/genome-gazing/217"
---

# 217. Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins

## Teaser

SLATT proteins are thought to kill virus-infected bacteria, and some of their proposed relatives in *Arabidopsis* and a liverwort are induced by microbes.

## Significance if true

Many bacteria trigger their own cell death when infected by a virus, and some are thought to do so by breaching their cell membrane with SLATT proteins. Land plants encode an uncharacterized family of predicted chloroplast proteins, PF14476. If the conjecture is correct, this family would be related to SLATT. Early in an immune response, the plant proteins could breach a chloroplast membrane, much as animals permeabilize mitochondria to kill infected cells. Plants and bacteria would then fight infection with the same kind of membrane protein.

## Summary

SLATT proteins are defined by a predicted membrane domain, and some from bacteria and the alga *Micromonas* have two such domains [1]. Land-plant PF14476 proteins, a few of which are automatically annotated as SLATT by UniProt, also have two units in a predicted SLATT-like fold (Fig. 1a). Searches of genomes and metagenomes now reveal a weak similarity in sequence as well. Of 14,287 microbial proteins with SLATT-like sequences, 14 narrowly pass the similarity threshold that defines PF14476, but scrambled control sequences do not (Fig. 1b). These 14 proteins have a single unit, whereas the plant proteins have two that share a conserved arginine, as expected after an internal duplication (Fig. 1a, c). In addition, public transcriptomes link PF14476 to immune responses, showing that microbes induce five of its ten genes in the liverwort *Marchantia* and both of its genes in *Arabidopsis*. PF14476 may thus be a family of internally duplicated SLATT relatives, some of which are induced by microbes.

![A one-unit bacterial SLATT protein lies above the weakly similar land-plant PF14476 protein, whose two units each carry an arginine, with dashed arrows for a proposed internal duplication and proposed breaches of the bacterial and chloroplast membranes, while bars show 14 SLATT-like proteins and no scrambled sequences narrowly matching PF14476, and arginines aligned in 394 of 441 unit pairings against 23 after shuffling.](figures/figure.svg)

**Fig. 1.** Land-plant PF14476 proteins may be internally duplicated relatives of bacterial SLATT membrane proteins, with weak sequence similarity. (a) The SLATT protein shown has one structural unit, whereas PF14476 proteins have two predicted units, each with a conserved arginine (R) shared by several SLATT families. SLATT proteins may kill virus-infected bacteria by breaching the cell membrane, and PF14476 proteins may similarly breach a chloroplast membrane. Microbes induce 5 of 10 PF14476 genes in *Marchantia* and both in *Arabidopsis*. Solid lines mark observations, and dashed lines mark proposals. (b) Of 14,287 microbial proteins with SLATT-like sequences, 14 narrowly pass the similarity threshold that defines PF14476, compared with none of 85,722 scrambled controls (the same sequences reversed or shuffled). (c) The conserved arginines align in 394 of 441 pairings (89%) of first and second units from 21 PF14476 proteins, compared with 23 of 441 (5%) in the shuffled control, in which one unit is shuffled within seven-residue windows, its arginine held in place.

## Outcome

_None._

## Evidence

### E1. Profile searches detect weak sequence similarity between microbial SLATT proteins and the land-plant family PF14476, and alignments indicate that its members contain two related units.

In reanalyzed orthogroups [2], the PF14476 family occurred in 118 of 134 land-plant species but in none of 70 species outside the land plants. Its predicted fold has two units of about 150 residues and resembles that of bacterial SLATT proteins (Fig. 2a). Because small helical folds can look alike by chance, the sequences of 14,287 microbial SLATT-like proteins were scored against the Pfam profile that defines PF14476. Fourteen proteins narrowly passed the 25-bit membership threshold (and the profile’s domain threshold), whereas none of 85,722 scrambled sequences did (Fig. 2b). The matches came from a bacterium, a giant virus, and metagenomes, and five matches also passed the threshold of a known SLATT family, SLATT_4. Moreover, PF14476 ranked first among all Pfam families for ten matches and second only to SLATT_4 for the rest. Each match has a single unit, however, whereas the plant proteins have two. If these two units arose by duplication, they should retain conserved residues at equivalent positions. Indeed, each unit has a conserved arginine, and these arginines aligned in 394 of 441 pairings of first and second units from representative proteins, compared with 23 after one unit was shuffled (Fig. 2c). A separate set of plant proteins gave similar results. Together, these comparisons suggest that PF14476 proteins are internally duplicated relatives of SLATT proteins. Fusion of two related SLATT units is not excluded, however, because several SLATT families share the conserved arginine.

![Predicted structures of a plant PF14476 unit and a bacterial SLATT protein superpose with a TM-score of 0.62. Two bar charts under protein diagrams show that 14 of 14,287 microbial SLATT-like proteins and none of 85,722 scrambled sequences pass the PF14476 threshold, and that the arginines of the two plant units align in 394 of 441 pairings, against 23 after one unit is shuffled with its arginine held in place.](figures/ev-kinship-chart.svg)

**Fig. 2.** Land-plant PF14476 proteins weakly resemble microbial SLATT proteins and appear to contain two related units. (a) The predicted second unit of a peach PF14476 protein (orange, AlphaFold DB M5X531) is superposed on a predicted bacterial SLATT protein (gray, AlphaFold DB C7N251). The TM-score is 0.62, normalized by the bacterial protein’s length. Unaligned parts are pale. Such helical folds are common, and a BAR domain scores 0.73 on the other unit. (b) Of 14,287 SLATT-like proteins (hits to microbial SLATT profiles), 14 single-unit proteins narrowly pass the 25-bit profile threshold for PF14476 membership, whereas none of 85,722 scrambled controls (reversed or shuffled SLATT-like sequences) do. (c) Each predicted structural unit of PF14476 has a conserved arginine (R). These arginines align in 394 of 441 pairings of intact first and second units from 21 representative proteins, compared with 23 of 441 control pairings in which the sequence of one unit was shuffled with its arginine held in place.

**Limitations.** The weak sequence similarity could reflect convergence between two-helix membrane proteins rather than shared ancestry. The link was not confirmed by a stricter test, a prokaryotic genome search, or profile–profile comparisons.

- **Data:** Metagenomic protein clusters; Pfam-A protein families; Published plant orthogroups
- **Inputs:** The search covered 1,939,222,789 proteins from genomes and metagenomes, each representing a cluster at 50% identity, and used family profiles from Pfam-A 38.2. The aligned units came from the 21 PF14476 seed sequences and, separately, from one sequence in each of 83 plant families. Published orthogroups [2] gave the species distribution. The independent analysis used Pfam 39.0 seed sequences and family members from AlphaFold DB.
- **Method:** Proteins were searched with HMMER hmmsearch (E ≤ 10, bias filter off), using a profile of each plant unit and two microbial profiles, one built from 76 bacterial SLATT_4 proteins and the other from 17 giant-virus proteins. The cluster of SLATT_4 proteins was chosen afterward because its profile retrieved the most plant members (208 of 933), whereas profiles of 381 control clusters retrieved none. Hits to either microbial profile at E ≤ 0.001, other than plant members, were counted as SLATT-like. Their expected overlap with hits to the plant-unit profiles at E ≤ 0.001 (the stricter test) was specified in advance, whereas the PF14476 threshold criterion was not. A match had to pass both the sequence and the domain gathering thresholds and was then compared with all 30,134 Pfam profiles. The size-matched controls were weaker hits that were similar in length and hydrophobicity but did not match PF14476 or a Pfam SLATT family. Each SLATT-like sequence was scrambled once by reversal and five times by shuffling within 20-residue windows. The plant units were aligned with a custom program, and control alignments were made after shuffling one unit.
- **Outputs:** Each protein received a PF14476 bit score, and each set was summarized by its best score and number of matches. Each pair of units was scored for alignment of the conserved arginines (R163 and R336 of At4g04480).

### E2. Public transcriptomes connect PF14476 to immune responses, showing that microbes induce half of its genes in *Marchantia* and rapidly induce both of its genes in *Arabidopsis*.

In reanalyzed infection transcriptomes of the liverwort *Marchantia polymorpha* [3], five of the ten PF14476 genes were induced by both the oomycete *Phytophthora palmivora* and the bacterium *Pseudomonas syringae*, compared with 3.3% of all genes (Fig. 3a). In other published data, the coiled-coil domain of the immune receptor MpCNL1 induced the same five genes without a pathogen. The link to immunity extends to *Arabidopsis*, where the family member *At4g22030* is a core response gene in pattern-triggered immunity [4]. In reanalyzed bulk RNA-seq of leaves [5], this gene and its paralog, *At4g04480*, were induced within 30 minutes of infiltration with effector-free *Pseudomonas fluorescens* (log2 fold changes 8.0 and 9.15, respectively; Fig. 3b). They were the 25th and 3rd most strongly induced of 25,320 genes. When the bacteria delivered an effector that the plant recognizes, AvrRpm1 or AvrRpt2, both genes stayed more highly expressed than with effector-free bacteria (six- to eightfold with AvrRpt2 at 4 and 8 hours). In tissue undergoing hypersensitive cell death [6], both genes were induced 1 hour after inoculation with *P. syringae* carrying AvrRpm1. At 4 hours, when death becomes visible, only *At4g22030* was still significantly induced, and at 6 hours neither was. Both *Arabidopsis* genes are thus induced early in the immune response.

![Two bar charts show that an oomycete and a bacterium both induce 5 of 10 Marchantia PF14476 genes, against 3.3% of all genes, and that bacteria induce the Arabidopsis genes At4g04480 and At4g22030 within 30 minutes, with log2 fold changes of 9.15 and 8.0 over time zero that rank 3rd and 25th of 25,320 genes.](figures/ev-induction-chart.svg)

**Fig. 3.** Public transcriptomes show that microbes induce PF14476 family genes in two land plants. (a) In the liverwort *Marchantia*, the oomycete *Phytophthora palmivora* and the bacterium *Pseudomonas syringae* both induced 5 of 10 PF14476 genes, compared with 512 of all 15,627 genes analyzed (control). Nine of these ten genes lie in one tandem array. (b) In *Arabidopsis* leaves, effector-free *Pseudomonas fluorescens* induced *At4g04480* and *At4g22030* within 30 minutes of infiltration, with log₂ fold changes of 9.15 and 8.0, respectively, relative to time zero. Genes are ranked by strength of induction. This experiment lacks a buffer-only control.

**Limitations.** Induction could reflect a generic immune response rather than a SLATT-like role in cell death. The flagellin peptide flg22 induces both *Arabidopsis* genes without killing cells, whereas neither was induced in two hybrid-necrosis lines.

- **Data:** Marchantia infection transcriptome tables; Arabidopsis immunity RNA-seq (D4); SRA sequencing runs
- **Inputs:** The *Marchantia* infection tables (dataset SD03 of [3]) covered 15,627 distinct genes. Other *Marchantia* datasets covered induced expression of the MpCNL1 domain (PMC11218826), cutting (SRP360211), chitin treatment (SRP415500), and crushing (SRP478326). The main *Arabidopsis* data came from Col-0 leaves infiltrated with *P. fluorescens* Pf0-1 (six samples per condition) [5] and from a cell death time course (SRP362867) [6]. Other *Arabidopsis* datasets covered the hybrid-necrosis lines DM1/DM2d and DM6/DM7 (SRP490875), RCY1-mediated antiviral cell death (SRP222257), autoimmune *cbp60b;c;d;e;f* seedlings (SRP710401), and virulent *P. syringae* DC3000 (PMC10069772, PMC10242710, PMC13103434).
- **Method:** This exploratory reanalysis used published differential-expression calls and, for some datasets, counts made from the reads. A gene was counted as induced by *Phytophthora* if its expression rose twofold (adjusted *P* cutoff 0.05) at 2, 3, and 4 days. The tandem array and the lone remaining gene were also analyzed as two loci. Expression in discs from hand-infiltrated *Arabidopsis* leaves was measured relative to time zero, and the response to each effector was calculated by subtracting the log2 fold change for the effector-free strain. In dying tissue, a significant change from MgCl₂ mock infiltration required an FDR below 0.05 and an absolute log2 fold change above 2.
- **Outputs:** Each *Marchantia* gene was scored for induction by each microbe. Fold changes, ranks, or read counts were recorded for each *Arabidopsis* gene, treatment, and time point.

### E3. Proteomic data from *Marchantia* show the product of one microbe-induced PF14476 gene at low abundance in a chloroplast fraction, but targeting predictions are divided between chloroplasts and mitochondria.

To act on a chloroplast membrane, as the immune receptor NRG1 does [7], PF14476 proteins would have to reach the chloroplast. In a published proteome of isolated *Marchantia* chloroplasts [8], one family member, Mp5g17910, was present in all three replicates, with 3–7 peptides in each. This protein is encoded by one of the five PF14476 genes that both *Phytophthora* and *Pseudomonas* induce. Some sequence features also favor the chloroplast. Family members begin with a putative organellar targeting sequence, and Pfam lists them as predicted chloroplast proteins, under the description “Petal formation-expressed.” In one motif analysis, 49% of 216 members had a site for cleavage of the targeting sequence in the chloroplast stroma, compared with 17% of experimentally identified plastid proteins and 5% of mitochondrial proteins. Targeting predictors disagree, however: the SUBA5 consensus assigns both *Arabidopsis* members to the plastid, whereas TargetP 2.0 assigns both to the mitochondrion. A custom predictor is similarly divided, placing 79% of 897 full-length members in the chloroplast but Mp5g17910 itself in the mitochondrion. Overall, the proteome and the cleavage sites support the chloroplast prediction, but mitochondrial or dual targeting remains possible.

**Limitations.** The protein could be a contaminant, because its abundance in the chloroplast fraction resembled that of mitochondrial and cytosolic proteins. Other PF14476 proteins went undetected in compiled organelle proteomes [2][8] and even in *Botrytis*-infected leaves.

- **Data:** Marchantia chloroplast proteome (D5); UniProt protein records; Compiled crop plastid proteomes
- **Inputs:** The *Marchantia* chloroplast proteome [8] comprised three replicates and included Mp5g17910 (UniProt A0A2R6WJB6, 449 residues). Further searches used published organelle orthogroups [2] and compiled plastid proteomes of *Arabidopsis*, tomato, maize, rice, and wheat [8]. Predictions for the *Arabidopsis* proteins At4g04480 and At4g22030 came from published studies (PMC13777429, PMC8838453), and the motif analysis covered 216 family members.
- **Method:** Family members were sought in published mass spectrometry tables and organelle orthogroups, and targeting predictions were compared for the *Arabidopsis* proteins. The stromal cleavage motif, [IVCTN][RKN][AC][ASTV], was counted in family members and in experimentally identified plastid and mitochondrial proteins. The custom predictor classified targeting sequences by logistic regression on the composition of the first 50 residues. Its training set, drawn from reviewed Swiss-Prot entries for land plants, included 2,448 chloroplast and 768 mitochondrial transit peptides.
- **Outputs:** The proteome gave a peptide count for each replicate and an overall abundance rank. Each predictor gave a compartment for each protein, and the motif analysis gave a frequency for each protein set.

## Validation

_None._

## Follow-ups

*If land-plant PF14476 proteins are internally duplicated relatives of bacterial SLATT membrane proteins…*

### Q1. Does a nucleotide signal, such as chloroplast ppGpp, cause PF14476 proteins to breach a membrane?

Kinship with SLATT suggests that plants and bacteria may control their membrane-breaching defenses in similar ways. Some prokaryotes encode predicted pores beside enzymes that make nucleotide signals [1], and a cyclic nucleotide widens the bacterial antiviral pore Cap1 [9]. For PF14476, one candidate signal is the bacterial stress nucleotide ppGpp, which also occurs in chloroplasts and rises in wounded plants [10]. Control by ppGpp could mean that infection induces these proteins but the chloroplast’s own state determines whether they open.

### Q2. Do PF14476 proteins breach only a few chloroplasts, releasing immune signals without killing the cell?

Membrane damage that would kill a bacterium might serve as an alarm in a cell with chloroplasts to spare. Animal cells can survive permeabilization of a minority of mitochondria [11], and infected human cells can use sublethal mitochondrial death signaling for defense [12]. A flagellin peptide induces both *Arabidopsis* PF14476 genes, yet cells survive, perhaps because only a few chloroplasts leak calcium or reactive oxygen. An answer could show that the number of chloroplasts breached determines whether a cell signals or dies.

## Data sources

### D1. Pfam family PF14476

Land-plant protein family profile used to score microbial SLATT-like proteins

- [PF14476](https://www.ebi.ac.uk/interpro/entry/pfam/PF14476/)

### D2. Arabidopsis family proteins

The two *Arabidopsis* members, At4g04480 and At4g22030 (O65451 also includes the neighboring F-box gene At4g22035)

- [Q9XEC5](https://www.uniprot.org/uniprotkb/Q9XEC5)
- [O65451](https://www.uniprot.org/uniprotkb/O65451)

### D3. Marchantia infection tables

*Marchantia* gene expression after oomycete, bacterial, and fungal infection

- [PMC12890914](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890914/)

### D4. Arabidopsis immunity RNA-seq

*Arabidopsis* leaf expression after recognized effectors, in dying tissue, and hybrid-necrosis lines

- [PMC7514072](https://pmc.ncbi.nlm.nih.gov/articles/PMC7514072/)
- [SRP362867](https://www.ncbi.nlm.nih.gov/sra/?term=SRP362867)
- [SRP490875](https://www.ncbi.nlm.nih.gov/sra/?term=SRP490875)

### D5. Marchantia chloroplast proteome

Proteins detected by mass spectrometry in isolated *Marchantia* chloroplasts, three replicates

- [PMC13419835](https://pmc.ncbi.nlm.nih.gov/articles/PMC13419835/)
- [A0A2R6WJB6](https://www.uniprot.org/uniprotkb/A0A2R6WJB6)

### D6. Plant organelle protein atlas

Plastid and mitochondrial orthogroups across algae and land plants

- [PMC11135702](https://pmc.ncbi.nlm.nih.gov/articles/PMC11135702/)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [AF-M5X531](https://alphafold.ebi.ac.uk/entry/M5X531)
- [AF-C7N251](https://alphafold.ebi.ac.uk/entry/C7N251)

## References

1. Burroughs et al. 2015, Nucleic Acids Research. “Comparative genomic analyses reveal a vast, novel network of nucleotide-centric systems in biological conflicts, immunity and signaling.” Defined SLATT domains as predicted membrane effectors, with two-unit forms in bacteria and *Micromonas*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4678834/)
2. Raval et al. 2024, PLoS Biology. “A molecular atlas of plastid and mitochondrial proteins reveals organellar remodeling during plant evolutionary transitions from algae to angiosperms.” The study inferred plastid and mitochondrial orthogroups from experimental organelle proteomes across Archaeplastida and traced their gains, notably at the green lineage origin and land transition. [Link](https://doi.org/10.1371/journal.pbio.3002608)
3. El Mahboubi et al. 2026, Proceedings of the National Academy of Sciences. “Plant–fungi interactions in *Marchantia polymorpha* are associated with horizontal gene transfer and terpene metabolism.” Profiling *Marchantia polymorpha* Tak-1 infected by *Colletotrichum nymphaeae* found most responsive genes also responded to *Phytophthora palmivora* (80% up) and fewer to *Pseudomonas syringae* (57% up). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890914/)
4. Bjornson et al. 2021, Nature Plants. “The transcriptional landscape of *Arabidopsis thaliana* pattern-triggered immunity.” Characterized the transcriptional landscape of pattern-triggered immunity in *Arabidopsis thaliana*. [Link](https://doi.org/10.1038/s41477-021-00874-5)
5. Saile et al. 2020, PLoS Biology. “Two unequally redundant "helper" immune receptor families mediate *Arabidopsis thaliana* intracellular "sensor" immune receptor functions.” Time-resolved RNA-seq of Col-0 and helper NLR mutants infiltrated with *Pseudomonas fluorescens* Pf0-1 delivering AvrRpm1, AvrRpt2, or AvrRps4 sampled 0.5, 4, and 8 hours post infection. [Link](https://doi.org/10.1371/journal.pbio.3000783)
6. Salguero-Linares et al. 2022, Molecular Plant. “Robust transcriptional indicators of immune cell death revealed by spatiotemporal transcriptome analyses.” Spatiotemporal transcriptome profiling of *Arabidopsis* tissue undergoing pathogen-triggered hypersensitive cell death versus surrounding cells defined 13 robust death markers, including an AAA-ATPase reporter. [Link](https://doi.org/10.1016/j.molp.2022.04.010)
7. Ibrahim et al. 2026, Science 392:499 (preprint, bioRxiv 2024). “A helper NLR channels organellar calcium to trigger plant immunity.” Activated NRG1 accumulated at the chloroplast envelope and channeled stromal calcium into the cytosol. [Link](https://doi.org/10.1101/2024.09.19.613839)
8. Raval et al. 2026, bioRxiv. “Rapid plastid isolation reveals the chloroplast proteome and structures of the chlororibosome large subunit and RuBisCO in *Marchantia polymorpha*.” Isolating *Marchantia polymorpha* plastids and profiling their proteome identified 1337 nuclear-encoded proteins with high confidence, alongside cryo-EM structures of the chlororibosome large subunit and RuBisCO. [Link](https://doi.org/10.64898/2026.07.14.738477)
9. Majumder et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “Cap1 forms a cyclic tetra-adenylate-induced membrane pore during the type III-A CRISPR-Cas immune response.” Binding of cyclic tetra-adenylate widened the pore of the CRISPR effector Cap1, whose activation depolarized the bacterial membrane, arrested growth, and halted the viral lytic cycle. [Link](https://doi.org/10.1101/2025.11.13.688252)
10. Takahashi et al. 2004, Proceedings of the National Academy of Sciences. “Identification of the bacterial alarmone guanosine 5′-diphosphate 3′-diphosphate (ppGpp) in plants.” The bacterial alarmone ppGpp was identified in plant chloroplasts, and its levels in plants rose after wounding, other stresses, and treatment with the hormone jasmonic acid. [Link](https://doi.org/10.1073/pnas.0308555101)
11. Ichim et al. 2015, Molecular Cell. “Limited Mitochondrial Permeabilization Causes DNA Damage and Genomic Instability in the Absence of Cell Death.” Under stress, a minority of a cell’s mitochondria underwent outer membrane permeabilization, causing limited caspase activation that damaged DNA but did not kill the cell. [Link](https://doi.org/10.1016/j.molcel.2015.01.018)
12. Brokatzky et al. 2019, The EMBO Journal. “A non‐death function of the mitochondrial apoptosis apparatus in immunity.” In human epithelial cells, viral, bacterial, and protozoan pathogens triggered sublethal mitochondrial apoptosis signaling, which promoted cytokine secretion and helped restrict intracellular bacteria. [Link](https://doi.org/10.15252/embj.2018100907)

## Related conjectures

- [166. Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin](../../07-cellular-complexity/166-plant-inflammasome-like-module/conjecture.md)
- [223. A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF](../../07-cellular-complexity/223-a-possible-carf-relative-in-eukaryotes/conjecture.md)
- [317. Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET](../../07-cellular-complexity/317-het-domains-in-bacteria/conjecture.md)
- [278. Bacterial defense proteins may use ADAR1-like domains to sense viral Z-DNA](../../07-cellular-complexity/278-bacterial-z-like-domains/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/217

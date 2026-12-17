---
id: 317
title: "Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Immunity and defense", "Enzymes and metabolism", "Protein structure", "Antiviral defense", "Immunity", "Eukaryote origins", "Microbiology", "Immunology", "antiphage defense", "heterokaryon incompatibility", "TIR domains", "Bacteria of at least five phyla, mostly metagenomes; fungi", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures"]
related: [92, 145, 278, 166]
version: 1
released_at: "2026-12-17T16:22:11Z"
source: "https://conjectures.claude.com/genome-gazing/317"
---

# 317. Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET

## Teaser

One large clade of bacterial HET domains is often encoded near Thoeris antiphage genes and retains the glutamate that TIR enzymes use to cleave NAD+.

## Significance if true

When incompatible fungal strains fuse, proteins with a heterokaryon incompatibility (HET) domain can kill the fused cell. This domain also occurs in bacteria, where its activity is unknown. If the conjecture is correct, HET in some of these bacteria would act as an enzyme that cleaves NAD+ to assist Thoeris, a defense system against phages. This bacterial enzyme could in turn help reveal how HET kills fungal cells. More broadly, HET would join gasdermins among domains shared by fungal self-recognition and bacterial immunity.

## Summary

The HET domain of fungi such as *Podospora anserina* [1] is thought to be a distant relative of the Toll/interleukin-1 receptor (TIR) domain [2][3]. TIR enzymes act in type I Thoeris, where phage infection triggers them to cleave NAD+ and make a signal [4][5]. This signal binds the SLOG domain of an effector protein, which then depletes NAD+ and aborts the infection [4][6] (Fig. 1a). Bacterial genomes and metagenomes now reveal a HET family in which one large clade is often encoded near Thoeris or other SLOG-domain effectors. Such effectors occurred at 71 of 97 HET loci in this clade and its close relatives, compared with 11 of 68 elsewhere in the family (Fig. 1b). Over half of these effectors belong to type III rather than type I Thoeris. Moreover, nearly all HET domains at these loci retain the catalytic glutamate of TIR enzymes, and predicted structures place it in a TIR-like active site. HET proteins of the large clade may therefore aid Thoeris defense by cleaving NAD+, either to make a signal or to deplete NAD+ directly (Fig. 1a).

![Aligned pathways show a TIR enzyme cleaving NAD+ in type I Thoeris and, dashed, the proposal that bacterial HET cleaves NAD+ to make a signal or to deplete NAD+ directly, above bars showing that HET genes often lie near effector genes and that the predicted HET active site is TIR-like.](figures/figure.svg)

**Fig. 1.** Some bacterial homologs of the fungal heterokaryon incompatibility (HET) cell-death domain may cleave NAD+ in Thoeris antiphage defense. (a) In type I Thoeris, Toll/interleukin-1 receptor (TIR) enzymes cleave NAD+ to make a signal that binds the SLOG domain of an effector, which then depletes NAD+. Nearly all bacterial HETs retain the catalytic glutamate (Glu) of TIR enzymes, and some may make a signal or deplete NAD+ directly. Dashes mark proposals or predictions, and bacterial gene order is illustrative. (b) Thoeris or other SLOG-domain effectors, over half of them from type III Thoeris, are encoded within four genes of 71 of 97 HETs in one large clade and its close relatives, compared with 11 of 68 other bacterial HETs. (c) In the predicted structure of *Psychromarinibacter halotolerans* HET, five of six conserved residues match the active site of the TIR enzyme SARM1, whereas eight non-TIR α/β control proteins each match at most one of the six.

## Outcome

_None._

## Evidence

### E1. In bacterial genomes and metagenomes, HET is often encoded near a Thoeris or other SLOG-domain effector, mostly within one large HET clade.

A genome survey found one HET family in at least five phyla, adding to earlier reports of bacterial HET genes [3][7][8]. At about half of 165 loci from this family, a permissive Pfam search detected a SLOG-domain effector within four genes of HET. At 46 of these 82 loci the effector was ThcA of type III Thoeris, whose signal remained uncharacterized in a 2025 survey [9], and in most of the rest it was ThsA of type I. Pairings with an effector were much more common in one large HET clade and its close relatives (71 of 97 loci) than elsewhere in the family (11 of 68 loci; Fig. 2b). Because related loci are not independent, each HET lineage was also counted only once, with random windows far from HET as the control. Depending on the scoring, effectors accompanied HET in 4 or 5 of 17 lineages but appeared in the random windows of at most 1 of 29 long HET-bearing contigs (*P* = 0.0045–0.02). To test whether the genomes are simply rich in Thoeris throughout, HET loci and random windows were then compared on a subset of these contigs. Effectors occurred at 12 of 21 HET loci but in none of 55 random windows (*P* = 0.001; Fig. 2a). On these contigs, Thoeris genes are therefore concentrated near HET.

![Below a contig with a HET locus and a distant random window, bars show an effector gene at 12 of 21 HET loci against 0 of 55 windows, and stacked bars show one at 71 of 97 loci in the large HET clade and its close relatives against 11 of 68 in the rest of the family.](figures/ev-neighbours-chart.svg)

**Fig. 2.** Bacterial HET is often encoded near a Thoeris or other SLOG-domain effector, mostly within one large clade. The illustrative map shows a HET locus, spanning four genes on either side of HET, and a random window, a 20-kb control region centered at least 30 kb from HET. (a) Effectors were detected at 12 of 21 HET loci (57%) but in none of 55 random windows on the same long contigs (at least 70 kb). (b) Effectors were detected at 71 of 97 loci in the large clade and its close relatives, compared with 11 of 68 elsewhere in the HET family.

**Limitations.** Proximity does not establish a role in Thoeris, because HET could be a passenger or kill cells independently. Effectors accompanied HET in only five of 17 lineages, short of the six required for support.

- **Data:** JGI; ENA; Logan (SRA); GTDB; NCBI
- **Inputs:** Genome and metagenome proteins, clustered at 50% identity, with representatives of at least 243 amino acids. The main set was 165 HET-bearing contigs (162 distinct proteins) in 26 lineages. Controls were 68 random windows on 29 HET-bearing contigs of at least 70 kb. The long-contig comparison used 21 of these contigs and 55 of the windows, and its 21 HET loci came from a mostly separate set of 57. The first GTDB count (release 232) used 37 HET genes, some also in the main set, and 400 genomes with an effector but no HET, one per genus. The second followed homologs (at least 30% identity) of genes lying within four genes of an effector into other genera.
- **Method:** HET was identified with HMMER and a full-length bacterial profile. A custom program classified neighboring genes and random 20-kb windows, centered at least 30 kb from HET, by Pfam 38.2 matches (E ≤ 0.001). HET loci in the long-contig comparison were annotated separately, at gathering thresholds. Genes with a SLOG domain (LD_cluster3, LD_cluster2, STALD or, in the fifth positive lineage, LSDAT) were counted as effectors, although ThcA may instead activate a nuclease domain of ThcB4 [10]. Lineages (supported clades or sequence clusters) were compared with windows by a one-sided Fisher’s test, excluding loci truncated by contig ends. This test, the window sampling and scoring, and the defense-gene prediction were specified in advance, but the six-lineage threshold was chosen when the control result and overall counts were known. The clade comparison and the long-contig sign test (two-sided, across 20 replicons) were exploratory. The preprint of a Thoeris census [9] lists TIR sequences matching those at four HET loci without naming HET.
- **Outputs:** Presence of effector and TIR genes within four genes, per HET locus and per random window, and presence of effectors per lineage.

### E2. Gene trees and sequence comparisons suggest that HET has paired with Thoeris genes repeatedly, rather than only once in a common ancestor.

The history of the HET–Thoeris pairing was traced in type III Thoeris, whose two core genes encode the SLOG-domain protein ThcA and the large TIR protein ThcB4 [10]. On a tree of these core genes from 132 loci, HET was patchily distributed, requiring at least 12 gains or losses by parsimony. Such patchiness could arise from one ancestral pairing followed by vertical descent and losses, in which case similar HET genes should still lie beside similar core genes. This expectation was usually met among near-identical loci, but four comparisons between lineages found closely related HET proteins (73–83% identical) encoded beside distantly related core proteins (28–55% identical). These discrepancies require at least three new pairings, in which either HET or the core genes moved. Separate HET and core-gene trees built from 32 loci also conflicted: although the two trees agreed more than expected by chance, reconciling them took at least 13 subtree prune-and-regraft moves. Vertical descent and gene loss alone therefore cannot explain the distribution of HET among these loci.

**Limitations.** Repeated pairing does not establish that HET and Thoeris share a function. All HET-containing loci came from targeted searches, whereas none of 93 type III Thoeris loci from a genome survey had intact HET.

- **Data:** Thoeris locus protein sequences; HET protein sequences
- **Inputs:** ThcA and ThcB4 sequences from 132 type III Thoeris loci, 33 of them with HET. The tree comparison and 496 pairwise comparisons of identity used 32 of the loci with HET.
- **Method:** Sequences were aligned with MAFFT and FAMSA and trimmed, and trees were inferred with IQ-TREE under two substitution models (LG+G4 and LG+C20+F+G4). Branches were collapsed if SH-aLRT support was below 80 or ultrafast bootstrap support was below 95 (90 and 99 in the stricter analysis). Gains and losses were counted by parsimony, and new pairings were assessed from pairwise identities and from the prune-and-regraft distance between the trees.
- **Outputs:** Identities per pair of loci, and minimum numbers of gains or losses, new pairings and prune-and-regraft moves.

### E3. Protein alignments show that the bacterial HET family broadly retains active-site residues of NAD+-cleaving TIR enzymes, including the catalytic glutamate.

Bacterial HET was aligned with TIR or TIR-like domains known to cleave NAD+, including those of the animal proteins TEP1 [11][12] and SARM1. Like fungal HET [13], the bacterial family conserves a glutamate (Glu186), which corresponds to the catalytic residue of SARM1. This glutamate is present in nearly every sequence, in the large Thoeris-associated clade and its close relatives (96 of 97) as well as elsewhere in the family (66 of 68). In all, six conserved HET residues map to the active site of TIR enzymes, and SARM1 shares five of them, whereas TEP1 shares fewer. Two of the six bear on whether HET would convert NAD+ into a cyclic signal or simply deplete it. One, a tryptophan, is needed by bacterial TIR enzymes to make cyclic products [5] but also occurs in SARM1, which mainly hydrolyzes NAD+. The other, an arginine, is typical of NAD+-depleting TIR enzymes in the antiphage system CBASS but also occurs in ThsB, which makes the Thoeris signal in *Bacillus cereus* [4]. The alignment therefore fits NAD+ cleavage by HET but does not distinguish signaling from depletion.

**Limitations.** HET could be a sensor or adaptor rather than an enzyme, because many TIR-like domains are noncatalytic. The 18 alignment positions compared here did not predict the measured activity of eukaryotic TIR domains [14].

- **Data:** Bacterial HET alignment; Eukaryotic TIR activity data; ThcA sequences
- **Inputs:** An alignment of the bacterial HET family, numbered by reference protein A0ABV7GLV8, in which the six conserved residues are Ser44, Tyr45, Asp115, Arg180, Trp182 and Glu186. Comparators were the SARM1 TIR domain, the bacterial enzyme AbTir, CBASS TIR effectors, *Bacillus cereus* ThsB, the DUF4062 domain of TEP1 and 154 eukaryotic TIR domains with measured activity. The ligand-pocket comparison used 131 ThcA sequences and 15 type III Thoeris lineages with HET.
- **Method:** HET was aligned with TIR enzymes at 18 positions chosen from ligand contacts in AbTir and SARM1. Prediction of activity from these positions was scored, for 138 of the eukaryotic domains, by the area under the receiver operating characteristic curve (AUC). Substitutions at 14 ThcA pocket residues were counted between each lineage with HET and its nearest locus without HET, with equally diverged pairs lacking HET as controls.
- **Outputs:** Active-site residues per protein family, the AUC for predicted activity and ThcA pocket substitutions per lineage.

### E4. Structure predictions bring these conserved HET residues together in an arrangement that resembles the active site of the TIR enzyme SARM1.

To test for a TIR-like active site, the predicted structure of HET from the marine bacterium *Psychromarinibacter halotolerans* was superposed on the solved structure of the SARM1 TIR domain, which cleaves NAD+. Of the six conserved HET residues that align with the active site of TIR enzymes, five coincided with identical SARM1 residues, with Glu186 overlapping the catalytic Glu642 of SARM1 (Fig. 1c). By contrast, eight non-TIR α/β proteins each matched at most one of the six (Fig. 1c). In overall fold, however, the eight non-TIR proteins resembled SARM1 about as closely as HET did (TM-scores of 0.54–0.67, compared with 0.56 for HET). The evidence for a TIR-like active site in bacterial HET therefore lies in the matching residues rather than in the overall fold.

**Limitations.** A predicted active site alone does not show that bacterial HET cleaves NAD+. Structure predictions showed no docking of HET with Thoeris proteins from the same locus (0 of 33 pairs), although this test was weak.

- **Data:** Predicted protein structures; PDB; AlphaFold DB
- **Inputs:** Predicted structures of *Psychromarinibacter halotolerans* HET and three bacterial homologs, and the SARM1 TIR structure (PDB 7NAK). Co-folding used 33 pairs of HET and Thoeris proteins encoded at the same locus.
- **Method:** HET structures were predicted from single sequences with ESMFold2 and superposed on the SARM1 TIR domain with TM-align. The TM-score of HET is normalized by the length of this domain (140 residues). Sequence profiles were compared with HHsearch against PDB100 (May 2023) and with HHalign. Protein pairs were co-folded with ESMFold2, without alignments, and assessed for docking.
- **Outputs:** TM-scores and active-site residue correspondences per model, and presence or absence of predicted docking per protein pair.

## Validation

_None._

## Follow-ups

*If some bacterial HET domains cleave NAD+ in Thoeris antiphage defense…*

### Q1. Do different fungal HET proteins kill through a shared receptor for an NAD+-derived messenger?

Fungi may reject incompatible strains by using intracellular alarms resembling those of bacterial and plant immunity. Like bacterial HET, fungal HET retains the catalytic glutamate of TIR enzymes, which in plants can make signals that bind a separate receptor [15]. HET might simply deplete NAD+, but in *Podospora anserina*, mutations that suppress incompatibility also suppress killing by an overexpressed HET domain [16], hinting at a downstream pathway. A shared receptor could explain how diverse recognition proteins trigger the same death response.

### Q2. Does bacterial HET provide a backup when phages block the Thoeris TIR enzyme or its signal?

Immune systems may keep seemingly redundant enzymes because a virus cannot easily disable them all. Phage proteins can sequester a signal that activates bacterial Thoeris [17] or inhibit the TIR enzyme of another defense system [18] in *Bacillus subtilis*. HET, at most a distant relative of TIR, might escape such inhibitors or deplete NAD+ directly, leaving no signal to sequester. An answer could explain why HET seems to have paired repeatedly with Thoeris systems that already have a TIR protein.

## Data sources

### D1. Pfam HET family

Profile of the fungal HET domain, which also matches the bacterial proteins

- [PF06985](https://www.ebi.ac.uk/interpro/entry/pfam/PF06985/)

### D2. SARM1 TIR structure

Solved SARM1 TIR domain used to superpose predicted bacterial HET models

- [7NAK](https://www.rcsb.org/structure/7NAK)

### D3. Cultured HET carriers

Genomes of five cultured marine bacteria carrying bacterial HET, including *Psychromarinibacter halotolerans*, *Algirhabdus cladophorae*, and *Poseidonibacter* strain A1R12, and the sequencing run of a crop-root isolate

- [GCF_042647705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042647705.1/)
- [GCF_018861145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018861145.1/)
- [GCF_003318235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003318235.1/)
- [GCF_032922545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032922545.1/)
- [GCF_044772865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044772865.1/)
- [SRR31386517](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31386517)

### D4. Metagenome HET loci

Metagenome-assembled genomes where HET lies next to Thoeris genes, classified by GTDB as *Paucimonas* and *Ferruginibacter* (labeled Burkholderiales bacterium and *Chitinophaga pinensis* at NCBI)

- [GCA_016177875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016177875.1/)
- [GCA_943373145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943373145.1/)

### D5. Reference HET protein

Reference bacterial HET protein carrying the conserved catalytic-site glutamate

- [A0ABV7GLV8](https://www.uniprot.org/uniprotkb/A0ABV7GLV8)

## References

1. Clavé et al. 2024, PLoS Genetics. “het-B allorecognition in *Podospora anserina* is determined by pseudo-allelic interaction of genes encoding a HET and lectin fold domain protein and a PII-like protein.” Characterized the het-B locus of *Podospora anserina* and named a predicted β-sheet-rich domain behind HET (HAD), found only in filamentous fungi. It suggested that HET and TIR might share a mode of action. [Link](https://doi.org/10.1371/journal.pgen.1011114)
2. Uehling et al. 2017, PLoS Pathogens. “Do fungi have an innate immune response? An NLR-based comparison to plant and animal immune systems.” Reviewing fungal NLRs, it reported homology between the fungal HET domain and TIR, and framed NLR-controlled vegetative incompatibility as part of a putative fungal innate immune system. [Link](https://doi.org/10.1371/journal.ppat.1006578)
3. Dyrka et al. 2014, Genome Biology and Evolution. “Diversity and Variability of NOD-Like Receptors in Fungi.” Surveying 198 fungal genomes for NLRs, remote-homology searches linked the HET domain of *Podospora* HET-e1 to bacterial and animal TIR domains across roughly 100 residues. [Link](https://doi.org/10.1093/gbe/evu251)
4. Ofir et al. 2021, Nature. “Antiviral activity of bacterial TIR domains via immune signalling molecules.” Phage infection triggered Thoeris TIR-domain proteins to produce a cyclic ADP-ribose isomer that activated ThsA, which depleted NAD and caused abortive infection. [Link](https://doi.org/10.1038/s41586-021-04098-7)
5. Manik et al. 2022, Science. “Cyclic ADP ribose isomers: Production, chemical structures, and immune signaling.” Determined that TIR-domain NAD+ hydrolysis yields O-glycosidically cyclized cADPR isomers, with 3′cADPR a potent activator of Thoeris ThsA antiphage effector proteins. [Link](https://doi.org/10.1126/science.adc8969)
6. Ka et al. 2020, Nature Communications. “Structural and functional evidence of bacterial antiphage protection by Thoeris defense system via NAD+ degradation.” Purified *Bacillus cereus* ThsB, a monomeric TIR-domain protein, did not cleave NAD+ or ribonucleotides in vitro, whereas ThsA rapidly hydrolyzed NAD+ to nicotinamide and ADPR. [Link](https://doi.org/10.1038/s41467-020-16703-w)
7. Naito et al. 2015, PNAS. “Minimal genomes of mycoplasma-related endobacteria are plastic and contain host-derived genes for sustained life within Glomeromycota.” Found four HET-domain genes in endobacteria of an arbuscular mycorrhizal fungus. [Link](https://doi.org/10.1073/pnas.1501676112)
8. Torres-Cortés et al. 2015, PNAS. “Mosaic genome of endobacteria in arbuscular mycorrhizal fungi: Transkingdom gene transfer in an ancient mycoplasma-fungus association.” Found a HET-domain gene in endobacteria of an arbuscular mycorrhizal fungus. [Link](https://doi.org/10.1073/pnas.1501540112)
9. Yirmiya et al. 2025, bioRxiv (since published in Cell, 2026, doi 10.1016/j.cell.2026.11.001). “Systematic discovery of TIR-based immune signaling systems in bacteria.” Scanning bacterial defense islands identified TIR-based antiphage systems with about 30 predicted effectors, verified 15 new systems, and found Thoeris types producing 2′cADPR or cADPR. [Link](https://doi.org/10.64898/2025.12.03.692087)
10. van den Berg et al. 2024, Cell Host & Microbe. “Bacterial homologs of innate eukaryotic antiviral defenses with anti-phage activity highlight shared evolutionary roots of viral defenses.” Described type III Thoeris in *Pseudomonas aeruginosa*, with core proteins ThcA and ThcB4, a putative nuclease effector domain in ThcB4, and no change in NAD+ during infection. [Link](https://doi.org/10.1016/j.chom.2024.07.007)
11. Osinski et al. 2026, bioRxiv. “TIR-like NADases act in bacterial immunity and the RNA vault.” Showed that the TIR-like DUF4062 domain cleaves NAD+ in a bacterial antiphage system and in human TEP1. [Link](https://doi.org/10.64898/2026.05.01.722283)
12. Oelerich 2024, doctoral thesis abstract, University of Cologne. “Cross-kingdom comparison of HeLo domains and characterisation of novel TIR-like NAD+ hydrolysing enzymes.” Reported earlier that a TIR-like domain of human TEP1 hydrolyzes NAD+, which required a catalytic glutamate. [Link](https://kups.ub.uni-koeln.de/73159/)
13. Wojciechowski et al. 2022, PLoS Computational Biology. “Exploring a diverse world of effector domains and amyloid signaling motifs in fungal NLR proteins.” Surveying fungal NLR N-terminal effector domains, the study described the HET domain as cell-death inducing with remote TIR homology and a conserved functional glutamate. [Link](https://doi.org/10.1371/journal.pcbi.1010787)
14. Hurieva et al. 2026, bioRxiv. “Conserved catalytic activity of immune TIR domains in animals.” Expressed 154 eukaryotic TIR domains in *Escherichia coli* and measured cyclic ADP-ribose isomers in lysates by LC-MS. [Link](https://doi.org/10.64898/2026.04.20.719644)
15. Huang et al. 2022, Science. “Identification and receptor mechanism of TIR-catalyzed small molecules in plant immunity.” Plant TIR proteins made two nucleotides, likely second messengers, whose receptor was a complex of PAD4 with EDS1, a protein required for signaling by TIR immune sensors. [Link](https://doi.org/10.1126/science.abq3297)
16. Paoletti and Clavé 2007, Eukaryotic Cell. “The Fungus-Specific HET Domain Mediates Programmed Cell Death in Podospora anserina.” Overexpressing the isolated HET domain of *het-E* killed *Podospora anserina* cells, and mutations that suppressed incompatibility suppressed this death, whereas inactivating the partner gene *het-C* did not suppress it. [Link](https://doi.org/10.1128/ec.00129-07)
17. Leavitt et al. 2022, Nature. “Viruses inhibit TIR gcADPR signalling to overcome bacterial defence.” Phage Tad1 proteins bound and sequestered the signaling molecule made by TIR proteins, leaving bacterial Thoeris defense inactive. [Link](https://doi.org/10.1038/s41586-022-05375-9)
18. Loyo and Grossman 2025, PLoS Genetics. “A phage-encoded counter-defense inhibits an NAD-degrading anti-phage defense system.” The Nip protein of phage Φ3T bound the TIR domain of *Bacillus subtilis* SpbK, inhibited its NAD+ cleavage, and blocked SpbK-mediated antiphage defense. [Link](https://doi.org/10.1371/journal.pgen.1011551)

## Related conjectures

- [92. Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain](../../03-splicing/092-one-codon-exons-in-fungal-het-genes/conjecture.md)
- [145. Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea](../../07-cellular-complexity/145-ppr-like-repeats-on-a-predicted-cyclase/conjecture.md)
- [278. Bacterial defense proteins may use ADAR1-like domains to sense viral Z-DNA](../../07-cellular-complexity/278-bacterial-z-like-domains/conjecture.md)
- [166. Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin](../../07-cellular-complexity/166-plant-inflammasome-like-module/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/317

---
id: 318
title: "A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Protists and algae", "DNA modification", "Genome rearrangement", "DNA/RNA binding", "Protein structure", "Marine", "DNA-binding and RNA-binding proteins", "Deaminases", "DNA-binding proteins", "Replication and repair", "Algae", "Molecular evolution", "DNA repair and mutagenesis", "cytidine deaminase", "uracil-DNA glycosylase", "zinc-finger array", "Marine pelagophyte algae Pelagomonas calceolata and Aureococcus anophagefferens", "Plants and algae", "Proteins", "Genes and RNA", "Evolution", "RNA reads", "Genomes", "Structures", "DNA reads"]
related: [44, 37, 283, 223]
version: 1
released_at: "2026-12-17T16:22:12Z"
source: "https://conjectures.claude.com/genome-gazing/318"
---

# 318. A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers

## Teaser

A single mRNA encodes a predicted deaminase, a uracil-DNA glycosylase and zinc fingers that may direct both enzymes to specific DNA sequences.

## Significance if true

B cells of the immune system damage their DNA in two steps: a deaminase converts cytosine to uracil, and a separate uracil-DNA glycosylase excises the uracil, leaving an abasic site. To build certain base editors, engineers have fused both kinds of enzyme to a DNA-binding module. If the conjecture is correct, a marine alga would make such a fusion naturally, with variable zinc fingers selecting the target. Targeted DNA damage of this kind would thus extend beyond animal immunity.

## Summary

Nucleic acid deaminases occur in diverse eukaryotes, including algae [1], and some are fused to DNA-binding domains or CCCH zinc fingers and have been proposed as possible DNA mutators [2]. Certain engineered C-to-G base editors [3] combine a deaminase and a DNA-binding domain with a third component, uracil-DNA glycosylase (UNG) [4], which excises uracil to leave an abasic site. Bulk RNA-seq of the alga *Pelagomonas calceolata* now reveals a similar combination: one spliced mRNA encodes zinc fingers, a predicted deaminase and UNG in a single reading frame (Fig. 1a). Two cultures express this mRNA well above background (2,621 sense reads compared with 24 antisense reads in one of them; Fig. 1b). The encoded UNG retains its catalytic residues, and the predicted active site of the deaminase is conserved in related genes from ocean metagenomes. The alga may therefore make a base editor–like protein whose zinc fingers direct cytosine deamination and uracil excision to specific DNA sequences, leaving abasic sites or breaks more often than base changes.

![The separate deaminase and UNG of a B cell and their fusion in an engineered base editor are lined up with one observed algal mRNA, whose proposed protein would bind target DNA, turn cytosine into uracil and excise it, above bars showing sense reads far above antisense reads in two cultures and few codon changes at the predicted active site in related genes.](figures/figure.svg)

**Fig. 1.** The marine alga *Pelagomonas calceolata* may make a base editor–like protein. (a) A deaminase and uracil-DNA glycosylase (UNG) are separate enzymes in immune B cells but are fused to a DNA binder in certain base editors. One spliced algal mRNA encodes a similar fusion, which may bind target DNA, deaminate cytosine, and excise the resulting uracil, although searches found no linked mutation pattern. Dashes mark the proposed protein and steps. (b) Sense reads of the fused gene outnumber antisense reads (control), which measure opposite-strand background, by 2,621 to 24 in culture G5Pe63 and 1,677 to 3 in RCC706. (c) In 459 wild gene fragments (about 100 alleles) of related genes (the expressed gene was not sampled), 0.3% of codons changed at the predicted deaminase active site (zinc ligands and catalytic glutamate). Among control codons, 3.2% changed elsewhere in the deaminase’s zinc-binding half and 5.2% elsewhere in the whole deaminase. The difference between the active site and the rest of the zinc-binding half was not significant (n.s.).

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq shows that two *P. calceolata* cultures express a spliced mRNA encoding zinc fingers, a predicted deaminase and UNG in one reading frame.

A reanalysis of the reference genome (strain RCC100) [5] identified three genes that fuse a predicted deaminase to UNG. In one of these fused genes, *1P04010*, an intron contains two stop codons, so only a spliced mRNA could encode the full-length protein. Public RNA-seq data revealed such an mRNA in two cultures, G5Pe63 and RCC706, whose alleles diverge considerably from the reference. In both cultures, a single reading frame (923 and 932 codons, respectively) encodes zinc fingers, the predicted deaminase, a small CW-type finger and UNG, in that order (Fig. 2a). The splice junction that links the deaminase to UNG was crossed by 58 reads in one culture and 46 in the other. For the gene as a whole, sense reads far outnumbered the antisense background, by 2,621 to 24 in G5Pe63 (594 to 7 distinct fragments) and by 1,677 to 3 in RCC706 (825 to 2; Fig. 2b). Expression in G5Pe63 was ordinary, at the 45th percentile of 91 random genes. Beyond these cultures, seawater RNA contained seven spliced fragments of similar alleles, and the gene is intact in the genome assembly of strain RCC986. Together, the reads and this assembly argue that the fusion is not an error of gene prediction.

![Splicing removes an intron with two stop codons from gene 1P04010 and joins zinc fingers, a predicted deaminase, a CW finger and UNG in one reading frame (923 codons in culture G5Pe63, 932 in RCC706), 58 and 46 reads cross the junction between the CW finger and UNG, and columns show sense RNA fragments far above the antisense control in G5Pe63 (594 to 7) and RCC706 (825 to 2).](figures/ev-transcript-chart.svg)

**Fig. 2.** Two *Pelagomonas calceolata* cultures express a spliced mRNA encoding zinc fingers, a predicted deaminase, a CW-type finger, and uracil-DNA glycosylase (UNG). (a) In the *1P04010* transcript, splicing removes an intron with two stop codons between the CW-type finger and UNG, joining all these domains in one reading frame. Stacked bars represent RNA-seq reads crossing the splice junction. Lengths are illustrative. (b) Reads with identical fragment ends count as one distinct fragment. Across the gene, sense fragments outnumber antisense fragments (control), which measure background from the opposite strand, by 594 to 7 in G5Pe63 and 825 to 2 in RCC706.

**Limitations.** A spliced mRNA does not establish protein production, which an upstream open reading frame and intron retention could limit. All three fused genes were nearly silent and covered by antisense RNA in strain RCC100.

- **Data:** Pelagomonas RNA-seq runs (D1); Pelagomonas genome and proteins (D2)
- **Inputs:** RNA-seq reads from G5Pe63 (SRR31810159), RCC706 (ERR3497224), RCC100 and seawater, and assembled transcripts of the fused genes. The reference assembly GCA_918797485.1 [5] and its fused genes *PECAL_1P04010* (CAH0364052.1), *PECAL_1P23220* (CAH0365861.1) and *PECAL_4P23270* (CAH0375010.1). The genome assembly of RCC986.
- **Method:** Custom programs searched the raw reads for unique sequences of 22–30 nucleotides from the assembled transcript. Strands were oriented with sets of 9 and 12 housekeeping genes, and reads with the same fragment ends were counted as one distinct fragment. A separate count recorded the reads that crossed the splice junction and the distinct fragments that spanned each 120-nucleotide window.
- **Outputs:** Numbers of sense reads, antisense reads, distinct fragments and splice-junction reads for each gene and culture.

### E2. Structure models predict a zinc-binding deaminase fold that only weakly resembles known deaminases, and the fused UNG retains its catalytic residues.

The predicted deaminase was modeled with zinc, because its active site would need a zinc ion beside a catalytic glutamate. All 30 models built with OpenDDE formed such a site, with one histidine and two cysteines as zinc ligands. The glutamate lay 2.4–4.4 Å from the zinc ion, compared with 3.7–4.0 Å in deaminase crystal structures. In each of 21 further models, the glutamate and the three ligands aligned structurally with those of a known deaminase, whereas the same motif in 51 unrelated proteins did not. OpenDDE predicted the surrounding fold confidently (pLDDT 78–91; threshold 70), whereas ESMFold2 was less confident (64–85). Of 39 deaminase structures, the closest match was the DYW domain of a plant RNA-editing enzyme, but even this match scored little above the best unrelated control (TM-score 0.55–0.56, compared with 0.48–0.50). In a wider search, the closest deaminase was usually DddB, which acts on double-stranded DNA. Neither match identifies the substrate, because deaminases with other substrates also resemble DYW [6] or DddB. A clue comes instead from UNG, whose catalytic residues are intact in all three fused genes of the reference genome and both expressed alleles. Because UNG acts only on DNA, its presence favors DNA as the deaminase’s substrate.

**Limitations.** Structure models alone do not show that the predicted deaminase is active or targets DNA. Searches of three databases failed to confirm the deaminase fold, and one scored it within the range of unrelated controls.

- **Data:** Reference protein structures (D5); Pelagomonas genome and proteins (D2); Ocean metagenome sequences
- **Inputs:** The predicted deaminases of the three RCC100 fused genes and the G5Pe63 allele, with alignments of their relatives from ocean metagenomes. The UNG sequences of the three genes, both expressed alleles and one contig of seawater metagenome ERR16662438, assembled from the public reads with a custom program. A set of PDB entries (39 deaminases other than DddB and 45 unrelated proteins), including 7O4F, 9C64, 2Z3H and 1AKZ. For the wider searches, 39,295 PDB chains, ESM Atlas and Pfam. AlphaFold DB entries A0A8J2SEF5 and A0A8J2X1M4.
- **Method:** Each predicted deaminase was modeled with zinc and a sequence alignment in OpenDDE and ESMFold2. ESMFold2 was also run without either input, and further modeling used Boltz-2. Strand pairing was also predicted from single sequences with ESM-2 3B. A confident model with a zinc site was defined in advance by a pLDDT of at least 70, three ligands within 2.6 Å of zinc and the glutamate within 5 Å. One OpenDDE model per domain was compared with the set of PDB entries in TM-align, with scores normalized by the known structure’s length. Two wider searches, also specified in advance, covered ESM Atlas and the 39,295 PDB chains (scored by query length), whereas the DddB match used a different, exploratory scale. Pfam was searched with HMMER and HH-suite.
- **Outputs:** pLDDT and zinc distances for each model, TM-scores against each PDB entry, and the best sequence matches.

### E3. Ocean metagenomes show that related genes conserve the predicted active site, and genomes of a second alga encode a deaminase–UNG fusion in reverse order.

Ocean metagenomes provided about 100 wild alleles of the gene family (fused genes and related deaminase genes without UNG), although none came from the expressed gene, *1P04010*. In 459 gene fragments of these alleles, the predicted active site was nearly invariant, as expected of a functional deaminase. Codons for the zinc ligands and catalytic glutamate had changed in only 5 of 1,584 observations (0.3%), compared with 5.2% for other deaminase codons (Figs. 1c, 3a). The difference was smaller within the zinc-binding half of the deaminase (0.3% compared with 3.2%), where it was not significant in a per-residue test. This half as a whole, however, was under purifying selection (dN/dS below the neutral value of 1; *P* = 0.0002). Unlike the active site, the zinc fingers of the fused genes varied in a way that could alter a DNA target. Two finger positions that are presumed to contact DNA bases, as in GATA transcription factors, had an excess of nonsynonymous substitutions (dN/dS 2.8–3.7, compared with 0.9–1.2 at other positions). Finally, the related alga *Aureococcus anophagefferens* has two fused genes in which UNG precedes rather than follows the deaminase, an order supported by DNA reads across both junctions (Fig. 3b). The domains may therefore have fused twice in evolution, which would fit enzymes that act in one pathway.

![Columns show 0.3% of codons changed at the predicted active site, against 5.2% in the rest of the deaminase and 3.2% in the rest of its zinc-binding half (a difference that is not significant), and gene maps show UNG after the predicted deaminase in Pelagomonas but before it in two Aureococcus genes, with DNA reads across both junctions.](figures/ev-family-chart.svg)

**Fig. 3.** Relatives of the expressed *Pelagomonas* fused gene conserve the predicted deaminase active site (zinc ligands and catalytic glutamate), and *Aureococcus* encodes a reverse-order fusion. (a) In 459 gene fragments (about 100 alleles), active-site codons changed in 0.3% of observations, compared with 5.2% for control codons in the rest of the deaminase and 3.2% in the rest of its zinc-binding half. The latter difference was not significant in a per-residue test. (b) Uracil-DNA glycosylase (UNG) follows the predicted deaminase in *Pelagomonas* but precedes it in two *Aureococcus* genes, an order supported by DNA reads across both junctions. Other domains are omitted.

**Limitations.** The fusion could be a young, weakly constrained accessory gene, because copies are dispensable in culture. Both deaminase halves were less constrained than expected, with dN/dS of 0.56 and 1.03 rather than below 0.5.

- **Data:** Ocean metagenome sequences; Aureococcus genomes and reads (D3); Reference protein structures (D5)
- **Inputs:** The three fused genes of RCC100 and six alleles of *1P04010*. From 368 assemblies (ENA, JGI, Logan, NCBI), 459 gene fragments (194 of *4P23270*, 108 of *1P23220* and 157 of relatives without UNG). The HiFi metagenome ERR16662438 and Logan contigs of runs ERR14025481 and ERR15896133. For the expressed gene type, 1,063 Logan contigs from 680 runs. Four *Aureococcus* assemblies and their reads (records JBBJCI010000370.1, GL833133.1, GL834055.1, JAFCAG010000001.1 and GL833132.1). Nine PDB entries of GATA fingers bound to DNA.
- **Method:** Relatives were identified with a profile hidden Markov model. After alignment of contigs to RCC100 with minimap2, each distinct variant was counted once. Binomial tests took their neutral expectation from fourfold-degenerate sites, and the dN/dS threshold was specified in advance. The fingers, several of which have GATA-type cysteine spacing, were compared with GATA factors, a family reported lost from the alga’s lineage, the stramenopiles [7]. A position was presumed to contact bases if its side chain lies within 3.9 Å of a base in GATA crystal structures. Finger dN/dS came from Nei-Gojobori counts along a minimum spanning forest. Dispensability was inferred from the absence of fused genes in RCC985, RCC108 and *Aureoumbra*.
- **Outputs:** dN/dS for each region and group of finger positions, reads across each junction, and the chromosomal site of each copy.

### E4. Five searches of DNA and RNA sequences did not find any mutation pattern linked to the fused genes or their relatives.

RNA and DNA were first searched for runs of C-to-T changes on one strand, a possible trace of deamination. Dense runs were not found in about 200 million RNA molecules from five *Pelagomonas* strains, although the search recovered 30–90% of simulated runs. Nor were long runs found in DNA from wild populations, and a giant virus of *Aureococcus*, a related alga with fused genes, also lacked runs. Short runs did occur in *Pelagomonas* genomes, but not detectably more often in three strains with fused genes or their relatives (12–15 runs each) than in one strain without them (12 runs; Fig. 4). Uracil excision could instead leave C-to-G or C-to-A changes, but 64 million sequence differences in wild populations did not show this signature. Finally, an enzyme targeted to a DNA motif should place mutations at a fixed distance from the motif. This pattern was not found in DNA reads from three cultures and two seawater pools, although it was detected in 10 of 10 simulations (each with 40 targeted mutations among 10,000 background mutations). These negative results argue against widespread, lasting deamination in the samples examined (Fig. 4).

![Five rows each draw a mutation pattern sought in RNA or DNA: four were not found in the samples, although two of these were found in simulations, and short C-to-T runs number 12, 15 and 14 in three strains with fused genes or their relatives and 12 in the control strain without them.](figures/ev-searches-chart.svg)

**Fig. 4.** Five searches found no mutation pattern linked to fused genes, which encode a predicted deaminase and uracil-DNA glycosylase, or to their relatives lacking the glycosylase. Rows show possible traces of deamination (1, 2, 5), uracil excision (3) and motif targeting (4). Runs are clusters of C-to-T changes on one strand. Simulation controls measure search sensitivity, and with tenfold more background mutations, fixed-distance detection fell to 8 of 20 simulations. Bars count 12, 15, and 14 short runs (four or more changes) in three *Pelagomonas* strains with fused genes or their relatives and 12 in a control strain with neither.

**Limitations.** An active enzyme could go undetected because uracil excision would usually leave no mutation. Rare dense C-to-T runs appeared in RNA from one culture expressing a fused gene, but also in a strain without fused genes.

- **Data:** Pelagomonas RNA-seq runs (D1); Strain and seawater DNA (D4); Aureococcus genomes and reads (D3)
- **Inputs:** RNA-seq reads from G5Pe63 (SRR31810159) and from four *Pelagomonas* strains that express relatives without UNG, and the genomes of four strains (RCC100, RCC108, RCC986 and RCC985). DNA reads from three cultures, namely RCC986, RCC100 (165-fold coverage) and CCMP1756 (528-fold; probably the same isolate as RCC100), and from two seawater pools (421- and 259-fold). Contigs (973 Mb) and long reads (5.4 Gb) from ocean metagenomes. The genome, DNA reads and bisulfite reads of *A. anophagefferens*, and DNA of its giant virus.
- **Method:** Reads were aligned to their own contigs or to a genome with custom programs. A dense run in RNA was defined as eight or more C-to-T changes affecting half of the cytosines, a short run between strains as four or more changes, and a long run as 12 or more. Simulated RNA runs had at least half of their cytosines changed over 60 or more nucleotides. In the fixed-distance search, short motifs were learned from half of the data and tested at each distance in the other half. The definitions of a long run and a short run were exploratory, and the other thresholds were specified in advance.
- **Outputs:** The number of C-to-T runs in each dataset, the recovery rate of simulated runs, and the number of new mutations at each distance from a motif.

## Validation

_None._

## Follow-ups

*If a Pelagomonas zinc-finger protein deaminates cytosine and excises uracil at specific DNA sequences…*

### Q1. Do the variable zinc fingers determine which giant viruses an algal strain can resist?

Immunity that reads DNA sequence could explain why viruses kill some algae and spare close relatives. In human cells, a deaminase and UNG trigger degradation of foreign DNA [8], and some bacterial restriction enzymes create abasic sites at specific sequences [9]. Finger variants might aim such damage at different giant viruses, and *Aureococcus*, another alga with fused genes, has both virus-resistant and susceptible strains [10]. An answer could reveal an algal counterpart of restriction enzymes, one that destroys rather than mutates viral genomes.

### Q2. Are the algal zinc fingers interchangeable modules that read DNA by a new recognition code?

*Pelagomonas* might contain one of the few protein families that read DNA by simple, predictable rules. In TAL effectors of *Xanthomonas* bacteria, two hypervariable residues per repeat recognize one base pair [11], and some plant RNA-editing proteins aim their deaminase through pairs of base-reading residues [12]. The algal fingers, several of them GATA-like, are unusually variable at two presumed base contacts, which might set each finger’s preference independently. Such a code could identify each natural variant’s target from that variant’s protein sequence alone.

## Data sources

### D1. Pelagomonas RNA-seq runs

Strand-specific RNA reads of *Pelagomonas calceolata* cultures G5Pe63 and RCC706, and of other *Pelagomonas* strains

- [SRR31810159](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810159)
- [ERR3497224](https://www.ebi.ac.uk/ena/browser/view/ERR3497224)
- [SRR31810156](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810156)
- [SRR31810160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810160)
- [SRR31810161](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31810161)
- [ERR12768858](https://www.ebi.ac.uk/ena/browser/view/ERR12768858)
- [ERR3497225](https://www.ebi.ac.uk/ena/browser/view/ERR3497225)
- [ERR12768843](https://www.ebi.ac.uk/ena/browser/view/ERR12768843)

### D2. Pelagomonas genome and proteins

Reference genome of *P. calceolata* RCC100 and the three fused proteins

- [GCA_918797485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_918797485.1/)
- [GCA_918797485.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_918797485.2/)
- [CAH0364052.1](https://www.ncbi.nlm.nih.gov/protein/CAH0364052.1)
- [CAH0365861.1](https://www.ncbi.nlm.nih.gov/protein/CAH0365861.1)
- [CAH0375010.1](https://www.ncbi.nlm.nih.gov/protein/CAH0375010.1)
- [A0A8J2SEF5](https://www.uniprot.org/uniprotkb/A0A8J2SEF5)
- [A0A8J2X1M4](https://www.uniprot.org/uniprotkb/A0A8J2X1M4)

### D3. Aureococcus genomes and reads

*Aureococcus anophagefferens* assemblies, gene records, bloom RNA and DNA reads for the reverse-order genes

- [GCA_000186865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000186865.1/)
- [GCA_021029115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029115.1/)
- [GCA_021029045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029045.1/)
- [GCA_021029035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021029035.1/)
- [GCA_037953725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037953725.1/)
- [JBBJCI010000370.1](https://www.ncbi.nlm.nih.gov/nuccore/JBBJCI010000370.1)
- [GL833133.1](https://www.ncbi.nlm.nih.gov/nuccore/GL833133.1)
- [GL834055.1](https://www.ncbi.nlm.nih.gov/nuccore/GL834055.1)
- [JAFCAG010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/JAFCAG010000001.1)
- [GL833132.1](https://www.ncbi.nlm.nih.gov/nuccore/GL833132.1)
- [SRR13370229](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370229)
- [SRR13370239](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370239)
- [SRR13370247](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370247)
- [SRR13370268](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370268)
- [SRR13439497](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13439497)
- [SRR13386516](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13386516)
- [SRR4101325](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4101325)
- [SRR847292](https://www.ncbi.nlm.nih.gov/sra/?term=SRR847292)
- [SRR27225910](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27225910)

### D4. Strain and seawater DNA

DNA reads of *Pelagomonas* strains and seawater metagenomes used in the searches for mutation patterns

- [ERR16662438](https://www.ebi.ac.uk/ena/browser/view/ERR16662438)
- [ERR16662439](https://www.ebi.ac.uk/ena/browser/view/ERR16662439)
- [ERR16660327](https://www.ebi.ac.uk/ena/browser/view/ERR16660327)
- [ERR6909055](https://www.ebi.ac.uk/ena/browser/view/ERR6909055)
- [SRR1197260](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1197260)
- [SRR20450860](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20450860)
- [SRR20336967](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20336967)

### D5. Reference protein structures

Deaminase, DYW, SsdA, DddA, nucleoside deaminase, and human UNG structures used for comparison

- [7O4F](https://www.rcsb.org/structure/7O4F)
- [7O4E](https://www.rcsb.org/structure/7O4E)
- [7W86](https://www.rcsb.org/structure/7W86)
- [6U08](https://www.rcsb.org/structure/6U08)
- [2B3J](https://www.rcsb.org/structure/2B3J)
- [2HVW](https://www.rcsb.org/structure/2HVW)
- [3VOW](https://www.rcsb.org/structure/3VOW)
- [2W4L](https://www.rcsb.org/structure/2W4L)
- [1Z3A](https://www.rcsb.org/structure/1Z3A)
- [9C63](https://www.rcsb.org/structure/9C63)
- [9C64](https://www.rcsb.org/structure/9C64)
- [7JTU](https://www.rcsb.org/structure/7JTU)
- [8E5D](https://www.rcsb.org/structure/8E5D)
- [8E5E](https://www.rcsb.org/structure/8E5E)
- [2Z3H](https://www.rcsb.org/structure/2Z3H)
- [1R5T](https://www.rcsb.org/structure/1R5T)
- [1AKZ](https://www.rcsb.org/structure/1AKZ)
- [9K3E](https://www.rcsb.org/structure/9K3E)

## References

1. Krishnan et al. 2018, Proceedings of the National Academy of Sciences. “Diversification of AID/APOBEC-like deaminases in metazoa: multiplicity of clades and widespread roles in immunity.” Sequence analysis uncovered AID/APOBEC-like deaminases across metazoa, dictyosteliids, and algae, laterally transferred to various algae, with several clades diversifying rapidly, possibly through conflicts with viruses. [Link](https://doi.org/10.1073/pnas.1720897115)
2. Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Classified the deaminase-like fold, identifying many new nucleic acid deaminase clades as bacterial toxins repeatedly acquired by eukaryotes as RNA editors and mutators of genes, viruses, and selfish elements. [Link](https://doi.org/10.1093/nar/gkr691)
3. Kurt et al. 2020, Nature Biotechnology. “CRISPR C-to-G base editors for inducing targeted DNA transversions in human cells.” The study developed CRISPR C-to-G base editors for inducing targeted DNA transversions in human cells. [Link](https://doi.org/10.1038/s41587-020-0609-x)
4. Zhao et al. 2020, Nature Biotechnology. “Glycosylase base editors enable C-to-A and C-to-G base changes.” Fused Cas9 nickase, cytidine deaminase, and uracil-DNA glycosylase, yielding C-to-A transversions in *Escherichia coli* and C-to-G transversions (5.3–53.0% efficiency) in mammalian cells. [Link](https://doi.org/10.1038/s41587-020-0592-2)
5. Guérin et al. 2022, Communications Biology. “Genomic adaptation of the picoeukaryote *Pelagomonas calceolata* to iron-poor oceans revealed by a chromosome-scale genome sequence.” This study assembled a chromosome-scale *Pelagomonas calceolata* RCC100 genome of six chromosomes with 16,667 predicted genes, functionally annotated using InterProScan, NR, and KEGG orthologs. [Link](https://doi.org/10.1038/s42003-022-03939-z)
6. de Moraes et al. 2021, eLife. “An interbacterial DNA deaminase toxin directly mutagenizes surviving target populations.” A *Pseudomonas syringae* DYW-like deaminase toxin, SsdA, deaminated cytosine chiefly in single-stranded DNA, weakly in dsDNA, and only residually in RNA, despite DYW kinship with mRNA editors. [Link](https://doi.org/10.7554/elife.62967)
7. Thiriet-Rupert et al. 2016, BMC Genomics. “Transcription factors in microalgae: genome-wide prediction and comparative analysis.” A genome-wide prediction of transcription factors in seven microalgae found no C2C2-GATA, MADS-box, or LIM factors in stramenopiles, inferring secondary loss. [Link](https://doi.org/10.1186/s12864-016-2610-9)
8. Stenglein et al. 2010, Nature Structural & Molecular Biology. “APOBEC3 proteins mediate the clearance of foreign DNA from human cells.” In human cells, APOBEC3A deaminated foreign DNA and UNG2 converted the uracils to abasic lesions, leading to degradation, whereas genomic DNA appeared unaffected. [Link](https://doi.org/10.1038/nsmb.1744)
9. Kojima and Kobayashi 2023, DNA Research. “Base-excision restriction enzymes: expanding the world of epigenetic immune systems.” A family of restriction enzymes in certain bacteria and archaea excised a base from the recognition sequence, leaving an abasic site, unless that base was methylated. [Link](https://doi.org/10.1093/dnares/dsad009)
10. Chase et al. 2024, Microbiology Resource Announcements. “Aureococcus anophagefferens strain CCMP1851: draft genome of a second Kratosvirus quantuckense-susceptible host strain for an emerging host–giant virus model system.” An *Aureococcus anophagefferens* strain susceptible to the virus *Kratosvirus quantuckense* was sequenced, complementing the genome of a virus-resistant strain isolated from the same bloom. [Link](https://doi.org/10.1128/mra.00292-24)
11. Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Two hypervariable residues in each repeat of *Xanthomonas* TAL effectors recognized one base pair, and predicted recognition sequences were confirmed experimentally. [Link](https://doi.org/10.1126/science.1178811)
12. Hayes and Santibanez 2020, Journal of Biological Chemistry. “A plant pentatricopeptide repeat protein with a DYW-deaminase domain is sufficient for catalyzing C-to-U RNA editing in vitro.” A purified moss protein combining a DYW deaminase with pentatricopeptide repeats, which read bases through residue pairs, was sufficient to edit its cognate RNA in vitro. [Link](https://doi.org/10.1074/jbc.ra119.011790)

## Related conjectures

- [44. Long zinc-finger arrays in some giant viruses may direct fused nucleases to specific DNA sequences](../../02-gene-editors/044-possible-zinc-finger-nucleases-in-giant-viruses/conjecture.md)
- [37. *Wolbachia* TALE-like proteins may cause targeted, heritable mutations in insect rRNA genes](../../02-gene-editors/037-tale-like-repeat-proteins-of-wolbachia/conjecture.md)
- [283. Nature has fused some Fanzors to nucleic acid-modifying enzymes, as labs do with Cas9](../../02-gene-editors/283-enzymes-fused-to-fanzors/conjecture.md)
- [223. A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF](../../07-cellular-complexity/223-a-possible-carf-relative-in-eukaryotes/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/318

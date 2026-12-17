---
id: 311
title: "Contractile injection systems of some bacteria may carry an RNA polymerase as cargo"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Immunity and defense", "Protein structure", "Gene regulation", "Protein targeting", "Enzymes", "Microbiology", "Protein evolution", "contractile injection systems", "RNA polymerase", "cargo loading", "Nostoc and Chloracidobacterium-related bacteria", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures"]
related: [270, 269, 313, 254]
version: 1
released_at: "2026-12-17T16:22:07Z"
source: "https://conjectures.claude.com/genome-gazing/311"
---

# 311. Contractile injection systems of some bacteria may carry an RNA polymerase as cargo

## Teaser

The predicted polymerase is encoded among genes for these molecular syringes and resembles neighboring cargo proteins at the N terminus, where known loading sequences lie.

## Significance if true

Some bacteria deliver cargo proteins into other cells through contractile injection systems, molecular syringes that resemble the tail of a phage but lack its DNA-filled head. Most known cargoes are toxins that cleave DNA or disable proteins. If the conjecture is correct, the cargo in the cyanobacterium *Nostoc* and in relatives of *Chloracidobacterium* would include an RNA polymerase, which synthesizes nucleic acid rather than degrading it. One cell could thus make RNA inside another without sending it a gene.

## Summary

In the extracellular contractile injection systems tested so far, cargo proteins need an N-terminal sequence to be loaded [1][2]. RNA polymerases have not been recognized as cargo, although such enzymes are injected by some phages [3] and have been predicted among type III secretion effectors [4]. Genome sequences now show that *Nostoc* and relatives of *Chloracidobacterium* encode a predicted RNA polymerase within injection-system gene clusters (Fig. 1a). The core of this protein has intact catalytic residues and, in AlphaFold models of homologs, resembles known RNA polymerases (Fig. 1c). At its N terminus, by contrast, the protein resembles cargo proteins encoded nearby. For example, one *Nostoc* polymerase shares 169 of its first 224 residues with such a neighbor (Fig. 1b), and this segment includes a domain found in many predicted cargo proteins [1]. *Nostoc* and the *Chloracidobacterium* relatives may thus load their injection systems with an RNA polymerase (Fig. 1a).

![A typical injection system delivers a toxin that cuts DNA, whereas Nostoc and relatives of Chloracidobacterium may load a predicted RNA polymerase that could make RNA in a target cell, above charts showing that its N terminus matches neighboring cargo and a homolog's predicted core resembles RNA polymerases.](figures/figure.svg)

**Fig. 1.** *Nostoc* and relatives of *Chloracidobacterium* may load a predicted RNA polymerase into contractile injection systems, which resemble phage tails. (a) In systems tested so far, cargo (here, a DNA-cleaving toxin) requires an N-terminal sequence (N) for loading (top). The polymerase’s N terminus matches that of cargo encoded nearby (bottom), although in a *Chloracidobacterium* relative the match rests largely on one motif. Dashes mark proposed, untested steps. Gene order and sizes are illustrative. (b) The polymerase and neighboring cargo are identical at 169 of 224 N-terminal residues (75%) in *Nostoc* species 1 and at 82% of 95 in species 2. Structural proteins of species 1 (tube, sheath, and cap) serve as controls and do not match. (c) The predicted core (active-site region) of a *Fulvivirga* homolog resembles four known fungal, plant, and phage RNA polymerases, with structural similarity scores (TM-scores) of 0.69–0.78, compared with 0.46–0.60 (bar, range) for four control proteins with other folds. However, the DNA polymerase PolD scores almost as high (0.67) as the RNA polymerases.

## Outcome

_None._

## Evidence

### E1. In genomes of *Nostoc* and of *Chloracidobacterium* relatives, injection-system gene clusters encode a predicted RNA polymerase with a cargo-like N terminus.

The polymerase gene lay within an injection-system cluster in two *Nostoc* species (in the second, on a 22-kb contig that ends before the sheath and tube genes) and in a *Chloracidobacterium* relative (Fig. 2). Two of these three clusters were examined and did not appear to be prophages, as no phage head genes were found on their contigs. Within the cluster of *Nostoc* sp036917195, the polymerase shared 169 of its first 224 residues with a neighboring cargo protein (Fig. 1b). This segment recurred in one more cargo protein, and about its first 100 residues recurred in a third protein that lacks the cargo domain, but the segment did not recur in structural proteins of the injection system (tube, sheath, and cap; Fig. 2). In the second *Nostoc* species, the polymerase and the adjacent cargo protein were 82% identical over their first 95 residues (Fig. 1b). In the *Chloracidobacterium* relative, which shares the polymerase gene with two sister species, the polymerase’s first 100 residues aligned better to four neighboring cargo proteins (scores of 93–115) than to any shuffled version of these proteins (Fig. 2). Because known loading sequences are also N-terminal [1][2], these shared segments suggest that each polymerase could be loaded in the same way as its neighbors.

![In three gene clusters, brackets join the N terminus of a predicted RNA polymerase to those of neighboring cargo: 169 of 224 residues are identical in one Nostoc species, where one more cargo protein and, in part, a third protein match but tube, sheath and cap do not, 82% of 95 in a second, and four cargo proteins of a Chloracidobacterium relative score 93 to 115, above all shuffled controls.](figures/ev-cluster-chart.svg)

**Fig. 2.** Three injection-system gene clusters encode a predicted RNA polymerase with a cargo-like N terminus. Brackets link matching N termini. The polymerase matches two cargo proteins and, in part, a third protein without the cargo domain, but not the structural proteins (control) in *Nostoc* sp036917195 (top), and one cargo protein in a second *Nostoc* species (middle). In a *Chloracidobacterium* relative (bottom), the polymerase’s first 100 residues align better to four cargo proteins (Smith–Waterman scores of 93–115) than to any shuffled version of these proteins (shuffled cargo, control), although these matches rest largely on one glutamine-rich motif. Gene order and sizes are illustrative.

**Limitations.** Loading is untested, and cargo N termini could simply have been copied onto inert polymerases. In the *Chloracidobacterium* relative, the polymerase’s match to cargo falls to background when most of one glutamine-rich motif is masked.

- **Data:** GTDB gene calls; Phage genomes
- **Inputs:** GTDB R232 gene calls for *Nostoc* sp036917195 genomes GCF_036917195.1 (contig NZ_JBALDG010000037.1, gene 22) and GCF_036918195.1, the second *Nostoc* species GCA_036917875.1 (contig JBALER010000155.1, gene 9), the *Chloracidobacterium* relative GCA_016208495.1 (contig JACQXX010000064.1, gene 38), its sister species GCA_035335845.1 and GCA_964639175.1, and *Streptomyces venezuelae* GCF_008639165.1. Two phage genomes (95 and 81 kb) as positive controls for head genes.
- **Method:** Smith–Waterman alignments (BLOSUM62) compared the polymerase’s first 100 residues with the first 160 of every other protein, and were repeated with masking for the *Chloracidobacterium* relative. A match had to outscore both 2,000 shuffles of the matched protein and the genome’s other N termini. The full extent of the shared N terminus was then measured by pairwise alignment. Comparisons within the clusters of GCF_036917195.1 and GCA_016208495.1 were specified in advance, but the genome-wide rankings were not. Phage head genes (capsid, portal, and terminase) were sought with Pfam-A 38.2 in gene calls and six-frame translations. Proteins of the *Nostoc* and *Streptomyces* systems were compared with phmmer.
- **Outputs:** N-terminal alignment scores for each protein compared, the presence or absence of phage head genes on each contig, and matches between the *Nostoc* and *Streptomyces* systems.

### E2. Profile searches show that one *Nostoc* polymerase and homologs from at least two other bacterial phyla contain a domain characteristic of cargo proteins.

In Pfam scans, the polymerase of *Nostoc* sp036917195 (phylum Cyanobacteriota) contained a putative peptidase domain that is found in many predicted cargo proteins [1][5] (Fig. 3). This cargo domain preceded the polymerase core, within the N-terminal segment that the protein shares with neighboring cargo proteins. The same arrangement of domains occurred in homologs from a *Haliangium* relative (Myxococcota) and from the cultured species *Fulvivirga marina* (Bacteroidota), two bacteria that also encode an injection system (Fig. 3). Metagenome contigs yielded three more homologs with the domain, one of them encoded in tandem with two cargo genes. Such polymerases are therefore candidate cargo not only in *Nostoc* but also in distantly related bacteria, although they are rare: a search of one genome from each of 37,503 genera yielded a single protein with both the cargo domain and the core.

![The cargo domain of many predicted cargo proteins also precedes the polymerase core in Nostoc (53.5 bits), a Haliangium relative (95.1) and Fulvivirga marina (39.9), each from a different phylum, but was not detected in a Chloracidobacterium relative (−0.6).](figures/ev-domains-chart.svg)

**Fig. 3.** Predicted RNA polymerases from three bacterial phyla contain the cargo domain, a putative peptidase domain found in many predicted cargo proteins of contractile injection systems. Diagrams (left, not to scale) show domain order from the N terminus (N) in these cargo proteins and four polymerases. Bars (right) show each polymerase’s score against the domain’s Pfam profile. The domain precedes the polymerase core in *Nostoc* (53.5 bits), a *Haliangium* relative (95.1) and *Fulvivirga marina* (39.9) but was not detected in the polymerase of a *Chloracidobacterium* relative (−0.6). This domain is only weak evidence of loading as cargo.

**Limitations.** The cargo domain is only weak evidence of loading, because another bacterium still loads cargo after the domain is deleted [2]. Unlike the *Nostoc* polymerase, those of the *Chloracidobacterium* relatives had no detectable cargo domain.

- **Data:** GTDB genome assemblies; TrEMBL and metagenome contigs; Pfam-A domain profiles
- **Inputs:** Seven GTDB R232 genomes, from three *Chloracidobacterium* relatives (GCA_016208495.1, GCA_035335845.1, GCA_964639175.1), *Nostoc* (GCF_036917195.1), *F. marina* (GCF_016775155.1), the *Haliangium* relative (GCA_022360315.1) and a member of the Cytophagaceae (GCA_964437245.1). All but that of *F. marina* were assembled from metagenomes. TrEMBL 2026_01 (345 family members), IMG/VR 4.1, Logan and JGI metagenome contigs, and Pfam-A 38.2 (eCIS_core, PF13699.12).
- **Method:** Proteins were scanned against all Pfam-A models with hmmscan (independent E value 0.001), and in the *Chloracidobacterium* relatives the cargo domain was also sought at an E value of 100. A polymerase was counted as candidate cargo if it had the cargo domain, was encoded in an injection-system gene cluster, or shared an N-terminal segment with cargo. A keyword search for earlier reports of RNA polymerase cargo covered 676 papers and a published list of predicted cargo [1]. That list includes one member of this family without a polymerase annotation, as well as eight reverse transcriptases and one primase-polymerase.
- **Outputs:** Domain architecture and cargo-domain score for each protein, and minimum counts of genomes and phyla.

### E3. In AlphaFold models, the core shared by these candidate cargo proteins resembles fungal, plant, and phage RNA polymerases.

The core of the candidate cargo proteins is not annotated in Pfam, but the AlphaFold model of one homolog matched QDE-1, an RNA polymerase of the fungus *Neurospora*. When superposed on the QDE-1 crystal structure, this model deviated by 1.8 Å over 249 residues, which included all three catalytic aspartates (Fig. 4b). These aspartates bind a metal ion between two β-barrels, both in QDE-1 and in multisubunit RNA polymerases. The resemblance extended beyond QDE-1, as the active-site region in a model of the *Fulvivirga marina* protein was about equally similar to QDE-1, to the related plant enzyme RDR2, and to two DNA-dependent phage RNA polymerases. Structural similarity scores (TM-scores) were 0.69–0.78 for these four enzymes, compared with 0.46–0.60 for four control proteins with other folds (Fig. 4a). The models thus suggest that the candidate cargo proteins belong to a family with a two-barrel RNA polymerase core, like that already predicted in several type III secretion effectors [4].

![A dot plot for the Fulvivirga marina model shows TM-scores of 0.69 for fungal QDE-1 and plant RDR2, 0.70 for phage YonO and 0.78 for phage gp66, against 0.67 for the DNA polymerase PolD and 0.46–0.60 for four control proteins with other folds, beside a drawing in which QDE-1 and a modeled homolog core (A0A3A8GD31) both hold three catalytic aspartates between two β-barrels.](figures/ev-folds-chart.svg)

**Fig. 4.** In AlphaFold models, the core of the candidate cargo proteins resembles RNA polymerases. (a) Dots show each enzyme’s structural similarity (TM-score) to the modeled active-site region of the *Fulvivirga marina* protein. The RNA polymerases score 0.69 (QDE-1 and RDR2), 0.70 (YonO), and 0.78 (gp66), although one structure of the DNA polymerase PolD scores almost as high (0.67). The bar and band span four control proteins with other folds (0.46–0.60). (b) The modeled core of a stand-alone *Corallococcus* homolog (A0A3A8GD31, dashed) superposes on the *Neurospora* QDE-1 crystal structure (solid). Lines pair the corresponding β-barrels and catalytic aspartates (D).

**Limitations.** The similarity scores rest on a model with low confidence overall, though higher at the active site. Sequence searches failed to link the family to known polymerases, and structure searches failed for some members, including the *Nostoc* protein.

- **Data:** AlphaFold DB models (D3); PDB reference structures; Pfam and TrEMBL
- **Inputs:** AlphaFold DB models (v4 or v6) of four family members: A0A3A8GD31, A0A0T6A308, *F. marina* A0A937FU57, and *Corallococcus coralloides* H8MIB9. PDB structures of QDE-1 (7Y7Q), RDR2 (7ROZ), gp66 (6VR4), and PolD (5IJL and the more complete 6T8H), and the AlphaFold model of YonO (O31945). Pfam profiles and 202.6 million TrEMBL sequences.
- **Method:** In this family, the chain alternates between strands of the two barrels, so A0A3A8GD31 was superposed on QDE-1 regardless of chain order. Regions within 28 Å of the active site (the whole protein for YonO) were compared with US-align, with chain order relaxed (semi-non-sequential mode, as in the chart) or enforced (sequential mode). TrEMBL was searched with four rounds of HMMER. Solved structures were searched with Foldseek, using both AlphaFold DB models and ESMFold2 models built from family alignments.
- **Outputs:** Residue correspondences to QDE-1, a TM-score for each pair of model and reference structure, and the best match in each search.

### E4. Sequence alignments show that this core also retains the catalytic residues expected of an active polymerase.

In an alignment of 113 core sequences selected from across the polymerase family, all 110 that span the catalytic motif (D-x-D-x-D) retained its three metal-binding aspartates. The other catalytic residues examined were retained in every candidate cargo protein, and such conservation argues against the polymerase being an inert relic. The family also resembled RNA polymerases at two positions involved in nucleotide selectivity. At the first, where *Escherichia coli* RNA polymerase uses an arginine to select against deoxyribonucleotides, 109 of the 113 sequences had arginine or lysine. At the second, where the DNA polymerase PolD uses a histidine to exclude ribonucleotides, 112 of the 113 instead had the proline found in RNA polymerases. Together, these two residues tentatively point to RNA rather than DNA as the product.

**Limitations.** Conserved residues alone do not show that the polymerase is active or injected. Outside this alignment, two of four alleles related to the polymerase of a second *Nostoc* species have lost the catalytic motif.

- **Data:** PDB crystal structure; AlphaFold DB model; IMG/VR phage contigs
- **Inputs:** An alignment of 113 cores: a reference, 39 proteins from 22 genera in which the family includes type III effectors, and 73 from other genera (not the second *Nostoc* species or the three metagenome homologs). The QDE-1 crystal structure (7Y7Q), the *E. coli* RNA polymerase β′ subunit, and AlphaFold model A0A3A8GD31. Phage contigs from IMG/VR 4.1.
- **Method:** Active-site positions were assigned by superposing A0A3A8GD31 on QDE-1, and the residues at each were counted in the alignment. The positions comprised the D-x-D-x-D motif, an aspartate of the first barrel, an R-x-P motif, a glutamine, and two lysines. Nucleotide selectivity was assessed at the position of QDE-1 Arg962 (*E. coli* β′ Arg425) and two residues later.
- **Outputs:** The number of sequences with the conserved residue at each position.

## Validation

_None._

## Follow-ups

*If Nostoc and relatives of Chloracidobacterium load an RNA polymerase into contractile injection systems…*

### Q1. Does the polymerase copy a eukaryotic recipient’s intact mRNAs, making the cell silence its own genes?

Copying another cell’s RNA could let bacteria silence genes across species without encoding matching sequences. The predicted core of the polymerase’s homologs, like that of several effectors injected into eukaryotes, resembles RNA polymerases including *Neurospora* QDE-1, which triggers silencing by making aberrant RNA double-stranded [6]. A related enzyme, *Arabidopsis* RDR6, spares normal mRNAs by preferring templates without poly(A) tails [7], a safeguard the injected polymerase might lack. Unrestrained copying could show how a few injected molecules turn a predator’s or host’s silencing machinery against that predator or host.

### Q2. In a bacterial recipient, can the polymerase stall replication by leaving RNA paired with the chromosome?

Most known cargoes cleave DNA or disable proteins, but transcription itself might be a means of attack. This cargo’s predicted core resembles the *Neurospora* polymerase QDE-1, which can transcribe DNA [8], so injection might leave RNA–DNA hybrids where the chromosome unwinds. Such hybrids can impair replication [9] in *Escherichia coli*, and extra RNase H, which removes them, can rescue bacteria [10] from a *Salmonella* prophage protein that disrupts transcription termination. Similar toxicity from the polymerase could show that RNA–DNA hybrids also leave bacteria vulnerable to competitors.

## Data sources

### D1. Carrier genome assemblies

Genomes of *Chloracidobacterium* relatives, *Nostoc*, *Fulvivirga marina*, a *Haliangium* relative, and a Cytophagaceae bin

- [GCA_016208495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016208495.1/)
- [GCA_035335845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035335845.1/)
- [GCA_964639175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964639175.1/)
- [GCF_036917195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036917195.1/)
- [GCA_036917875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036917875.1/)
- [GCF_016775155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016775155.1/)
- [GCA_022360315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022360315.1/)
- [GCA_964437245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964437245.1/)

### D2. Syringe gene cluster contigs

Contigs carrying the syringe gene clusters and polymerase genes

- [JACQXX010000064.1](https://www.ncbi.nlm.nih.gov/nuccore/JACQXX010000064.1)
- [NZ_JBALDG010000037.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBALDG010000037.1)
- [JBALER010000155.1](https://www.ncbi.nlm.nih.gov/nuccore/JBALER010000155.1)
- [NZ_JAEUGD010000019.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAEUGD010000019.1)

### D3. AlphaFold DB models

Predicted structures of polymerase-bearing proteins, including a cultured *Fulvivirga marina* cargo form

- [A0A937FU57](https://www.uniprot.org/uniprotkb/A0A937FU57)
- [A0A3A8GD31](https://www.uniprot.org/uniprotkb/A0A3A8GD31)
- [A0A0T6A308](https://www.uniprot.org/uniprotkb/A0A0T6A308)
- [H8MIB9](https://www.uniprot.org/uniprotkb/H8MIB9)

### D4. Reference polymerase structures

Solved and predicted polymerases used for structural comparison

- [7Y7Q](https://www.rcsb.org/structure/7Y7Q)
- [7ROZ](https://www.rcsb.org/structure/7ROZ)
- [6VR4](https://www.rcsb.org/structure/6VR4)
- [5IJL](https://www.rcsb.org/structure/5IJL)
- [6T8H](https://www.rcsb.org/structure/6T8H)
- [O31945](https://www.uniprot.org/uniprotkb/O31945)

### D5. Pfam cargo domain

Syringe cargo domain family eCIS_core

- [PF13699](https://www.ebi.ac.uk/interpro/entry/pfam/PF13699/)

### D6. Streptomyces syringe genome

*Streptomyces venezuelae* genome used to classify the *Nostoc* syringe

- [GCF_008639165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008639165.1/)

## References

1. Danov et al. 2024, Molecular Systems Biology. “Identification of novel toxins associated with the extracellular contractile injection system using machine learning.” A machine-learning classifier predicted 2,194 eCIS-associated toxins, annotated mainly as DUF4157, nuclease, protease, or toxin proteins, and scored the N-terminal signal peptides required for PVC and Afp loading. [Link](https://doi.org/10.1038/s44320-024-00053-6)
2. Ericson et al. 2026, bioRxiv. “Modular engineering of an extracellular contractile injection system for protein delivery to mammalian and bacterial cells.” Engineered *Algoriphagus machipongonensis* eCIS required an N-terminal loading sequence and an AAA+ ATPase for cargo loading, and delivered non-native Cre recombinase and beta-lactamase. [Link](https://doi.org/10.64898/2026.05.27.728243)
3. Drobysheva et al. 2021, Nature. “Structure and function of virion RNA polymerase of a crAss-like phage.” Showed that gp66, the virion-packaged DNA-dependent RNA polymerase of a crAss-like phage, enters the host cell with the phage DNA and is structurally most similar to eukaryotic RNA polymerases involved in RNA interference. [Link](https://doi.org/10.1038/s41586-020-2921-5)
4. Teulet & Schornack 2026, PLOS Biology. “Type III effectors of symbiotic *Rhizobia* include diverse predicted transcriptional and post-transcriptional modulators.” Structural modeling predicted QDE-1/Rdp1-like RNA-dependent RNA polymerase domains, with a conserved catalytic aspartate, in *Mesorhizobium* Nop effectors and in pathogen SKWP effectors RipS1, RipS2, and XopAD. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13667924/)
5. Zhang et al. 2012, Biology Direct. “Polymorphic toxin systems: Comprehensive characterization of trafficking modes, processing, mechanisms of action, immunity and ecology using comparative genomics.” Comparative genomics of bacterial polymorphic toxins identified over 150 toxin domains, mainly nucleases, deaminases, and peptidases, plus autoproteolytic releasing peptidases (HINT, ZU5, PrsW, caspase, PVC-metallopeptidase) preceding toxin domains. [Link](https://doi.org/10.1186/1745-6150-7-18)
6. Salgado et al. 2006, PLoS Biology. “The Structure of an RNAi Polymerase Links RNA Silencing and Transcription.” *Neurospora crassa* QDE-1, one of the polymerases that make double-stranded silencing triggers from aberrant RNA, had a catalytic core strikingly similar to that of DNA-dependent RNA polymerases. [Link](https://doi.org/10.1371/journal.pbio.0040434)
7. Baeg et al. 2017, Nature Plants. “The poly(A) tail blocks RDR6 from converting self mRNAs into substrates for gene silencing.” *Arabidopsis* RDR6 selected mRNAs lacking a poly(A) tail over polyadenylated ones as templates, a preference interpreted as a safeguard against self-attack by gene silencing. [Link](https://doi.org/10.1038/nplants.2017.36)
8. Aalto et al. 2010, Journal of Biological Chemistry. “In Vitro Activities of the Multifunctional RNA Silencing Polymerase QDE-1 of Neurospora crassa.” A truncated form of *Neurospora crassa* QDE-1, an RNA polymerase that uses both RNA and DNA templates, displayed five distinct catalytic activities in vitro. [Link](https://doi.org/10.1074/jbc.m110.139121)
9. Gan et al. 2011, Genes & Development. “R-loop-mediated genomic instability is caused by impairment of replication fork progression.” RNA–DNA hybrids formed during transcription (R-loops) induced chromosomal rearrangements in *Escherichia coli*, and their effects on genome stability were traced to stalled replication forks. [Link](https://doi.org/10.1101/gad.17010011)
10. Hershko-Shalev et al. 2016, PLoS Genetics. “Gifsy-1 Prophage IsrK with Dual Function as Small and Messenger RNA Modulates Vital Bacterial Machineries.” Coexpressing RNase H, which protects DNA by resolving R-loops, could rescue bacteria expressing AntQ, a *Salmonella* prophage protein that disrupted transcription termination and caused cell death. [Link](https://doi.org/10.1371/journal.pgen.1005975)

## Related conjectures

- [270. A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein](../../07-cellular-complexity/270-histone-h2a-in-a-bacterial-protein/conjecture.md)
- [269. A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase](../../07-cellular-complexity/269-compact-rna-polymerase-homolog/conjecture.md)
- [313. Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals](../../06-mobile-dna/313-candidate-sorting-signals-for-phage-heads/conjecture.md)
- [254. *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system](../../06-mobile-dna/254-bacterial-needle-genes-in-fungi/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Contractile injection systems of some bacteria may carry an RNA polymerase as cargo (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/311

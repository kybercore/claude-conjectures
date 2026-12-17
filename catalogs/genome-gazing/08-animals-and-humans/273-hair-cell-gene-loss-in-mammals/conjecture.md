---
id: 273
title: "Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Humans", "Gene evolution", "Signaling and physiology", "Gene gain and loss", "Gene loss", "Neuroscience", "Mammals", "Evolutionary genomics", "Inner-ear hair-cell biology", "gene loss", "vestibular hair cells", "cilia", "Placental mammals; mouse inner ear", "Animals", "Evolution", "Genes and RNA", "Genomes", "DNA reads", "Single-cell data", "RNA reads"]
related: [252, 14, 156, 229]
version: 3
released_at: "2026-12-17T16:21:44Z"
source: "https://conjectures.claude.com/genome-gazing/273"
---

# 273. Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals

## Teaser

Mice retain all five inner-ear hair-cell genes, whereas New World porcupines, quolls and two distantly related bats have each lost at least three.

## Significance if true

Hearing and balance depend on sensory hair cells in the inner ear, yet humans have lost several genes that mice express in these cells. These losses have mostly been studied singly rather than as co-lost sets. If the conjecture is correct, repeated joint loss in other mammals would mark the genes as a set. This set could be a small gene program that some lineages stopped needing. The same sensory cell type would thus use different gene repertoires in different mammals.

## Summary

Genome comparisons have cataloged many gene losses in humans [1] and other mammals [2][3]. Phylogenetic profiling infers shared function from shared losses, but searches that start from human proteins miss the genes that humans lack [4]. Aligned genomes of 447 placental mammals now show that five such genes (*KIF28*, *OFCC1*, *LRRC77*, *E230025N22Rik*, and *Gm32742*) were often lost in the same lineages, with a sixth gene, *TMEM274*, more loosely associated (Fig. 1a). Among these six genes, 69% of losses coincided with loss of at least three of the other genes, compared with at most 55% in unmatched random sets of genes lost in humans (Fig. 1b). Genomes outside the alignment partly reproduced this pattern. The five genes also share a site of expression: in mouse RNA-seq data, each is enriched 14- to 26-fold in vestibular hair-cell nuclei relative to neighboring cells (Fig. 1c). These five hair-cell genes may thus have been repeatedly lost together in several mammalian lineages, chiefly placentals.

![Five genes are expressed in a mouse inner-ear hair cell, all crossed out in humans and mostly crossed out in elephants, rhinos, pangolins, beaked whales, vesper bats, dormice and kangaroo rats, above bars showing that 69% of losses are shared, against at most 55% (unmatched human-lost) and 39% in random gene sets and up to 92% in sets chosen for joint loss, and that the five are enriched 14- to 26-fold in mouse vestibular hair cells.](figures/figure.svg)

**Fig. 1.** Five mouse hair-cell genes lost in humans may have decayed together in other mammals. (a) Mouse hair cells express all five (arrow and wavy lines for RNA). Seven nonprimate lineages each lost (crosses) at least four of six genes, counting the loosely associated sixth gene, *TMEM274*. Dashes mark proposed joint decay. (b) Across 447 placental mammals, 72 of the six genes’ 104 losses (69%) were shared (co-losses), meaning that the same lineage also lost at least three of the other five genes. The best random sets (gray bars) reached 55% for genes lost in humans (unmatched) and 39% for hair-cell or ciliary genes. However, the best searched set, a control chosen for co-loss as the six genes were, reached 92%, so selection bias could explain the excess over random sets. (c) Relative to neighboring cells (set to 1), RNA in mouse vestibular hair-cell nuclei is enriched 26-fold for *OFCC1*, 23-fold for *LRRC77*, 20-fold for *KIF28*, 17-fold for *E230025N22Rik*, 14-fold for *Gm32742*, and about 4-fold for *TMEM274*.

## Outcome

_None._

## Evidence

### E1. Aligned genomes of 447 placental mammals show that the five hair-cell genes and *TMEM274* are lost together more often than genes in random sets.

The aligned genomes were scanned for genes that tend to be lost in the same lineages. This scan identified five core genes that humans lack (*KIF28*, *OFCC1*, *LRRC77*, *E230025N22Rik*, and *Gm32742*) and a more loosely associated sixth gene, *TMEM274*. The loss of one gene was counted as a co-loss if the lineage had also lost at least three of the other five. By this definition, 72 of 104 losses (69%) were co-losses, compared with at most 39% in random sets of hair-cell or ciliary axoneme genes. Even random sets of genes lost in humans reached at most 55%, and matching them for how widely each gene was lost made little difference (at most 57%). Enamel genes, a known co-regulated program used as a benchmark, showed similar co-loss (median 73%, highest 87%). Many of the 104 losses occurred in primates, so the comparison was repeated without this group. Co-loss of the six genes then fell to 58% but still exceeded that of random hair-cell or axoneme sets (at most 49%; Fig. 2). Of the 22 nonprimate lineages with any loss, seven (elephants, dormice, kangaroo rats, vesper bats, rhinos, pangolins, and beaked whales) had lost at least four of the six genes (Fig. 1a). The core genes may therefore have been lost together repeatedly among placentals.

![Bars show that 69% of losses of the five hair-cell genes and TMEM274 in 447 placental mammals are co-losses, against at most 39% in random hair-cell or axoneme sets and at most 55% in unmatched random sets of genes lost in humans, and 58% against at most 49% without primates.](figures/ev-coloss-chart.svg)

**Fig. 2.** Five core hair-cell genes and *TMEM274* are lost together more often than genes in random sets, although selection bias could explain the excess. A co-loss is a gene loss (cross) in a lineage lacking at least four of a set's six genes. Across 447 placental mammals (top), 69% of these genes’ losses were co-losses. Random control sets reached at most 55% for genes lost in humans (unmatched) and 39% for hair-cell or axoneme genes (matched for number of losses). Without primates (bottom), the six genes reached 58%, compared with at most 49% for random hair-cell or axoneme genes.

**Limitations.** Selection bias could explain the excess over random sets, because the genes were chosen for co-loss in this same alignment. Some similarly chosen sets outscored the six genes, reaching up to 92% co-loss.

- **Data:** 447-mammal genome alignment (D1); GENCODE annotations (D6); Dated mammal phylogeny
- **Inputs:** The 447-mammal Cactus alignment to hg38 (Zoonomia and Kuderna 2023 genomes), GENCODE v44 exons of coding genes and unitary pseudogenes, and a dated mammalian tree (Upham 2019). Control pools of hair-cell genes, axoneme genes, enamel genes, background genes, and genes lost in humans.
- **Method:** A custom program, calibrated on published one-to-one orthologs [2], called losses by Fitch reconstruction and a three-state Dollo model. A call required a posterior probability of at least 0.9 and two inactivating mutations, or absence from a whole clade. The scan that identified the six genes was exploratory and did not use expression data. Co-loss had to hold in at least half of the species sharing a loss. Random hair-cell and axoneme sets were matched on the number of losses, whereas random sets of genes lost in humans were either unmatched or matched on both this number and the fraction of species lacking each gene. Searched sets were optimized by hill climbing. Excess loss of other hair-cell genes in affected lineages was measured against matched genes.
- **Outputs:** Co-loss for each gene set, counted by loss event and by independent lineage, the highest random and searched score for each pool, and other genes that share the pattern of loss.

### E2. Raw sequencing reads support most of the inactivating mutations, and mammalian genomes outside the alignment partly reproduce the co-loss.

Mutations in the five core genes and *TMEM274* were checked against raw reads from 28 lineages whose assemblies showed at least three losses. The reads supported 476 of 520 inactivating mutations (92%). Because the genes had been chosen from the alignment, their co-loss was retested outside it, in 109 long-read nonprimate genomes. Of the 13 new lineages (among 84 genomes outside clades already losing the genes) that had lost any core gene, four (New World porcupines, quolls and two distantly related bats) had lost at least three. Only 0.7 such lineages were expected for matched random genes (*P* = 0.009) or, in a separate count, about one for genes that are lost in humans or found only in mice (*P* = 0.03). However, the proportion of affected lineages with co-loss fell from 54% among aligned genera to 31% in the long-read genomes. By comparison, across 62 control sets optimized for co-loss in the alignment (searched sets), this proportion fell from 27% to only 5%. In the four lineages with co-loss, amino acid change accelerated about fourfold in inactivated copies of the core genes plus *TMEM274* and *Gm9195* (another hair-cell gene lost in humans). This sign of relaxed selection was shared by other inactivated genes (two- to fourfold) but not by a pool of 240 other hair-cell genes. As a group, though not necessarily individually, the pooled genes therefore appear to have remained under selection while the core genes decayed.

**Limitations.** Shared losses need not mean joint decay, because some lineages lost the genes in steps. Across 569 species, with related marsupials grouped, only 14 of 78 losses outside placentals were joint, below the 25% rejection line.

- **Data:** Mammal genome assemblies; Human reference genomes (D2); GENCODE annotations (D6)
- **Inputs:** Assemblies and raw reads from 28 lineages. A set of 109 long-read genomes from genera outside the alignment, a survey of 132 further mammalian genera, and genomes of 539 jawed vertebrate species outside placentals. Human hg38 and T2T-CHM13 v2.0 (GCA_009914755.4), nine long-read ape assemblies, GENCODE v44 transcripts, and GENCODE vM39 mouse proteins.
- **Method:** The core genes and *TMEM274* were scored in assemblies with a second gene-loss caller, and the mutations were checked against raw reads. The long-read genomes were scored with a further caller, and amino acid change in each gene group was measured relative to the genome. Outside the alignment, co-loss was defined as the loss of at least three genes in one lineage. Mouse proteins were searched against both human assemblies with tblastn. The long-read test and its thresholds, the survey’s calling rules and predictions, and the prediction outside placentals were specified in advance, whereas the dating of losses was exploratory.
- **Outputs:** Mutations supported by raw reads in each lineage, genes lost in each species or genus, the relative rate of amino acid change in each gene group, and the status of each gene in humans and chimpanzees.

### E3. Mouse inner-ear RNA-seq shows that the same five genes are strongly enriched in vestibular hair cells.

Expression was compared across cell types in public mouse inner-ear data, including single-cell RNA-seq of adult vestibular and cochlear hair cells [5]. Of the core genes, *Ofcc1* had already been reported to be expressed in hair cells. In adult vestibular hair-cell nuclei, RNA from each of the five core genes was 14 to 26 times as abundant as in neighboring cells (Fig. 3). Enrichment was also evident in cells sorted from the adult utricle, a vestibular organ, where *OFCC1*, *KIF28*, *LRRC77*, and the associated gene *TMEM274* each gave at least 282 reads in hair cells, compared with at most 13 in supporting cells. Beyond the vestibular organs, four of the core genes were expressed in cochlear hair cells, and a further gene, *Gm9195*, shared this pattern of vestibular enrichment and cochlear expression. Both *Gm9195* and the core gene *Gm32742* were matched to the ciliary EVC3 family, which humans and some other mammals are known to lack [6][7] and for which a ciliary EVC3.1–EVC3.2 complex was suggested [7]. Overall, the core genes share a cell type as well as a pattern of loss, even though they were identified without expression data.

![Under a drawing of mouse inner-ear cells, paired bars show RNA in vestibular hair-cell nuclei as a multiple of its level in neighboring cells: OFCC1 26, LRRC77 23, KIF28 20, E230025N22Rik 17, Gm32742 14 and TMEM274 about 4.](figures/ev-expression-chart.svg)

**Fig. 3.** Five core genes, often lost in the same mammalian lineages, are enriched in adult mouse vestibular hair cells. The diagram shows these inner-ear cells and the neighboring cells that serve as the control. Bars show each gene’s RNA level, measured by RNA-seq, in hair-cell nuclei relative to its level in neighboring cells, which is set to 1. Enrichment is 26-fold for *OFCC1*, 23-fold for *LRRC77*, 20-fold for *KIF28*, 17-fold for *E230025N22Rik*, and 14-fold for *Gm32742*. The associated gene *TMEM274*, which follows the core genes’ pattern of loss more loosely, is enriched only about 4-fold.

**Limitations.** Shared RNA expression alone cannot distinguish a co-regulated gene program from a protein complex. The core genes and *TMEM274* were detected together in only 5 of 139 utricle hair cells, partly because of dropout.

- **Data:** Mouse inner-ear RNA series (D4)
- **Inputs:** RNA series from the mouse inner ear: GSE274279 (adult nuclei), GSE283534 (adult vestibular and cochlear hair cells), GSE291228, GSE122732, GSE60019, SRP062324, SRP150747, and SRP227469. An atlas of embryonic and newborn mice (Qiu et al. 2024).
- **Method:** The analysis covered the six genes scored in the alignment and *Gm9195*, which was not scored there. Enrichment was the ratio of expression in hair cells to that in neighboring cells, and reads were counted per gene in sorted utricle cells. Protein contacts were predicted with Boltz-2. The fourfold and fivefold thresholds were specified in advance.
- **Outputs:** Fold enrichment and read count for each gene, and the number of single cells in which the core genes and *TMEM274* were all detected.

### E4. Mouse knockout data for two of the five genes do not reveal a function in hair cells.

Because mice retain the core genes, a hair-cell function could be sought in existing knockouts of *Kif28* and *Ofcc1*. The one *Kif28* line showed preweaning lethality, as none of 39 pups was a homozygous knockout. By contrast, *Ofcc1* knockouts survived and, when young, passed standard tests of hearing and balance. The International Mouse Phenotyping Consortium (IMPC), whose tests include a screen for hearing loss [8], did record an abnormal startle response in aged *Ofcc1* knockouts (*P* = 3 × 10⁻⁷). However, 26 of the 146 lines tested in the same batch were also scored as abnormal, and the response was normal in a second *Ofcc1* line. These data therefore leave the function of the core genes unresolved.

**Limitations.** A hair-cell function could have been missed because the *Ofcc1* knockouts may be incomplete. Unexplained lethality in *Kif28* knockouts may argue against these genes being dispensable, unless it reflects genotyping error or a damaged neighboring gene.

- **Data:** IMPC mouse phenotypes; Knockout mouse literature
- **Inputs:** Phenotypes of two *Ofcc1* knockout lines, one published (PMC3248446) and the other an IMPC line from the Jackson Laboratory. Startle calls for the 146 lines in that IMPC batch, and viability data for the *Kif28* line.
- **Method:** The two *Ofcc1* lines were compared by their existing results in standard tests of hearing, balance, and acoustic startle. The IMPC startle call was also compared with the calls for other lines in its batch. Viability of *Kif28* knockouts was measured as survival to weaning.
- **Outputs:** Hearing, balance, and startle phenotypes of each *Ofcc1* line, and survival to weaning of *Kif28* knockouts.

## Validation

_None._

## Follow-ups

*If five mouse hair-cell genes lost in humans decayed together in several other mammals…*

### Q1. Does KIF28 transport EVC3 proteins in mouse hair-cell kinocilia to support a signaling pathway humans lack?

A cilium that helps the inner ear sense head motion may, in some mammals, also handle chemical signals. Two of the five genes encode the kinesin motor KIF28 and a possible cargo from the ciliary EVC3 family. Both have relatives in ciliary signaling: the nematode kinesin KLP-6 helps certain sensory neurons release behavior-altering vesicles [9], and mouse EVC2 takes part in relaying Hedgehog signals [10]. An answer could uncover an inner-ear signal that mammals can lose while keeping hearing and balance.

### Q2. Did the same mammals also lose hair-cell enhancers of genes that other tissues still need?

The five missing genes may be only the visible part of a larger program that human hair cells lost. Program members needed in other tissues would stay intact but could lose the enhancers that activate them in hair cells. Similarly, distantly related fishes with reduced pelvic fins independently lost a *Pitx1* enhancer [11], and eye-specific enhancers evolved unusually fast [12] in subterranean mammals. Enhancers that decayed in humans, elephants, and vesper bats alike could identify better-studied program members and reveal which function became dispensable.

## Data sources

### D1. 447-mammal genome alignment

Cactus whole-genome alignment of 447 mammals referenced to human hg38, Zoonomia and 2023 primate genomes

### D2. Human reference genomes

Human hg38 and T2T-CHM13 v2.0 assemblies searched for breaks in the five core genes and *TMEM274*

- [GCA_009914755.4](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009914755.4/)

### D3. gnomAD 4.1.1 genomes

Site-level human variant tables, about 152,000 chromosomes, checked at the break positions

### D4. Mouse inner-ear RNA series

Public *Mus musculus* inner-ear RNA sequencing series, including adult vestibular and cochlear hair cells, and an atlas of mouse embryos and newborns (Qiu et al. 2024)

- [GSE274279](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274279)
- [GSE283534](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283534)
- [GSE291228](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE291228)
- [GSE122732](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE122732)
- [GSE60019](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE60019)
- [SRP062324](https://www.ncbi.nlm.nih.gov/sra/?term=SRP062324)
- [SRP150747](https://www.ncbi.nlm.nih.gov/sra/?term=SRP150747)
- [SRP227469](https://www.ncbi.nlm.nih.gov/sra/?term=SRP227469)

### D5. Mammal genome assemblies and raw reads

NCBI genome assemblies and SRA raw reads used to check inactivating mutations and to score the genes outside the alignment

### D6. GENCODE annotations

GENCODE v44 human transcripts and vM39 mouse proteins

## References

1. Zhang et al. 2010, Genome Biology. “Identification and analysis of unitary pseudogenes: historic and contemporary gene losses in humans and other primates.” A human–mouse orthology screen found 76 fixed human unitary pseudogenes and 11 segregating ones, with losses dated across primate lineages at a uniform rate. [Link](https://doi.org/10.1186/gb-2010-11-3-r26)
2. Sharma et al. 2018, Nature Communications. “A genomics approach reveals insights into the importance of gene losses for mammalian adaptations.” A filtered genome-alignment pipeline detected gene losses across 62 placental mammals, misclassifying at most 0.33% of 13,486 human genes with 1:1 orthologs in mouse, rat, cow, and dog. [Link](https://doi.org/10.1038/s41467-018-03667-1)
3. Kirilenko et al. 2023, Science. “Integrating gene annotation with orthology inference at scale.” TOGA integrated structural gene annotation with orthology inference from genome alignments, scaled to 488 mammal and 501 bird assemblies, and detected gene losses. [Link](https://doi.org/10.1126/science.abn3107)
4. Dobbelaere et al. 2023, The EMBO Journal. “A phylogenetic profiling approach identifies novel ciliogenesis genes in Drosophila and C. elegans.” Phylogenetic profiling seeded from the human proteome across 159 genomes defined a 386-gene ciliary cluster, so only genes with human orthologs could be recovered. [Link](https://doi.org/10.15252/embj.2023113616)
5. Xu et al. 2025, eLife. “The dual molecular identity of vestibular kinocilia bridges structural and functional traits of primary and motile cilia.” Single-cell RNA sequencing of adult vestibular versus cochlear hair cells showed vestibular enrichment of axonemal cilia genes, conserved in zebrafish and human vestibular hair cells. [Link](https://doi.org/10.7554/elife.108071)
6. Sigg et al. 2017, Developmental Cell. “Evolutionary Proteomics Uncovers Ancient Associations of Cilia with Signaling Pathways.” EVC3.1 and EVC3.2 were ciliary proteins absent from some mammalian genomes, including human, indicating selective loss despite broad conservation of the ancestral ciliary repertoire. [Link](https://doi.org/10.1016/j.devcel.2017.11.014)
7. Pusapati et al. 2014, Developmental Cell. “EFCAB7 and IQCE Regulate Hedgehog Signaling by Tethering the EVC-EVC2 Complex to the Base of Primary Cilia.” EFCAB7 and IQCE anchored the EVC–EVC2 complex at the base of cilia for Hedgehog signaling, and evolutionary analysis found EVC3 recently lost in certain mammals, including humans. [Link](https://doi.org/10.1016/j.devcel.2014.01.021)
8. Bowl et al. 2017, Nature Communications. “A large scale hearing loss screen reveals an extensive unexplored genetic landscape for auditory dysfunction.” An ABR screen of 3006 IMPC mouse knockout strains, with statistical filtering and manual curation, identified 67 candidate hearing loss genes, 52 of them novel. [Link](https://doi.org/10.1038/s41467-017-00595-4)
9. Wang et al. 2014, Current Biology. “C. elegans Ciliated Sensory Neurons Release Extracellular Vesicles that Function in Animal Communication.” In *Caenorhabditis elegans*, specific ciliated sensory neurons required the kinesin KLP-6 to release polycystin-carrying vesicles into the environment, and vesicles from wild-type animals induced male tail-chasing. [Link](https://doi.org/10.1016/j.cub.2014.01.002)
10. Dorn et al. 2012, Developmental Cell. “A Smoothened-Evc2 Complex Transduces the Hedgehog Signal at Primary Cilia.” In mouse cells, EVC2 associated with Smoothened in a distinct ciliary compartment, and disabling EVC2 blocked Hedgehog signaling. [Link](https://doi.org/10.1016/j.devcel.2012.07.004)
11. Chen et al. 2023, Molecular Biology and Evolution. “Whole-genome Comparisons Identify Repeated Regulatory Changes Underlying Convergent Appendage Evolution in Diverse Fish Lineages.” In fishes with reduced fins, recurrent deletions of conserved sequences were enriched for appendage-development functions, and distantly related pelvic-reduced species had independently lost the same *Pitx1* enhancer. [Link](https://doi.org/10.1093/molbev/msad188)
12. Partha et al. 2017, eLife. “Subterranean mammals show convergent regression in ocular genes and enhancers, along with adaptation to tunneling.” In subterranean mammals, eye-specific enhancers showed convergently accelerated evolution, whereas enhancers active outside the eye did not. [Link](https://doi.org/10.7554/elife.25884)

## Related conjectures

- [252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1](../../08-animals-and-humans/252-pd-1-loss-in-wild-mammals/conjecture.md)
- [14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes](../../08-animals-and-humans/014-jerboas-that-may-lack-gamma-delta-t-cells/conjecture.md)
- [156. The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog](../../07-cellular-complexity/156-candidate-partner-of-arisong-rna/conjecture.md)
- [229. Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice](../../08-animals-and-humans/229-frogs-that-may-lack-brca1/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/273

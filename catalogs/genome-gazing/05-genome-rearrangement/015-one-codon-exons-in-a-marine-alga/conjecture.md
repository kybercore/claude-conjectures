---
id: 15
title: "Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Protists and algae", "RNA processing", "Genome rearrangement", "Marine", "Splicing and RNA processing", "Introns and inteins", "Recombination", "Algae", "Genome evolution", "Protist genomics", "microexons", "exon shuffling", "cryptophytes", "Cryptophyte alga Storeatula and a close relative", "Plants and algae", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [92, 115, 1, 12]
version: 7
released_at: "2026-12-17T16:18:51Z"
source: "https://conjectures.claude.com/genome-gazing/15"
---

# 15. Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long

## Teaser

One *Storeatula* genome contains about 4,100 one-codon exons, and DNA reads from a close relative show some of them in a different order.

## Significance if true

Proteins can evolve through point mutations, which replace single amino acids, and through exon shuffling, which moves whole protein segments. If the conjecture is correct, shuffling in the marine alga *Storeatula* would move exons that are only one codon long. Exchanging one such exon for another would replace a single amino acid without shifting the reading frame, and the change would be inherited. A gene could thus evolve by moving individual codons as well as by mutating them.

## Summary

Known units of rearrangement include antibody gene segments [1] and whole protein-coding repeats in brown algae [2][3] and nematodes [4][5]. Microexon-like gene organization is also known, for example in more than 50 NACHT and WD-repeat paralogs of the truffle *Tuber melanosporum* [6]. A reanalysis of one *Storeatula* genome [7] now points to a much smaller unit of rearrangement, the one-codon exon. Thousands of these exons lie in tandem cassettes, each running from a CTCAG motif in one intron to the same motif in the next (Fig. 1a). Cassettes that recur in the genome tend to stay whole but change neighbors. The two halves of a cassette, on either side of its exon, keep a similar neighbor across the exon in 91% of cases but across CTCAG in only 8% (means over 64 types of half; Fig. 1b). In DNA reads from a related strain, low-copy cassettes used as markers have also changed order in 7 of the 19 genes compared, whereas about one was expected by chance. *Storeatula* may thus heritably exchange and reorder its cassettes, mostly at CTCAG, replacing single amino acids while preserving the reading frame (Fig. 1a).

![Usual exon shuffling changes whole protein segments, whereas a proposed exchange of Storeatula cassettes, each a one-codon exon between two CTCAG motifs, replaces single amino acids, above bars showing that neighbors are kept across the exon (91%) but rarely across CTCAG (8%) and that 7 of 19 genes have a new order in related strains, against 1.23 expected by chance and 0 of 58 in a same-strain control.](figures/figure.svg)

**Fig. 1.** The alga *Storeatula* may heritably shuffle one-codon exons. (a) Usual exon shuffling swaps protein segments, whereas the exchange of cassettes, which each span one exon between intronic CTCAG motifs, would occur mostly at CTCAG and replace single amino acids in frame. Numbers track exon order, and dashes mark proposed or expected outcomes. (b) Recurring cassette halves, which flank the exon, keep a similar neighbor (at least 90% identical) across the exon (within cassettes) in 91% of cases but across CTCAG (between cassettes) in 8% (means over 64 types of cassette half). (c) Relative to strain K-1488, low-copy cassettes (found in at most three genes) are reordered in 7 of 19 genes compared in related strains, compared with 1.23 expected by chance and 0 of 58 in a same-strain control (a second K-1488 stock). In comparisons not plotted, single-copy cassettes were reordered in 2 of 11 genes, possibly by chance, and two other same-strain controls showed apparent reordering.

## Outcome

_None._

## Evidence

### E1. One *Storeatula* genome assembly contains thousands of one-codon exons, most of them in cassettes that change neighbors mainly at the intron motif CTCAG.

A reanalysis of the assembly of strain K-1488 [7] found about 4,100 one-codon exons in 299 tandem arrays, some of which appear to encode loops of receptor-like proteins. The introns within arrays usually contain CTCAG (87% of 3,988 examined), so most of the exons lie in cassettes that run from one CTCAG to the next. Each cassette is about 100 nucleotides long and has two halves, one on either side of its exon. If cassettes move as units, the same two halves should recur together in the genome, but beside different neighbors. Indeed, averaged over 64 types of recurring half, the halves kept a similar neighbor across the exon in 91% of cases but across CTCAG in only 8%. Likewise, where two recent copies of a cassette had different neighbors (about 1,180 pairs), the copies’ sequence identity was 95–98% up to CTCAG but fell to chance levels just beyond it (Fig. 2). Both patterns suggest that cassettes have been exchanged in this strain, mostly at CTCAG.

![Two aligned copies of a cassette are 95–98% identical up to CTCAG but at chance level in their different neighbors, above bars showing that cassette halves keep a similar neighbor in 91% of cases across the one-codon exon and 8% across CTCAG.](figures/ev-linkage-chart.svg)

**Fig. 2.** Cassettes in one *Storeatula* assembly change neighbors mainly at the intron motif CTCAG. Each cassette spans about 100 nucleotides between CTCAG motifs, with two halves flanking a one-codon exon. Above, recent cassette copies with different neighbors share 95–98% sequence identity up to CTCAG (vertical lines) but only chance-level identity beyond it. Below, recurring halves keep a similar neighbor (at least 90% identical between occurrences) in 91% of cases across the exon but in 8% across CTCAG, averaged over 64 types of half. Ordinary recombination or assembly errors could also explain these patterns.

**Limitations.** Ordinary recombination or assembly errors could produce the same changes of neighbor. Linkage between neighbors broke at CTCAG but not at control motifs in K-1488, a pattern found in only 3 of 9 other strains.

- **Data:** *Storeatula* reference genome (D1); Related strain reads (D2); Other cryptophyte assemblies (D6)
- **Inputs:** The *Storeatula* K-1488 assembly (GCA_965120275.1) and raw reads (PRJEB79909) [7], and reads from nine other strains for the linkage test.
- **Method:** Exons, cassettes, and arrays were identified with custom programs, and introns were counted in arrays chosen without regard to CTCAG. Linkage was measured at CTCAG and at three control intron motifs, as the chance-corrected agreement between the two flanking eight-nucleotide sequences. The neighbor count, the linkage tests, and the 90% threshold for breakpoints at CTCAG were specified in advance. An 80% threshold, specified for orthologous arrays, was applied instead to paralogous arrays within assemblies, because only 1 of 316 arrays called for that test could be matched to an ortholog. The identification of CTCAG was exploratory, as was the conclusion that exchange occurs mostly at this motif.
- **Outputs:** The percentage of cases in which cassette halves keep a similar neighbor (mean over types of half), sequence identity between cassette copies up to and beyond CTCAG, and linkage for each motif and strain. Further outputs were the share of breakpoints at CTCAG in each species and, among informative cassette blocks gained or lost between paralogs, the share with both ends at CTCAG.

### E2. Short DNA reads from a closely related strain show a new order of low-copy cassettes in several genes, some of them receptor-like.

If reordering is heritable, related strains should carry the same cassettes in different orders. Low-copy cassettes, which occur in at most three genes of *Storeatula* K-1488, were therefore used as markers of order in two related strains (Fig. 3a). Of the 303 genes with arrays of one-codon exons in another count, only 19 could be compared in this way. In seven of these, the markers were in a new order, compared with 1.23 genes expected by chance (*P* = 0.0002; Figs. 1c, 3b). By contrast, a second stock of K-1488 itself did not show reordering in any of the 58 genes that could be compared (Fig. 3b). All seven new orders, four of them in receptor-like genes, were found in NIES-702, a strain about 99.8% similar to K-1488. Only one of these orders was reconstructed in full, in an 18-exon gene of unknown function that has two differing copies in NIES-702. One copy had 17 exons in a new order, which was supported by 190 read pairs, whereas none supported the K-1488 order. Cassette order thus appears to differ between closely related strains.

![A read pair from strain NIES-702 links two cassettes in the order opposite to that of Storeatula K-1488, and columns show a new cassette order in 7 of 19 genes in related strains, four of them receptor-like, against 1.23 expected by chance and 0 of 58 in a second K-1488 stock.](figures/ev-retest-chart.svg)

**Fig. 3.** Cassette order appears to differ between *Storeatula* K-1488 and the related strain NIES-702. (a) Read pairs reveal order by linking low-copy cassettes, DNA units that each carry a one-codon exon and occur in at most three K-1488 genes. (b) Of 19 genes compared in two related strains, 7 (4 receptor-like, all 7 in NIES-702) showed a new order, compared with 1.23 expected by chance from randomly substituted cassettes (*P* = 0.0002). A second K-1488 stock, a same-strain control, showed a new order in 0 of 58 genes, although two other same-strain controls, not plotted, showed apparent reordering.

**Limitations.** The new orders could reflect past gene conversion among paralogs, because most new links joined cassettes from different genes. Two controls comparing a strain with itself also showed apparent reordering, so false positives are possible.

- **Data:** *Storeatula* reference genome (D1); Related strain reads (D2); Tuning strain reads (D3)
- **Inputs:** The 303 array-containing genes of K-1488 (GCA_965120275.1) [7] served as the reference. Test reads (PRJNA1326581, PRJNA1315275) came from NIES-702 (deposited as *Rhodomonas falcata*, a species the same revision would merge with *R. chrysoidea* into *R. salina* [8]; SRR35773209) and an unnamed relative in a mixed culture (SRR35355721, SRR35355722). Control reads came from a second K-1488 stock (SRR35773089), and four strains were used for calibration (SRR14100065, SRR35773084, SRR35899281, ERR13913813). Further reads came from NIES-702 (SRR35773210) and the near-identical NIES-701 (deposited as *Rhodomonas chrysoidea*, SRR35773034). A recent revision proposes that *Storeatula* is a life-cycle stage of related genera rather than a genus [8].
- **Method:** Custom programs linked markers that shared at least two read pairs, and each reference order had to be supported by five nanopore molecules. A gene was compared if it had two linked markers with unambiguous neighbors, and it was counted as reordered if a link opposed the reference order and was absent from K-1488 reads. Of two marker sets compared in the calibration strains, the wider (low-copy) set was used. The 18-exon gene, one of the seven, had already appeared reordered in a calibration strain (6 of 18 without it), and counting only whole cassettes gave 5 of 16 genes. The test of cassette order, which required a new order in at least five genes and at least 20% of those compared, with *P* below 0.01, was specified in advance. The 18-exon reconstruction and the count of links between genes were exploratory.
- **Outputs:** The numbers of genes compared and reordered for each marker set, with chance expectations and *P* values, and the number of read pairs supporting each order of the 18-exon gene.

### E3. Nanopore sequencing across whole *Storeatula* arrays also shows new cassette orders, in a single read and in one duplicated gene.

In a reanalysis of nanopore reads from strain K-1488 [7], 7,738 molecules spanned a whole array of one-codon exons and so gave its exon order without reconstruction. One of these molecules was reordered relative to its locus, whereas all 38 others from that locus (31 spanning the whole array, 7 in part) had the assembled order (Fig. 4). The reordered molecule lacked exon 2, and its remaining exons ran 1, 7, 8, 9, 6, 3, 4, 5, 10, 11. Sequencing indels do not explain this order, because the molecule needed 333 edits to align to the assembled array but only 76 to align to a reordered array. Of the four new junctions, three lay exactly at CTCAG, and the fourth lay within a 25-nucleotide stretch that ends at this motif and is shared by the two joined sequences. The molecule’s locus belongs to a gene family of unknown function that does not include the seven genes whose exon order differs between strains. In another gene of this family, three exons occurred in two orders (1, 2, 3 and 2, 3, 1) that were about equally common (34 and 35 molecules; Fig. 4). The sequences flanking the two orders diverged about 8 kb away, indicating an inherited gene duplication.

![Exon maps with bars of read counts show exons 1 to 11 in the assembled order in 38 reads (7 partial) but in the order 1, 7, 8, 9, 6, 3, 4, 5, 10, 11 in one unconfirmed read, while a duplicated gene has the order 1, 2, 3 in 34 reads and 2, 3, 1 in 35, with flanks that diverge about 8 kb away.](figures/ev-molecule-chart.svg)

**Fig. 4.** Nanopore reads spanning whole *Storeatula* arrays of one-codon exons show new exon orders. Bars count reads per order, and crossing lines track exons between maps. At top, one read is reordered but could be a chimera, whereas the other 38 from its locus (same-locus control; 31 spanning the whole array, 7 spanning part of it) match the genome assembly. Diamonds mark four new junctions, three exactly at CTCAG, the intronic motif on either side of each exon. Below, another gene has two orders (34 reads for copy A and 35 for copy B), whose flanking sequences diverge about 8 kb away, indicating an inherited duplication.

**Limitations.** The new exon orders could reflect template-switching artifacts or old duplication and decay rather than ongoing reordering. Reordered molecules beyond one unconfirmed read were expected but not found in this *Storeatula* strain or its relative *Rhinomonas*.

- **Data:** Nanopore DNA reads (D4); *Storeatula* reference genome (D1)
- **Inputs:** Nanopore DNA reads from *Storeatula* K-1488 [7] (run ERR13913426, 13,022 molecules examined) and reference loci from its assembly (GCA_965120275.1). A further 1,164 molecules came from *Rhinomonas*.
- **Method:** Junctions were identified by aligning the molecules to K-1488 loci with a custom program, and minimap2 (map-ont settings) provided a separate check of the reference orders. Another custom program measured the edit distance from the reordered molecule to the assembled and reordered arrays.
- **Outputs:** Each molecule’s exon order and junction positions, the number of edits for each candidate order, and the number of molecules supporting each copy of the duplicated gene.

### E4. RNA-seq reads from related algae suggest that a new exon order can reach spliced mRNA.

Spliced reads from relatives of *Storeatula* were searched for reordering of the one-codon exons that encode protein loops. New orders appeared in two rare transcripts, both from the same gene family as the reordered nanopore molecule from *Storeatula*. In *Rhinomonas*, one mRNA fragment had a new order, compared with 49 that had the common order. In a *Rhodomonas salina* culture, two fragments carried all 23 codons of a loop in a new order, compared with 1,048 that had the common order. Stronger evidence came from a separate, targeted test of the 18-exon gene that is reordered between *Storeatula* K-1488 and the related strain NIES-702. In two *Rhodomonas* stocks, the mRNA of this gene had 17 exons in a third order, found in neither of those strains. At all 13 exons that could be read, this third order matched the DNA of a related strain used for calibration, so it is not an additional reordering. The agreement between mRNA and DNA suggests that an array can still be transcribed and spliced after reordering.

**Limitations.** Both rare transcripts could have arisen without DNA rearrangement, through reverse transcription artifacts or trans-splicing. Three *R. salina* stocks were expected to differ in exon order but matched in all 20 protein loops compared.

- **Data:** *Rhodomonas salina* mRNA (D5)
- **Inputs:** RNA reads came from *R. salina* (PRJNA749794, 31 runs including SRR15274643 and SRR15274644), two *Storeatula* strains and *Rhinomonas*, which also supplied DNA reads. The search of relatives covered 11,872 fragments that spanned a whole loop. The targeted test of the 18-exon gene used *R. salina* RNA reads (SRR28814154 and DRR464106, the latter deposited as *Rhodomonas* sp. Hf-1).
- **Method:** Spliced reads were scanned with a custom program for loop-coding sequences that carry the codons of a more common loop in a different order. These candidate orders were then sought in DNA molecules from the same array. The threshold of three further reordered mRNAs was specified in advance, whereas the relaxed criterion was exploratory.
- **Outputs:** For each loop, the numbers of mRNA fragments and DNA molecules with the new order and with the common one.

## Validation

_None._

## Follow-ups

*If the alga Storeatula heritably shuffles cassettes that each carry a one-codon exon…*

### Q1. Can cassettes invade ordinary introns and build new protein loops one amino acid at a time?

Movable codons could let a protein gain new sequence gradually, with selection testing each addition. Ordinary introns can contain the CTCAG motif by chance, and a cassette inserted there would bring one codon, its own splice sites, and a target for the next cassette. Other short mobile elements have created many introns [9] in the alga *Micromonas* and added in-frame segments to unrelated genes [10] in *Rickettsia* bacteria. An answer might show how cassette arrays begin and whether they are still spreading.

### Q2. Do shuffled genes evolve through amino acid replacements that no single point mutation can make?

Codon swapping would offer a natural test of how much the genetic code constrains protein evolution. In the bacterial enzyme TEM-1, the code limits which adaptive changes are explored [11], whereas artificial triplet exchange gave replacements requiring multiple base changes [12]. A cassette swap could change three bases as easily as one, so replacements within *Storeatula* arrays should depend less on codon similarity. An answer could show whether changes normally out of reach contribute to adaptation in nature once they become accessible.

## Data sources

### D1. *Storeatula* reference genome

*Storeatula* K-1488 genome assembly and reads used as the reference

- [GCA_965120275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965120275.1/)
- [PRJEB79909](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB79909)
- [SRR35773089](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773089)

### D2. Related strain reads

Short DNA reads of NIES-702 (deposited as *Rhodomonas falcata*) and the near-identical culture NIES-701 (deposited as *Rhodomonas chrysoidea*), and of an unnamed relative in a mixed culture, for the reordering test

- [PRJNA1326581](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1326581)
- [PRJNA1315275](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1315275)
- [SRR35773209](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773209)
- [SRR35773210](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773210)
- [SRR35773034](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773034)

### D3. Tuning strain reads

Short DNA reads of four other cryptophyte strains used for calibration

- [SRR14100065](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14100065)
- [SRR35773084](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35773084)
- [SRR35899281](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899281)
- [ERR13913813](https://www.ebi.ac.uk/ena/browser/view/ERR13913813)

### D4. Nanopore DNA reads

*Storeatula* K-1488 nanopore DNA reads containing the reordered molecule

- [ERR13913426](https://www.ebi.ac.uk/ena/browser/view/ERR13913426)

### D5. *Rhodomonas salina* mRNA

mRNA reads of *Rhodomonas salina* containing a reordered transcript

- [PRJNA749794](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA749794)
- [SRR15274643](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15274643)
- [SRR15274644](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15274644)

### D6. Other cryptophyte assemblies

Genome assemblies of related cryptophytes, including *Rhinomonas nottbeckii*

- [GCA_965120255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965120255.1/)
- [GCA_965233955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965233955.1/)

## References

1. Tonegawa 1983, Nature. “Somatic generation of antibody diversity.” This review described how scattered germ-line immunoglobulin gene segments are assembled by somatic recombination into complete genes during lymphocyte development, with somatic mutation further diversifying antibodies. [Link](https://doi.org/10.1038/302575a0)
2. Zambounis et al. 2011, Molecular Biology and Evolution. “Highly Dynamic Exon Shuffling in Candidate Pathogen Receptors ... What if Brown Algae Were Capable of Adaptive Immunity?” Mining the *Ectocarpus siliculosus* genome, the study found candidate immune receptors whose LRR and TPR repeats are each encoded by an exon and intensely shuffled. [Link](https://doi.org/10.1093/molbev/msr296)
3. Teng et al. 2024, Frontiers in Plant Science. “Exon shuffling and alternative splicing of ROCO genes in brown algae enables a diverse repertoire of candidate immune receptors.” Across four brown algae, ROCO LRRs were each encoded by separate 72-bp exons (except in two gene groups), alternatively spliced into variants in *Ectocarpus*, favoring splicing over unreported somatic recombination for generating binding diversity. [Link](https://doi.org/10.3389/fpls.2024.1445022)
4. Eves-van den Akker et al. 2014, PLoS Pathogens. “Identification and Characterisation of a Hyper-Variable Apoplastic Effector Gene Family of the Potato Cyst Nematodes.” Cloned *Globodera pallida* HYP effector genes varied greatly in tandem repeat number, sequence, and order, and individual nematodes differed in number, length, and presence of these genes. [Link](https://doi.org/10.1371/journal.ppat.1004391)
5. Hanlon et al. 2026, PLoS ONE. “Diversity at the HYP1 locus in potato cyst nematodes does not result from developmentally-programmed somatic mutations.” Deep long-read sequencing of inbred and field potato cyst nematodes found too few rare *HYP1* alleles for somatic editing, favoring homology-directed rearrangements over evolutionary time. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13577501/)
6. Iotti et al. 2012, Fungal Biology. “Self/nonself recognition in *Tuber melanosporum* is not mediated by a heterokaryon incompatibility system.” More than 50 paralogous NWD (NACHT and WD-repeat) genes of *Tuber melanosporum*, none with a HET domain, shared a conserved gene organization similar to the microexon genes of *Schistosoma mansoni*. [Link](https://doi.org/10.1016/j.funbio.2011.11.009)
7. Bulzu et al. 2025, Microbiome. “Lineage-specific expansions of polinton-like viruses in photosynthetic cryptophytes.” Long-read Nanopore and Illumina sequencing produced a high-quality assembly of marine *Storeatula* sp. K-1488, deposited with raw reads in ENA, which harbored 101 integrated polinton-like viruses. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12220804/)
8. Saburova et al. 2026, European Journal of Phycology. “Taxonomic implications of revealing dimorphism in the Pyrenomonadaceae (Cryptophyceae): how many genera?” Genetically identical pairs of morphotypes in the Pyrenomonadaceae led the authors to propose abolishing the genus *Storeatula* as a life-cycle stage of related genera and to erect the new genus *Eomonas*. [Link](https://doi.org/10.1080/09670262.2026.2696474)
9. Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” Short DNA transposons, each carrying one splice site, independently generated hundreds to thousands of introns in the algae *Micromonas pusilla* and *Aureococcus anophagefferens*. [Link](https://doi.org/10.1038/nature20110)
10. Ogata et al. 2000, Science. “Selfish DNA in Protein-Coding Genes of Rickettsia.” A 150-base-pair repeat was found inserted in frame in 19 *Rickettsia conorii* open reading frames, suggesting a possible role for selfish DNA in creating new protein sequences. [Link](https://doi.org/10.1126/science.290.5490.347)
11. Firnberg and Ostermeier 2013, Nucleic Acids Research. “The genetic code constrains yet facilitates Darwinian evolution.” Analyses of TEM-1 β-lactamase and two other genes found that the genetic code constrained adaptive exploration of sequence space, while restricting strongly harmful mutations and enriching adaptive ones. [Link](https://doi.org/10.1093/nar/gkt536)
12. Baldwin et al. 2008, Nucleic Acids Research. “Expanded molecular diversity generation during directed evolution by trinucleotide exchange (TriNEx).” Random trinucleotide exchange in the TEM-1 β-lactamase gene produced many amino acid substitutions that were accessible only by changing at least two nucleotides of a codon. [Link](https://doi.org/10.1093/nar/gkn358)

## Related conjectures

- [92. Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain](../../03-splicing/092-one-codon-exons-in-fungal-het-genes/conjecture.md)
- [115. Ectocarpales brown seaweeds may shuffle receptor exons into new, heritable combinations at an intronic palindrome](../../05-genome-rearrangement/115-exon-shuffling-in-brown-seaweeds/conjecture.md)
- [1. Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons](../../03-splicing/001-exons-shorter-than-a-codon/conjecture.md)
- [12. A gut phage recombinase may shuffle nonidentical repeats within a gene](../../05-genome-rearrangement/012-shuffling-within-a-phage-gene/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/15

---
id: 306
title: "Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Phages", "Protein structure", "Phages and archaeal viruses", "Protein splicing", "Introns and inteins", "Microproteins", "Protein biochemistry", "Phage genomics", "split inteins", "ribonucleotide reductase", "protein trans-splicing", "Microbes", "Proteins", "Evolution", "Genomes", "DNA reads"]
related: [34, 83, 313, 69]
version: 1
released_at: "2026-12-17T16:22:04Z"
source: "https://conjectures.claude.com/genome-gazing/306"
---

# 306. Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues

## Teaser

N-terminal intein fragments usually have about 100 residues, but one predicted in phage KARL-1 has only 12, fewer than any reported in nature.

## Significance if true

Split inteins allow one protein to be built from two genes. Each gene product carries an intein fragment, and these fragments pair, excise themselves and splice the products together. The N-terminal fragment is usually long, but in a few known natural inteins it is just a short peptide. If the conjecture is correct, many more such inteins, now predicted from phages and metagenomes, would splice ribonucleotide reductases and ATPases. A seemingly rare form of splicing would thus be a recurring way to assemble enzymes.

## Summary

Protein *trans*-splicing [1] usually pairs an N-terminal intein fragment (N-intein) of about 100 residues with a C-terminal partner (C-intein). Much shorter N-inteins can also splice [2][3][4], including some engineered ones of 11–12 residues [5], but the shortest reported in nature has 15 residues [6]. A reanalysis of the *Acinetobacter* phage KARL-1 genome [7] now predicts a natural N-intein of only 12 residues in ribonucleotide reductase, and independently sequenced relatives share this fragment. A search of public genomes and metagenomes extends this prediction to 195 groups of related sequences with similarly short N-inteins, in this enzyme and in ATPases (Fig. 1a). In 188 of these groups, the N-intein begins with the cysteine used in splicing, although the search did not require this residue (Fig. 1b). Moreover, a sample of the C-inteins is under purifying selection, which argues against their decay. The predicted N-inteins, only 12–20 residues long, may thus pair with their C-inteins to splice the enzymes that carry them.

![A usual N-intein of about 100 residues pairs with its C-intein and splices two enzyme halves, predicted N-inteins of only 12–20 residues may do the same, and bars show that nearly all begin with cysteine and that sampled C-inteins are under purifying selection.](figures/figure.svg)

**Fig. 1.** Predicted split inteins with unusually short N-terminal fragments (N-inteins) may splice enzymes. (a) An N-intein usually pairs with a C-terminal fragment (C-intein), and both excise themselves, joining the enzyme halves. Short N-inteins in 195 predicted groups of related sequences may do likewise. Brackets mark gene products, dashes mark proposed features, beads represent residues (12 in phage KARL-1; 15 in the shortest N-intein known in nature), and only N-intein boxes are to scale. (b) The splicing cysteine, which the search did not require, begins the N-intein in 188 of these 195 groups, compared with 7 of 19 other search hits. These hits are groups assigned to neither enzyme’s insertion site and are a weak control because many have doubtful intein boundaries. (c) The ratio of nonsynonymous to synonymous substitution rates (dN/dS) is 0.13 for C-inteins at 16 loci (whisker, 95% interval 0.09–0.21), compared with 0.05 for the adjoining enzyme sequence (control) and about 1 expected under decay.

## Outcome

_None._

## Evidence

### E1. Genome sequences of phage KARL-1 and four relatives predict an N-intein of only 12 residues in a split ribonucleotide reductase subunit, NrdA.

Phage KARL-1 encodes the large subunit of aerobic ribonucleotide reductase (NrdA) in two genes, separated by a gap of 879 nucleotides. Although the published annotation [7] does not mention an intein, a reanalysis predicted that the first gene ends with an N-intein and the second begins with a C-intein. Together, the two genes encode the motifs used in splicing: an initial cysteine (Cys1), two internal motifs (the block B histidine and block F), and a terminal His–Asn followed by cysteine. A contiguous intein can appear split because of sequencing errors, but relatives from four independent projects shared KARL-1’s N-intein, gap length, and C-intein start, which argues against such errors. The length of the N-intein depends on where NrdA ends and the intein begins, so this boundary was inferred from unsplit homologs and then checked against sister phages that lack the intein. Compared with these phages, and with all 36 public phage genomes that closely match the intein’s flanking sequences, KARL-1 carries an in-frame insertion of exactly 1,308 nucleotides. This insertion spans both intein fragments and begins just 12 codons before the first gene’s stop codon. The predicted N-intein is thus shorter than the reported natural minimum of 15 residues [6] (Fig. 1a).

**Limitations.** Splicing is untested, and the protein halves could work without being joined, as those of another split NrdA do [8]. A 12-residue N-intein could also be too short to bind or fold with the C-intein.

- **Data:** KARL-1 genome (D1); KARL-1 relative assemblies (D2)
- **Inputs:** The KARL-1 genome [7] (GenBank MH713599, RefSeq NC_049441) and its proteins YP_009881478.1 and YP_009881480.1. Assemblies of relatives from four samples: ERR10789811 (PRJEB40383), SRR22356103 (PRJNA903810, filed as pig feed), SRR10769897 (PRJNA591725, swine wastewater), and SRR35305817 (PRJNA1321884). Intein-free sister phages from 13 sequencing runs, including SRR11702762, and 36 public phage genomes (23 distinct) with flanking sequences at least 88% identical to those of the KARL-1 intein. RNA reads covering one split locus of phage PA5oct during infection (PRJNA534259).
- **Method:** The boundary between NrdA and the N-intein was located by protein alignment to unsplit homologs and by DNA alignment to intein-free sister phages. C-inteins were aligned with MAFFT (localpair, up to 1,000 iterations) to identify their motifs. A custom program counted, by dynamic programming, the fewest single-nucleotide frameshifts and stop-codon read-throughs needed to fuse the two genes. The recurrence, error-count and motif tests were specified in advance, but relatives were selected at 85% or greater nucleotide identity rather than the planned 70% amino acid identity in the C-intein.
- **Outputs:** N-intein length, gap length, and minimum number of errors needed for fusion in each assembly. Splicing motifs in KARL-1, and the length of its insertion relative to intein-free sister phages.

### E2. Public genomes and metagenomes extend the prediction to 195 groups of short N-inteins (12–20 residues), nearly all beginning with the cysteine used in splicing.

An exploratory search for additional short N-inteins, seeded with KARL-1 and with *Pseudomonas aeruginosa* jumbo phages of the PA5oct group, yielded 40 candidate loci. Nearly all lay at one of two insertion sites, either in NrdA or, like the known VidaL split inteins, in the ATP-binding P-loop of ATPases. Of the 40 candidates, 38 (31 distinct N-inteins) had an intact C-intein and the splicing motifs, but this first search had in effect selected for some of those motifs. By contrast, a larger search started from C-intein genes and kept N-inteins of up to 20 residues without selecting for motifs. At the same two sites, it predicted 364 loci with short N-inteins, which fell into 195 groups at 90% identity (C-intein plus 80 adjoining enzyme residues). The N-intein began with cysteine (Cys1) in 188 of these groups, compared with 7 of 19 further groups not assigned to either site (Fig. 2a) (five of the unassigned groups do lie at the two sites, four of them with Cys1). This cysteine also persisted when its codon mutated: all 51 substitutions in the codon were synonymous, whereas nearly a quarter of those in the next codon were not (Fig. 2b). These substitution counts omitted 14 loci with uncertain boundaries, including all 12 without Cys1, so they could not show a nonsynonymous change at Cys1; including those 12 would add at least five such changes. In 23 groups, adjacent boundaries fit equally well and a fixed rule that ignores the residue chose between them (cysteine in 20); without these groups, 168 of 172 began with cysteine. Nearly all groups thus conserve a splicing residue that the search did not require.

![A split enzyme gene enlarges to a predicted N-intein of 12–20 residues that begins with Cys1, and columns show Cys1 in 188 of 195 groups against 7 of 19 weak-control groups, while 0 of 51 substitutions in the Cys1 codon change the amino acid against 23 of 102 in the next codon.](figures/ev-census-chart.svg)

**Fig. 2.** Predicted short N-inteins (N-terminal intein fragments) nearly always begin with the splicing cysteine (Cys1). (a) Loci are grouped at 90% identity of the C-terminal fragment (C-intein) plus adjoining enzyme residues. Cys1 occurs in 188 of 195 groups at ribonucleotide reductase (NrdA) or ATPase insertion sites, versus 7 of 19 unassigned groups, a weak control with doubtful boundaries. The map is not to scale. (b) None of 51 substitutions in the Cys1 codon were nonsynonymous, versus 23 of 102 in the next codon (control). Omitted loci with uncertain boundaries, including all without Cys1, would add at least five nonsynonymous Cys1 changes.

**Limitations.** Splicing remains untested at all but one predicted locus [3]. 80 of 105 groups from a separate search failed a C-intein completeness test, largely for missing a threonine that some working inteins also lack.

- **Data:** Other subject records (D4); INPHARED phage genomes (D5)
- **Inputs:** For the first search, 40 candidate loci (15 in NrdA and 25 in the PA5oct-group set) from NCBI records (to February 6, 2026), ENA, JGI IMG, and Logan assemblies. For the larger search, 45 C-intein query sequences and public genome and metagenome assemblies, including JGI and IMG/VR records. For the separate search, 105 groups at 70% identity (173 at 90% and 21 at 50%). Unsplit homologs and, as controls, pairs of truly separate genes from INPHARED phage genomes.
- **Method:** Intein boundaries were inferred by aligning the halves of each split protein to unsplit homologs, and a custom program counted the errors needed for fusion. Candidates from the first search were retained if at least two errors were needed for fusion and if they had Cys1, the block B histidine, and a terminal Asn followed by Cys, Ser, or Thr. One was then excluded post hoc for a frameshift in its C-intein. For the larger search, it was predicted in advance that at least 90% of groups would have Cys1 and that at most 10% would have cysteine at each of ten control positions (shifted boundaries). Substitutions were counted by parsimony on one tree per family, without the 14 loci of uncertain boundary; the fewest changes that these would add at Cys1 is the number of other first residues among them (two in NrdA, three in ATPases). In the separate search, a whole C-intein needed a Thr-x-x-His pattern, a terminal Asn followed by Cys, Ser, or Thr, and an open reading frame in the adjoining protein (preset threshold, 85% of groups). N-inteins from this search were measured against intein-free relatives at least 75% identical on both sides.
- **Outputs:** N-intein, C-intein, and gap lengths, splicing motifs, and minimum number of errors needed for fusion at each locus. Numbers of distinct N-inteins and of groups, and the frequency of Cys1 among groups.

### E3. Raw sequencing reads from related phages support a genuine split, rather than an assembly error, at two of the NrdA loci.

To test whether the splits are assembly errors, raw reads were examined at 15 of the 40 candidate loci from the first search. Such an error should make the reads disagree with the assembly near the N-intein’s stop codon or the C-intein’s start codon, which flank the gap between the genes. Across two sequencing runs of KARL-1 relatives, however, all eight reads that spanned each codon supported the split, without any indels. Reads also supported the split at a second NrdA locus, whose gap contains a nuclease gene, as in some other phage split inteins [9]. These reads came from a variant phage that had lost the nuclease gene, shortening the gap from 1,071 to 227 nucleotides. The variant nevertheless retained both codons, and it would take four sequencing errors to explain its split. In this phage, the split has thus survived the loss of the nuclease gene.

**Limitations.** Limited read support at two loci does not establish that the other splits are genuine. Two sequencing or assembly errors could explain 12 of 40 candidates, although the same often holds for truly separate genes.

- **Data:** Relative raw reads (D3)
- **Inputs:** Raw SRA and ENA reads from 18 runs covering 15 loci. Reads of KARL-1 relatives came from SRR29250068 (PRJNA812604, filed as a SARS-CoV-2 amplicon library from wastewater) and ERR15663686, and reads of the variant of the second NrdA locus came from SRR23702527 (filed as RNA-seq).
- **Method:** In a test specified in advance, reads were mapped to each locus with minimap2 (through mappy, short-read settings) and scored for agreement at the N-intein stop codon and the C-intein start codon. Agreement was also checked by exact matching of the flanking sequences. The variant was reassembled from the reads of SRR23702527. For splits that two errors could explain, independent support meant at least 10 reads, or relatives in two sequencing projects.
- **Outputs:** Numbers of spanning reads, agreeing reads and indels at each end of the gap, by locus and run. Gap length and minimum number of errors needed for fusion in the reassembled variant.

### E4. Comparisons of coding sequences indicate that purifying selection maintains the C-inteins and codons 2–12 of the NrdA N-inteins.

Related coding sequences were compared to test whether the predicted split inteins are merely decaying relics. A relic would be released from purifying selection, so its ratio of nonsynonymous to synonymous substitution rates (dN/dS) should approach 1. Instead, the C-inteins at 16 loci had a ratio of only 0.13 (95% interval 0.09–0.21), much closer to the value for the adjoining enzyme sequence (0.05; Fig. 1c). In a separate analysis, the N-inteins in NrdA had a similarly low ratio at codons 2–12 (0.15), although the ratio was higher at codons 14–19 of the longer N-inteins. In addition, a search of 58 long contigs carrying a split *nrdA* gene found no intact copy of the gene that could replace the split one. Together, these results argue against decay, at least for the C-inteins examined.

**Limitations.** Purifying selection alone does not show that the inteins splice. For the N-inteins, selection itself is less certain, because the main estimate (dN/dS 0.47) was too imprecise to distinguish strong constraint from neutral evolution.

- **Data:** Other subject records (D4)
- **Inputs:** Pairs of related coding sequences from the candidate loci (16 loci for C-inteins and 8 for N-inteins), with the adjoining enzyme sequences for comparison. For the search for an intact *nrdA* copy, 58 contigs of at least 30 kb.
- **Method:** In a test specified in advance, a custom program estimated dN/dS by the Nei-Gojobori method. Each locus was compared with one relative of 80% to under 100% nucleotide identity and the counts were pooled across loci, rather than taken from the planned independent pairs with dS between 0.05 and 1.5. Each region (C-intein, N-intein or adjoining enzyme sequence) was given a separate estimate and 95% interval.
- **Outputs:** Numbers of synonymous and nonsynonymous substitutions in each sequence pair, and dN/dS with a 95% interval for each region.

## Validation

_None._

## Follow-ups

*If about 200 split inteins from phages and metagenomes splice using unusually short N-terminal fragments…*

### Q1. Do coinfecting phages splice together hybrid enzymes, or can a 12-residue N-intein reject foreign partners?

Indiscriminate splicing would let viruses that share a cell recombine proteins without recombining genes. Ribonucleotide reductases with inteins at the same insertion site might swap halves, since an engineered *Synechocystis* C-intein spliced with short N-inteins from two other inteins [10]. Yet mixing proteins can be costly, as when spindle components of two coinfecting jumbo phages interact and impair reproduction [11]. An answer might show whether faulty hybrids drive inteins to diverge, and how much specificity a dozen residues can encode.

### Q2. Have phages evolved three-piece inteins whose middle piece acts as a separate splicing factor?

By breaking apart, a self-splicing element might become machinery that splices other molecules. Self-splicing group II introns of bacteria and organelles resemble the spliceosome [12], and some can splice in three pieces [13], hinting at how the spliceosome arose. Because phage inteins may be split by invading nuclease genes [9], one with a short N-intein could break again at the usual site near residue 100, leaving a middle piece attached to neither enzyme half. Natural examples could show whether one such piece can assemble several different enzymes.

## Data sources

### D1. KARL-1 genome

GenBank genome of *Acinetobacter* phage KARL-1 and its two NrdA proteins

- [MH713599](https://www.ncbi.nlm.nih.gov/nuccore/MH713599)
- [NC_049441](https://www.ncbi.nlm.nih.gov/nuccore/NC_049441)
- [YP_009881478.1](https://www.ncbi.nlm.nih.gov/protein/YP_009881478.1)
- [YP_009881480.1](https://www.ncbi.nlm.nih.gov/protein/YP_009881480.1)

### D2. KARL-1 relative assemblies

Metagenome runs carrying KARL-1 relatives with the same split NrdA

- [ERR10789811](https://www.ebi.ac.uk/ena/browser/view/ERR10789811)
- [SRR22356103](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22356103)
- [SRR10769897](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10769897)
- [SRR35305817](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35305817)
- [PRJEB40383](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB40383)
- [PRJNA903810](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA903810)
- [PRJNA591725](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA591725)

### D3. Relative raw reads

Raw reads of KARL-1 relatives, intein-free sister phages and the variant phage at the second NrdA locus

- [SRR29250068](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29250068)
- [ERR15663686](https://www.ebi.ac.uk/ena/browser/view/ERR15663686)
- [PRJNA812604](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA812604)
- [SRR23702527](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23702527)
- [SRR11702762](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11702762)

### D4. Other subject records

Further public records for the two intein families

- [NC_071039](https://www.ncbi.nlm.nih.gov/nuccore/NC_071039)
- [YP_010678938.1](https://www.ncbi.nlm.nih.gov/protein/YP_010678938.1)
- [YP_010678940.1](https://www.ncbi.nlm.nih.gov/protein/YP_010678940.1)
- [A0A6J5L144](https://www.uniprot.org/uniprotkb/A0A6J5L144)
- [A0A6J5NUF0](https://www.uniprot.org/uniprotkb/A0A6J5NUF0)

### D5. INPHARED phage genomes

Curated GenBank phage genomes used for neighboring-gene controls

## References

1. Aranko et al. 2014, Protein Engineering Design and Selection. “Nature's recipe for splitting inteins.” Reviewed over 100 natural and engineered split inteins used for protein trans-splicing, outlining empirical and rational strategies for constructing new split inteins. [Link](https://doi.org/10.1093/protein/gzu028)
2. Humberg et al. 2026, ChemBioChem. “Generating Ultra‐Fast Protein trans‐Splicing of a Cysteine‐Less and Semisynthetic Split Intein for Chemical Protein Labeling.” Naturally atypically split inteins carry 15–37-residue N-fragments split after β2 or α1, including PolB16 (15 aa) and VidaL (16 aa); artificially split CL was optimized. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13014065/)
3. Neugebauer et al. 2016, Biological Chemistry. “Development of a screening system for inteins active in protein splicing based on intein insertion into the LacZα-peptide.” Two novel naturally split inteins, VidaL T4Lh-1 and VidaL UvsX-2, had N-terminal fragments of only 15 and 16 residues, characterized using a LacZα splicing screen. [Link](https://doi.org/10.1515/hsz-2016-0229)
4. Burton et al. 2020, Proceedings of the National Academy of Sciences. “Live-cell protein engineering with an ultra-short split intein.” The naturally split intein VidaL, with a 16-residue N-terminal fragment, spliced rapidly and efficiently, enabling protein semisynthesis in vitro and in live mammalian cells. [Link](https://doi.org/10.1073/pnas.2003613117)
5. Lin et al. 2013, PLoS ONE. “Protein Trans-Splicing of Multiple Atypical Split Inteins Engineered from Natural Inteins.” Four of fourteen engineered S1 split inteins, with 10–12-residue N-inteins (11–12 in those that spliced), trans-spliced in *E. coli*; *Ssp* DnaX and *Ter* ThyX versions reached 96–97% in vitro. [Link](https://doi.org/10.1371/journal.pone.0059516)
6. Pasch et al. 2023, Chemical Science. “Structural and biochemical analysis of a novel atypically split intein reveals a conserved histidine specific to cysteine-less inteins.” The naturally split cysteine-less PolB16 OarG intein had a 15-residue N-intein, described as the shortest characterized, which was synthesized and drove near-quantitative semi-synthetic trans-splicing. [Link](https://doi.org/10.1039/d3sc01200j)
7. Jansen et al. 2018, Scientific Reports. “Enhanced antibacterial effect of the novel T4-like bacteriophage KARL-1 in combination with antibiotics against multi-drug resistant *Acinetobacter baumannii*.” The 166,560-bp genome of *Acinetobacter baumannii* phage KARL-1 (253 ORFs, novel *Tevenvirinae* species) was sequenced and deposited in GenBank as MH713599. [Link](https://doi.org/10.1038/s41598-018-32344-y)
8. Crona et al. 2010, Nucleic Acids Research. “Assembly of a fragmented ribonucleotide reductase by protein interaction domains derived from a mobile genetic element.” Split NrdA-a and NrdA-b polypeptides assembled without splicing into a functional tetrameric large subunit via insertion-derived interaction tails essential for activity. [Link](https://doi.org/10.1093/nar/gkq924)
9. Dassa et al. 2009, Nucleic Acids Research. “Fractured genes: a novel genomic arrangement involving new split inteins and a new homing endonuclease family.” Metagenomic analysis found 26 loci where DNA synthesis and repair enzyme genes were split by split inteins flanking free-standing endonuclease genes, mainly in phage. [Link](https://doi.org/10.1093/nar/gkp095)
10. Song et al. 2012, PLoS ONE. “Protein Trans-Splicing of an Atypical Split Intein Showing Structural Flexibility and Cross-Reactivity.” A large C-intein derived from the *Synechocystis* (*Ssp*) DnaX intein spliced with its own small N-intein and with small N-inteins derived from two other inteins. [Link](https://doi.org/10.1371/journal.pone.0045355)
11. Chaikeeratisak et al. 2021, Frontiers in Microbiology. “The Phage Nucleus and PhuZ Spindle: Defining Features of the Subcellular Organization and Speciation of Nucleus-Forming Jumbo Phages.” A review described how, during coinfection by two nucleus-forming jumbo phages, the PhuZ spindle caused an incompatibility in which interacting components of the diverging phages impaired reproduction. [Link](https://doi.org/10.3389/fmicb.2021.641317)
12. Zimmerly and Semper 2015, Mobile DNA. “Evolution of group II introns.” A review described group II introns as ribozymes of bacteria and organelles and summarized the structural and biochemical parallels supporting their hypothesized relationship to the spliceosome. [Link](https://doi.org/10.1186/s13100-015-0037-5)
13. Ritlop et al. 2012, PLoS ONE. “Isolation and Characterization of Functional Tripartite Group II Introns Using a Tn5-Based Genetic Screen.” Splicing by some group II introns fragmented into two or three pieces was cited as support for the theory that spliceosomal RNAs evolved from portions of such introns. [Link](https://doi.org/10.1371/journal.pone.0041589)

## Related conjectures

- [34. Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons](../../06-mobile-dna/034-inteins-in-animal-transposons/conjecture.md)
- [83. A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA](../../03-splicing/083-prophage-ribozyme-may-circularize-rna/conjecture.md)
- [313. Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals](../../06-mobile-dna/313-candidate-sorting-signals-for-phage-heads/conjecture.md)
- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)

## Acknowledgments

Data of run ERR10789811 (study PRJEB40383) were provided by the Wellcome Sanger Institute and can be obtained from the European Nucleotide Archive.

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/306

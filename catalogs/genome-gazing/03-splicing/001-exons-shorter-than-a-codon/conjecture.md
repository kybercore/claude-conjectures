---
id: 1
title: "Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA processing", "Freshwater", "Splicing and RNA processing", "Introns and inteins", "Ciliates", "RNA biology", "Genome evolution", "Splicing", "Micro-exons", "Three stalked (sessilid peritrich) ciliates", "Microbes", "Genes and RNA", "Proteins", "DNA reads", "RNA reads"]
related: [92, 15, 101, 69]
version: 7
released_at: "2026-12-17T16:18:39Z"
source: "https://conjectures.claude.com/genome-gazing/1"
---

# 1. Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons

## Teaser

The spliced exons are depleted of the stop codon TGA in one reading frame but not the other two, hinting that they encode protein.

## Significance if true

Splicing assembles messenger RNAs from exons, each of which usually contains many codons. Exons shorter than a single codon do occur, but only one or a few to a gene. If the conjecture is correct, long arrays of such exons would encode whole stretches of protein in some stalked ciliates. The codons for these stretches would be created by splicing and would not exist intact in the genome. Gene catalogs could therefore be missing proteins encoded in this way.

## Summary

Exons can be as short as one nucleotide (nt) [1][2], but the micro-exons reported to form arrays in aphids, schistosomes and a truffle are longer [3][4][5]. Introns can also be very short and nearly uniform in length, notably in ciliates [6][7][8]. In the stalked ciliates *Epistylis hentscheli*, *Vorticella campanula* and *Campanella sinica*, a reanalysis of published long DNA reads shows arrays in which such introns separate alternating 1- and 2-nt exons, which *Epistylis* gene models annotate as untranslated [9]. RNA-seq reads show that these exons are spliced together, with up to 99 introns removed from between them in selected arrays (Fig. 1a, b). In the reading frame where each 1-nt exon forms a codon with the next 2-nt exon, the stop codon TGA occurs only 8 times, against about 199 expected from shuffled exons (Fig. 1c). The other two frames do not show this depletion. These ciliates may thus encode stretches of protein by assembling each codon from two exons.

![A diagram contrasts a usual gene with three stalked ciliates' spliced, alternating 1- and 2-nucleotide exons, which may pair into codons, while bar charts show 55–75% of joined-exon sequences found in at least two RNA reads versus none in at least two DNA reads, a sign of splicing, and TGA stops rare in only one frame (8 observed versus about 199 expected, with other frames 1.0–1.5 times expected), hinting at protein coding.](figures/figure.svg)

**Fig. 1.** Three stalked ciliates splice arrays of alternating 1- and 2-nucleotide (nt) exons that may form codons. (a) A usual exon contains many codons, whereas each 1-nt exon may form one codon with the next 2-nt exon. In arrays, splicing removes up to 99 introns in a row (mostly 20–22 nt). Circles represent amino acids, and dashed elements are proposed. (b) Bars show the percentage of joined-exon sequences (30-nt stretches predicted by removing introns) found in at least two RNA reads, a sign of splicing (*Epistylis*, 75% of 822; *Vorticella*, 67% of 436; *Campanella*, 55% of 1,057). In control DNA reads from the same three samples, no joined-exon sequence (of 2,315) met this criterion. (c) TGA, presumably the sole stop codon in these ciliates, is depleted only in the reading frame proposed in (a) (8 observed, about 199 expected), hinting at protein coding. Bars show TGA counts, pooled across the three species, relative to those expected after shuffling exons within each array (dashed bar). For the other two frames, the bar and whisker span the range across species (1.0–1.5×).

## Outcome

_None._

## Evidence

### E1. Sequencing reads from three stalked ciliates reveal arrays of 1- and 2-nt exons that are separated by introns in DNA but joined in RNA.

A reanalysis of long DNA reads [9] found arrays of short GT-AG introns, mostly 20–22 nt long, that lie alternately 1 and 2 nt apart (Fig. 1a). Such arrays occurred in 1.2–2.6% of the reads searched but not in any of 106,771 control reads from another ciliate, *Paramecium*. If the nucleotides between the introns are exons, removal of 19 consecutive introns should leave a joined sequence of 30 nt. Most of the predicted joined sequences were indeed found in at least two poly(A) RNA-seq reads (75% in *Epistylis*, 67% in *Vorticella*, and 55% in *Campanella*; Fig. 2b). By contrast, none of the 2,315 joined sequences met this criterion in subsamples of DNA reads, which did contain 82–88% of the corresponding unspliced sequences (Fig. 2a). Template switching during reverse transcription or PCR could mimic splicing, in which case exons should also be skipped. However, control sequences lacking one exon or codon were rarely found in RNA (at most 2.5% of them), which argues against this artifact (Fig. 2b). Finally, in 94 arrays selected for full RNA coverage, individual reads showed the removal of up to 99 consecutive introns. Arrays contain a median of about 30 introns and at most 222–297, depending on the species, and overlapping RNA reads covered arrays of up to about 210 introns without a break. Splicing in these ciliates can therefore join long runs of exons that are each shorter than a codon.

![Under a drawing of alternating 1- and 2-nt exons losing their introns, columns show that DNA reads hold 82–88% of unspliced sequences but none of 2,315 joined sequences, whereas RNA reads hold 75%, 67% and 55% of joined sequences in Epistylis, Vorticella and Campanella and at most 2.5% of controls lacking one exon or codon.](figures/ev-splicing-chart.svg)

**Fig. 2.** In three stalked ciliates, 1- and 2-nucleotide (nt) exons are separated in DNA but joined in RNA. Removing 19 introns leaves a 30-nt joined sequence. Bars show the percentage of sequences found in at least two reads. (a) Subsampled DNA reads contain 82–88% of unspliced controls, which retain their introns, but none of 2,315 predicted joined sequences. (b) RNA reads contain 75% (*Epistylis*), 67% (*Vorticella*), and 55% (*Campanella*) of the n joined sequences but at most 2.5% of exon-skipped controls. These controls lack one exon or codon and test for template switching, an artifact that could mimic splicing.

**Limitations.** The joined RNA could come from undetected intronless copies of the arrays, although this is unlikely. Splicing was less complete than expected: spliced reads outnumbered unspliced reads by less than tenfold in three of four datasets.

- **Data:** Depositors’ sequencing reads (D1); Control ciliate reads (D4)
- **Inputs:** One PacBio HiFi, one Illumina DNA, and one poly(A) RNA-seq run from each of *Epistylis hentscheli*, *Vorticella campanula*, and *Campanella sinica* [9] (PRJNA1288714, SRR38064067 to SRR38064075), and a second *C. sinica* RNA dataset of 15 life-stage libraries (SRR38054590 to SRR38054604). The control reads came from a *Paramecium nephridiatum* HiFi run (ERR11843474).
- **Method:** Custom programs identified arrays as ten or more consecutive GT-AG introns spaced 1 or 2 nt apart. The joined-sequence test and the *Paramecium* comparison required introns of 18–28 nt and strictly alternating exon lengths. Joined sequences (822 from *Epistylis*, 436 from *Vorticella*, and 1,057 from *Campanella*) were derived from about 100,000 HiFi reads per species, excluding terminal exons and low-complexity sequences. They were matched exactly, on either strand, to 40 million RNA reads and 30 million DNA reads per species. The tests of joined-sequence detection, of spliced against unspliced reads and of DNA read depth were specified in advance, whereas a read-weighted estimate of depth was exploratory.
- **Outputs:** Percentages of joined, unspliced, and control sequences found per library, introns removed per read, and relative DNA read depth.

### E2. RNA-seq data from other sequencing centers add independent evidence that the *Epistylis* arrays are spliced.

Because the arrays were identified in reads from a single project [9], the 30-nt sequences predicted by joining their exons were also sought in four RNA-seq libraries from two other centers. One of the four, an *Epistylis* library from Wuhan, contained 302 of the 822 joined *Epistylis* sequences. These matches came from many different arrays, representing 117 of 283 clusters of similar sequence. By contrast, the library contained just one control sequence lacking an exon and did not contain any with shuffled sequence or shifted splice sites. In a wider search of public data, which counted shorter (24-nt) sequences, 32 libraries were selected because they matched the most highly expressed *Epistylis* and *Vorticella* arrays. Together, these libraries contained about half of the joined sequences from those arrays (1,070 of 2,014) but very few of the control sequences (35 of 11,103). The two searches thus suggest that splicing of the *Epistylis* arrays is not peculiar to one sample or laboratory.

**Limitations.** Sample mislabeling or carryover could inflate the support from other centers. Only one of four libraries first searched supported splicing, although the other three, labeled *Vorticella*, also lacked nearly all unspliced *Vorticella* sequences.

- **Data:** Other centers’ RNA (D3); Assembled public contigs (D6)
- **Inputs:** Three RNA libraries from PRJNA428772 (SRR6486651, SRR6486652, and the Wuhan *Epistylis* library, SRR6486645) and one from PRJNA573114 (SRR10512982). The wider search used assembled public contigs (Logan) from RNA runs and from runs labeled DNA, and the other searches used raw reads from these and further runs.
- **Method:** The joined sequences of all three species were matched to 13–16 million reads from each of the four libraries with a custom program, and detection required exact matches in at least two reads. Controls were made by dropping one exon, shifting the splice acceptors, or shuffling the sequence. For the wider search, libraries were selected with 31-nt queries, and 24-nt sequences from the 15 most highly expressed arrays of each genus were then counted in the contigs of the selected libraries. The threshold for support (joined sequences from three or more clusters, in at least two libraries from two centers) was specified in advance.
- **Outputs:** Counts of the joined, unspliced, and control sequences detected in each library, and of the clusters that they represent.

### E3. Codon counts show that the joined exons are depleted of the stop codon TGA in only one reading frame, as expected of coding sequence.

TGA is thought to be the only stop codon in these ciliates (two related species appear to read TAA and TAG as glutamate [10]), so it should be rare in a reading frame that is translated. In the proposed frame, where each 1-nt exon forms a codon with the next 2-nt exon, TGA occurred only 8 times across the three species, compared with about 199 expected from shuffled exons (Fig. 3a, b). In the other two frames, by contrast, TGA occurred 1.0–1.5 times as often as expected. The depletion persisted after controlling for flanking introns and repeated copies, and it recurred in species sequenced by other laboratories. The proposed frame also remained largely open in the RNA beyond the arrays (10 TGA in about 2,460 codons, compared with 67 and 74 TGA in the other two frames). In comparisons between related gene copies, this surrounding sequence showed purifying selection in the same frame, mainly in three or four large families (dN/dS 0.5–0.7, compared with 1.0–1.1 in 3′ untranslated regions). Finally, the peptide predicted from one *Epistylis* array matched a protein of the cnidarian *Hydra* at 33 of 36 residues, despite only about 70% DNA identity. Together, the TGA depletion, purifying selection and protein match hint that the proposed frame is translated.

![Two bar charts, one beside drawings of joined 1- and 2-nucleotide exons read in three frames, show 8 TGA stop codons against about 199 expected in the proposed frame (5 against 111 in Epistylis, 0 against 20 in Vorticella, 3 against 68 in Campanella), whereas the other two frames hold 1.0 to 1.5 times the expected count (range across species).](figures/ev-frame-chart.svg)

**Fig. 3.** Joined 1- and 2-nucleotide (nt) exons are depleted of the stop codon TGA in only one reading frame, as expected of coding sequence. (a) The proposed frame, which pairs each 1-nt exon with the next 2-nt exon, contains 8 TGA across three ciliates, compared with about 199 expected from exons shuffled within each array of alternating exons. The other two frames (control), shifted by 1 or 2 nt, contain 1.0–1.5 times the expected count (range across species). (b) The proposed frame contains 5 TGA compared with 111 expected in *Epistylis*, 0 compared with 20 in *Vorticella*, and 3 compared with 68 in *Campanella*.

**Limitations.** TGA depletion does not prove translation and could partly reflect avoidance of triplets resembling splice sites. In *Campanella*, about two-thirds of arrays match deposited proteins when unspliced, with the introns read as coding.

- **Data:** Depositors’ sequencing reads (D1); Depositors’ gene models (D2); Protein domain databases (D5)
- **Inputs:** One array per cluster of similar arrays (PRJNA1288714), giving 376 arrays from *E. hentscheli* (7,505 codons in the proposed frame), 225 from *V. campanula* (3,567 codons), and 409 from *C. sinica* (8,581 codons). Poly(A) RNA-seq reads and deposited gene models [9] from the same samples, and seven runs deposited by other laboratories. Protein searches used Pfam-A and 2,071 proteomes, and the matching *Hydra* protein is XP_004208646.1.
- **Method:** Codons were counted with a custom program, assuming NCBI genetic code 30 (TAA and TAG encode glutamate). To obtain expected counts, the 1-nt and 2-nt exons were shuffled separately within each array, and counts were averaged over 200 shuffles. A further analysis held flanking introns fixed, collapsed copies and followed the frame into genomic flanks and RNA. Known domains were sought with pyhmmer 0.12.3 at Pfam gathering thresholds. The main TGA test, which required a quarter or less of the shuffled count, and the eight tests for signatures of coding were specified in advance. The comparison with TAA was exploratory. The search that gave the *Hydra* protein match was also exploratory.
- **Outputs:** Observed and expected counts for each codon, frame and species, and protein matches per cluster.

### E4. DNA variants pooled from two species show that the first two positions of the proposed codons vary less than the third, adding weak evidence of coding.

Long DNA reads and metagenomes were used to measure variation between alleles at each position of the codons that the 1- and 2-nt exons would form. If selection acts on an encoded protein, the first two positions should tolerate fewer changes than the third. In pooled *Campanella* and *Epistylis* data, the first two positions indeed varied half as often as intron sites (ratio 0.50), whereas the third varied almost as often (0.93). Variants in the proposed codons would also cause more conservative amino acid replacements than the same nucleotide changes would elsewhere in the locus (difference in BLOSUM62 score +0.40, 95% interval 0.10–0.69). In addition, the two exons of a codon were correlated in sequence despite the intron between them, sharing three to nine times as much mutual information as exons from neighboring codons. These patterns fit a protein-coding constraint but do not establish one.

**Limitations.** The patterns in *Campanella* could reflect shared base preferences or sequence copying rather than protein coding. The contrast between codon positions did not replicate in *Vorticella*, where all three varied more than intron sites.

- **Data:** Depositors’ sequencing reads (D1); Assembled public contigs (D6)
- **Inputs:** HiFi reads from the three species [9] (PRJNA1288714) that covered an array and one or both flanks at unique loci, and assembled public contigs (Logan) from 22 DNA metagenomes for *Epistylis*. Mutual information was measured in 407 *Epistylis*, 355 *Vorticella*, and 561 *Campanella* arrays.
- **Method:** Variation at each codon position was measured with custom programs and expressed relative to sites in intron bodies of similar base composition. Loci were resampled to obtain 95% intervals. Mutual information was taken as the excess over shuffles within each array, with GA, GT, and CA exons left out. The test criteria, the separate analyses of *Campanella* (the test set) and the metagenomes, and the replication in *Vorticella* were specified in advance. The pooling was exploratory, as were eight analysis choices, including the tests on amino acid replacements.
- **Outputs:** Variation at each codon position relative to intron sites, BLOSUM62 scores of replacements, and mutual information (bits) per exon pair.

## Validation

_None._

## Follow-ups

*If some stalked ciliates build codons by splicing arrays of one- and two-nucleotide exons…*

### Q1. Are an array’s introns removed in a relay, each splice setting up the next?

Spliceosomes normally assemble anew on each intron, but introns packed almost end to end may require another mechanism. Splices can depend on one another: some *Drosophila* introns are removed stepwise at sites that splicing recreates [11], and certain human introns cannot be spliced in isolation [12]. In an array, each splice would leave the next intron within two nucleotides of the active site. A direct handover could show that part of the spliceosome travels with its growing product, like a polymerase.

### Q2. Do the arrays evolve new protein sequence one codon at a time, by duplicating exon pairs?

Codons built by splicing might let evolution turn repetitive DNA into new, nonrepetitive proteins. In budding yeast, tandem repeats trigger recombination that changes gene length [13], and in Antarctic fish, amplifying nine nucleotides apparently created an antifreeze protein’s repetitive region [14]. Copying an array’s repeating unit (two introns and two exons) would add exactly one codon, either a duplicate or a new hybrid of its neighbors. An answer could show whether these introns helped create the coding sequence they interrupt.

## Data sources

### D1. Depositors’ sequencing reads

HiFi DNA, Illumina DNA, and poly(A) RNA reads of *E. hentscheli*, *V. campanula*, and *C. sinica*, one sample each

- [PRJNA1288714](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1288714)
- [SRR38064067](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064067)
- [SRR38064068](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064068)
- [SRR38064069](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064069)
- [SRR38064070](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064070)
- [SRR38064071](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064071)
- [SRR38064072](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064072)
- [SRR38064073](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064073)
- [SRR38064074](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064074)
- [SRR38064075](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38064075)

### D2. Depositors’ gene models

Gene models of the three species, drawing *Epistylis* arrays as UTR or noncoding RNA

- [10.6084/m9.figshare.32132794](https://doi.org/10.6084/m9.figshare.32132794)

### D3. Other centers’ RNA

RNA libraries from other centers labeled *Epistylis* or *Vorticella*, searched for joined sequences

- [PRJNA428772](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA428772)
- [SRR6486645](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6486645)
- [SRR6486651](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6486651)
- [SRR6486652](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6486652)
- [PRJNA573114](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA573114)
- [SRR10512982](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10512982)

### D4. Control ciliate reads

HiFi reads of *Paramecium nephridiatum*, used as a control ciliate

- [ERR11843474](https://www.ebi.ac.uk/ena/browser/view/ERR11843474)

### D5. Protein domain databases

Pfam-A (30,134 models) and Swiss-Prot release 2026_03, searched for known domains

### D6. Assembled public contigs

Logan assembled contigs of public SRA runs, including the 22 DNA metagenomes used for allele comparison

## References

1. Guo & Liu 2015, Scientific Reports. “A single-nucleotide exon found in *Arabidopsis*.” *Arabidopsis* *APC11* carried a constitutive single-nucleotide exon spliced accurately in *Arabidopsis* and rice protoplasts, though in earlier work that the paper cites, an artificial potato 1-nt exon was skipped in 33% of transcripts. [Link](https://doi.org/10.1038/srep18087)
2. Hegedüs et al. 2025, Cell Genomics. “Morphogenesis, starvation, and light responses in a mushroom-forming fungus revealed by long-read sequencing and extensive expression profiling.” A chromosome-level assembly and long-read annotation of *Coprinopsis cinerea* cataloged microexons alongside UTRs, polyadenylation sites, uORFs and splicing isoforms, with expression profiling. [Link](https://doi.org/10.1016/j.xgen.2025.100853)
3. Stern & Han 2022, Genome Biology and Evolution. “Gene Structure-Based Homology Search Identifies Highly Divergent Putative Effector Gene Family.” Almost all internal micro-exons of *Hormaphis cornu* *bicycle* genes began in phase 2, unlike the genome background, and phase-2 exon counts helped classifiers detect homologs. [Link](https://doi.org/10.1093/gbe/evac069)
4. DeMarco et al. 2010, Genome Research. “Protein variation in blood-dwelling schistosome worms generated by differential splicing of micro-exon gene transcripts.” *Schistosoma mansoni* micro-exon genes contained tandem arrays of short (≤36 bp) symmetric exons whose alternate splicing generated pools of variant secreted proteins. [Link](https://doi.org/10.1101/gr.100099.109)
5. Iotti et al. 2012, Fungal Biology. “Self/nonself recognition in *Tuber melanosporum* is not mediated by a heterokaryon incompatibility system.” NACHT-ankyrin genes of the truffle *Tuber melanosporum* reportedly contain dozens of alternatively spliced 3-nt exons. [Link](https://doi.org/10.1016/j.funbio.2011.11.009)
6. Bondarenko & Gelfand 2016, PLoS ONE. “Evolution of the Exon-Intron Structure in Ciliate Genomes.” *Paramecium* intron lengths peaked at 25 bp, and the shortest classes in *Oxytricha* and *Stylonychia* averaged 33–35 bp. [Link](https://doi.org/10.1371/journal.pone.0161476)
7. Slabodnick et al. 2017, Current Biology. “The Macronuclear Genome of *Stentor coeruleus* Reveals Tiny Introns in a Giant Cell.” The *Stentor coeruleus* macronuclear genome contained the smallest spliceosomal introns reported for any species, alongside use of the standard genetic code. [Link](https://doi.org/10.1016/j.cub.2016.12.057)
8. Zhou et al. 2026, Molecular Biology and Evolution. “Contrasting modes of intron evolution in an evolutionarily distinct eukaryotic lineage revealed by comparative genomics of ciliated protists.” Comparing 19 ciliate genomes and three outgroups, the study found narrow intron length distributions in three peritrichs and position-dependent intron phase preferences opposite to those of *Tetrahymena*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13685798/)
9. Li et al. 2026, Proceedings of the National Academy of Sciences. “Cellular remodeling during reversible life-stage transition in sessile ciliates: Genomic and transcriptomic insights.” Generated chromosome-level genomes (41.30–60.37 Mb) for *Campanella sinica*, *Epistylis hentscheli*, and *Vorticella campanula* and a five-stage transcriptional atlas, revealing shared minichromosomes. [Link](https://doi.org/10.1073/pnas.2536061123)
10. Heaphy et al. 2016, Molecular Biology and Evolution. “Novel Ciliate Genetic Code Variants Including the Reassignment of All Three Stop Codons to Sense Codons in *Condylostoma magnum*.” Ciliate transcriptomes showed stop-codon reassignments in which TAA and TAG appear to code for glutamate in *Campanella* and *Carchesium*. [Link](https://doi.org/10.1093/molbev/msw166)
11. Duff et al. 2015, Nature. “Genome-wide identification of zero nucleotide recursive splicing in Drosophila.” In *Drosophila*, 130 introns contained zero-nucleotide exons used in recursive splicing, in which recreated splice sites allowed large introns to be removed in sequential steps. [Link](https://doi.org/10.1038/nature14475)
12. Kim et al. 2017, Nucleic Acids Research. “Widespread intra-dependencies in the removal of introns from human transcripts.” Measurements and simulations indicated that human transcripts favored particular orders of intron removal, and one class of introns spliced only in a multi-intron context. [Link](https://doi.org/10.1093/nar/gkx661)
13. Verstrepen et al. 2005, Nature Genetics. “Intragenic tandem repeats generate functional variability.” In *Saccharomyces cerevisiae*, repeats within genes triggered frequent recombination, and the resulting changes in gene size altered traits such as adhesion or flocculation. [Link](https://doi.org/10.1038/ng1618)
14. Chen et al. 1997, Proceedings of the National Academy of Sciences. “Evolution of antifreeze glycoprotein gene from a trypsinogen gene in Antarctic notothenioid fish.” In Antarctic notothenioid fish, amplification of a nine-nucleotide element from a trypsinogen gene apparently created the coding region for an antifreeze glycoprotein’s repetitive tripeptide backbone. [Link](https://doi.org/10.1073/pnas.94.8.3811)

## Related conjectures

- [92. Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain](../../03-splicing/092-one-codon-exons-in-fungal-het-genes/conjecture.md)
- [15. Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long](../../05-genome-rearrangement/015-one-codon-exons-in-a-marine-alga/conjecture.md)
- [101. The parasite *Toxoplasma gondii* may lower its minimum intron length for splicing in early oocysts](../../03-splicing/101-stage-specific-splicing-of-short-introns/conjecture.md)
- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/1

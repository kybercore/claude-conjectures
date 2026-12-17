---
id: 120
title: "Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Phages", "Genome rearrangement", "Chromosome biology", "Marine", "Freshwater", "Soil", "Phages and archaeal viruses", "Chromosomes", "Recombination", "Virology", "Genomics", "DNA periodicity", "metagenomic viruses", "recombination cassettes", "Uncultured peat, lake-, and marine-sediment DNA viruses", "Microbes", "Genes and RNA", "Proteins", "Evolution", "DNA reads", "Genomes", "Protein databases"]
related: [314, 237, 78, 72]
version: 1
released_at: "2026-12-17T16:20:06Z"
source: "https://conjectures.claude.com/genome-gazing/120"
---

# 120. Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps

## Teaser

Apparent DNA breaks modestly favor every seventh base in four viruses, and most short gene cassettes in their marine relatives have lengths divisible by seven.

## Significance if true

Coding sequences change length in whole codons, whereas other sequences are generally thought to vary freely in length. Measles virus is an exception, because a protein coats its RNA in fixed steps and the genome must span a whole number of them. If the conjecture is correct, some DNA viruses would likewise organize long stretches of their genomes in fixed steps. Here too, a coating protein could set the steps, guiding where the DNA breaks and recombines. Such genomes would carry a second kind of frame besides the reading frame.

## Summary

DNA can be cleaved at regular intervals [1][2], and some viral genomes change length in regular steps [3] or contain periodic sequence motifs [4][5][6]. Metagenomic data from uncultured viruses now reveal signs of all three patterns, each with a 7-bp period. In four viruses from peat and lake sediment, the ends of sequencing reads, interpreted as DNA breaks, modestly favor every seventh base and keep one register (phase) over long stretches. In marine relatives of these viruses, 89% of 950 gene cassettes (segments between selected recombination sites) have lengths divisible by seven, compared with 14% by chance. In one branch of these relatives, part of the genome outside the cassettes tends to change in net length by multiples of 7 bp and is depleted of cytosine at every seventh base of one strand. Together, these patterns suggest that some DNA viruses may organize their genomes in 7-bp steps that stay in phase over tens of kilobases (Fig. 1a).

![Unlike typical DNA, peat and lake viruses have a modest excess of breaks at every seventh base and marine relatives have cassettes mostly of whole 7-bp steps, which suggests a genome coated by a protein (dashed) every 7 bp, and bars show the period in four viruses but none of 82 control sequences and lengths divisible by seven in 89% of cassettes against 11% of cellular segments.](figures/figure.svg)

**Fig. 1.** Some DNA viruses may organize their genomes in 7-bp steps. (a) Sequencing read ends (arrowheads), interpreted as breaks, modestly favor every seventh base in peat and lake viruses. In marine relatives, most gene cassettes (segments between selected recombination sites) have lengths divisible by seven. Both patterns suggest steps, in phase over tens of kilobases, that an unconfirmed coating protein could set (dashed). (b) The 7-bp break period appears in all four viruses used to define it, compared with 0 of 8 unrelated viral segments and 0 of 74 bacterial and archaeal contigs from libraries showing the viral period. In two peat viruses, favored bases hold 19–24% of read ends on the more periodic strand, compared with 14% by chance. (c) Lengths are divisible by seven in 845 of 950 mostly short marine virus cassettes (89%), compared with 30 of 282 control segments between recombination sites in cellular DNA (11%) and 14% by chance.

## Outcome

_None._

## Evidence

### E1. Metagenomic read ends of four peat and lake-sediment viruses show a modest 7-bp period that stays in phase for up to tens of kilobases.

The 5′ ends of sequencing reads, which mark the ends of DNA fragments, were interpreted as DNA breaks and scanned for periodicity. Three viruses from one peatland had an excess of ends at every seventh base (the read-end period), and a fourth, from Yellowstone Lake, showed this period on one strand in one sample. A blinded reanalysis of three of the original libraries again found the period in all four viruses and showed that it kept one register (phase) over stretches of up to 25–35 kb (Fig. 2a, b). By contrast, the period was absent from eight unrelated viral segments in that reanalysis (Figs. 1b, 2b). Of the 29 control contigs in the original peat scan, which included these eight, one was periodic (the 46.5-kb virus, one of the four); in the other 28, five of which had read-end periods of 10–12 bp, the 7-bp period was absent. It was also absent from 74 bacterial and archaeal contigs in three libraries where the viruses showed it (Fig. 2b), which excludes an artifact of library preparation that affects all DNA alike. In a confirmatory test, two of the peat viruses were predicted to show the excess at the same positions in further libraries, and both did. These positions, which would hold one in seven ends (14%) by chance, held 19–24% of the ends on the more periodic strand (Figs. 1b, 2a). On the other strand, for which no position was predicted, the most frequent position held 16–19%; this position matched the original libraries in three of four regions. In eight of the 16 further libraries, six control segments of other contigs scored z = −1.3 to 1.7 for the period, compared with 10–26 for size-matched segments of the two viruses. Finally, the period appeared in two additional viral lineages, in ancient-DNA libraries from a second lake.

![An enlarged window of viral DNA shows read ends modestly favoring every seventh base, in the same phase for up to 25–35 kb, beside bars showing this period in 4 of 4 peat and lake viruses, 0 of 8 unrelated viral segments and 0 of 74 bacterial and archaeal contigs.](figures/ev-readends-chart.svg)

**Fig. 2.** Four peat and lake-sediment viruses show a modest excess of 5′ read ends at every seventh base (7-bp period). (a) The period keeps one register along viral DNA. In two retested peat viruses, favored bases held 16–19% or 19–24% of ends, depending on strand, compared with 14% by chance. (b) Blinded reanalysis found the period in 4 of 4 viruses (two originally controls) and 0 of 8 unrelated viral segments. The period appeared in 0 of 74 bacterial and archaeal contigs from libraries where the viruses showed it.

**Limitations.** Read-end periodicity could reflect sequence-specific library chemistry rather than genome organization. Two of the four periodic viruses were intended as negative controls, whereas a virus expected to show the period did so faintly, if at all.

- **Data:** IMG/VR v4.1; NCBI SRA reads; Illumina metagenome contigs
- **Inputs:** Four viral contigs from IMG/VR v4.1, three from peat (81.8, 55.7, and 46.5 kb; IMGVR_UViG_3300038424_000592, IMGVR_UViG_3300038416_000459, IMGVR_UViG_3300038424_000539) and one from Yellowstone Lake (41.3 kb; IMGVR_UViG_3300031862_000631). Paired 151-base reads from sheared libraries of Marcell Experimental Forest peat (SRR12951266, SRR12951261, SRR13021941, SRR12951270, SRR13021904) and Yellowstone Lake sediment (SRR9617644, SRR9617863, SRR9651086, SRR11722086). Further libraries included the 16 of the confirmatory test, six from a second peatland, one released in 2014 by another project (SRA run SRR1157607, BioProject PRJNA221719) and single-stranded ancient-DNA libraries from the sediment cores of two other lakes (ENA PRJEB82625, PRJEB80877). Controls were segments of other viral contigs and 74 abundant bacterial and archaeal contigs in SRR12951266, SRR12951261 and SRR9617644.
- **Method:** A custom program counted distinct 5′ read ends in the original libraries, with repeats masked, and also split them by the preceding base. For each period from 2 to 30 bases, a chi-square statistic on end position was converted to a z score against nulls matched on the surrounding four or six bases; the 29 control contigs were scored without this matching. The blinded reanalysis mapped raw reads to 16 unlabeled contigs, and the two additional lineages were found with a sequence profile of the candidate DNA-coating protein. For the 55.7-kb virus, the amplitude of the 7-bp period on the more periodic strand, at the phase found in one original library (SRR12951261; positions 20–55.5 kb), was compared with the share of ends that follow a purine. This comparison used a Spearman correlation across libraries with at least 1,500 distinct ends on that strand and was specified after a similar trend was seen in the 46.5-kb virus. The confirmatory test required pooled z ≥ 5 at the predicted position in both regions of one virus, and z below 4 for unrelated periods in the original libraries. The scan of the negative control (81.8 kb), the reclassification of another control (46.5 kb), the phase mapping, and the dismissal of the 17-bp period were exploratory. Expectations for the other viruses and the criteria of the confirmatory test were specified in advance, but with the original results already known.
- **Outputs:** A z score for each contig, strand, library, and period; the share of read ends at each of the seven positions; and the phase along each genome.

### E2. Metagenome assemblies of related marine viruses reveal a second 7-bp pattern, in which most short gene cassettes have lengths divisible by seven.

Marine relatives of the four peat and lake viruses carry arrays of recombination sites, and the DNA between adjacent sites was counted as a cassette. Of 950 cassettes between selected viral sites, 845 (89%) had lengths divisible by seven (Fig. 1c), compared with 14% by chance. By contrast, only 30 of 282 control segments between sites in cellular chromosomes had such lengths (10 of the 80 segments up to 1 kb, the size of 900 of the viral cassettes; Figs. 1c, 3). This difference could be inflated, because the viral sites were selected (by their central sequence) from the data that revealed the length pattern. However, the pattern recurred in separate test data (169 of 207 cassettes, which are included in the 950, compared with 676 of 743 in the discovery runs) and held in 69% of segments when all viral and chromosomal sites were counted, so the choice of sites does not create it. The pattern also held in apparently unrelated cassettes (219 of the 241 that shared no 16-base sequence with any other), which argues against common descent as its cause. Between related cassettes, most net length differences were multiples of 7 bp (89 of 125), whereas single indels were such multiples only at the chance rate. The constraint therefore appears to act on the total length of a cassette rather than on each indel.

![Beside a drawing of a gene cassette measured in 7-bp steps, columns show lengths divisible by seven in 91% of marine virus cassettes up to 1 kb, 79% at 1 to 2 kb, 32% at 2 to 5 kb and none of three over 5 kb, while cellular control segments up to 1 kb lie near the 14% expected by chance.](figures/ev-cassettes-chart.svg)

**Fig. 3.** Most short gene cassettes of marine viruses have lengths divisible by seven. A cassette extends from the start of one recombination site to the start of the next (inset). Among control segments up to 1 kb, which lie between sites in cellular chromosomes, 10 of 80 have such lengths. Among cassettes between viral sites selected by central sequence, the counts are 817 of 900 (up to 1 kb), 22 of 28 (1–2 kb), 6 of 19 (2–5 kb), and 0 of 3 (over 5 kb). The dashed line marks the 14% expected by chance.

**Limitations.** Recombination, rather than the proposed DNA-coating protein, could explain the pattern, which persists in viruses encoding another protein instead. Only 5 of 17 long-read cassette lengths followed the 7-bp pattern, unlike assembly-based lengths.

- **Data:** NCBI SRA and ENA; JGI IMG/M assemblies; IMG/VR v4.1
- **Inputs:** Assembly graphs of 66 sediment sequencing runs from 39 BioProjects (NCBI SRA and ENA). The separate test data were 957 JGI IMG/M and ENA assemblies, IMG/VR v4.1, and 35 further runs drawn at random.
- **Method:** A custom program located sites matching CGTRTAA-N6-TTAYACG (two inverted 7-bp half-sites around a variable 6-bp spacer) and measured each distinct cassette from the start of one site to the start of the next. The main count required both sites to have one of 15 selected viral spacers. Divisibility by each integer from 2 to 24 was compared with chance, with sites in cellular chromosomes as controls. The analysis of the 66 runs was exploratory, whereas divisibility by seven was specified in advance for the test data.
- **Outputs:** The length of each distinct cassette, its remainder on division by seven, and the share of lengths divisible by seven for each dataset, spacer group, and length class.

### E3. Genome comparisons in one marine branch also reveal 7-bp patterns outside the cassettes, in net length changes and base composition over part of the genome.

To test whether the 7-bp pattern is imposed only by the recombinase that acts at the recombination sites, DNA outside the cassettes was compared between a 76.9-kb marine reference genome and eight related contigs. These genomes carry replication genes on one arm and capsid genes on the other. In the replication arm, 62 of 111 net length changes between conserved blocks (56%) were multiples of 7 bp, compared with 11 of 50 (22%) in the capsid arm and 14% by chance (between arms, one-sided *P* = 5 × 10⁻⁵). With one change counted per locus, the counts were 27 of 51 in the replication arm compared with 9 of 43 in the capsid arm. Two of the eight contigs belong to a sister branch, which lacks the pattern (7 of 46 changes over both arms; 2 of the 40 found only in that branch). In the other six contigs, which with the reference make seven genomes, the counts were 61 of 82 (74%) in the replication arm compared with 10 of 39 (26%) in the capsid arm. Five of these ten multiples of 7 bp, all in one contig, are the only changes that these six contigs show in the last 4.4 kb of the reference. This stretch begins at an AAA ATPase gene, and in three related contigs it is contiguous with the start of the replication arm. With this stretch counted in the replication arm, the figures were 66 of 87 (76%) compared with 5 of 34 (15%), and 53 of 59 (90%) compared with 3 of 19 with the strictest of four block definitions. A second program, which excluded neither cassettes nor the sister branch and followed the capsid arm in one contig only, gave 74 of 107 compared with 4 of 24. Changes in multiples of 7 bp, few of which involved tandem 7-bp repeats, keep the downstream sequence in phase, much as triplet indels preserve a reading frame. Base composition also had a 7-bp period in six marine genomes (five whole contigs and the first 17 kb of the reference), but in only 2 of 743 other viral contigs. In these six genomes, one strand was depleted of cytosine at every seventh base (frequency 0.17–0.21, compared with 0.23–0.26 at other positions, in the most periodic stretch of each genome: the whole sequence in three, a part chosen after inspection in three), and this depletion kept one phase over 14–26 kb. A related peat virus that lacks recombination sites altogether nevertheless shared the phase of the marine genomes, but only within two parts of its replication arm. In that arm, the phase was conserved at 15 of 23 gene junctions, compared with 0 of 4 in the other arm. Recombination sites therefore do not appear to set the phase in these genomes.

**Limitations.** The 7-bp length pattern may not generalize, because relatives outside one marine branch lacked it. Further genomes from that branch showed a weaker-than-expected pattern, whose contrast between genome arms disappeared under two other arm definitions.

- **Data:** IMG/VR v4.1; IMG/M; Tailed phage genomes
- **Inputs:** Seven related marine genomes and two contigs of the sister branch, from five projects, nine marine contigs and one peat virus (IMGVR_UViG_3300038429_000542), from IMG/VR v4.1 and IMG/M, with the 76.9-kb scaffold Ga0209977_10000006 as the marine reference. Seventeen further genomes (BioProject PRJNA1162170) and nine related contigs of the same branch, and read ends of that branch in 18 libraries. Controls were 293 genomes resembling the archaeal virus SPV1 and 450 tailed phages.
- **Method:** Eight contigs were aligned to the reference with a custom program. Conserved blocks were gap-free alignments of at least 40 bp (25, 60, and 100 bp in the other definitions); net length changes were measured between successive blocks up to 1 kb apart, and a change shared by several contigs was counted once. Stretches between recombination sites up to 3 kb apart and changes within 40 bp of a site were excluded. These rules and a single border between the arms, at 38.5 kb on the reference, were fixed before this count. The position of that border, the separation of the sister branch, and the assignment of the last 4.4 kb to the replication arm were exploratory. All three were set after length changes in these same genomes had been seen, and the last two were applied after the count. Base composition across the seven positions was tested by chi-square and expressed as a z score. A contig was counted as periodic above z = 4, and its phase was followed in 4-kb windows. The expectation for the 743 viral controls was specified in advance, whereas the delimitation of the two parts of the peat virus’s replication arm was exploratory.
- **Outputs:** The remainder on division by seven for each net length change and gene junction, a base-composition z score for each contig, and the cytosine-poor position in each window.

### E4. Gene content points to a small basic protein that could coat the DNA, but neither of two comparisons significantly links this candidate to the read-end period.

The four peat and lake viruses with the 7-bp read-end period share genes for two proteins, a basic protein of about 77 residues and an MCM-like ATPase. Five control contigs with the ATPase alone did not show the period, leaving the basic protein, which marine relatives also encode, as the candidate (Fig. 4a). One hypothesis is that this protein polymerizes along the DNA from a fixed site, at 7 bp per subunit, forming a coat that guides both breaks and recombination (Figs. 1a, 4a). Such a coat has precedents in proteins that cover viral DNA [7][8][9] or bind DNA in seven-base steps [10][11], and a parallel in the six-nucleotide phase of paramyxovirus RNA genomes [12]. If the candidate forms this coat, viruses that encode it should show the period more often than others. In a first comparison, 4 of 43 viruses counted as encoding the candidate were periodic (the gene was detected in 38; the other five are partial contigs of marine relatives), compared with 0 of 23 without the protein (Fig. 4b). In a second comparison, which was not used to choose the candidate, 2 of 42 further species that encode it were periodic, compared with 0 of 93 control contigs (Fig. 4b). However, neither difference was significant (one-sided *P* = 0.17 and 0.10). Pooling the two comparisons, which used different criteria, gave a significant difference (*P* = 0.005) only when the four viruses used to define the period were included. A link between the candidate and the period therefore remains unconfirmed.

![Four viruses with the 7-bp read-end period encode an ATPase and a basic protein that could coat DNA, five control contigs without the period encode the ATPase alone, and columns show the period in 4 of 43 viruses counted as having the protein (gene found in 38) against 0 of 23 without it and in 2 of 42 further species against 0 of 93 control contigs, with neither difference significant.](figures/ev-protein-chart.svg)

**Fig. 4.** A small basic protein could coat viral DNA, but its link to the 7-bp period (sequencing read ends favoring every seventh base) is unconfirmed. (a) Four periodic viruses encode this protein and an ATPase, whereas five nonperiodic control contigs encode the ATPase alone. Dashed outlines mark proposed coat subunits. (b) The period appears in 9.3% of 43 viruses counted as encoding the protein (gene found in 38) compared with none of 23 controls without the protein, and in 4.8% of 42 further species encoding the protein compared with none of 93 separate control contigs. Neither difference is significant in one-sided tests.

**Limitations.** The period could arise without a protein coat, from genome packaging or a modified base. An independent analysis narrowly rejected the candidate as the cause, because none of 13 other viruses encoding it showed the period.

- **Data:** IMG/VR v4.1; Solved coat protein structures; Pfam-A 39
- **Inputs:** IMG/VR v4.1 viral contigs with the candidate protein (43, including five partial contigs of marine relatives on which the gene itself was not detected) and without it (23, one of them with fewer than 300 read ends per strand), five contigs with the ATPase alone, and a second set of 42 species with the candidate and 93 control contigs. One hot-spring sediment library (SRR12226569) and Pfam-A 39.
- **Method:** Shared genes were identified with phmmer (E < 1e-3) and annotated with hmmscan against Pfam-A (E < 50), and genomes encoding the candidate were found by profile search with hmmsearch, except the five partial contigs, which were included by lineage. Read ends of the 43 viruses and 23 controls were scored by the chi-square statistic of the original scan without its sequence-matched null (periodic above z = 5 with the protein and above z = 6 for controls), and the groups were compared by Fisher’s exact test. The independent analysis of 13 viruses used only ends that follow a purine. The choice of the candidate and the detection of its divergent homolog in a control (the 46.5-kb peat virus; E = 8e-12) were exploratory.
- **Outputs:** The presence of the candidate gene and of the read-end period in each contig.

## Validation

_None._

## Follow-ups

*If some uncultured DNA viruses organize their genomes in seven-base-pair steps…*

### Q1. Do cytosines mutate faster at every seventh base, gradually writing the steps into the sequence?

The way a genome is packed could steer where it mutates. A DNA-coating protein might unpair one base per step, much as an *Escherichia coli* CRISPR complex turns every sixth nucleotide out of an RNA–DNA hybrid [13]. In phage M13 DNA, cytosine deaminates about 140 times faster when the DNA is single-stranded [14], so C-to-T mutations at unpaired bases may explain the periodic cytosine shortage in some marine viruses. An answer could distinguish such damage from selection, which appears to maintain periodic sequences in *Drosophila* nucleosomes [15].

### Q2. Do promoters and replication origins work only when aligned with the seven-base steps?

An ordinary reading frame spans one gene, but a shift in the seven-base frame could affect other genes kilobases away. A protein complex on the replication origins of *Bacillus* phage φ29 works only when correctly positioned [16], and protein-coated paramyxovirus RNA genomes replicate efficiently only at lengths divisible by six [17]. If a coating protein spreads from one site and hides part of each step, one inserted base could mask a distant promoter. Such effects might explain why, in one marine viral lineage, net length changes tend to keep part of the genome in phase.

## Data sources

### D1. Periodic viral contigs

IMG/VR v4.1 contigs of the four peat and lake-sediment viruses with periodic read ends (IMGVR_UViG_3300038424_000592, IMGVR_UViG_3300038416_000459, IMGVR_UViG_3300031862_000631, IMGVR_UViG_3300038424_000539)

### D2. Length-rule viral genomes

Peat-branch virus, 76.9-kb marine reference genome, and a complete circular marine relative (IMGVR_UViG_3300038429_000542, Ga0209977_10000006, IMGVR_UViG_3300028835_002692)

### D3. Comparison viral contigs

IMG/VR v4.1 contigs with other periods: one virus (11 bases) and two contigs with the ATPase alone (12 and 10 bases); and one virus that encodes the candidate protein but shows no period (IMGVR_UViG_3300038425_000425, IMGVR_UViG_3300038417_000279, IMGVR_UViG_3300038427_000394, IMGVR_UViG_3300032069_000045)

### D4. Peat and lake libraries

Five peat and four Yellowstone Lake sediment metagenome libraries used for read-end counts. Of the lake libraries, SRR9617644 holds the lake virus and shows the period; SRR9617863 does not hold it; SRR9651086 and SRR11722086 hold it and show no period. The 2014 library with 100-base reads named under Inputs is SRR1157607

- [SRR12951266](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951266)
- [SRR12951261](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951261)
- [SRR13021941](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021941)
- [SRR12951270](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951270)
- [SRR13021904](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021904)
- [SRR9617644](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617644)
- [SRR9617863](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617863)
- [SRR9651086](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9651086)
- [SRR11722086](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11722086)

### D5. Held-out peat libraries

Fourteen of the 16 runs in the confirmatory test of the read-end period, same Minnesota peatland. SRR13021904, also listed above, was used there only for other contigs, not for the two viruses tested

- [SRR12951263](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951263)
- [SRR12951267](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951267)
- [SRR13021855](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021855)
- [SRR13021904](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021904)
- [SRR13021957](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021957)
- [SRR13021960](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021960)
- [SRR7027743](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027743)
- [SRR7027834](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027834)
- [SRR7027835](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027835)
- [SRR7027860](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027860)
- [SRR7027862](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027862)
- [SRR7027865](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7027865)
- [SRR7028199](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7028199)
- [SRR7028477](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7028477)

## References

1. Prieto et al. 1988, Proceedings of the National Academy of Sciences. “Interaction of the bacteriophage phi 29 protein p6 with double-stranded DNA.” DNase I footprints of phage phi29 protein p6 on terminal phi29 DNA fragments showed hypersensitive bands spaced about 24 nucleotides apart. [Link](https://doi.org/10.1073/pnas.85.2.314)
2. Der Sarkissian et al. 2015, Philosophical Transactions of the Royal Society B. “Ancient genomics.” This review described a 10-bp periodicity in ancient human DNA, attributed to preferential cleavage of DNA facing away from the nucleosome, and purine enrichment upstream of sequence starts, attributed to depurination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4275894/)
3. Garrett et al. 2015, Life. “CRISPR-Cas Adaptive Immune Systems of the Sulfolobales: Unravelling Their Complexity and Diversity.” This review noted multiple 12-bp insertions and deletions, generally within open reading frames, as a common feature of rudiviruses and lipothrixviruses. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4390879/)
4. Baumgartl et al. 2025, EMBO Reports. “Adenovirus maturation establishes the transcription competent packaging of its genome.” Genome analysis found a 6.1-bp YY/RR dinucleotide periodicity in human adenovirus 5, 4 and 2 genomes, absent in smallpox, co-localizing with periodic DMS-mapped packaging patterns. [Link](https://doi.org/10.1038/s44319-025-00598-z)
5. Baumgartl et al. 2026, Molecular Therapy. “Distinct YY dinucleotide periodicity in adeno-associated virus DNA.” Across 13 primate adeno-associated virus serotypes, pyrimidine-pyrimidine dinucleotides showed a conserved ~15-bp periodicity unique to *Dependoparvovirus*, apparently under positive selection and enhancing vector production. [Link](https://doi.org/10.1016/j.ymthe.2026.07.003)
6. Ogunbunmi et al. 2026, Journal of Virology. “Periodic genome sequences facilitate packaging in a single-stranded DNA virus.” Altering periodic sequence motifs in the first five packaged segments of the phage ΦX174 genome, without changing encoded amino acids, gave a packaging-defective mutant. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13386984/)
7. DiMaio et al. 2015, Science. “A virus that infects a hyperthermophile encapsidates A-form DNA.” A cryo-EM reconstruction, at about 4 Å, of rod-shaped *Sulfolobus islandicus* virus SIRV2 showed capsid-protein helices wrapping DNA that was entirely A-form. [Link](https://doi.org/10.1126/science.aaa4181)
8. Wang et al. 2019, Proceedings of the National Academy of Sciences. “A packing for A-form DNA in an icosahedral virus.” Cryo-EM of *Sulfolobus* polyhedral virus 1 showed its circular A-form dsDNA fully coated by a viral protein forming a nucleoprotein filament inside a T = 43 capsid. [Link](https://pubmed.ncbi.nlm.nih.gov/31636205/)
9. Serrano et al. 1994, Biochimie. “Phage Ø29 protein p6: A viral histone-like protein.” This review described how phage phi29 protein p6 forms complexes along the phage DNA, nucleating at recognition signals mapped near the genome ends. [Link](https://doi.org/10.1016/0300-9084%2894%2990023-x)
10. Weihofen et al. 2006, Nucleic Acids Research. “Structures of repressors bound to direct and inverted DNA repeats explain modulation of transcription.” Crystal structures showed omega repressor dimers bound to direct and inverted 7-bp DNA repeats. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1401508/)
11. Camel et al. 2020, Nucleic Acids Research. “Mapping DNA conformations and interactions within the binding cleft of bacteriophage T4 single-stranded DNA binding protein (gp32) at single nucleotide resolution.” Using 2-aminopurine-labeled oligo(dT) lattices, phage T4 gp32 bound cooperatively and stoichiometrically, saturating at about three monomers per 21-mer and four per 28-mer, consistent with seven nucleotides per monomer. [Link](https://doi.org/10.1093/nar/gkaa1230)
12. Kolakofsky 2016, Virology. “Paramyxovirus RNA synthesis, mRNA editing, and genome hexamer phase: A review.” This review covered paramyxovirus RNA synthesis, mRNA editing, and genome hexamer phase. [Link](https://doi.org/10.1016/j.virol.2016.08.018)
13. Mulepati et al. 2014, Science. “Crystal structure of a CRISPR RNA–guided surveillance complex bound to a ssDNA target.” In a crystal structure of the *Escherichia coli* CRISPR complex Cascade bound to a DNA target, every sixth nucleotide was rotated out of the RNA–DNA hybrid. [Link](https://doi.org/10.1126/science.1256996)
14. Frederico et al. 1990, Biochemistry. “A sensitive genetic assay for the detection of cytosine deamination: determination of rate constants and the activation energy.” In a phage M13 reversion assay at 37 °C, cytosine deaminated about 140-fold more slowly in double-stranded than in single-stranded DNA. [Link](https://doi.org/10.1021/bi00462a015)
15. Langley et al. 2014, PLoS Genetics. “Nucleosomes Shape DNA Polymorphism and Divergence.” In *Drosophila melanogaster*, divergence and polymorphism were periodic across nucleosomal DNA, and nucleosome-preferred alleles occurred at higher frequencies, consistent with natural selection. [Link](https://doi.org/10.1371/journal.pgen.1004457)
16. Serrano et al. 1990, Science. “A Novel Nucleoprotein Complex at a Replication Origin.” Protein p6, needed to start replication of *Bacillus subtilis* phage φ29, formed a complex with DNA at the origins, and the protein’s activity required correct positioning of that complex. [Link](https://doi.org/10.1126/science.2111580)
17. Kolakofsky et al. 1998, Journal of Virology. “Paramyxovirus RNA Synthesis and the Requirement for Hexamer Genome Length: the Rule of Six Revisited.” Paramyxovirus RNA genomes were described as replicating efficiently only at lengths that are multiples of six nucleotides, the number that each nucleocapsid protein was predicted to bind. [Link](https://doi.org/10.1128/jvi.72.2.891-899.1998)

## Related conjectures

- [314. Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins](../../06-mobile-dna/314-rod-virus-capsid-homologs-in-bacteria/conjecture.md)
- [237. Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some *Bacteroidales*](../../05-genome-rearrangement/237-two-turn-dna-periodicity/conjecture.md)
- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [72. A natural tRNA encoded by soil viruses may decode five bases as one amino acid](../../01-genetic-codes/072-five-bases-for-one-amino-acid/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/120

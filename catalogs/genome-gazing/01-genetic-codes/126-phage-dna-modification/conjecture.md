---
id: 126
title: "Some tailed phages may modify specific DNA motifs using a radical SAM enzyme"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "DNA modification", "Enzymes and metabolism", "DNA/RNA binding", "Gut", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Modified bases", "Enzymes", "Virology", "Enzymology", "Radical SAM enzymes", "Cobalamin", "Related tailed phages of wastewater and guts", "Microbes", "Proteins", "Evolution", "DNA reads", "Genomes", "Structures"]
related: [6, 255, 27, 98]
version: 2
released_at: "2026-12-17T16:20:11Z"
source: "https://conjectures.claude.com/genome-gazing/126"
---

# 126. Some tailed phages may modify specific DNA motifs using a radical SAM enzyme

## Teaser

Related wastewater phages that encode different variants of the enzyme show signs of DNA modification at different motifs (CTT, GAA, or GTC).

## Significance if true

Many phages protect their DNA from restriction enzymes by using conventional methylases, which methylate short motifs without radical chemistry. In some tailed phages, a predicted radical *S*-adenosylmethionine (SAM) enzyme is now linked to an apparent DNA modification whose motif differs between enzyme variants, and the enzyme has a predicted binding pocket for vitamin B12. If the conjecture is correct, these phages would use this enzyme to modify their DNA at a specific short motif. Two very different kinds of enzyme would thus perform the same task of modifying specific DNA sequences, although the mark itself is unidentified and could be a methyl group.

## Summary

Many phages encode conventional DNA methylases [1][2][3], which can protect them from restriction [4]. Some radical SAM enzymes also have established [5] or proposed [6] roles in modifying phage DNA. The region between the phage ParB and terminase genes, where the enzyme described here is encoded, was predicted to include genes for DNA-modifying enzymes, among them a different radical SAM enzyme [7]. However, these previously reported radical SAM enzymes are not known to determine which DNA motif is modified. Metagenomic nanopore reads now link a predicted radical SAM enzyme to an apparent modification of phage DNA (Fig. 1a). This modification, or mark, is inferred from low base-call confidence at a specific motif. Across 12 phage species with a detected mark, 63 of 76 reads with the enzyme’s gene were marked, compared with 2 of 51 reads from related phages without the gene (Fig. 1b). Short reads indicated marks in further phages with the gene, including two without a recognized DNA methylase, whereas five phages with a disrupted radical SAM gene were unmarked. Moreover, the marked motif differed between variants of the enzyme (Fig. 1c). Structural models also predict a binding pocket for vitamin B12 in all 38 enzymes examined. This enzyme may thus modify phage DNA and determine which motif (such as CTT, GAA, or GTC) is marked.

![Many phages methylate a DNA motif with a conventional methylase, whereas some wastewater and gut phages may mark a motif with a predicted radical SAM enzyme, and bars show that the mark is common with this enzyme's gene and rare without it, and that the marked motif (CTT, GAA or GTC) differs between gene variants.](figures/figure.svg)

**Fig. 1.** Some wastewater and gut phages may modify their DNA using a predicted radical *S*-adenosylmethionine (SAM) enzyme. (a) Conventional methylases methylate DNA motifs without radicals, whereas this enzyme may use radicals to make a mark, an apparent modification inferred from low nanopore base-call confidence at a motif. The mark could be ordinary methylation. Solid lines indicate observed features, and dashed lines indicate proposed ones. (b) Across 12 phage species with a detected mark, 63 of 76 nanopore reads with the radical SAM gene were marked, compared with 2 of 51 control reads from related phages without the gene. (c) In one wastewater phage genus, reads with gene variant 1 were marked at CTT (14 of 15), those with variant 2 at GAA (7 of 7), and those with variant 3 at GTC (4 of 4). None of five control reads, which instead carry a methylase gene at the same locus, was marked at these motifs.

## Outcome

_None._

## Evidence

### E1. Nanopore reads of related phages link the radical SAM gene to a DNA mark whose motif tracks the gene variant.

The gene encodes an enzyme assigned to the radical SAM superfamily by its CxxxCxxC motif, which is present in all 38 distinct enzymes from phages with a detected motif, and sequence searches found its family in at least 407 phage species. Individual nanopore reads from nine metagenome runs were scored for the radical SAM gene and for a mark, an apparent modification that lowers base-call confidence at one motif. Across 12 phage species with a detected mark, 63 of 76 reads with the gene were marked at their species’ motif (the motif was GAA for 50 of the 76 reads, TTC for 15, CTT for 6, other motifs for 5, and GTC for none). By contrast, reads from related phages without the gene were rarely marked (2 of 51), which argues against a base-calling artifact (Fig. 1b). Under a stricter counting rule, 40 of 47 reads covering the whole gene were marked, compared with 0 of 19 reads that lacked it and covered both flanks of the locus (Fig. 2a). Moreover, within one phage genus from a single wastewater sample, the motif differed between gene variants. Nearly all reads with variant 1 were marked at CTT (14 of 15), whereas all four with variant 3 were marked at GTC (Fig. 2b). All seven reads with variant 2 were marked at GAA. So were three reads with the dissimilar variant 4, but these were found by examining GAA-marked reads, so they do not test the association. None of the three marks appeared on the five reads that instead had a methylase gene at the same locus (Fig. 2b). The association recurred in a separate dataset from pig manure, where 69 of 85 sequenced molecules with the radical SAM gene were marked at the motif predicted from that gene. A further 11 reads with distant variants had no predicted motif and were not counted; four of them were marked at GAA. Related reads without the gene were again rarely marked (16 of 531). In these samples, the gene is therefore associated with both the mark and its motif.

![Bars show that in two datasets most nanopore reads or molecules with the radical SAM gene are marked and almost none without it, and that reads with variants 1, 2 and 3 are marked at CTT, GAA and GTC, respectively, whereas reads with a methylase gene have none of these marks.](figures/ev-swap-chart.svg)

**Fig. 2.** The radical SAM gene is associated with a DNA mark, an apparent modification lowering nanopore base-call confidence at one motif. (a) In species with a detected mark, 40/47 reads spanning the gene were marked (nine scored at the broader motif GA), versus 0/19 control reads lacking the gene but covering both flanks (stricter count). Five of these controls come from another species. In manure, 69/85 gene-carrying molecules were marked, versus 16/531 control reads from related phages lacking the gene. (b) Reads with variants 1, 2, and 3 were marked at CTT (14/15), GAA (7/7), and GTC (4/4), respectively. Control reads, which instead carry a methylase gene at that locus, had none of these marks (0/5).

**Limitations.** The gene is confounded with phage lineage, so another enzyme, perhaps an undetected methylase, could make the mark. Reads with the gene were marked less often than expected in ten further runs (55% versus 70%).

- **Data:** SRA nanopore reads; Pfam; PDB and AlphaFold DB; SRA nanopore metagenome runs
- **Inputs:** Native nanopore reads of 12 phage species came from nine wastewater, digester, sludge, pig-farm, and bovine gut runs (five laboratories), including SRR35831521, SRR37829895, SRR37062725, SRR37062729, SRR37062730, SRR37829894, and SRR34720678. Variants were compared in a separately drawn set of 319 whole reads from the livestock wastewater run SRR37829895; 5 of its 15 variant 1 reads are also among the 76. Other reads came from 24 pig-manure samples (PRJNA1279599) and from runs SRR41178442 and SRR38976579. The ten further runs comprised four of the manure samples and six other runs. Gene annotation drew on Pfam, the PDB, and AlphaFold DB.
- **Method:** Reads were chosen for their shared sequence, whether or not they were marked, and were aligned with minimap2. A read counted as marked if low-confidence calls were at least 15 percentage points more frequent at the motif than at positions more than six bases away, and as unclear at 8–15 points. These thresholds were set before reads were classed by gene. The wastewater reads used to compare variants (at least 2,500 bases, with at least eight motif sites) were instead scored without alignment, against the mean of the whole read outside simple repeats, with the 15-point threshold alone. In the pig-manure samples and the ten further runs, reads were also scored without alignment and counted as marked if the motif ranked among the top 3 of 64 trinucleotides and its excess passed the 99th percentile of random reads from the run. Marks were taken to indicate modified nucleotides, which nanopore sequencing can locate [8]. In the nine runs, motifs were derived from pooled reads of the same phage contigs that were scored; the contigs were assembled from the runs’ public reads with a custom program. Under the looser rule, a read contained the gene if at least 200 bases aligned within it at under 12% mismatch. The 70% expectation was set in advance, whereas the manure comparison was planned after some of the samples had been examined. The choice of GAA over GA in the sludge run was exploratory.
- **Outputs:** The status of each read (marked, unclear, or unmarked), tallied by motif, run, and gene at the locus.

### E2. Short reads show signs of the mark in further phages with the radical SAM gene, including two that lack a recognized DNA methylase.

DNA marks were sought in a second way, by counting the short reads that start at each motif. In libraries made with Tn5 transposase, reads start at insertion sites, so a mark that hinders insertion would deplete read starts at its motif. Such depletion appeared, in Tn5 and other libraries, in 20 of 25 further phages with the radical SAM gene, at the motif predicted from each enzyme’s sequence (Fig. 3a). By contrast, none of 186 control contigs from these phages’ runs and six other runs showed this depletion, which argues against Tn5 insertion bias. The marks could, however, come from a conventional methylase encoded elsewhere in the phage genome. This explanation was tested in two phages whose complete genomes contain the radical SAM gene but do not encode a recognized DNA methylase. Both nevertheless showed depletion at GAA, whereas control contigs again did not. One phage, from sediment, had only 42 read starts at this motif, compared with 165 expected without a mark. The other, from chicken gut, had 174 starts at GAA, its predicted motif, compared with 480 expected (Fig. 3b). Even a search by predicted protein fold did not find a methylase in this phage, so its mark does not appear to require a recognized phage methylase.

![Bar charts show read starts depleted in 20 of 25 phages with the radical SAM gene and in none of 186 control contigs, and two phages without a recognized methylase with 42 and 174 read starts at GAA against 165 and 480 expected without a mark.](figures/ev-starts-chart.svg)

**Fig. 3.** Short reads suggest a DNA modification (mark) in phages with the radical SAM gene. In Tn5 libraries, reads start where Tn5 transposase inserts, so a mark hindering insertion would deplete read starts. (a) In Tn5 and other libraries, 20 of 25 phages and 0 of 186 control contigs (other sequences from these and six other runs) showed depletion, under a relaxed threshold, at the motif predicted from each radical SAM enzyme’s sequence. (b) Sediment and chicken-gut phages with the gene but no recognized DNA methylase had 42 and 174 read starts at GAA, respectively, compared with 165 and 480 expected without a mark.

**Limitations.** The DNA marks could instead come from a host methylase or another phage enzyme. Several predictions outside the 25-phage test failed, mostly because phages with the radical SAM gene lacked the expected read-start depletion.

- **Data:** SRA short reads (mostly Illumina); IMG/VR
- **Inputs:** Short reads covered 25 further phages with the gene (23 projects), complete phage genomes from chicken gut (SRR30977708) and sediment, and control contigs. The comparison of a phage with its host used two libraries from mouse samples. Other phages came from mine water (SRR35866690), a randomly fragmented library (SRR39925902), and runs SRR29871630, SRR23370819, and SRR37837382. Further ParB–terminase loci came from IMG/VR.
- **Method:** Read starts were counted at each position relative to the motif with a custom program and were normalized to local coverage and to control contigs from the same run. Each motif was predicted in advance from the most similar enzyme with a known motif, and the relaxed threshold was chosen before counting. Genome closure was checked with read pairs. Methylases were sought in the 32.0-kb chicken-gut genome by sequence (267 Pfam models, all six frames) and by fold (Foldseek on ESMFold2 models of 34 of its 48 predicted proteins and of 11 antisense frames, with Dam as the positive control; the terminase, portal, protease, capsid, two proteins of over 750 residues, and eight of under 100 were not modeled). They were sought separately in the IMG/VR loci and in six other genomes whose enzymes, like that of the chicken-gut phage, belong to the main GAA-associated lineage.
- **Outputs:** Observed-to-expected ratios of read starts, by motif, for the phages and control contigs, and any methylase genes found in each genome.

### E3. Short reads also show that five phages with a naturally disrupted radical SAM gene lack the mark, unlike most phages scored with an intact gene.

Of about ten phages found with a truncated or partly deleted radical SAM gene, five were scored for the depletion of read starts that indicates a mark. If the enzyme makes the mark, these five phages should lack depletion at GAA, the motif of their closest relatives with an intact gene. Indeed, all five had about as many read starts at GAA as expected without a mark (observed-to-expected ratios of 0.87–1.09; Fig. 4). By contrast, control phages with an intact gene had ratios of only 0.28–0.73 at their motifs. In a larger set of 30 phages with an intact gene, 21 or 22 were likewise marked (29 if exploratory measures are included). Among marked phages, moreover, the radical SAM gene predicted the motif better than the neighboring ParB and terminase genes did. For example, 32 of 35 phages shared their motif with the phage that had the most similar radical SAM enzyme, whereas only 15 shared it with the phage that had the most similar terminase. In the phages examined, the mark therefore appears to depend on the enzyme, and the motif tracks the enzyme variant.

![A bar chart shows that five phages with a disrupted radical SAM gene have 0.87 to 1.09 times the read starts expected without a mark, all unmarked, whereas five control phages with an intact gene have 0.28 to 0.73, four of them marked.](figures/ev-broken-chart.svg)

**Fig. 4.** Five phages with a naturally disrupted radical SAM gene, of about ten found, lack the read-start depletion that indicates a DNA modification (mark). Each bar shows one phage's ratio of observed to expected short-read starts at a motif. Control phages with an intact gene (top) have ratios of 0.28, 0.40, 0.41, 0.62, and 0.73 at their own motifs. Phages with a disrupted gene (bottom) have ratios of 0.87, 0.95, 0.97, 1.02, and 1.09 at GAA, the motif of their closest intact-gene relatives. Phages count as marked at 0.70 or less and unmarked at 0.85 or more.

**Limitations.** Phages with a disrupted radical SAM gene may be dormant prophages that would be unmarked anyway. Twelve of 39 marked phages came from libraries labeled as amplified, which should not retain DNA modifications.

- **Data:** SRA short reads; Pfam
- **Inputs:** Short reads were aligned for 367 of about 6,600 candidate runs that were public by December 2026. The disrupted genes came from ERR14314264, ERR14314266, SRR29243437, SRR35305832, and SRR41605818, and the intact allele came from SRR29243423. Further related phages came from PRJNA1496759.
- **Method:** For each phage contig, the expected number of read starts was derived from the other reads in the run. The primary measure, set in advance, counted reads that had the marked base at positions 2–4. A phage was called marked at a ratio of 0.70 or less and unmarked at 0.85 or more. The exploratory measures used read position 2 alone or strand ends at the motif. Of 39 marked phages, 35 could be used to compare the enzyme with terminase as a predictor of the motif, and separate counts compared the enzyme with ParB.
- **Outputs:** Observed-to-expected ratios of read starts, by phage and motif, and how often a phage shared its motif with the phage closest to it in enzyme, ParB, or terminase sequence.

### E4. Structural models suggest that the phage radical SAM enzymes have a B12-binding pocket.

In ESMFold2 models, these enzymes have an extra N-terminal domain (Fig. 5a). This domain alone has a common fold, and database searches with it returned only weak matches. In searches of the PDB with whole predicted structures, the closest matches were B12-dependent radical SAM enzymes (MgmA, then OxsB), a class whose substrates include ribosomal RNA [9] and, in vitro, a free nucleotide [10]. Other radical SAM enzymes, such as Elp3, scored far lower. MiaB-type enzymes, which carry a similar domain that binds a second iron–sulfur cluster instead, were tested as the alternative, because sequence profiles and a tree did not separate the two types. Complexes with cofactors were therefore predicted for 38 distinct enzymes from phages with a detected motif. B12 occupied the same site in all 38 and in four known B12 binders, but in none of four nonbinders (Fig. 5b). By contrast, a second iron–sulfur cluster was never held by three cysteines in the phage enzymes, whereas it was in all six models of the nonbinders MiaB and RimO. In the known B12 binders, an acidic residue binds the nucleotide tail of B12, and 24 of the 38 phage enzymes have an acidic residue at that position. The phage enzymes thus have a predicted B12-binding pocket, which supports B12 over a second cluster.

![Ribbon diagrams show a predicted phage enzyme domain resembling the solved B12 enzyme TokK, and bars show B12 modeled in the site for all 38 phage enzymes, all four known binders and none of four nonbinders.](figures/ev-b12-chart.svg)

**Fig. 5.** Structure predictions place B12 in the same site in all 38 motif-linked phage radical SAM enzymes. (a) One phage enzyme’s predicted B12-binding domain resembles that of TokK (PDB 7KDY, TM-score 0.63 normalized by the model’s length). The superposition shows TokK’s B12. Dots mark Ser61, Gly88, Glu111 and their TokK counterparts. (b) ESMFold2 places B12 in the site in at least two of three seeds for 38 of 38 phage enzymes (one scored separately from coordinates), 4 of 4 known binders and 0 of 4 enzymes that do not bind B12.

**Limitations.** B12 binding has not been measured, and the model still docked B12 when two site residues were replaced, so docking shows only an open pocket of the right shape. The model did not place DNA with confidence.

- **Data:** Protein structures (D7)
- **Inputs:** The 38 distinct enzymes came from phages with a detected motif (GAA, TTC, CTT, GTC, or TGG). Controls were four known B12 binders (TsrM, TokK, OxsB, and CysS) and four nonbinders (MiaB, RimO, AprD4, and RlmN). Models of three enzymes (GAA, CTT, and GTC types) were the queries for searches of the PDB, where the top match was MgmA (PDB 9CCB).
- **Method:** Whole models and their N-terminal domains were searched against the PDB with Foldseek. Sequences were checked for an acidic residue at position 111, as in known B12 binders, or at position 109. Complexes were predicted with ESMFold2 without an alignment, and an enzyme counted if B12 occupied the site in at least two of three seeds. A stricter rule passed 33 of 39 entries (one a duplicate). Heme and F430, tested in nine enzymes, did not settle in the site (low confidence). To test the model’s sensitivity, the residues corresponding to Ser61 and Glu111 were replaced by alanine in one phage enzyme and TokK. For 13 enzymes, DNA with or without the motif was added (median interface confidence, ipTM, 0.27 versus 0.30).
- **Outputs:** Predicted complexes, their confidence scores, and counts of enzymes with B12 in the site, a second cluster held by three cysteines, or an acidic residue at position 111 or 109.

## Validation

_None._

## Follow-ups

*If some phages mark short DNA motifs using a radical SAM enzyme…*

### Q1. Do the marks hide the short motifs (PAMs) that many CRISPR systems need in order to recognize phages?

Sequence-specific marks on phage DNA, usually seen as shields against restriction enzymes, could also thwart CRISPR immunity. At least two marked triplets match PAMs that type I systems use to select targets: CTT in *Escherichia coli* K12 [11] (AAG on the other strand) and GTC in *Synechocystis* [12]. Because methylating one PAM cytosine blocks *Acidothermus cellulolyticus* Cas9 [13], marking a single triplet might protect many targets at once. An answer could show whether related phages mark different motifs to match their hosts’ PAMs.

### Q2. Does the enzyme methylate DNA’s backbone sugar, protecting phages without triggering defenses that recognize modified bases?

Modified bases shield phage DNA from some nucleases but attract others, a trade-off that marking the sugar might avoid. Deoxyribose is a plausible target: radical SAM enzymes can methylate unreactive carbons [14]. Sugars methylated at the 5′ carbon can help oligonucleotides resist a snake venom exonuclease [15] and might elude restriction enzymes that, like *Escherichia coli* Mrr, recognize methylated bases [16]. The answer could explain why these phages use a radical SAM enzyme when simpler methylases exist.

## Data sources

### D1. Wastewater nanopore reads

Nanopore reads of one livestock wastewater sample with phages swapping genes at one locus

- [SRR37829895](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37829895)

### D2. Further nanopore reads

Further nanopore reads of gene carriers from pig manure and six other metagenomes

- [PRJNA1279599](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1279599)
- [SRR41178443](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41178443)
- [ERR17627290](https://www.ebi.ac.uk/ena/browser/view/ERR17627290)
- [ERR12982444](https://www.ebi.ac.uk/ena/browser/view/ERR12982444)
- [SRR27534539](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27534539)
- [DRR596271](https://www.ncbi.nlm.nih.gov/sra/?term=DRR596271)
- [SRR40218710](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40218710)

### D3. Nanopore metagenome runs

Native nanopore reads of phages with and without the gene from wastewater, digesters, sludge, pig farms, and bovine gut

- [SRR37062725](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062725)
- [SRR37062729](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062729)
- [SRR37062730](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062730)
- [SRR37829894](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37829894)
- [SRR34720678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34720678)
- [SRR35831521](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35831521)
- [SRR41178442](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41178442)
- [SRR38976579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976579)

### D4. Closed phage genomes

Illumina runs containing a complete chicken-gut phage and a complete mine-water phage

- [SRR30977708](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30977708)
- [SRR35866690](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35866690)

### D5. Illumina carrier runs

Short-read runs of further gene carriers, including carriers without read-start depletion

- [SRR39925902](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39925902)
- [SRR39915457](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39915457)
- [SRR39886600](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39886600)
- [PRJNA656110](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA656110)
- [SRR12447084](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447084)
- [SRR12447086](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447086)
- [SRR12447092](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447092)
- [SRR12447095](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12447095)
- [SRR37837382](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37837382)
- [SRR23370819](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23370819)
- [SRR29871630](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871630)

### D6. Disrupted-gene runs

Short-read runs of phages with disrupted genes, an intact allele, and related phages with other genes at the locus

- [ERR14314264](https://www.ebi.ac.uk/ena/browser/view/ERR14314264)
- [ERR14314266](https://www.ebi.ac.uk/ena/browser/view/ERR14314266)
- [SRR29243437](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29243437)
- [SRR29243423](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29243423)
- [SRR35305832](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35305832)
- [SRR41605818](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41605818)
- [PRJNA1496759](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1496759)

### D7. Protein structures

Crystal structures of cobalamin-binding radical SAM enzymes and related nonbinders

- [6WTF](https://www.rcsb.org/structure/6WTF)
- [5UL4](https://www.rcsb.org/structure/5UL4)
- [9N1B](https://www.rcsb.org/structure/9N1B)
- [7MJV](https://www.rcsb.org/structure/7MJV)
- [4JC0](https://www.rcsb.org/structure/4JC0)
- [6FD2](https://www.rcsb.org/structure/6FD2)
- [9CCB](https://www.rcsb.org/structure/9CCB)

### D8. Structures shown

Experimental structures and predicted models drawn in the figures

- [7KDY](https://www.rcsb.org/structure/7KDY)

### D9. Phage genome catalog

IMG/VR phage sequences used to count methylases at ParB–terminase loci (vOTU_01378833)

## References

1. Tisza et al. 2023, Nature Communications. “Roving methyltransferases generate a mosaic epigenetic landscape and influence evolution in *Bacteroides fragilis* group.” Network analysis of 1255 *Bacteroides fragilis* group prophages revealed extensive methyltransferase gene flow, with apparent modular swaps of methyltransferases of different classes between disparate phage genomes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10333322/)
2. Sun et al. 2023, Advanced Science. “Long‐Read Sequencing Reveals Extensive DNA Methylations in Human Gut Phagenome Contributed by Prevalently Phage‐Encoded Methyltransferases.” Long-read sequencing of 8848 gut phages found 97.6% methylated, with one-third encoding bacterial-like methyltransferases whose copy number tracked methylation density, implying substantial but partial phage-encoded contribution. [Link](https://doi.org/10.1002/advs.202302159)
3. Ding et al. 2023, Nucleic Acids Research. “PacBio sequencing of human fecal samples uncovers the DNA methylation landscape of 22 673 gut phages.” Across 22 673 human gut phage genomes, phages carrying predicted restriction-modification genes had mean 6mA methylation of 1.16% versus 0.39% without, roughly threefold higher. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10711547/)
4. Murphy et al. 2014, BMC Genomics. “Methyltransferases acquired by lactococcal 936-type phage provide protection against restriction endonuclease activity.” Methylome sequencing of three lactococcal 936-type phages showed orphan methyltransferase genes inserted in the packaging-region hotspot methylated GGWGA and GATC motifs, protecting phage DNA from HphI and DpnII. [Link](https://doi.org/10.1186/1471-2164-15-831)
5. Lee et al. 2021, Nucleic Acids Research. “Pathways of thymidine hypermodification.” Phage thymidine hypermodifications arose from amino acids installed on 5-hydroxymethyluridine in DNA, then reshaped by enzymes including radical SAM isomerases, PLP-dependent decarboxylases, and acetyltransferases. [Link](https://doi.org/10.1093/nar/gkab781)
6. Carvalho et al. 2012, Virology Journal. “The genome and proteome of a *Campylobacter coli* bacteriophage vB_CcoM-IBB_35 reveal unusual features.” The genome of *Campylobacter* phage vB_CcoM-IBB_35 encodes six proteins homologous to radical SAM enzymes, and the authors suggested that methylations by them protect the phage from restriction. [Link](https://doi.org/10.1186/1743-422X-9-35)
7. Iyer et al. 2013, Nucleic Acids Research. “Computational identification of novel biochemical systems involved in oxidation, glycosylation and other complex modifications of bases in DNA.” Sequence, structure, and genomic-context analyses predicted over 12 novel DNA base modification systems, many in bacteriophages and large DNA viruses, including enzymes using modified S-adenosyl methionine derivatives. [Link](https://doi.org/10.1093/nar/gkt573)
8. Kot et al. 2020, Nucleic Acids Research. “Detection of preQ0 deazaguanine modifications in bacteriophage CAjan DNA using Nanopore sequencing reveals same hypermodification at two distinct DNA motifs.” Genome editing and Nanopore sequencing showed that phage CAjan’s preQ0 DNA modification depended on phage genes, including the tRNA-enzyme homolog DpdA, and occurred mainly at GA and GGC. [Link](https://doi.org/10.1093/nar/gkaa735)
9. Cusack et al. 2026, Microbiology and Molecular Biology Reviews. “Compendium of RNA modifications for bacterial stress adaptation.” This review of bacterial RNA modifications describes RlmX, a cobalamin-dependent radical SAM methyltransferase that methylates the 5′ carbon of ribose at positions 2449 and 2498 of *E. coli* 23S rRNA. [Link](https://doi.org/10.1128/mmbr.00374-25)
10. Lee et al. 2023, Journal of the American Chemical Society. “Changing Fates of the Substrate Radicals Generated in the Active Sites of the B12-Dependent Radical SAM Enzymes OxsB and AlsB.” The B12-dependent radical SAM enzymes OxsB and AlsB, known from oxetanocin A and albucidin biosynthesis, also catalyzed stereoselective C2′-methylation of free 2′-deoxyadenosine monophosphate in vitro. [Link](https://doi.org/10.1021/jacs.2c12953)
11. Díez-Villaseñor et al. 2013, RNA Biology. “CRISPR-spacer integration reporter plasmids reveal distinct genuine acquisition specificities among CRISPR-Cas I-E variants of Escherichia coli.” Spacer acquisition experiments confirmed CTT as the protospacer adjacent motif (PAM) of the type I-E CRISPR system of *Escherichia coli* K12. [Link](https://doi.org/10.4161/rna.24023)
12. Scholz et al. 2019, BMC Microbiology. “Divergent methylation of CRISPR repeats and cas genes in a subtype I-D CRISPR-Cas-system.” A type I-D CRISPR system of *Synechocystis* sp. PCC 6803 distinguished nonself from self targets by the PAMs GTA and GTC. [Link](https://doi.org/10.1186/s12866-019-1526-3)
13. Das et al. 2020, Nature Communications. “The molecular basis for recognition of 5′-NNNCC-3′ PAM and its methylation state by Acidothermus cellulolyticus Cas9.” Methylation of the first, but not the second, cytosine in the NNNCC PAM abolished the activity of *Acidothermus cellulolyticus* Cas9. [Link](https://doi.org/10.1038/s41467-020-20204-1)
14. Nguyen and Nicolet 2022, Life. “Structure and Catalytic Mechanism of Radical SAM Methylases.” A review reported that many radical SAM enzymes, unlike conventional methyltransferases, used radical chemistry to methylate unreactive carbon centers. [Link](https://doi.org/10.3390/life12111732)
15. Kel′in et al. 2016, The Journal of Organic Chemistry. “Structural Basis of Duplex Thermodynamic Stability and Enhanced Nuclease Resistance of 5′-C-Methyl Pyrimidine-Modified Oligonucleotides.” Placing 5′-*C*-methyl nucleotides at the 3′ end of synthetic oligonucleotides increased their stability against snake venom phosphodiesterase. [Link](https://doi.org/10.1021/acs.joc.5b02375)
16. Loenen and Raleigh 2013, Nucleic Acids Research. “The other face of restriction: modification-dependent enzymes.” A review described restriction enzymes that target modified DNA, including *Escherichia coli* Mrr, which recognized both methylcytosine and methyladenine. [Link](https://doi.org/10.1093/nar/gkt747)

## Related conjectures

- [6. Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages](../../02-gene-editors/006-a-repeat-code-in-phages/conjecture.md)
- [255. Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA](../../01-genetic-codes/255-modified-cytosine-in-gut-phages/conjecture.md)
- [27. A wastewater phage may replace both adenine and thymine in its DNA with modified bases](../../01-genetic-codes/027-doubly-modified-phage-dna/conjecture.md)
- [98. Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA](../../02-gene-editors/098-possible-crispr-guided-dna-marks/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some tailed phages may modify specific DNA motifs using a radical SAM enzyme (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/126

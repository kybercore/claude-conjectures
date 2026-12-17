---
id: 231
title: "A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Genome rearrangement", "Mobile elements", "Freshwater", "Mobile genetic elements", "Transposons", "Recombination", "Mutation", "Microbial genomics", "Molecular evolution", "HUH transposases", "hypervariable genes", "cyanobacteria", "Cyanobacteria (GUN4-domain sensor genes)", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [128, 228, 78, 183]
version: 1
released_at: "2026-12-17T16:21:15Z"
source: "https://conjectures.claude.com/genome-gazing/231"
---

# 231. A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends

## Teaser

In closely related cyanobacterial genomes, the same sensor gene can end in unrelated sequences, especially when an intact transposase gene lies beside it.

## Significance if true

Bacteria can diversify the ends of sensor genes using retroelements, which copy a template by error-prone reverse transcription. If the conjecture is correct, some GUN4-domain sensor genes in cyanobacteria would instead be diversified by a Y1 transposase encoded next to them. The transposase would cut one DNA strand at the end of the sensor gene and so trigger replacement of that end with unrelated sequence. Enzymes known for moving DNA could thus also direct variation to specific genes.

## Summary

Y1 transposases nick DNA [1], and some have been proposed to mobilize or diversify palindromic repeats [2][3]. In certain marine cyanobacteria, these enzymes are also encoded near hypervariable peptide genes [4][5] and were proposed to diversify only the variable segments of the genes they face, but whether they cause the variation is unresolved [4]. A comparison of 6,343 cyanobacterial genome assemblies now links Y1 transposases to replacement of the 3′ segment of GUN4 sensor genes. Where an intact Y1 gene lay just downstream on the opposite strand, pairs of genomes carried unrelated segments between near-identical 600-nt flanks in 8 of 48 species. Where that position had neither Y1 nor a remnant of it, such replacements occurred in only 1 of 560 species (Fig. 1a, b). In metagenome reads, moreover, smaller changes within the segments tended to begin two nucleotides after a pyrimidine, as expected if a nuclease with a base preference had cut the DNA (Fig. 1c). Given these patterns, the Y1 transposase may nick the GUN4 segment repeatedly and thereby trigger its replacement.

![GUN4 3′ ends with near-identical flanks usually match between cyanobacterial genomes but are sometimes unrelated beside a Y1 gene, whose transposase may nick the end and trigger its replacement, with bars showing that unrelated ends are more common beside intact Y1 and that small changes tend to begin two nucleotides after a pyrimidine.](figures/figure.svg)

**Fig. 1.** A Y1 transposase may trigger replacement of the 3′ ends of cyanobacterial GUN4 sensor genes. (a) Beside a Y1 gene, pairs of genomes sometimes carry unrelated GUN4 ends between near-identical 600-nt flanks, termed replacements. Without a Y1 gene, ends usually match. In the proposed mechanism (dashed), the transposase triggers replacement by repeatedly nicking one DNA strand at the gene’s 3′ end. (b) Replacements occurred in 8 of 48 species with an adjacent intact Y1 gene, 0 of 130 with a Y1 remnant, and 1 of 560 with neither (control). However, an inconclusive test that added newer assemblies found some replacements beside remnants. (c) In metagenome reads, small changes (short stretches that differ between related alleles) tend to begin two nucleotides after a pyrimidine on the Y1-coding strand (N, any base), consistent with nicking. This pattern holds for 71% of 2,407 small changes in GUN4 and cyanobactin peptide genes, compared with a background of 53%, and for 31 of 32 tandem duplications, compared with 45% expected by chance.

## Outcome

_None._

## Evidence

### E1. Comparisons of closely related cyanobacterial genomes show that replacements of the GUN4 3′ segment are more common beside an intact Y1 transposase gene.

GUN4 genes in 6,343 genome assemblies were searched for replacements, defined as unrelated 3′ segments between near-identical flanks (Fig. 2a). Such replacements occurred in 8 of the 48 species in which an intact Y1 gene faced the segment from the opposite strand (Fig. 2b). By contrast, they occurred in only 1 of the 560 species with neither Y1 nor a remnant of it at that position (*P* = 7.2 × 10⁻⁹), although these species supplied far more sequence pairs to compare. The contrast persisted when two control cases excluded on inspection were counted (3 of 560 species, *P* = 1.2 × 10⁻⁷) or when the control was narrowed to more comparable loci (0 of 114 species, *P* = 3.8 × 10⁻⁵). Some loci without Y1 still carried a 16-nt motif that lies at the end of many Y1 genes and follows variable segments in four gene families. In these assemblies, however, replacements were not found beside a complete copy of this motif alone (46 species) or beside a Y1 remnant (130 species; Fig. 2b). Conversely, replacements occurred beside intact Y1 even without a complete motif. The data also argue against a role for diversity-generating retroelements, which mutate adenines by reverse transcription [6] and target some genes that encode GUN4-like domains, with IS200/IS605 (Y1-family) transposases noted beside some targets and proposed to disperse them [7]. Loci with the motif rarely lay near a reverse transcriptase gene (29 of 4,778 motif copies), and the changes at one *Limnospira* locus were not biased toward adenine. Together, these results point to an association with the Y1 gene itself rather than with its motif or with retroelements.

![At the left, two aligned genomes define a replacement as unrelated segments between near-identical flanks, and at the right, bars beside four gene maps show GUN4 3′ segment replacements in 17% of cyanobacterial species beside an intact Y1 transposase gene, 0.2% without Y1 and none beside a Y1 remnant or the Y1 motif alone.](figures/ev-genomes-chart.svg)

**Fig. 2.** Replacements of the GUN4 3′ segment are more common beside intact Y1 transposase genes. (a) A replacement is defined as unrelated segments between near-identical flanks. (b) Across 6,343 cyanobacterial assemblies, replacements occurred in 8 of 48 species beside intact Y1 and 1 of 560 at control loci, which have neither Y1 nor a remnant (*P* from Fisher’s exact test). Two further control cases were excluded on inspection. No replacements were found beside a remnant (130 species) or beside only the 16-nt motif that ends many Y1 genes (46 species).

**Limitations.** Y1 could merely mark loci that recombine readily rather than cause the replacements. The association held in several broad comparisons but was not significant when the same locus was compared with and without Y1.

- **Data:** GTDB cyanobacterial genomes (D1); IMG/VR viral sequences (D5); CRISPR spacers
- **Inputs:** 6,343 cyanobacterial assemblies (GTDB R232, which covers those released through September 3, 2025) with 27,622 GUN4-type gene ends, and 784 newer assemblies, mostly metagenome bins, for the held-out test. The larger scan took GUN4 ends from 883 NCBI assemblies absent from GTDB R232, 5,590 IMG/M metagenome assemblies, about 2,800 ENA metagenome assemblies or bins, and Logan contigs of 4,000 Sequence Read Archive runs. The eight species with a replacement beside intact Y1 come from *Nodularia*, *Pseudanabaena*, *Sphaerospermopsis*, *Limnospira*, *Leptolyngbya_A*, *Thermoleptolyngbya*, and the placeholder genera JAAFJU01 and JBEAPM01. Donor searches also used a separate set of 414 segments, 500 CRISPR spacers, and 143 Gb of viral DNA (IMG/VR).
- **Method:** Custom programs located the motif TTCCG[A/T]TACCTGGCAC, allowing two mismatches, and selected GUN4 ends by a protein signature (W-x3-[ST]-x3-[FY]-[GS]-[FYLIVW]-[STRKNG]-x-Q) that was informed by loci with the motif. A replacement was defined post hoc as at least 12 unrelated nucleotides between 600-nt flanks that each had at most two differences. Species counts, drawn from 117 pairs of haplotype sequences beside Y1 and 8,061 without it, were split post hoc by Y1 state and compared by Fisher’s exact test. The narrowed control comprised ends that had neither Y1 nor the motif but retained the conserved sequence that follows variable segments. For replacements of at least 20 nt beside the motif, donors were sought in the assemblies. For the 414 segments, they were sought as exact 24- and 28-nt matches in cyanobacterial and viral DNA, with shuffled segments and CRISPR spacers as controls. In the larger scan, a separate program kept ends with the protein signature and the conserved sequence that follows variable segments, and read the state of Y1 on the same contig. It compared no two sequences from one sample, and counted a sequence as new if its segment with 600-nt flanks occurred in no GTDB R232 assembly. The scan’s criteria were specified in advance, with the Sequence Read Archive runs added after they were set. Of these criteria, the contrasts with all ends lacking intact Y1 were met, whereas the contrast with remnants alone was missed as specified (permutation of mean shares over all divergence bins, *P* = 0.09). By the count given above, however, 0 of 51 species or loci beside a remnant had a replacement, against 8 of 41 beside intact Y1 (Fisher *P* = 0.001). The held-out test, the same-locus comparison and the matched test were specified in advance. The matched test used a separate program on 5,312 of the assemblies, selected GUN4 genes by their Pfam domain (PF05419) alone, and compared species within strata by permutation. Where no intact Y1 gene was present, it classed as a trace of Y1 any sequence that matched the Y1 protein domain or at least 50 nt of an intact Y1 gene, so its classes differ from those of the main count.
- **Outputs:** Number of species with a replacement for each state of Y1 and of the motif, and the rate of donor matches for each set of sequences.

### E2. Lake metagenome reads support the association in wild *Sphaerospermopsis*, whose segments are more diverse beside Y1, but show the reverse in *Pseudanabaena*.

Segment diversity was measured from individual DNA molecules (read pairs), because an assembly of a mixed population can attach a segment to the wrong flank. In one sample, a *Sphaerospermopsis* population was nearly uniform at six of seven loci used as controls for background variation. Its segments also barely varied at two loci without Y1, where the most common sequence made up 98% and 99% of reads. By contrast, a single-copy locus beside intact Y1 carried 25 distinct segments. A second locus beside Y1, probably in the same population, carried 84, of which 41 were seen at least twice (Fig. 3a). This pattern was reversed at a *Pseudanabaena* locus that occurs both with and without Y1: at equal sampling, the molecules without Y1 together carried 15 distinct segments, whereas those with Y1 carried 7 (Fig. 3b). The diversity without Y1 could come from a transposase acting in trans, because read depth indicated that most *Pseudanabaena* genomes in five lake metagenomes carried another intact Y1 gene elsewhere. However, apart from 3 of 621 molecules, each segment occurred only with Y1 or only without it, and many segments appeared in samples collected in both 2017 and 2022. This stability favors an old pool of segments that predates loss of the adjacent gene.

![Two column charts above gene maps show that Sphaerospermopsis has 25 and 84 distinct GUN4 3′ segments at two loci beside Y1 and one sequence in 98–99% of reads at two loci without Y1, whereas one Pseudanabaena locus has 7 distinct segments with Y1 and 15 without it.](figures/ev-molecules-chart.svg)

**Fig. 3.** In lake metagenome reads, GUN4 3′ segments are more diverse beside a Y1 transposase gene in *Sphaerospermopsis* but less diverse in *Pseudanabaena*. Bars count distinct segments on different scales, and controls lack adjacent Y1. (a) In one *Sphaerospermopsis* sample, two loci beside Y1, probably from the same population, carry 25 and 84 distinct segments, whereas two control loci barely vary. Another locus (not shown) is diverse despite apparently lacking adjacent Y1. (b) At one *Pseudanabaena* locus, DNA molecules with Y1 carry 7 distinct segments, whereas an equal number of control molecules carry 15.

**Limitations.** Segment diversity could reflect old alleles exchanged by recombination rather than replacement triggered by Y1. *Pseudanabaena* segments were less diverse with an adjacent Y1 gene than without one in all seven samples compared.

- **Data:** Lake metagenome reads; Spirulina lake reads (D4); Metatranscriptome RNA reads
- **Inputs:** One lake metagenome run (SRR29270179) for *Sphaerospermopsis*. One hot-spring sediment metagenome run (SRR35816488, PacBio long reads) for the end beside a broken Y1 gene. Lake read pairs that span both the segment and the Y1 site of *Pseudanabaena* sp020404895, including seven samples with at least six molecules in each Y1 state. *Limnospira* (spirulina) reads from Lake Dziani Dzaha, Mayotte, including 17 DNA runs from 2022 (SRP565735), RNA (SRP471800), and runs from 2014 and 2015.
- **Method:** A segment was counted only if it lay entirely on one read. In the hot-spring long reads, segments within 10% edit distance were merged, and the state of Y1 was scored only on reads that spanned the gene. Custom programs classified each *Pseudanabaena* molecule as having or lacking Y1 from 19-mers unique to each state. The two states were compared by rarefaction to equal numbers of molecules, in a test specified in advance.
- **Outputs:** Number of distinct segments for each locus and Y1 state, and the percentage of reads that carry the most common segment.

### E3. Sequences at the edges of smaller changes within the segments show a pyrimidine bias that fits diversification by repeated nicking and copying.

Alignments of related alleles showed that segments can also differ by short stretches, including tandem duplications. The edges of these stretches (junctions) could retain signs of cutting, because a nuclease with a base preference would leave a preferred base at a fixed distance from each cut. Indeed, 31 of the 32 duplication junctions that were mapped exactly in metagenome reads had a pyrimidine two nucleotides upstream on the Y1-coding strand, compared with 45% expected by chance (Fig. 4). Genome assemblies showed the same bias for duplications within segments or in the 150 nt of the gene just upstream of them (28 of 33: 18 of 22 in or overlapping a segment, 10 of 11 wholly upstream), but not for duplications farther away at the same loci (9 of 24; Fig. 4). The bias also extended beyond duplications: in reads of GUN4 genes and of cyanobactin peptide genes, which are likewise hypervariable [8], 71% of 2,407 changed stretches had a pyrimidine at this position, compared with a background of 53% (Fig. 1c). The bias peaked at this position. At the position next to the junction, by comparison, the excess of pyrimidines over background among the same 2,407 stretches was 5–9 percentage points, depending on the placement of junctions that the alignment left ambiguous. That excess was 9 points among the 1,742 stretches with a single possible placement. At the two positions farther upstream, the frequency of pyrimidines lay within 3 points of background under either placement, whereas the base flanking the other end of each stretch showed a pyrimidine deficit of 7 points, and simulated stretches remained near chance. These comparisons suggest that the pyrimidine two nucleotides upstream is a scar of strand cutting. The pyrimidine was also enriched at the ends of 246 stretches that appeared to have been copied from elsewhere in a parent allele (70%, compared with 49% expected; Fig. 4). A weaker enrichment at the sources of these copies (61%, compared with 52% expected) suggests that the template had been cut too. Together, these patterns fit several nicks followed by templated copying.

![Under a DNA strand that marks the edge of a changed stretch as a possible nick, paired bars show a pyrimidine two nucleotides upstream at 31 of 32 duplication junctions in metagenome reads (45% expected), 28 of 33 in or just upstream of segments in genome assemblies (9 of 24 farther away at the same loci) and 70% of the ends of 246 apparent copies (49% expected).](figures/ev-scar-chart.svg)

**Fig. 4.** A pyrimidine bias at the edges (junctions) of small changes within variable cyanobacterial gene segments fits nicking and copying. The diagram marks the position two nucleotides upstream of a junction on the strand encoding the Y1 transposase (N, any base). Bars show a pyrimidine there at 31 of 32 duplication junctions in metagenome reads (45% expected by chance), 28 of 33 in or just upstream of segments in genome assemblies (9 of 24 for control duplications farther away at the same loci), and 70% of the ends of 246 stretches apparently copied from elsewhere in a parent allele (49% expected by chance).

**Limitations.** The pyrimidine bias could reflect nicking or repair by enzymes other than Y1. Genome assemblies showed the bias even at loci without Y1 (10 of 11 duplications, versus 3 of 4 beside intact Y1).

- **Data:** Metagenome sequencing reads; Cyanobacterial genome assemblies
- **Inputs:** 1,390 pairs of related alleles from reads, comprising 211 cyanobactin pairs from blooms and GUN4 pairs from *Trichodesmium* (450), *Raphidiopsis raciborskii* (395), *R. brookii* (160), *Limnospira* (141), *Microcystis* (16) and four small sets (17). Copied stretches came from 1,693 separately aligned pairs, and the duplications in assemblies came from 17 genera.
- **Method:** Custom programs mapped junctions by aligning each allele with its nearest relative, taking exact junctions from tandem duplications without microhomology. A stretch was counted as copied if at least 7 nt matched another position in the parent allele, and the stricter count omitted sources that end at the edge of a changed stretch. A separate analysis sought 6-nt source matches for 535 new stretches of at least 6 nt. The controls included codon phase, neighboring and mirror positions, simulated stretches, and sources that were reversed or taken from other lineages. The bias was found post hoc in GUN4 data. The 20 predictions about segment change were specified in advance, and the blind test of sources used 39 copied stretches.
- **Outputs:** Frequency of a pyrimidine two nucleotides before junctions in each dataset and control, and the number of new stretches with a source in the parent allele.

### E4. Reads from clonal cultures do not reveal ongoing replacement beside intact Y1, whose expression in culture is mostly low.

Reads from 161 sequencing runs of clonal cultures were compared with each strain’s reference segment at loci beside intact Y1. Unlike differences among genomes or within a lake, a new segment in such a culture would indicate a recent replacement. Yet among the 13,200 DNA reads and 16,100 RNA reads that spanned the boundary between segment and flank, no new segment was detected in more than one read. Laboratory lines of strain PCC 7120 likewise retained the reference segment in all 12 DNA runs. Across the cultures, some reads did diverge at the boundary, but at similar rates beside intact Y1 (0.63% of reads) and at loci without it (0.51%). The cultures are a weak test, however, because in six of nine strains the median level of Y1 mRNA was only 0.005–0.15 times that of housekeeping mRNA. Moreover, the stresses examined, including nitrogen step-down and salt, did not raise this level threefold or more, except for rehydration of dried *Nostoc flagelliforme* (up to about fourfold in each of two studies, to at most 0.15 times the housekeeping level). A direct test of the enzyme would thus require its expression to be induced.

**Limitations.** Undetected replacement remains possible because the search would have missed short changes and rare segments. Y1 expression was not low everywhere, reaching about 0.5–1.8 times the housekeeping level in two datasets and two low-coverage runs.

- **Data:** Clonal culture sequencing runs; Culture RNA-seq datasets
- **Inputs:** 161 sequencing runs of clonal cyanobacterial cultures, with DNA from 27 strains and RNA from 14. The 12 DNA runs of PCC 7120 (resequencing, ChIP and Hi-C) came from four projects. Y1 expression was measured in RNA-seq datasets from nine strains.
- **Method:** In each read that spanned the boundary, a custom program compared the last 22 nt of the segment with the strain’s reference, merging forms that lay within six differences of a more common one. Loci without Y1 gave the baseline rate of divergence at the boundary. Y1 mRNA was normalized to housekeeping genes and compared between treatments. The culture tests were specified in advance.
- **Outputs:** Numbers of boundary-spanning reads and new segments, and the ratio of Y1 mRNA to housekeeping mRNA in each dataset.

## Validation

_None._

## Follow-ups

*If a Y1 transposase diversifies cyanobacterial GUN4 sensor genes by triggering replacement of their ends…*

### Q1. Do new ends turn the GUN4 domain into a variable sensor of phage infection?

Bacteria that keep generating new sensors could be prepared for viruses they have never encountered. *Synechocystis* GUN4 binds a chlorophyll precursor [9], but in one *Sphaerospermopsis* population a related sensor gene had 25 different ends, perhaps for other ligands. Phages might supply these ligands, since the bacterium *Thiohalocapsa* uses retroelements to diversify putative sensors associated with antiphage defenses [10]. Ends that recognize different phages could reveal Y1 as a bacterial counterpart of the transposon-derived enzyme [11] that assembles antibody genes in jawed vertebrates.

### Q2. Does read-through transcription from the Y1 gene determine where the transposase generates diversity?

An enzyme that rewrites one gene while sparing others needs something to confine it to the right gene. Y1 transposases of *Helicobacter* and *Deinococcus* depend on single-stranded DNA [12], and pilin gene variation in *Neisseria gonorrhoeae* requires correctly oriented transcription nearby [13]. Transcription separates DNA strands, and read-through from Y1 into the facing GUN4 end would expose the strand carrying the suspected cut sites. The answer might show whether genes become hypervariable by acquiring a neighbor that both supplies and aims the enzyme.

## Data sources

### D1. GTDB cyanobacterial genomes

6,343 cyanobacterial genome assemblies, release r232, searched for the end motif and GUN4 gene ends

### D2. Near-identical genome pairs

Near-identical assemblies whose GUN4 3′ segment differs, for six of the eight species, in *Nodularia*, *Limnospira*, *Sphaerospermopsis*, *Pseudanabaena*, *Thermoleptolyngbya*, *Leptolyngbya_A*. GCA_028330165.1 is filed at NCBI as *Microcystis aeruginosa* and assigned to *Nodularia spumigena* by GTDB

- [GCF_032350375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032350375.1/)
- [GCF_038086985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038086985.1/)
- [GCA_028330165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028330165.1/)
- [GCF_028328755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028328755.1/)
- [GCA_028328865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028328865.1/)
- [GCF_028330355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028330355.1/)
- [GCF_028329245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028329245.1/)
- [GCA_046064075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046064075.1/)
- [GCA_046063925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046063925.1/)
- [GCA_021299235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021299235.1/)
- [GCA_046315335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046315335.1/)
- [GCA_947457495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947457495.1/)
- [GCF_013177315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013177315.1/)
- [GCF_016919485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016919485.1/)
- [GCF_014695615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014695615.1/)
- [GCF_039962215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039962215.1/)

### D3. *Pseudanabaena* lake series

Lake metagenome assemblies of *Pseudanabaena* lacking the facing transposase gene

- [PRJNA662092](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA662092)

### D4. Spirulina lake reads

Lake Dziani Dzaha *Limnospira* metagenome DNA and RNA reads, with reference strain genomes

- [SRP565735](https://www.ncbi.nlm.nih.gov/sra/?term=SRP565735)
- [SRP471800](https://www.ncbi.nlm.nih.gov/sra/?term=SRP471800)
- [CP019998.1](https://www.ncbi.nlm.nih.gov/nuccore/CP019998.1)
- [GCA_038086985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038086985.1/)

### D5. IMG/VR viral sequences

143 billion nucleotides of viral DNA searched for donors of variable segments

## References

1. Ronning et al. 2005, Molecular Cell. “Active Site Sharing and Subterminal Hairpin Recognition in a New Class of DNA Transposases.” Characterized ISHp608 TnpA, a dimer with shared active sites, showing Mg2+ and conserved Tyr127 were essential for DNA nicking and forming a covalent TnpA–DNA intermediate. [Link](https://doi.org/10.1016/j.molcel.2005.07.026)
2. Bertels & Rainey 2011, PLoS Genetics. “Within-Genome Evolution of REPINs: a New Family of Miniature Mobile DNA in Bacteria.” Genome analyses of *Pseudomonas fluorescens* SBW25 and other bacteria linked REP doublets (REPINs) to adjacent RAYT transposases, proposing RAYTs mobilize REPINs rather than single REPs. [Link](https://doi.org/10.1371/journal.pgen.1002132)
3. Ton-Hoang et al. 2012, Nucleic Acids Research. “Structuring the bacterial genome: Y1-transposases associated with REP-BIME sequences.” In vitro, *E. coli* TnpA-REP cut single-stranded DNA at CT dinucleotides and transferred strands; its low cleavage specificity was proposed to diversify paired REP repeats. [Link](https://doi.org/10.1093/nar/gkr1198)
4. Laurenceau et al. 2020, bioRxiv. “Association of lanthipeptide genes with TnpA REP transposases in marine picocyanobacteria.” In marine picocyanobacteria, prochlorosin genes co-localized with TnpA REP transposases, proposed to drive diversifying recombination; a later note found no strong evidence for or against a causal relationship, suggesting high recombination might explain missing phylogenetic linkage. [Link](https://doi.org/10.1101/2020.03.09.984088)
5. Cubillos-Ruiz et al. 2017, Proceedings of the National Academy of Sciences. “Evolutionary radiation of lanthipeptides in marine cyanobacteria.” Deep sequencing of wild picocyanobacterial populations indicated diversifying selection favoring large, indel-based changes in prochlorosin precursor genes, while the lanthionine synthetase remained under purifying selection. [Link](https://doi.org/10.1073/pnas.1700990114)
6. Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Across 31,007 metagenomic diversity-generating retroelements, adenine-biased mutagenic retrohoming diversified C-terminal variable regions of target proteins, mostly phage tail and membrane proteins, and was broadly active. [Link](https://doi.org/10.1038/s41467-021-23402-7)
7. Vallota-Eastman et al. 2020, BMC Genomics. “Role of diversity-generating retroelements for regulatory pathway tuning in cyanobacteria.” Across 52 cyanobacterial genomes, retroelements hypervaried C-terminal lectin-like domains, some fused to GUN4-like domains, with nearby transposases, most widely IS200/IS605, proposed to disperse target genes and move retroelement components. [Link](https://doi.org/10.1186/s12864-020-07052-5)
8. Donia et al. 2006, Nature Chemical Biology. “Natural combinatorial peptide libraries in cyanobacterial symbionts of marine ascidians.” The study showed that *Prochloron* symbionts of ascidians produced diverse patellamides from small hypervariable cassettes within a conserved genetic background, with one pathway per strain. [Link](https://doi.org/10.1038/nchembio829)
9. Verdecia et al. 2005, PLoS Biology. “Structure of the Mg-Chelatase Cofactor GUN4 Reveals a Novel Hand-Shaped Fold for Porphyrin Binding.” The porphyrin-binding domain of *Synechocystis* GUN4 adopted a fold shaped like a cupped hand, with a specific site for the chlorophyll precursor Mg-protoporphyrin IX. [Link](https://doi.org/10.1371/journal.pbio.0030151)
10. Doré et al. 2024, Proceedings of the National Academy of Sciences. “Targeted hypermutation of putative antigen sensors in multicellular bacteria.” In the multicellular bacterium *Thiohalocapsa*, genes diversified by retroelements were associated with NACHT-domain antiphage defenses and were proposed to act as antigen sensors. [Link](https://doi.org/10.1073/pnas.2316469121)
11. Kapitonov and Jurka 2005, PLoS Biology. “RAG1 Core and V(D)J Recombination Signal Sequences Were Derived from Transib Transposons.” Sequence comparisons indicated that the catalytic core of RAG1, which carries out V(D)J recombination with RAG2 in jawed vertebrates, derived from a Transib transposase. [Link](https://doi.org/10.1371/journal.pbio.0030181)
12. He et al. 2015, Microbiology Spectrum. “The IS200/IS605 Family and ‘Peel and Paste’ Single-strand Transposition Mechanism.” A review described how IS200/IS605 elements, including IS608 of *Helicobacter pylori* and ISDra2 of *Deinococcus radiodurans*, transposed through obligatory single-stranded DNA intermediates. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0039-2014)
13. Cahoon and Seifert 2013, PLoS Pathogens. “Transcription of a cis-acting, Noncoding, Small RNA Is Required for Pilin Antigenic Variation in Neisseria gonorrhoeae.” In *Neisseria gonorrhoeae*, pilin variation required transcription of a nearby small RNA, was disrupted by reorienting it, and was not rescued by expression of the small RNA from a distant site. [Link](https://doi.org/10.1371/journal.ppat.1003074)

## Related conjectures

- [128. A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends](../../05-genome-rearrangement/128-hypervariable-bacterial-gene-ends/conjecture.md)
- [228. A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats](../../02-gene-editors/228-a-predicted-nuclease-beside-dna-repeats/conjecture.md)
- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [183. CRISPR-associated transposons in *Azospirillum*, *Endozoicomonas* and a cyanobacterium may replace host DNA between two guide targets](../../02-gene-editors/183-two-guide-crispr-transposons/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/231

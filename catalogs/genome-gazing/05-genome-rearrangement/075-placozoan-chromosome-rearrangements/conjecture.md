---
id: 75
title: "Megabase chromosome segments may be ordered differently in haploid and somatic cells of the placozoan *Trichoplax*"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Chromosome biology", "Marine", "Chromosomes", "Germline", "Recombination", "Genome biology", "Evolutionary biology", "chromosome rearrangement", "germline-soma difference", "Placozoa", "Animals", "Genes and RNA", "Evolution", "Single-cell data", "DNA reads", "Genomes", "RNA reads"]
related: [8, 54, 55, 164]
version: 3
released_at: "2026-12-17T16:19:36Z"
source: "https://conjectures.claude.com/genome-gazing/75"
---

# 75. Megabase chromosome segments may be ordered differently in haploid and somatic cells of the placozoan *Trichoplax*

## Teaser

In haploid cells of one *Trichoplax* clone, some sequences that lie megabases apart in somatic DNA segregate together as though they were neighbors.

## Significance if true

Except at immune receptor loci, animal somatic cells are assumed to keep the DNA they retain in its germline order. If the conjecture is correct, large chromosome segments in the simple marine animal *Trichoplax* would follow one order in the soma and another in the haploid cells proposed to be its germ cells. This difference could arise if the soma rearranges its chromosomes after each sexual cross. A single animal would then use one arrangement of its genome and pass on another.

## Summary

Programmed rearrangements reorder DNA in ciliates [1], a cyanobacterium [2], and human lymphocytes [3], and they eliminate DNA from the soma of lampreys [4][5] and ascarid nematodes [6]. In *Trichoplax*, which multiplies clonally but shows signs of sexual reproduction [7], a reanalysis of single-cell RNA-seq data [8] now identifies haploid cells. Within one clone, their genotypes yield a linkage map that joins chromosome segments differently from the reference genome (Fig. 1a). Markers are tightly linked across the map’s four new junctions (4% recombination) but only loosely linked across the corresponding reference junctions (25%; Fig. 1b). By contrast, the mostly somatic DNA of whole animals follows the reference, with only faint signs of the new junctions in sequencing reads and chromatin contacts. On two of the six chromosomes, megabase segments may thus be moved or inverted in the haploid cells relative to the soma (Fig. 1a).

![A typical animal keeps one order of chromosome segments, whereas Trichoplax has A B C D in somatic cells and may pass on A C B′ D′ plus an 8.5-Mb inversion through haploid cells, above bars showing 25% recombination across reference junctions against 4% across new junctions, and somatic RNA mostly crossing reference junctions while RNA of the possible germ lineage enters germ-only DNA.](figures/figure.svg)

**Fig. 1.** Megabase chromosome segments may be ordered differently in somatic and haploid (possibly germ) cells of *Trichoplax*. (a) Somatic chromosomes (two of six shown) follow the reference genome, whereas the proposed haploid order (dashed), which would pass to offspring, replaces four reference junctions between segments with four new junctions. Crossed lines mark moves, primes and circular arrows mark inversions. (b) In one clone’s haploid cells, markers recombined in 222 of 879 cases (25%, loosely linked) across reference junctions and 40 of 950 (4%, tightly linked) across new junctions. Each case is one marker pair in one cell. Control sites, comparable positions elsewhere in the genome, show 5–11% and 4–9% recombination, respectively. (c) Bars show single-cell RNA-seq molecules that either cross reference junctions or extend into germ-only DNA. Counts (n) are pooled across clones. Germ-only DNA is sequence that is absent from the reference and attributed to the proposed germ cells. In somatic cells, 11 molecules cross reference junctions and 2 enter germ-only DNA, compared with 0 and 12 in the possible germ lineage. No molecule spans a new junction.

## Outcome

_None._

## Evidence

### E1. Single-cell RNA-seq of haploid cells from one *Trichoplax* clone yields a linkage map in which megabase segments of two chromosomes are moved or inverted relative to the reference genome.

In a reanalysis of single-cell RNA-seq data [8], SNP genotypes indicated that about 415 cells from the Hawaii clone of *Trichoplax* sp. H2 were haploid. Although the sequencing was shallow, none of 2,762 clearly diploid control cells appeared haploid at the same depth. The haploid cells were then used to order about half of the genome by linkage between markers. The resulting map matched the reference (body order) on four chromosomes but placed segments of 1.6–8.5 Mb differently on the other two. In this proposed germ order, one chromosome runs A C B′ D′ instead of A B C D (primes mark inverted segments), and the second carries an 8.5-Mb inversion (Fig. 2). Recombination was measured at the four junctions where the two orders differ, with aneuploid cells excluded and cells with identical crossovers counted only once, which left 300 distinct crossover patterns. Across these patterns, marker pairs flanking the new junctions of the germ order recombined in only 4% of cases (40 of 950), in line with the 4–9% at comparable sites. By contrast, pairs flanking the junctions of the body order recombined in 25% of cases (222 of 879), well above the 5–11% at comparable sites (Fig. 2). In 229 haploid cells from a second clone, which recombined about four to five times as densely for unexplained reasons, both frequencies were higher (20% at new junctions and 45% at body-order junctions), but A C B′ D′ still ranked first of 192 possible orders. Thus, at least in the Hawaii clone, segments that lie far apart in the reference segregate as neighbors.

![Bars beside two chromosomes, drawn in reference order (A B C D) and proposed germ order (A C B′ D′, plus an 8.5-Mb inversion), show that marker pairs recombine in 25% of cases across reference junctions (comparable sites 5–11%) but 4% across new junctions (4–9%) in the Hawaii clone, and in 45% against 20% in a second clone.](figures/ev-crossovers-chart.svg)

**Fig. 2.** Linkage in haploid *Trichoplax* cells favors a proposed germ order of chromosome segments over the reference (body) order. Left, arrowheads mark junctions where the orders differ, and primes mark inversions. Middle, in the Hawaii clone, 25% of cases (222/879) recombined across reference junctions and 4% (40/950) across new junctions. Comparable sites, the background control, gave 5–11% and 4–9%, respectively. A case is one marker pair in one cell, and cells with identical crossover patterns are counted once. Right, a second clone with more recombination overall gave 45% across reference junctions and 20% across new junctions.

**Limitations.** Linkage does not prove rearrangement, because free recombination with massive selective cell death could mimic it. An inconclusive *Trichoplax adhaerens* analysis ranked the germ order 24th of 192, although a modified count weakly favored it.

- **Data:** GEO single-cell RNA; SRA sequencing runs; GenBank genome assembly
- **Inputs:** Single-cell RNA-seq runs of the Hawaii clone (SRR24886407 and SRR24886411; GSE234601, PRJNA982113), with 560,000 phased SNPs and 314 usable 2-kb windows per cell, and six more Hawaii cells (SRR24886420 to SRR24886422) for the comparison with simulated tracts. Other runs came from the second H2 clone (SRR24886417) and the Grell clone of *Trichoplax adhaerens* (SRR24886409, SRR24886413, SRR24886415, and SRR24886427). The reference genome was GCA_000150275.1, with scaffolds ordered by Micro-C and body-order junctions (0-based) at DS985243:5,234,142, DS985243:3,666,643, DS985263:599,675, and DS985241:11,934,908.
- **Method:** Genotypes were used to divide the source study’s one H2 strain into two clones and to infer that the Hawaii clone is a hybrid. In an exploratory analysis, a custom program found the order of 250-kb bins that gave the fewest haplotype switches. Recombination frequencies were compared descriptively against gap-matched sites with the same flanks (up to five 100-kb bins within 1.5 Mb). Distinct crossover patterns were derived from the raw reads, after removal of aneuploid cells and duplicated markers, and each was counted once. In the second clone, the other ranking method used 247 haploid cells and was retuned on the four remaining chromosomes. This retuning was exploratory.
- **Outputs:** The best-supported segment order for each chromosome and the recombination frequency for each marker pair.

### E2. Whole-animal DNA reads follow the reference genome, but a chain of rare reads pooled from four clones bridges one of the linkage map’s new junctions.

Public DNA reads from two animals of the Hawaii clone crossed all four body-order junctions at about full depth (Fig. 3a), which implies that both haplotypes carry these junctions and argues against a misassembled reference. In some libraries, however, rare reads ran from a segment end into extra, low-coverage sequence that the reference lacks. To find where this sequence leads, overlapping reads were chained from each end without assuming any order. At the highest of five stringencies, the end of segment A and the start of segment C connected only to each other, as in the germ order. Although these ends lie 1.6 Mb apart in body order, they were bridged by a chain of 33 molecules tiling just 7.0 kb of extra sequence (Fig. 3b). Such sequence, termed germ-only DNA, is attributed to the proposed germ cells. In single-cell RNA-seq pooled across clones, cells of the proposed germ lineage (only four typed as haploid) supplied 12 RNA molecules entering germ-only DNA, mostly at one junction, whereas somatic cells supplied just 2 (Figs. 1c, 3b). Conversely, all 11 molecules that crossed body-order junctions came from somatic cells (Figs. 1c, 3a). If the haploid cells had simply come from a subline of animals with rearranged chromosomes, the stock that yielded these cells should be rich in germ-only DNA. Instead, this DNA was scarce in libraries from the second clone’s stock, and traces of it were found inside single animals (16 molecules from one junction across five Hawaii animals [9]). Both findings argue against a rearranged subline.

![Maps show Trichoplax chromosome segments A and C 1.6 Mb apart in the reference but bridged by a chain of 33 molecules across 7.0 kb of germ-only DNA, and RNA counts show 11 somatic against 0 proposed germ-lineage molecules crossing reference junctions and 2 against 12 entering germ-only DNA.](figures/ev-molecules-chart.svg)

**Fig. 3.** Rare *Trichoplax* reads suggest an alternative order of chromosome segments. (a) Whole-animal DNA reads cross all four reference junctions (two shown). Somatic cells supplied 11 RNA molecules crossing these junctions, whereas the proposed germ lineage supplied none. (b) A chain of 33 overlapping molecules bridges segments A and C through germ-only DNA, sequence absent from the reference and attributed to proposed germ cells. Somatic cells supplied 2 RNA molecules entering germ-only DNA, whereas the proposed germ lineage supplied 12. Bars pool single-cell RNA-seq counts across clones and junctions.

**Limitations.** Reads merely entering germ-only DNA do not show a new order, because DNA elimination could also produce them. The A-to-C chain rests on single molecules at two links, and lower stringencies paired some other ends wrongly.

- **Data:** ENA sequencing runs; SRA sequencing runs; 10x single-cell RNA
- **Inputs:** DNA from individual Hawaii animals (ERR2992734 to ERR2992738), ChIP-seq (SRR24886381, SRR24886385) and ATAC-seq (SRR24886397 to SRR24886400) of the second clone, and 10x single-cell RNA-seq libraries made without genome amplification (PRJNA982113). The tiling drew on about 90 DNA and RNA runs from five clones, with or without Micro-C reads (SRR28164551 to SRR28164558), and four of these clones supplied the 33 molecules.
- **Method:** Reads that crossed body-order junctions or entered germ-only DNA were counted after duplicate read pairs were merged within each run. Single-cell RNA was counted by molecule (cell barcode and unique molecular identifier), and for 8 of the 25, including both epithelial ones, reads lay on either side of the segment end but none clearly crossed it. A custom program extended each segment end by chaining reads that shared 20-mers, at five stringency settings.
- **Outputs:** Numbers of reads crossing each body-order junction or entering germ-only DNA, and the tiled length and number of supporting molecules per new junction.

### E3. Whole-animal Micro-C contacts in one *Trichoplax adhaerens* clone weakly support the presence of all four new junctions in a small minority of genome copies.

If some nuclei carry the germ order, the segment ends that meet at each new junction should make excess chromatin contacts, even though they lie far apart in body order. Such contacts were sought in a reanalysis of Micro-C data from the Grell clone of *Trichoplax adhaerens* [10]. For each of six segment ends at the four junctions, more than 2,200 distant sites were ranked by their preference for contacting that end rather than its body-order neighbor. In every case, the top-ranked site was the partner predicted by the linkage map (Fig. 4a). The excess contacts between partners were faint, corresponding to about 1–3% of genome copies, but they appeared on both haplotypes. By two of three criteria, these contacts also decayed with distance as expected for linear junctions rather than chromatin loops. The junction between segments A and C allowed a further test, because its 7.0 kb of germ-only DNA had been tiled by overlapping reads. Within 300 kb of the segment ends, this DNA made 177 contacts with A and 222 with C, but only 1 with B (Fig. 4b). These contacts thus fit a position between A and C, as the germ order predicts.

![Maps show two segment ends far apart in the reference order but joined at one of four proposed new junctions, in about 1–3% of genome copies, and bars show that the predicted partner ranks first of more than 2,200 distant sites at all six segment ends and that germ-only DNA makes 177 contacts with segment A and 222 with C but one with B.](figures/ev-microc-chart.svg)

**Fig. 4.** Whole-animal Micro-C chromatin contacts in one *Trichoplax adhaerens* clone weakly support four new junctions in the germ order, the chromosome segment order inferred from haploid cells. (a) At all six segment ends, the linkage-predicted partner outranks over 2,200 distant sites in preference for that end over its reference neighbor. Contacts above expectation correspond to about 1–3% of genome copies. (b) Within 300 kb of segment ends, germ-only DNA, the extra sequence at the proposed A–C junction, makes 177 contacts with A, 222 with C, and 1 with control segment B, which separates A and C in the reference.

**Limitations.** The contacts could come from mismapping or a few animals with rearranged chromosomes rather than germ cells. Seven of 46 control regions had contacts as strong as the weakest contact at a predicted junction.

- **Data:** SRA Micro-C reads; GenBank genome assembly
- **Inputs:** A total of 684 million read pairs from four Micro-C libraries of whole dissociated animals, each sequenced twice (PRJNA1082251, SRR28164551 to SRR28164558) and assigned to the Grell clone by genotype. The *Cladtertia* comparison used Micro-C runs SRR30664515 to SRR30664517. The reference genome was GCA_000150275.1.
- **Method:** Windows 150–400 kb away set the expected contact counts. A custom program ranked distant sites by the asymmetry of their contacts across each body-order junction, and contact strength was compared with that at 46 control windows (both sides of 23 sites). The three criteria for the decay of contacts with distance were specified in advance. Contacts of the tiled germ-only DNA were counted separately for segments A, B, and C.
- **Outputs:** Rank of the predicted partner per segment end, estimated fraction of genome copies per new junction, and contacts from the tiled germ-only DNA per segment.

### E4. Genome sequences of *Trichoplax* and two related placozoans give limited evidence that the proposed germ order is long-standing.

If the germ order is long-standing and did not arise in culture, it could have left traces in genomes from other laboratories. In a reanalysis of one such genome, the 2008 *Trichoplax* reference [11], four chromosomes showed a steady centromere-to-tip gradient in the tetranucleotide frequencies of noncoding DNA. The other two followed this gradient better in germ order than in body order (CpG and TpA dinucleotides also favored the germ order, but GC content alone did not). For one of these two chromosomes, the germ order ranked third of 192 possible orders, whereas the body order ranked 89th. Related placozoans offered a separate test, because a nearly homozygous tract is inherited as one block and should be unbroken in the order present at meiosis. In reads from *Hoilungia* H25 [12], one such tract fell into two parts in body order. It ran from the end of segment A through B and C, stopped within about 100 nucleotides of the junction with D, and resumed at the far end of D. The germ order joins this far end to B and would therefore make the tract continuous. A tract in placozoan H19 similarly stopped at the body-order junction on the second of the two chromosomes. Only 0.02 such stops would be expected if tract edges were distributed uniformly. Across about 20 *Hoilungia* samples [12][13], sequence shared by descent was also inherited together across the new junctions of A with C and of C with B (*P* = 0.00002 for the four new junctions together compared with distant sites, by an exploratory score, and below 0.001 with any one sample removed), although reads from three deeply sequenced clones crossed the A–B and B–C junctions of the body order at full depth. In mostly somatic DNA of five Hawaii animals [9], two nearly homozygous tracts ended within 750 nucleotides of the two body-order junctions that are chromosome ends in germ order, which suggests that somatic DNA descends from that order. Together, the gradient and the tracts weigh modestly against the germ order having arisen in culture.

**Limitations.** These genomic traces could reflect an ancestral arrangement or crossover hot spots rather than a present germ order. The *Hoilungia* test for co-inheritance across germ-order junctions reached only *P* = 0.06 with a prespecified score.

- **Data:** NCBI RefSeq assembly; GenBank genome assemblies; SRA sequencing runs
- **Inputs:** Genome assemblies of the Grell clone (2008; GCF_000150275.1, GCA_000150275.1), with scaffolds ordered by Micro-C, and of *Trichoplax* sp. H2 (2018; GCA_003344405.1), together with sequencing runs of *Hoilungia* H25 (SRR36448973) and placozoan H19 (SRR36689143) [12]. For the count across *Hoilungia*, reads of about 20 samples (including SRR36448973, SRR5311040, SRR36518132, and the RNA run SRR5311041, with thin placozoan reads in about 60 public runs) were used, and contigs were placed on the *Cladtertia* assembly of [10].
- **Method:** A custom program ranked 192 possible orders of one chromosome, under two rules, by their centromere-to-tip gradients in noncoding base composition. One rule and the SNP test were specified in advance, whereas the junctions came from exploratory analysis. In a partly exploratory analysis, edges of nearly homozygous tracts were compared with body-order junctions, against a null model of uniformly distributed edges.
- **Outputs:** Base-composition rank per candidate order, and positions of tract edges relative to body-order junctions in each relative.

## Validation

_None._

## Follow-ups

*If Trichoplax orders chromosome segments differently in its soma and its haploid germ cells…*

### Q1. Do adult *Trichoplax* cells reorder chromosomes as they differentiate, or is the germline kept separate?

Chromosome order could reveal when this simple animal separates germline from body, a clue to how germlines evolved. Adult stem cells of the cnidarian *Hydractinia* produce both soma and gametes [14], and similar cells in *Trichoplax* would make reordering recur throughout life. If instead reordering happens only in embryos, the cycling cells found in placozoans [8] should have the somatic order, apart from a dedicated germline. That outcome could mean that *Trichoplax* lineages apparently asexual for decades [15] carry separately evolving germline and somatic genomes.

### Q2. Does the soma undo old germline inversions to restore an ancestral gene order?

If the body can undo chromosome rearrangements, the germline is freer to accumulate them. Somatic cells of the nematode *Ascaris* split chromosomes at inferred sites of past fusion [16], and the ciliate *Oxytricha* tolerates scrambled germline genes [17] by reordering their pieces. By analogy, *Trichoplax* may reverse old inversions, and its somatic junctions should then reassemble genes or gene clusters that remain unbroken in other animals. Such junctions could show that reordering persists by masking inherited damage, without adding a new function.

## Data sources

### D1. Single-cell RNA, haploid cells

Single-cell RNA of *Trichoplax* clones, source of haploid-cell genotypes

- [GSE234601](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234601)
- [PRJNA982113](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA982113)
- [SRR24886407](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886407)
- [SRR24886411](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886411)
- [SRR24886417](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886417)
- [SRR24886409](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886409)
- [SRR24886413](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886413)
- [SRR24886415](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886415)
- [SRR24886427](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886427)
- [SRR24886420](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886420)
- [SRR24886421](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886421)
- [SRR24886422](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886422)

### D2. Micro-C, Grell clone

Whole-animal Micro-C of the *Trichoplax* Grell clone

- [PRJNA1082251](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1082251)
- [SRR28164551](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164551)
- [SRR28164552](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164552)
- [SRR28164553](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164553)
- [SRR28164554](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164554)
- [SRR28164555](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164555)
- [SRR28164556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164556)
- [SRR28164557](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164557)
- [SRR28164558](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164558)

### D3. *Trichoplax* DNA runs

Shotgun DNA of single animals, and bulk ATAC-seq and ChIP-seq

- [ERR2992734](https://www.ebi.ac.uk/ena/browser/view/ERR2992734)
- [ERR2992735](https://www.ebi.ac.uk/ena/browser/view/ERR2992735)
- [ERR2992736](https://www.ebi.ac.uk/ena/browser/view/ERR2992736)
- [ERR2992737](https://www.ebi.ac.uk/ena/browser/view/ERR2992737)
- [ERR2992738](https://www.ebi.ac.uk/ena/browser/view/ERR2992738)
- [SRR24886381](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886381)
- [SRR24886385](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886385)
- [SRR24886397](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886397)
- [SRR24886398](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886398)
- [SRR24886399](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886399)
- [SRR24886400](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886400)

### D4. Placozoan shotgun DNA

Shotgun DNA of related placozoans (H25, H13, H15, H19) and of H17, one of the five tiling clones

- [SRR36448973](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36448973)
- [SRR5311040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5311040)
- [SRR36518132](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36518132)
- [SRR36689143](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36689143)
- [SRR36483029](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36483029)

### D5. Placozoan genome assemblies

*Trichoplax adhaerens* Grell reference (2008) and Panama clone H2 assembly (2018)

- [GCF_000150275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/)
- [GCA_000150275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000150275.1/)
- [GCA_003344405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003344405.1/)

## References

1. Chen et al. 2014, Cell. “The Architecture of a Scrambled Genome Reveals Massive Levels of Genomic Rearrangement during Development.” In *Oxytricha trifallax*, an RNA-mediated developmental pathway eliminated interrupting noncoding DNA and reordered germline gene fragments by inversions and permutations into functional somatic genes. [Link](https://doi.org/10.1016/j.cell.2014.07.034)
2. Uesaka et al. 2024, Plant and Cell Physiology. “Restoration of the Functional nif Gene Cluster by Complex Recombination Events during Heterocyst Development in the Nitrogen-Fixing Cyanobacterium *Calothrix* sp. NIES-4101.” A cyanobacterium assembles four genes from 13 parts spread over 350 kb in one cell type, by a proposed seven excisions and two inversions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11249958/)
3. Weichhold et al. 1990, Nature. “Megabase inversions in the human genome as physiological events.” Megabase inversions at the antibody kappa locus. [Link](https://www.nature.com/articles/347090a0)
4. Smith et al. 2012, Current Biology. “Genetic Consequences of Programmed Genome Rearrangement.” In sea lamprey, identified DNA lost from somatic cells and three PCR-checked germline-soma breakpoints near short palindromes. [Link](https://doi.org/10.1016/j.cub.2012.06.028)
5. Smith et al. 2018, Nature Genetics. “The sea lamprey germline genome provides insights into programmed genome rearrangement and vertebrate evolution.” Several hundred genes in the *Petromyzon marinus* germline genome were reproducibly eliminated from somatic cells during early development; their mouse homologs were often polycomb-marked. [Link](https://doi.org/10.1038/s41588-017-0036-1)
6. Simmons et al. 2024, Current Biology. “Chromosome fusion and programmed DNA elimination shape karyotypes of nematodes.” Comparing ascarid karyotypes, the study found germline chromosomes arose by fusion of smaller ancestral chromosomes, and programmed DNA elimination breaks resolved them into pre-fusion somatic karyotypes. [Link](https://doi.org/10.1016/j.cub.2024.04.022)
7. Eitel et al. 2011, PLoS ONE. “New Insights into Placozoan Sexual Reproduction and Development.” Five putative sperm-marker genes were expressed in adult placozoans (four in H2), and oocytes and embryos to about 128 cells were induced, supporting current bisexual reproduction alongside vegetative propagation. [Link](https://doi.org/10.1371/journal.pone.0019639)
8. Najle et al. 2023, Cell. “Stepwise emergence of the neuronal gene expression program in early animal evolution.” Single-cell atlases of four placozoans identified conserved gene modules, including a cross-cell-type meiosis/gametogenesis module, alongside peptidergic, epithelial, gland, lipophil, and fiber programs. [Link](https://doi.org/10.1016/j.cell.2023.08.027)
9. Gruber-Vodicka et al. 2019, Nature Microbiology. “Two intracellular and cell type-specific bacterial symbionts in the placozoan *Trichoplax* H2.” Source of the single-animal *Trichoplax* H2 DNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6784892/)
10. Kim et al. 2025, Nature. “Chromatin loops are an ancestral hallmark of the animal regulatory genome.” *Trichoplax adhaerens* Micro-C data rescaffolded the genome to chromosome level, and loop calls were filtered to remove signals from inversions or assembly artifacts. It also scaffolded a *Cladtertia collaboinventa* assembly to chromosome level. [Link](https://doi.org/10.1038/s41586-025-08960-w)
11. Srivastava et al. 2008, Nature. “The *Trichoplax* genome and the nature of placozoans.” Sequenced and analyzed the roughly 98 Mb compact nuclear genome of *Trichoplax adhaerens*, showing conserved gene content, structure, and synteny with eumetazoan genomes. [Link](https://doi.org/10.1038/nature07191)
12. Kamm et al. 2026, PLoS ONE. “Seven novel short read genomes of placozoans.” Source of the H25, H19, H17, and H15 reads. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13805765/)
13. Eitel et al. 2018, PLoS Biology. “Comparative genomics and the nature of placozoan species.” The *Hoilungia hongkongensis* draft genome (87 Mb) retained macrosynteny with *Trichoplax adhaerens*, but about 25% of genes were inverted or translocated, often as blocks. [Link](https://doi.org/10.1371/journal.pbio.2005359)
14. Varley et al. 2023, Current Biology. “Pluripotent, germ cell competent adult stem cells underlie cnidarian regenerative ability and clonal growth.” Single adult stem cells transplanted in the cnidarian *Hydractinia symbiolongicarpus* self-renewed and contributed to all somatic lineages and to gamete production. [Link](https://doi.org/10.1016/j.cub.2023.03.039)
15. Kamm et al. 2018, Scientific Reports. “Trichoplax genomes reveal profound admixture and suggest stable wild populations without bisexual reproduction.” Genome comparison suggested that two *Trichoplax* lineages arose from one interbreeding event at least several decades ago and had not reproduced sexually since. [Link](https://doi.org/10.1038/s41598-018-29400-y)
16. Estrem and Wang 2023, PLoS Pathogens. “Programmed DNA elimination in the parasitic nematode Ascaris.” This review reported that DNA elimination in *Ascaris* split many germline chromosomes in somatic cells, at sites where comparative genomics indicated earlier fusions. [Link](https://doi.org/10.1371/journal.ppat.1011087)
17. Braun et al. 2018, G3: Genes, Genomes, Genetics. “Russian Doll Genes and Complex Chromosome Rearrangements in Oxytricha trifallax.” Several germline genes of *Oxytricha trifallax* were nested and highly scrambled, an arrangement tolerated because RNA-guided processes reordered the fragments as the somatic nucleus developed. [Link](https://doi.org/10.1534/g3.118.200176)

## Related conjectures

- [8. Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene *VLRB* to the telomere](../../05-genome-rearrangement/008-monoallelic-chromosome-end-in-lampreys/conjecture.md)
- [54. Naidid worms may precisely excise DNA between direct repeats in nerve cells](../../05-genome-rearrangement/054-somatic-dna-excision-in-annelids/conjecture.md)
- [55. Gar cells may switch expression between two CD2-family genes by somatic DNA inversion](../../05-genome-rearrangement/055-an-invertible-exon-in-gars/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Megabase chromosome segments may be ordered differently in haploid and somatic cells of the placozoan *Trichoplax* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/75

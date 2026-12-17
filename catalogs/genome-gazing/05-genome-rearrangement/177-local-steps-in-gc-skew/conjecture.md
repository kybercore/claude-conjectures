---
id: 177
title: "Beyond replication origins, GC skew may mark repeat arrays and alignment breaks in a gut bacterium"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Chromosome biology", "Gut", "Tandem repeats", "Chromosomes", "Mutation", "Microbial genomics", "Genome evolution", "GC skew", "Tandem repeat arrays", "Strand asymmetry", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [221, 301, 12, 320]
version: 1
released_at: "2026-12-17T16:20:45Z"
source: "https://conjectures.claude.com/genome-gazing/177"
---

# 177. Beyond replication origins, GC skew may mark repeat arrays and alignment breaks in a gut bacterium

## Teaser

Skew usually switches where replication starts and ends, but in this gut bacterium it also rises abruptly at about half of the 22-bp repeat arrays.

## Significance if true

GC skew, the excess of guanine over cytosine on one DNA strand, records the direction of replication. In most bacteria, it steps up at the replication origin and down at the terminus. If the conjecture is correct, skew in one gut bacterium would also step up at many local boundaries, including repeat arrays and breaks in gene order. Beyond its known distortions at rearrangements such as inversions, skew would thus also mark local boundaries in how a chromosome is arranged.

## Summary

Human chromosomes contain many abrupt rises in nucleotide skew (TA plus GC), or upward steps, which are thought to mark replication origins [1][2][3]. In bacteria, however, extra steps need not indicate extra origins [4][5], and some have instead been attributed to assembly errors, foreign DNA or inversions [6][7]. Short-read assemblies of the gut bacterium *Spyradenecus* sp045613865 reveal many extra steps, and across four strains, skew steps up at about half of the tandem arrays of a 22-bp repeat. Yet even without an array, skew also steps up at many gene-order breaks, where the genes of related genomes are arranged differently (Fig. 1a). Among long, array-free intergenic regions, 42% of those at a break between strains show an upward step, compared with 23% of those without a break (Fig. 1b). In this species, repeat arrays may therefore be only one kind of boundary, alongside gene-order breaks, at which GC skew steps up.

![GC skew steps up once, at the replication origin, in most bacteria but at many repeat arrays and gene-order breaks in a Spyradenecus bacterium, and bars show that steps are more common at arrays and at breaks than at control regions and that the excess at arrays is seen in three of four strains.](figures/figure.svg)

**Fig. 1.** Repeat arrays and gene-order breaks may mark upward steps in GC skew, (G−C)/(G+C), in *Spyradenecus* sp045613865. (a) In most bacteria, skew steps up once, at the replication origin. In this species, it also steps up at many tandem arrays of a 22-bp repeat and at many breaks, where related strains differ in gene order (genes A, B, and X). Profiles are idealized, and dashed lines mark proposed local chromosome boundaries. (b) Across four strains, skew steps up in 48% of long intergenic regions (at least 300 bp) with only an array, 42% with only a break, and 23% with neither (control). (c) Steps above 0.3 occur at 51%, 47%, 52%, and 40% of arrays in strains 1–4, respectively, compared with 25–33% (upper value shown), 21%, 21%, and 39% of control regions (similar intergenic regions without an array).

## Outcome

_None._

## Evidence

### E1. A draft genome of *Spyradenecus* sp045613865 shows that GC skew steps up at about half of the 22-bp repeat arrays, mostly the longer ones.

GC skew was measured at fourfold-degenerate codon positions in the 8 kb before and after each array, and the change was taken as the step. Because a step could simply reflect the base composition of the repeat or the orientation of nearby genes, the arrays were masked and skew was corrected for the strand of each gene. Even so, skew stepped up by more than 0.3 at 51% of 45 array sites (Fig. 2a). In control regions (similar intergenic regions without an array), such steps were less common (25–33%), and the mean step was up to about half that at arrays. A second analysis, which used only genes that match a known protein family rather than all predicted genes, gave a mean step of +0.345 at 41 array sites (circular-shift test, *P* = 0.0005), whereas its control regions showed little step. Longer arrays (four or more repeat units) had a larger mean step (+0.47) than shorter ones (about +0.17; Fig. 2b). The step did not depend on the strand correction, as uncorrected data showed the step in both plus-strand and minus-strand genes. Even outside predicted genes, a smaller step was present. These results argue against both repeat composition and gene orientation as causes of the step.

![A drawing defines the step as the change in GC skew from the 8 kb before a masked array to the 8 kb after it, bars show that GC skew steps up by more than 0.3 at 51% of 45 repeat arrays against 25–33% of control regions, and columns show that the mean GC skew step is +0.47 at 24 longer arrays, about +0.17 at 17 shorter arrays and −0.089 in 267 control regions.](figures/ev-step-chart.svg)

**Fig. 2.** GC skew, (G−C)/(G+C), steps up at about half of the 22-bp repeat arrays in *Spyradenecus* sp045613865. (a) The step is the change in skew at fourfold-degenerate codon positions across a masked array. When all predicted genes are used, steps exceed 0.3 at 51% of array sites and 25–33% of controls (similar intergenic regions without an array). (b) When only genes from known protein families are used, the mean step is +0.47 at longer arrays, about +0.17 at shorter arrays, and −0.089 at controls at least 8 kb from any array. In both panels, n counts sites.

**Limitations.** The step could reflect a larger strand-biased element or the edge of rearranged or foreign DNA rather than the array itself. An exploratory analysis found skew just as strong beside repeat-free contig ends as beside arrays.

- **Data:** Focal draft genome (D1); Pfam-A (D4)
- **Inputs:** The draft genome of *Spyradenecus* sp045613865 (GCA_045613865.1, BioProject PRJNA1030165) was assembled from short metagenomic reads and comprises 1.91 Mb in 34 contigs. Of its 52 array sites, 41 were measurable using genes with a Pfam-A match, and these were compared with 267 distant control regions.
- **Method:** Custom programs identified arrays as two or more TCAAA-N9-TTTGA units starting 21–23 bp apart, with one mismatch allowed. Units within 1.5 kb were merged into one site, and arrays were masked together with 1 kb on each side. Skew was calculated on the top strand as (G−C)/(G+C). The 41-site test, which used 2,000 circular shifts, was specified in advance, but after this genome’s steps and arrays were known. The 45-site analysis (all predicted genes), the matching for length and GC content, and the splits by gene strand and array length were exploratory.
- **Outputs:** The step at each site, the share of steps above 0.3, and the mean step for each class of site.

### E2. Metagenomic reads support the assembly across most tested arrays, and their depth is consistent with one main replication origin.

Because misassembled repeats can distort skew [8], the arrays in the *Spyradenecus* sp045613865 draft genome were checked against short reads from eight public gut metagenome runs. Single sequenced fragments spanned 39 of 43 arrays of up to 114 bp, indicating that the two flanks of these arrays are adjacent in the sampled DNA. The mean GC skew step was still +0.27 ± 0.11 (*P* = 0.02) when only the 17 most cleanly supported sites were used. It was also of similar size at sites spanned by other assemblies or by long reads from another strain, in a run filed under another species (SRR28537247). These results argue against misassembly as the source of the step. Another possible source, extra replication origins, was assessed from read depth, because DNA near an origin is overrepresented in growing cells. The same contigs tended to have high depth in independent gut samples (rank correlation 0.76), and the top four included the contig carrying *dnaA*, a gene that typically lies near the origin. This pattern is consistent with one main origin.

**Limitations.** Read depth is indirect evidence and could miss weak replication origins. Misassembly, strain mixture or rearrangement remains possible because short reads joined flanks from different sites at 15 of 43 arrays, versus 1 of 41 controls.

- **Data:** Gut metagenome runs (D3); Focal draft genome (D1)
- **Inputs:** Eight gut metagenome runs (SRR38997362, SRR38997358, SRR38997345, SRR38997371, SRR39704110, SRR41238718, SRR39703890, and SRR32475834) were examined at 43 array sites and 41 nonoverlapping control sites in the draft genome (GCA_045613865.1). All eight were among the runs used for read depth, and five supplied the other assemblies. The long reads came from another strain.
- **Method:** A custom program searched each sequenced fragment for short flanking sequences and recorded whether it joined the two flanks of one site or the flanks of different sites. The mean step was then recalculated at the supported sites. Contig depths were compared between samples by rank correlation.
- **Outputs:** Counts of assembled and alternative junctions at each site, mean steps at supported sites, and the depth rank of the *dnaA* contig.

### E3. Draft genomes show an excess of steps at arrays in two of three other strains, but not in two related species whose arrays differ.

To test whether the GC skew step recurs, it was measured in three more strains of *Spyradenecus* sp045613865. In two of them, the step exceeded 0.3 at about half of the array sites (47% and 52%), compared with 21% of control regions (similar intergenic regions without an array). In the third strain, which has the most complete of the three assemblies, such steps were about as common in control regions (39%) as at arrays (40%; Figs. 1c, 3a). In two other species of the genus, the mean step at arrays was expected to exceed that in control regions by at least 0.25, but the means were nearly the same (Fig. 3b). However, the arrays of these species have a different sequence at the center of the repeat, and most are short, with only two or three units. Whether array length explains the missing step is unclear, because short arrays showed little step in the original sp045613865 genome but a mean step of +0.27 to +0.32 overall in the three other strains. In a further species, the step did not clearly exceed control values even at the few longer arrays. The step at arrays has thus not been clearly shown outside sp045613865.

![Columns show GC skew steps above 0.3 at 47% and 52% of arrays against 21% of control regions in two strains and at 40% against 39% in a third, while the mean step at arrays clearly exceeds its control in the original strain but falls far short of the expected margin of 0.25 in two related species, whose mostly short arrays have a different repeat center.](figures/ev-congeners-chart.svg)

**Fig. 3.** GC skew steps (abrupt rises) are compared between repeat arrays and controls (array-free intergenic regions). (a) In *Spyradenecus* sp045613865 strains 2, 3, and 4, steps exceed 0.3 at 47%, 52%, and 40% of arrays, compared with 21%, 21%, and 39% of controls. Strain 4 has the most complete assembly of the three. (b) The mean step at arrays exceeds the control mean by 0.433 in the original strain, but by only 0.057 and 0.01 in related species 1 and 2, whose mostly short arrays differ in central repeat sequence. Dashed outlines mark the minimum expected excess of 0.25.

**Limitations.** Sharp skew rises could be a genus feature unrelated to arrays, because array-free *Spyradenecus* genomes also show them. The primary test strain’s step at longer arrays exceeded that in control regions by a nonsignificant 0.06.

- **Data:** Genus genomes (D2); GTDB metadata (D5)
- **Inputs:** Fifty-one genomes of the same family (GTDB release 232) were searched for arrays, and genes were predicted in 12 of them (GCA_045613865.1, GCA_045634445.1, GCA_030535915.1, GCA_017558005.1, GCA_017554785.1, GCA_045605345.1, GCA_036651955.1, GCA_045119515.1, GCA_937892925.1, GCA_944389945.1, GCA_944389585.1, and GCA_949282555.1). Steps were also measured in the array-bearing contigs (1.57, 1.15, and 0.72 Mb) of three more strain assemblies of sp045613865 (SRR38997321, SRR38997362, and SRR39704110).
- **Method:** The two related species with at least ten measurable array sites (GCA_045634445.1 and GCA_030535915.1) were analyzed like the original genome. Their repeats were searched for the commonest central sequence of sp045613865 (CCCTATTGA) and its variants. In shared DNA, defined as sites whose flanks align to another strain, a rank test compared longer arrays with control regions of at least 300 bp. The test of the three strains (with failure defined as a difference below 0.10 in the primary strain) and the comparisons of steps and gene order between species were specified in advance. The sequence comparison and the analysis of genomes without arrays were exploratory. The comparison within shared DNA was exploratory.
- **Outputs:** The mean step and the share of upward steps at arrays and in control regions, and the number of array sites with conserved gene order.

### E4. Genome-wide skew profiles show that upward steps are enriched near arrays but are also common at gene-order breaks without an array.

The original *Spyradenecus* sp045613865 genome contained 42 large upward steps in GC skew (0.5 or more). Of these, 19 lay within 3 kb of an array, three times the number expected by chance, whereas large downward steps were scarce near arrays (Fig. 4a). Although inversions are common in bacteria [9][10], this scarcity of downward steps argues against inversions between arrays, which would leave steps in both directions: simulated inversions placed 21 large downward steps near arrays, whereas only 3 of the 53 observed lay there. Upward steps were not confined to arrays, however, as further analyses also found them near other dispersed repeats, beside DNA that varies between strains (in three of four strains) and at breaks in gene order between related genomes. In a separate analysis, these breaks were compared with arrays across long intergenic regions (at least 300 bp) in all four strains. At breaks between strains, skew stepped up nearly as often without an array (42% of 36 regions) as with one (48% of 50; Fig. 4b). Away from breaks, steps were less common without an array (23% of 39) but not with one (48% of 29). Counts that also include breaks against a sister species are given in the Method. Array-free breaks also resembled longer arrays (four or more repeat units) in that skew around both appeared to fade within about 10 kb. Arrays may therefore be only one kind of boundary at which skew steps up.

![Two column charts, with a small drawing under each column, show that large upward GC skew steps lie within 3 kb of a repeat array three times as often as expected by chance (19 of 42) and downward steps 0.36 times (3 of 53), and that skew steps up in 42% of 36 array-free regions at gene-order breaks, against 23% of 39 without a break and 48% of regions with an array.](figures/ev-jumps-chart.svg)

**Fig. 4.** In *Spyradenecus* sp045613865, abrupt rises in GC skew (upward steps) are enriched near 22-bp repeat arrays but are also common at array-free breaks, where strains differ in gene order. (a) Within 3 kb of arrays in one genome, large upward and downward steps (0.5 or more) occur at 3.0 and 0.36 times the chance expectation, respectively. (b) Across four strains, skew steps up in 42% of long intergenic regions (at least 300 bp) with only a break, 23% with neither break nor array (control), 48% with both, and 48% with only an array.

**Limitations.** The skew steps near arrays could reflect gene-order breaks instead, because most arrays lie at breaks. The mean step at arrays was only slightly higher than at array-free breaks, a difference statistically indistinguishable from zero.

- **Data:** Focal draft genome (D1)
- **Inputs:** The original genome (GCA_045613865.1) provided 52 array sites and 24 intervals of at least 10 kb between neighboring arrays on the same contig. The fade around longer arrays and the steps at gene-order breaks were measured in four short-read strain assemblies.
- **Method:** Local extremes of the step, at least 5 kb apart, were identified without blinding in 8-kb and 5-kb windows. Their proximity to arrays was compared with that in circular shifts and simulated profiles. DNA alignments were compared between strains (a break is an aligned block that ends near the site while the other contig runs on, which includes replaced DNA), and sites in different strains were treated as one where both flanks aligned. Comparison with a sister species (SRR14039999, filed as RNA-Seq) as well gave steps at 53% of 59 arrays and 43% of 46 array-free regions at breaks (35% of 20 and 17% of 30 elsewhere). Of these 46, 20 have a 22-bp unit within 1 kb, and the 17 without a unit or tandem repeat stepped up at 59%. Between arrays, slopes were fitted for each gene strand, and a linear decline was compared with a single drop. The tests of enrichment, slope and shape were specified in advance, whereas the fade profiles and the comparison with dispersed repeats were exploratory.
- **Outputs:** The enrichment of steps at each cutoff, the share of regions with an upward step at and away from breaks, mean skew by distance from arrays, and slopes between arrays.

## Validation

_None._

## Follow-ups

*If GC skew steps up at repeat arrays and gene-order breaks in a Spyradenecus bacterium…*

### Q1. Does error-prone DNA repair build the skew steps by repeatedly copying outward from the same sites?

Base composition may record where a chromosome is repaired, as well as where replication begins. Skew normally steps up where copying runs outward from an origin, and *Escherichia coli* experiments link skew to strand-biased cytosine deamination [11]. Repair also copies DNA, and in mutagen-treated yeast, replication from broken ends can leave strand-biased mutation clusters, often with rearrangements [12]. Finding short, outward repair tracts in *Spyradenecus* could explain why skew often rises at gene-order breaks yet appears to fade within about 10 kb.

### Q2. Do the skew steps divide the chromosome into long-lived modules that are repeatedly flipped and reshuffled?

A single genome sequence might forecast where a chromosome will rearrange. *Yersinia* inversion endpoints are enriched near the replication origin [13], where skew normally steps up, and the many *Spyradenecus* steps may be similar hotspots. Where each strand runs from G-rich to C-rich between existing upward steps, flipping whole segments could preserve skew, like the origin-centered inversions common in many bacteria [9]. Finding such flips might show that inversions between arrays, though unlikely to have created the steps, reuse them as breakpoints.

## Data sources

### D1. Focal draft genome

Short-read metagenome-assembled genome of *Spyradenecus* sp045613865, 1.91 Mb in 34 contigs

- [GCA_045613865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045613865.1/)
- [PRJNA1030165](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1030165)

### D2. Genus genomes

Other draft genomes of the genus from GTDB release 232, for arrays, steps, and gene order

- [GCA_045634445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045634445.1/)
- [GCA_030535915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030535915.1/)
- [GCA_017554785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017554785.1/)
- [GCA_017558005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017558005.1/)
- [GCA_045605345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045605345.1/)
- [GCA_036651955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036651955.1/)
- [GCA_045119515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045119515.1/)
- [GCA_937892925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937892925.1/)
- [GCA_944389945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944389945.1/)
- [GCA_944389585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944389585.1/)
- [GCA_949282555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949282555.1/)

### D3. Gut metagenome runs

Public gut metagenome reads for flanks, depth, and assemblies

- [SRR38997321](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997321)
- [SRR38997362](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997362)
- [SRR38997358](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997358)
- [SRR38997345](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997345)
- [SRR38997371](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38997371)
- [SRR39704110](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39704110)
- [SRR41238718](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41238718)
- [SRR39703890](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39703890)
- [SRR32475834](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32475834)

### D4. Pfam-A

Protein family profiles used to call genes

### D5. GTDB metadata

Genome Taxonomy Database release 232 names, sizes, and GC content

## References

1. Petryk et al. 2016, Nature Communications. “Replication landscape of the human genome.” Okazaki-fragment sequencing in two human cell lines confirmed N-shaped fork-directionality gradients matching earlier skew N-domains; upward skew jumps had been detected at 1,546 sites. [Link](https://doi.org/10.1038/ncomms10208)
2. Baker et al. 2012, PLoS Computational Biology. “Replication Fork Polarity Gradients Revealed by Megabase-Sized U-Shaped Replication Timing Domains in Human Cell Lines.” Described 663 human skew N-domains (mean 1.19 Mb) with abrupt upward skew jumps bordering linear skew declines, interpreted as gradients of replication fork polarity. [Link](https://doi.org/10.1371/journal.pcbi.1002443)
3. Huvet et al. 2007, Genome Research. “Human gene organization driven by the coordination of replication and transcription.” Multiscale skew analysis found N-shaped skew domains bordered by putative replication origins across over one-quarter of the human genome, with origin-proximal genes co-oriented with replication. [Link](https://doi.org/10.1101/gr.6533407)
4. Xia 2012, Current Genomics. “DNA Replication and Strand Asymmetry in Prokaryotic and Mitochondrial Genomes.” The review cautioned against inferring multiple origins only from multiple polarity changes in skew plots, which can result from factors such as horizontal gene transfer. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3269012/)
5. Gao 2015, Frontiers in Microbiology. “Bacteria may have multiple replication origins.” Because genome rearrangements and other phenomena also influence strand asymmetry, local minima in skew diagrams do not always mark functional replication origins. [Link](https://doi.org/10.3389/fmicb.2015.00324)
6. Hubert 2022, Scientific Data. “SkewDB, a comprehensive database of GC and 10 other skews for over 30,000 chromosomes and plasmids.” A database of cumulative skews for over 30,000 replicons modeled two replichores, linked multi-peak skews to possible multiple origins, inversions, or assembly errors, and tied Firmicute skew to gene-strand bias. [Link](https://doi.org/10.1038/s41597-022-01179-8)
7. Grigoriev 1998, Nucleic Acids Research. “Analyzing genomes with cumulative skew diagrams.” Cumulative skew plots turned at known bacterial origins and termini, and local extremes were attributed to inversions, translocations, or integrated foreign DNA. [Link](https://doi.org/10.1093/nar/26.10.2286)
8. Chen et al. 2020, Genome Research. “Accurate and complete genomes from metagenomes.” Abnormal skew marked possible misassemblies at repeats in published genomes, and the skew turn at bacterial origins typically contains a small repeat array. [Link](https://doi.org/10.1101/gr.258640.119)
9. Repar & Warnecke 2017, Molecular Biology and Evolution. “Non-Random Inversion Landscapes in Prokaryotic Genomes Are Shaped by Heterogeneous Selection Pressures.” Using origins predicted from DnaA boxes and sign-changing nucleotide skews across 1,749 prokaryotic genomes, symmetric ori–ter inversion bias varied by clade, apparently shaped by selection. [Link](https://doi.org/10.1093/molbev/msx127)
10. Eisen et al. 2000, Genome Biology. “Evidence for symmetric chromosomal inversions around the replication origin in bacteria.” Comparing genomes of closely related bacterial pairs revealed X-shaped alignments symmetric about the replication origin, attributed to frequent large inversions spanning the origin. [Link](https://doi.org/10.1186/gb-2000-1-6-research0011)
11. Bhagwat et al. 2016, Proceedings of the National Academy of Sciences. “Strand-biased cytosine deamination at the replication fork causes cytosine to thymine mutations in Escherichia coli.” In *Escherichia coli* expressing a single-strand-specific deaminase, more cytosines mutated to thymine in the lagging-strand template than in the leading-strand template, offering an explanation for GC skew. [Link](https://doi.org/10.1073/pnas.1522325113)
12. Sakofsky et al. 2014, Cell Reports. “Break-Induced Replication Is a Source of Mutation Clusters Underlying Kataegis.” In yeast exposed to alkylating damage, break-induced replication formed strand-biased mutation clusters, mainly along the track of DNA synthesis and frequently associated with further breakage and rearrangements. [Link](https://doi.org/10.1016/j.celrep.2014.04.053)
13. Darling et al. 2008, PLoS Genetics. “Dynamics of Genome Rearrangement in Bacterial Populations.” Among eight *Yersinia* genomes, analysis of breakpoint reuse found that inversions with endpoints near the replication origin were nearly three times more frequent. [Link](https://doi.org/10.1371/journal.pgen.1000128)

## Related conjectures

- [221. Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages](../../01-genetic-codes/221-a-nearly-guanine-free-dna-strand/conjecture.md)
- [301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes](../../02-gene-editors/301-candidate-repeat-binding-proteins-in-bacteria/conjecture.md)
- [12. A gut phage recombinase may shuffle nonidentical repeats within a gene](../../05-genome-rearrangement/012-shuffling-within-a-phage-gene/conjecture.md)
- [320. A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements](../../02-gene-editors/320-guide-rnas-as-possible-primers/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Beyond replication origins, GC skew may mark repeat arrays and alignment breaks in a gut bacterium (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/177

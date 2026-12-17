---
id: 232
title: "Genomic imprinting may silence the maternal allele of dozens of genes in adult peanut leaves"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Plants", "DNA modification", "Gene regulation", "Land plants", "Modified bases", "Plant epigenetics", "Plant genetics", "genomic imprinting", "DNA methylation", "allele-specific expression", "Peanut (Arachis hypogaea), its wild diploid parent species, and Stylosanthes", "Plants and algae", "Genes and RNA", "RNA reads", "DNA reads", "Genomes"]
related: [8, 152, 305, 104]
version: 3
released_at: "2026-12-17T16:21:16Z"
source: "https://conjectures.claude.com/genome-gazing/232"
---

# 232. Genomic imprinting may silence the maternal allele of dozens of genes in adult peanut leaves

## Teaser

About 180 peanut genes are methylated on roughly half their DNA molecules, and dozens of them are paternally expressed in leaves of one wild-species hybrid.

## Significance if true

Genomic imprinting silences one allele of a gene according to its parent of origin. Mammals maintain many imprints in adult tissues. Parent-of-origin effects beyond the seed have been reported in several plants and for one gene in peanut roots, but flowering plants are generally thought to confine imprinting to the seed. If the conjecture is correct, peanut leaves would instead keep the maternal allele of dozens of genes silent, so the direction of a cross would decide which alleles the offspring expresses. Maternal and paternal genomes would then not be interchangeable, even in an adult plant.

## Summary

Parent-of-origin effects beyond the seed have been reported in several plants [1][2][3], with conflicting results in maize [4][5]. In peanut, imprinting has been suggested for a seed isozyme [6] and, after parental effects on nodulation were seen in reciprocal crosses [7], reported for one nodulation gene in roots [8]. However, the extent of imprinting in peanut leaves is unknown. Public leaf and root methylomes now show that about 180 peanut genes are methylated on roughly half their DNA molecules. Such half-methylation is expected if only one allele is methylated, and genomic reads from four sibling backcross plants suggest that this allele is maternal (Fig. 1a). In leaf RNA-seq from one hybrid of peanut’s wild progenitors, the maternal allele was nearly silent at 64 of 98 testable half-methylated genes, compared with 2% of other genes (Fig. 1b). This pattern recurred in leaves of two cultivated peanut plants, both apparent outcrosses whose mothers were inferred from sample labels. Dozens of peanut genes may thus remain imprinted in adult leaves, with the maternal allele methylated and silent (Fig. 1a).

![A typical plant expresses both alleles in its leaves and usually imprints genes only in seeds, whereas peanut may keep the maternal allele of dozens of genes methylated and nearly silent in adult leaves, above bars showing nearly silent maternal alleles at most tested half-methylated genes but few control genes, and 95% maternal against 6% paternal estimated methylation.](figures/figure.svg)

**Fig. 1.** Imprinting, which silences one parent’s allele, usually occurs only in seeds but may persist in adult peanut leaves. (a) Typical leaves express both alleles, whereas methylation may silence maternal alleles at dozens of half-methylated peanut genes (methylated on roughly half their DNA molecules). Dashes mark proposals. (b) In one hybrid of peanut’s wild progenitors, maternal alleles were nearly silent (under 10% of leaf RNA-seq reads) at 64 of 98 half-methylated genes, compared with 2% of other genes (controls), although an analysis ignoring methylation fell short of its predicted paternal excess. In two cultivated plants with inferred mothers, maternal alleles were nearly silent in 20 of 23 tests (one half-methylated gene in one plant), compared with 3 of 85 control tests. (c) In four sibling backcross plants, estimated methylation at half-methylated regions was 95% on maternal and 6% on paternal alleles, compared with 100% and 91% at methylated controls. Without reciprocal crosses, silencing and methylation could follow strain rather than parent.

## Outcome

_None._

## Evidence

### E1. Leaf and root methylomes reveal about 180 half-methylated peanut genes, and genomic reads from four sibling backcross plants suggest that the methylated allele is maternal.

In public methylomes, about 180 peanut genes had similar numbers of methylated and unmethylated DNA molecules near their start sites, the pattern expected if only one parental allele is methylated. Because peanut is an allotetraploid, cross-mapping of reads between its two subgenomes could mimic this half-methylation. However, the same pattern occurred in the diploid progenitors of these subgenomes, *Arachis ipaensis* and *A. duranensis*, which argues against this artifact. In *A. ipaensis*, for example, 88 of 134 counterparts of the half-methylated peanut genes were themselves half-methylated, compared with 9 of 896 other genes (Fig. 2a). Half-methylation alone does not reveal which allele is methylated, so the two alleles were compared in published genomic reads from four backcross plants of mixed wild and cultivated ancestry [9]. Methylation was estimated from DNA fragmentation patterns, based on a finding in human sequencing libraries that methylated CpGs break more often than unmethylated ones [10]. Across 641 half-methylated regions, estimated methylation was 95% on the maternal allele but only 6% on the paternal allele (Figs. 1c, 2b). This maternal excess, estimated independently of the two means, was 0.87 ± 0.05 in methylated fraction and appeared in every plant and on all 20 chromosomes. In a second count, the excess was 0.89 ± 0.10 and appeared on 18 of 20 chromosomes. By contrast, the two alleles differed little at control regions, whether these were methylated or unmethylated. In these plants, the methylated molecules thus appear to come from the mother.

![Under a drawing of methylated and unmethylated DNA molecules at the start of a peanut gene, bars show half-methylation at 88 of 134 counterparts against 9 of 896 other genes in diploid Arachis ipaensis, and paired columns show estimated methylation in four sibling backcross plants of 95% on the maternal and 6% on the paternal allele at 641 half-methylated regions, against 100% and 91% at 822 methylated control regions.](figures/ev-methylation-chart.svg)

**Fig. 2.** About 180 peanut genes are half-methylated, with similar numbers of methylated (filled circles) and unmethylated (open circles) DNA molecules. (a) In the diploid progenitor *Arachis ipaensis*, 88 of 134 counterparts of these genes are half-methylated, compared with 9 of 896 other genes (control), arguing against read cross-mapping between peanut’s subgenomes. (b) In four sibling backcross plants, methylation estimated from DNA fragmentation is 95% on maternal and 6% on paternal alleles at half-methylated regions, compared with 100% and 91% at control regions methylated in leaves. The methylated allele thus appears maternal, although methylation could follow strain rather than parent.

**Limitations.** Methylation could follow strain rather than parent, because the cultivated allele was maternal in all four siblings. Methylation has not been shown to cause silencing, and one reportedly imprinted gene had high pollen methylation, not significantly different from ovary levels [8].

- **Data:** Peanut methylomes (D3); Backcross reads (D5); Reference genomes (D7)
- **Inputs:** Peanut methylomes from leaf (SRR30427861) and root (SRR30427856), with SRR17012172 and SRR17325816 (seed) as replication checks. Methylomes of *A. ipaensis* (SRR17325808, SRR17325809, SRR2128066) and, from one study, *A. duranensis* (SRR2128064, SRR2128065). Genomic reads (SRP572614) of first-generation backcross plants 33, 39, 47 and 62, from cultivar IAC OL4 pollinated by an F1 [9]. Leaf methylome SRR30427857, used to classify regions in these plants. Reference genomes GCF_003086295.3, GCA_054824555.1 and GCA_040739545.1.
- **Method:** A peanut gene was counted, once per homeolog pair, if a half-methylated domain of at least 15 CG sites reached positions 0 to +300 from its start site. Progenitor reads were aligned with HISAT2 and scored by a separate rule, which required at least 85% of fragments to be almost fully methylated or unmethylated, with 30–70% methylated. Methylated fragments also needed CHG methylation and, by a post hoc criterion, had to be interspersed with unmethylated ones. For the backcross plants, a custom program weighted each CG or CWG by its offset from the read start. This estimator was specified after an earlier version of the test had missed its thresholds and been amended twice, and its result recurred in held-out reads from the same plants. One selfed-plant library with incorrect control estimates was excluded post hoc.
- **Outputs:** Half-methylation status of each gene start in each species. Estimated methylation of each parental allele in the backcross plants, by region class, chromosome and plant.

### E2. Leaf RNA-seq shows that most testable half-methylated genes are paternally expressed in one wild-species hybrid, and their silent alleles regain expression in tetraploids from the same parents.

To test whether the maternal allele is silent, public RNA-seq reads were traced to each parent in a diploid hybrid of peanut’s progenitors, *A. ipaensis* (the mother) and *A. duranensis* (the father). The maternal allele was nearly silent (under 10% of reads) at 64 of 98 testable half-methylated genes, whereas only 2% of other genes showed such paternal expression (Fig. 3a). Almost exclusively maternal expression was about as common as paternal expression among the other genes (317 compared with 295 genes) but occurred at only 1 of the 98 half-methylated genes. The two progenitors themselves expressed these half-methylated genes at similar levels, which argues against permanent silencing of the *A. ipaensis* alleles. If these alleles are instead imprinted, they should regain expression in tetraploids made by genome doubling and selfing, because these plants inherit them paternally as well as maternally. Indeed, 63 of the 64 silent alleles were expressed in the first tetraploid generation, each supplying at least 20% of its gene’s reads. Such alleles were also expressed in the ninth generation of a separately made tetraploid, at a median of 54% of reads (Fig. 3b). At other genes, by contrast, *A. ipaensis* alleles that were nearly silent in the hybrid typically remained so (median 3.2% of reads). In other synthetic tetraploids, half-methylated genes silenced in the hybrid were silent or active together on all eight testable single-copy segments (0.4 expected from other genes), although the transmitting parent was unknown. Overall, the silencing of half-methylated genes appears to be reversible, as expected of an imprint.

![Under a drawing in which 63 of 64 nearly silent maternal alleles are expressed again in the first tetraploid generation, columns show that 64 of 98 half-methylated genes are paternally expressed and one maternally in one Arachis hybrid, against 2% of other genes in each direction, and that alleles nearly silent in the hybrid supply a median 54% of reads in a ninth-generation tetraploid at half-methylated genes, against 3.2% at other genes.](figures/ev-hybrid-chart.svg)

**Fig. 3.** Silencing of half-methylated genes (methylated on roughly half their DNA molecules) appears reversible. (a) In one *Arachis* hybrid, without a reciprocal cross, expression was paternal (over 90% of leaf RNA-seq reads) at 64 of 98 half-methylated genes and maternal at 1, compared with 295 and 317 of 15,480 other genes. (b) Tetraploids inherit *A. ipaensis* alleles maternally (♀) and paternally (♂). Alleles nearly silent in the hybrid (under 10%, band) supplied a median 54% of reads at half-methylated genes in a separately made ninth-generation tetraploid, compared with 3.2% for similarly silent alleles of other genes.

**Limitations.** Expression in one hybrid without a reciprocal cross could follow species rather than parent. Genes monoallelic in the hybrid but biallelic in tetraploids, counted regardless of methylation, showed a paternal excess below twofold, not the predicted fivefold.

- **Data:** Diploid hybrid RNA (D1); Synthetic tetraploid RNA (D4); Reference genomes (D7)
- **Inputs:** Public RNA-seq (SRP102938) from the F1 hybrid (SRR5409263–SRR5409265), the first (SRR5409260–SRR5409262) and ninth (SRR5409257–SRR5409259) tetraploid generations and both progenitors (SRR5409266–SRR5409271), with DNA reads (SRR5409225–SRR5409229). Additional RNA-seq from nine synthetic tetraploid lines (SRP754154, SRP318344). The 181 half-methylated homeolog pairs. Reference genomes GCF_003086295.3, GCF_000817695.3 and GCF_000816755.2.
- **Method:** Reads from each allele were counted with a custom k-mer program at sites from minimap2 alignments of the progenitors’ transcripts, and a gene was testable if it had at least 20 fragments in both the hybrid and the first tetraploid generation and three informative sites. Plastid genotypes identified the mother, hybrid DNA confirmed that the silent alleles were present, and high *ZAT10* and *LOX3* expression indicated stress. Biallelic genes had 25–75% *A. ipaensis* reads. The relative expression of paternal alleles was measured at silenced genes half-methylated in both progenitors and, more broadly, at all silenced half-methylated genes. The gene set, the test that ignored methylation and a parallel count of paternal expression (70 of 105 half-methylated genes) were specified in advance. The half-methylated share of the paternal genes was specified in advance (at least 40%); using the 49 against 0 split to override the rejection was decided after the results were seen. The 1% read cutoff was exploratory.
- **Outputs:** Share of *A. ipaensis* reads at each gene in the hybrid and in each tetraploid generation. Expression ratio between the progenitors for each gene.

### E3. Leaf RNA-seq extends the paternal expression of half-methylated genes to cultivated peanut, in two plants that appear to come from accidental crosses.

Two public leaf samples, one labeled as the cultivar Tifrunner and one as the breeding line YH, appeared to be outcrosses, with about half their RNA-seq reads coming from alleles foreign to the labeled variety. These foreign alleles allowed 21 half-methylated genes to be scored in one or both plants, giving 23 tests. With the labeled variety taken as the mother, expression was almost exclusively paternal in 20 tests and almost exclusively maternal in only 1 (*P* = 2 × 10⁻⁵). This paternal bias was evident in both Tifrunner (13 of 13 tests) and YH (7 of 10; Fig. 4a). By contrast, the bias was absent from control genes, which gave 3 paternal and 5 maternal results in 85 tests. To separate the effect of the parent from that of the allele, the two plants were then compared at SNPs where the same allele was maternal in one and paternal in the other. All eight half-methylated genes with such SNPs were paternally biased in both plants, compared with 3 of 18 control genes (Fig. 4b). Expression in these two plants therefore appears to follow the parent rather than the allele.

![Two-sided bars under a drawing of the apparent peanut cross show paternal expression of half-methylated genes in 13 of 13 Tifrunner and 7 of 10 YH tests (1 maternal), against 3 of 85 control tests (5 maternal), and bars under a drawing of swapped SNP alleles show paternal bias in both plants at 8 of 8 half-methylated genes, against 3 of 18 control genes.](figures/ev-outcrosses-chart.svg)

**Fig. 4.** Half-methylated genes, methylated on roughly half their DNA molecules, show mostly paternal expression in leaves of two apparent peanut outcrosses, with Tifrunner and YH as presumed mothers. Control genes lack half-methylation. (a) RNA was over 90% paternal in 13 of 13 Tifrunner, 7 of 10 YH, and 3 of 85 control tests (one gene in one plant), and over 90% maternal in 0, 1 and 5, respectively. (b) At SNPs where one plant’s maternal allele is the other’s paternal allele, all eight half-methylated genes were paternally biased in both plants, compared with 3 of 18 control genes.

**Limitations.** Silencing could follow strain rather than parent, with both crosses appearing paternal by chance. The paternal direction assumes the labeled varieties were the mothers, but plastid checks were uninformative for Tifrunner and conflicting for YH.

- **Data:** Crop outcross RNA (D2); Reference genomes (D7)
- **Inputs:** RNA-seq of Tifrunner leaf and shoot tip (SRR31669366 and SRR31669367, SRP550608), YH leaf (SRR24825380, SRP441057) and roots of Tifrunner (SRR10723857) and Fenghua 1 (SRR9701351). Four plant mixtures as controls (SRR35105553, SRR35656260, SRR28497329, SRR28497306). Plastid reference NC_037358.1.
- **Method:** After a screen of 4,349 public RNA-seq runs, reads were counted in 35 of them. In the four candidate crosses, foreign alleles made up 48–52% of reads. A candidate was counted as crossed if half-methylated genes showed excess monoallelic expression from either parent. Maternal alleles were defined from inbred runs of the labeled variety, and all samples were scored on one gene list, defined from the leaf and root methylomes together. Each test required at least 10 fragments and was scored as paternal or maternal if the other allele supplied under 10% of them. The pooled test and its thresholds (at least 40% paternal, with a fivefold excess over maternal) were specified in advance, whereas the SNP comparison was exploratory.
- **Outputs:** Maternal and paternal fragment counts for each gene in each sample, scored as paternal, maternal or biallelic expression. Plastid alleles that distinguish the presumed parents.

### E4. Genomic reads suggest that two species of the sister genus *Stylosanthes* share a few of peanut’s half-methylated sites.

To test whether half-methylation arose recently in peanut and its wild relatives, orthologs of peanut’s half-methylated sites were examined in *Stylosanthes*, where methylation was inferred from sequencing errors in genomic reads. In a reanalysis of *S. angustifolia* data [11], 17 of 327 orthologous sites were half-methylated, compared with only 2 of 650 control sites (Fig. 5a). A second species, *S. guianensis*, showed a similar excess, at 11 of 283 orthologous sites compared with 1 of 179 control sites. Seven of the half-methylated sites were shared by the two species. Because the *S. guianensis* reads came from one heterozygous genotype, they could also show whether the methylated molecules belong to a single allele. At all six testable sites, methylation indeed lay almost entirely on one allele, where it was estimated at 86%, compared with 1% on the other (Fig. 5b). Together, these results suggest that half-methylation extends beyond the peanut genus at a small share of the sites.

![Under a drawing of a half-methylated peanut site, bars show half-methylation at 17 of 327 orthologs of peanut’s half-methylated sites against 2 of 650 control sites in Stylosanthes angustifolia and at 11 of 283 against 1 of 179 in S. guianensis, with seven sites in both species, and columns show an estimated 86% methylation on one allele against 1% on the other at six S. guianensis sites.](figures/ev-stylosanthes-chart.svg)

**Fig. 5.** Two *Stylosanthes* species appear to share a few of peanut’s half-methylated sites, which are methylated on about half their DNA molecules. (a) Half-methylation was inferred from sequencing errors at 5.2% of orthologs of peanut’s sites compared with 0.3% of other sites (control sites) in *S. angustifolia*, and at 3.9% compared with 0.6% in *S. guianensis*. (b) At six half-methylated *S. guianensis* sites with distinguishable alleles, estimated methylation was 86% on one allele and 1% on the other. In the possibly pooled *S. angustifolia* sample, however, both alleles were half-methylated at all four testable sites (not shown).

**Limitations.** Methylation not traced to either parent does not establish imprinting. Both *S. angustifolia* alleles were half-methylated at all four testable sites, which fits imprinting only if the sample pooled inbred plants, as allele frequencies suggest.

- **Data:** Stylosanthes reads (D6)
- **Inputs:** Genomic reads from one *S. angustifolia* sample (PRJNA1140667) [11] and from two *S. guianensis* samples of the same genotype (DRR845777, ONT_CK; DRR845778, ONT_LT).
- **Method:** Custom programs identified orthologs of the half-methylated peanut sites, inferred methylation from sequencing errors and found the sites methylated on about half their DNA molecules. The two *S. guianensis* samples were pooled, and their alleles were separated by heterozygous variants. Six of the half-methylated *S. angustifolia* sites were first found in an exploratory analysis, whereas the scoring rule for the reported counts was specified in advance.
- **Outputs:** Half-methylation status of each site in each species. Estimated methylation of each allele at six heterozygous sites in *S. guianensis*.

## Validation

_None._

## Follow-ups

*If imprinting silences the maternal allele of dozens of genes in adult peanut leaves…*

### Q1. Do small RNAs from the mother’s ovule determine which genes are imprinted in peanut leaves?

Signals from a mother plant’s own tissues might set gene activity in her offspring for life. In *Brassica rapa* ovules, small RNAs made from gene fragments can trigger DNA methylation of related genes [12]. In *Arabidopsis*, small RNAs from anther nurse cells guide methylation in sperm [13], and a similar transfer into the peanut egg could mark only maternal alleles. An answer could show whether a mother’s stray gene fragments create imprints, even in offspring that never inherit those fragments.

### Q2. Does a peanut plant, like a mammal, need a paternal genome to develop normally?

Many plants can grow from an unfertilized egg, an ability that lifelong imprinting might take away. *Arabidopsis* can be raised with either parent’s chromosomes alone [14], but a peanut with only maternal chromosomes could lack an active copy of dozens of genes. Such silencing can matter, since heterozygous peanuts formed no root nodules [8] when the dominant allele of a reportedly imprinted gene was not expressed. Defects in maternal-only but not paternal-only plants could reveal which traits imprinting controls beyond the seed.

## Data sources

### D1. Diploid hybrid RNA

Leaf RNA and DNA reads of an *Arachis ipaensis* × *A. duranensis* hybrid, two tetraploid lines made from the same parents, and those parents

- [SRP102938](https://www.ncbi.nlm.nih.gov/sra/?term=SRP102938)
- [SRR5409263](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409263)
- [SRR5409264](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409264)
- [SRR5409265](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409265)
- [SRR5409260](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409260)
- [SRR5409261](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409261)
- [SRR5409262](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409262)
- [SRR5409257](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409257)
- [SRR5409258](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409258)
- [SRR5409259](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409259)
- [SRR5409266](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409266)
- [SRR5409271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5409271)

### D2. Crop outcross RNA

Public RNA runs of cultivated peanut leaves and roots, including two apparent accidental crosses

- [SRP550608](https://www.ncbi.nlm.nih.gov/sra/?term=SRP550608)
- [SRR31669366](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31669366)
- [SRR31669367](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31669367)
- [SRP441057](https://www.ncbi.nlm.nih.gov/sra/?term=SRP441057)
- [SRR24825380](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24825380)
- [SRP237988](https://www.ncbi.nlm.nih.gov/sra/?term=SRP237988)
- [SRR10723857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10723857)
- [SRP215177](https://www.ncbi.nlm.nih.gov/sra/?term=SRP215177)
- [SRR9701351](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9701351)

### D3. Peanut methylomes

Methylation reads of cultivated peanut, its wild relatives, chickpea, and white lupin

- [SRR30427861](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427861)
- [SRP352331](https://www.ncbi.nlm.nih.gov/sra/?term=SRP352331)
- [SRR17325808](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325808)
- [SRR17325809](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325809)
- [SRP061615](https://www.ncbi.nlm.nih.gov/sra/?term=SRP061615)
- [SRR2128066](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2128066)
- [SRR2128064](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2128064)
- [SRR2128065](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2128065)
- [SRR30427856](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427856)
- [SRR30427857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427857)
- [SRR17012172](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17012172)
- [SRR17325816](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325816)
- [SRR17325815](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325815)
- [SRR17325820](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325820)
- [SRR17325826](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325826)
- [SRR17325831](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17325831)
- [SRR17012171](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17012171)
- [SRR17012176](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17012176)
- [SRR30427853](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30427853)
- [DRP005710](https://www.ncbi.nlm.nih.gov/sra/?term=DRP005710)
- [SRR6011811](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6011811)
- [SRR28215688](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28215688)

### D4. Synthetic tetraploid RNA

RNA of new synthetic *Arachis* tetraploids from two studies

- [SRP754154](https://www.ncbi.nlm.nih.gov/sra/?term=SRP754154)
- [SRP318344](https://www.ncbi.nlm.nih.gov/sra/?term=SRP318344)

### D5. Backcross reads

Genomic reads of backcross and selfed peanut plants

- [SRP572614](https://www.ncbi.nlm.nih.gov/sra/?term=SRP572614)

### D6. Stylosanthes reads

Sequencing reads of *Stylosanthes angustifolia* and *S. guianensis*

- [PRJNA1140667](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1140667)
- [DRR845777](https://www.ncbi.nlm.nih.gov/sra/?term=DRR845777)
- [DRR845778](https://www.ncbi.nlm.nih.gov/sra/?term=DRR845778)

### D7. Reference genomes

Genome assemblies of *Arachis hypogaea*, *A. duranensis*, *A. ipaensis*, and the peanut plastid

- [GCF_003086295.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003086295.3/)
- [GCF_000817695.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000817695.3/)
- [GCF_000816755.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000816755.2/)
- [GCA_054824555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054824555.1/)
- [GCA_040739545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040739545.1/)
- [NC_037358.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_037358.1)

## References

1. Muyle et al. 2018, Nature Plants. “Genomic imprinting mediates dosage compensation in a young plant XY system.” In the young *Silene latifolia* XY system, genomic imprinting raised maternal X expression in both sexes, compensating reduced Y expression in males but overexpressing X in females. [Link](https://doi.org/10.1038/s41477-018-0221-y)
2. Zhang et al. 2025, Frontiers in Plant Science. “Parent-of-origin effects orchestrate transcriptional reprogramming and epigenetic regulation of seedling vigor heterosis in triploid loquat.” Allele-specific expression analysis of leaves from reciprocal triploid loquat hybrids identified five or six candidate paternally expressed genes, fewer than reported in *Arabidopsis* seeds. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12580266/)
3. Ng et al. 2014, The Plant Cell. “A Role for CHH Methylation in the Parent-of-Origin Effect on Altered Circadian Rhythms and Biomass Heterosis in *Arabidopsis* Intraspecific Hybrids.” In reciprocal *Arabidopsis* hybrids, a parent-of-origin effect on circadian rhythms and biomass correlated with *CCA1* expression amplitude, associated with promoter CHH methylation, and lasted throughout development. [Link](https://doi.org/10.1105/tpc.113.115980)
4. Swanson-Wagner et al. 2009, Science. “Paternal Dominance of Trans-eQTL Influences Gene Expression Patterns in Maize Hybrids.” In maize hybrids, 78% of about 4,000 eQTL acted in *trans*, and 86% of these fit gene expression regulated exclusively by the paternally transmitted allele, suggesting widespread imprinting. [Link](https://doi.org/10.1126/science.1178294)
5. He et al. 2013, Genome Biology. “Conservation and divergence of transcriptomic and epigenomic variation in maize hybrids.” In shoots and roots of reciprocal maize hybrids, most genes with biased allelic expression favored the same allele in both cross directions, showing no obvious parent-of-origin effect. [Link](https://doi.org/10.1186/gb-2013-14-6-r57)
6. Grieshammer & Wynne 1990, Peanut Science. “Mendelian and Non-Mendelian Inheritance of Three Isozymes in Peanut (*Arachis hypogaea* L.).” In peanut crosses, PHI and IDH isozymes were single-gene traits, whereas 65 of 71 F1 progeny showed the male parent’s GOT pattern, suggesting paternal inheritance. [Link](https://doi.org/10.3146/i0095-3679-17-2-13)
7. Gallo-Meagher et al. 2001, Journal of Heredity. “Parental Effects in the Inheritance of Nonnodulation in Peanut.” In diallel crosses of nodulating and nonnodulating peanut lines, nodulation was controlled by three loci, and its inheritance depended on which parent contributed which allele. [Link](https://doi.org/10.1093/jhered/92.1.86)
8. Zhao et al. 2023, Frontiers in Plant Science. “Allelic expression of AhNSP2-B07 due to parent of origin affects peanut nodulation.” Peanut *AhNSP2-B07* showed monoallelic root expression in heterozygotes and far lower ovary than pollen expression, implying maternal imprinting, yet ovary–pollen methylation did not differ significantly. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10325728/)
9. Lamon et al. 2026, G3: Genes, Genomes, Genetics. “Double reduction in allotetraploid peanut and the role of chromosomal imbalance in unexpected linkage map artifacts.” Built a linkage map from an *Arachis* MagSten × IAC OL4 BC1 population and sequenced four BC1 progenies, finding AAAB imbalance on chromosome set 4 in two. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13732446/)
10. Uroshlev et al. 2020, Scientific Reports. “A Method for Identification of the Methylation Level of CpG Islands From NGS Data.” Using human whole-genome sequencing reads, the study found methylated CpGs broke about 1.5 times more often than unmethylated ones, enabling fragmentation-based methylation inference and cancer classification. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7248081/)
11. Liu et al. 2025, GigaScience. “A chromosome-scale genome assembly of the pioneer plant *Stylosanthes angustifolia*: insights into genome evolution and drought adaptation.” Generated Nanopore, short-read, Hi-C, and RNA-seq reads for a 645.88 Mb chromosome-scale *Stylosanthes angustifolia* assembly, depositing raw data publicly at NGDC and NCBI (PRJNA1140667). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11758145/)
12. Burgess et al. 2022, The Plant Cell. “Ovule siRNAs methylate protein-coding genes in trans.” In *Brassica rapa* ovules, small RNAs made from gene fragments could trigger methylation of related protein-coding genes at other loci, and this methylation was associated with silencing of some targets. [Link](https://doi.org/10.1093/plcell/koac197)
13. Long et al. 2021, Science. “Nurse cell–derived small RNAs define paternal epigenetic inheritance in Arabidopsis.” In *Arabidopsis*, small RNAs made from transposons in anther nurse cells established methylation at imperfectly matching genes in the male germline, from meiocytes to sperm. [Link](https://doi.org/10.1126/science.abh0556)
14. Ravi and Chan 2010, Nature. “Haploid plants produced by centromere-mediated genome elimination.” In *Arabidopsis thaliana*, chromosomes from a parent with an altered centromere histone were eliminated after crossing, producing maternal or paternal haploids that spontaneously gave rise to fertile diploids. [Link](https://doi.org/10.1038/nature08842)

## Related conjectures

- [8. Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene *VLRB* to the telomere](../../05-genome-rearrangement/008-monoallelic-chromosome-end-in-lampreys/conjecture.md)
- [152. De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations](../../08-animals-and-humans/152-hotspots-of-short-duplications/conjecture.md)
- [305. A retrocopy in paternally cloned ants may derive from maternal mRNA of another species](../../06-mobile-dna/305-retrocopy-in-cloned-ants/conjecture.md)
- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Genomic imprinting may silence the maternal allele of dozens of genes in adult peanut leaves (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/232

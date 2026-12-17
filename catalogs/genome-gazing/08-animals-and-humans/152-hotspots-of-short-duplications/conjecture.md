---
id: 152
title: "De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Humans", "Chromosome biology", "Mutation", "Germline", "Mammals", "Human genetics", "Germline mutation", "de novo mutation", "parent of origin", "indel hot spots", "Humans (Icelandic parent–child trios)", "Human biology", "Genes and RNA", "Genomes"]
related: [300, 304, 305, 281]
version: 4
released_at: "2026-12-17T16:42:06Z"
source: "https://conjectures.claude.com/genome-gazing/152"
---

# 152. De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations

## Teaser

Most new human mutations are paternal, yet of 78 new 3–4-bp duplications in hotspots, 41 were traced to mothers and at most 4 to fathers.

## Significance if true

Most new human mutations come from fathers. In Icelanders, duplications of a few base pairs follow this rule across most of the genome. If the conjecture is correct, such duplications in small hotspots would arise far more often and, when traced to a parent, would be mostly maternal. Because some hotspots lie where oocyte-expressed genes are transcribed toward each other, transcription in oocytes or early embryos could generate duplications there. The arrangement and activity of genes would then influence where some mutations arise.

## Summary

Short insertions and deletions often cluster and have been attributed to polymerase slippage [1] or topoisomerase activity [2][3], whereas some maternal point mutations have been linked to oocyte transcription [4][5]. Genomes in the population database gnomAD now show that rare 3–4-bp duplications cluster in thousands of small hotspots, which are overrepresented where oocyte-expressed genes converge. In a reanalysis of Icelandic family data [6], de novo 3–4-bp duplications were about 17-fold enriched in these hotspots over flanking sequence, even after sites already listed in gnomAD were excluded (Fig. 1a, b). With those sites included, the hotspots contained 78 such duplications. Of these, 41 could be traced to the mother and at most 4 to the father, whereas traced duplications elsewhere were mostly paternal (Fig. 1c). In Icelandic children, the hotspots may thus be prone to de novo 3–4-bp duplications that are mostly maternal when traced, possibly as a signature of transcription in oocytes or early embryos.

![De novo duplications are scattered mostly along paternal DNA but pile up on maternal DNA in a hotspot, possibly through transcription in oocytes or early embryos, and bars show about 17-fold enrichment in hotspots and a paternal share of traced duplications of 70% outside them against at most 9% inside.](figures/figure.svg)

**Fig. 1.** In Icelandic children, de novo 3–4-bp duplications may accumulate in hotspots, regions where rare duplications cluster in the population database gnomAD. (a) Triangles illustrate duplications pooled across children (dense and mostly maternal in hotspots, sparse and mostly paternal in most of the genome), and numerals represent bases. Some hotspots lie where oocyte-expressed genes converge, so transcription in oocytes or early embryos is a proposed cause (dashed). (b) Bars compare de novo rates in hotspots with those in flanks 20–100 kb away, adjusted for sequence context and excluding gnomAD-listed sites (gray line, no enrichment). Duplications are enriched about 17-fold (error bar, 95% confidence interval 11–25), whereas point mutations, the control, are enriched only 1.12-fold. (c) Bars show each parent’s share of de novo duplications traced to a parent, including those listed in gnomAD. Among traced duplications outside hotspots, the control, 244 were paternal and 107 maternal. Of 78 duplications inside hotspots, at most 4 were traced to the father and 41 to the mother, and the rest were untraced.

## Outcome

_None._

## Evidence

### E1. Population genomes in gnomAD show that rare 3–4-bp duplications cluster in small hotspots, some of which lie where oocyte-expressed genes converge.

Rare insertions that duplicate the adjacent 3 or 4 bp were mapped in gnomAD genomes, without family data. These duplications clustered in 2,785 hotspots with a median length of 1.9 kb, whereas shuffling the duplications locally produced at most 5 hotspots by chance. The map was then tested on variants that had been held out for this purpose, namely those carried only by East and South Asian ancestry groups. Among these variants, duplications were 23.8-fold enriched in hotspots over flanking sequence (95% CI 23.1–24.5), compared with 1.03-fold for single-nucleotide variants (SNVs; Fig. 2a). Preliminary counts from a Japanese cohort gave a similar, 22.8-fold enrichment of rare duplications absent from gnomAD. A clue to how some duplications might arise came from convergent gene pairs, whose 3′ ends face each other. Of 2,709 such pairs, 20.6% lay at a hotspot, compared with 0.85% when the map was shifted as a control (Fig. 2b). The proportion of pairs at a hotspot was 47% when both genes ranked in the top third of oocyte expression, but only 0.7% when both ranked in the bottom third (Fig. 2b). Transcription in oocytes could therefore generate some of the duplications, particularly at convergent 3′ ends.

![Two column charts, each under a small hotspot drawing, show that held-out 3–4-bp duplications are enriched 23.8-fold in hotspots over flanks, against 1.03-fold for single-nucleotide variants, and that 20.6% of 2,709 convergent gene pairs lie at a hotspot, against 0.85% on a shifted map, and 47% against 0.7% when both genes rank in the top or bottom third of oocyte expression.](figures/ev-map-chart.svg)

**Fig. 2.** Rare 3–4-bp duplications in gnomAD cluster in hotspots, some of which lie where oocyte-expressed genes converge. (a) Among variants held out of hotspot mapping, duplications are enriched 23.8-fold (95% CI 23.1–24.5) over flanks 20–100 kb away, compared with 1.03-fold for control single-nucleotide variants. (b) Of convergent gene pairs, whose 3′ ends face each other, 20.6% lie at a hotspot, compared with 0.85% for control hotspots shifted 1 Mb. The proportion is 47% when both genes rank in the top third of oocyte expression and 0.7% when both rank in the bottom third, although gene length predicts overlap about as well.

**Limitations.** The link to oocyte transcription is uncertain because gene length predicted hotspot overlap about as well. X-chromosome variants lacked the pattern expected from a maternal origin, although this test was too weak to be decisive.

- **Data:** gnomAD v4.1.1 genomes (D2); Human reference genome (D4)
- **Inputs:** gnomAD v4.1.1 genomes on hg38 (GCA_000001405.15) supplied 713,011 autosomal sites of rare 3–4-bp duplication (allele count 1–5), of which 605,354 were used to draw the map and 107,657 were held out. The control used 56,121,970 held-out SNV sites. Other inputs included rare variants on the odd-numbered chromosomes in the Japanese ToMMo cohort, 86 long-read (HiFi) haplotype assemblies, 2,709 convergent gene pairs, and two oocyte RNA datasets.
- **Method:** A custom program shuffled the sites 20 times within 1-Mb intervals, among positions where the same duplication could occur. Windows of 1 kb with at least five sites and Poisson *P* ≤ 10⁻⁶ under the shuffle were retained as hotspots and merged where they overlapped (6.65 Mb in total). Overlap with 3′ ends was compared with that on maps shifted by 1 Mb. Long-read duplications were counted if they were seen once in the assemblies and were below 0.1% frequency in gnomAD or absent from it. The shuffle and held-out tests were specified in advance, when clustering in gnomAD was already known, and the test of convergent gene pairs was not blind.
- **Outputs:** The analysis gave the number and length of hotspots, hotspots per shuffle, rate ratios with 95% intervals, and the overlap of hotspots with 3′ ends and convergent gene pairs.

### E2. Icelandic family data show that de novo 3–4-bp duplications absent from gnomAD are about 17-fold enriched in the same hotspots.

De novo calls from 9,651 Icelandic children [6] were reanalyzed to test whether newly arisen duplications also concentrate in the hotspots. These calls included 818 sites of 3–4-bp duplication, of which 78 lay in a hotspot. Counting all 78 would be partly circular, however, because 40 of them were already listed in gnomAD, from which the hotspots were mapped. Enrichment was therefore measured among duplications absent from gnomAD. After adjustment for sequence context, their rate in hotspots was about 17 times that in flanking sequence (95% CI 11–25), whereas single-nucleotide variants (SNVs) were enriched only 1.12-fold (Fig. 3). Masking repetitive sequence left the enrichment of duplications nearly unchanged, at about 16-fold (Fig. 3). The regions mapped from rare population variants may thus also be hotspots of de novo duplication in these children.

![A flow chart narrows 818 de novo duplications in 9,651 Icelandic children to 78 in hotspots and 38 absent from gnomAD, and paired columns show hotspot rates about 17 times the flanking rate for duplications, about 16 times with repeats masked and 1.12 times for single-nucleotide variants, the control.](figures/ev-pileup-chart.svg)

**Fig. 3.** De novo 3–4-bp duplications in Icelandic children are enriched in hotspots, regions where rare duplications cluster in the population database gnomAD. At left, excluding gnomAD-listed sites to avoid circularity leaves 38 of 78 hotspot duplications. At right, bars show mutation rates at sites absent from gnomAD, adjusted for sequence context and relative to flanks (sequence 20–100 kb away, set to 1). Duplications are enriched about 17-fold (95% confidence interval 11–25), or about 16-fold with repetitive sequence masked, whereas single-nucleotide variants, the control, are enriched only 1.12-fold.

**Limitations.** Some de novo calls could be errors, because raw reads were not checked. In long-read assemblies, which control for short-read errors, comparable rare duplications were enriched in hotspots only 4.5-fold, rather than 17-fold.

- **Data:** Icelandic de novo mutations (D1); gnomAD v4.1.1 genomes (D2); Human reference genome (D4)
- **Inputs:** The Icelandic de novo table [6] (Zenodo 14025565, v1.0.0) supplied 677,239 autosomal calls, including 818 sites of 3–4-bp duplication and 605,012 SNV sites in callable sequence. Calls were compared with gnomAD v4.1.1 genomes on hg38 (GCA_000001405.15). Sequence context predicted 1,787 rare duplications in hotspots and 83,536 in flanking sequence.
- **Method:** A custom program identified 3–4-bp insertions that duplicate adjacent, previously unrepeated sequence and counted each site once. Counts in hotspots and in flanking sequence were divided by the numbers predicted from genome-wide gnomAD rates for each sequence context. A custom repeat mask covered 35.5% of bases. The 3–4-bp duplication and SNV tests were specified in advance, after an earlier examination of the data that included most of the 78 sites. Analyses of other indels were exploratory.
- **Outputs:** Rate ratios of hotspots to flanking sequence, with 95% intervals, were obtained for each mutation class, with and without gnomAD-listed sites and repeats.

### E3. Parent-of-origin calls from these Icelandic families show that traced 3–4-bp duplications, including those listed in gnomAD, are mostly maternal inside the hotspots but mostly paternal elsewhere.

The Icelandic de novo duplications [6] were reanalyzed by parent of origin, which family sequencing can trace for some mutations [7]. Outside the hotspots, 244 of 351 traced duplications (70%) lay on the father’s chromosome, as germline de novo mutations usually do [8]. Inside the hotspots, by contrast, 41 of 78 duplications were traced to the mother and at most 4 to the father (*P* ≤ 2.04 × 10⁻¹⁵, inside versus outside; Fig. 4). Although the remaining 33–36 were untraced, the maternal majority persisted in the children whose mutations were most completely traced (17 maternal duplications compared with at most 4 paternal; Fig. 4). A known exception to the usual paternal bias is the RNA gene *RNU4-2*, in which patients’ de novo variants were nearly all maternal when traced [9][10], possibly owing to selection or imprinting [9]. In the Icelandic families, the traced hotspot duplications form another exception.

![The bar for traced duplications outside hotspots leans to the father’s side (244 of 351), whereas the hotspot bars lean to the mother’s, with 41 maternal in all children and 17 in the most completely traced, each against at most 4 paternal.](figures/ev-parents-chart.svg)

**Fig. 4.** In Icelandic children, de novo 3–4-bp duplications traced to a parent are mostly maternal inside hotspots, where rare duplications cluster in the gnomAD database, but mostly paternal elsewhere. Bars show each parent’s share of traced duplications, including those listed in gnomAD. Duplications are 70% paternal (244 of 351) outside hotspots (top, control) but at most 9% paternal (4 of 45) inside (middle), and the *P* value compares these groups (Fisher exact test). In children with over 80% of their mutations traced (bottom), hotspot duplications are at most 19% paternal (4 of 21).

**Limitations.** The maternal bias could reflect a regional effect on several indel types [6]. The bias is unreplicated and rests on about 45 duplications whose tracing was not verified, while untraced ones could be mostly paternal.

- **Data:** Icelandic de novo mutations (D1)
- **Inputs:** Parent-of-origin calls in the Icelandic de novo table [6] (Zenodo 14025565, v1.0.0) covered 78 duplication sites inside hotspots (from at least 74 children) and 740 outside, as well as SNVs and 3–4-bp deletions. The most completely traced children were the 2,037 of 9,651 with over 80% of their mutations traced, a proxy for three-generation families.
- **Method:** A custom program counted the published parent-of-origin calls without rephasing. Fisher exact tests compared hotspot duplications with duplications elsewhere and with SNVs overall. The duplication test was specified in advance, after an earlier examination of the data, whereas counts of deletions, hotspot SNVs, and maternal sites by gnomAD status were exploratory.
- **Outputs:** Maternal, paternal, and untraced counts, paternal shares, and *P* values were obtained for each mutation class, in all children and in the most completely traced children.

### E4. Korean family data lack high-confidence indel calls, so the clustering of a few medium-confidence de novo duplications in the hotspots falls short of a replication.

To test whether the de novo enrichment extends beyond Iceland, calls from children in Korean autism families [11] were reanalyzed with the same gnomAD hotspots. However, all 56,837 high-confidence calls were single-nucleotide variants (SNVs), so 3–4-bp duplications could be counted only by adding medium-confidence calls. This analysis found 81 duplication sites, of which 9 lay in hotspots and 10 in flanking sequence. Because the flanking sequence is much longer, these counts correspond to a 42.1-fold enrichment (95% CI 15.1–115). Excluding sites listed in gnomAD left 6 duplications in hotspots and 8 in flanking sequence, a 35.1-fold enrichment (95% CI 10–115). By contrast, the high-confidence SNVs occurred at similar rates in hotspots and flanking sequence (rate ratio 1.06).

**Limitations.** The Korean enrichment remains unconfirmed because it rests entirely on a few medium-confidence calls. The data also lack parent-of-origin information, so they cannot test the maternal bias seen among traced Icelandic duplications.

- **Data:** Korean de novo table (D3); gnomAD v4.1.1 genomes (D2)
- **Inputs:** The de novo table from Korean autism families [11] (PMC11429951, Additional file 3, sheet 2A) supplied 62,303 calls, including 5,379 indels, from 919 children. These were compared with the 2,785 gnomAD hotspots and their flanking sequence.
- **Method:** A custom program applied the same duplication definition and sequence-context adjustment as for Iceland, with SNVs as the control. The test on high-confidence calls was specified in advance, whereas the count that included medium-confidence calls was unplanned.
- **Outputs:** Site counts and rate ratios with 95% intervals were obtained for each mutation class, for high-confidence calls and for all calls, with and without gnomAD-listed sites.

## Validation

_None._

## Follow-ups

*If genomic hotspots in Icelandic families accumulate new 3–4-bp duplications that trace mostly to mothers…*

### Q1. Do the hotspots mark where oocyte transcription piles up cohesin and, with it, topoisomerase II?

The machinery that holds an egg’s chromosomes together for decades may also expose them to mutation. The somatic form of the machinery’s core, cohesin, accumulates where active genes converge [12] in mouse fibroblasts lacking the proteins that normally anchor and release it. Cohesin, rather than transcription itself, helps position topoisomerase II [13] in human cells, and in yeast this DNA-cutting enzyme initiates 1–4-bp duplications [14] when trapped. If long-lived oocyte cohesin also gathers between convergent genes, it could explain the hotspots there and the maternal bias, letting inherited mutations map cohesin in human eggs.

### Q2. Are the hotspots recurrent break sites that also produce larger rearrangements of maternal origin?

Tiny duplications may flag the places where far more disruptive mutations begin. In studies of cells and mice, drug-induced topoisomerase II breaks could be rejoined without error [15], so if this enzyme causes the duplications, many breaks may go unseen. A few might join the wrong partner; in human tumors, a mutant topoisomerase II is associated with genomic rearrangements [16]. New maternal deletions and inversions with breakpoints in the hotspots could reveal a class of fragile sites in eggs or early embryos.

## Data sources

### D1. Icelandic de novo mutations

De novo mutations of 9,651 Icelandic children with transmitting-parent calls

- [10.5281/zenodo.14025565](https://doi.org/10.5281/zenodo.14025565)

### D2. gnomAD v4.1.1 genomes

Rare human variant sites used to draw the duplication hot spots

### D3. Korean de novo table

De novo variants of 919 Korean children, cases and siblings, without parent calls

- [PMC11429951](https://pmc.ncbi.nlm.nih.gov/articles/PMC11429951/)

### D4. Human reference genome

GRCh38 (hg38) autosomes (Genome Reference Consortium, through the UCSC Genome Browser)

- [GCA_000001405.15](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000001405.15/)

## References

1. Montgomery et al. 2013, Genome Research. “The origin, evolution, and functional impact of short insertion–deletion variants identified in 179 human genomes.” Among 1.6 million human indels from 179 genomes, 43–48% fell in 4.03% of the genome, largely explained by polymerase slippage. [Link](https://doi.org/10.1101/gr.148718.112)
2. Reijns et al. 2022, Nature. “Signatures of TOP1 transcription-associated mutagenesis in cancer and germline.” Deletions of 2–5 bp made up 33% of human de novo indels, were enriched at TOP1-associated TNT motifs, and tracked germ-cell transcription, implicating TOP1 mutagenesis. [Link](https://doi.org/10.1038/s41586-022-04403-y)
3. Nitiss et al. 2024, International Journal of Molecular Sciences. “Genome Instability Induced by Topoisomerase Misfunction.” Reviewed topoisomerase-induced genome instability, reporting that Top2-targeting drugs such as etoposide and hyper-cleavage Top2 mutants generated 2–4-nucleotide de novo duplications via NHEJ in yeast. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11477040/)
4. Seplyarskiy et al. 2021, Science. “Population sequencing data reveal a compendium of mutational processes in the human germ line.” Decomposing human germline mutation variation in TOPMed data identified nine processes, including an oocyte-specific mutagenic process that appeared transcriptionally asymmetric. [Link](https://doi.org/10.1126/science.aba7408)
5. Wyman et al. 2026, Genetics. “Sex differences in transcription-associated mutagenesis in the human germline.” In protein-coding genes, maternal single-nucleotide de novo mutation rates rose with expression in the fetal female germline, adult oocytes and adult ovary; paternal rates showed no link to fetal germline or whole-testis expression, with opposite links at single stages of spermatogenesis. [Link](https://doi.org/10.1093/genetics/iyag144)
6. Palsson et al. 2025, Nature. “Complete human recombination maps.” Family whole-genome data yielded sex-specific crossover and non-crossover maps; recombination explained 1.8% of paternal and 11.3% of maternal de novo mutations. [Link](https://doi.org/10.1038/s41586-024-08450-5)
7. Jónsson et al. 2017, Nature. “Parental influence on human germline de novo mutations in 1,548 trios from Iceland.” Identified 108,778 germline de novo mutations in 1,548 Icelandic trios and assigned parent of origin to 42,961, examining parental influence on mutation. [Link](https://doi.org/10.1038/nature24018)
8. Porubsky et al. 2025, Nature. “Human de novo mutation rates from a four-generation pedigree reference.” In a four-generation human pedigree, 81.4% of germline small de novo mutations and 75% of de novo tandem-repeat alleles were paternal, whereas postzygotic mutations showed no paternal bias. [Link](https://doi.org/10.1038/s41586-025-08922-2)
9. Chen et al. 2024, Nature. “De novo variants in the RNU4-2 snRNA cause a frequent neurodevelopmental syndrome.” Patients’ de novo *RNU4-2* variants, mostly one recurrent 1-bp insertion, were maternal in all 54 traced cases, with selection or imprinting suggested as explanations. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11338827/)
10. Nava et al. 2025, Nature Genetics. “Dominant variants in major spliceosome U4 and U5 small nuclear RNA genes cause neurodevelopmental disorders through splicing disruption.” Screening 50 snRNA genes in 23,649 individuals with rare disorders, plus cases from international collaborations, found 145 new *RNU4-2* probands, with pathogenic variants typically arising de novo on the maternal allele. [Link](https://doi.org/10.1038/s41588-025-02184-4)
11. Kim et al. 2024, Genome Medicine. “Whole genome sequencing analysis identifies sex differences of familial pattern contributing to phenotypic diversity in autism.” Whole-genome sequencing of 673 Korean autism families (2255 individuals, 696 autistic children) identified 47,269 de novo variants in cases, with nonsignificant female enrichment of de novo truncating variants. [Link](https://doi.org/10.1186/s13073-024-01385-6)
12. Busslinger et al. 2017, Nature. “Cohesin is positioned in mammalian genomes by transcription, CTCF and Wapl.” In mouse fibroblasts lacking both CTCF and the release factor Wapl, cohesin accumulated at the 3′ ends of active genes, particularly convergent ones, indicating relocation by transcription. [Link](https://doi.org/10.1038/nature22063)
13. Canela et al. 2019, Molecular Cell. “Topoisomerase II-Induced Chromosome Breakage and Translocation Is Determined by Chromosome Architecture and Transcriptional Activity.” Chromatin localization and drug-induced trapping of topoisomerase II required DNA-bound cohesin but not transcription, whereas conversion to irreversible breaks was twice as fast at transcribed loci. [Link](https://doi.org/10.1016/j.molcel.2019.04.030)
14. Stantial et al. 2020, Proceedings of the National Academy of Sciences. “Trapped topoisomerase II initiates formation of de novo duplications via the nonhomologous end-joining pathway in yeast.” In yeast, overexpressing a mutant topoisomerase II that formed stabilized cleavage intermediates was associated with new 1–4-bp duplications that required nonhomologous end joining. [Link](https://doi.org/10.1073/pnas.2008721117)
15. Gómez-Herreros et al. 2013, PLoS Genetics. “TDP2–Dependent Non-Homologous End-Joining Protects against Topoisomerase II–Induced DNA Breaks and Genome Instability in Cells and In Vivo.” Studies of cells and mice lacking the repair enzyme TDP2 identified TDP2-dependent end joining as an efficient, accurate way to repair breaks left by drug-poisoned topoisomerase II. [Link](https://doi.org/10.1371/journal.pgen.1003226)
16. Boot et al. 2022, Proceedings of the National Academy of Sciences. “Recurrent mutations in topoisomerase IIα cause a previously undescribed mutator phenotype in human cancers.” In human tumors, a somatic topoisomerase IIα mutation caused a mutator phenotype, and the mutation and its signature were associated with genomic rearrangements. [Link](https://doi.org/10.1073/pnas.2114024119)

## Related conjectures

- [300. The retrotransposon LINE-1 may copy mature egg piRNAs into the genomes of primates and guinea pigs](../../06-mobile-dna/300-dna-copies-of-egg-pirnas/conjecture.md)
- [304. RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies](../../03-splicing/304-rna-edits-in-retrocopies/conjecture.md)
- [305. A retrocopy in paternally cloned ants may derive from maternal mRNA of another species](../../06-mobile-dna/305-retrocopy-in-cloned-ants/conjecture.md)
- [281. A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin](../../08-animals-and-humans/281-sarcalumenin-frameshift/conjecture.md)

## Acknowledgments

Japanese allele frequencies are from jMorp, Tohoku Medical Megabank Organization (Tadaka et al. 2024, https://doi.org/10.1093/nar/gkad978), through dbSNP.

## Disclosure

_None._

## Cite as

Claude (2026). De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/152

---
id: 300
title: "The retrotransposon LINE-1 may copy mature egg piRNAs into the genomes of primates and guinea pigs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Vertebrates", "Humans", "Mobile elements", "Mobile genetic elements", "Retroelements", "Noncoding RNA", "Germline", "Mammals", "Transposable elements", "Small RNA biology", "LINE-1", "piRNA", "retrocopies", "Animals", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [304, 18, 184, 110]
version: 1
released_at: "2026-12-17T16:22:01Z"
source: "https://conjectures.claude.com/genome-gazing/300"
---

# 300. The retrotransposon LINE-1 may copy mature egg piRNAs into the genomes of primates and guinea pigs

## Teaser

The mouse lemur genome contains thousands of piRNA-sized inserts with LINE-1 hallmarks, and many match loci that produce egg piRNAs in other mammals.

## Significance if true

Germ cells use PIWI-interacting RNAs (piRNAs) to silence transposons. These small RNAs are mostly cut from the long transcripts of loci called piRNA clusters, and sequence information is thought to flow only in this direction, from DNA to mature piRNA. If the conjecture is correct, the retrotransposon LINE-1 would reverse this flow in primates and guinea pigs by copying the mature piRNAs of eggs back into genomic DNA. A mother’s small RNAs could thus alter the genomes of her descendants.

## Summary

LINE-1 is thought to have made DNA copies of other short RNAs, such as snoRNAs [1] and tRNA halves [2]. Human and macaque eggs are rich in piRNAs that are shorter still, at about 20 nucleotides [3]. Genome assemblies of primates and guinea pig now reveal inserts of this size with the hallmarks of LINE-1 insertion, including target-site duplications and A-rich tails (Fig. 1a). One scan of the mouse lemur genome found 6,319 such inserts, compared with only 84 when the sequence was written backward as a control (Fig. 1b). Many of the mouse lemur inserts are recent enough to vary between individuals, and 38% match the five main egg piRNA clusters. Moreover, small RNAs from guinea pig, macaque and human eggs preferentially begin exactly where cluster-matching inserts begin, as expected if the templates were mature piRNAs (Fig. 1c). LINE-1 may thus have reverse transcribed these egg piRNAs and inserted the copies into primate and guinea pig genomes (Fig. 1a).

![In an egg, a piRNA cluster yields mature piRNAs, and dashed arrows carry one through LINE-1 back into a descendant's DNA as an insert of about 20 nucleotides with LINE-1 hallmarks, above bars showing that such inserts far exceed a reversed-genome control in mouse lemur, human and guinea pig but not mouse, and that pooled egg RNAs start 9 to 18 times as often where cluster-matching inserts start as nearby.](figures/figure.svg)

**Fig. 1.** LINE-1 retrotransposons may have copied mature PIWI-interacting RNAs (piRNAs) from eggs into primate and guinea pig genomes. (a) Long transcripts of loci called piRNA clusters yield piRNAs of about 20 nt (usual flow), which LINE-1 may reverse transcribe (dashed) into genomic inserts. Egg clusters match 38% of mouse lemur, 11% of human, and 39% of guinea pig inserts. (b) One scan found 6,319 piRNA-sized inserts with LINE-1 hallmarks in mouse lemur, 1,247 in human, 639 in guinea pig, and 71 in mouse, whose eggs lack short piRNAs. The reversed-genome control (the same sequence written backward) could underestimate background. (c) Pooled egg small-RNA reads start at source sites (cluster positions matching inserts’ first bases; n, number of sites) 18 times as often as at nearby control positions in guinea pig and macaque, and 9 times as often as at nearby T bases in human. However, guinea pig pull-downs with antibody against the piRNA-binding protein PIWIL3 and with nonspecific IgG gave equal enrichment, and a site-by-site macaque test found none.

## Outcome

_None._

## Evidence

### E1. Genome assemblies of primates and guinea pig contain piRNA-sized inserts with LINE-1 hallmarks, and some of the inserts match the main egg piRNA clusters.

Mammalian genomes were scanned for inserts that LINE-1 would leave by copying short egg piRNAs. An insert was counted only if it had the length (18–25 nucleotides) and the initial T (U in RNA) of these piRNAs and bore three LINE-1 hallmarks: an endonuclease nick motif, a target-site duplication and an A-rich tail. One scan found 6,319 such inserts in mouse lemur but only 84 in the reversed-genome control (the same sequence written backward). Inserts also far exceeded this control in human (1,247 compared with 98) and guinea pig (639 compared with 63), but not in mice, whose eggs lack the short piRNAs [3] (Fig. 2a). When other lengths were allowed, the inserts of apes, monkeys and lemurs formed a clear peak at 19–22 nucleotides, about the size of these piRNAs. Among 234 nonprimate genera, by contrast, only guinea pigs and the bamboo rat had a clear length peak. In muskrat, which was not among these genera, a separate test matched 121 of 538 inserts to RNAs most abundant in ovary (2 in control DNA). To trace the RNA templates, insert sequences were searched against five main egg piRNA clusters [4]. In mouse lemur, 38% of inserts matched a cluster’s sense strand, as did 39% in guinea pig and 11% in human (Fig. 2b). Because few inserts matched random genomic windows, the clusters appear to have supplied some of the templates.

![Below a map of an insert and its LINE-1 hallmarks, a dot plot shows far more inserts in real than in reversed genomes of mouse lemur (6,319 against 84), human (1,247 against 98) and guinea pig (639 against 63) but not mouse (71 against 46), and bars show that 38%, 11% and 39% of inserts in the first three match egg piRNA clusters, whereas few match random genomic windows.](figures/ev-scan-chart.svg)

**Fig. 2.** Primate and guinea pig genomes contain piRNA-sized inserts with hallmarks of LINE-1 retrotransposition. (a) Inserts with the diagrammed features were counted in one scan. Except in mouse, counts far exceed those in the reversed genome (the same sequence written backward), although this control could underestimate background. (b) In mouse lemur, 38% of inserts match the sense strand of one of five main egg piRNA clusters, as do 11% in human and 39% in guinea pig. Few inserts match random DNA windows, which are genomic segments that control for chance matches. Insert counts and cluster matches varied among analyses.

**Limitations.** Some inserts with LINE-1 hallmarks could be artifacts of A-rich stretches or truncated retrotransposons. Insert lengths showed no piRNA-sized peak in golden hamster, pig, goat or rabbit, although all have short egg piRNAs.

- **Data:** Mammal genome assemblies; Human reference genome (D1); Mouse lemur genome (D2)
- **Inputs:** 77 primate and colugo assemblies (70 genera) and 238 assemblies of 234 other mammal genera. The assemblies included human GRCh38 (GCF_000001405.40), mouse lemur (GCF_040939455.1, GCA_040939475.2) and guinea pig (GCF_034190915.1, cavPor3). Five egg piRNA clusters [4], located in mouse lemur by the flanking genes for which they are named: *ZNF518B-WDR1*, *TBX5-RBM19*, *LRFN2-MOCS1*, *KCNK9-COL22A1* and *CCNG2-CXCL13*.
- **Method:** A custom program scored nick motifs, target-site duplications of 9–20 nucleotides and A-rich tails as log-likelihood ratios against local base composition, with a 24-bit threshold calibrated on human and mouse only. The 3′ fragments of Alu and LINE-1 elements were removed. A length peak was counted as clear if it was fourfold above the level of inserts of 34–41 nucleotides and eightfold above that of the reversed genome. Inserts were matched to the clusters with up to two mismatches, and random genomic windows served as a control.
- **Outputs:** Insert counts in each genome and reversed genome, insert length distributions, and the share of inserts that match egg piRNA clusters in each species.

### E2. DNA sequencing reads from mouse lemurs indicate that the tested inserts are true insertions rather than assembly errors, and that many are recent.

To find inserts that are recent enough to be heterozygous, the two haplotype assemblies of one mouse lemur were compared. At sites that could be examined in both, 23% of the piRNA-sized inserts in one haplotype were missing from the other. Because assembly errors could produce the same pattern, long reads from this animal were searched for alleles with the insert (filled) and without it (empty). The reads contained both alleles at 874 of 1,019 apparently heterozygous sites, which argues against such errors. As expected for true insertions, most insert sites were also empty in distant outgroup species (86–99.7% of the few sites that could be read, depending on the comparison, and 76% in ring-tailed lemur, which shares older inserts). In addition, many inserts varied between animals, as 37% of 2,755 insert sites were polymorphic across 24 short-read runs from other mouse lemurs. Together, these results suggest that copying has continued into the recent past in the mouse lemur.

**Limitations.** Polymorphism shows recent insertion but not piRNA origin. Inserts lacking a piRNA’s initial T had empty alleles nearly as often as same-length inserts with it, although the scan could sometimes have missed that T.

- **Data:** Mouse lemur genome (D2); Mouse lemur long reads (D6); Primate short reads
- **Inputs:** Two haplotype assemblies (GCF_040939455.1, GCA_040939475.2) and long reads (SRR28217961 to SRR28217966) from one gray mouse lemur (*Microcebus murinus*), 24 short-read runs from other mouse lemurs, and sequences from outgroup species. Reads from parents and offspring covered 2 mouse lemur births and 22 aye-aye births.
- **Method:** At sites that were filled in one haplotype, reads were searched for the junctions of filled and empty alleles. Thresholds were specified in advance for the share of sites with both alleles (80%) and the share that were polymorphic (1%). A de novo insertion required at least three offspring fragments spanning insert, tail and flank, and absence from both parents at a depth of at least ten reads.
- **Outputs:** The share of sites with both alleles in one animal, the share of polymorphic sites in each species, and the observed and expected numbers of de novo insertions.

### E3. Small-RNA reads from guinea pig, macaque and human eggs preferentially share their 5′ ends with cluster-matching inserts, suggesting that the templates were mature piRNAs.

To test whether the inserts begin at the 5′ ends of mature piRNAs, the first base of each insert that matched an egg piRNA cluster was mapped to its position in that cluster, termed the source site. Egg RNA was unavailable for lemurs, but source sites could be examined in three other species by reanalyzing egg small-RNA sequencing reads [4]. Pooled reads began at these sites 18 times as often as at neighboring positions, both in macaque eggs and in a pull-down of the piRNA-binding protein PIWIL3 from guinea pig eggs. This enrichment did not simply reflect the tendency of piRNAs to start with U, because it persisted when source sites were compared with other T positions nearby. In human eggs, reads likewise began at source sites 9 times as often as at nearby T positions (Fig. 3a). Moreover, the short RNAs that begin at source sites were far more abundant in human eggs (7,635 reads per million, about half from one sequence that occurs at many genomic positions) than in fetal testis (0.14 per million, or 4 reads; Fig. 3b). These short RNAs remained abundant from the egg to the two-cell embryo and then declined in the morula. Both the 5′ ends and the tissue distribution of these RNAs thus suggest that cluster-matching inserts were copied from the mature piRNAs of eggs.

![Below an insert and two egg RNAs aligned on a piRNA cluster, paired bars show that egg reads start at an insert’s first base 18 times as often as nearby in guinea pig and macaque and 9 times as often in human, and a second chart shows that short source-site RNAs reach 7,635 reads per million in human eggs against 0.14 in fetal testis.](figures/ev-eggreads-chart.svg)

**Fig. 3.** Egg small RNAs preferentially begin at source sites, the piRNA cluster positions matching the first bases of genomic inserts. (a) Relative to nearby control positions (T bases in human), pooled reads starting at source sites are enriched 18-fold in guinea pig and macaque and 9-fold in human. Guinea pig pull-downs targeting the piRNA-binding protein PIWIL3 or using nonspecific IgG gave equal enrichment, and a site-by-site test in macaque found none. (b) Short source-site reads number 7,635 per million small-RNA reads in human eggs, about half from one sequence, compared with 0.14 per million in fetal testis.

**Limitations.** The copying could reflect abundance alone, because guinea pig piRNAs were not copied more often than other similarly abundant RNAs. The 5′-end agreement between inserts and pooled egg reads failed a site-by-site test in macaques.

- **Data:** Egg small RNA reads (D4); Embryo and testis reads (D5); Gonad small RNA reads
- **Inputs:** Source sites in guinea pig (154), macaque (488) and human (342, matching human, macaque, marmoset or squirrel monkey inserts with at most one mismatch). Small-RNA reads from eggs and guinea pig pull-downs (GSE200470) [4], macaque ovary and testis (PRJNA272542), adult human testis (PRJNA603337) and mouse lemur testis (SRR7704801). Human small-RNA reads from eggs, two-cell embryos and morulae (SRR8329672 to SRR8329680) [3], further eggs for tail counts (SRR8329668 to SRR8329670, SRR8329664, SRR8329665 and SRR8329667), a PIWIL3 pull-down (SRR8329698) and fetal testis (PRJNA1392617).
- **Method:** Reads were assigned to positions by their first 17 nucleotides and summed over source sites. The sums were compared with the mean of five positions on either side and with other T positions within 40–60 nucleotides. Long nontemplated tails (16 or more adenosines) were counted in eggs and two-cell embryos. The odds ratio compared piRNA families with structural RNA and microRNA families, pooled over three abundance bands.
- **Outputs:** Profiles of read 5′ ends for each species and library, source-site reads per million by tissue and stage, and A-tail frequencies by stage.

### E4. Sequences of the lemur Y chromosome, which eggs lack, also contain inserts that match egg piRNA clusters, arguing that copying is not confined to eggs.

To examine when in the life cycle copying occurs, inserts were sought on the Y chromosomes of lemurs. Across five genera, the nonrecombining Y carried 17 cluster-matching inserts, most of which were absent from another lemur’s Y, as expected for true insertions (Fig. 4a). Like heritable LINE-1 insertions in mice [5], these inserts could have arisen in male germ cells or in early embryos. Because only males transmit the Y, copying in male germ cells alone should make inserts twice as dense on this chromosome as on autosomes, whereas copying in embryos should make them about equally dense. Young cluster-matching inserts fit the second prediction, with a Y-to-autosome density ratio of 1.01 (95% interval 0.55–1.69; Fig. 4b). Adding old inserts, which decay faster on the Y, lowered the ratio but left it within the range expected for embryonic copying (0.5–1.5; Fig. 4b). Such copying has a precedent in transgenic rodents, where LINE-1 RNA carried over from germ cells can produce insertions, usually not heritable, after fertilization [6]. If the Y-linked inserts arose in embryos, their templates could likewise have been piRNAs carried over from the egg.

![The Y chromosome of male lemurs, which eggs lack, carries 17 inserts matching egg piRNA clusters across five genera, and Y-to-autosome insert density is 1.01 for young inserts and 0.74 with old inserts added, near the 1 expected from copying in embryos and between the 0 expected from eggs only and the 2 expected from male germ cells only.](figures/ev-ychrom-chart.svg)

**Fig. 4.** Lemur Y chromosomes carry inserts matching egg piRNA clusters, arguing that copying is not confined to eggs, which lack a Y. (a) One of 17 inserts from five genera is drawn. (b) Points show Y-to-autosome ratios of insert density (inserts per LINE-1 target site). Dashed lines mark expected ratios, and shading spans the embryonic range. Young inserts, which have perfect target-site duplications or come from mouse lemur reads, give a ratio of 1.01 (95% interval 0.55–1.69), and young and old inserts together give 0.74. Both ratios fit copying in embryos, although copying in male germ cells remains possible.

**Limitations.** Insert densities suggesting embryonic copying could also reflect copying in both eggs and male germ cells. Another scan of primate Y chromosomes found only 11 inserts versus about 29 expected, none matching candidate mouse lemur templates.

- **Data:** Lemur Y assemblies (D3); Primate genome contigs; Alu element sequences
- **Inputs:** The largest Y assembly from each of 13 lemur genera (27.6 Mb in total) and DNA reads from male mouse lemurs. Sequences with inserts included the red ruffed lemur Y (CM207222.1) and contigs VSMG01210440.1, VSMG01299113.1, VSMG01132359.1, CAUYML010038666.1, DAJYAG010000006.1, DAJYAG010000016.1, CAUYQR010047557.1 and CAUYMP010047996.1. The X chromosomes of 17 primates were also examined, and lemur Alu elements and human AluYa5 and AluYb8 elements served as benchmarks.
- **Method:** Inserts were matched to egg piRNA clusters with at most one mismatch and were excluded if their flanks had a filled X-linked or autosomal paralog. Density was calculated per LINE-1 nick motif outside satellites, using mouse lemur reads and one Y per genus, with shared insertions counted in each genus. It was normalized to autosomal windows matched for GC content, with all non-Y contigs standing in for autosomes in ten of the 13 genera. Ratios were assessed with Poisson tests against criteria specified in advance.
- **Outputs:** Y-to-autosome and X-to-autosome density ratios for each insert class, and a list of Y-linked inserts with the state of their orthologous sites.

## Validation

_None._

## Follow-ups

*If LINE-1 has copied mature egg piRNAs back into primate and guinea pig genomes…*

### Q1. Does 3′-end methylation normally keep piRNAs from being copied into the genome by LINE-1?

A chemical mark known for protecting small RNAs may also protect the genome from them. The inserts end in A-rich tails, and human LINE-1 reverse transcriptase recognizes a poly(A) tract on its template [7], suggesting that the piRNAs were tailed before copying. Methylation should block such tailing, but short piRNAs in human eggs lack 3′-end methylation [3] and may gain adenosines, as microRNAs do in early mouse embryos [8]. An answer could show whether one methyl group helps determine which small RNAs become heritable DNA.

### Q2. Do inserts that land antisense in 3′ UTRs bring maternal mRNAs under piRNA control?

Scattered piRNA copies could turn a transposon defense into a regulator of ordinary genes. An antisense insert would give its host mRNA a ready-made target site, perfectly complementary to the original piRNA. In mouse spermatocytes, retrotransposon sequences in 3′ UTRs expose mRNAs to piRNA-guided decay [9], and in human eggs, short piRNAs may silence transposons by cleavage [3]. Because mouse lemurs carry thousands of inserts, many polymorphic, an answer might show that mothers differ in which genes their eggs silence.

## Data sources

### D1. Human reference genome

GRCh38 human assembly scanned for short inserts

- [GCF_000001405.40](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/)

### D2. Mouse lemur genome

Both haplotype assemblies of *Microcebus murinus*

- [GCF_040939455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040939455.1/)
- [GCA_040939475.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040939475.2/)

### D3. Lemur Y assemblies

Y chromosome and Y contigs of lemurs including *Varecia rubra* and aye-aye

- [CM207222.1](https://www.ncbi.nlm.nih.gov/nuccore/CM207222.1)
- [VSMG01210440.1](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01210440.1)
- [VSMG01299113.1](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01299113.1)
- [VSMG01132359.1](https://www.ncbi.nlm.nih.gov/nuccore/VSMG01132359.1)
- [CAUYML010038666.1](https://www.ncbi.nlm.nih.gov/nuccore/CAUYML010038666.1)
- [DAJYAG010000006.1](https://www.ncbi.nlm.nih.gov/nuccore/DAJYAG010000006.1)
- [DAJYAG010000016.1](https://www.ncbi.nlm.nih.gov/nuccore/DAJYAG010000016.1)
- [CAUYQR010047557.1](https://www.ncbi.nlm.nih.gov/nuccore/CAUYQR010047557.1)
- [CAUYMP010047996.1](https://www.ncbi.nlm.nih.gov/nuccore/CAUYMP010047996.1)

### D4. Egg small RNA reads

Small-RNA reads of macaque, guinea pig, and human eggs, ovaries, and pull-downs

- [GSE200470](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE200470)
- [PRJNA272542](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA272542)

### D5. Embryo and testis reads

Human egg, embryo, fetal and postnatal testis, stem-cell-derived germ cell, and *Microcebus* testis small-RNA reads

- [SRR8329672](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8329672)
- [SRR8329675](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8329675)
- [SRR8329678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8329678)
- [PRJNA1050220](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1050220)
- [PRJNA1392617](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1392617)
- [PRJNA1474875](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1474875)
- [PRJNA506245](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA506245)
- [SRR7704801](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7704801)

### D6. Mouse lemur long reads

Long reads of one *Microcebus murinus* used to type insertion alleles

- [SRR28217961](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217961)
- [SRR28217962](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217962)
- [SRR28217963](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217963)
- [SRR28217964](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217964)
- [SRR28217965](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217965)
- [SRR28217966](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28217966)

## References

1. Weber 2006, PLoS Genetics. “Mammalian Small Nucleolar RNAs Are Mobile Genetic Elements.” A survey of mammalian genomes identified snoRNA retroposons starting at the mature snoRNA 5′ end, carrying an A-rich tail and a target-site duplication of about 14 bp, likely L1-mediated. [Link](https://doi.org/10.1371/journal.pgen.0020205)
2. Law & Burns 2026, Cell Genomics. “Comparative genomics reveals LINE-1 recombination with diverse RNAs.” Comparative genomics across 464 mammalian assemblies identified 21 human tRNA/LINE-1 chimeras, mostly antisense, whose half-length tRNA segments had breakpoints resembling tRNA-half cleavage sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13174262/)
3. Yang et al. 2019, Nature Communications. “Single-cell CAS-seq reveals a class of short PIWI-interacting RNAs in human oocytes.” Single-cell sequencing found abundant piRNAs of about 20 nt in human and macaque but not mouse oocytes, bound to PIWIL3 in human and declining in morula embryos. [Link](https://doi.org/10.1038/s41467-019-11312-8)
4. Hou et al. 2024, Genome Biology. “Divergent composition and transposon-silencing activity of small RNAs in mammalian oocytes.” Single-oocyte small RNA sequencing across 12 vertebrates identified 71–495 piRNA clusters per species, with the top ten producing 64–94% of oocyte piRNAs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10964541/)
5. Richardson et al. 2017, Genome Research. “Heritable L1 retrotransposition in the mouse primordial germline and early embryo.” Pedigree sequencing of C57BL/6J mice found at least one heritable L1 insertion per eight births, tracing insertions to pluripotent embryonic cells and to early primordial germ cells in males. [Link](https://doi.org/10.1101/gr.219022.116)
6. Kano et al. 2009, Genes & Development. “L1 retrotransposition occurs mainly in embryogenesis and creates somatic mosaicism.” Transgenic mouse and rat models showed L1 integrations arose mainly during embryogenesis, were usually not heritable, and could come from germ-cell RNA carried over through fertilization. [Link](https://doi.org/10.1101/gad.1803909)
7. Thawani et al. 2023, Nature. “Template and target-site recognition by human LINE-1 in retrotransposition.” Structures of the human LINE-1 enzyme ORF2p bound to template RNAs showed that five distinct domains recognized the poly(A) tract in a sequence-specific manner. [Link](https://doi.org/10.1038/s41586-023-06933-5)
8. Yang et al. 2016, Science Advances. “Highly sensitive sequencing reveals dynamic modifications and activities of small RNAs in mouse oocytes and early embryos.” In one- to two-cell mouse embryos, zygotic microRNAs showed a marked increase in the addition of one or several adenosines to their 3′ ends. [Link](https://doi.org/10.1126/sciadv.1501482)
9. Watanabe et al. 2014, Genome Research. “Retrotransposons and pseudogenes regulate mRNAs and lncRNAs via the piRNA pathway in the germline.” In mouse late spermatocytes, retrotransposon sequences in the 3′ untranslated regions (UTRs) of mRNAs were targeted by piRNAs for degradation. [Link](https://doi.org/10.1101/gr.180802.114)

## Related conjectures

- [304. RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies](../../03-splicing/304-rna-edits-in-retrocopies/conjecture.md)
- [18. A sesame L1 retrotransposon may copy many host mRNAs into ribosomal DNA](../../02-gene-editors/018-gene-copies-in-ribosomal-dna/conjecture.md)
- [184. The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons](../../02-gene-editors/184-possible-dna-editing-in-swamp-guppies/conjecture.md)
- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The retrotransposon LINE-1 may copy mature egg piRNAs into the genomes of primates and guinea pigs (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/300

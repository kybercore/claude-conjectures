---
id: 144
title: "Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Vertebrates", "Humans", "RNA processing", "Splicing and RNA processing", "Trans-splicing", "Introns and inteins", "Mammals", "RNA splicing", "HSP70", "Chimeric RNA", "Osmotic stress", "Homo sapiens cell lines and cultured erythroid cells", "Human biology", "Genes and RNA", "RNA reads", "Ribosome profiling", "Genomes"]
related: [169, 17, 46, 26]
version: 3
released_at: "2026-12-17T16:20:25Z"
source: "https://conjectures.claude.com/genome-gazing/144"
---

# 144. Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes

## Teaser

In some stressed cell lines, HSP70 mRNA is found joined to other transcripts at its 601st codon, and the junctions bear the hallmarks of splicing.

## Significance if true

Splicing normally joins exons within one transcript, but it can also join separate RNAs. Such trans-splicing attaches short noncoding leaders to many mRNAs in trypanosomes and nematodes, whereas in humans it is considered rare. If the conjecture is correct, the single-exon mRNA of the human chaperone HSP70 would be an exception, donating most of its protein-coding sequence to transcripts of many other genes. Even a gene without introns could thus give rise to a wide variety of RNAs.

## Summary

Few trans-spliced human genes are known [1], although engineered [2] and adenoviral [3] RNAs can be spliced to multiple cellular transcripts. Macrophages also make chimeric mRNAs from distant genes [4], and stress can promote unusual splicing [5][6]. Public RNA-seq data from some stressed human cell lines now reveal chimeras between HSP70 mRNA (*HSPA1A* or *HSPA1B*) and RNA from hundreds of distant genes. These chimeras join a splice donor motif at HSP70 codon 601 to apparent splice acceptors, marked by a genomic AG. In hemin-treated K562 cells, this AG precedes 99.7% of the junctions, compared with 13% at control sites elsewhere in HSP70 mRNA (Fig. 1a, b). Direct RNA sequencing, which avoids reverse-transcription artifacts, also detects such junctions in deadenylation-blocked cells. However, ribosome profiling gives almost no sign that the chimeras are translated. Human HSP70 mRNAs may thus be trans-spliced from one donor onto hundreds of acceptors (Fig. 1a), forming the chimeras largely as splicing by-products.

![Usual splicing joins two exons of one transcript, whereas dashed arrows lead from one GU donor in intronless HSP70 mRNA to the AG of many separate RNAs and on to the observed chimeras, above bar charts in which codon 601 far exceeds control sites in junctions that follow an AG and in direct RNA reads joined to distant genes.](figures/figure.svg)

**Fig. 1.** Intronless human HSP70 mRNA (*HSPA1A* or *HSPA1B*) may be trans-spliced onto transcripts of hundreds of distant genes. (a) Splicing normally joins a donor (GU) to an acceptor (AG) within one transcript. In the proposed trans-splicing (dashed arrows), a donor at HSP70 codon 601 instead joins acceptors in separate transcripts. The joined RNAs, or chimeras, are seen in some stressed cell lines but show almost no sign of translation. (b) In hemin-treated K562 cells, a genomic AG in the distant gene precedes 99.7% of 16,650 codon-601 junctions, compared with 13% of junctions at control sites elsewhere in HSP70 mRNA. (c) Direct RNA sequencing, which avoids reverse-transcription artifacts, also detects the chimeras in deadenylation-blocked cells. At codon 601, 437 of about 41,500 reads continue into a distant gene (chimeric reads), compared with 3 of about 575,000 reads at the 20 control sites.

## Outcome

_None._

## Evidence

### E1. Short-read RNA-seq of stressed human cell lines reveals chimeras that join HSP70 codon 601 to apparent splice acceptors in hundreds of distant genes.

Public RNA-seq data contained reads that matched HSP70 mRNA up to codon 601 and then continued into a distant gene. Nearby partners within 1.5 Mb (30–89% of junctions, including the neighboring gene *SNHG32* and sites within HSP70 mRNA itself) were excluded, because read-through transcription [7] and splicing within one transcript can partly explain reads that continue into them. In most cell lines, chimeras with distant genes made up under 4% of HSP70 mRNA. In one laboratory’s HEK293T cells, however, osmotic stress with sorbitol raised this proportion, by one estimate, from under 0.3% to 23–30%, and chimeric junctions per million reads rose roughly 50-fold. The chimeras were also diverse, with 189 partner genes seen more than once in these cells and 2,255 in K562 cells stressed with hemin (Fig. 2a). Because reverse transcriptase can create artifactual chimeras [8], the junctions were examined for signs of splicing. On the HSP70 side, they lay at a splice donor motif (CAG|GU), even though mRNAs of the HSP70 genes *HSPA1A* and *HSPA1B* are usually unspliced (*HSPA1A* can be spliced internally [9]). On the partner side, nearly all HEK293T and K562 junctions followed a genomic AG, which marks an acceptor. In K562 cells, this AG preceded 99.7% of 16,650 junctions, compared with 13% of junctions at control sites elsewhere in HSP70 mRNA. A further test used mitochondrial RNA, which is accessible to reverse transcriptase but not to the spliceosome. Reverse-transcription artifacts would have produced about 380 junctions with this RNA, mainly in K562 cells, yet at most 4 were found (Fig. 2b). Read pairs also indicated whole chimeric molecules, as the mate of a junction read nearly always lay downstream in the partner gene (979 of 991 in HEK293T cells). The chimeras thus resemble products of splicing.

![A read joining HSP70 codon 601 to a distant gene stands over bars for 189 partner genes in HEK293T and 2,255 in K562 cells, and a dashed artifact joining HSP70 to mitochondrial RNA stands over bars for about 380 expected junctions and at most four seen.](figures/ev-reads-chart.svg)

**Fig. 2.** Chimeric RNA-seq reads join HSP70 codon 601 to apparent splice acceptors in distant genes. (a) Bars count distant genes seen more than once in sorbitol-treated HEK293T cells (189) and hemin-treated K562 cells (2,255). A genomic AG, which marks an acceptor, preceded 99.7% of 16,650 K562 junctions, compared with 13% of junctions at control sites elsewhere in HSP70 mRNA. (b) Mitochondrial RNA serves as a control because it is accessible to reverse transcriptase but not to the spliceosome. Given the abundance of mitochondrial RNA, reverse-transcription artifacts would have produced about 380 mitochondrial junctions, mainly in K562 cells, yet at most 4 were found.

**Limitations.** The chimeras, even if spliced, could be functionless products of a leaky splice donor [10]. The high trans-spliced fraction in sorbitol-treated HEK293T cells (about 28%) comes from one laboratory; osmotic stress studies using other cells or conditions gave 0–2.7%.

- **Data:** HEK293T and HCT116 sorbitol (D1); K562 hemin RNA-seq (D2); Other osmotic projects (D5)
- **Inputs:** Short-read RNA-seq data came from sorbitol-treated HEK293T (deposited as HEK293) and HCT116 cells (SRP644984, SRP708976), hemin-treated K562 cells (SRP594028), and day-15 erythroid precursors. Other studies of osmotic stress (SRP464404, SRP681021, SRP693023) were used for comparison, and heated OV90 cells (SRP495341), mpox-infected cells (SRP716983, SRP618870), and kidney tumor xenografts (SRP622484) served as controls. The human references were hg38 (HSP70 donors at chr6:31,817,559 and chr6:31,829,753) and GENCODE v44, and the mouse references were GRCm39 and GENCODE vM39.
- **Method:** Reads were collected if they contained the 18 nucleotides before the codon-601 donor or before any of 20 control sites. In an exploratory step, junctions 3 or more nucleotides downstream of a site were excluded, for the donor and the control sites alike. A custom program mapped partners uniquely by exact 24-nucleotide matching, which gave the AG frequencies and the 23–30% estimate. This estimate used two HEK293T runs after 24 h of sorbitol, with a 2 h serum-free control (not time-matched). Separate mapping by ungapped blastn gave the partner genes and the junctions per million reads. The donor, which is annotated in an *HSPA1B*-*SNHG32* read-through transcript (ENST00000649802), was inferred from the junction position and motif, and any genomic AG qualified as an acceptor. Expected mitochondrial junctions were calculated from the RNA composition of each run. The criteria for AG frequency (at least 90%), mitochondrial junctions and replication were specified in advance, with exploratory results known.
- **Outputs:** Proportion of chimeras, junctions per million reads, partner genes, AG frequency, and observed and expected mitochondrial junctions, by cell line and treatment.

### E2. Direct RNA sequencing of deadenylation-blocked human cells detects the HSP70 chimeras even without reverse transcription.

By reading native molecules, nanopore direct RNA sequencing avoids artifacts of reverse transcription and PCR. HSP70 chimeras were therefore sought in public direct RNA data, mainly two runs from one study of cells in which poly(A) tail shortening (deadenylation) was blocked. In these runs, 437 of about 41,500 reads at codon 601 continued into a distant gene. By contrast, only 3 of about 575,000 reads did so at 20 control sites elsewhere in HSP70 mRNA (Fig. 1c). The codon-601 junctions also showed several signs of splicing. Nearly all followed an AG in the partner gene (384 of the 388 that could be mapped exactly), and the partner RNA was always in the sense orientation and never mitochondrial. Moreover, about half of the junctions lay within 3 nucleotides of an annotated splice acceptor (214 of 437, compared with 3.5 expected by chance). The chimeras were not confined to the two main runs: a wider survey of 40 runs found codon 601 joined both to annotated acceptors (in 11 sequencing projects) and to unannotated sites. Together, these results support splicing in the cell as the origin of the chimeras.

**Limitations.** Blocking deadenylation could have stabilized rare splicing by-products in the two runs that supplied over half the surveyed junctions.

- **Data:** Direct RNA reads (D3); Human reference annotation (D6)
- **Inputs:** The two main direct RNA runs, SRR33573019 and SRR33573020 (SRP585363, PRJNA1263024), came from cells in which NOT7 D40A or PieF blocked deadenylation. The wider survey included ERR13726196, ERR13726630, ERR13726633, SRR26287825, SRR26287826, SRR26937780, SRR30692517 and SRR30692519. The references were hg38 and GENCODE v44.
- **Method:** In this exploratory analysis, reads were collected if they left HSP70 mRNA at codon 601 or at any of 20 control sites. Their partner sequences were mapped to hg38 by minimap2 in splice mode, which gave the 437 junctions, and by blastn as the second aligner. The number of junctions expected near an annotated acceptor by chance was estimated by shifting the mapped positions 60–300 nucleotides.
- **Outputs:** Junctions to distant genes per site, AG frequency, proximity to annotated acceptors, partner orientation, and mitochondrial partners.

### E3. Pooled RNA-seq of human blood suggests that the HSP70 chimeras are more frequent in thalassemia and sickle-cell disease than in health.

Public RNA-seq data from human solid organs and blood were searched for HSP70 reads that continue from codon 601 into a distant gene. Such chimeras were rare in most solid organs, making up under 0.05% of the reads at this codon. In the blood datasets, they were similarly rare among healthy controls (0.01% in one cohort and at most 0.15% in another). By contrast, the proportion reached 4.5–28% in red blood cells from patients with thalassemia and in blood from patients with sickle-cell disease. In these patients, 30–62% of the chimeras shared a single partner, the ubiquitin gene *UBB*. This pairing had been detected before in other samples, although with weak support [11][12]. Red blood cell progenitors cultured from sickle-cell patients also contained chimeras, with about 1–2% of HSP70 mRNA molecules continuing into a distant gene (not including junctions with neighboring *SNHG32*). As in the stressed cell lines, nearly all junctions to distant genes in these progenitors followed a genomic AG, and none involved mitochondrial RNA.

**Limitations.** The high chimera proportions in patients could reflect red-cell precursors rather than disease, because precursor content was not controlled. Normal precursors from two datasets reached the patients’ range, although most datasets stayed under 1%.

- **Data:** Sickle-cell erythroid progenitors (D4); Public blood RNA-seq; Sorted CD71+ cells
- **Inputs:** Public RNA-seq data came from solid organs and from the blood of healthy controls and of patients with thalassemia or sickle-cell disease. The other sickle-cell samples were the cultured progenitors (SRP600290, 30 pooled runs) and the sorted erythroid cells (CD71+; one study, 67 runs). The normal precursors included control-knockdown day-15 cells from cord blood.
- **Method:** Proportions in blood were calculated from chimeric and nonchimeric reads pooled across libraries. In a separate, exploratory analysis of the cultured progenitors, partners were mapped by blastn and by exact 24-nucleotide matching, and identical fragments were merged to count distinct molecules.
- **Outputs:** Proportion of chimeras in each sample set, the fraction of these chimeras with *UBB* as partner, and the number of genes joined to the *UBB* acceptor.

### E4. Ribosome profiling detects almost no footprints across the codon-601 junctions and so does not support translation of the HSP70 chimeras.

Some junctions preserve the HSP70 reading frame and could therefore yield a chimeric protein. The main junction with *UBB*, for example, places ubiquitin in frame with the first 601 codons of HSP70. If the chimeras are translated, ribosomes should leave footprints that cross from codon 601 into the distant gene. In public ribosome profiling of hemin-treated human cells, 1,400 footprints covered this codon, and 20–34 of them were expected to cross, given the proportion of chimeras in another laboratory’s RNA-seq. However, only 2 did so (3 of 820 in a second count). A similar shortfall occurred in mostly unstressed HEK293-derived lines, where 3–7 of 1,666 footprints were expected to cross but none did. Direct evidence that the chimeras are translated thus amounts to only two or three footprints from hemin-treated cells.

**Limitations.** Scarce crossing footprints do not exclude some translation, because the counts are small. RNA-seq showed certain out-of-frame chimeras were rarer than in-frame ones in two of four cell types, an inconclusive sign of translation-triggered decay.

- **Data:** Public ribosome profiling; K562 hemin RNA-seq (D2); Human reference annotation (D6)
- **Inputs:** Reading frames were taken from short-read junctions, including those in K562 cells (SRP594028) and the main *UBB* junction in sorbitol-treated HEK293T cells (hg38 chr17:16,381,902). Footprints came from public ribosome profiling of hemin-treated human cells and from 72 libraries of HEK293-derived lines. Most of the 72 were from ribosome profiling of unstressed cells, but the set included arsenite, starvation, mitoribosome, 48S, and PAR-CLIP libraries.
- **Method:** RNA-seq junctions with coding exons were classified as in frame or out of frame. A custom program counted the footprints that crossed from codon 601 into a distant acceptor. For hemin-treated cells, the number expected to cross was calculated from the proportion of chimeras in RNA-seq (1.4–2.4%).
- **Outputs:** Frequencies of in-frame and out-of-frame junctions, and observed and expected numbers of crossing footprints for each condition.

## Validation

_None._

## Follow-ups

*If intronless human HSP70 mRNAs are trans-spliced onto transcripts of hundreds of distant genes…*

### Q1. Does HSP70 mRNA find its partners among the slowly spliced transcripts in nuclear speckles?

Gathering RNAs and splicing factors in one place may speed splicing at the risk of joining the wrong molecules. Nuclear speckles are such places, and after heat shock a transgenic copy of the HSP70 gene *HSPA1B* yields more RNA when beside one [13]. Human transcripts that linger in speckles contain inefficiently removed introns [14], whose unused acceptors could explain how one HSP70 donor reaches hundreds of genes. Finding such partners could reveal the chimeras as a natural record of which RNAs meet in the nucleus.

### Q2. Do idle spliceosomes turn to HSP70 mRNA when most other transcription shuts down?

The accuracy of splicing may depend on keeping the splicing machinery busy. In budding yeast, osmotic stress lowers transcription of ribosomal protein genes [15], and repressing these intron-containing genes frees spliceosomes to act at over 150 unannotated sites [16]. If osmotically stressed human cells likewise run short of ordinary introns, spare spliceosomes might engage the normally unused HSP70 donor. An answer could explain why chimera levels vary so widely and show that competition among RNAs helps keep trans-splicing rare.

## Data sources

### D1. HEK293T and HCT116 sorbitol

One laboratory’s HEK293T sorbitol time course and HCT116 sorbitol RNA-seq

- [SRP644984](https://www.ncbi.nlm.nih.gov/sra/?term=SRP644984)
- [SRP708976](https://www.ncbi.nlm.nih.gov/sra/?term=SRP708976)

### D2. K562 hemin RNA-seq

K562 cells treated with hemin, short reads

- [SRP594028](https://www.ncbi.nlm.nih.gov/sra/?term=SRP594028)

### D3. Direct RNA reads

Nanopore direct RNA of human cells with blocked deadenylation

- [SRR33573019](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33573019)
- [SRR33573020](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33573020)
- [SRP585363](https://www.ncbi.nlm.nih.gov/sra/?term=SRP585363)
- [PRJNA1263024](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1263024)

### D4. Sickle-cell erythroid progenitors

Erythroid progenitors cultured from sickle-cell patients, 30 runs

- [SRP600290](https://www.ncbi.nlm.nih.gov/sra/?term=SRP600290)

### D5. Other osmotic projects

Chondrocyte sorbitol and corneal-cell hyperosmotic RNA-seq from other laboratories

- [SRP464404](https://www.ncbi.nlm.nih.gov/sra/?term=SRP464404)
- [SRP681021](https://www.ncbi.nlm.nih.gov/sra/?term=SRP681021)
- [SRP693023](https://www.ncbi.nlm.nih.gov/sra/?term=SRP693023)

### D6. Human reference annotation

GRCh38 genome with GENCODE v44; *HSPA1B*-*SNHG32* read-through transcript

- [ENST00000649802](https://www.ensembl.org/id/ENST00000649802)

### D7. Sequencing data behind the read counts

| Data | Accessions |
|---|---|
| Human HEK293T cells (HEK293 in the deposit), sorbitol time course RNA-seq (1,705 of 1,712) | PRJNA1365060, GSE310049, SRP644984, SRR36039740, SRR36039741, SRR36039742, SRR36039743, SRR36039744, SRR36039745, SRR36039746, SRR36039747, SRR36039748, SRR36039749, SRR36039750, SRR36039751, SRR36039752, SRR36039753 (24 h: SRR36039746, SRR36039747, 12 h: SRR36039750, SRR36039751, 0 h: SRR36039752, SRR36039753) |
| Human HCT116 cells treated with sorbitol, RNA-seq, same laboratory | PRJNA1477640, GSE335237, SRP708976 |
| Human K562 cells, hemin experiment, RNA-seq (16,599 of 16,650; hemin alone: SRR34128578–SRR34128580; hemin with nilotinib: SRR34128572–SRR34128574; the rest without hemin) | PRJNA1281036, GSE300483, SRP594028, SRR34128572, SRR34128573, SRR34128574, SRR34128575, SRR34128576, SRR34128577, SRR34128578, SRR34128579, SRR34128580, SRR34128581, SRR34128582 |
| Human U138 cells after a 44 °C water bath (except SRR38391481, 42 °C, and SRR38391491, 37 °C), sampled 24 h later (SRR38391517 and SRR38391518 at once), RNA-seq | PRJNA1462325, SRP697716, SRR38391471, SRR38391481, SRR38391491, SRR38391515, SRR38391516, SRR38391517, SRR38391518 |
| Human HCT116 cells treated with proteasome inhibitor MG132 (SRR31535524 also with steviol; SRR31535530, DMSO only), RNA-seq | PRJNA1191469, SRP548039, SRR31535524, SRR31535526, SRR31535527, SRR31535530 |
| Human direct RNA sequencing, 11 projects, junctions at annotated acceptors | ERP160697: ERR13726196, ERR13726630, ERR13726633, SRP464679: SRR26287825, SRR26287826, SRP473930: SRR26937779, SRR26937780, SRP486112: SRR27737077, SRP506565: SRR28970556, SRP377022: SRR30692517, SRP585363: SRR33573018, SRR33573019, SRR33573020, SRR33573021, SRP588915: SRR33793356, SRR33793357, SRP622301: SRR35513186, SRR35513188, SRP618757: SRR37449832, SRP649322: SRR38521628, SRR38521629 |
| Human direct RNA sequencing, one project, unannotated acceptor only | SRP563333: SRR32315312 |
| Human footprint libraries: K562 (2 of 1,400), MM.1S, 72 footprint libraries of HEK293-derived lines (50 HEK293T) | PRJNA339577, SRP082436: SRR4045272, SRR4045273, SRP027015: SRR931821, 72 runs: ERR13103636 SRR29256527 SRR29294566 SRR30244837 SRR32256202 SRR34410433 SRR26942051 SRR27486057 SRR29849624 SRR30758593 SRR33588339 SRR35487283 ERR15198288 SRR27448366 SRR29566608 SRR30659332 SRR33050311 SRR34634565 SRR27177525 SRR33116105 SRR30008766 SRR32230430 SRR34995499 SRR35630256 SRR29256526 SRR29294565 SRR30244835 SRR32256201 SRR34410432 SRR35669974 SRR26182385 SRR27486056 SRR29849623 SRR30758592 SRR33588338 SRR35487281 SRR27177530 SRR33116106 SRR30008767 SRR32230431 SRR34995501 SRR35630257 SRR26182384 SRR27448367 SRR29566609 SRR30659333 SRR33050312 SRR34634566 ERR15198287 SRR27430028 SRR29385961 SRR30321770 SRR32538678 SRR34403242 SRR27183575 SRR27955635 SRR29856586 SRR31527392 SRR33604092 SRR35500049 ERR13103637 SRR27430027 SRR29385960 SRR30321769 SRR32538676 SRR34403241 SRR26942052 SRR27955634 SRR29856585 SRR31527391 SRR33604091 SRR35500048 |
| Human red blood cells, thalassemia study, RNA-seq | PRJNA1074078, SRP493515, SRR28232806, SRR28232807, SRR28232808, SRR28232809, SRR28232810, SRR28232811, SRR28232812, SRR28232813, SRR28232819, SRR28232820, SRR28232814, SRR28232815, SRR28232816, SRR28232817, SRR28232818 |
| Sickle-cell whole blood, RNA-seq (28%, 50 runs; 4.5% and healthy controls) | PRJNA1072682, GSE254951, SRP487803; PRJNA1022793, SRP468142 |
| Heat-stroke blood cells and perfused lung, RNA-seq | PRJNA1515929, PRJNA1077969, PRJNA610580 |
| Sorted erythroblasts of healthy donors, with and without malaria infection | SRP440208 |
| Human cultured red-cell precursors, control, day 15, RNA-seq | PRJNA1390068, SRP655955, SRR36481995, SRR36481996, SRR36481998 |
| Other laboratories’ osmotic stress RNA-seq runs, each under 0.1% | SRP681021 (GSE323164), SRP693023 (PRJNA1455151), SRP464404 (GSE244584) |
| Other laboratories’ osmotic stress RNA-seq runs, 0.2–2.7% | SRP678069, SRP550096 |
| SRSF3 and SF3B5 knockdown, RNA-seq | SRP545232, PRJNA1258878, PRJNA523954 |
| Mild heat stress and other comparison RNA-seq datasets | SRP495341 (GSE261649), SRP716983 (GSE338258), SRP618870 (GSE307689), SRP622484 (GSE308449), SRP600290 (GSE302368), SRP364049 (GSE198630; HCT116 with celastrol: SRR18328107, SRR18328108) |
| Human genome positions (hg38, GENCODE v44): donors and UBB acceptor | hg38 chr6:31817559 and chr6:31829753 (+), donor, chr17:16381902, UBB acceptor, GENCODE v44 |

## References

1. Yokomori et al. 2024, NAR Genomics and Bioinformatics. “Characterization of trans-spliced chimeric RNAs: insights into the mechanism of trans-splicing.” Comparing *Ciona* and human trans-spliced genes, it identified 9850 in *Ciona* but only 52 in humans, noting that spliced-leader trans-splicing remains unobserved in vertebrates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11155486/)
2. Kikumori et al. 2001, Human Gene Therapy. “Promiscuity of Pre-mRNA Spliceosome-Mediated Trans Splicing: A Problem for Gene Therapy?” A RET-targeted pre-trans-splicing molecule carrying a 3′ splice site spliced onto many endogenous pre-mRNAs in TT cells, while specific RET trans splicing was rare. [Link](https://doi.org/10.1089/104303401750298580)
3. Kikumori et al. 2002, FEBS Letters. “Naturally occurring heterologous trans‐splicing of adenovirus RNA with host cellular transcripts during infection.” During infection with an E1B 55 kDa-deficient adenovirus mutant, viral RNA was trans-spliced with several host pre-mRNAs, including beta-actin and GAPDH, and overexpressing a trans-splicing RNA in a model system inhibited proliferation. [Link](https://doi.org/10.1016/s0014-5793%2802%2902878-8)
4. Venezia et al. 2026, Nature. “Functional chimeric mRNAs encode proteins in mammalian immunity.” Direct RNA sequencing of mouse and human macrophages found chimeric mRNAs joining annotated splice sites of distant genes, including an inflammation-induced *Gsdmd-Tmem106a* transcript that encodes a functional protein. [Link](https://doi.org/10.1038/s41586-026-10982-x)
5. Nevo et al. 2012, Nucleic Acids Research. “Genome-wide activation of latent donor splice sites in stress and disease.” Exon-array analysis of heat-shocked human HEK 293T cells found 508 latent 5′ splice sites, mostly preceded by in-frame stop codons, activated at least 1.5-fold, with similar activation in hypoxia and cancers. [Link](https://doi.org/10.1093/nar/gks834)
6. Chwalenia et al. 2017, Genes. “Connections between Transcription Downstream of Genes and cis-SAGe Chimeric RNA.” In HEK293T cells, osmotic stress left most tested neighbor-gene chimeric RNAs unchanged or reduced at 1 h but raised them by 24 h; in another study’s RNA-Seq, 1 h of KCl increased their number. [Link](https://doi.org/10.3390/genes8110338)
7. Hadar et al. 2022, iScience. “Stress-induced transcriptional readthrough into neighboring genes is linked to intron retention.” In mouse fibroblasts, heat, oxidative or osmotic stress induced readthrough into neighboring genes, seen in polyadenylated RNA and linked to intron retention. [Link](https://doi.org/10.1016/j.isci.2022.105543)
8. Roy 2017, PeerJ. “Transcriptomic analysis of diplomonad parasites reveals a trans-spliced intron in a helicase gene in *Giardia*.” Transcriptome screening of diplomonads found one new trans-spliced *Giardia* intron, noted under ten confirmed human genic trans-splicing cases, and attributed most chimeric reads to reverse-transcriptase artifacts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5224939/)
9. Marquez et al. 2015, Genome Research. “Unmasking alternative splicing inside protein-coding exons defines exitrons and their role in proteome plasticity.” Characterized exitron splicing in *Arabidopsis* and human, including an exitron in intronless human *HSPA1A* whose splicing removes an ATPase subdomain and matches three *Ciona* exons. [Link](https://doi.org/10.1101/gr.186585.114)
10. Kowarz et al. 2012, Cancers. “Do Non-Genomically Encoded Fusion Transcripts Cause Recurrent Chromosomal Translocations?” Early-terminated transcripts of genes at translocation breakpoints carry an unsaturated splice donor that can be spliced to cryptic exons or in trans to other transcripts. [Link](https://doi.org/10.3390/cancers4041036)
11. Haddox et al. 2024, Genes & Diseases. “Landscape of chimeric RNAs in COVID-19 patient blood.” Three fusion-detection programs were applied to whole-blood RNA-seq from 178 COVID-19 patients, yielding over 30,000 chimeric RNA predictions and roughly 500 high-confidence ones. [Link](https://doi.org/10.1016/j.gendis.2024.101348)
12. Davidson et al. 2022, Genome Biology. “JAFFAL: detecting fusion genes with long-read transcriptome sequencing.” Introduced a long-read fusion finder, applied to MCF-7 among other cell lines, that ranked breakpoints away from exon boundaries as low confidence, often library-preparation chimeras. [Link](https://doi.org/10.1186/s13059-021-02588-5)
13. Kim et al. 2019, The Journal of Cell Biology. “Gene expression amplification by nuclear speckle association.” After heat shock, *HSPA1B* transgenes and endogenous HSP70 genes had higher levels of nascent transcripts when they were associated with nuclear speckles. [Link](https://doi.org/10.1083/jcb.201904046)
14. Wu et al. 2024, Science Advances. “Dynamics of RNA localization to nuclear speckles are connected to splicing efficiency.” Human transcripts stably enriched in nuclear speckles contained inefficiently excised introns, and disrupting speckles specifically affected the splicing of speckle-enriched transcripts. [Link](https://doi.org/10.1126/sciadv.adp7727)
15. Garre et al. 2013, PLoS ONE. “Nonsense-Mediated mRNA Decay Controls the Changes in Yeast Ribosomal Protein Pre-mRNAs Levels upon Osmotic Stress.” In *Saccharomyces cerevisiae* under osmotic stress, ribosomal protein genes had lowered transcription rates, although these rates did not fully explain the drop in the genes’ pre-mRNA levels. [Link](https://doi.org/10.1371/journal.pone.0061240)
16. Talkish et al. 2019, PLoS Genetics. “Rapidly evolving protointrons in Saccharomyces genomes revealed by a hungry spliceosome.” In budding yeast, repressing the highly transcribed, intron-containing ribosomal protein genes reduced competition for the spliceosome, and splicing then occurred at more than 150 previously unannotated locations. [Link](https://doi.org/10.1371/journal.pgen.1008249)

## Related conjectures

- [169. A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing](../../03-splicing/169-possible-virus-to-host-trans-splicing/conjecture.md)
- [17. Paddle worms may trans-splice signal-peptide-like exons onto RNAs from genes on other chromosomes](../../03-splicing/017-shared-signal-peptide-like-exons-in-paddle-worms/conjecture.md)
- [46. Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts](../../03-splicing/046-signal-peptides-from-shared-leaders/conjecture.md)
- [26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L](../../04-central-dogma/026-possible-religation-of-cleaved-mrnas/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/144

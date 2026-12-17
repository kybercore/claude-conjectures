---
id: 290
title: "Public samples of the mouse cancer line MC38 may derive from at least four unrelated tumors"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Signaling and physiology", "Data artifacts", "Mutation", "Mammals", "Cancer biology", "Genomics", "cell line authentication", "mutational signatures", "syngeneic tumor models", "Mouse (C57BL/6) tumor cell lines", "Animals", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Genomes"]
related: [252, 229, 87, 305]
version: 2
released_at: "2026-12-17T16:21:55Z"
source: "https://conjectures.claude.com/genome-gazing/290"
---

# 290. Public samples of the mouse cancer line MC38 may derive from at least four unrelated tumors

## Teaser

Many mouse studies of colon cancer could have used tumors of uncertain origin.

## Significance if true

The MC38 cell line is a standard mouse model of colon cancer, widely used to test immune checkpoint inhibitors. Its stocks are thought to descend from a single carcinogen-induced tumor. If the conjecture is correct, the name MC38 would cover several unrelated tumors, each with different driver mutations, and the original colon tumor could be the rarest of them. Laboratories using MC38 may thus not all be studying the same tumor.

## Summary

MC38 is usually traced to Colon 38, a dimethylhydrazine-induced tumor reported in 1975 [1][2]. Although MC38 stocks differ genetically [3][4], they should all retain that tumor’s founding mutations. Instead, public sequencing data from 126 studies place most MC38 samples in four groups with almost no mutations in common (Fig. 1a). Each group has a different *Kras* or *Trp53* mutation, and only 1 of 666 mutations genotyped in other genes is shared (Fig. 1b). The two largest groups even differ in germline variants, indicating origins in different mice. These two groups and a third one barely express intestinal genes, and their mutational spectra, rich in C-to-A substitutions, resemble damage from another carcinogen, methylcholanthrene. By contrast, the rare fourth group expresses some intestinal genes, carries *Apc* nonsense mutations, and has a C-to-T-rich spectrum that better fits dimethylhydrazine. Public MC38 samples may thus derive from at least four unrelated tumors, the rarest of which is a candidate for the original (Fig. 1a).

![One mouse tumor giving rise to MC38 stocks that share its founding mutations and each gain a few of their own stands beside four proposed tumors giving rise to four MC38 groups with different mutations, the rarest perhaps the original, above bars showing that the groups share 1 of 666 mutations and that groups A and B differ at germline sites while two stocks of A do not.](figures/figure.svg)

**Fig. 1.** Public samples of the mouse cancer line MC38 may derive from at least four unrelated tumors. (a) Cell stocks descended from one original tumor, Colon 38, should share its founding mutations even as each gains new ones (stars; all symbols illustrative). Instead, samples from 106 of 126 studies form four groups with almost no mutations in common, and the rarest group could represent the original tumor. Solid lines mark what is observed or usually accepted, and dashed lines mark proposed origins. (b) Bars count marker mutations (variants absent from normal cells) outside *Kras* and *Trp53*. Of 666 markers, 665 are unique to one group, and only 1, probably an RNA-editing site, is shared between groups as if from one tumor. (c) Bars show the percentage of germline sites that differ between samples. Groups A and B differ at 100 of 7,442 sites (1.3%), suggesting origins in different mice, whereas two stocks of A, the control for origin in one mouse, differ at 0 of 12,221.

## Outcome

_None._

## Evidence

### E1. Public sequencing data divide samples labeled MC38 into at least four groups with almost no mutations in common, suggesting descent from unrelated tumors.

One sequencing run from each of 126 public MC38 studies, all but one released in 2024–2026, was genotyped for marker mutations (variants absent from normal cells). Most runs fell into four groups, termed tumors A, B, and C and the fourth tumor, each with a different *Kras* or *Trp53* mutation (Fig. 2a). Two driver mutations previously reported for MC38 also occurred in different groups: SHP2 G503V [5] in A and KRAS G13R [6] in C. A wider census again found all four tumors, and the fourth was rare (2 of 547 assignable studies). The testing laboratory IDEXX BioAnalytics had already found that three MC38 cell banks held genetically distinct cell lines, but genetic differences can also separate sublines of one tumor or clones that arose independently in one mouse. Sublines should still share their founding mutations, even after rapid divergence [7], yet the groups shared only 1 of 666 markers outside *Kras* and *Trp53* (Fig. 2b). This shared marker is probably an RNA-editing site in *Rpa1*, and sharing remained rare in studies not used to define the markers. Clones from one mouse should likewise share its germline variants, as two stocks of A did (0 of 12,221 germline sites differed). By contrast, A and B differed at 100 of 7,442 sites, indicating origins in different mice (Fig. 1c). Together, these comparisons argue against the groups being extremely diverged sublines or clones from one mouse.

![Bars assign 126 public MC38 studies to tumor A (54), B (46), C (4), a fourth tumor (2), or no group (20), and two bars show 665 unshared marker mutations against only 1 shared, beside a dashed drawing in which sublines of one tumor would all inherit the same mutations.](figures/ev-typing-chart.svg)

**Fig. 2.** Public samples labeled MC38 form at least four groups that share almost no mutations, suggesting unrelated tumors. (a) Genotyping one sequencing run per study assigns 54 studies to tumor A, 46 to B, 4 to C, 2 to the fourth tumor, and 20 to no group. Symbols represent sets of mutations. (b) Sublines of one tumor should share its founding mutations (dashed outlines). However, of 666 marker mutations (variants absent from normal cells) outside *Kras* and *Trp53*, 665 are unshared and only 1, probably an RNA-editing site, is shared between groups.

**Limitations.** The groups could still be sublines of one tumor if variant filtering removed their shared founding mutations. Two lines described as sarcomas shared 391 mutations with group C, and another line carried some of B’s markers.

- **Data:** Public mouse sequencing runs; Published MC38 mutation lists (D6); Mouse reference genome (D4)
- **Inputs:** Mouse RNA-seq, exome, and genome runs labeled MC38, from 13 studies for marker discovery, 126 for genotyping (including 11 of the 13), and 734 for the census (547 assignable). For the fourth tumor, two in vivo studies (PRJNA698537 and PRJNA1378553) and a third matched on expression arrays alone (GSE203597). Published MC38 mutation lists [2][3], and one for C from a line named MC38-FABF [8]. Reference genome GRCm39 and GENCODE M23 transcripts.
- **Method:** Markers were called in 999 genes from raw RNA-seq reads, and variants were discarded if they occurred in normal cells or repeatedly in unrelated lines. A marker counted as shared if at least half of another tumor’s assessable runs contained it. Sharing was reassessed in studies not used to define the markers (51 of A, 43 of B, and one of C). The census searched raw reads and the Logan index of assembled reads for tumor-specific markers, 16 of which were excluded after a control failed. The census and the count of recurrent calls were exploratory.
- **Outputs:** A tumor assignment for each study, the driver mutations of each tumor, and the proportion of markers shared between tumors.

### E2. Mutational spectra of three tumors resemble damage from methylcholanthrene, whereas the spectrum of the fourth better fits dimethylhydrazine, the carcinogen usually reported for MC38.

Because many carcinogens leave characteristic substitution spectra [9], the four tumors were compared with cancers induced by dimethylhydrazine or related DNA-methylating agents. In public RNA-seq data, these controls were dominated by C-to-T substitutions (57% in CT26, which was induced with another methylating agent and also had few C-to-A changes, and 69% in its published exome [2]). Tumors A, B, and C departed from this pattern, as 46–57% of their marker mutations were C-to-A, compared with 1% of the substitutions in two azoxymethane-induced controls analyzed separately (Fig. 3a). The three tumors instead resembled CT-2A, a glioma induced with the polycyclic hydrocarbon methylcholanthrene, in which C-to-A made up 57% of the published mutations [10]. The share was only 26% in a second such glioma, where germline variants diluted it. In tumor A, the C-to-A substitutions also showed the transcriptional strand bias expected from transcription-coupled repair of bulky DNA adducts, as did those of tumors B and C in separate counts. By contrast, the fourth tumor resembled the methylating-agent controls, as C-to-T made up 91% of the substitutions in its RNA (Fig. 3b). The corresponding share was 87% in the rat colon tumor CC531, the only control induced with dimethylhydrazine itself (the program used for CC531, with a different filter, gave 88% C-to-T in the fourth tumor and 41–42% C-to-A in A and B). Another control, the rectal cancer CMT-93, closely matched the fourth tumor’s spectrum but shared none of its mutations. The fourth tumor also carried nonsense mutations in *Apc*, whereas B and most C stocks had missense changes. The fourth tumor’s inherited variants also match those of Jackson Laboratory mice shipped in 1971–1974, although such matching dates colony splits rather than births, placed four known lines 13–25 years too early, and failed several dating tests. Together, these features make the fourth tumor a candidate for the original tumor, Colon 38.

![Two bar charts, grouped by carcinogen, show that C-to-A makes up 46–57% of marker mutations in MC38 tumors A, B, and C, against 57% and 26% in two methylcholanthrene-induced gliomas and 1% in azoxymethane-induced controls, and that C-to-T makes up 91% of substitutions in the fourth tumor, against 87% in two cancers induced with dimethylhydrazine or its metabolite and 57–69% in CT26.](figures/ev-spectra-chart.svg)

**Fig. 3.** Mutational spectra of three MC38 tumors resemble methylcholanthrene damage, whereas the fourth tumor’s spectrum better fits dimethylhydrazine, the carcinogen usually reported for MC38. (a) C-to-A makes up 46–57% of the mutations distinguishing tumors A, B, and C, compared with 57% (CT-2A) and 26% (GL261) of substitutions in methylcholanthrene-induced gliomas and 1% in azoxymethane-induced control colon cancers. (b) C-to-T makes up 91% of the fourth tumor’s substitutions, compared with 87% in the dimethylhydrazine-induced control (rat colon tumor CC531) and 87% (rectal cancer CMT-93) and 57–69% (CT26) in controls induced with related DNA-methylating agents. Comparison cancers were analyzed separately.

**Limitations.** Spectra indicate only a class of carcinogen, so the fourth tumor may not be the original Colon 38. The C-to-A excess in tumors A–C might come from dimethylhydrazine itself [2] or a hydrocarbon [3] other than methylcholanthrene.

- **Data:** Public mouse RNA runs; Published CT-2A and GL261 mutation list; Carcinogen signature references (D7)
- **Inputs:** For MC38, raw RNA-seq reads from 11 studies (C-to-A shares), RNA-seq reads of the fourth tumor, and published mutations [3] shared by two stocks of A (strand bias). For the methylating-agent controls, RNA-seq runs of two azoxymethane-induced colon cancers, CMT-93 (two laboratories), and CC531 (SRR23694011–013). For the methylcholanthrene-induced gliomas, published mutations [10] of CT-2A (3,625 used) and GL261 (8,425 used). Reference carcinogen signatures [9].
- **Method:** A custom program counted single-nucleotide substitutions by class, in separate analyses for the azoxymethane-induced cancers, CMT-93, CC531 (343 tumor-specific mutations), and the fourth tumor. For the fourth tumor, sequences resembling the human reference were excluded. To measure strand bias, coding-strand G-to-T and C-to-A substitutions were counted in expressed genes and, as a control, in silent genes. The match between spectra was scored by cosine similarity. Thresholds for the fourth tumor’s spectrum and for the CMT-93 analysis were specified in advance.
- **Outputs:** C-to-A and C-to-T shares and strand-specific counts for each tumor, and the cosine similarity of each pair of spectra.

### E3. RNA-seq data also set the fourth tumor apart, as it expresses some intestinal epithelial genes, whereas the other three express hardly any.

To assess intestinal identity, RNA-seq reads from 152 MC38 studies were searched for 60 short sequences selected from intestinal epithelial mRNAs. One of these studies used the fourth tumor, and its runs contained 43–50 of the sequences, compared with at most 29 in any other study. This difference extended to a broad panel of 877 sequences that are expressed in both normal colon and the rectal cancer line CMT-93. The fourth tumor expressed 31–44% of this panel, whereas A, B, and C expressed at most 13% when grown in culture or subcutaneously (Fig. 4). Two runs from a newer study of the fourth tumor reached 46% and 55%, but even these fell short of normal colon (75–83%). Moreover, the classic intestinal genes *Vil1* (villin), *Cdh17*, *Lgals4*, and *Hnf4a* were nearly silent in all four tumors but were also low in CMT-93. Of the four tumors, only the fourth strongly expressed *Epcam*, *Gpa33*, and the Wnt target *Axin2*. The fourth tumor thus expresses only part of the intestinal program, but more of it than the other three do.

![Bar chart of the share of 877 intestinal epithelial mRNA sequences detected, falling from 75–83% in normal colon through 46–55% and 31–44% in two studies of the fourth MC38 tumor to 0–13% in tumors A, B, and C, with liver at 20–22%.](figures/ev-expression-chart.svg)

**Fig. 4.** The fourth MC38 tumor expresses some intestinal epithelial genes, whereas tumors A, B, and C express hardly any. Bars show the percentage of 877 intestinal epithelial mRNA sequences detected by RNA-seq, and end segments span ranges. Normal mouse colon, the intestinal control, expressed 75–83%. The fourth tumor expressed 46% and 55% in the newer study’s two runs and 31–44% in the first study, whereas cultured or subcutaneous A, B, and C expressed 0–13%. Normal liver, the nonintestinal control, expressed 20–22%. The sequences were selected partly for presence in colon and absence from A, B, and C.

**Limitations.** Low expression in A, B, and C says little about origin because the panel used sequences they lack. The fourth tumor expressed fewer intestinal sequences than expected (36% versus 50%), possibly reflecting dedifferentiation or noncolonic origin.

- **Data:** Public MC38 RNA runs; Normal mouse tissue RNA; CMT-93 RNA runs
- **Inputs:** For the 60 selected sequences, RNA-seq runs from the fourth tumor’s first study (PRJNA698537) and from 80 studies of cultured MC38 cells and 71 of MC38 tumors. For the broad panel, runs from both studies of the fourth tumor (PRJNA698537 and PRJNA1378553), other recent MC38 studies, control cultures, normal mouse colon and liver, and CMT-93. Expression arrays of a Colon 38 stock kept at Yale in 2010 (GSE25192).
- **Method:** A custom program counted intestinal epithelial sequences in assembled reads. The 60 selected sequences were scored only in data deep enough to detect at least 40 of them in normal colon. A sequence entered the broad panel if it occurred in at least three CMT-93 cultures and two runs of colon epithelium but not in 25 runs of A, B, C, skin, CT26, and other lines. The rules for the broad panel and the threshold for B were specified in advance.
- **Outputs:** The number or percentage of intestinal epithelial sequences detected in each sample, for each panel.

### E4. Published growth curves attributed to the two most common tumors show similar inhibition by PD-1 or PD-L1 antibodies, despite the tumors’ different mutations.

Published outcomes of immunotherapy were compared between tumors A and B, because therapeutic T cell responses in mice can target neoepitopes created by a tumor’s mutations [11]. The main set of growth curves came from 63 laboratories, each assigned to a likely tumor from its own sequencing data. In this set, PD-1 or PD-L1 antibodies given alone reduced growth by 57% for A and by 52% for B (Fig. 5). The similarity held in a wider, exploratory set of 145 laboratories, assigned mostly from the reported source of their cells. Likewise, pairs of laboratories published conflicting immune results about as often when they used different tumors (28% of pairs) as when they used the same one (24%). By contrast, type I interferon-response transcripts in public RNA data were about 3.5 times as abundant in untreated A tumors as in B tumors (two to six times, depending on the subline of A). In addition, one set of T cell receptors, whose target is unknown, recurred in the B tumors of unvaccinated mice (20 of 27 laboratories) but was rare in other tumors (1 of 58 laboratories). The tumors thus differ in some immune features, but not detectably in growth inhibition.

![Below a control mouse with a large tumor and an antibody-treated mouse with a smaller one, bars show growth reductions of 57% for likely tumor A and 52% for likely tumor B in 63 laboratories, and 55% and 50% in a wider, exploratory set of 145.](figures/ev-response-chart.svg)

**Fig. 5.** Published growth curves attributed to the two most common MC38 tumors, A and B, show similar inhibition by PD-1 or PD-L1 antibodies despite the tumors’ different mutations (square and triangle). Below mice with illustrative tumor sizes, bars give the mean growth reduction relative to controls not given antibody. In the main set, where laboratories were assigned a likely tumor from their own sequencing data, antibodies reduced growth by 57% for A and 52% for B. In the wider, exploratory set, where laboratories were assigned mostly by reported cell source, the reductions were 55% and 50%, respectively.

**Limitations.** Dose adjustments or unpublished failures could have hidden a real difference. Reported cure rates averaged 16% for tumor A versus 6% for B, although this gap narrowed after accounting for laboratory practices and remains unconfirmed.

- **Data:** Published MC38 growth curves
- **Inputs:** MC38 growth curves published by 145 laboratories, with the same papers’ results for other cell lines. Cures and other immune results reported in about 3,700 MC38 papers, half of which could be assigned to a tumor. RNA data from the untreated tumors of 47 laboratories using A and 30 using B, and T cell receptors from the tumors of 27 laboratories using B and 58 others.
- **Method:** Each laboratory was assigned a likely tumor from its own sequencing data or from the reported source of its cells. AI models blind to tumor identity read the results from figures and text. Laboratories assigned to A and to B were compared with and without other cell lines in the same papers as a baseline. The predictions about response were specified in advance. The equivalence margins and the main set were specified when results from 59 laboratories were already known, and further papers and assignments were exploratory.
- **Outputs:** The mean percentage reduction in tumor growth for laboratories likely to use A and for those likely to use B.

## Validation

_None._

## Follow-ups

*If samples of the mouse cancer line MC38 derive from at least four unrelated tumors…*

### Q1. Do the mutations of three MC38 tumors trace them to connective tissue rather than gut lining?

A mouse tumor’s relevance to human cancer depends on the tissue the tumor came from. Mutations in tumors A–C resemble damage from methylcholanthrene, which can induce sarcomas [12] (connective tissue cancers) in mice, and C shares 391 mutations with two lines described as sarcomas. In human cancers, local mutation density reflects the chromatin of the likely founding cell type [13], so these three genomes might record a fibroblast origin. An answer could reveal whether immune mechanisms credited to colon cancer were discovered in sarcomas.

### Q2. Does one mutant peptide make different mice attack tumor B with the same T cell receptors?

T cell receptors arise largely at random, yet immunity to some cancers may be predictable. A single mutant peptide dominated mouse CD8 T cell responses [14] to one MC38 stock, and the receptors recurring almost exclusively in tumor B may recognize a mutation unique to B. These receptors might prevail by arising unusually often, since antitumor responses in vaccinated mice depend partly on the initial frequency of matching T cells [15]. The answer could show why T cells reliably detect only some mutations.

## Data sources

### D1. Logan assembled reads

Assembled public sequencing reads searched for tumor-specific sequences

### D2. Fourth tumor study

Bulk *Mus musculus* MC38-labeled tumor RNA, released 2021, holding the fourth tumor, with *Apc* nonsense mutations

- [PRJNA698537](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA698537)
- [SRP304099](https://www.ncbi.nlm.nih.gov/sra/?term=SRP304099)
- [GSE165889](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE165889)

### D3. Fourth tumor second study

Bulk *Mus musculus* MC38-labeled tumor RNA, released 2026, holding the fourth tumor, with *Apc* nonsense mutations

- [PRJNA1378553](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1378553)
- [SRP653953](https://www.ncbi.nlm.nih.gov/sra/?term=SRP653953)

### D4. Mouse reference genome

*Mus musculus* reference assembly used for filtering and coordinates

- [https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001635.27/](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001635.27/)

### D5. Cellosaurus MC-38 entry

Cell line record of MC-38 with STR profile

- [https://www.cellosaurus.org/CVCL_B288](https://www.cellosaurus.org/CVCL_B288)

### D6. Published MC38 mutation lists

Exome mutation lists of MC38 stocks from published studies

### D7. Carcinogen signature references

Printed methylcholanthrene CT-2A and GL261 mutation list and environmental agent signatures

## References

1. Corbett et al. 1975, Cancer Research. “Tumor induction relationships in development of transplantable cancers of the colon in mice for chemotherapy assays, with a note on carcinogen structure.” Induced 82 colon tumors in four inbred mouse strains and established four serially transplantable lines suitable for chemotherapy trials, two highly metastatic. [Link](https://pubmed.ncbi.nlm.nih.gov/1149045/)
2. Zhong et al. 2020, BMC Genomics. “Comparison of the molecular and cellular phenotypes of common mouse syngeneic models with human tumors.” Exome sequencing showed MC38, induced by dimethylhydrazine, was enriched for C>A;G>T transversions, whereas NMU-induced CT26 carried mostly C>T;G>A transitions. [Link](https://doi.org/10.1186/s12864-019-6344-3)
3. Schrörs et al. 2023, Frontiers in Immunology. “MC38 colorectal tumor cell lines from two different sources display substantial differences in transcriptome, mutanome and neoantigen expression.” Two MC38 stocks (Kerafast, Leiden) of common origin shared only 35.3% of nonsynonymous variants, differed in ploidy, and MC38-K lacked *Adpgk* and *Rpl18* neoantigens. [Link](https://doi.org/10.3389/fimmu.2023.1102282)
4. Qian et al. 2023, Molecular Cancer Therapeutics 22(12 Suppl). “Abstract A009: A new version of NGS-QC-PANEL enables better authentication and characterization of human and mouse samples.” An expanded deep-sequencing QC panel with over 2000 primer pairs authenticated 92 mouse models and distinguished MC38 cells of five different origins. [Link](https://doi.org/10.1158/1535-7163.targ-23-a009)
5. Wang et al. 2021, Scientific Reports. “SHP2 blockade enhances anti-tumor immunity via tumor cell intrinsic and extrinsic mechanisms.” Reported that MC38 cells carry the *Ptpn11* G503V mutation, rendering them insensitive to direct SHP2 inhibition, with growth inhibition in syngeneic mice attributed to immune effects. [Link](https://doi.org/10.1038/s41598-021-80999-x)
6. Agalioti et al. 2017, Nature Communications. “Mutant KRAS promotes malignant pleural effusion formation.” Sequencing of murine tumor lines identified a heterozygous *Kras* G13R mutation in MC38 colon adenocarcinoma cells, which drove malignant pleural effusion via CCL2. [Link](https://doi.org/10.1038/ncomms15205)
7. Ben-David et al. 2018, Nature. “Genetic and transcriptional evolution alters cancer cell line drug response.” Genomic characterization of 27 MCF7 strains revealed rapid genetic diversification, with similar divergence across strains of 13 additional cell lines. [Link](https://doi.org/10.1038/s41586-018-0409-3)
8. Brennick et al. 2021, Journal of Clinical Investigation. “An unbiased approach to defining bona fide cancer neoepitopes that elicit immune-mediated cancer rejection.” [Link](https://doi.org/10.1172/JCI142823)
9. Kucab et al. 2019, Cell. “A Compendium of Mutational Signatures of Environmental Agents.” Whole-genome sequencing of human stem cells exposed to 79 known or suspected carcinogens yielded 53 substitution, 8 double-substitution, and 10 indel reference signatures, several matching tumor signatures. [Link](https://doi.org/10.1016/j.cell.2019.03.001)
10. Iorgulescu et al. 2023, Frontiers in Immunology. “Antigen presentation deficiency, mesenchymal differentiation, and resistance to immunotherapy in the murine syngeneic CT2A tumor model.” [Link](https://doi.org/10.3389/fimmu.2023.1297932)
11. Yadav et al. 2014, Nature 515:572–6. “Predicting immunogenic tumour mutations by combining mass spectrometry and exome sequencing.” Exome and transcriptome sequencing with mass spectrometry in two murine tumor models identified >1,300 amino acid changes and mutant MHCI neoepitopes whose vaccination yielded therapeutic T-cell responses. [Link](https://doi.org/10.1038/nature14001)
12. Lee et al. 2019, JCI Insight. “Mutational landscape in genetically engineered, carcinogen-induced, and radiation-induced mouse sarcoma.” Mouse soft tissue sarcomas induced with methylcholanthrene carried many mutations, predominantly G-to-T transversions (C-to-A on the opposite strand). [Link](https://doi.org/10.1172/jci.insight.128698)
13. Polak et al. 2015, Nature. “Cell-of-origin chromatin organization shapes the mutational landscape of cancer.” In human cancers, local mutation density was best predicted by epigenomic features of the likely cell type of origin, which could be identified from the distribution of mutations. [Link](https://doi.org/10.1038/nature14221)
14. Hos et al. 2019, OncoImmunology. “Identification of a neo-epitope dominating endogenous CD8 T cell responses to MC-38 colorectal cancer.” A peptide from mutated *Rpl18* strongly dominated the CD8 T cell response of mice to one MC38 stock, compared with a known mutant peptide from *Adpgk*. [Link](https://doi.org/10.1080/2162402x.2019.1673125)
15. Laumont et al. 2018, Science Translational Medicine. “Noncoding regions are the main source of targetable tumor-specific antigens.” In mice vaccinated with tumor-specific antigens, the strength of antitumor responses was influenced by antigen expression and by the frequency of responsive T cells before immunization. [Link](https://doi.org/10.1126/scitranslmed.aau5516)

## Related conjectures

- [252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1](../../08-animals-and-humans/252-pd-1-loss-in-wild-mammals/conjecture.md)
- [229. Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice](../../08-animals-and-humans/229-frogs-that-may-lack-brca1/conjecture.md)
- [87. An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas](../../02-gene-editors/087-sequence-specific-mutations-in-banana/conjecture.md)
- [305. A retrocopy in paternally cloned ants may derive from maternal mRNA of another species](../../06-mobile-dna/305-retrocopy-in-cloned-ants/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Public samples of the mouse cancer line MC38 may derive from at least four unrelated tumors (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/290

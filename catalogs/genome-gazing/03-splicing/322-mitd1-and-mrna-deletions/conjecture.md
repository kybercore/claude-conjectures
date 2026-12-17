---
id: 322
title: "The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Invertebrates", "Vertebrates", "Humans", "RNA editing", "RNA processing", "DNA/RNA binding", "RNA editing and modification", "Splicing and RNA processing", "DNA-binding and RNA-binding proteins", "Nucleases", "Mammals", "RNA biology", "Molecular evolution", "mRNA deletion junctions", "ESCRT-III", "PLD-like fold", "Human cells, amniotes, hens, cattle, fruit flies", "Animals", "Genes and RNA", "Proteins", "Evolution", "RNA reads", "Genomes"]
related: [26, 113, 144, 88]
version: 1
released_at: "2026-12-17T16:22:13Z"
source: "https://conjectures.claude.com/genome-gazing/322"
---

# 322. The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells

## Teaser

These rare deletions decreased after *MITD1* knockdown in one experiment, and they are also less frequent in cattle and hens that carry certain *MITD1* variants.

## Significance if true

Animal mRNAs occasionally carry deletions that conventional splicing does not explain, as though the RNA had been cut and resealed. If the conjecture is correct, MITD1, a protein that binds the membrane-remodeling complex ESCRT-III during cell division, would have a role in cutting mRNA. A single experiment suggests that one class of these deletions may depend on MITD1 in human T24 bladder cancer cells. MITD1 could select the cut sites, either by cleaving the RNA directly or by guiding a nuclease. A protein that helps cells to divide would then also alter their mRNAs.

## Summary

Some mRNA deletions are made by cutting and resealing [1][2], as in the unconventional splicing of *XBP1* [3], but the origin of many others is unclear [4][5]. MITD1 is not known to cut RNA, although its phospholipase D-like domain [6][7] has a proposed catalytic site that resembles one in a predicted bacterial nuclease [8]. RNA-seq data now link MITD1 to a rare class of deletions, termed scars, that share a sequence motif at their inferred cut sites (Fig. 1a). *MITD1* variants were associated with fewer scars in cattle and hens (Fig. 1c), and with fewer deletions in a fly noncoding RNA. More directly, each of three *MITD1* siRNAs reduced scars in one unreplicated experiment with human T24 cells. The knockdown cells had an estimated 8.5–17.5 scars per million reads from a gene panel, compared with 161 with control siRNA and 70 without transfection (Fig. 1b). In T24 cells, scar formation may thus depend on MITD1 (Fig. 1b, c).

![MITD1, a protein of dividing cells, is proposed to select two cuts in an mRNA that is resealed as a scar, and bars show fewer scars in human T24 cells given MITD1 siRNAs and in cattle and hens with MITD1 variants.](figures/figure.svg)

**Fig. 1.** Rare mRNA deletions, termed scars, may depend on the cytokinesis protein MITD1 in human T24 bladder cancer cells. (a) MITD1 may select cut sites. MITD1, or a nuclease it guides, could cut mRNA after G or U and before A or C (the shared motif), and resealing would leave a scar. Less MITD1 would mean fewer cuts. Solid lines mark observations, and dashed lines mark proposed steps. (b) In one unreplicated experiment (one sample per bar), mycoplasma-positive T24 cells treated with *MITD1* siRNAs 1, 2, and 3 had an estimated 15.7, 8.5, and 17.5 scars per million RNA-seq reads from a gene panel. By comparison, cells given control siRNA, which does not target *MITD1*, had 161, and untransfected cells had 70. (c) Bars compare scar rates in carriers of *MITD1* missense variants with rates in noncarriers (set to 1). The rate ratio was 0.67 per Lys247Gln copy in cattle blood, and hens homozygous for Asp213Asn had four- to fivefold fewer scars in gut RNA (shown at 0.25). The hen bars show 349 of 653 hens, omitting heterozygotes.

## Outcome

_None._

## Evidence

### E1. In bulk RNA-seq from one experiment in human T24 cells, each of three *MITD1* siRNAs reduced a rare class of mRNA deletions, termed scars.

Deletions away from splice sites were counted as scars if the inferred cut at each end lay after G or U and before A or C (the scar motif). In T24 bladder cancer cells, a panel of genes yielded an estimated 161 scars per million reads with control siRNA and 70 without transfection. The *MITD1* siRNAs, which left about 20–40% of their target mRNA, reduced the rate to 8.5–17.5 scars per million (Fig. 2a, b). A separate count of exact junctions on 38 mRNAs gave 5–12 scars in each knockdown sample, compared with 75 and 39 in the controls (another program, on about 220 mRNAs, gave 1–2 compared with 20 and 11). This decrease extended to a further 462 genes in the same samples and was larger than in any of 43 other treatment groups. Outside these groups, however, four K562 knockdowns of other genes, which shared one control, left about 10–30% of scars, with little change in *MITD1* mRNA (SRP013565). By contrast, the scar rate rose over 30-fold in K562 cells after CRISPR interference against IST1 and VPS4A, components of the ESCRT machinery with which MITD1 associates. Two controls addressed whether scars are artifacts of template switching during cDNA synthesis. First, spike-in RNAs added to other samples before extraction gave only 28 scar reads, compared with about 23,300 expected from the scar rate in mRNAs. Second, direct RNA sequencing, which bypasses cDNA, still detected scars in K562 cells (388 scars, compared with 111 deletions with a control motif). These controls argue against template switching on intact RNA, and the siRNA results suggest that scar formation in T24 cells depends on MITD1.

![Beside an mRNA that loses the segment between two motif sites to leave a scar, five bars show far lower estimated scar rates in T24 cells with each of three MITD1 siRNAs (15.7, 8.5 and 17.5 per million reads) than in untransfected cells (70) or with control siRNA (161).](figures/ev-knockdown-chart.svg)

**Fig. 2.** In one experiment, each of three *MITD1* siRNAs reduced mRNA deletions termed scars in human T24 bladder cancer cells. (a) Scars lie away from splice sites, and both inferred cuts fall after G or U and before A or C. (b) Each bar gives estimated scars per million RNA-seq reads from a gene panel in one mycoplasma-positive sample. Rates were 70 in untransfected cells and 161 with a control siRNA not targeting *MITD1*, compared with 15.7, 8.5, and 17.5 with *MITD1* siRNAs 1, 2, and 3, respectively.

**Limitations.** The decrease could reflect off-target siRNA effects or mycoplasma nucleases, because rescue was untested and each condition was one mycoplasma-positive sample. CRISPR interference against *MITD1* did not significantly reduce scars in K562 cells (7 versus 9.0 expected without an effect).

- **Data:** T24 siRNA RNA-seq (D1); K562 Perturb-seq; Cell line RNA-seq
- **Inputs:** Bulk RNA-seq of five T24 samples (SRP278535) and genome-wide CRISPR interference (CRISPRi) Perturb-seq of K562 cells (Replogle 2022). RNA-seq of SW480 cells (SRP511028), other human cell lines (SRP400698, SRP657401, DRP019574, SRP351457 and SRP589515) and 43 other treatment groups. RNA-seq of mouse perturbations, including about 30 that halved *Mitd1* mRNA without altering interferon genes. ERCC spike-in reads from 51 libraries of engineered mRNA-exporting particles (SRP576915). SG-NEx direct RNA reads of K562 (ERR6053089–ERR6053092), A549 and HepG2 cells, with HCT116 cells for comparison, and direct cDNA reads of K562 cells (ERR6053084–ERR6053088).
- **Method:** A custom program searched reads for deletions that lay within one transcript and away from splice sites. Scars had to match the motif and have 0–2 nucleotides of microhomology (0–1 in the deeper CRISPRi, spike-in and direct RNA reads), and rates were compared at a single read length. The five T24 panel rates were estimated with a mixture model that apportioned all junctions with 0–2 shared nucleotides among sequence classes. Counting only junctions with the motif gave 13.9, 7.7, and 12.8 versus 117 and 47 per million (8- to 15-fold and 3- to 6-fold lower). The 462 genes outside the panel were searched with a second program, which excluded junctions found in the genome or in known transcripts. The expected spike-in count for each library was its scar rate in host mRNA multiplied by its number of spike-in read positions. A related motif served as the control motif in direct RNA reads. Predictions for the siRNA and CRISPRi data were specified in advance.
- **Outputs:** Scar sites per million gene-panel reads, with each site counted once per run. Fraction of *MITD1* mRNA left in each sample. Observed and expected scar counts in CRISPRi cells and spike-ins.

### E2. Fly RNA-seq shows that stocks with little *MITD1* mRNA almost entirely lack deletions in one long noncoding RNA, extending the association to whole animals.

Several laboratory stocks of *Drosophila* carry a retrotransposon in the first intron of the fly *MITD1* gene (*CG14985*). Homozygotes retain a median of about 9% of the spliced mRNA, so these low-*MITD1* flies allow the effect of MITD1 loss to be tested without siRNAs. The test used the long noncoding RNA *CR34335*, whose deletions lack the mammalian scar motif and were therefore counted regardless of sequence. In flies of other genotypes, 153 of 85,347 *CR34335* reads contained a deletion. At this rate, about 22 of the 12,433 reads from three low-*MITD1* libraries should have contained one, but none did. This deficit recurred in data from a second laboratory, and deletions decreased by a median of about 100-fold across nine projects (range 11-fold to over 600-fold). Low-*MITD1* flies also had at least fourfold fewer circular RNA junctions away from splice sites (canonical back-splices were excluded). At these junctions, an mRNA segment appears to have been cut out and closed into a circle. In a separate set of 197 inbred lines of the *Drosophila* Genetic Reference Panel, differences in the nucleotides flanking these cuts (the cut-site preference) mapped to *MITD1* coding changes, an association that persisted in a blinded check. The fly *MITD1* locus is thus associated with both the frequency of deletions in *CR34335* and the cut-site preference at circular RNA junctions.

**Limitations.** A variant in a linked gene could explain the decrease in deletions, because all low-*MITD1* stocks share one haplotype. Deletion frequency in the single RNA tested varied 40-fold even among wild-type tissues and stocks.

- **Data:** Fly RNA-seq (D6); RNA-seq of Drosophila Genetic Reference Panel (DGRP) lines
- **Inputs:** *CR34335* reads from nine RNA-seq projects (PRJNA1128524, PRJNA705972, PRJNA1128523, PRJNA1205747, PRJNA714408, PRJNA1334286, PRJNA683611, PRJNA1214383 and PRJEB102479). Further RNA-seq for circular RNA junctions and gene expression (PRJNA1513022, PRJNA1401752, PRJNA853323, PRJNA275434, PRJNA1194123, SRP068959 and SRP292841). RNA-seq of 197 DGRP lines (PRJNA733560). Stocks with the insertion, a full-length 412 element, include VK31, VK33, ZH-86Fb, MTD-Gal4 and many *y w* stocks.
- **Method:** A custom program counted deletion junctions in *CR34335*, and the rate in other flies gave the count expected in stocks with the insertion. In the inbred lines, variation in the fly cut-site motif (U at position −2 from the inferred cut) was mapped against variants called from the same reads, followed by a blinded check of the association.
- **Outputs:** Deletion-containing and total *CR34335* reads in each group of flies. Fraction of *MITD1* mRNA left in stocks with the insertion. Cut-site nucleotides in each inbred line.

### E3. RNA-seq of cattle and hens shows that natural *MITD1* missense alleles are also associated with fewer scars and, in hens, with a shifted cut-site preference.

In cattle, the *MITD1* allele Lys247Gln (human numbering) was first associated with fewer scars in 203 cows and was then retested in 127 blood samples from four other studies. In this retest, the scar rate fell by about a third with each copy of the allele (rate ratio 0.67, 95% interval 0.57–0.80; Fig. 3a). This effect was larger than in any of 10,000 permutations and did not extend to control junctions, which are deletions without the scar motif (ratio 1.05). In hens, a blinded genome-wide scan of 393 birds mapped the scar rate to a 24-kb window containing *MITD1* (LOD score 11.6, threshold 7.0). Among 653 hens of the same flock, homozygotes for the *MITD1* allele Asp213Asn had four- to fivefold fewer scars in gut RNA than noncarriers, whereas *MITD1* mRNA and control junctions were unchanged. Hens with this allele also had a larger share of cuts after A instead of the usual G or U, so the decrease was smaller (about threefold) when cuts after any nucleotide were counted. This shift in preference suggests that the MITD1 protein takes part in selecting the cut site (Figs. 1a, 3b).

![Paired columns show that scars drop by about a third per MITD1 Lys247Gln copy in cattle and four- to fivefold in Asp213Asn homozygous hens while control junctions stay near the noncarrier level, and two cut mRNAs contrast the usual site after G or U with the site after A, whose share rises in carrier hens.](figures/ev-alleles-chart.svg)

**Fig. 3.** *MITD1* missense alleles are associated with fewer scars, which are mRNA deletions sharing a motif at their inferred cut sites. (a) Bars show rates of control junctions (deletions without the motif) and scars relative to noncarriers. In cattle blood, rate ratios per Lys247Gln copy are 1.05 for control junctions and 0.67 for scars (95% interval 0.57–0.80). In the gut of Asp213Asn homozygous hens, the corresponding bars mark no change (1) and a fourfold decrease (0.25). (b) In an exploratory analysis, hens carrying Asp213Asn have proportionally more cuts after A than noncarriers, whose cuts usually follow G or U.

**Limitations.** The lower scar rates could reflect linked variants, including those in the neighboring gene *MRPL30*. The association was not confirmed in one of four cattle studies, nor in deer mice, broilers, pigs, rats or ducks.

- **Data:** Hen RNA-seq (D4); Cattle blood RNA-seq (D5); Zebu RNA-seq
- **Inputs:** Blood RNA-seq from 203 cows (SRP726461) and from 127 further cattle samples (40 in SRP659851, 40 in SRP683619, 31 in SRP744228 and 16 in SRP694078). Gut RNA-seq from 653 hens (SRP490144), including the 393 birds of the scan. Further RNA-seq from zebu (46 runs in ERP157054) and chicken bursa (SRP581546 and SRP462044).
- **Method:** A custom program counted scars. In cattle, the effect per allele copy was tested against 10,000 permutations within studies. In hens, the scar rate was mapped blind across the genome, with a LOD threshold of 7.0. In an exploratory analysis, the nucleotides on each side of the inferred cuts were tallied by genotype.
- **Outputs:** Scar rate and cut-site nucleotide frequencies for each genotype. Rate ratio per allele copy for cattle scars and control junctions. LOD score for each chicken locus.

### E4. Cross-species RNA-seq and protein alignments further show that, in most amniotes examined, the nucleotide after the cut varies with MITD1 residue 127.

The nucleotide after the inferred cut is A or C in human scars but mostly A in mouse scars. Near its putative active site, MITD1 also differs between the two species at one loop and five residues, one of which (residue 127) is histidine in humans and glutamine in mice. Across 21 mammals and birds, species with histidine shared the human preference, and those with glutamine (and chicken, with asparagine) shared the mouse preference, although the preference in cattle was mixed (Fig. 4a). In a separate and mostly blinded analysis, the preference at circular RNA junctions correctly predicted residue 127 in 24 of 25 vertebrates, not counting five that lacked part of the motif. However, related species share many residues by descent, so residue 127 was also compared with 2.57 million positions across the proteomes of 52 amniotes. It ranked first in predicting the preference of each of 33 clades from the other clades (correct for 95% of clades). This score narrowly exceeded the best obtained by chance (92%) in 2,000 random histories, in which switches in preference were placed randomly on the species tree (Fig. 4b). In this set of species, the association is consistent with a role for residue 127 in selecting the nucleotide after the cut.

![A drawing pairs human MITD1 His127 with A or C after the inferred cut and mouse Gln127 with mostly A, as across 21 mammals and birds apart from a mixed preference in cattle, beside columns in which residue 127 (95% of clades predicted) just tops the best chance score (92%).](figures/ev-species-chart.svg)

**Fig. 4.** In most amniotes examined, the nucleotide preferred after the inferred mRNA cut varies with MITD1 residue 127. (a) Species with histidine (His127) prefer A or C, whereas those with glutamine (Gln127) mostly prefer A. (b) Bars show the percentage of clades (33 observed, 31–35 in the random histories) whose preference was correctly predicted from the other clades. Residue 127 (95%) narrowly exceeds the best by chance (92%), the top score of any protein position in 2,000 histories that place preference switches randomly on the species tree. However, residue 127 did not exceed chance among the 29 amniotes chosen independently of that residue (not shown).

**Limitations.** Residue 127 could track the nucleotide preference through shared ancestry alone. Its predictive score among the 29 amniotes chosen independently of this residue was matched or exceeded in 147 of 200 random evolutionary histories.

- **Data:** Amniote RNA-seq (D2); Amniote genome assemblies (D3); Amniote species tree
- **Inputs:** RNA-seq from 21 mammals and birds, including deer and cow (DRP020215). RefSeq and GenBank proteomes for 51 amniotes (red and white-tailed deer standing for sika and mule deer) and the human Swiss-Prot proteome, as of October 22, 2026 (2,567,829 variable positions, 33 clades and 11 switches in preference), and for a subset of 29 species (2,198,535 positions, 15 clades and 5 switches).
- **Method:** The five residues and one loop were specified in advance as candidates, from the human and mouse proteins. A custom program identified cut-site nucleotides, and five of the 21 species were classified post hoc. Each aligned position in the 52 amniotes was scored by leave-one-clade-out prediction and compared with the best positions in 2,000 random histories that had the same number of switches.
- **Outputs:** Preferred nucleotide after the cut and amino acid at position 127 in each species. Fraction of clades predicted by each aligned position. Best score in each random history.

## Validation

_None._

## Follow-ups

*If a class of mRNA deletions in human T24 cells depends on MITD1…*

### Q1. Does MITD1 restrict flaviviruses partly by directing cuts in their RNA?

Many RNA viruses replicate inside membrane compartments, so a defense that cuts RNA at those membranes could reach a sheltered target. Flaviviruses recruit membrane-remodeling ESCRT proteins to their replication sites [9], and human MITD1 inhibits flavivirus replication by sequestering ESCRT-III subunits [10]. The mRNA deletions are proposed to arise at cut sites that MITD1 selects, so its binding to ESCRT-III might bring that activity to viral RNA. An answer could show whether the deletions are by-products of an antiviral defense.

### Q2. Are the deletions rare errors of a repair pathway that seamlessly reseals most MITD1-dependent cuts?

If cells routinely mend cut mRNAs, a message’s lifetime depends on repair as well as decay. Deletions record only events that remove sequence, so single MITD1-dependent cuts may be far more common yet leave no trace if resealed. Human cells can repair engineered breaks in transcripts [1] and have two candidate ligases: RTCB reseals *XBP1* mRNA [11], and RLIG1 appears to maintain RNA integrity under oxidative stress [12]. An answer could show how much cutting goes unseen, and which ligase reverses it.

## Data sources

### D1. T24 siRNA RNA-seq

Human T24 bladder cancer cells with three *MITD1* siRNAs, control siRNA, and untransfected

- [SRP278535](https://www.ncbi.nlm.nih.gov/sra/?term=SRP278535)

### D2. Amniote RNA-seq

Tissues and cell lines of mammals and birds for cut-site nucleotides

- [DRP020215](https://www.ncbi.nlm.nih.gov/sra/?term=DRP020215)

### D3. Amniote genome assemblies

RefSeq and GenBank assemblies, e.g., rhesus, mouse, rat, and bats, for MITD1 residue 127

- [GCF_049350105.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049350105.2/)
- [GCF_000001635.27](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001635.27/)
- [GCF_036323735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036323735.1/)
- [GCF_000147115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000147115.1/)
- [GCA_964194185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964194185.1/)

### D4. Hen RNA-seq

Duodenum of Rhode Island Red hens, broiler and Leghorn *Gallus gallus* gut

- [SRP490144](https://www.ncbi.nlm.nih.gov/sra/?term=SRP490144)
- [SRP529646](https://www.ncbi.nlm.nih.gov/sra/?term=SRP529646)
- [SRP643172](https://www.ncbi.nlm.nih.gov/sra/?term=SRP643172)
- [SRP692925](https://www.ncbi.nlm.nih.gov/sra/?term=SRP692925)

### D5. Cattle blood RNA-seq

Blood of *Bos taurus* from four studies, 127 samples

- [SRP659851](https://www.ncbi.nlm.nih.gov/sra/?term=SRP659851)
- [SRP683619](https://www.ncbi.nlm.nih.gov/sra/?term=SRP683619)
- [SRP744228](https://www.ncbi.nlm.nih.gov/sra/?term=SRP744228)
- [SRP694078](https://www.ncbi.nlm.nih.gov/sra/?term=SRP694078)

### D6. Fly RNA-seq

*Drosophila melanogaster* stocks with and without an insertion in *MITD1*

- [PRJNA1513022](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513022)
- [PRJNA1401752](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1401752)
- [PRJNA853323](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA853323)
- [PRJNA714408](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA714408)
- [PRJNA1128524](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1128524)
- [PRJNA1334286](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1334286)
- [PRJNA275434](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA275434)
- [PRJNA1194123](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1194123)
- [SRP068959](https://www.ncbi.nlm.nih.gov/sra/?term=SRP068959)
- [SRP292841](https://www.ncbi.nlm.nih.gov/sra/?term=SRP292841)
- [PRJNA705972](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA705972)
- [PRJNA733560](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA733560)

## References

1. Nemudraia et al. 2024, Science. “Repair of CRISPR-guided RNA breaks enables site-specific RNA excision in human cells.” Site-specific RNA breaks made by type III CRISPR-Csm complexes were repaired in human cells, yielding programmable deletions in transcripts. [Link](https://doi.org/10.1126/science.adk5518)
2. Asanović & Martinez 2026, Cell Mol Life Sci. “Enzymology of the metazoan tRNA ligase complex: a lifetime in cycles.” This review of the metazoan tRNA ligase complex described SOS splicing as transposon excision from mRNAs by unknown endonucleases followed by RTCB-mediated ligation into functional transcripts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13247085/)
3. Le Thomas et al. 2021, Nature Communications. “Decoding non-canonical mRNA decay by the endoplasmic-reticulum stress sensor IRE1α.” Recombinant human IRE1α kinase-endoribonuclease excised the 26-nt *XBP1u* intron at two stem-loop endomotifs, with RtcB exon ligation described from prior work; phospho-oligomers also degraded endomotif-lacking mRNAs. [Link](https://doi.org/10.1038/s41467-021-27597-7)
4. Abebrese et al. 2017, PLoS ONE. “Identification of human short introns.” Screening human cell-line RNA-Seq data identified thousands of putative 10–70-nucleotide introns in mRNAs and lncRNAs, many non-canonical and enriched for IRE1 cleavage motifs. [Link](https://doi.org/10.1371/journal.pone.0175393)
5. Panteleev et al. 2020, bioRxiv. “Translate the untranslated: excising as a novel post-splicing event.” Studying human *CIRBP* mRNA processing, the preprint described low-accuracy post-splicing deletions of variable-length regions, implicating U-rich stretches and their binding proteins. [Link](https://doi.org/10.1101/2020.02.07.938738)
6. Hadders et al. 2012, Proceedings of the National Academy of Sciences. “ESCRT-III binding protein MITD1 is involved in cytokinesis and has an unanticipated PLD fold that binds membranes.” Crystal structures showed dimeric MITD1 with an N-terminal MIT domain binding ESCRT-III and an unanticipated C-terminal phospholipase D-like domain that bound membranes. [Link](https://doi.org/10.1073/pnas.1206839109)
7. Dong et al. 2022, Cells. “Pan-Cancer Analysis of the Prognostic and Immunotherapeutic Value of MITD1.” This pan-cancer analysis of MITD1 noted, citing earlier work, that its C-terminal phospholipase D-like domain might confer catalytic activity, and found overexpression reduced breast cancer cell proliferation. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9600621/)
8. Li et al. 2025, Nucleic Acids Research. “Unveiling the multifaceted domain polymorphism of the Menshen antiphage system.” Likened the catalytic site of a predicted bacterial nuclease domain to MITD1’s and raised the hypothesis that MITD1 is an enzyme. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12065111/)
9. Tabata et al. 2016, Cell Reports. “Unique Requirement for ESCRT Factors in Flavivirus Particle Formation on the Endoplasmic Reticulum.” Several ESCRT proteins were recruited to flavivirus replication sites on the endoplasmic reticulum, and depleting specific ones sharply reduced release of dengue and Japanese encephalitis viruses. [Link](https://doi.org/10.1016/j.celrep.2016.07.068)
10. Zoladek et al. 2025, Proceedings of the National Academy of Sciences. “MITD1 is a brain-specific interferon-inducible factor that inhibits flavivirus replication.” Human MITD1 inhibited flavivirus RNA replication by sequestering specific ESCRT-III proteins and was essential for the anti-flavivirus activity of type I interferon in human microglial-like cells. [Link](https://doi.org/10.1073/pnas.2502064122)
11. Moncan et al. 2023, Cellular and Molecular Life Sciences. “Insights into the structure and function of the RNA ligase RtcB.” A review described RTCB as a human RNA ligase whose activity is essential for *XBP1* splicing and for the maturation of specific intron-containing tRNAs. [Link](https://doi.org/10.1007/s00018-023-05001-5)
12. Schlor et al. 2025, Chemical Science. “Potent inhibitors of the human RNA ligase Rlig1 highlights its role in RNA integrity maintenance under oxidative cellular stress.” Human HEK293 cells deficient in RLIG1, which joins 5′-phosphate to 3′-hydroxyl RNA ends, showed reduced viability and RNA integrity under oxidative stress, suggesting a role in RNA repair. [Link](https://doi.org/10.1039/d4sc06542e)

## Related conjectures

- [26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L](../../04-central-dogma/026-possible-religation-of-cleaved-mrnas/conjecture.md)
- [113. The parasitic worm *Neoechinorhynchus agilis* may remove hairpin-forming introns from its mRNAs without the spliceosome](../../03-splicing/113-hairpin-introns-in-a-parasitic-worm/conjecture.md)
- [144. Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes](../../03-splicing/144-chimeric-hsp70-rnas/conjecture.md)
- [88. A caddisfly may trans-splice noncoding RNAs onto mRNAs from many Z-linked genes, almost exclusively in males](../../03-splicing/088-caddisfly-trans-splicing/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/322

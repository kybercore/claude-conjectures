---
id: 38
title: "Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Gene evolution", "Immunity and defense", "Gene gain and loss", "Immunity", "Gene loss", "Immunology", "Evolution", "MHC class I", "CD8 T cells", "B2M", "Hummingbirds (Trochilidae); swifts as outgroup", "Animals", "Genes and RNA", "Genomes", "DNA reads", "RNA reads"]
related: [14, 252, 111, 289]
version: 3
released_at: "2026-12-17T16:19:10Z"
source: "https://conjectures.claude.com/genome-gazing/38"
---

# 38. Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells

## Teaser

Hummingbirds would be the first land vertebrates known to naturally lack a major defense against pathogens and abnormal cells.

## Significance if true

In nearly all vertebrates, cells display short peptides from their cytosolic proteins on major histocompatibility complex (MHC) class I molecules; in a virus-infected cell, the viral peptides among them let CD8 T cells recognize and kill it. This pathway is so widely conserved that the only wild vertebrates known to lack class I or CD8 are certain fishes. If the conjecture is correct, hummingbirds would lack both, while retaining the class II pathway that serves CD4 helper T cells. A major defense against pathogens and abnormal cells would thus be dispensable even for some land vertebrates.

## Summary

Antigen presentation by MHC class I normally requires the subunit β2-microglobulin (B2M) and relies largely on the peptide transporter TAP. This pathway has degenerated in some anglerfishes, which have lost nearly all class I genes and the T cell coreceptor CD8 [1]. A lanternfish and a codlet lack U-lineage class I genes and both *CD8* genes [2]. A genome survey did not retrieve class I or II genes from Anna’s hummingbird but did not propose a loss [3]. Genome assemblies now show that genes of the class I pathway were disrupted in the hummingbird ancestor. Unlike the closely related swifts, eight hummingbird species share a frameshifting deletion in *B2M* and disabling deletions in both *CD8* genes (Fig. 1a, b). Their assemblies also lack detectable class I and TAP genes. Likewise, one search of spleen RNA-seq data did not find any class I reads in two Anna’s hummingbirds (compared with 20,057 in a swift, whose own sequences were the queries), although both hummingbirds expressed MHC class II. Hummingbirds may thus have lived for over 20 million years without class I presentation and, by inference from the genes, without CD8 T cells.

![In swifts, intact genes let an infected cell present viral peptides to a CD8 T cell, whereas in hummingbirds the genes are broken or not found and the pathway is an empty dashed outline, above bars that show B2M and CD8, but not class II, disrupted in hummingbirds, and class I mRNA in other birds but intact mRNA in none of 72 hummingbird libraries.](figures/figure.svg)

**Fig. 1.** Hummingbirds may lack major histocompatibility complex (MHC) class I presentation and CD8 T cells. (a) Swifts, close relatives of hummingbirds, retain the pathway in which the transporter TAP supplies viral peptides to class I, which, with β2-microglobulin (B2M), presents them to CD8 T cells. Eight of eight hummingbird species share deletions in *B2M*, *CD8A*, and *CD8B*. Solid outlines mark seen or known components, and dashed outlines mark those undetected or proposed absent. (b) Each of these three genes is disrupted in 8 of 8 hummingbird species, although a second mutation restores the *B2M* reading frame in three further species. Control genes (*CD4* and class II pathway genes, complete or partial sequences) are disrupted in none of 14–26 species per gene (14 for *CD4*). (c) RNA-seq detected class I mRNA (intactness not scored) in the positive controls (30 of 30 swift libraries and fibroblasts from 52 of 52 other bird species) but intact mRNA in 0 of 72 hummingbird libraries, excluding apparent contaminants.

## Outcome

_None._

## Evidence

### E1. Genome assemblies of eight hummingbird species share ancestral disruptions in *B2M*, *CD8A*, and *CD8B* and lack detectable class I and TAP genes.

Alignment to a close relative, the common swift, revealed the same frameshifting 5-base deletion in *B2M* exon 2 of all eight hummingbird species (Fig. 1b). All eight had also lost parts of both *CD8* genes: *CD8A* lacked the sequence encoding the hinge, half of the membrane anchor, and part of the immunoglobulin domain, whereas *CD8B* lacked a splice donor as well as the exons encoding the anchor and tail (Fig. 1b). These disruptions were absent from all outgroups examined but present even in members of the two earliest-branching hummingbird clades, the topazes and hermits, and therefore date to the hummingbird ancestor, over 20 million years ago. Although all seven assemblies of related birds contained the genes for class I itself and for TAP, these genes were not detected in any of 13 hummingbird assemblies, apart from one unresolved match. Nor were they found in the rearranged MHC of the ruby-throated hummingbird at three positions that they occupy in other birds (two of these positions lay in gapless sequence). By contrast, *CD4* and the class II pathway genes did not show any disabling mutation in complete or partial sequences from 14–26 hummingbird species per gene (14 for *CD4*; Fig. 1b). Thus, of the two MHC pathways, only class I appears to be disrupted.

**Limitations.** Absence from assemblies alone does not establish loss, because similar searches have missed expressed hummingbird genes [3]. Other class I-associated genes were not lost more than controls, and some remain under purifying selection.

- **Data:** Hummingbird genome assemblies (D1); Raw DNA reads (D2)
- **Inputs:** Twelve assemblies (13 for the class I and TAP search) represented eight species from four of the nine hummingbird clades. They included Anna’s hummingbird (GCF_003957555.1), the tourmaline sunangel (GCF_036169615.1), the ruby-throated hummingbird (GCA_023079485.1), the long-tailed hermit (GCA_023637945.2), and the black jacobin, a topaz (GCA_038090715.1). The common swift (GCF_020740795.1) was the reference, and eight or nine outgroups were examined per gene. Assemblies of four further species (GCA_055772915.1, GCA_055772935.1, GCA_982290565.1, GCA_982303525.1), including two sabrewings with a restored *B2M* frame, were used only for *B2M*, *CD8A*, and *CD8B*. Raw RNA and DNA reads extended the class II pathway sequences to 15–26 species per gene and the *CD4* sequences to 14. The age of the ancestor came from a dated phylogeny [4].
- **Method:** A custom program located each gene by its flanking genes, checked for assembly gaps, and aligned the swift’s exons with parasail. Disruptions were counted in the first 95% of each coding sequence, with *CD4*, *CD28*, and *LAG3* as intact controls. Class I and TAP genes were sought with potoo and chicken profiles and, in eight assemblies, with phmmer. Losses were counted among other class I-associated genes and among control genes, without blinding. The criteria for a disruption and the class II and *CD4* test were specified in advance, whereas the threshold for detecting an exon was exploratory.
- **Outputs:** For each gene and species, the exons found, the positions of disruptions, and whether the gene was intact or disabled; for each assembly, its class I and TAP matches.

### E2. Raw DNA reads show the *B2M* deletion in more species and do not reveal class I or TAP genes, apart from a few unresolved matches.

Because assemblies can contain errors, the *B2M* and *CD8* disruptions were also sought in raw reads. The *B2M* deletion, or a variant derived from it, was present in all 28 hummingbird species examined in reads, contigs, or assemblies (Fig. 2a), which rules out assembly errors for most clades. Reads likewise showed disruptions of both *CD8* genes in four species, including the giant hummingbird (in two others, the affected exons were not found). A separate concern is that bird assemblies often miss GC-rich genes [5], some of which can be recovered from reads [6]. Class I and TAP genes were therefore sought in the reads, using exons from related birds. In each of five swifts and a treeswift, this search retrieved 57–1,281 reads per gene (Fig. 2b). In six hummingbird species, by contrast, it detected class II but retrieved only one stray fragment of class I or TAP, which matched a cockatoo sequence (Fig. 2b); less stringent passes in two or three species added five single class I reads, mostly songbird-like or mammal-like. Falcons provided a second comparison, because their class I and TAP genes are also missing from assemblies but are present in reads. In reads from four hummingbirds, however, two conserved class I motifs were far rarer than expected from their frequency in falcons.

![B2M is intact in swifts but carries a deletion or a derived variant in 28 of 28 hummingbird species, and MHC class I and TAP exons retrieve 57 to 1,281 DNA reads per gene in each of five swifts and a treeswift but one stray fragment (two reads) across six hummingbird species, plus five reads in less stringent passes.](figures/ev-reads-chart.svg)

**Fig. 2.** Raw DNA reads show the hummingbird *B2M* deletion but only a few unresolved matches to MHC class I or TAP (peptide transporter) genes. (a) *B2M* is intact in swifts (control), whereas all 28 hummingbird species examined carry the deletion or a derived variant in reads, contigs, or assemblies. The reads shown are illustrative. (b) Five swifts and a treeswift (control) each yielded 57–1,281 reads per class I or TAP gene. Six hummingbird species together yielded one cockatoo-matching fragment (two reads), although class II (positive control) was detected. Only two of these hummingbird species had demonstrably adequate read depth.

**Limitations.** Class I and TAP genes could persist undetected if GC-rich or highly diverged. One low-depth search scored class I as present in the violet sabrewing hummingbird, although nearly all its matches appeared to be repeats.

- **Data:** Raw DNA reads (D2)
- **Inputs:** The disruptions were examined in runs from hummingbirds, including the violet sabrewing (ERR16016777) and chestnut-breasted coronet (ERR17581521), both with a restored *B2M* frame, and from swifts, including the little swift (ERR16930962). Error-rich reads from the rufous hummingbird (SRR35514044) were excluded. The exon search covered six hummingbird species from four clades (including SRR28714851 and SRR36303932), five swifts (ERR16929256, ERR16929413, ERR16929512, SRR934421 with SRR934422, and SRR11107810), a treeswift (SRR9946743, SRR9946753), and a frogmouth (SRR40509876, SRR40509872). Three falcons (SRR17439734, SRR17439738, SRR25728133) were compared with the long-tailed hermit (SRR17110471) and three other hummingbirds (DRR1036614, ERR16897675, SRR18289661). Runs DRR1036614, ERR16016777, and SRR36303932 are deposits of one violet sabrewing sample. Further runs came from a ruby-throated hummingbird (SRR18289649, SRR18289660), a sea eagle (ERR15996688), a European nightjar (ERR17875037), a swiftlet (SRR31886521), and a great tit (ERR16086167).
- **Method:** Reads or consensus sequences spanning each disruption were compared with the swift sequence. For the exon search, a custom program matched reads to exons of ten related species by paired 12-mers and local alignment, without blinding. For the falcon comparison, read pairs encoding each motif were counted and scaled to *BRD2*, with class II motifs and an antibody gene as positive controls. Of the two searches of translated reads, one compared reads from the long-tailed hermit (about 18-fold coverage) with other birds’ proteins in six frames, and the other covered 136 genes in five hummingbird species. Most criteria for the class I and TAP tests were specified in advance, although one class I test departed from its design. The choice of peptides in the falcon comparison, the alignment score for counting reads in the 136-gene search, the threshold for adequate read depth, and the assignment of matches to repeats or species were exploratory. The exclusion of error-rich rufous hummingbird reads was exploratory.
- **Outputs:** For each position, reads with the disruption, the swift sequence, or a third sequence; for each gene and species, reads above the score threshold; and for each read, its likely species of origin.

### E3. Bulk RNA-seq detects intact class I, TAP, *B2M*, and *CD8* mRNAs in a swift spleen but not in two Anna’s hummingbird spleens.

RNA-seq can reveal genes that an assembly misses, and both Anna’s hummingbird spleens contained intact mRNA for one such gene, *CD5*. For class I and TAP, however, one search of the raw data found thousands of reads in a swift spleen (20,057 for class I, 1,264 for *TAP1*, and 2,562 for *TAP2*) but did not find any in the two hummingbird spleens (Fig. 3a). Likewise, although the levels of control mRNAs predicted 8,000–20,000 *B2M* read pairs in each hummingbird, neither bird gave any spliced pairs or any pairs from exons 2 and 3 (Fig. 3a). For *CD8A* and *CD8B*, the swift had intact mRNAs, whereas the remnants of these genes in the two hummingbirds were weakly transcribed (*CD8B* at 5% and 9% of the swift’s normalized level) and sometimes aberrantly spliced (Fig. 3b). By contrast, both hummingbirds expressed class II, and they expressed its invariant chain (*CD74*) and the T cell markers *CD3E*, *CD4*, and *CD28* at 0.6–2 times the swift’s level (Fig. 3b). These markers indicate that the spleens contained T cells, even though intact *CD8* mRNA was not found.

![A swift spleen gives 1,264 to 20,411 reads each for MHC class I, TAP1, TAP2, and B2M, whereas two Anna’s hummingbird spleens give no class I or TAP reads and no spliced B2M pairs, and they transcribe the CD8B remnant at 5% and 9% of the swift’s level, against 60 to 200% for three T cell markers and CD74.](figures/ev-spleen-chart.svg)

**Fig. 3.** RNA-seq detected intact MHC class I pathway mRNAs in one swift spleen but not in two hummingbird spleens. (a) The swift gave 20,057 class I, 1,264 *TAP1*, 2,562 *TAP2*, and 20,411 *B2M* reads. Class I and TAP queries were swift sequences and could miss diverged mRNAs, and another search left class I unresolved in one hummingbird. (b) Hummingbirds expressed their disrupted *CD8B* gene (remnant) at 5% and 9% of the swift’s level after normalization to *CD3E*. They expressed the controls, which are T cell markers (*CD3E*, *CD4*, *CD28*) and the class II invariant chain (*CD74*), at 60–200% of the swift’s level.

**Limitations.** Class I and TAP mRNAs could have been missed if they are GC-rich, highly diverged, or induced only by interferon. The hummingbird spleen data also lacked reads for *MFSD5*, a gene not considered lost.

- **Data:** Spleen and organ RNA (D3)
- **Inputs:** Two adult Anna’s hummingbird spleens stored in RNAlater (SRR26486703 and SRR26486731, project PRJNA1031337) supplied 62 million read pairs in total. One snap-frozen spleen from a juvenile common swift (SRR26500052, project PRJNA1031644) was sequenced by the same group to a similar depth. Queries included *B2M* coding sequences and 4,350 proteins from other birds and crocodilians.
- **Method:** A gene was counted as found when contigs covered its protein at 55% identity or more. The charted counts came from one search of raw reads for exact 24-nucleotide matches, in which the class I and TAP queries were the swift’s own sequences. Such queries gave only 8 and 7 reads in the two hummingbirds for the retained MHC gene *SKIC2* (2,199 in the swift), so the zeros rest on searches with other birds’ sequences. A second search used reads translated in six frames. *B2M* read pairs were counted by paired 12-mers and scaled to four control mRNAs, and *CD8B* was normalized to *CD3E*. A GC-rich mRNA was considered well recovered if it reached one-third of the control level. The search of translated reads and the test of GC-rich mRNAs were specified in advance, and a third spleen with few lymphocyte mRNAs was excluded post hoc.
- **Outputs:** Contig depth and read pairs for each gene and spleen, the source gene of each pair, and the fraction of GC-rich mRNAs that were well recovered from each spleen.

### E4. Public RNA-seq libraries from more hummingbird tissues and species likewise do not yield intact *B2M* or class I mRNA, except for apparent contaminants.

Outside hummingbirds, *B2M* and class I mRNAs were found in all 30 swift libraries and in fibroblasts from each of 52 other bird species (Figs. 1c, 4a). In hummingbird libraries, by contrast, intact mRNA of hummingbird origin was not found for either *B2M* (75 libraries from 21 species) or class I (72 libraries from 19 species; Figs. 1c, 4a). The annotated *B2M* gene also lacked reads in reanalyzed data from nonlymphoid tissues of Anna’s hummingbird [7]. One hummingbird, a black-throated mango, did express spliced *B2M* in its liver (70- to 300-fold below the swift’s level), but all 15 reads spanning the ancestral deletion were frameshifted. Even in the gray-breasted sabrewing, a hummingbird in which a second mutation restores the *B2M* reading frame, the liver did not yield any exon 2 reads (about 11,000 reads were expected from a functional gene). An apparent exception was one library from a hermit hummingbird, which contained intact *B2M* mRNA and class I fragments. However, these sequences matched those of an antbird, a passerine (100% identity over *B2M* exons 1–2 and 97–100% for class I), which points to contamination (Fig. 4b).

![Bars show B2M and MHC class I mRNA in all 30 swift libraries and all 52 other bird species (both scored by looser rules) but intact hummingbird mRNA in 0 of 75 and 0 of 72 libraries, and a drawing links the intact B2M mRNA and class I fragments of one hermit hummingbird library to an antbird, the apparent contaminant.](figures/ev-libraries-chart.svg)

**Fig. 4.** Public RNA-seq libraries did not yield intact β2-microglobulin (*B2M*) or MHC class I mRNA of hummingbird origin. (a) Bars show the percentage of libraries or species containing each mRNA (half of the protein covered for swifts, any matching fragment for other birds, and intact mRNA excluding apparent contaminants for hummingbirds). Both mRNAs were found in the positive controls, which were swifts (close hummingbird relatives, 30 of 30 libraries) and fibroblasts from other birds (52 of 52 species). (b) One hermit hummingbird library contained intact *B2M* mRNA and class I fragments matching those of an antbird (100% identity over *B2M* exons 1–2 and 97–100% for class I). This match suggests contamination, which two tests did not confirm.

**Limitations.** Genuine class I mRNAs could have been missed, partly because some libraries underrepresented GC-rich transcripts. Intact *B2M* mRNA in one hummingbird library reached 6–16% of swift liver or spleen levels, more than expected from contamination.

- **Data:** Hummingbird liver RNA (D4); Bird fibroblast RNA (D5); Andean hummingbird RNA (D6); Spleen and organ RNA (D3); Raw DNA reads (D2)
- **Inputs:** The 75 libraries, 48 of them from Anna’s hummingbird, came from ten projects (including PRJNA543673, PRJNA599522, and PRJNA1031337). They included ruby-throated hummingbird fibroblasts (SRR35569315), the mango and sabrewing livers (SRR10852957, SRR10852850), and the hermit *Phaethornis malaris* (SRR9089445). Controls were the common swift, seven other relatives, and fibroblasts of 52 other birds (PRJNA1330895). The published counts [7] covered 119 libraries. Long RNA reads came from the livers of ruby-throated hummingbirds (SRR18289635, SRR18289655–SRR18289659) and chickens (SRR31429661, SRR31429662, SRR12888530–SRR12888533). The wider search included feather libraries (PRJNA1240680, SRR32817031), Allen’s hummingbird libraries (SRR29116050–SRR29116055), and others (SRR18289654, SRR26486712, SRR26486720, SRR18289650, SRR10852829, SRR10852987). Its matches were compared with hummingbird DNA reads (SRR943143, SRR943144, SRR31131941) and with assemblies (GCA_028646385.1, GCA_003676395.1, GCA_007760645.1, GCA_011762595.2, GCA_039906515.1) and libraries (SRR10852991, SRR10852975) of possible contaminating species.
- **Method:** A custom program aligned contigs to bird proteins, and a gene was counted as found when alignments of at least 55% identity covered at least half of its protein (in the 52 other birds, when one alignment reached 50% identity over at least 35 residues for *B2M* or 40 for class I). Sensitivity was tested on three distantly related birds and on GC-rich mRNAs. *B2M* reads were counted by paired 12-mers and scaled to control mRNAs. The wider search looked in raw reads for 12-residue sequences of other birds’ proteins, and matches were expected to stay below 10% of the *CD74* count. Sequences in the hermit library were compared with public antbird sequences, and their amounts were compared with predictions based mostly on the blood of one cotinga, which like the antbird is a suboscine passerine. The contig search of hummingbirds, swifts, and other relatives, the test on distant birds, and the 10% threshold were specified in advance, whereas the criteria for the 52 other birds (the *B2M* length was lowered from 50 to 35 residues after two species fell short), the tracing of reads, and the interpretation of the hermit library were exploratory.
- **Outputs:** For each library and gene, whether intact mRNA was detected, the contig depth, the number of read pairs, and the likely source species of each match.

## Validation

_None._

## Follow-ups

*If hummingbirds live without MHC class I antigen presentation and CD8 T cells…*

### Q1. Have hummingbirds evolved a form of MHC class II that does the job of class I?

Hummingbirds may reveal how an immune system with one MHC class tells infected cells from those that merely engulfed a virus. Class II usually displays engulfed proteins but can present an internally made Epstein–Barr virus antigen [8] and, in class I-deficient mice, guide CD4 killer cells [9]. Atlantic cod lost class II and multiplied its class I genes [10], and hummingbirds might have done the reverse. A widely expressed class II form reserved for internal antigens could show that the MHC’s division of labor evolved again within class II.

### Q2. Did losing class I leave hummingbird T cell receptor genes specialized for class II?

Losing an MHC class offers a natural test of how far T cell recognition is inherited rather than learned in the thymus. T cell receptors contact MHC partly through inherited V segments, whose use in adult mice varies with the MHC recognized [11]. Some mammals have lost an invariant receptor’s segment, apparently before losing its class I-like target [12], whereas hummingbirds, having lost the target first, would have had over 20 million years to shed or reshape segments suited to class I. Differences from swifts could reveal built-in rules for recognizing each class.

## Data sources

### D1. Hummingbird genome assemblies

NCBI assemblies of 12 hummingbird species, with the common swift and red-legged seriema for comparison. Five of the assemblies listed were produced by the Bird 10,000 Genomes (B10K) Project (Feng et al. 2020, Nature; GigaScience 15:giag045, 2026) and five by or for the Vertebrate Genomes Project (Rhie et al. 2021, Nature). The black jacobin assembly and a common swift assembly are described by Osipova et al. (2024, bioRxiv, doi 10.1101/2024.08.30.610474; since published in Science 391:eadt1522)

- [GCF_003957555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003957555.1/)
- [GCF_036169615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036169615.1/)
- [GCA_023637945.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023637945.2/)
- [GCA_038090715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038090715.1/)
- [GCA_023079485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023079485.1/)
- [GCA_043774175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043774175.1/)
- [GCA_054372455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054372455.1/)
- [GCA_013400995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013400995.1/)
- [GCA_000699085.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000699085.1/)
- [GCA_002021895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002021895.1/)
- [GCF_020740795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020740795.1/)
- [GCA_009819825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009819825.1/)
- [GCA_055772915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055772915.1/)
- [GCA_055772935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055772935.1/)
- [GCA_982290565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982290565.1/)
- [GCA_982303525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982303525.1/)

### D2. Raw DNA reads

SRA whole-genome runs of hummingbirds, swifts, a treeswift, three falcons, a frogmouth, a sea eagle, and a European nightjar (released by the Wellcome Sanger Institute’s Tree of Life programme, PRJEB44823). Several were produced and released by the Bird 10,000 Genomes (B10K) Project (GigaScience 15:giag045 and 15:giag078, 2026; Feng et al. 2020, Nature; Zhang et al. 2014, Science) and the Vertebrate Genomes Project

- [ERR16016777](https://www.ebi.ac.uk/ena/browser/view/ERR16016777)
- [ERR16897675](https://www.ebi.ac.uk/ena/browser/view/ERR16897675)
- [ERR17001183](https://www.ebi.ac.uk/ena/browser/view/ERR17001183)
- [SRR34656972](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656972)
- [SRR34656973](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656973)
- [SRR34656974](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34656974)
- [SRR17110471](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17110471)
- [SRR36303932](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36303932)
- [ERR16929256](https://www.ebi.ac.uk/ena/browser/view/ERR16929256)
- [ERR16930962](https://www.ebi.ac.uk/ena/browser/view/ERR16930962)
- [SRR31886521](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31886521)
- [SRR17439734](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17439734)
- [SRR17439738](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17439738)
- [SRR25728133](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25728133)
- [DRR1036614](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1036614)
- [SRR18289661](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18289661)
- [SRR40509876](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40509876)
- [SRR28714851](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28714851)
- [SRR35514044](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35514044)
- [ERR16929413](https://www.ebi.ac.uk/ena/browser/view/ERR16929413)
- [SRR934421](https://www.ncbi.nlm.nih.gov/sra/?term=SRR934421)
- [SRR934422](https://www.ncbi.nlm.nih.gov/sra/?term=SRR934422)
- [SRR9946743](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9946743)
- [SRR9946753](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9946753)
- [SRR11107810](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11107810)
- [ERR16929512](https://www.ebi.ac.uk/ena/browser/view/ERR16929512)
- [ERR15996688](https://www.ebi.ac.uk/ena/browser/view/ERR15996688)
- [SRR18289649](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18289649)
- [ERR17875037](https://www.ebi.ac.uk/ena/browser/view/ERR17875037)
- [SRR943143](https://www.ncbi.nlm.nih.gov/sra/?term=SRR943143)
- [SRR943144](https://www.ncbi.nlm.nih.gov/sra/?term=SRR943144)
- [ERR17581521](https://www.ebi.ac.uk/ena/browser/view/ERR17581521)
- [ERR17581529](https://www.ebi.ac.uk/ena/browser/view/ERR17581529)
- [ERR17981622](https://www.ebi.ac.uk/ena/browser/view/ERR17981622)
- [ERR17981676](https://www.ebi.ac.uk/ena/browser/view/ERR17981676)
- [ERR17001024](https://www.ebi.ac.uk/ena/browser/view/ERR17001024)
- [ERR17001082](https://www.ebi.ac.uk/ena/browser/view/ERR17001082)
- [SRR35608322](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35608322)
- [SRR38399049](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38399049)
- [SRR38399836](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38399836)
- [ERR17981783](https://www.ebi.ac.uk/ena/browser/view/ERR17981783)

### D3. Spleen and organ RNA

Organ RNA of Anna’s hummingbird (*Calypte anna*) and the common swift (*Apus apus*)

- [PRJNA1031337](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1031337)
- [PRJNA1031644](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1031644)
- [SRR26486703](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26486703)
- [SRR26486731](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26486731)
- [SRR26500052](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26500052)

### D4. Hummingbird liver RNA

Liver RNA of a black-throated mango and a gray-breasted sabrewing, among other hummingbirds

- [PRJNA599522](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA599522)
- [SRR10852957](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10852957)
- [SRR10852850](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10852850)
- [PRJNA811496](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA811496)

### D5. Bird fibroblast RNA

Cultured fibroblasts of 53 bird species, including the ruby-throated hummingbird

- [PRJNA1330895](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1330895)
- [SRR35569315](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35569315)

### D6. Andean hummingbird RNA

RNA of twelve Andean hummingbirds, including a hermit library

- [PRJNA543673](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA543673)
- [SRR9089445](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9089445)

## References

1. Isakov 2022, Life (a review; the primary report is Swann et al. 2020, Science, https://doi.org/10.1126/science.aaz9445). “Histocompatibility and Reproduction: Lessons from the Anglerfish.” Permanently attaching anglerfishes lacked functional *cd8α/cd8β* genes, and multi-male attaching species had lost functional *mhc1u* and nearly all other class I genes. [Link](https://doi.org/10.3390/life12010113)
2. Malmstrøm et al. 2016, Nature Genetics. “Evolution of the immune system influences speciation rates in teleost fishes.” Genome surveys of teleosts found that the lanternfish *Benthosema glaciale* and the codlet *Bregmaceros cantori* lack MHC class I U-lineage genes and both *cd8a* and *cd8b*, while the codlet keeps a few Z-lineage class I genes. [Link](https://doi.org/10.1038/ng.3645)
3. He et al. 2022, Frontiers in Genetics. “Reconstructing Macroevolutionary Patterns in Avian MHC Architecture With Genomic Data.” Retrieved zero MHC-I, IIA, and IIB copies for *Calypte anna* from its long-read genome, attributing undetected MHC-IIA genes in some species to insufficient genome coverage. [Link](https://doi.org/10.3389/fgene.2022.823686)
4. McGuire et al. 2014, Current Biology. “Molecular Phylogenetics and the Diversification of Hummingbirds.” A dated phylogeny of 284 hummingbird taxa placed the common ancestor of living hummingbirds at about 22 million years ago (20.3–24.7). [Link](https://doi.org/10.1016/j.cub.2014.03.016)
5. Huttener et al. 2021, BMC Ecology and Evolution. “Sequencing refractory regions in bird genomes are hotspots for accelerated protein evolution.” Across eight bird genomes including *Calypte anna*, “missing” vertebrate genes clustered in GC-rich regions, and chicken *SLC2A4*, *ALDOA*, *ENO3*, and *PYGM* proved present and expressed. [Link](https://doi.org/10.1186/s12862-021-01905-7)
6. Hron et al. 2015, Genome Biology. “Hidden genes in birds.” Several GC-rich genes reported missing in birds, including *LPPR2*, *MMP14*, *EPO*, and *EPOR*, were reconstructed in chicken from pooled raw sequencing reads despite sparse coverage. [Link](https://doi.org/10.1186/s13059-015-0724-z)
7. Kumar et al. 2026, bioRxiv. “Hummingbird torpor recapitulates key molecular signatures of hibernation without large-scale transcriptomic remodelling.” Torpor entry in *Calypte anna* involved limited transcriptomic change across seven tissues (1–4% of genes differentially expressed), with modestly lower expression of cell-cycle and repair genes but no global transcriptional or translational suppression at the mRNA level. [Link](https://doi.org/10.64898/2026.09.27.753529)
8. Paludan et al. 2004, Science. “Endogenous MHC Class II Processing of a Viral Nuclear Antigen After Autophagy.” Endogenous Epstein–Barr virus nuclear antigen 1 reached the class II pathway by autophagy, and inhibiting autophagy decreased its recognition by CD4 T cell clones. [Link](https://doi.org/10.1126/science.1104904)
9. Muller et al. 1992, Science. “LCMV-Specific, Class II-Restricted Cytotoxic T Cells in β2-Microglobulin-Deficient Mice.” Mice lacking β2-microglobulin responded to lymphocytic choriomeningitis virus with class II-restricted CD4 cytotoxic T cells, and many died of the disease. [Link](https://doi.org/10.1126/science.1347959)
10. Star et al. 2011, Nature. “The genome sequence of Atlantic cod reveals a unique immune system.” Atlantic cod had lost the genes for MHC class II, CD4, and the invariant chain, and had a highly expanded number of class I genes. [Link](https://doi.org/10.1038/nature10342)
11. Rowell et al. 2024, eLife. “Distinct T-cell receptor (TCR) gene segment usage and MHC-restriction between foetal and adult thymus.” In mouse CD4 and CD8 thymocytes, MHC restriction influenced the use of T cell receptor V regions, more strongly in young adults than in fetuses. [Link](https://doi.org/10.7554/elife.93493)
12. Boudinot et al. 2016, Proceedings of the National Academy of Sciences. “Restricting nonclassical MHC genes coevolve with TRAV genes used by innate-like T cells in mammals.” Among mammals, the receptor segment *TRAV1* was absent only from species lacking its class I-like target, MR1, suggesting that losing *TRAV1* relaxed selection on MR1. [Link](https://doi.org/10.1073/pnas.1600674113)

## Related conjectures

- [14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes](../../08-animals-and-humans/014-jerboas-that-may-lack-gamma-delta-t-cells/conjecture.md)
- [252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1](../../08-animals-and-humans/252-pd-1-loss-in-wild-mammals/conjecture.md)
- [111. Common hippos may make heavy-chain-only IgG antibodies that evolved independently of those in camelids](../../08-animals-and-humans/111-hippo-heavy-chain-only-antibodies/conjecture.md)
- [289. Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation](../../08-animals-and-humans/289-fishes-that-may-lack-lh/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/38

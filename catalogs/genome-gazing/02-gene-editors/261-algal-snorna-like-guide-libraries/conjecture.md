---
id: 261
title: "Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Protists and algae", "RNA editing", "RNA-guided systems", "Gene regulation", "Marine", "CRISPR", "RNA editing and modification", "Guide RNAs", "Noncoding RNA", "Algae", "RNA biology", "Genome evolution", "box C/D snoRNA", "guide RNA library", "Argonaute loss", "Tetraparma gracilis and Triparma columacea (Parmales, marine algae)", "Plants and algae", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads"]
related: [155, 24, 114, 31]
version: 1
released_at: "2026-12-17T16:21:35Z"
source: "https://conjectures.claude.com/genome-gazing/261"
---

# 261. Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae

## Teaser

Two marine algae without detectable Argonaute carry hundreds of copies of one snoRNA-like gene, whose hypervariable guides match certain mRNAs more often than chance predicts.

## Significance if true

Box C/D small nucleolar RNAs (snoRNAs) typically guide the methylation of ribosomal RNA by pairing with it at fixed sites. However, two marine algae have expanded one snoRNA-like gene into a library of diverse guides. If the conjecture is correct, some of these guides would target the mRNAs of genes that vary between strains. Because neither alga has detectable Argonaute, this targeting would be distinct from RNA interference. A housekeeping RNA could therefore give rise to a new RNA-guided targeting system.

## Summary

Beyond ribosomal RNA, snoRNAs guide the methylation of certain mRNAs [1][2], and many more mRNAs are candidate targets [2][3][4]. Published genomes [5] and seawater sequencing reads now reveal libraries of hypervariable snoRNA-like guides in *Triparma columacea* and *Tetraparma gracilis*, two Parmales algae that lack detectable Argonaute. In both species, more guides than chance predicts are complementary to the mRNAs of strain-variable genes, which are present in a cultured strain but often absent or diverged in wild cells. Of 5,877 guides from *T. columacea* and close relatives, 217 matched such mRNAs (at most one mismatch in 17 nucleotides), compared with 35.9 by chance (Fig. 1a, b). In each alga, further guides, unrelated in sequence to the first set, converged on genes that the first set had matched (Fig. 1c). By contrast, expressed single-copy genes of *T. columacea* were depleted of matches, as expected if selection removes guides that pair with the mRNAs of these genes. Some guides in these libraries may therefore target the mRNAs of strain-variable genes.

![A typical snoRNA pairs with ribosomal RNA and guides its methylation, whereas two Parmales algae have a library of differing guides, some of which may pair with mRNAs of genes present in a cultured strain but often absent or diverged in wild cells, and two bar charts compare the observed guide matches with chance.](figures/figure.svg)

**Fig. 1.** Some guides resembling small nucleolar RNAs (snoRNAs) may target mRNAs of strain-variable genes, which are often absent or diverged in wild cells. (a) Typical snoRNAs guide ribosomal RNA methylation (Me), whereas the Parmales algae *Triparma columacea* and *Tetraparma gracilis* encode a library of hypervariable two-segment guides, some of which may pair with mRNAs. Stripes represent sequence, and dashes mark proposed pairing. (b) With at most one mismatch in 17 nucleotides, 217 guides from *T. columacea* and relatives and 178 from *Tetraparma* match strain-variable mRNAs, compared with 35.9 and 51.7 by chance. Chance is the mean count with the segments spaced apart instead of joined. (c) Guides unrelated in sequence to those in (b) match previously matched genes 92 times in *T. columacea* (118 genes, 69 strain-variable) and 28 times in *Tetraparma*, compared with 4.8 and 3.8 by chance. Copying of guides from mRNAs would also explain the matches. n, number of guides.

## Outcome

_None._

## Evidence

### E1. Culture and seawater reads from two Parmales algae reveal libraries of hypervariable snoRNA-like guides that match mRNAs of strain-variable genes more often than chance predicts.

In a reanalysis of published genome data [5], one box C/D snoRNA-like gene had about 435 copies in *Triparma columacea* and about 1,400 in *Tetraparma gracilis*. These copies encode hypervariable guides: between two *Tetraparma* strains only about 1% divergent, 224 of 480 guide alleles differed at six or more positions, whereas point mutation predicts no such alleles (Fig. 2a). Each guide is split into segments of about 12 and 5 nucleotides, an arrangement with parallels in prokaryotic DNA-targeting RNAs [6] and many snoRNAs [7]. To find possible targets, the two segments were joined, and mRNAs were searched for complementary sites with at most one mismatch. Of 5,877 guides from *Triparma columacea* and close relatives, mostly recovered from seawater, 217 matched strain-variable genes (those with low read depth in seawater DNA), compared with 35.9 by chance (Fig. 2b). *Tetraparma* also showed an excess (178 of 9,250 guides, compared with 51.7 by chance). In both species, shorter exact matches were likewise enriched in strain-variable genes but not in high-depth core genes. Moreover, in a larger set of *T. columacea* genes, 20 matches of a pooled set of 26,843 guides spanned exon–exon junctions, about as many as predicted for spliced mRNA and well above the 5.6 expected by chance. By contrast, exon–intron borders drew 15 matches (9.6 by chance, 35.9 predicted for DNA or pre-mRNA). The excess matches, which involve 1–3% of guides, thus appear to lie chiefly in spliced mRNA.

![Two column charts show that 224 of 480 Tetraparma guide alleles differ at six or more positions over the long segment, where point mutation predicts none, and that 217 of 5,877 guides of Triparma columacea and relatives and 178 of 9,250 of Tetraparma gracilis match strain-variable mRNAs, against 35.9 and 51.7 by chance.](figures/ev-matches-chart.svg)

**Fig. 2.** Hypervariable snoRNA-like guides of two Parmales algae match mRNAs of strain-variable genes (those with low read depth in seawater DNA) more often than chance predicts. (a) Between two *Tetraparma* strains, 224 of 480 guide alleles differ at 6 or more of 13 positions over the long segment, whereas point mutation predicts none. Stripes mark illustrative differences. (b) A guide matches when its joined segments of 12 and 5 nucleotides (nt) are complementary to a strain-variable mRNA with at most one mismatch. Matching guides number 217 in *Triparma* and 178 in *Tetraparma*, compared with 35.9 and 51.7 by chance (the mean count at 20 other segment spacings).

**Limitations.** The matches could equally reflect copying of the guides from these mRNAs rather than targeting. Four other *Triparma* species with guide libraries showed no excess of matches, two of them despite adequate statistical power.

- **Data:** Parmales genome assemblies (D1); Culture DNA reads (D2); Seawater RNA and DNA runs (D3)
- **Inputs:** Genome assemblies of *T. columacea* (GCA_030267965.1) and *Tetraparma gracilis* (GCA_030267505.1), with gene models predicted without RNA data [5]. The *T. columacea*-type guides came from two cultures (370 guides from *Triparma retinervis*) and 43 seawater runs, and the *Tetraparma* guides came from culture reads (DRR392343) and 118 seawater runs. Further guides represented *Triparma strigata* and *T. verrucosa* (783 guides, pooled), *T. laevis* (234 guides), and *T. retinervis* (DRR392341).
- **Method:** In *Tetraparma*, gene copies were counted in culture reads, and guide alleles were compared at 13 positions. A custom program joined the two segments, which usually lie 53 nucleotides apart, and searched gene models for their reverse complement. Chance was the mean count at 20 other in-frame spacings of the segments. Genes were classed as strain-variable below 25% of the expected seawater DNA depth (50% for *T. columacea* one-mismatch counts; this cut and the one-mismatch allowance were chosen post hoc) and as core above 75%. Guides in the *Tetraparma* assembly were also tested on genes classed by homology, and the tests of *Triparma strigata* and *T. verrucosa* used orphan-like genes in place of strain-variable genes and assumed the register of the segments. Shorter exact matches covered 15 nucleotides, skipping two where the *Tetraparma* segments join (chosen post hoc). Junction matches were counted in 2,008 intron-containing genes without a *Tetraparma* homolog. The criteria for splicing and duplex stability were specified in advance.
- **Outputs:** Counts of matching guides and sites against controls, by species, gene class, and number of mismatches. Ratios of G-U to A-C mismatches. The computed stability of fully paired duplexes, compared between guides with two mismatches and guides with closer matches. Nucleotide differences per guide allele between the *Tetraparma* culture and a Southern Ocean clone.

### E2. Held-out guide sequences reproduce the excess of matches in *Triparma columacea*, even when they are unrelated to the guides used to select candidate targets.

A search with a guide set filtered more loosely than the first set (the 5,877 guides above) identified 118 candidate target genes in *T. columacea*, 69 of them strain-variable. If these genes had been matched only by chance, guides held out from that search should not favor them (Fig. 3a). However, held-out guides from this species and close relatives matched the genes 173 times, compared with 10 by chance. Because near-identical guides could inflate this count by matching the same sites, the test was also restricted to guides unrelated in sequence to the first set. These guides still gave 92 matches, compared with 4.8 by chance (Fig. 3b). In *Tetraparma gracilis*, held-out guides not used to select the candidate targets of that species also favored them (27 matches, compared with 4.2 by chance). In addition, 2,803 *Tetraparma* guides from further seawater runs, unrelated in sequence to the first and held-out sets, matched that alga’s 344 strain-variable genes 35 times, compared with 9.3 by chance (largest control 17), mostly at new sites. Moreover, the guides of each alga favored homologs of those strain-variable genes of the other alga that are matched by two or more of that alga’s own guides. In *Triparma columacea*, for example, these homologs were matched 24 times, whereas about 7 matches were expected for average strain-variable genes. Guides with unrelated sequences thus converge on the same genes within each alga, and on a few gene families that the two genera share.

![A selected gene is retested with near-identical and unrelated held-out guides, and bars show that all 6,368 held-out guides match 118 Triparma columacea candidate targets 173 times against 10 by chance, and the 3,028 unrelated ones 92 times against 4.8.](figures/ev-heldout-chart.svg)

**Fig. 3.** Held-out snoRNA-like guides from *Triparma columacea* and close relatives match candidate target genes above chance. (a) Candidates are retested with guides held out from candidate selection. Near-identical guides could inflate counts by matching the same site. Stripes represent sequence. (b) With one mismatch allowed in 17 nucleotides, all held-out guides gave 173 matches, compared with 10 by chance. Held-out guides unrelated in sequence to the 5,877 guides first analyzed gave 92, compared with 4.8. Chance is the count when each guide’s two segments are spaced apart instead of side by side.

**Limitations.** Sequence matches alone do not show that the guides affect the mRNAs. The 501 held-out *Tetraparma* guides unlike the first set or one another showed no clear excess of matches.

- **Data:** Parmales genome assemblies (D1); Seawater RNA and DNA runs (D3)
- **Inputs:** For *T. columacea*, the 118 candidate targets, 6,368 held-out guides (2,956 from copies with 51 rather than the usual 53 nucleotides between segments) and a further 4,226 guides from runs outside both sets. Of the held-out guides, 3,028 counted as unrelated because no chain of similar guides linked them to a first-set guide; 3,004 of these were also unlinked to every guide used to select targets, and they gave the same counts. Guides are similar if they differ at 3 or fewer of 17 nucleotides, or if their longer segments differ by one substitution or indel or share 10 consecutive nucleotides. For *Tetraparma gracilis*, 94 candidate targets (34 strain-variable), 1,605 held-out guides (1,207 differing by at least two nucleotides from every guide used to select targets, 501 with unrelated sequences) and 2,803 unrelated guides from 3,506 further runs (2,073 seen in one run only).
- **Method:** Candidate targets were genes whose sites within two mismatches of guides filtered more loosely than the first sets, weighted by closeness, exceeded chance by a fixed score. A custom program searched them with held-out guides, allowing one mismatch in 17 nucleotides, and estimated chance from the same segments at other in-frame spacings. The longer segment was scored as 12 nucleotides in all guides. It measured 12 nucleotides in 2,063 held-out guides and 11 or 13 in 2,651, and the excess held at each length (37, 57, and 42 matches at 11, 12, and 13 nucleotides, compared with 1.7, 3.3, and 2.3 by chance). Matches of the further 4,226 guides were split post hoc between strain-variable and other candidate targets. *Tetraparma* guides with unrelated sequences were tested on all 344 strain-variable genes of that alga. The 2,803 guides differ from every first-set and held-out guide at 4 or more of 17 nucleotides and 2 or more in the longer segment; the 1,526 that also passed the indel and shared-sequence criteria under Inputs gave 18 matches, compared with 4.5 (largest control 9). A minimum of 1,200 guides, twice the chance count and a count above the largest control were specified in advance; 425 pairs with adapter sequence were removed post hoc (before removal, 3,228 guides gave 36 matches, compared with 10.1). An earlier count of 700 guides, from runs that partly overlap the 3,506, gave 12 matches, compared with 2.1; the 1,812 of the 2,803 guides absent from its deep runs gave 17, compared with 6.5 (largest control 12). The first-set guides of each alga were also tested on its homologs of those strain-variable genes of the other alga that two or more of that alga’s first-set guides match within one mismatch (37 *Tetraparma* genes, 21 homologs; 64 *T. columacea* genes, 15 homologs).
- **Outputs:** Observed and control counts of matches for each species, guide set, and gene set.

### E3. Seawater RNA reads show that guides of *Triparma columacea* and close relatives occur as short RNAs, and suggest that these guides avoid expressed single-copy genes.

One rRNA-depleted metatranscriptome from the North Pacific contained 844 of the 5,877 guides from *T. columacea* and close relatives. In this sample, reads from the snoRNA-like gene came almost entirely from one strand and had the clustered ends expected of a discrete RNA. Nearly all reads covering a constant part of the gene (5,140 of 5,178) began within one 46-nucleotide window, whereas fewer than half did so in seawater DNA (Fig. 4a). Together with the lengths of fully sequenced fragments, these patterns support a short RNA. In libraries that retain 5′ ends, 127 of 315 molecules started at one position, four nucleotides before the box C-like motif, which indicates an RNA of about 120–125 nucleotides. If this RNA pairs with mRNAs, selection could remove guides that match the alga’s expressed single-copy genes, leaving a deficit of matches that neutral copying of guides from mRNAs does not predict. Indeed, held-out guides gave only 78 matches to *T. columacea* single-copy genes expressed above the median, compared with 140 by chance (Fig. 4b). A further set of guides reproduced this deficit (15 matches, compared with 46 by chance). By contrast, matches to the least expressed genes and to the antisense strand remained close to chance. The deficit thus suggests that, in *T. columacea*, the guides pair with mRNAs.

![Two bar charts, under small drawings of reads along an RNA of about 120 to 125 nucleotides and of a guide matching an mRNA, show that nearly all of 5,178 seawater RNA reads but fewer than half of DNA reads start in one 46-nucleotide window, and that two guide sets match expressed single-copy genes less often than chance (78 against 140 and 15 against 46).](figures/ev-rna-chart.svg)

**Fig. 4.** Guides of *Triparma columacea* and close relatives occur as short RNAs and may avoid expressed single-copy genes. (a) Of 5,178 seawater RNA reads covering a constant region of the guide gene, 5,140 start within one 46-nucleotide window, compared with fewer than half of control DNA reads. Dots mark illustrative starts. (b) Bars count 17-nucleotide matches, allowing one mismatch, to single-copy genes with above-median expression. Chance is the count with each guide’s two segments spaced apart. Guides held out from the first set give 78 matches, compared with 140 by chance, and further guides give 15, compared with 46.

**Limitations.** The match deficit could also arise if mRNAs generally avoid chance pairing with noncoding RNAs. Held-out guides showed no deficit in highly expressed *Tetraparma gracilis* core genes (175 matches versus 180 expected), unlike the first set.

- **Data:** Seawater RNA and DNA runs (D3); Tetraparma run (D4)
- **Inputs:** Seawater runs of rRNA-depleted RNA (SRR28418986, SRR28418969), poly(A) RNA (SRR27994922), and DNA (SRR20336964), and one seawater run filed as a metatranscriptome, whose *Tetraparma*-type reads appear to be DNA (SRR17562246). For *Tetraparma* guide RNA, 12 Antarctic metatranscriptomes (PRJNA494856, PRJNA367736, PRJNA367737). For 5′ ends, Tara Oceans metatranscriptomes (PRJEB6608, PRJEB9741). For the methylation searches, 12 North Pacific metatranscriptomes and Gradients 3 station data (PRJNA1077380, poly(A) RNA; PRJNA1090899, rRNA-depleted RNA).
- **Method:** Two independent programs counted read starts around a constant 20-nucleotide sequence. Fragment lengths came from read pairs in which both mates reached the adapter; these fragments (about 113 nucleotides) lack about eight nucleotides at the 5′ end, as do U4, U6 and 5.8S RNA in the same project. The 5′ ends were read in template-switch libraries; 2 of 15 samples gave 98 of the 127 *T. columacea*-type starts. Genes were assigned to expression classes by their ratio of seawater RNA to DNA, and matches in each class were compared with those at other spacings and those of shuffled segments. The searches for 2′-O-methylation tested for a depletion of fragment starts just downstream of predicted sites, with rRNA methylation as the positive control.
- **Outputs:** Distributions of RNA lengths and ends in each run, ratios of observed to chance matches in each expression class, and fragment starts at each predicted methylation site.

### E4. Genome searches did not detect Argonaute or Piwi proteins in the two algae whose guides match mRNAs, or in five related species.

Proteins of RNA interference were sought in seven published genomes [5] of bolidophytes, the algal group that includes the Parmales. Diatoms, the sister group of bolidophytes, retain this pathway and so provide a positive control. Sequence profiles for the Piwi domain of Argonaute and for RNA-dependent RNA polymerase (RdRP) scored far lower in every bolidophyte than in the diatom *Phaeodactylum tricornutum* (Fig. 5a). A wider panel of Argonaute-family, Dicer, and RdRP profiles likewise scored poorly in the six genomes tested (at most 20 bits). By contrast, fibrillarin, the methyltransferase guided by box C/D snoRNAs, was readily detected in these genomes (311–353 bits; Fig. 5b). Because assemblies can omit genes, contigs built from the reads of three cultures were also searched. These contigs yielded another box C/D protein, Snu13 (best E = 1 × 10⁻⁴⁷), but not a convincing Argonaute (best E = 0.011). Similarly, four RNA-seq runs of *Triparma pacifica* yielded transcripts of fibrillarin but not of Argonaute (Fig. 5b). The algae with guide libraries thus encode protein partners of box C/D snoRNAs but lack detectable Argonaute or Piwi.

![Two columns show the Piwi domain of Argonaute scoring 43 bits in a diatom control and at best 12.6 in seven bolidophytes, and a grid shows that searches of bolidophyte genomes, read contigs and RNA-seq found the control protein fibrillarin or Snu13 but no convincing Argonaute.](figures/ev-rnai-chart.svg)

**Fig. 5.** Searches did not detect Argonaute in seven bolidophyte algae. (a) Similarity to the Argonaute Piwi domain reaches 43 bits in the positive control, the diatom *Phaeodactylum tricornutum*, which retains RNA interference, but reaches at most 12.6 bits in bolidophyte genomes. (b) The snoRNA partner proteins fibrillarin and Snu13 serve as internal positive controls. In a wider search of six of these genomes, fibrillarin scored 311–353 bits and Argonaute scored at most 20 bits. Contigs assembled from DNA reads of three cultures yielded Snu13, and four *Triparma pacifica* RNA-seq runs yielded fibrillarin, but neither source yielded a convincing Argonaute.

**Limitations.** Searches could miss an Argonaute that is highly diverged or omitted from an incomplete assembly. Life without detectable Argonaute does not require a guide library, as the related alga *Lepidoparma frigida* appears to lack both.

- **Data:** Parmales genome assemblies (D1); Culture DNA reads (D2); Diatom control genome (D5)
- **Inputs:** Seven assemblies [5] (GCA_030267965.1, GCA_030267505.1, GCA_030267945.1, GCA_030267905.1, GCA_030267805.1, GCA_030267985.1, and GCA_030267625.1), read contigs of three cultures (DRR392341, DRR392342, and DRR392343), and four *T. pacifica* RNA-seq runs. The controls were the diatoms *P. tricornutum* (GCA_000150955.2) and *Thalassiosira pseudonana* (SRR5904042) and the pelagophyte *Pelagomonas calceolata* (ERR9764111).
- **Method:** Predicted proteins and six-frame translations of six genomes were searched with Pfam (release 39.0) profiles for Argonaute, Piwi, PAZ, Dicer, and RdRP and with three other Argonaute profiles. A separate Piwi and RdRP search covered all seven assemblies and *P. tricornutum*. Read contigs were searched by pairwise translated alignment with partial sequences of 11 eukaryotic and 5 prokaryotic-type Argonautes, and *T. pacifica* RNA was searched with human AGO2 and *Arabidopsis* AGO1 (E below 0.01). Fibrillarin and Snu13 were the internal positive controls. The criterion of mobile-gene enrichment in both genera was specified in advance.
- **Outputs:** The best bit score and E value for each profile or query in each genome or read set.

## Validation

_None._

## Follow-ups

*If some snoRNA-like guides in Parmales algae target mRNAs of genes that vary between strains…*

### Q1. Are guides generated at random, letting algal populations recognize foreign genes they have never encountered?

The guides might provide immunity by anticipating invaders, as antibodies do, instead of recording them, as CRISPR does. *Tetraparma* guides vary far more than point mutation predicts, perhaps through an enzyme like one that randomizes specific DNA sites [8] in a *Bordetella* phage. Like germline small RNAs proposed to scan for foreign sequences [9] in *Caenorhabditis elegans*, random guides could detect strain-variable genes from integrated viruses, which abound in some protists [10]. An answer might show whether natural selection alone turns chance matches into heritable resistance.

### Q2. Do the guides direct a nuclease, rather than the usual methyltransferase, to their target mRNAs?

Having apparently lost RNA interference, these algae may have evolved another way to destroy chosen mRNAs. Box C/D snoRNAs are not limited to methylation: yeast snR4 and snR45 guide acetylation [11], and eukaryotic U3 helps cleave precursor ribosomal RNA [12]. The algal guides have two segments, as do those of phage and bacterial Tas proteins, one of which resembles snoRNA complexes but cuts DNA [6]. An mRNA-cutting algal counterpart could show that prokaryotes and eukaryotes each built RNA-guided nucleases on one ancient scaffold.

## Data sources

### D1. Parmales genome assemblies

Genomes of *Triparma columacea*, *Tetraparma gracilis*, and four other bolidophyte strains (a seventh assembly, of *T. retinervis*, GCA_030267625.1, was also searched)

- [GCA_030267965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267965.1/)
- [GCA_030267505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267505.1/)
- [GCA_030267945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267945.1/)
- [GCA_030267905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267905.1/)
- [GCA_030267805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267805.1/)
- [GCA_030267985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030267985.1/)

### D2. Culture DNA reads

Raw DNA reads of Parmales cultures, source of guide copies and allele comparisons

- [DRR392343](https://www.ncbi.nlm.nih.gov/sra/?term=DRR392343)
- [DRR392342](https://www.ncbi.nlm.nih.gov/sra/?term=DRR392342)
- [DRR392341](https://www.ncbi.nlm.nih.gov/sra/?term=DRR392341)

### D3. Seawater RNA and DNA runs

North Pacific seawater RNA and DNA runs containing *T. columacea*-type short guide RNAs

- [SRR28418986](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28418986)
- [SRR28418969](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28418969)
- [SRR27994922](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27994922)
- [SRR20336964](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20336964)
- [PRJNA1090899](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1090899)
- [PRJNA1077380](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1077380)

### D4. Tetraparma run

Seawater run filed as a metatranscriptome; its *Tetraparma*-type reads are apparently DNA by their strand balance

- [SRR17562246](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17562246)

### D5. Diatom control genome

*Phaeodactylum tricornutum* genome, positive control for Piwi and RdRP searches

- [GCA_000150955.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000150955.2/)

### D6. Copia element contig

*T. columacea* contig carrying a copia retrotransposon matched by 11 guides

- [BRYA01000641.1](https://www.ncbi.nlm.nih.gov/nuccore/BRYA01000641.1)

## References

1. Elliott et al. 2019, Nature Communications. “Modification of messenger RNA by 2′-O-methylation regulates gene expression in vivo.” In human cells and mouse hearts, snoRNAs U32A and U51 with fibrillarin guided 2′-O-methylation of *Pxdn* mRNA, raising its abundance but inhibiting translation and PXDN protein. [Link](https://doi.org/10.1038/s41467-019-11375-7)
2. Elliott et al. 2025, bioRxiv. “snoCLASH Reveals Extensive snoRNA-mRNA Interaction Networks.” A crosslinking-ligation-sequencing method identified thousands of box C/D snoRNA-associated mRNA regions, and one validated target showed snoRNA-dependent 2′-O-methylation affecting protein expression. [Link](https://doi.org/10.64898/2025.12.10.693487)
3. Ye et al. 2025, bioRxiv. “Genome-wide profiling of RNA 2’-O-methylation in neurons and identification of orphan snoRNA targets.” Profiling 2′-O-methylation in isogenic human neurons lacking SNORD116 or differing in SNORD113/114 identified apparent canonical targets of these orphan box C/D snoRNAs. [Link](https://doi.org/10.64898/2025.12.17.694928)
4. van Ingen et al. 2022, Human Molecular Genetics. “C/D box snoRNA SNORD113-6/AF357425 plays a dual role in integrin signalling and arterial fibroblast function via pre-mRNA processing and 2′O-ribose methylation.” Fibrillarin pulled down from mouse fibroblasts with high or low levels of the orphan snoRNA AF357425 (human SNORD113-6) recovered mostly mRNAs, and 2′-O-methylation was confirmed in six integrin pathway mRNAs. [Link](https://doi.org/10.1093/hmg/ddab304)
5. Ban et al. 2023, Communications Biology. “Genome analysis of Parmales, the sister group of diatoms, reveals the evolutionary specialization of diatoms from phago-mixotrophs to photoautotrophs.” Seven new parmalean draft genomes (31.0–43.6 Mb; 12,177–16,002 predicted genes; BUSCO completeness 64–95%) were assembled, annotated, and deposited in DDBJ alongside *Triparma laevis* f. *inornata*. [Link](https://doi.org/10.1038/s42003-023-05002-x)
6. Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Identified prokaryotic and viral TIGR arrays whose repeated units carry two short spacers flanked by box C and D motifs, guiding Tas proteins to opposite DNA strands, which the nuclease-fused TasR and TasH cleave. [Link](https://doi.org/10.1126/science.adv9789)
7. van Nues et al. 2011, The EMBO Journal. “Box C/D snoRNP catalysed methylation is aided by additional pre‐rRNA base‐pairing.” Many yeast and human box C/D snoRNAs carry additional conserved sequences complementary to rRNA adjacent to the methylation site; in yeast, this extra base-pairing stimulated methylation up to fivefold. [Link](https://doi.org/10.1038/emboj.2011.148)
8. Naorem et al. 2017, Proceedings of the National Academy of Sciences. “DGR mutagenic transposition occurs via hypermutagenic reverse transcription primed by nicked template RNA.” A *Bordetella* phage reverse transcriptase incorporated random nucleotides when copying adenines in its template RNA, and the mutated copy was required for sequence diversification. [Link](https://doi.org/10.1073/pnas.1715952114)
9. Lee et al. 2012, Cell. “C. elegans piRNAs Mediate the Genome-wide Surveillance of Germline Transcripts.” Findings in *Caenorhabditis elegans* supported a model in which an enormous repertoire of Piwi-interacting RNAs (piRNAs), many without obvious targets, scans germline transcripts for foreign sequences. [Link](https://doi.org/10.1016/j.cell.2012.06.016)
10. Bellas et al. 2023, Proceedings of the National Academy of Sciences. “Large-scale invasion of unicellular eukaryotic genomes by integrating DNA viruses.” Protist genomes harbored tens to thousands of diverse integrated double-stranded DNA viruses, many of which appeared intact. [Link](https://doi.org/10.1073/pnas.2300465120)
11. Sharma et al. 2017, PLoS Genetics. “Specialized box C/D snoRNPs act as antisense guides to target RNA base acetylation.” The yeast box C/D snoRNAs snR4 and snR45 paired with 18S ribosomal RNA in two parts and guided its acetylation by Kre33. [Link](https://doi.org/10.1371/journal.pgen.1006804)
12. Canzler et al. 2017, Non-Coding RNA. “Evolution of Fungal U3 snoRNAs: Structural Variation and Introns.” A survey of fungal U3 snoRNAs described this RNA, found throughout eukaryotes, as involved in cleavage of precursor ribosomal RNA rather than chemical modification. [Link](https://doi.org/10.3390/ncrna3010003)

## Related conjectures

- [155. The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes](../../02-gene-editors/155-an-extra-argonaute-in-dinoflagellates/conjecture.md)
- [24. A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes](../../04-central-dogma/024-mrnas-templated-by-guide-rnas/conjecture.md)
- [114. A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing](../../03-splicing/114-shared-leader-on-ciliate-mrnas/conjecture.md)
- [31. A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites](../../02-gene-editors/031-predicted-rna-guided-phage-nucleases/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/261

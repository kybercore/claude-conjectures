---
id: 92
title: "Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Fungi", "RNA processing", "Genome rearrangement", "Immunity and defense", "Splicing and RNA processing", "Introns and inteins", "Immunity", "Tandem repeats", "Genome evolution", "Fungal genetics", "Microexons", "HET domain", "Heterokaryon incompatibility", "Filamentous ascomycetes; some mushrooms", "Genes and RNA", "Proteins", "Evolution", "Genomes", "RNA reads", "DNA reads", "Ribosome profiling"]
related: [15, 1, 317, 104]
version: 3
released_at: "2026-12-17T16:19:47Z"
source: "https://conjectures.claude.com/genome-gazing/92"
---

# 92. Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain

## Teaser

Arrays of up to 93 predicted exons precede the HET cell-death domain in dozens of genera, and exon number can change even within a clone.

## Significance if true

When incompatible fungal strains fuse, some proteins with a heterokaryon incompatibility (HET) domain kill the fused cells. Several HET genes diversify by reshuffling long protein-coding repeats. If the conjecture is correct, certain others would instead vary on a finer scale, through arrays in which each repeat combines an intron with an exon just one codon long. Gaining or losing one such repeat would add or remove a single amino acid. Repeats that are almost entirely noncoding could thus generate protein diversity.

## Summary

Genes with the HET cell-death domain [1] are common in filamentous ascomycetes [2], and in *Podospora* some diversify by reshuffling WD40 repeats [3][4]. A truffle gene family without HET diversifies instead by alternative splicing of one-codon exons [5][6][7], a strategy considered lineage-specific [8]. However, in dozens of fungal genera, genome scans now predict tandem arrays of one-codon exons within 4 kb upstream of HET. In ascomycetes outside the truffle class Pezizomycetes, HET follows 40% of arrays in one scan but only 0.8% of random genomic windows (Fig. 1a, b). In the same group, HET follows 17–39% of arrays in three other scans and 2–53% in three more (lowest when arrays with few different exons were included). Public RNA-seq data show that arrays are spliced in 26 to 36 genera, and some transcripts continue into HET in frame. Genome comparisons further reveal that exon number can differ between strains and that nearly all ascomycete HET genes with arrays belong to one subfamily. In some members of this subfamily, spliced arrays may thus add a variable protein segment before the HET domain (Fig. 1a).

![A Podospora HET gene whose proteins vary by long WD40 repeats stands beside a HET gene whose one-codon exons are spliced together and may give proteins that differ between strains by single amino acids, and bars show HET after 40% of arrays against 0.8% of random windows and joined exons in RNA for 123 arrays with verified HET against 4 with shuffled exon order.](figures/figure.svg)

**Fig. 1.** Tandem arrays of one-codon exons may encode a variable segment before the heterokaryon incompatibility (HET) cell-death domain in some ascomycete proteins. (a) Some *Podospora* HET genes diversify by reshuffling long WD40 repeats (many amino acids each), whereas arrays can differ between strains in exon number, and each exon would add one amino acid after introns are spliced out. Gray shapes mark HET. Solid outlines mark observed structures, and dashed outlines mark proposed proteins, which have not been detected. Counts and lengths are illustrative. (b) In one genome scan of ascomycetes outside the truffle class Pezizomycetes, HET lies within 4 kb downstream of 71 of 177 predicted arrays (40%), compared with 14 of 1,770 random genomic windows (0.8%, the control). The line spans the percentages of arrays followed by HET in other scans (2–53%). (c) Of 315 fungal arrays, 131 match public RNA-seq data when their exons are joined in real order, indicating splicing. Bars count only arrays with verified HET and a named genus: 123 match, compared with 4 when the same exons are joined in shuffled order (the control).

## Outcome

_None._

## Evidence

### E1. Genome scans predict arrays of one-codon exons upstream of HET domains in dozens of fungal genera, and nearly all ascomycete cases belong to one gene subfamily.

Genomes from roughly 1,400 fungal genera were scanned for tandem arrays of one-codon exons. Depending on the scan, such arrays lay upstream of HET in 45 to about 105 genera. To test whether this association exceeds chance, an independent strict scan collected arrays without selecting for HET. Of these arrays, 3.0% had HET within 4 kb downstream, compared with 0.27% of random genomic windows (Fig. 2a). This enrichment was concentrated in ascomycetes outside the class Pezizomycetes, where HET followed 40% of arrays but only 0.8% of windows (Fig. 1b). In three other scans, HET followed 17–39% of arrays in this group. The share depends on how many different exons an array must have: in three further scans it was 2–6% with no minimum (simple tandem repeats then also qualify), 19–32% with a minimum of four, and, in one of these scans, 53% with a minimum of six, compared with 0.3–0.6% of random windows. The highest of these values all come from a scan limited to genomes with ten or more HET domains. In the strict scan, HET did not follow any of the 62 arrays in Pezizomycetes, and nonascomycete arrays could not be distinguished from random windows. A further search of ascomycetes traced the association to one HET subfamily, outside which it was near chance. This subfamily contained 152 of 173 array-bearing HET genes (Fig. 2b), so most cases share descent and are not independent. To extend a HET protein, an array must lack stop codons and end in frame with the conserved sequence preceding HET. Indeed, subfamily arrays from 74 genera (the longest in each) did not contain any stop codons, whereas 17–46 were expected by chance. Arrays also ended in frame in 66 of 72 ascomycete genera (about 63 after correction for chance). These arrays may thus encode part of the protein.

![A gene map places a predicted exon array within 4 kb upstream of HET in 45 to about 105 fungal genera, bars show HET after 3.0% of 2,684 arrays against 0.27% of random windows, and a stacked bar under a mold silhouette shows 152 of 173 array-bearing ascomycete HET genes in one subfamily.](figures/ev-place-chart.svg)

**Fig. 2.** Predicted arrays of one-codon exons precede the HET cell-death domain in dozens of fungal genera. (a) The gene map shows this arrangement and the range of genus counts across scans. In one scan, HET lay within 4 kb downstream of 3.0% of 2,684 arrays, compared with 0.27% of random genomic windows (the control). This enrichment was concentrated in ascomycetes outside the class Pezizomycetes. (b) In a separate search of ascomycetes, 152 of 173 array-bearing HET genes belonged to one subfamily, whereas 21 fell outside it.

**Limitations.** Some arrays could lie near HET without belonging to the same gene. Array and HET reading frames matched in 73 of 112 genera, below the predicted 100 or more, although 38 genera were untested.

- **Data:** NCBI/INSDC fungal assemblies; Pfam-A protein domains; Fungal proteomes
- **Inputs:** Permissive scan: 474 arrays from 167 NCBI/INSDC fungal assemblies, including *Alternaria* GCA_014751505.1. Strict scan: 1,375 assemblies, one per genus, omitting some genera such as *Fusarium*, *Aspergillus*, and *Penicillium*. Domain models: Pfam-A (HET, PF06985.18). Contamination check: 173 fungal proteomes.
- **Method:** Of 16,097 permissive-scan arrays, 474 were selected that had HET within 4 kb downstream and lacked a known domain upstream, and 473 of them could be located again in their assemblies. A profile search (hmmsearch) verified HET for 460 candidate arrays from 112 genera, 104 of which had stop-free arrays of whole codons. *Incumbomyces* was excluded as a likely contaminant. Because the 473 arrays had been selected for HET, enrichment was measured among the 2,684 arrays of the strict scan. That scan used a custom program requiring at least eight AG-exon-GT units, spaced 45–130 nt apart, with flanks (20 nt before and 30 nt after each exon) at least 70% identical, at least five different exon sequences, and no low-complexity sequence. The 40% share is 71 of 177 arrays, against 14 of 1,770 windows. A further search of 849 ascomycete genera required at least six exons. For the count by subfamily, arrays also needed at most 5% stop codons and exons more variable than their introns. Stop codons themselves were counted in arrays within 1.5 kb of HET that had been collected without the 5% limit (455 triplets, each counted once). The exploratory frame analysis scored one array per genus at splice acceptors preceding homologous coding sequence, and three other frame tests used acceptors that lay nearby, resembled those of the array or were located from RNA. Thresholds for enrichment and one frame test were preset, whereas the split by lineage was exploratory. The attribution of 7-nt control arrays to miscalled one-codon exons was exploratory.
- **Outputs:** Arrays and genera with verified HET in each scan, frequency of downstream HET against controls in each lineage, subfamily of each ascomycete gene, and stop codons and frame in each genus.

### E2. Public RNA-seq data show that predicted arrays are spliced in 26 to 36 genera and that some transcripts continue into HET in frame.

To distinguish true exons from repeats that only resemble them, RNA-seq runs from any organism were searched for array exons joined end to end. Joined exons were found for 123 arrays, compared with 4 in a control with shuffled exon order (Figs. 1c, 3a). The spliced arrays, 48 of them from the nonascomycete *Serendipita*, represented 36 genera. When only runs from the array’s own genus were counted, about 26 of these genera remained (Fig. 3a). As expected for splicing, all four species tested had joined exons in RNA but not in DNA (0 of 14,601 DNA reads covering the exons). To extend the protein, a spliced array must also be in frame with a start codon and with HET. Upstream, a start codon led into the array in frame in 13 of 16 genera, compared with 3 and 7 genera for the other two frames. Downstream, splice junctions led into HET in frame at 16 of 19 loci from seven genera. Long contigs (assembled transcripts) reached HET in frame for 17 of 26 arrays (Fig. 3b), and some single long reads did so through fully spliced arrays of up to 27 exons. Once fully spliced, an array could thus encode part of the predicted protein.

![Drawings and bars show exons joined in RNA for 123 arrays from 26 to 36 fungal genera, against 4 arrays with shuffled exon order, and transcripts that reach HET in frame for 17 of 26 arrays, against none in the other two frames, while a median of 10% of short reads per gene across 28 genes are fully spliced in frame.](figures/ev-rna-chart.svg)

**Fig. 3.** Predicted fungal arrays of one-codon exons are spliced, and some transcripts continue in frame into the HET cell-death domain. (a) RNA-seq runs contain joined exons for 123 arrays, compared with 4 in a control with shuffled exon order. The spliced arrays represent 36 genera, or about 26 when only runs from each array’s own genus are counted. (b) Assembled transcripts reach HET in the array’s reading frame for 17 of 26 arrays (65%), below the expected 80%, and for none in the other two frames (control). The number of exons drawn is illustrative. (c) Across 28 genes, a median of 10% of short reads per gene are fully spliced in frame. The lower drawing shows one example of the other reads.

**Limitations.** Splicing was often incomplete: a median of only 10% of short reads per gene were fully spliced in frame (Fig. 3c). Whether arrays are translated as part of HET proteins is a separate question that spliced RNA alone does not answer.

- **Data:** SRA transcriptomic runs; Fungal genome assemblies (D1)
- **Inputs:** 315 arrays from the permissive genome scan, each with at least ten whole-codon exons. Public SRA transcriptomic, metatranscriptomic, and single-cell RNA-seq runs, with assembled contigs from 267 runs. *Alternaria* mRNAs assembled from the short reads of SRR11922315, SRR21564515, and SRR4063372 (genome GCA_014751505.1), and *Diplodia* RNA from PRJNA1098348. Long RNA reads, including SRR32802598, SRR32802599, SRR35145868, and SRR40651610.
- **Method:** The first and last ten exons of each array were joined into 30-nt sequences and matched exactly against the public runs, with shuffled exons and unspliced genomic 31-mers as controls. Joined exons were found for 131 of the 315 arrays, and the 123 with verified HET and a named genus were counted. DNA and RNA reads were compared in *Aspergillus niger*, *Bipolaris maydis*, *Fusarium vanettenii*, and *Alternaria alternata*. Of the DNA reads, 8,844 came from the same strains as the RNA, and the inclusion of the rest was exploratory. The longest contig of each array was searched for HET in all three frames (hmmsearch). A long read was counted if it ran in one frame from the exon before the array into HET without an array intron, and short reads were scored in 28 genes. Start codons were sought upstream of the array in each frame. ATGs ahead of the in-frame start were counted in long reads holding the 5′ primer and the first exon and in contig leaders covered by at least 25% of the runs covering the start. In addition, dN/dS was estimated for the last 30 codons before the array. Thresholds for splicing (ten genera) and for long contigs (support at 80% or more, contradiction below 50%) were preset, and splice junctions were counted by locus.
- **Outputs:** Spliced matches for each array and genus, the reading frame into HET for each array, and, for individual genes, the fraction of reads spliced through to the HET side.

### E3. Ribosome footprints cross short spliced arrays in two fungal HET genes and mostly follow the reading frame of similar arrays in some studies of other eukaryotes.

Public ribosome profiling data cover two fungal genes in which a short array lies between a kinase domain and HET. In both genes, individual footprints crossed at least two splice junctions of the array (Fig. 4a), as expected if ribosomes read the joined exons. The *Fusarium graminearum* array had 32 distinct footprints of this kind and was covered as densely as the flanking coding sequence. The *Neurospora crassa* array, in which four of six exons are one codon long, had 22 such footprints. As a control, the codons of each array were shuffled into 20 other orders, and the footprints did not match any of them. If an array is translated, its footprints should also follow its reading frame, and *N. crassa* footprints did favor the frame that continues from the kinase domain (*P* = 0.002). Reading frame was further examined for similar arrays in two nonfungal eukaryotes. In one *Acanthamoeba* study, 9 of 10 distinct footprints on the arrays of Roco kinase genes were in frame. Likewise, in one *Toxoplasma* study, 18 of 22 footprints of 28–29 nt (mostly from one array) were in frame (Fig. 4b). Both studies are thus consistent with translation of one-codon exons.

![A diagram shows a ribosome footprint spanning short exons between kinase and HET domains, and bar charts show 32 and 22 junction-crossing footprints in two fungi versus none for shuffled controls, with 90% of Acanthamoeba and 82% of Toxoplasma array footprints in frame.](figures/ev-footprints-chart.svg)

**Fig. 4.** Ribosome footprints cross short spliced arrays in two fungal HET genes and are mostly in frame on similar arrays in two nonfungal studies. (a) At least two splice junctions were crossed by 32 distinct footprints in *Fusarium graminearum* and 22 in *Neurospora crassa*. None matched 20 shuffled codon orders per array. (b) In one study each, 9 of 10 *Acanthamoeba* footprints and 18 of 22 *Toxoplasma* footprints (28–29 nt, mostly from one array) were in frame. These data do not establish in-frame translation.

**Limitations.** Footprints on short arrays do not establish in-frame translation, especially of long, variable arrays. An inconclusive *N. crassa* test found only one footprint positioned to decode a one-codon exon, versus about 18 expected from flanking sequence.

- **Data:** Public ribosome profiling data; Eukaryotic genome sequences
- **Inputs:** Public ribosome profiling data for *F. graminearum* FGSG_02152 (PRJNA729812, PRJNA729871), *N. crassa* NCU06583 (PRJNA752584, PRJNA1188122, PRJNA534111, PRJNA708348, PRJNA1027090, DRP021424), *Acanthamoeba* (PRJNA1154649, PRJNA1225729), and *Toxoplasma* (PRJNA1029946, PRJNA1017399, PRJNA388385). Nonfungal arrays from a separate search of eukaryotic genomes.
- **Method:** Sense-strand fungal footprints of 20–45 nt were matched exactly, after trimming of at most two terminal nucleotides, to the spliced mRNA, to the unspliced gene, and to 20 shuffled codon orders. Footprints on array exons were scored for frame (their phase relative to the codons of the array). In *N. crassa*, frame was also scored by likelihood over all footprint lengths. Kinase domains were sought up to 5 kb upstream of HET. The likelihood scoring, the *F. graminearum* frame test, and the count of kinase domains were exploratory.
- **Outputs:** Footprints crossing the splice junctions of each fungal array, and the fraction of footprints in frame in each study.

### E4. Long-read assemblies and raw DNA reads show that arrays can differ between strains and change even within a clone.

Arrays were compared between strains whose long-read assemblies were identical for 2.1 kb downstream of the array. Despite this identity, the arrays differed in most strain pairs of *Diplodia* (15 of 18), *Sclerotinia* (51 of 70), and *Bipolaris* (9 of 15). Raw DNA reads also revealed differences of whole codons among clonal isolates. In one clone of *Macrophomina phaseolina* (107 isolates), the array changed four times, always in frame and with a net loss of codons. Across seven clones of *Sclerotinia sclerotiorum* (48 isolates), the array changed twice, losing one codon in one case and about eight in the other. Different arrays can also coexist in a single genome. All eight long-read genomes of *Fusarium oxysporum* f. sp. *lactucae* had two gene copies whose arrays differed by two codons, and both copies were spliced in mRNA from two strains. The simplest explanation is that the copies arose by segmental duplication and then gained or lost repeat units. Because each unit consists of one codon and one intron, such a gain or loss would alter the encoded segment but preserve the reading frame.

**Limitations.** Array variation more likely reflects ordinary repeat instability than a dedicated diversification mechanism. Such a mechanism should make arrays change faster than other repeats, but the *Macrophomina* array changed about as often as an intron-free ankyrin repeat in the same clone. This single comparison does not rule out a dedicated mechanism.

- **Data:** SRA isolate sequencing reads; Long-read fungal assemblies
- **Inputs:** Long-read assemblies of *Diplodia*, *Sclerotinia*, and *Bipolaris* strains. Raw reads of 107 isolates of one *M. phaseolina* clone (mostly PRJNA953043), with long reads of the parental array (SRR24284048), and of 48 isolates of seven *S. sclerotiorum* clones (PRJNA1120954). Eight long-read genomes of *F. oxysporum* f. sp. *lactucae* (GCA_045837815.1, GCA_045837925.1, GCA_045837975.1, GCA_045838035.1, GCA_045838055.1, GCA_045838095.1, GCA_055944325.1, and GCA_055944345.1), with mRNA reads from two strains (PRJNA1092066).
- **Method:** Arrays were compared between pairs of strains with identical downstream flanks, and between the two *Fusarium* copies, which occupied separate loci and were identical for 500 nt downstream. Within clones, exon order was determined from single raw reads that spanned two consecutive exons and the intron between them. A change was counted only if few or no reads supported the parental order. Clone trees were built from 440 SNPs (*Macrophomina*) and 481 SNPs (*Sclerotinia*) in short-read contigs. The control was an ankyrin repeat with 33-codon units in the *Macrophomina* clone, and its changes were counted in more than one way.
- **Outputs:** Strain pairs with different arrays in each genus, array changes in each clone, and ankyrin repeat changes in the *Macrophomina* clone.

## Validation

_None._

## Follow-ups

*If arrays of one-codon exons encode a variable segment in some fungal HET-domain proteins…*

### Q1. Can gaining or losing one-codon exons change which strains a fungus rejects as foreign?

The boundary between self and nonself can limit which fungi share cytoplasm and viruses, and unstable arrays might shift that boundary. In *Podospora anserina*, spontaneous mutations that alter recognition by two incompatibility genes mostly rearrange their WD repeats [3]. One-codon exons allow smaller steps, but a review covering *Podospora* and *Neurospora* noted that one differing amino acid can trigger rejection [9]. If the variable segment also takes part in recognition, changes like those seen within *Sclerotinia* clones could create new compatibility types without sex.

## Data sources

### D1. Fungal genome assemblies

Public NCBI/INSDC fungal assemblies searched for one-codon-exon arrays and HET domains

- [GCA_014751505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014751505.1/)

### D2. Pfam HET family

Profile of the heterokaryon incompatibility domain used to verify HET

- [PF06985](https://www.ebi.ac.uk/interpro/entry/pfam/PF06985/)

### D3. Public RNA-seq runs

Public RNA runs with spliced arrays, including *Alternaria* and *Diplodia* RNA

- [SRR11922315](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11922315)
- [SRR21564515](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21564515)
- [SRR4063372](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4063372)
- [PRJNA1098348](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1098348)

### D4. *Macrophomina* clone reads

Raw DNA reads of isolates of one *Macrophomina phaseolina* clone, with long reads of one culture

- [PRJNA953043](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA953043)
- [SRR24284048](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24284048)

### D5. *Sclerotinia* clone reads

Raw DNA reads of isolates from seven *Sclerotinia sclerotiorum* clones

- [PRJNA1120954](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1120954)

## References

1. Clavé et al. 2024, PLoS Genetics. “het-B allorecognition in *Podospora anserina* is determined by pseudo-allelic interaction of genes encoding a HET and lectin fold domain protein and a PII-like protein.” The *P. anserina* HET-domain allorecognition gene *Bh* had a single exon, and the mechanism by which HET domains induce cell death remained unknown. [Link](https://doi.org/10.1371/journal.pgen.1011114)
2. Fedorova et al. 2005, BMC Genomics. “Comparative analysis of programmed cell death pathways in filamentous fungi.” HMM domain searches found the HET domain apparently restricted to filamentous ascomycetes, with 7–38 copies in *Aspergillus* genomes and none detected in yeasts or basidiomycetes. [Link](https://doi.org/10.1186/1471-2164-6-177)
3. Chevanne et al. 2010, BMC Evolutionary Biology. “WD-repeat instability and diversification of the *Podospora anserina* hnwd non-self recognition gene family.” Spontaneous *het-R* and *het-E* mutants showed in-frame intragenic WD40 repeat deletions, duplications, and reshuffling, generating novel repeat units and recognition-surface residue combinations. [Link](https://doi.org/10.1186/1471-2148-10-134)
4. Paoletti et al. 2007, PLoS ONE. “Genesis of a Fungal Non-Self Recognition Repertoire.” In *Podospora anserina*, WD-40 repeats of the *het-d*/*het-e* gene family evolved in concert, exchanging repeats between loci, with diversifying selection at four interaction-surface residues generating new specificities. [Link](https://doi.org/10.1371/journal.pone.0000283)
5. Iotti et al. 2012, Fungal Biology. “Self/nonself recognition in *Tuber melanosporum* is not mediated by a heterokaryon incompatibility system.” Self/nonself recognition in the black truffle *Tuber melanosporum* was reported not to be mediated by a heterokaryon incompatibility system, and its NACHT genes with microexons lacked a HET domain. [Link](https://doi.org/10.1016/j.funbio.2011.11.009)
6. Dyrka et al. 2014, Genome Biology and Evolution. “Diversity and Variability of NOD-Like Receptors in Fungi.” Surveying 5,616 NLR candidates across 198 fungal genomes, it cited the *Tuber melanosporum* *nank* NACHT-ANK family as diversifying through alternative splicing of codon-sized microexons. [Link](https://doi.org/10.1093/gbe/evu251)
7. Wojciechowski et al. 2022, PLoS Computational Biology. “Exploring a diverse world of effector domains and amyloid signaling motifs in fungal NLR proteins.” PUP and HET domains were completely absent from basidiomycete NLRs despite occurring in non-NLR proteins; *Tuber* NACHT-ANK NLR mini-exons were noted from earlier work. [Link](https://doi.org/10.1371/journal.pcbi.1010787)
8. Ament-Velásquez & Saupe 2026, Genome Biology and Evolution. “NOD-Like Receptor Genes Undergo Diversity-Enhancing Evolution in a Fungal Species Complex.” Contrasted high internal conservation, a possibly universal NLR diversification route, with lineage-specific strategies such as alternative splicing of codon-sized mini exons in ANK-repeat NLRs of *Tuber melanosporum*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13449251/)
9. Saupe 2000, Microbiology and Molecular Biology Reviews. “Molecular Genetics of Heterokaryon Incompatibility in Filamentous Ascomycetes.” A review of incompatibility genes in *Neurospora crassa* and *Podospora anserina* reported that alleles generally diverged extensively, but that single amino acid differences could trigger incompatibility. [Link](https://doi.org/10.1128/mmbr.64.3.489-502.2000)

## Related conjectures

- [15. Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long](../../05-genome-rearrangement/015-one-codon-exons-in-a-marine-alga/conjecture.md)
- [1. Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons](../../03-splicing/001-exons-shorter-than-a-codon/conjecture.md)
- [317. Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET](../../07-cellular-complexity/317-het-domains-in-bacteria/conjecture.md)
- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Tandem arrays of one-codon exons may encode a variable segment in fungal proteins with the HET cell-death domain (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/92

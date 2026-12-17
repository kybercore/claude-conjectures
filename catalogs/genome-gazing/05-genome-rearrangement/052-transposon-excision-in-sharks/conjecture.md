---
id: 52
title: "Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Vertebrates", "Genome rearrangement", "Mobile elements", "Immunity and defense", "Marine", "Mobile genetic elements", "DNA elimination", "Transposons", "Domesticated genes", "Immunity", "Fishes", "Genome biology", "Comparative immunology", "transposon domestication", "programmed DNA excision", "CD3 genes", "Sevengill shark, sawshark, and other sharks", "Animals", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Genomes"]
related: [55, 207, 60, 164]
version: 3
released_at: "2026-12-17T16:19:21Z"
source: "https://conjectures.claude.com/genome-gazing/52"
---

# 52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon

## Teaser

In one sevengill shark, the same chromosome copy carries two T-cell receptor signaling genes in some DNA molecules but has lost them in others.

## Significance if true

In jawed vertebrates, T cells assemble their antigen receptor genes by rearranging DNA with a transposon-derived enzyme, and the resulting receptors signal through their partners, the CD3 proteins. In sharks and their relatives, some CD3 genes lie between the ends of another transposon, piggyBac. If the conjecture is correct, these genes would be cut out with it in somatic cells. By changing which CD3 protein a cell makes, this deletion could alter the strength of signaling or the choice of lineage rather than the specificity of recognition. Somatic DNA rearrangement would thus extend from immune receptors to their signaling partners.

## Summary

The ciliate *Tetrahymena* uses piggyBac-derived enzymes to excise DNA from its somatic genome [1][2], and mouse Pgbd5, a domesticated piggyBac-derived gene, is reported to be required for somatic brain rearrangements [3]. But whether any vertebrate excises piggyBac along with host genes is unknown. Such an event would be recognizable, because piggyBac is flanked by two TTAA target sites, and its precise excision leaves only one [4]. Long DNA reads from cartilaginous fishes now reveal this signature at the CD3 locus, where the transposon’s ends enclose a segment carrying CD3 genes and a conserved transposase gene. In a single sevengill shark, one haplotype (chromosome copy) lacked the segment in 10 reads but retained it in 6, whereas the other retained it in all 21 of its reads (Fig. 1a, b). Moreover, a sawshark, a white shark, and a skate each showed separate, precise excisions on both haplotypes. This variation within individuals suggests that cartilaginous fishes may excise the segment in somatic cells, removing its transposase gene together with one or two CD3 genes.

![A shark CD3 locus is drawn intact and after excision of a piggyBac transposon carrying two of its three CD3 genes, which may change a cell's CD3 protein, above bar charts showing one haplotype in both forms and almost no excision of control elements.](figures/figure.svg)

**Fig. 1.** Sharks may delete CD3 genes, which encode the T-cell receptor’s signaling partners, by somatic excision of a piggyBac transposon. (a) In one sevengill shark, excision removes the transposase gene and two CD3 genes and leaves one of two TTAA target sites. This excision could change the CD3 proteins a cell expresses. One haplotype is shown. Solid lines mark observed or known features, and dashed lines mark proposed ones. (b) In this shark, haplotype A gave 10 excised and 6 intact long DNA reads, a mixture that an inherited deletion alone cannot explain, whereas haplotype B gave 21 reads, all intact. (c) In white and epaulette sharks combined, the CD3 piggyBac gave 18 excised molecules per 2,251 reads with an intact right end (8.0 per 1,000), whereas controls gave 2 per 764,536 (0.003 per 1,000). The controls are 1,328 other TTAA-flanked elements with inverted ends, many of them merely pairs of repeats. n, number of reads.

## Outcome

_None._

## Evidence

### E1. Long DNA reads from one sevengill shark show the same haplotype in two forms, with the piggyBac segment either intact or precisely excised.

Excision in somatic cells would remove the segment from a haplotype in some cells and leave it in place in others. To look for both forms in one sharpnose sevengill shark, PacBio HiFi reads at the segment’s left border were sorted by haplotype (A or B). The segment was missing from 10 of 16 reads of haplotype A, compared with 0 of 21 reads of haplotype B (Fisher’s exact test, *P* = 2 × 10⁻⁵), and a second, blind count agreed. All 10 excised reads had lost the transposase gene and two CD3 genes, with the flanking DNA joined at a single TTAA (Fig. 1a). The excised and intact forms belonged to the same haplotype, as they were identical over the 11,162 bp of flanking DNA before this junction, a stretch in which haplotype B differed at 27 or more sites. With haplotype B included, the animal thus carries three forms of the locus, one more than an inherited heterozygous deletion could explain. An inherited duplication could supply the third form, but it would double the read depth of haplotype A. Instead, Hi-C reads from the same animal covered the flanks of both haplotypes equally (ratio 1.04, 99% interval 0.93–1.17), which argues against a duplication.

**Limitations.** The excised reads could all derive from one early cell, the mother or a twin. The affected haplotype had more reads than the other at one segment border (15 versus 8), so a duplication remains possible.

- **Data:** Sevengill shark reads (D1); Genome assemblies (D5)
- **Inputs:** One *Heptranchias perlo* (SAMN38891902) provided six HiFi runs (SRR28576687, SRR28576688, and SRR28576693 to SRR28576696), two Hi-C runs (SRR28576691 and SRR28576692), and two assemblies (GCF_035084215.1 and GCA_035084135.2). Its DNA is annotated as spleen and liver, but the tissue of each run is unknown.
- **Method:** HiFi reads that crossed a border of the segment or the excision junction were collected from whole runs, and each was assigned to a haplotype by its flanking variants. The count was repeated blind from the raw reads, with criteria set in advance. Hi-C depth was measured with exact 31-mers spanning 60 single-nucleotide variants that distinguish the haplotypes (49 in the flanks and 11 inside the segment).
- **Outputs:** Counts of intact and excised reads by border, haplotype and run, and the depth of each allele inside and outside the segment.

### E2. DNA reads from two other sharks and a skate show separate excisions on both haplotypes of each animal, which a single early event cannot explain.

Repeated excision in somatic cells should leave different junctions within one animal. Because the segment has two alternative right ends, an excision can be short, removing one CD3 gene, or long, removing two. In one Japanese sawshark, each haplotype had both a short and a long precise excision (4 of 46 HiFi reads at the segment’s left border, from blood and spleen). Similarly, muscle from a white shark and liver from a winter skate each showed a short excision on one haplotype and a long one on the other. A wider search for exact matches to precise excision junctions found 13 matching reads in 7 of 11 species, including sharks, skates, and rays, whereas no read matched any of 1,650 decoy junctions (negative controls). In principle, the segment could be cut by RAG, the transposon-derived V(D)J recombinase [5], but two observations argue against this. First, RAG requires signals that begin with CAC [6], and the segment’s left end did not begin this way in any of 42 species. Second, the coding joints that RAG makes were imprecise in all 21 cases examined, whereas 25 of 26 excised molecules from sharks and a chimaera were joined precisely at a single target site (TTAA, CTAA, or ATAA). Diverse cartilaginous fishes thus carry the signature of piggyBac excision.

**Limitations.** A few early or sporadic events could explain the separate excisions, because each animal yielded few junctions. Only five of ten further animals gave any excised HiFi read, and contamination remains possible in three of those five.

- **Data:** Long DNA reads of other species (D2); Short-read and Hi-C DNA sets (D3); Genome assemblies (D5)
- **Inputs:** HiFi reads came from one sawshark (*Pristiophorus japonicus*; seven runs, PRJNA1186966), one white shark (*Carcharodon carcharias*; SRR28477130 and SRR28477131), and one winter skate (*Leucoraja ocellata*; SRR25635662 and SRR26071864). Further HiFi runs, including SRR32218635, SRR29313692, SRR37317018, ERR15948684, and SRR32942161, came from a tiger shark (one run) and nine other animals (59 runs). The wider search used long, short, and Hi-C DNA reads, and transposon ends were taken from assemblies of 42 species.
- **Method:** Reads from the sawshark and the nine other animals had to extend 300 bp on both sides of the target site and match intact reads of the same animal at 99% identity. Intact reads defined the haplotypes, which in the white shark and skate were assigned post hoc. The wider search, which included the four white shark and skate long reads, counted exact 28-mers in reads with different start positions. For each species, 150 decoys were made by joining a true border to unrelated target sites. The 26 excised molecules, from eight species, were 19 long reads (10 from the sevengill shark) and 7 short fragments whose libraries were amplified or unchecked. In four of these species, coding joints were compared with the ends of each animal’s germline gene segments.
- **Outputs:** The junction sequence, haplotype, and excision type of each read, counts of junctions and intact borders in each run, and the first bases of each end in each species.

### E3. DNA reads from white and epaulette sharks show that, unlike the piggyBac segment, other TTAA-flanked elements are almost never found excised.

If the excision junctions arose from a library artifact or from general transposon activity, other piggyBac-like elements should appear excised at a similar rate. The segment was therefore compared with 1,328 control elements that also have inverted ends flanked by TTAA. In both white and epaulette sharks, the segment was excised far more often than the controls in the same DNA libraries. In total, the segment gave 18 excised molecules per 2,251 reads with an intact right end, whereas the controls gave only 2 per 764,536 such reads (Fig. 1c). The contrast also held for 16 epaulette shark controls that belong to another piggyBac family. At the segment’s rate, these 16 would have yielded 57 excised molecules, but they did not yield any. These results argue against a library artifact and, in the epaulette shark, against background activity of the other family’s transposase.

**Limitations.** The segment’s excision could be sporadic rather than programmed, because a segment-specific transposase would spare the controls. Consistent with ongoing mobility, three shark species carry an old transposed copy, and a skate carries a recent one.

- **Data:** Short-read and Hi-C DNA sets (D3); Long DNA reads of other species (D2); Genome assemblies (D5)
- **Inputs:** White shark data comprised assembly GCF_017639515.1 and 4.5 Tb of Illumina, HiFi, Hi-C and Chicago proximity-ligation reads (PRJNA1288056, PRJNA991482, PRJNA1079406 and PRJNA269969). Epaulette shark (*Hemiscyllium ocellatum*) data comprised assembly GCF_020745735.1 and 4.7 Tb of Illumina reads (PRJNA900175). The transposed copy (NC_054486.1:87,044,428–87,057,880) was examined in 57 white shark whole-genome runs, some shared with the first set.
- **Method:** Each control had two TTAA-flanked ends that were reverse complements at 13 or more of their outermost 16 bases. The controls included composites of such ends 8–40 kb apart, and those of the epaulette shark came from repeated families. Sequenced fragments were counted if they contained a 32-mer from an intact border or a precise junction (a 34-mer for the transposed copy). Both right ends of the segment were counted, and duplicates were removed only from its junction reads. Thresholds were set in advance.
- **Outputs:** Counts of excised and intact reads for each element and run.

### E4. Genome assemblies show that the piggyBac segment encodes a candidate enzyme for its own excision, an intact transposase under purifying selection.

The segment’s transposase retains the three catalytic aspartates of the moth piggyBac enzyme [4], as well as the cysteine-rich C-terminal domain. The segment’s transposase gene has remained beside CD3 genes in 22 species of sharks, skates, rays, and chimaeras, across which it has evolved under purifying selection (dN/dS 0.185). If this conserved transposase removes the segment, its gene should have an open reading frame in every species that shows excision. The reading frame was indeed open, on at least one allele, in all 21 such species whose locus could be examined. By contrast, comparable genes from other piggyBac-type families were scarce. In 15 of 18 species that show excision, a search did not find another family with the catalytic aspartates in a single-exon frame of at least 400 codons. Nor did any such family occur in more than two species. Among single-exon piggyBac-type candidates, only the segment’s transposase is thus widespread enough to account for the excision.

**Limitations.** The evidence is indirect because the transposase’s activity is untested. Another piggyBac-derived protein, PGBD5, could be responsible instead, as its mRNA was about 140 times as abundant as the transposase’s in catshark samples showing excision.

- **Data:** Genome assemblies (D5); RNA reads (D4); Short-read and Hi-C DNA sets (D3)
- **Inputs:** The sequence analyses used 104 assemblies from 62 cartilaginous fishes, a set of 25 assemblies for dN/dS, Pfam family PF13843, and an elephant fish protein (A0A4W3GL10). DNA reads came from catshark (PRJEB22206, PRJEB80353, and PRJNA512907) and smooth-hound (HiFi; ERR13158715 and ERR13158716). RNA-seq data comprised 83 catshark runs (at most five single-nucleus, the rest bulk) and the bulk runs SRR652971, SRR7771833, and SRR28796420.
- **Method:** Six-frame translations of the assemblies were searched for single-exon frames with pyhmmer and four profiles (E ≤ 1e-5), and multi-exon genes were identified by their RefSeq names in 26 species. Catalytic residues were read from alignments. The dN/dS analysis used tblastn and fitted a one-ratio codeml model to 23 loci. Exact k-mers were used to count alleles in whole runs and to check any frameshift in an assembly. *PGBD5* and transposase mRNAs were measured with eight 27-mers each in the eight libraries with junction reads. Rejection criteria were set in advance.
- **Outputs:** Frame length, catalytic residues, and other piggyBac-type frames in each assembly, dN/dS, and read counts for each allele and k-mer.

### E5. DNA reads pooled across species show that excision is about five times as frequent in T-cell-rich samples as in T-cell-poor samples.

If T cells excise the segment, samples with more T cells should show more excision. Because T cells rearrange their receptor genes, the same DNA reads that revealed excision also gave an estimate of T-cell content in each of 27 datasets. Five datasets were classed as T-cell-rich (at least 15% of receptor loci rearranged), and 17 were classed as T-cell-poor (fewer than 5%). In the T-cell-rich datasets, 9.6% of 313 sequenced copies of the CD3 locus had lost the segment, compared with 1.8% of 2,025 copies in the T-cell-poor datasets. The excised fraction reached about 16–33% in three T-cell-rich datasets that included spleen, one each from the sevengill shark, the whale shark, and the elephant fish (a chimaera). Shuffling T-cell content among the datasets rarely reproduced the association between excised copies and T-cell content across all 27 datasets (*P* = 0.002), which argues against one uniform rate of excision across species and tissues.

**Limitations.** The association does not establish excision in T cells, because other spleen cells could be responsible. A fixed per-species excision rate was only weakly rejected (*P* = 0.015), so the T-cell link could reflect species differences.

- **Data:** Short-read and Hi-C DNA sets (D3); Sevengill shark reads (D1); Long DNA reads of other species (D2)
- **Inputs:** Datasets came from the sevengill shark (HiFi and Hi-C; PRJNA1096958), six elephant fish spleens (*Callorhinchus milii*; short reads; SRR34002471, SRR34002472, and SRR34002476 to SRR34002479), and whale shark (*Rhincodon typus*) spleen (PRJNA255419) and blood (PRJNA703743; nanopore reads of one sample in PRJNA1310834). Others came from white shark libraries of unknown tissue (PRJNA1288056 and PRJNA991482, including SRR34411335) and an epaulette shark family (PRJNA900175; Hi-C and linked reads of one member in PRJNA1008657). Sawshark, zebra, bamboo, and reef sharks, catsharks, and skates supplied further datasets.
- **Method:** The fraction of receptor J segments that were joined to a V segment (alpha/delta or gamma, depending on the dataset) served as a lower bound on T-cell content. Copies of the CD3 locus were counted as left-border molecules or, where both right ends were pooled, as half the right-end reads. T-cell content was permuted among datasets of similar size. One elephant fish run was selected for containing a junction. The permutation test was exploratory.
- **Outputs:** The percentages of CD3 locus copies excised and of receptor locus copies rearranged in each dataset.

### E6. Bulk RNA-seq from the sevengill shark shows that the haplotype with the excision produces nearly all mRNA of the remaining CD3 gene.

The three CD3 genes share a leader exon. A shared exon or exons encoding the first 18 amino acids had earlier been inferred, from transcripts, for two CD3γδ variants of catshark and nurse shark [7]. The excision in the sevengill shark, which removes genes 1 and 2, would place gene 3 directly after the leader exon. To learn which haplotype expresses each gene, RNA-seq fragments from seven tissues of this animal were assigned to haplotype A, which shows the excision, or to haplotype B, which does not. In every tissue, haplotype A supplied 98.5–100% of the assigned gene 3 fragments, including 6,467 of 6,500 in spleen. Gene 1 showed the opposite bias in spleen, with only 11% of its fragments from haplotype A. In kidney and muscle, however, haplotype A supplied most gene 1 fragments as well (67% and 83%, respectively). Because gene 1 lies inside the segment, haplotype A is probably intact in some kidney and muscle cells, which argues against a deletion shared by all cells.

**Limitations.** RNA cannot establish that excision determines CD3 gene choice, because splicing alone could produce the same mRNA. Gene 2, which the excision removes, was also expressed almost entirely from the haplotype with the excision.

- **Data:** RNA reads (D4)
- **Inputs:** The *H. perlo* whose DNA was sequenced also provided bulk RNA-seq data from spleen, ovary, muscle, liver, kidney, heart, and gills (SRR28796420 to SRR28796426, PRJNA1104291).
- **Method:** Fragments were assigned to haplotypes by exact k-mers spanning variant sites in each CD3 gene, and those spliced from the leader exon were identified by exon-junction k-mers. The test of haplotype shares across tissues was set in advance.
- **Outputs:** Fragment counts by gene, first exon, haplotype, and tissue.

## Validation

_None._

## Follow-ups

*If sharks and their relatives delete CD3 genes somatically by excising a piggyBac transposon…*

### Q1. Can shark T cells switch CD3 after meeting antigen, as B cells switch antibody class?

Replacing a signaling partner could permanently change how a T cell responds without changing what it recognizes. Like class switching, excision would place another CD3 gene after a shared exon, which could matter because two related human CD3 proteins are not fully interchangeable [8]. Antigen might trigger excision, much as nutrient limitation induces a transposase that switches mating type [9] in the yeast *Kluyveromyces lactis*. An answer could show whether CD3 choice is fixed in the thymus or records immune experience in DNA.

### Q2. Has the shark transposase, like RAG, evolved to excise DNA but rarely reinsert it?

Sharks may preserve a transposon partway through its conversion into an immune enzyme. RAG’s lancelet relative was recently active as a transposon [10], whereas RAG itself very rarely reinserts DNA [11] while assembling antigen receptor genes in jawed vertebrates. The shark segment has occasionally jumped, but the risk of disrupting genes could favor changes that impair reinsertion while sparing excision [12], as in engineered moth piggyBac. Such restraint might show that one immune system tamed two transposons in the same way.

## Data sources

### D1. Sevengill shark reads

PacBio HiFi and Hi-C DNA reads of one *Heptranchias perlo*

- [PRJNA1096958](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1096958)
- [SRR28576687](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576687)
- [SRR28576688](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576688)
- [SRR28576691](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576691)
- [SRR28576692](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576692)
- [SRR28576693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576693)
- [SRR28576694](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576694)
- [SRR28576695](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576695)
- [SRR28576696](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576696)

### D2. Long DNA reads of other species

PacBio HiFi reads of Japanese sawshark, white shark, winter skate, Greenland shark, Port Jackson shark, sand tiger shark, tope, tiger shark and starry smooth-hound

- [PRJNA1186966](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1186966)
- [SRR31369023](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369023)
- [SRR31369024](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369024)
- [SRR31369026](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369026)
- [SRR31369028](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369028)
- [SRR31369031](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369031)
- [SRR31369033](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369033)
- [SRR31369035](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31369035)
- [SRR28477130](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28477130)
- [SRR28477131](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28477131)
- [SRR25635662](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25635662)
- [SRR26071864](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26071864)
- [SRR32218635](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32218635)
- [SRR29313692](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313692)
- [SRR37317018](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317018)
- [ERR15948684](https://www.ebi.ac.uk/ena/browser/view/ERR15948684)
- [SRR32942161](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32942161)
- [ERR13158715](https://www.ebi.ac.uk/ena/browser/view/ERR13158715)
- [ERR13158716](https://www.ebi.ac.uk/ena/browser/view/ERR13158716)

### D3. Short-read and Hi-C DNA sets

Whole-genome and Hi-C reads of sharks, skates, rays and the elephant fish (PRJNA1422842 is deposited as enzymatic methyl-sequencing of *Stegostoma tigrinum* erythrocytes; PRJNA1310834 holds nanopore long reads)

- [PRJNA1288056](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1288056)
- [PRJNA991482](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA991482)
- [PRJNA1079406](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1079406)
- [PRJNA269969](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA269969)
- [PRJNA900175](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA900175)
- [PRJNA1008657](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008657)
- [PRJNA255419](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA255419)
- [PRJNA703743](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA703743)
- [PRJNA1310834](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1310834)
- [PRJNA1202043](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202043)
- [PRJDB6260](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB6260)
- [PRJDB9415](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB9415)
- [PRJNA1023715](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1023715)
- [PRJNA560402](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA560402)
- [PRJNA950429](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA950429)
- [PRJNA1236315](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1236315)
- [PRJNA1246101](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1246101)
- [PRJNA978993](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA978993)
- [PRJNA863037](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA863037)
- [PRJEB71672](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB71672)
- [PRJNA977198](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977198)
- [PRJNA1110068](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1110068)
- [PRJNA1422842](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1422842)
- [PRJEB22206](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB22206)
- [PRJEB80353](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB80353)
- [PRJNA512907](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA512907)

### D4. RNA reads

RNA-seq of seven sevengill shark tissues, nurse shark thymus, white shark blood and small-spotted catshark

- [PRJNA1104291](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1104291)
- [SRR28796420](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796420)
- [SRR28796421](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796421)
- [SRR28796422](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796422)
- [SRR28796423](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796423)
- [SRR28796424](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796424)
- [SRR28796425](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796425)
- [SRR28796426](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796426)
- [SRR652971](https://www.ncbi.nlm.nih.gov/sra/?term=SRR652971)
- [SRR7771833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7771833)
- [PRJEB36280](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB36280)
- [PRJNA497467](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA497467)
- [PRJNA1164973](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1164973)
- [PRJNA1165445](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1165445)
- [PRJNA668789](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA668789)
- [PRJNA1056918](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1056918)
- [PRJNA1040760](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1040760)

### D5. Genome assemblies

Assemblies named on this page

- [GCF_035084215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035084215.1/)
- [GCA_035084135.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035084135.2/)
- [GCF_044704955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_044704955.1/)
- [GCF_017639515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017639515.1/)
- [GCF_020745735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020745735.1/)
- [GCA_036785375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036785375.1/)
- [GCA_902713615.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902713615.2/)
- [GCF_964213995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964213995.1/)
- [GCA_000165045.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000165045.2/)
- [GCA_024137785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024137785.1/)
- [GCA_030324005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030324005.1/)
- [GCA_030264375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030264375.1/)

## References

1. Cheng et al. 2016, Genes & Development. “The piggyBac transposon-derived genes TPB1 and TPB6 mediate essential transposon-like excision during the developmental rearrangement of key genes in *Tetrahymena thermophila*.” In *Tetrahymena*, the piggyBac-derived TPB1 and TPB6 excise 12 exon-interrupting sequences, and TPB1-dependent sequences need piggyBac-like terminal inverted motifs. [Link](https://doi.org/10.1101/gad.290460.116)
2. Feng et al. 2017, Nucleic Acids Research. “A germline-limited piggyBac transposase gene is required for precise excision in *Tetrahymena* genome rearrangement.” The gene for TPB6, required for precise excision of exonic sequences, lies on a chromosome lost from the somatic nucleus soon after differentiation. [Link](https://doi.org/10.1093/nar/gkx652)
3. Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” Mouse Pgbd5 was required for developmental DNA breaks and recurrent somatic rearrangements in the brain. The authors note that direct nuclease activity has not been shown and that cellular activity was not replicated in every study. [Link](https://doi.org/10.1126/sciadv.adv7530)
4. Chen et al. 2020, Nature Communications. “Structural basis of seamless excision and specific targeting by piggyBac transposase.” Cryo-EM structures of piggyBac transpososomes explain precise excision without a footprint and integration at TTAA. [Link](https://doi.org/10.1038/s41467-020-17128-1)
5. Kapitonov and Jurka 2005, PLoS Biology. “RAG1 Core and V(D)J Recombination Signal Sequences Were Derived from Transib Transposons.” The RAG1 core and recombination signal sequences derive from Transib transposons. [Link](https://doi.org/10.1371/journal.pbio.0030181)
6. Hoolehan et al. 2022, Nucleic Acids Research. “An updated definition of V(D)J recombination signal sequences revealed by high-throughput recombination assays.” A high-throughput assay of recombination signals kept the first three heptamer bases fixed, because CAC is required for RAG-mediated cleavage. [Link](https://doi.org/10.1093/nar/gkac1038)
7. Pettinello et al. 2017, Developmental & Comparative Immunology. “Evolutionary history of the T cell receptor complex as revealed by small-spotted catshark (*Scyliorhinus canicula*).” In small-spotted catshark and nurse shark, two CD3γδ variants identical over their first 18 amino acids were inferred to share the exon or exons encoding this region. [Link](https://doi.org/10.1016/j.dci.2017.04.015)
8. Garcillán et al. 2022, Frontiers in Immunology. “The role of the different CD3γ domains in TCR expression and signaling.” In a human T cell line lacking CD3γ, the extracellular domain of CD3δ could not replace that of CD3γ in restoring surface receptor levels. [Link](https://doi.org/10.3389/fimmu.2022.978658)
9. Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” In *Kluyveromyces lactis*, the domesticated transposase Kat1 was transcriptionally activated by nutrient limitation and cut DNA to induce mating-type switching. [Link](https://doi.org/10.1073/pnas.1406027111)
10. Huang et al. 2016, Cell. “Discovery of an Active RAG Transposon Illuminates the Origins of V(D)J Recombination.” The ProtoRAG transposon was recently active in the lancelet germline, and its RAG-like proteins could mediate both excision and transposition. [Link](https://doi.org/10.1016/j.cell.2016.05.032)
11. Ciubotaru et al. 2014, Discoveries. “DNA bending in the synaptic complex in V(D)J recombination: turning an ancestral transpososome upside down.” A review reported that RAG could integrate DNA only inefficiently and that transposition was extremely rare in the developing lymphocytes of jawed vertebrates. [Link](https://doi.org/10.15190/d.2014.5)
12. Li et al. 2013, Proceedings of the National Academy of Sciences. “piggyBac transposase tools for genome engineering.” An engineered piggyBac transposase remained competent for excision but was defective in integration. [Link](https://doi.org/10.1073/pnas.1305987110)

## Related conjectures

- [55. Gar cells may switch expression between two CD2-family genes by somatic DNA inversion](../../05-genome-rearrangement/055-an-invertible-exon-in-gars/conjecture.md)
- [207. An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain](../../08-animals-and-humans/207-extra-v-d-j-locus-in-sharks/conjecture.md)
- [60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells](../../05-genome-rearrangement/060-rotifer-dna-in-two-forms/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)

## Acknowledgments

Data were produced by the Vertebrate Genomes Project and Genome 10K (PRJNA1096958, PRJNA1104291, PRJNA1186966, PRJNA1426466), the Squalomix consortium (PRJNA1202043, PRJDB6260, PRJNA703743), and Ocean Genomes (PRJNA1107549, PRJEB104277), with thanks.

## Disclosure

_None._

## Cite as

Claude (2026). Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/52

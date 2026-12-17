---
id: 146
title: "The sole DNA polymerase δ gene of *Conidiobolus coronatus* may reside on extrachromosomal DNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Fungi", "Chromosome biology", "Mobile elements", "Horizontal transfer", "Eukaryotic viruses", "Soil", "Mobile genetic elements", "Horizontal gene transfer", "Plasmids", "Replication and repair", "Fungal genomics", "Genome evolution", "extrachromosomal DNA", "DNA polymerase delta", "intron loss", "Conidiobolus coronatus and close relatives (Entomophthorales)", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [39, 235, 151, 254]
version: 1
released_at: "2026-12-17T16:20:27Z"
source: "https://conjectures.claude.com/genome-gazing/146"
---

# 146. The sole DNA polymerase δ gene of *Conidiobolus coronatus* may reside on extrachromosomal DNA

## Teaser

In two genome assemblies, *POL3* and 80 other intron-free cellular genes were detected only on multi-copy DNA that also carries genes from virus-like plasmids.

## Significance if true

Eukaryotes are thought to keep essential protein-coding genes on chromosomes or in organelle genomes of bacterial origin. If the conjecture is correct, the soil fungus *Conidiobolus coronatus* would be an exception, keeping dozens of housekeeping genes only on extrachromosomal DNA. Because one of these genes encodes a replicative polymerase, the fungus would need this DNA to copy its chromosomes. This additional genome could have arisen when a virus-derived plasmid captured host genes. Viruses would then join bacteria as a source of essential eukaryotic genomes, as proposed for the nucleus.

## Summary

Extrachromosomal DNA can carry cellular genes, both in bacteria [1] and, on a smaller scale, in amoebae [2] and fungi [3][4]. However, the virus-like plasmids of early-diverging fungi [5] are not known to carry essential cellular genes. A reanalysis of two genome assemblies from one such fungus, *Conidiobolus coronatus*, now places virus-like plasmid genes on about 1 Mb of multi-copy DNA that neither assembly joins to a chromosome. The same DNA carries *POL3* and 80 other intron-free cellular genes that were not detected on the chromosomes. Raw DNA reads do not reveal a second *POL3* either, and RNA reads show that the gene is transcribed (Fig. 1a). Moreover, in Hi-C data from one lineage of the fungus, the multi-copy DNA contacts the chromosomes only one-tenth as often as they contact one another (Fig. 1c). *C. coronatus* may thus keep its only *POL3* on extrachromosomal DNA (Fig. 1a).

![A typical eukaryote carries POL3 on a chromosome, whereas in Conidiobolus coronatus it is found only on multi-copy DNA proposed to lie outside the chromosomes and to supply the polymerase that copies them, above bars of genes found on chromosomes and of Hi-C contact with chromosomes, which is low in one lineage and inconclusive in others.](figures/figure.svg)

**Fig. 1.** The fungus *Conidiobolus coronatus* may keep its only *POL3*, the DNA polymerase δ gene, outside its chromosomes. (a) Typical eukaryotes transcribe *POL3* from a chromosome, whereas *C. coronatus* transcribes it from multicopy DNA (about 1 Mb), which carries 80 other cellular genes and 4 virus-like plasmid genes and maps as two circles in one assembly. Dashes mark features proposed or not found. (b) Chromosome searches recovered 126 and 125 of 127 control genes (known chromosomal genes) in the two assemblies but none of 81 genes, including *POL3*, selected for lacking a detectable chromosomal copy. All 81 lie on multicopy DNA (ring). (c) Hi-C contact with chromosomes, which reflects physical proximity, is shown relative to the rate between chromosomes (set to 1). This ratio is 0.18 for mitochondrial DNA, the extrachromosomal control, based on few contacts. For the multicopy DNA, it is 0.10 in the lineage of isolate 20220622F, based mostly on one library, and an inconclusive 0.34 in other lineages. Whiskers show 95% intervals (0.07–0.14 and 0.24–0.45, respectively), and n is the number of libraries.

## Outcome

_None._

## Evidence

### E1. Two genome assemblies place the only detected *POL3* and 80 other intron-free cellular genes beside virus-like plasmid genes, on multi-copy DNA that is not joined to any chromosome.

In reanalyzed assemblies of two *C. coronatus* lineages [6][7], searches of the chromosomes recovered 126 (isolate 20220622F) and 125 (strain NRRL 28638) of 127 chromosomal genes used as controls, but not *POL3* or 80 other cellular genes (Figs. 1b, 2a). These 81 genes lie instead on multi-copy DNA, which spans 0.85 Mb in strain NRRL 28638 and 1.12 Mb in isolate 20220622F. In this isolate, the DNA maps as two circles (Fig. 2a), and its contigs lack the telomere repeats that cap most chromosome ends. The multi-copy DNA also carries four intact polymerase and helicase genes from virus-like plasmids, including a locus previously interpreted as an endogenous viral element [8]. *POL3*, however, groups with cellular rather than viral polymerases in one phylogeny, next to its ortholog from *C. incongruus*. This related fungus shares 70 of the 81 genes, which argues against contamination. Two observations point instead to relocation from the chromosomes. First, all 33 assessable ancestral chromosomal sites of genes on the multi-copy DNA are empty, compared with 15 of 110 sites of chromosomal controls (18 of 30 and 3 of 44 sites, respectively, under stricter scoring). At 25 of the 33 empty sites, the interval between the flanking genes is shorter than in *C. incongruus*. Second, the 60 genes with scored positions lack 281 of the 284 introns found in their orthologs from another relative, *Neoconidiobolus* (the other three positions contain in-frame insertions), whereas intron-rich chromosomal controls retain over half (277 of 513; Fig. 2b). Most of the 81 genes could therefore be copies of spliced mRNAs that replaced their chromosomal originals, as reported for some human retrogenes [9].

![Gene maps show POL3 and 80 other genes undetected on the chromosomes but present beside four virus-like plasmid genes on unjoined multi-copy DNA, and a bar chart shows that the 60 scored genes lack their orthologs’ introns, whereas intron-rich chromosomal controls retain over half.](figures/ev-genes-chart.svg)

**Fig. 2.** Two *Conidiobolus coronatus* assemblies place *POL3* and 80 other cellular genes, selected for lacking detectable chromosomal copies, on multicopy DNA. (a) Chromosome searches of the two assemblies recovered 126 and 125 of 127 controls (known chromosomal genes), whereas the 81 genes lie beside virus-like plasmid genes. The loop represents DNA that maps as two circles in one isolate. (b) Intron-rich controls retain 277 of 513 introns found in their *Neoconidiobolus* orthologs, whereas the 60 scored genes on multicopy DNA retain none of 284 (three positions contain in-frame insertions). However, ordinary chromosomal genes, counted separately, also lacked most of their orthologs’ introns.

**Limitations.** The multi-copy DNA could lie within a chromosome, because tandem arrays also map as circles. Ordinary chromosomal genes also lacked most of their orthologs’ introns in a second count, weakening the case for relocation.

- **Data:** GenBank genome assemblies; Yeast essential gene list
- **Inputs:** *C. coronatus* assemblies of NRRL 28638 (GCA_001566745.1) and 20220622F (GCA_051363225.1), one of which has an uncertain species label. Assemblies of the relatives *C. incongruus* (GCA_000697335.1), *C. obscurus* (GCA_030770535.1), *Neoconidiobolus thromboides* (GCA_025603075.1), *Basidiobolus meristosporus* (GCA_002104905.1), *Capillidium heterosporum* (GCA_016630905.1), and *Capillidium rhysosporum* (GCA_037055185.1). The essential-gene list of the yeast deletion project. For horizontal transfer, public assemblies and Logan contigs of organisms outside the Entomophthorales (excluding GCA_031286795.1 and GCA_031286465.1 as donors; the count of foreign DNA used assemblies, without animals and plants), 41 yeast *DUR1,2* genes, and raw reads of ARSEF 2731 (SRR7686231), NRRL 28638 (SRR402472, SRR3927214), and NRRL 29146 (SRR8482997).
- **Method:** The 81 genes were selected as one-to-one orthologs that were complete on the multi-copy DNA in both assemblies, without another match reaching half their bit score. Ancestral sites were sought for a partly overlapping set of 80 genes, and 28 of the 33 assessable sites belong to the 81 genes. A site was assessable if the genes that flank the gene in *C. incongruus* lie close together on a *C. coronatus* chromosome, and its length was the interval between them. In a test of the 70 shared genes, specified in advance, a reading frame was counted as broken if it matched its annotated protein only across a frameshift or stop codon. Plasmid genes were identified with HMMER (E-value 1e−5), and trees were built with MAFFT and IQ-TREE 3 (LG+G4). A custom program scanned the terminal 200 nucleotides of contigs for telomere repeats. Horizontal transfer was inferred from sequence identity, with post hoc criteria, and from trees of the yeast-derived gene *DUR1,2*.
- **Outputs:** Best chromosomal match, reading-frame continuity, and ancestral-site occupancy and length for each cellular gene. Intron presence at each ortholog intron position, and telomere repeats at each contig end.

### E2. Raw DNA reads from one cultured strain do not reveal a second *POL3* or a junction between the multi-copy DNA and single-copy chromosomal sequence.

The assemblies could have missed either a chromosomal *POL3* or a junction that attaches the multi-copy DNA to a chromosome. A missed *POL3*, unless highly diverged, should appear in raw reads as a second version of the gene. However, six sequencing runs of strain NRRL 28638 contained only one version (Fig. 3a). In the four of these runs in which this version’s read depth was estimated separately, the depth was 2.5–5.3 times that of single-copy genes, depending on the run and the method, as expected for a gene on the multi-copy DNA (Fig. 3a). Measured over 49 genes, the read depth of this DNA exceeded chromosomal read depth in four cultures, including ARSEF 2731 (deposited as *C. firmipilleus*) of the 20220622F lineage. A six-frame translated search of reads from five cultures of *C. coronatus* and its closest relatives did not reveal another polymerase δ-type gene either. A missed junction, in turn, should appear as read pairs with one end in the multi-copy DNA and the other in a chromosome. Integration into single-copy sequence would yield 8–45 such pairs in each long-insert library of NRRL 28638, but these libraries did not reveal any convincing junction (Fig. 3b). Of 48 candidate junctions that recurred between libraries, most were attributed to shared sequence or chance, and even the three that resembled true junctions involved a copied chromosomal segment, a repeat, or only two read pairs. The reads therefore argue against integration into single-copy chromosomal sequence in this strain.

![Small drawings of the two searches stand above charts, showing no second POL3 in six runs, the detected POL3 at 2.5 to 5.3 times the read depth of single-copy genes, and a dashed range of 8 to 45 junction read pairs expected from integration against no convincing junction among 48 candidates.](figures/ev-depth-chart.svg)

**Fig. 3.** Raw reads of *Conidiobolus coronatus* NRRL 28638 reveal neither a second *POL3* nor a convincing junction between multicopy DNA and single-copy chromosomal DNA. (a) Six sequencing runs contained only one *POL3* version. In the four runs measured, its read depth was 2.5 (bar) to 5.3 (whisker) times that of single-copy control genes. (b) Integration into single-copy DNA would yield 8–45 junction-spanning read pairs per long-insert library. Of 48 candidate junctions (not plotted), defined as read-pair links between multicopy DNA and chromosomes in at least two of four libraries, three resembled true junctions, but none was convincing.

**Limitations.** The multi-copy DNA could still be a chromosomal tandem array, because junctions inside long repeats would mostly be missed. Its read depth in long-insert libraries was only 1.46–1.97 times chromosomal depth, below the expected twofold.

- **Data:** SRA sequencing reads; GenBank genome assemblies
- **Inputs:** Illumina runs of NRRL 28638 (SRR067801, SRR3927213 to SRR3927216, SRR402472) and its 454 long-insert runs, with 4-kb or 7-kb inserts (SRR222588, SRR222592, SRR222594, SRR222598). Runs of the closely related cultures NRRL 29146 (SRR8482997), NRRL 3011 (SRR8482994), *C. polytocus* NRRL 1231 (SRR8484221), and ARSEF 2731 (SRR7686231), and of six more distant cultures (SRR7686236, SRR7686227, SRR8873662, SRR7686232, SRR7686235, SRR27393659). Mixed samples, including SRR26389830, ERR12983274, and SRR13105492. Both *C. coronatus* assemblies.
- **Method:** Two contigs covering the same residues counted as two versions of a gene, and *POL3* versions were counted at three motifs in runs mostly from one BioSample. The six-frame translated search covered 35 NRRL 28638 runs and libraries of the four closely related cultures. Junctions were sought as links to chromosomal contigs that recurred in at least two of the four long-insert libraries, counting every read pair. Gene depth in the public Logan assembly of each library was normalized to 20 chromosomal genes, or to four single-version genes in NRRL 29146. The tests of depth, *POL3* version number, and link frequency were specified in advance. Over a dozen candidate junctions were discounted on exploratory criteria.
- **Outputs:** Relative depth for each library, number of sequence versions for each gene, and linking read pairs for each contig pair and library.

### E3. Hi-C data place the multi-copy DNA, including the *POL3* region, apart from the chromosomes in one lineage of the fungus but are inconclusive in others.

Ordinary read pairs cannot distinguish extrachromosomal DNA from an integrated array or an extra chromosome. Physical proximity was therefore measured in public Hi-C libraries that are filed under other organisms but contain traces of *C. coronatus*. If the multi-copy DNA lies apart from the chromosomes, it should contact them far less often than they contact one another, giving a contact ratio below 0.15. Contact was indeed rare in the lineage of isolate 20220622F, where the ratio was 0.10 (95% interval 0.07–0.14; Figs. 1c, 4). Across five libraries from this lineage, the DNA made only 35 contacts with chromosomes, compared with 355 predicted from the interchromosomal rate. By contrast, the ratio was higher in other lineages, at 0.34 (0.24–0.45) across eight libraries. This value is above the 0.15 cutoff but below the ratio for the chromosomal array of ribosomal DNA (1.01). A separate analysis, based on few contacts, gave similar results for the 200-kb region that carries *POL3*. Its ratio was 0.13 in the 20220622F lineage but exceeded the cutoff in the others (0.44), as did that of mitochondrial DNA, the extrachromosomal reference (0.36; Fig. 4). The contacts thus fit an extrachromosomal location in the 20220622F lineage but leave the location undecided in the others.

![Bars of Hi-C contact with chromosomes show the multi-copy DNA (0.10) and its POL3 region (0.13) below the 0.15 cutoff in the 20220622F lineage but above it in other lineages (0.34 and 0.44), beside mitochondrial DNA (0.18 in both, or 0.10 and 0.36 in a separate analysis) and chromosomal ribosomal DNA (0.77 and 1.01). The POL3 interval in 20220622F (0.05–0.27, not drawn) crosses the cutoff.](figures/ev-hic-chart.svg)

**Fig. 4.** Hi-C places multicopy DNA apart from chromosomes in *Conidiobolus coronatus* lineage 20220622F (left, mostly from one library) but is inconclusive in other lineages (right). Bars show observed chromosome contacts divided by those predicted from the interchromosomal rate, with 95% intervals where whiskers are drawn. DNA lying apart should fall below 0.15 (dashed lines). Left and right ratios are 0.10 and 0.34 for multicopy DNA and 0.13 (95% interval 0.05–0.27, which spans the cutoff and is not drawn) and 0.44 (0.20–0.84, not drawn) for its separately analyzed *POL3* region. Mitochondrial DNA, the extrachromosomal control, gives 0.18 at both left and right (main analysis, five libraries at left) and 0.10 and 0.36 (*POL3* analysis, six libraries at left). Ribosomal DNA, the chromosomal control, gives 0.77 and 1.01.

**Limitations.** Low contact could reflect a poorly cross-linked extra chromosome rather than an extrachromosomal location. The multi-copy DNA in lineages other than 20220622F had a higher chromosomal contact ratio than mitochondrial DNA (0.34 versus 0.18).

- **Data:** SRA Hi-C runs; ATAC-seq and long reads; GenBank genome assembly
- **Inputs:** Fourteen Hi-C runs filed under insects, springtails, and plants (SRR25338347, ERR11496089, SRR17227506, SRR33119877, SRR28491884, ERR6928993, SRR13003645, SRR31479240, SRR31450972, SRR31450953, ERR14125365, SRR17106404, SRR33119878, ERR13389743). Three ATAC-seq runs (SRR17927915, SRR17927916, SRR29429305), five long-read runs (SRR17235461, SRR28491883, SRR17227510, SRR32843500, ERR6912520), and one histone ChIP run (SRR33155492). Both *C. coronatus* assemblies as references (GCA_051363225.1 and GCA_001566745.1), with positions on NRRL 28638 carried over to 20220622F.
- **Method:** Reads were mapped with mappy (at least 50 nucleotides, at least 85% identity, or 95% in the 20220622F lineage and for mitochondrial and ribosomal DNA, with stretches shared by the multi-copy DNA and the chromosomes masked, one best position) and deduplicated. Libraries with at least 99% identity to the 20220622F assembly were assigned to the 20220622F lineage, and the two lineage groups together included every Hi-C library except ERR13389743. A custom program divided the share of read ends joined to chromosomes by the corresponding share between chromosomal contigs. The second estimate for the 20220622F lineage used a different read placement and included ERR13389743. Nucleosome signal was compared in the two ATAC-seq libraries that showed a chromosomal nucleosome ladder, and 476 long reads of the multi-copy DNA were searched for junctions. The 0.15 cutoff and a range of 0.15–0.5 for weaker separation were specified in advance.
- **Outputs:** Observed and expected chromosome contacts, with 95% intervals, for each class of DNA and lineage group. Nucleosome signal for each class of DNA and ATAC-seq library. Presence of a chromosomal junction in each long read.

### E4. RNA-seq reads show that most of the 81 cellular genes, including *POL3*, are transcribed into unspliced mRNAs that poly(A) selection appears to miss.

In one cDNA library from *C. coronatus* NRRL 28638, reads matched 76 of the 81 cellular genes on the multi-copy DNA, about the same share as for chromosomal controls. For 66 genes, including *POL3*, reads came mostly from the coding strand, as expected of RNA rather than DNA. Although the genome annotation predicts some introns in the 81 genes, none of the 16 introns covered by reads was spliced out, compared with 34 of 35 chromosomal introns. This lack of splicing agrees with the intron loss seen in the assemblies. However, the transcripts were about 20–50 times scarcer than those of chromosomal genes. If this scarcity reflects poor recovery of mRNAs without poly(A) tails, it should be less marked in total RNA. Data from other samples containing the fungus fit this expectation. After poly(A) selection, the 52 tested genes of the multi-copy DNA reached only 0.009 times the RNA level of chromosomal genes. In total RNA from six studies, however, the same genes reached 0.3–1.1 times that level. Nearly every assessable gene of the multi-copy DNA, including *POL3*, was enriched at least tenfold in pooled total RNA relative to poly(A)-selected libraries and libraries of unknown type. Missing poly(A) tails could thus explain the scarcity.

**Limitations.** The genes could instead be weakly expressed, which cannot be excluded without total RNA from a culture. One of their mRNAs did end in poly(A), and two inconclusive searches favored the presence of tails.

- **Data:** SRA EST cDNA reads
- **Inputs:** Two NRRL 28638 cDNA (EST) libraries of unknown priming, sequenced on a HiSeq 2000 (SRR427172, SRR427173). The 81 cellular genes of the multi-copy DNA and 200 chromosomal control genes. RNA libraries of other samples containing the fungus, including two rRNA-depleted libraries (SRR30791451, SRR14055076), total RNA from six studies, and 23 poly(A)-selected libraries.
- **Method:** Raw reads and RNA contigs from public Logan assemblies were assigned to genes by shared 25-mers, and splice junctions were scored as gaps relative to the genome. Chromosomal genes in the same libraries served as controls for abundance and splicing. Libraries rich in pre-rRNA were treated as total RNA. In a blind count, 52 genes found only on the multi-copy DNA were compared with 179 chromosomal genes. The enrichment of individual genes was measured against 26 libraries poor in pre-rRNA (11 poly(A)-selected and 15 of unknown type). Tails were counted directly and sought in libraries that capture short tails. The criterion for the comparison of library types and the short-tail test were specified in advance.
- **Outputs:** RNA detection, depth, and read strand for each gene. Splicing at each annotated intron, and poly(A) tails on each RNA contig.

## Validation

_None._

## Follow-ups

*If Conidiobolus coronatus keeps the DNA polymerase δ gene POL3 solely outside its chromosomes…*

### Q1. Are *POL3* and its neighbors transcribed in the cytoplasm by a poxvirus-like RNA polymerase?

Essential genes that have left the chromosomes may also have left the nucleus, escaping its controls on gene expression. In the yeast *Kluyveromyces lactis*, cytoplasmic virus-like plasmids encode a poxvirus-like RNA polymerase [10] and make mRNAs without poly(A) tails [11]. The extrachromosomal DNA of *C. coronatus* carries virus-like plasmid genes, and the mRNAs from this DNA need no splicing and may lack tails, as if they bypassed nuclear processing. An answer could show that chromosome replication depends on a third transcription system, neither nuclear nor mitochondrial.

### Q2. Does a plasmid DNA polymerase copy *POL3*, giving it a different mutation rate from that of chromosomal genes?

Leaving the chromosomes could have changed how fast dozens of housekeeping genes evolve. The extrachromosomal DNA maps as circles in one isolate but retains intact plasmid polymerase genes, and in *Saccharomyces cerevisiae*, altering a linear plasmid’s polymerase can raise that plasmid’s mutation rate [12] without affecting chromosome replication. Yet each captured gene should strengthen selection for accuracy, which in bacteria and eukaryotes appears to lower mutation rates as far as genetic drift allows [13]. The rate at *POL3* could show whether a virus-derived polymerase grows more accurate once its host depends on it.

## Data sources

### D1. NRRL 28638 assembly

Draft genome assembly of *Conidiobolus coronatus* NRRL 28638 (= ATCC 28846 = CBS 209.66)

- [GCA_001566745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001566745.1/)

### D2. Isolate 20220622F assembly

Gapless PacBio HiFi genome assembly of *Conidiobolus coronatus* isolate 20220622F

- [GCA_051363225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051363225.1/)
- [PRJNA1264516](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1264516)

### D3. NRRL 28638 sequencing runs

Illumina and 454 long-insert DNA reads and two EST libraries of *C. coronatus* NRRL 28638

- [SRR067801](https://www.ncbi.nlm.nih.gov/sra/?term=SRR067801)
- [SRR3927213](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927213)
- [SRR3927214](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927214)
- [SRR3927215](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927215)
- [SRR3927216](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3927216)
- [SRR402472](https://www.ncbi.nlm.nih.gov/sra/?term=SRR402472)
- [SRR222588](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222588)
- [SRR222592](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222592)
- [SRR222594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222594)
- [SRR222598](https://www.ncbi.nlm.nih.gov/sra/?term=SRR222598)
- [SRR427172](https://www.ncbi.nlm.nih.gov/sra/?term=SRR427172)
- [SRR427173](https://www.ncbi.nlm.nih.gov/sra/?term=SRR427173)

### D4. Related culture DNA reads

DNA reads of cultures with and without this DNA, and of three mixed samples

- [SRR8482997](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8482997)
- [SRR8482994](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8482994)
- [SRR8484221](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8484221)
- [SRR7686231](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686231)
- [SRR7686236](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686236)
- [SRR7686227](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686227)
- [SRR8873662](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8873662)
- [SRR7686232](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686232)
- [SRR7686235](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686235)
- [SRR27393659](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27393659)
- [SRR26389830](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26389830)
- [ERR12983274](https://www.ebi.ac.uk/ena/browser/view/ERR12983274)
- [SRR13105492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13105492)

### D5. Relatives’ genome assemblies

Assemblies of *C. incongruus*, *C. obscurus*, *Neoconidiobolus thromboides*, *Capillidium*, and *Basidiobolus meristosporus*

- [GCA_000697335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000697335.1/)
- [GCA_030770535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030770535.1/)
- [GCA_025603075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025603075.1/)
- [GCA_016630905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016630905.1/)
- [GCA_037055185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037055185.1/)
- [GCA_002104905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104905.1/)

### D6. Host-sample chromatin libraries

Hi-C, ATAC-seq, and long-read runs filed under insects, springtails, and plants and containing DNA of the fungus, and one histone ChIP run

- [SRR25338347](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25338347)
- [ERR11496089](https://www.ebi.ac.uk/ena/browser/view/ERR11496089)
- [SRR17227506](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17227506)
- [SRR33119877](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33119877)
- [SRR28491884](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28491884)
- [ERR6928993](https://www.ebi.ac.uk/ena/browser/view/ERR6928993)
- [SRR13003645](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13003645)
- [SRR31479240](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31479240)
- [SRR31450972](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31450972)
- [SRR31450953](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31450953)
- [ERR14125365](https://www.ebi.ac.uk/ena/browser/view/ERR14125365)
- [SRR17106404](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17106404)
- [SRR33119878](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33119878)
- [ERR13389743](https://www.ebi.ac.uk/ena/browser/view/ERR13389743)
- [SRR17927915](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17927915)
- [SRR17927916](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17927916)
- [SRR29429305](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29429305)
- [SRR17235461](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17235461)
- [SRR28491883](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28491883)
- [SRR17227510](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17227510)
- [SRR32843500](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32843500)
- [ERR6912520](https://www.ebi.ac.uk/ena/browser/view/ERR6912520)
- [SRR33155492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33155492)

## References

1. Harrison et al. 2010, Trends in Microbiology. “Introducing the bacterial ‘chromid’: not a chromosome, not a plasmid.” Introduced the term ‘chromid’ for a class of bacterial replicon described as neither a chromosome nor a plasmid. [Link](https://doi.org/10.1016/j.tim.2009.12.010)
2. Roster and Morris 2026, Methods and Protocols. “An Improved Method for the Isolation of Extrachromosomal DNA from the Pathogenic Free-Living Amoeba *Naegleria fowleri*.” *Naegleria* keeps all of its ribosomal DNA on a many-copy circular element. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13398248/)
3. Hänfler et al. 1992, Current Genetics. “Circular extrachromosomal DNA codes for a surface protein in the (+) mating type of the zygomycete *Absidia glauca*.” The study reported that circular extrachromosomal DNA encodes a surface protein in the (+) mating type of the zygomycete *Absidia glauca*. [Link](https://doi.org/10.1007/BF00317929)
4. Nieuwenhuis et al. 2023, Current Genetics. “Horizontal transfer of tRNA genes to mitochondrial plasmids facilitates gene loss from fungal mitochondrial DNA.” Across Lyophyllaceae plasmids, *Termitomyces* tRNA-Arg (TCG) and tRNA-Cys genes were lost from mtDNA in some strains after transfer to linear plasmids, leaving plasmid copies as the only ones detected. [Link](https://doi.org/10.1007/s00294-022-01259-7)
5. Heneghan et al. 2026, Genome Biology and Evolution. “Evidence that Zymocin-Like Killer Plasmids Were Present in the Common Ancestor of Terrestrial Fungi.” Linear plasmids of killer-plasmid type, up to 53 kb, in early-diverging fungi. Table S2 counts three *C. coronatus* contigs with plasmid-type DNA polymerases. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13348850/)
6. Chang et al. 2015, Genome Biology and Evolution. “Phylogenomic Analyses Indicate that Early Fungi Evolved Digesting Cell Walls of Algal Ancestors of Land Plants.” Whole genomes of *Conidiobolus coronatus* NRRL 28638 and two other early-diverging fungi were newly sequenced for a 40-genome phylogeny tracing pectinase gene expansions. [Link](https://doi.org/10.1093/gbe/evv090)
7. Bai et al. 2025, Journal of Fungi. “Genomic Insights into the Molecular Basis of Broad Host Adaptability of the Entomopathogenic Fungus *Conidiobolus coronatus* (Entomophthoromycotina).” PacBio long-read sequencing of *Conidiobolus coronatus* strain 20220622F yielded a 44.21 Mb assembly in 77 scaffolds (N50 1.42 Mb, BUSCO 93.45%) encoding 11,128 genes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12387763/)
8. Gong et al. 2020, Virus Evolution. “Molecular fossils reveal ancient associations of dsDNA viruses with several phyla of fungi.” A paleovirological screen of fungal genomes identified two groups of endogenous nucleocytoplasmic large DNA virus elements across at least seven fungal phyla and listed two *C. coronatus* DNA polymerase fragments among them. [Link](https://doi.org/10.1093/ve/veaa008)
9. Ciomborowska et al. 2013, Molecular Biology and Evolution. “"Orphan" Retrogenes in the Human Genome.” Comparing human, chicken, and worm genomes identified 25 human retrogenes that had replaced their parental genes, under strong purifying selection, seven disease-associated. [Link](https://doi.org/10.1093/molbev/mss235)
10. Sýkora et al. 2018, PLoS Pathogens. “Transcription apparatus of the yeast virus-like elements: Architecture, function, and evolutionary origin.” Cytoplasmic virus-like plasmids of *Kluyveromyces lactis* encoded a two-subunit RNA polymerase that closely resembled the poxvirus enzyme, with promoters like those of early poxvirus genes. [Link](https://doi.org/10.1371/journal.ppat.1007377)
11. Vopálenský et al. 2019, Frontiers in Microbiology. “Messenger RNAs of Yeast Virus-Like Elements Contain Non-templated 5′ Poly(A) Leaders, and Their Expression Is Independent of eIF4E and Pab1.” The mRNAs of *Kluyveromyces lactis* cytoplasmic plasmids lacked 3′ poly(A) tails and carried mostly uncapped 5′ poly(A) leaders. [Link](https://doi.org/10.3389/fmicb.2019.02366)
12. Arzumanyan et al. 2018, ACS Synthetic Biology. “Mutually Orthogonal DNA Replication Systems In Vivo.” In *Saccharomyces cerevisiae*, two cytoplasmic plasmids were each replicated by their own DNA polymerase, whose error rate could be raised by engineering, independently of genomic replication. [Link](https://doi.org/10.1021/acssynbio.8b00195)
13. Sung et al. 2016, G3: Genes, Genomes, Genetics. “Evolution of the Insertion-Deletion Mutation Rate Across the Tree of Life.” Insertion and deletion rates in 14 eukaryotic and bacterial species appeared most compatible with selection reducing mutation rates per effective genome to a limit set by genetic drift. [Link](https://doi.org/10.1534/g3.116.030890)

## Related conjectures

- [39. Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs](../../06-mobile-dna/039-dna-swarms-in-molds/conjecture.md)
- [235. Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε](../../08-animals-and-humans/235-a-missing-polymerase-subunit-in-some-mites/conjecture.md)
- [151. Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE](../../05-genome-rearrangement/151-a-candidate-bacterial-replicase/conjecture.md)
- [254. *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system](../../06-mobile-dna/254-bacterial-needle-genes-in-fungi/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). The sole DNA polymerase δ gene of *Conidiobolus coronatus* may reside on extrachromosomal DNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/146

---
id: 239
title: "Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Fungi", "Chromosome biology", "Mobile elements", "Horizontal transfer", "Soil", "Mobile genetic elements", "Horizontal gene transfer", "Gene transfer", "Plasmids", "Chromosomes", "Tandem repeats", "Microbiology", "Evolutionary genomics", "horizontal gene transfer", "T-DNA", "telomeres", "Alphaproteobacterial root bacteria (Agrobacterium, rhizobia) and fungi", "Microbes", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [254, 321, 117, 158]
version: 1
released_at: "2026-12-17T16:21:22Z"
source: "https://conjectures.claude.com/genome-gazing/239"
---

# 239. Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature

## Teaser

Thirty bacterial strains carry T-DNAs tipped with the telomere repeat TTAGGG, and some fungal genomes contain related T-DNA genes.

## Significance if true

*Agrobacterium* transfers a segment of its DNA, the T-DNA, into plant cells, which then make nutrients called opines for the bacterium. Plants remain the only proven natural recipients of T-DNA. If the conjecture is correct, some root bacteria would also transform fungi, using a distinct class of T-DNA that, like a eukaryotic chromosome, ends in telomere repeats and can contain short introns within coding sequences. Bacteria could thus deliver genes, and even chromosome ends, to a second kingdom of life.

## Summary

*Agrobacterium* has left T-DNA in many plant genomes [1] and can transform fungi in the laboratory [2][3]. Natural transfer to fungi has been proposed [4], and some fungal opine genes have been attributed to agrobacteria and rhizobia [5][6], although not to any particular T-DNA. A search of 28,950 alphaproteobacterial genome assemblies now identifies 30 strains of *Agrobacterium* and related root bacteria that carry T-DNAs tipped with TTAGGG, the telomere repeat of most filamentous fungi and many plants. Some of these T-DNAs also contain introns, whose short length is more typical of fungi than of flowering plants. Bacteria cannot remove such introns, yet RNA-seq detects spliced T-DNA mRNAs in plant samples and fungus-rich dead rapeseed stems. Moreover, some fungal genomes contain related T-DNA genes, and one mushroom, *Butyriboletus roseoflavus*, in which a survey reported islands of bacterial opine genes [5], has a T-DNA-like insert with telomere repeats at both ends. Some of these root bacteria may thus use intron-bearing, telomere-tipped T-DNAs to insert their genes into fungal chromosomes (Fig. 1a).

![A typical Agrobacterium sends T-DNA into a plant chromosome, while a bacterium whose T-DNA has TTAGGG telomere repeats and a short intron points by a dashed arrow to a mushroom chromosome with a T-DNA-like insert, above bars showing T-DNA genes that best match the telomere-tipped class in 47 of 55 fungal but 0 of 43 plant genomes, and 1,869 spliced against 47–100 unspliced read pairs at one T-DNA intron.](figures/figure.svg)

**Fig. 1.** Some root bacteria may transform fungi with transferred DNA (T-DNA) tipped with telomere repeats. (a) Typical *Agrobacterium* transfers T-DNA into plants (left), whereas 30 strains of *Agrobacterium* and relatives carry telomere-tipped T-DNAs (3–17 repeats; a short intron predicted in some) that may enter fungi (right). One mushroom, *Butyriboletus roseoflavus*, has a repeat-flanked, T-DNA-like insert, although it shares no detected gene with these T-DNAs. Dashes mark proposed or predicted features. (b) Among genomes with T-DNA genes, 47 of 55 from fungi and 0 of 43 from land plants (the control) best match the telomere-tipped rather than the plant-targeting class. This contrast was not significant in newer genomes. (c) In RNA from fungus-rich dead rapeseed stems, one T-DNA intron was spliced in 1,869 read pairs and unspliced in 47–100 (100 plotted). Because bacteria lack spliceosomes, this splicing points to expression in a eukaryote, but the organism is unidentified, and other candidate introns were mostly unspliced.

## Outcome

_None._

## Evidence

### E1. Genome assemblies of 30 strains from six bacterial genera reveal T-DNAs that are tipped with TTAGGG telomere repeats and in some cases contain short introns.

A border-sequence screen had already found T-DNAs in diverse rhizobial genera and a putative transfer system in *Agrobacterium arsenijevicii* NCPPB 4602, one of the strains counted here [7]; telomere repeats were sought beside the left and right borders of T-DNAs, where virulence (Vir) proteins cut out one strand for transfer. Across 28,950 alphaproteobacterial assemblies, 33 left borders in 30 strains had an array of TTAGGG, the telomere repeat of most filamentous fungi, whereas none had TTTAGGG, the repeat of most plants (Fig. 2). The arrays occurred in *Agrobacterium*, *Neorhizobium*, and *Shinella* and, without confirmation from raw reads, in *Rhizobium*, *Ensifer*, and *Mesorhizobium*. Every array comprised 3–17 repeats and was oriented like a telomere. The sequence that telomerase extends would thus lie near the free 3′ end of the transferred strand, where it could seed a new telomere. Some of these telomere-tipped T-DNAs had a second eukaryotic feature: predicted GT-AG introns, 45–74 nucleotides long (median 49). In some cases, the intron breaks the reading frame mid-gene, so the bacterium itself could not make the protein. All 30 strains also encoded Vir proteins, but most lacked the genes with which plant-targeting T-DNAs alter plant growth. Similarly, the VirA domain that senses phenols from plant wounds was detected in none of 19 *vir* regions associated with telomere-tipped T-DNAs but in 11 of the 13 on plant-targeting plasmids. This difference is consistent with a non-plant host, although some rhizobia with truncated or absent VirA can still transfer T-DNA into legume nodules [7].

![A map of a bacterial T-DNA with a short predicted intron and 3 to 17 TTAGGG repeats beside its left border sits above bars showing that 28,950 assemblies held 33 left borders with TTAGGG, the telomere repeat of most filamentous fungi, and none with TTTAGGG, that of most plants.](figures/ev-borders-chart.svg)

**Fig. 2.** Thirty bacterial strains carry transferred DNAs (T-DNAs) tipped with telomere repeats. The map shows an intron predicted in some T-DNAs (dashed) and the repeat array beside the left border, where the transferred strand ends. Bars (bottom) count left borders with arrays in 28,950 alphaproteobacterial assemblies. Arrays of TTAGGG, the repeat of most filamentous fungi, occurred at 33 left borders, whereas arrays of the control TTTAGGG, the repeat of most plants, occurred at none. TTAGGG is not unique to fungi, and arrays in three of the six genera lack confirmation from raw reads.

**Limitations.** TTAGGG repeats do not establish delivery into fungi, because they also cap chromosomes in many animals and plants [8]. Flax callus reads show that a telomere-tipped T-DNA can enter plant cells, although without repeat extension.

- **Data:** GTDB; EukProt and MMETSP; PLSDB
- **Inputs:** The 28,950 alphaproteobacterial genomes came from GTDB release 232. Those with arrays include *Agrobacterium larrymoorei* SORGH_AS_0974 (GCF_031453325.1, plasmid NZ_JAVIZC010000002.1) and *Neorhizobium puerariae* TBRC 4938 (GCF_042429745.1). EukProt, MMETSP, and about 19,500 GTDB genomes supplied reference proteins, and PLSDB supplied a separate set of plasmids. The flax callus genome reads came from SRA run SRR21628388.
- **Method:** A custom program located borders by the core sequence CAGGATATAT and its flanking nucleotides, allowing one mismatch in the core. Both strands were then searched for arrays of at least three repeats within about 160 nucleotides of the core, with TTTAGGG and reversed arrays as controls. Orientation was scored for 43 TTAGGG arrays at left or right borders. The phenol-sensing domain of VirA (the GAF-like linker) was sought within 32 kb of *virD1*. Under rules specified in advance, introns were predicted across 197,964 GTDB species genomes as interruptions of 15–620 nucleotides, with GT-AG ends, in six-frame protein alignments. The controls for these predictions were flanking DNA, seven alternative splice-site pairs, and 3,789 genes from other families.
- **Outputs:** The search gave the repeat unit, copy number, and orientation at each border, the predicted introns of each gene, and the *vir* and plant-growth genes of each assembly.

### E2. Public RNA-seq reads from plant samples and fungus-rich dead rapeseed stems show that T-DNA introns are spliced, although generally not fully.

RNA-seq runs were searched for spliced T-DNA mRNAs, which would indicate expression in a eukaryote because bacteria lack spliceosomes. In six runs from plant samples, four introns of telomere-tipped and related T-DNAs were spliced in every read that crossed them (58 reads, mostly from one T-DNA allele of unknown source; Fig. 3). Across a wider set of ten libraries, however, one of these introns was spliced in 70 sequenced fragments and unspliced in 50 (Fig. 3). The splicing could take place either in the plant or in an associated fungus. In flax, T-DNA mRNA did accompany a fungus: this mRNA occurred in all 9 libraries with *Fusarium*-type mRNA but in none of the other 39. Likewise, another T-DNA was expressed in four samples of dead rapeseed stems that were nearly free of rapeseed mRNA but rich in a fungal marker, *Leptosphaeria*-type *EF1a* mRNA. One 48-nucleotide intron of this T-DNA was spliced in 1,869 read pairs and unspliced in 47–100 (Figs. 1c, 3). Introns this short (50 nucleotides or fewer) make up 14–30% of all introns in several ascomycete and basidiomycete fungi, compared with at most 0.4% in flowering plants. The length of the T-DNA introns therefore favors splicing by fungi.

![Under drawings of spliced and unspliced RNA, stacked bars show T-DNA introns spliced in all 58 reads from plant samples, in 70 of 120 fragments from a wider set of libraries and in most read pairs at one intron in fungus-rich dead rapeseed stems, against a dashed, wholly unspliced bar expected in bacteria.](figures/ev-splicing-chart.svg)

**Fig. 3.** Public RNA-seq reads show that introns of bacterial transferred DNA (T-DNA) are spliced, although generally not fully. Below drawings of spliced and unspliced mRNA, solid bars give each form’s share of intron-crossing reads. Spliced versus unspliced counts are 58 versus 0 reads in plant samples, 70 versus 50 fragments in a wider set of ten libraries, and 1,869 versus 47–100 read pairs (upper count plotted) in fungus-rich dead rapeseed stems. The dashed bar shows the wholly unspliced RNA expected in bacteria, which lack spliceosomes. Other candidate introns in the stems were mostly unspliced, and the splicing organism remains unidentified.

**Limitations.** Splicing alone does not establish expression in fungi, because plant cells can also splice a T-DNA intron [9]. T-DNA mRNA could come from old inherited copies, not ongoing transfer; fungal cultures showed no active telomere-tipped T-DNA.

- **Data:** Logan assembled contigs; SRA RNA-seq runs; ENA rapeseed RNA-seq
- **Inputs:** Assembled RNA contigs were taken from the Logan database. The six plant-sample runs include DRR729103, SRR30246932, and SRR6765938. The 27 rapeseed libraries (PRJEB39308) include the four fungus-rich samples of stems left outdoors after harvest (ERR4329564, ERR4329571, ERR4329577, ERR4329584) and four early samples (ERR4329515, ERR4329569, ERR4329575, ERR4329582). Control runs for the plant-targeting strain C58 were SRR18585633, SRR31323966, and SRR28144706, which are deposited as *Arabidopsis* RNA in records that do not mention *Agrobacterium*. Associations with fungi were examined in 48 public flax libraries and 867 sorghum roots. The nine runs with an excess of T-DNA reads were one maize leaf run and eight mouse single-cell runs.
- **Method:** Logan was queried with about 5,750 predicted splice junctions, and a custom program located canonical junctions by aligning RNA contigs to prokaryote genomes. Spliced and unspliced forms were then counted in raw reads. In the dead stems, an intron counted as spliced if at least two of the four poly(A)-selected libraries had five or more spliced reads, and rapeseed mRNAs counted as absent below 1% of their inferred levels at harvest. Detection of T-DNA mRNA in flax required 10 reads. Flanking operons, bacterial housekeeping genes, the *rolA* intron, and a 66-nucleotide intron of C58 served as controls. By a criterion specified in advance, T-DNA reads above three times the upper bound of fungal *EF1a* reads counted against expression by fungi. The attribution of these reads to DNA was exploratory, as was the flax comparison.
- **Outputs:** The analysis gave spliced and unspliced read counts for each intron and run, and contig depths of plant, fungal, and T-DNA mRNAs for each library.

### E3. Fungal genome assemblies contain genes related to those of telomere-tipped T-DNAs, and one mushroom has a T-DNA-like insert that retains telomere repeats at both ends.

To identify past recipients, eukaryotic genomes were searched for genes from two classes of T-DNA, telomere-tipped and plant-targeting. Of the 55 fungal assemblies with such genes, 47 best matched the telomere-tipped class (43 of 56 in a separate analysis), compared with 0 of 43 land-plant assemblies (Figs. 1b, 4a). Ten of the 55 best matched the plant-targeting class, including two that matched both classes (Fig. 4a). Genera held out from this comparison showed the same trend (6 of 13 fungal genera were nearest a telomere-tipped T-DNA, compared with 1 of 14 plant genera; *P* = 0.03). In 23 assemblies of bolete mushrooms, homologs of the opine gene *acs* shared an intron position with the bacterial gene and branched within the telomere-tipped class, indicating transfer from bacterium to fungus. One bolete, *Butyriboletus roseoflavus*, had the only telomere-tipped insert confirmed in a fungus, with short, partly degenerate repeats at both ends (Fig. 4b). Fungal telomerase could have added these repeats, but similar repeats on related elements in an unidentified poplar-root bacterium and an unconfirmed forest-soil assembly argue against this explanation, although only the soil repeats align with those of the insert, and not with the outermost ones. In one *Fusarium piperis* assembly, a second insert led into a telomere and was collinear over 8.4 kb with a telomere-tipped T-DNA of *Agrobacterium larrymoorei*, whose opine genes had been matched to an island in *Fusarium poae* but described as a non-T-DNA cassette [5]; reanalysis placed these genes inside the T-DNA. Beyond the shared region, the fungal telomere and the bacterial repeats began at the same position to within 5 nucleotides (chance probability about 1 in 1,600). One *F. piperis* chromosome may therefore end in a telomere-tipped T-DNA.

![Bars show that 47 of 55 fungal assemblies but 0 of 43 land-plant assemblies best match the telomere-tipped class of T-DNA, whereas 10 and 39 best match the plant-targeting class, and a map shows the 17.2-kb T-DNA-like insert of the mushroom Butyriboletus roseoflavus with telomere repeats at both ends.](figures/ev-inserts-chart.svg)

**Fig. 4.** Fungal homologs of bacterial transferred DNA (T-DNA) genes mostly match the telomere-tipped class, which comes from commensal strains and includes some T-DNAs without telomere repeats. (a) Of 55 fungal assemblies with T-DNA-like genes, 47 best match this class and 10 best match the plant-targeting class from Ti and Ri plasmids (two match both), compared with 0 and 39, respectively, of 43 control land-plant assemblies. The contrast rests on few fungal lineages and was not significant in newer genomes. (b) *Butyriboletus roseoflavus* carries the only telomere-tipped insert confirmed in a fungus, with repeats at both ends.

**Limitations.** Shared genes alone do not establish T-DNA transfer, because one family more likely moved from fungi to bacteria. The excess of matches to telomere-tipped T-DNAs in fungi over plants was not significant in newer genomes.

- **Data:** Fungal and protist assemblies; Land-plant genome assemblies; Soil metagenome runs
- **Inputs:** The class comparison used 226 T-DNA proteins; 17,132 assemblies of fungi, protists, and small animals; and 1,645 land-plant assemblies. The *acs* search used 15,609 fungal and protist assemblies. The newer genomes were 1,429 fungal genomes released since February 2026 and 247 additional plant genomes. The inserts came from *F. piperis* CML2186 (GCA_027886205.1, contig RZGM01000183.1) and *B. roseoflavus* (GCA_019364595.1, contig JAHRGV010000001.1; long reads, SRR39176181). They were compared with the *A. larrymoorei* SORGH_AS_0974 plasmid (NZ_JAVIZC010000002.1), public poplar-root and Alaskan soil sequences, and a forest-soil scaffold (JGI Ga0207007_1136, run SRR8432292).
- **Method:** A custom program searched the assemblies with the T-DNA proteins, and each match scoring at least 300 took the class of the strain carrying its closest bacterial T-DNA. T-DNAs of commensal strains counted as telomere-tipped, and those of Ti and Ri plasmids counted as plant-targeting. In the held-out set and newer genomes, a genus counted only if its closest bacterial gene was on a T-DNA with TTAGGG repeats, and *P* values were two-sided. The sensitivity analyses included grouping the held-out genera by shared gene or by order, treating partial T-DNAs as lacking repeats, and counting all genera searched, with or without T-DNA genes. The *acs* tree was rooted on 14 glycerophosphodiester phosphodiesterases. Both junctions of the 17.2-kb *B. roseoflavus* insert were checked in long reads. The chance probability assumed a break at a random position in the 17.3-kb *F. piperis* insert. The held-out rule and a criterion of telomere repeats within 200 bp of a fungal locus were specified in advance. The other class comparisons, the comparison with the reported mosaics and the chance probability were exploratory.
- **Outputs:** The analysis gave the closest T-DNA class for each assembly, intron positions for each gene, and the length, sequence identity, and terminal repeats of the *B. roseoflavus* and *F. piperis* inserts.

### E4. DNA reads from four ant-farmed fungi show that T-DNA genes also occur on small chromosomes capped by telomeres.

Sequence-capture DNA reads from one survey revealed T-DNA genes in at least 31 of 253 fungi that ants cultivate for food. In four of these fungi, farmed by three ant genera, the genes lay on linear chromosomes of only 34–66 kb, with a telomere at each end. The largest of these chromosomes carried five opine genes and encoded proteins with 38–62% identity to those of the telomere-tipped class of T-DNA. Transcripts of 15 genes on this chromosome were detected by RNA-seq in the fungus garden of a different ant nest (one of two examined). These transcripts were spliced at seven short introns of 45–51 nucleotides, all outside the opine genes (531 spliced compared with 15 unspliced reads). Another farmed fungus, a *Leucoagaricus* species, carried T-DNA inserts at 24 or more chromosomal sites. These inserts were mostly trimmed at the left end and precise at the right. Although precise right ends were less frequent than in two laboratory-transformed fungi [10][11], the ends of the inserts loosely resemble those seen after laboratory transformation.

**Limitations.** The small chromosomes lack T-DNA borders and might be native fungal chromosomes that acquired bacterial genes. Four of five tests on these chromosomes found no signs of a bacterial history, so their origin remains unknown.

- **Data:** Ant-crop sequence-capture runs; Fungus garden RNA-seq; Leucoagaricus genome reads
- **Inputs:** The search covered 335 of 378 sequence-capture runs from a survey of ant-farmed fungi and wild mushrooms (PRJNA1050796). The largest (66-kb) chromosome came from *Leucocoprinus* sample FUN373 (SRR27597674), and garden RNA came from two nests (ERR313021, ERR313022). The inserts were found in reads of *Leucoagaricus* sp. LK170123-01 (PRJNA885118, SRR21789957), which were examined alongside a garden sample from the same colony (SRR14235977).
- **Method:** The runs were searched for T-DNA genes, and each fungus was identified by its ITS1 sequence. At the ends of chromosomes and inserts, raw reads were inspected for telomere repeats, borders, and flanking DNA. Bacterial 16S and laboratory vector sequences served as markers of contamination, and read depth was compared with that of the fungal nuclear and mitochondrial genomes. RNA reads were classified as spliced or unspliced from the 15 nucleotides on either side of a junction. The one test that suggested a bacterial history measured depletion of the alphaproteobacterial methylation site GANTC and was exploratory.
- **Outputs:** The analysis gave the T-DNA genes in each run; the length, depth, and terminal reads of each small chromosome; the spliced reads at each intron; and the nucleotides lost from each insert end.

## Validation

_None._

## Follow-ups

*If some root bacteria transform fungi using T-DNAs tipped with telomere repeats…*

### Q1. Can a natural telomere-tipped T-DNA skip integration and replicate in filamentous fungi as a temporary chromosome?

Gene transfer into eukaryotes may be more common than genomes suggest, because temporary transfers leave little trace. In the yeast *Candida albicans*, telomeric ends let plasmids replicate without integrating [12], and in the mold *Fusarium oxysporum*, a fragment containing TTAGGG repeats promoted autonomous replication [13]. A natural T-DNA that has or gains repeats at both ends might do likewise but, lacking a centromere, would probably be lost unless resupplied. An answer could show whether wild fungi carry borrowed chromosomes that disappear in pure culture.

### Q2. Do transformed hyphae feed opines to these bacteria, helping them travel to new roots?

A plant gall feeds *Agrobacterium* in one place, whereas a transformed fungus could feed it along a growing network. The related bacterium *Sinorhizobium meliloti* can reach legume roots along fungal hyphae [14], and peanut rhizobia on the fungus *Phomopsis liquidambaris* appear to advance partly by multiplying [15]. Some telomere-tipped T-DNAs carry genes for making opines, specialized nutrients for the donor, so a strain that transforms hyphae might outpace competitors. Such an advantage could show that transformed hosts provide transport as well as food.

## Data sources

### D1. Tipped bacterial assemblies

*Agrobacterium* and rhizobial assemblies with TTAGGG repeats at T-DNA borders (32 assemblies and one of their contigs). GCF_040719245.2 (NCPPB 4602; absent from NCBI’s current assembly lists) is another assembly of the *A. arsenijevicii* type strain of GCF_000949895.1 (KFB 330) and is counted as one strain with it; the 30 strains and 33 left borders hold without it.

- [GCF_000949895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000949895.1/)
- [GCF_001908375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001908375.1/)
- [GCF_003024455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003024455.1/)
- [GCF_003425685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003425685.1/)
- [GCF_003667725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003667725.1/)
- [GCF_004342365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004342365.1/)
- [GCF_009827055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009827055.1/)
- [GCF_013318415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013318415.1/)
- [GCF_017877235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017877235.1/)
- [GCF_019091085.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019091085.1/)
- [GCF_019685295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019685295.1/)
- [GCF_025560525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025560525.1/)
- [GCF_025847085.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025847085.2/)
- [GCF_027212525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027212525.1/)
- [GCF_029893265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029893265.1/)
- [GCF_030209895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030209895.1/)
- [GCF_031453325.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031453325.1/)
- [GCF_031455515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031455515.1/)
- [GCF_040719245.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040719245.2/)
- [GCF_042429745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042429745.1/)
- [GCA_900467135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900467135.1/)
- [GCA_900467635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900467635.1/)
- [GCA_900468545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900468545.1/)
- [GCA_900468745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900468745.1/)
- [GCA_900469025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900469025.1/)
- [GCA_900469195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900469195.1/)
- [GCA_900469955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900469955.1/)
- [GCA_900471605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900471605.1/)
- [GCA_900471785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900471785.1/)
- [GCA_900472395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900472395.1/)
- [GCA_900473065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900473065.1/)
- [GCA_900489895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900489895.1/)
- [NZ_JAVIZC010000002.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAVIZC010000002.1)

### D2. Plant-sample RNA runs

Plant-sample RNA reads spanning T-DNA introns, plus *Arabidopsis* C58 controls

- [DRR729103](https://www.ncbi.nlm.nih.gov/sra/?term=DRR729103)
- [SRR30246932](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30246932)
- [SRR6765938](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6765938)
- [SRR20318606](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20318606)
- [PRJNA977728](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977728)
- [SRR18585633](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18585633)
- [SRR31323966](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31323966)

### D3. Rapeseed residue RNA

RNA of rapeseed stem residues after harvest, incl. four samples nearly free of rapeseed mRNA

- [PRJEB39308](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB39308)
- [ERR4329564](https://www.ebi.ac.uk/ena/browser/view/ERR4329564)
- [ERR4329571](https://www.ebi.ac.uk/ena/browser/view/ERR4329571)
- [ERR4329577](https://www.ebi.ac.uk/ena/browser/view/ERR4329577)
- [ERR4329584](https://www.ebi.ac.uk/ena/browser/view/ERR4329584)
- [ERR4329515](https://www.ebi.ac.uk/ena/browser/view/ERR4329515)
- [ERR4329569](https://www.ebi.ac.uk/ena/browser/view/ERR4329569)
- [ERR4329575](https://www.ebi.ac.uk/ena/browser/view/ERR4329575)
- [ERR4329582](https://www.ebi.ac.uk/ena/browser/view/ERR4329582)

### D4. Fungal genome assemblies

*Fusarium piperis* chromosome end and *Butyriboletus roseoflavus* insert carrying T-DNA, and a contig (JAWLTJ010000012.1) filed as *Meruliopsis variegata*, although its assembly’s genes lie mostly closest to a smut fungus. It comes from the only one of the ten fungal assemblies nearest the plant-targeting class not placed there by a gene of the agropine-synthesis (*ags*) type; two proteins encoded there are also 35–38% identical to those of a telomere-tipped T-DNA. For SRR8432292, scaffold Ga0207007_1136, and assemblies GCA_059311585.1 and GCA_059311635.1 (two of the 19 loci in newer genomes; described by their producers [16]): "These data were produced by the US Department of Energy Joint Genome Institute (https://ror.org/04xm1d337; operated under Contract No. DE-AC02-05CH11231) in collaboration with the user community." Award DOIs: 10.46936/fics.proj.2016.49483/60006003 (the soil scaffold and its run) and 10.46936/10.25585/60001199 (the two *Pseudorhypophila* assemblies).

- [GCA_027886205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027886205.1/)
- [RZGM01000183.1](https://www.ncbi.nlm.nih.gov/nuccore/RZGM01000183.1)
- [GCA_019364595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019364595.1/)
- [JAHRGV010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/JAHRGV010000001.1)
- [JAWLTJ010000012.1](https://www.ncbi.nlm.nih.gov/nuccore/JAWLTJ010000012.1)
- [GCA_059311585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059311585.1/)
- [GCA_059311635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059311635.1/)
- [SRR39176181](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39176181)
- [SRR8432292](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8432292)

### D5. Ant-crop sequencing runs

DNA and RNA of ant-farmed fungi carrying T-DNA genes

- [PRJNA1050796](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1050796)
- [SRR27597674](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27597674)
- [ERR313021](https://www.ebi.ac.uk/ena/browser/view/ERR313021)
- [ERR313022](https://www.ebi.ac.uk/ena/browser/view/ERR313022)
- [PRJNA885118](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA885118)
- [SRR21789957](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21789957)
- [SRR14235977](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14235977)

## References

1. Matveeva & Otten 2019, Plant Molecular Biology. “Widespread occurrence of natural genetic transformation of plants by *Agrobacterium*.” Genome searches detected *Agrobacterium*-derived cellular T-DNA in 23 of 275 dicot species, plus 16 more from transcriptomes and in yam and banana. [Link](https://doi.org/10.1007/s11103-019-00913-y)
2. Michielse et al. 2005, Current Genetics. “*Agrobacterium*-mediated transformation as a tool for functional genomics in fungi.” Reviewed *Agrobacterium*-mediated transformation of fungi, noting that *Agrobacterium tumefaciens* transfers T-DNA to a wide variety of fungi and transformable species keep increasing. [Link](https://doi.org/10.1007/s00294-005-0578-0)
3. Knight et al. 2010, PLoS ONE. “Investigating Agrobacterium-Mediated Transformation of Verticillium albo-atrum on Plant Surfaces.” Co-cultivation on wounded potato, carrot, and tobacco tissues without added acetosyringone yielded stable *Agrobacterium*-transformed *Verticillium albo-atrum*, suggesting fungal transformation might occur in nature. [Link](https://doi.org/10.1371/journal.pone.0013684)
4. Chen & Otten 2017, Frontiers in Plant Science. “Natural *Agrobacterium* Transformants: Recent Results and Some Theoretical Considerations.” This review reported no bona fide cellular T-DNA outside plants, yet speculated natural *Agrobacterium* transfer to fungi in the mycosphere, noting divergent T-DNA-like fungal proteins. [Link](https://doi.org/10.3389/fpls.2017.01600)
5. Zhurbenko et al. 2026, Biology. “Horizontal Acquisition and Evolution of Opine Metabolism Genes in Fungal Genomes.” A survey of fungal genomes traced seven opine-gene lineages to agrobacteria and rhizobia, including a *Fusarium* *odh* island matching an *Agrobacterium larrymoorei* plasmid locus; the bolete *acc*-type GDPD copies were mostly pseudogenes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13799846/)
6. Liu et al. 2026, The Plant Journal. “Embryophyte‐wide detection of natural *Agrobacterium*‐mediated horizontal gene transfer reveals an ancient role for mini T‐DNAs.” Found mini-T-DNA inserts, mostly with a single opine synthase gene, in many land plants and suggested that *cus* genes in seven fungal species were acquired from *Agrobacterium*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13480146/)
7. Hsieh et al. 2026, preprint. “Rhizobia transform legume nodules via native T-DNA transfer systems.” [Link](https://doi.org/10.64898/2026.11.03.763973)
8. Lyčka et al. 2024, Nucleic Acids Research. “TeloBase: a community-curated database of telomere sequences across the tree of life.” The introduction to TeloBase, a curated database of telomere sequences, cites earlier reports of TTAGGG in many vascular plants and in algae, suggesting that it is the ancestral plant telomere repeat. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767889/)
9. Magrelli et al. 1994, Science. “Splicing of the rolA Transcript of Agrobacterium rhizogenes in Arabidopsis.” Showed that the *Agrobacterium rhizogenes* *rolA* gene carries a plant-type intron in its untranslated leader, which is transcribed and spliced in plant cells. [Link](https://doi.org/10.1126/science.7528444)
10. Choi et al. 2007, Molecular Microbiology. “Genome‐wide analysis of T‐DNA integration into the chromosomes of *Magnaporthe oryzae*.” At precise T-DNA junctions in *Magnaporthe oryzae*, the left border was truncated in 101 of 161 and the right border in 13 of 332. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2169514/)
11. Park et al. 2013, PLoS ONE. “Agrobacterium tumefaciens-Mediated Transformation of the Lichen Fungus, Umbilicaria muehlenbergii.” Right-border flanks were obtained from all 50 analyzed transformants of the lichen fungus *Umbilicaria muehlenbergii*, and none was truncated. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3875497/)
12. Bijlani et al. 2019, mSphere. “Autonomously Replicating Linear Plasmids That Facilitate the Analysis of Replication Origin Function in Candida albicans.” In *Candida albicans*, linearizing circular plasmids with telomere sequences allowed them to duplicate and segregate without inserting into a chromosome. [Link](https://doi.org/10.1128/msphere.00103-19)
13. Powell and Kistler 1990, Journal of Bacteriology. “In vivo rearrangement of foreign DNA by Fusarium oxysporum produces linear self-replicating plasmids.” Some *Fusarium oxysporum* strains rearranged certain plasmids into linear, self-replicating forms with telomeric ends, and a TTAGGG-containing fragment promoted autonomous replication in this species and two other fungi. [Link](https://doi.org/10.1128/jb.172.6.3163-3171.1990)
14. He et al. 2024, The ISME Journal. “Arbuscular mycorrhizal hyphae facilitate rhizobia dispersal and nodulation in legumes.” In microcosms, hyphae of the mycorrhizal fungus *Rhizophagus irregularis* helped *Sinorhizobium meliloti* migrate toward the legume *Medicago truncatula*, triggering nodulation. [Link](https://doi.org/10.1093/ismejo/wrae185)
15. Zhang et al. 2020, The ISME Journal. “Mycelial network-mediated rhizobial dispersal enhances legume nodulation.” Rhizobia migrated along *Phomopsis liquidambaris* mycelia to the peanut rhizosphere, and assays suggested that cell proliferation and motility mediated this dispersal, possibly aided by fungal exudates. [Link](https://doi.org/10.1038/s41396-020-0587-5)
16. Tangthirasunun et al. 2025, Journal of Fungi. “Diversity of Sordariales Fungi: Identification of Seven New Species of Naviculisporaceae Through Morphological Analyses and Genome Sequencing.” The study provides JGI genome sequences of *Pseudorhypophila mangenotii* IMI 229747 and *P. marina* IMI 229743. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12734299/)

## Related conjectures

- [254. *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system](../../06-mobile-dna/254-bacterial-needle-genes-in-fungi/conjecture.md)
- [321. Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres](../../06-mobile-dna/321-telomerase-on-mobile-dna/conjecture.md)
- [117. Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases](../../05-genome-rearrangement/117-recombinase-like-domain-in-fungal-helicases/conjecture.md)
- [158. The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages](../../06-mobile-dna/158-phage-head-genes-in-mitochondria/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/239

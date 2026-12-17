---
id: 310
title: "A genome-reduced bacterium with bioluminescence genes may be inherited by the luminous tunicate *Pyrosoma atlanticum*"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Invertebrates", "Gene evolution", "Organelles and symbiosis", "Marine", "Gene gain and loss", "Symbiosis", "Gene loss", "Microbial genomics", "genome reduction", "bioluminescence", "tunicates", "Pyrosoma atlanticum colonies and a Vibrio-related bacterium", "Microbes", "Animals", "Evolution", "Genes and RNA", "DNA reads", "Genomes", "RNA reads"]
related: [181, 77, 40, 286]
version: 1
released_at: "2026-12-17T16:22:06Z"
source: "https://conjectures.claude.com/genome-gazing/310"
---

# 310. A genome-reduced bacterium with bioluminescence genes may be inherited by the luminous tunicate *Pyrosoma atlanticum*

## Teaser

A marker gene from the bacterium’s 563-kb genome was detected in all ten pyrosome colonies surveyed but was scarce in seawater.

## Significance if true

Pyrosomes are colonial tunicates that glow, but whether bacteria make their light has long been disputed. Squids and fishes that do use luminous bacteria are thought to acquire them from seawater, whereas some nematodes inherit theirs. If the conjecture is correct, one pyrosome species would inherit a bacterium that has lost much of its genome yet retains genes for making light. An animal could thus owe its glow to a microbe passed down from its parents.

## Summary

Some nematodes inherit luminous bacteria [1], and pyrosomes have long been said to do the same [2][3][4]. Extracts of pyrosome light organs do have bacterial luciferase activity [5], but no identified pyrosome bacterium has been shown to be inherited. Metagenomic reads from colonies of *Pyrosoma atlanticum* now yield the 563-kb genome of a *Vibrio*-related bacterium whose 16S marker fits a dominant novel *Vibrio* reported from colonies [6]. This genome lacks key genes for DNA replication (*dnaA*), cell division (*ftsZ*), and recombination (*recA*), yet it retains the *lux* genes for bioluminescence. Amplicon surveys link the bacterium to its host: they detected the bacterium’s 16S rRNA gene in all ten colonies sampled, but only rarely or at trace levels in seawater. Moreover, across five colonies, the bacterium’s protein-coding genes and the host’s mitochondria have matching phylogenies, as expected if both are passed down together. *P. atlanticum* may therefore inherit this bacterium rather than acquire it from seawater (Fig. 1a).

![A squid acquires luminous bacteria from seawater, whereas a pyrosome colony may pass to its offspring a bacterium whose 563-kb genome lacks dnaA, ftsZ, and recA but retains lux genes, and bars show that the bacterium is in all ten colonies but scarce in seawater and that its genes support the host’s mitochondrial tree.](figures/figure.svg)

**Fig. 1.** The luminous tunicate *Pyrosoma atlanticum* may inherit a genome-reduced bacterium that retains bioluminescence (*lux*) genes. (a) Squids likely acquire luminous bacteria from seawater, whereas *P. atlanticum* may receive its bacterium from a parent colony. Rays show bacterial light (possible in offspring). Dashes mark proposed features or genes not found (*dnaA*, replication; *ftsZ*, division; *recA*, recombination). Genomes are not to scale. (b) The bacterium’s 16S rRNA gene marker occurred in all ten colonies but in only 4 of 720 Gulf of Mexico seawater datasets. Eight Pacific seawater libraries (not plotted) contained traces. The *Photobacterium* control, a related bacterium’s marker, occurred in 488 Gulf datasets, mostly at trace levels. (c) Trees of the genome-reduced bacterium's protein-coding genes and of host mitochondria match across five colonies. Bars count informative bacterial DNA sites, those favoring one tree over others, in the four-colony set with the weakest support (least decisive). Of these sites, 16 support the host mitochondrial tree and 3 conflict with it.

## Outcome

_None._

## Evidence

### E1. Metagenomic reads from two *Pyrosoma atlanticum* colonies reveal a bacterium whose reduced genome lacks key genes for DNA replication, cell division, and recombination.

HiFi long reads of amplified DNA from an Australian colony yielded a circular bacterial contig of only 563 kb (29% GC, 407 open reading frames). Illumina reads of unamplified DNA from a US colony gave an assembly of similar size, and reads from both colonies spanned the junction that closes the circle. The contig lacked genes for replication initiation (*dnaA*), cell division (*ftsZ*), and recombination and repair (*recA*, *recF*, *lexA*, and *ruvB*), although it retained *recBCD* (Fig. 2a). It also lacked intact genes for glycolysis, lipopolysaccharide synthesis, and riboflavin synthesis (except *ribF*). Because related bacteria (Vibrionaceae) have two chromosomes, the contig could have been merely the second, with the missing genes on the main one. Instead, the contig resembled a main chromosome: both assemblies encoded 52 of 54 ribosomal proteins, whereas the second chromosomes of four relatives encode few or none (Fig. 2b). The contig also encoded every aminoacyl-tRNA synthetase, tRNAs for all 20 amino acids, and one set of rRNAs. Moreover, sequence searches and one Hi-C library did not reveal another replicon of about 10 kb or more. Together, these results indicate that the contig is a whole genome, smaller even than the reduced genomes of luminous fish symbionts (about 1–2.6 Mb) [7][8].

![A 563-kb circular bacterial genome lacks dnaA, ftsZ, recA, recF, lexA, and ruvB but retains recBCD, and bars show 52 of 54 ribosomal protein genes in the bacterium from both Pyrosoma atlanticum colonies, against 53 on the main chromosome of three related species and 0 to 4 on the second chromosome of four.](figures/ev-genome-chart.svg)

**Fig. 2.** A circular bacterial contig from *Pyrosoma atlanticum* lacks key genes yet resembles a main chromosome, suggesting that it is a whole genome. (a) Dashed boxes mark genes not found in the Australian colony's contig. (b) Bars count ribosomal protein genes. Assemblies of the bacterium from the Australian and US colonies each carry 52 of 54. The controls are related bacteria (Vibrionaceae) with two chromosomes. Their main chromosomes carry 53 in each of three species, whereas their second chromosomes carry none in those species and 4 in one additional species. Rings represent the contig and chromosomes and are not to scale.

**Limitations.** The contig may not be the whole genome, because searches could miss low-copy replicons. The missing *dnaA*, *ftsZ*, and *recA* genes occur in the US colony but appear to belong to a second bacterium.

- **Data:** ENA sequencing reads; RefSeq Vibrionaceae genomes; Swiss-Prot proteins (D6)
- **Inputs:** HiFi reads of one Australian colony (ERR16680687) and Illumina reads of two fragments of one US colony (ERR16728403, ERR16728405), all from PRJEB107504. Both chromosomes of the four related bacteria (GCF_000011805.1, GCF_000196255.1, GCF_002381345.1, GCF_024346975.1). Swiss-Prot proteins of *Escherichia coli* K-12, 77 *Vibrio* proteins, and 29 markers for the missing genes.
- **Method:** Reads were mapped across the junction with minimap2. Genes were predicted with Prodigal, barrnap, and ARAGORN, and their proteins were identified with DIAMOND. Missing genes were sought by six-frame DIAMOND and tblastn searches (E ≤ 0.001). Other replicons were sought with the 29 markers and by screening ERR16728405 contigs (35- to 200-fold depth, 18–40% GC) for bacterial proteins. Hi-C contacts with other contigs were compared with random reads. The criteria for a whole genome, including at least 90% of ribosomal proteins, were specified in advance, whereas the depth and GC ranges and the estimates of bacterial abundance were post hoc.
- **Outputs:** Length, GC content, and depth of the circular contig, junction-spanning reads per run, and core genes per replicon.

### E2. Assemblies from the same two colonies show that, despite these losses, the bacterium retains six intact *lux* genes for bioluminescence.

Searches of the reduced genome found the light-production genes *luxCDABEG* but not the quorum-sensing genes *luxR*, *luxI*, *luxS*, or *luxO*. In both the Australian and the US colony of *P. atlanticum*, the six retained genes were in their usual order and full length, without premature stops or indels (Fig. 3a). The genes also appear to be under purifying selection, as their dN/dS ratio in this one pair of colonies was only 0.20, close to the genome-wide value (0.22; Fig. 3b). Because other bacteria in a colony could also carry these genes, *lux* reads were traced to their source. The reduced genome accounted for all 70 *lux* reads examined from one DNA sequencing run, which argues against a second source in that sample. This genome likewise accounted for 269 of the 270 *lux* reads recovered from four colony transcriptomes, one of which supplied most of these reads. In addition, a transcriptome of a second pyrosome genus, *Pyrostremma*, contained 14 genes, including *lux* genes, that were closer in sequence to the reduced genome than to any of five reference genomes. Moreover, the Lux proteins remain about as similar to those of *Vibrio harveyi* as are the Lux proteins of related bacteria, whereas the core protein RpoB has diverged much further (59% identity, compared with 87–92% in relatives). The *lux* genes have thus survived genome reduction, and *Pyrostremma* appears to host a related bacterium that also carries them.

![Gene maps show luxC, luxD, luxA, luxB, luxE, and luxG intact in the bacterium of an Australian and a US colony and four quorum-sensing genes not found, beside dN/dS bars of 0.20 for the six lux genes and 0.22 genome-wide, far below the 1 expected without selection.](figures/ev-lux-chart.svg)

**Fig. 3.** The genome-reduced bacterium retains six intact light-production (*lux*) genes that appear to be under purifying selection. (a) In assemblies from two *Pyrosoma atlanticum* colonies, these genes (not to scale) keep their usual order without premature stops or indels, whereas four quorum-sensing genes were not found. (b) Bars show dN/dS, the ratio of nonsynonymous to synonymous substitution rates, between the two assemblies. The ratio is 0.20 for the six *lux* genes and 0.22 for the genome-wide control, which comprises all 382 genes that the assemblies share. Both ratios are far below 1, the value expected without selection (dashed line).

**Limitations.** Intact *lux* genes do not show that this bacterium produces the pyrosome’s light. Its luciferase resembles a flashlight-fish symbiont’s, yet pyrosome extracts differed in kinetics from flashlight-fish extracts and pointed instead to *Photobacterium* [5].

- **Data:** ENA sequencing reads; SRA pyrosome transcriptomes; Bacterial reference proteins
- **Inputs:** Protein-coding genes of the reduced genome, and one DNA run of the US colony (ERR16728403). Transcriptomes of *P. atlanticum* (ERR16839084, SRR26427028–30, SRR26965609) and of a sample (SRR6363556) that was deposited as *Pyrosomella verticillata* but matches the US colony’s mitochondria. RNA reads (SRR26427027) and transcriptome contigs (SRR26427025, PRJNA1029749) of *Pyrostremma spinosum*. For the *Pyrostremma* comparison, proteins of five reference genomes, including *E. altilux* but not the flashlight-fish symbiont.
- **Method:** Genes were predicted with Prodigal, dN/dS was calculated between the two assemblies, and *lux* reads were mapped with minimap2. Expression of *lux* was counted as high if it ranked in the top quarter of all windows of six neighboring genes. For this test, a minimum of 500 reads across the bacterium’s protein-coding genes was specified in advance. *Pyrostremma* contigs were searched with DIAMOND blastx (E ≤ 1e-10). A gene was counted if it was over 50% identical to the reduced genome and over 3 percentage points closer to it than to any reference.
- **Outputs:** Presence and order of the *lux* genes, dN/dS per gene set, *lux* reads on and off the reduced genome, and amino acid identities per *Pyrostremma* gene.

### E3. Amplicon surveys show that the bacterium’s 16S rRNA gene is present in all ten colonies examined but is scarce in seawater.

A marker from the bacterium’s 16S rRNA gene was sought in colonies and in seawater, because genome reduction alone does not imply inheritance: although one genome-reduced symbiont persisted through cryptic speciation of its tunicate host [9], those of anglerfishes and flashlight fishes appear to come from the environment [8][10]. In a reanalysis of surveys from the US Pacific coast [6] and the Gulf of Mexico [11], every *P. atlanticum* colony contained this marker, at 0.3% to over 80% of 16S reads (Fig. 4). By contrast, the marker made up only 0.01–0.06% of reads in each of the eight seawater libraries from the Pacific survey. Even these traces mostly appeared to be reads misassigned from the colony libraries (crosstalk). In separate surveys of Gulf seawater, the marker occurred in only 4 of 720 datasets, whereas a marker of the related *Photobacterium* occurred in 488, mostly at trace levels (Fig. 1b). Moreover, where the genome-reduced bacterium was detected in seawater metagenomes and metatranscriptomes, it was usually accompanied by host sequence. In the datasets examined, this bacterium thus occurs mainly with its host, a distribution consistent with inheritance.

![Two separate ranges on one log axis show the genome-reduced bacterium at 0.3% to over 80% of 16S reads in all ten Pyrosoma atlanticum colonies, against only 0.01 to 0.06% in eight Pacific seawater libraries.](figures/ev-seawater-chart.svg)

**Fig. 4.** The genome-reduced bacterium’s 16S rRNA gene is present in all ten *Pyrosoma atlanticum* colonies examined but is scarce in seawater. Bars span the bacterium’s lowest to highest share of 16S amplicon reads on a logarithmic scale. In the control (eight seawater libraries from a US Pacific coast survey; left), the bacterium accounts for 0.01–0.06% of reads. These traces mostly appear to be reads misassigned from the colony libraries. In colonies from the same survey and from the Gulf of Mexico (right), the bacterium accounts for 0.3% to over 80% of reads.

**Limitations.** Scarcity in seawater does not establish inheritance, because colonies could still acquire the bacterium as free-living cells or cells shed by nearby colonies. The bacterium sometimes occurs in seawater with little or no host sequence.

- **Data:** SRA 16S amplicon runs; SRA and ENA seawater metatranscriptomes; Tunicate sequencing reads
- **Inputs:** 16S amplicon reads of ten *P. atlanticum* colonies (PRJNA659246, PRJNA636187; SRR11928476 shares its date and coordinates with the colony of ERR16728403 and may be the same one), eight US Pacific seawater libraries [6], and 720 Gulf of Mexico seawater datasets, including replicates (PRJNA429259, PRJNA544332). A random sample of 198 seawater metatranscriptome runs from six projects, mostly in the California Current (PRJNA665326, PRJNA1088233, PRJNA555783, PRJNA966115, PRJNA1258289, PRJEB6609; some samples deposited twice).
- **Method:** Amplicon reads were searched for the bacterium’s marker, a 43-nucleotide sequence of the 16S V4 region that fits the novel *Vibrio* of the Pacific survey [6]. Gulf seawater datasets were also searched for a *Photobacterium* marker. Metatranscriptomes were searched for the bacterium’s genes and for host sequence (at least one mitochondrial k-mer), and metagenomes containing the bacterium were searched for host nuclear reads. The thresholds for host sequence (at most 5% of metatranscriptome runs) and for a dominant strain (at least 95%) were specified in advance.
- **Outputs:** Presence of the bacterium’s marker per colony and seawater dataset, of the *Photobacterium* marker per Gulf dataset, and of host sequence per metatranscriptome.

### E4. DNA and RNA reads from five colonies yield the same tree for the bacterium’s protein-coding genes and for host mitochondria, as inheritance predicts.

To test whether the bacterium and host mitochondria share a genealogy, their genes were compared across five *P. atlanticum* colonies. In every possible set of four colonies, the bacterium’s single-copy protein-coding genes favored the same tree as the mitochondrial genes (bootstrap support, 99.8–100%). Even in the least decisive set, 16 informative sites supported this tree and only 3 conflicted with it (Fig. 1c). Genetic distances between the bacteria also rose with those between the mitochondria (Mantel r = 0.98) but, among the four lineages that these colonies represent, did not rise with geographic distance. The agreement between bacterium and host extended to nine further samples, mostly of seawater that contained pyrosome sequence. In these samples, 266 reads came from the bacterial lineage predicted by the host’s mitochondrial lineage, and only 1 did not. Together, these results are consistent with transmission of the bacterium from parent to offspring.

**Limitations.** Matching trees do not establish inheritance, because they could also reflect chance, geography, or cryptic host species. The expected correlation between bacterial and host genetic distances within one host lineage was not significant (11 samples).

- **Data:** ENA sequencing reads; SRA pyrosome transcriptomes
- **Inputs:** Reads of one Australian colony (ERR16680687, plus ERR16728404 from a second sample about 130 km away), two US colonies (DNA, ERR16728403 and ERR16728405; RNA, ERR16839084), one Philippine colony (PRJNA1029749), and one colony from the Pacific west of San Diego (RNA, SRR26965609, deposited as Pyrosomatidae sp.). Single-copy protein-coding genes of the bacterium (48.4 kb) and mitochondrial genes of the host (13.8 kb).
- **Method:** Reads were aligned to the bacterial (≥92% identity) and mitochondrial (≥88% identity) genes, and consensus bases were called at 85% agreement. Trees were inferred from site counts rather than by maximum likelihood or neighbor joining. In each set of four colonies, a custom program counted informative sites and bootstrapped 1-kb windows 1,000 times. Genetic distances were compared by Mantel tests. The thresholds for a matching tree (two-thirds of informative sites) and for the Californian correlation (*P* < 0.01) were specified in advance, as was a comparison of host lineages at one location.
- **Outputs:** Site counts and bootstrap support per set of four colonies, bacterial and mitochondrial genetic distances per pair of colonies, and the correlation between these distances.

## Validation

_None._

## Follow-ups

*If a pyrosome inherits a genome-reduced bacterium that retains bioluminescence genes…*

### Q1. Do all of a colony’s light organs descend from maternal cells inherited with the bacterium?

Animals normally grow from one fertilized egg, but inheriting a symbiont could make them chimeras of two generations. *Pyrosoma* light organs consist of cells packed with presumed bacteria [4], and in the scale insect *Puto superbus*, bacteria-filled cells travel whole to the developing egg [12]. Maternal follicle cells, long said to carry pyrosome bacteria into embryos, might then multiply to supply light organs throughout the colony. A distinct nuclear genotype in these organs could reveal a chordate cell lineage inherited outside the germ line.

### Q2. Is the bacterium becoming a light-producing organelle, split by the machinery that divides mitochondria?

Symbiosis has produced organelles that supply energy or nutrients, and making light would be a new role. The protist *Angomonas deanei* supplies part of its symbiont’s division machinery [13], and a marine alga’s nitrogen-fixing cyanobacterium is integrated into the division of host organelles [14]. In its assembled genome, the pyrosome’s bacterium lacks the division gene *ftsZ*, so host cells might split the bacterium with Drp1, the dynamin-like protein that constricts mitochondria. Such host-driven division could show that animals and protists acquire organelles by similar steps.

## Data sources

### D1. Sanger pyrosome sequencing

*Pyrosoma atlanticum* colony long reads, short reads, and RNA, Australia and USA

- [PRJEB107504](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107504)
- [ERR16680687](https://www.ebi.ac.uk/ena/browser/view/ERR16680687)
- [ERR16728402](https://www.ebi.ac.uk/ena/browser/view/ERR16728402)
- [ERR16728403](https://www.ebi.ac.uk/ena/browser/view/ERR16728403)
- [ERR16728404](https://www.ebi.ac.uk/ena/browser/view/ERR16728404)
- [ERR16728405](https://www.ebi.ac.uk/ena/browser/view/ERR16728405)
- [ERR16839084](https://www.ebi.ac.uk/ena/browser/view/ERR16839084)

### D2. Tongji pyrosome transcriptomes

*Pyrosoma atlanticum* and *Pyrostremma spinosum* transcriptome reads

- [PRJNA1029749](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1029749)
- [SRR26427024](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427024)
- [SRR26427030](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427030)
- [SRR26427028](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427028)
- [SRR26427025](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427025)
- [SRR26427027](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427027)
- [SRR26427029](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26427029)

### D3. Bigelow marine invertebrates

Pyrosome RNA long reads (deposited as Pyrosomatidae sp.) from the Pacific west of San Diego

- [PRJNA1039758](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1039758)
- [SRR26965609](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26965609)

### D4. Tunicate phylogenomics transcriptomes

Pyrosome RNA (deposited as *Pyrosomella verticillata*)

- [PRJNA421093](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA421093)
- [SRR6363556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6363556)

### D5. Vibrionaceae reference genomes

Two-chromosome Vibrionaceae genomes (three complete, *E. altilux* chromosome-level) used as inventory controls

- [GCF_000011805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000011805.1/)
- [GCF_000196255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000196255.1/)
- [GCF_002381345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002381345.1/)
- [GCF_024346975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_024346975.1/)

### D6. Swiss-Prot proteins

Reviewed *Escherichia coli* K-12, light, and quorum-sensing proteins used in gene searches

## References

1. Ciche et al. 2008, Applied and Environmental Microbiology. “Cell Invasion and Matricide during Photorhabdus luminescens Transmission by Heterorhabditis bacteriophora Nematodes.” Tracked fluorescent *Photorhabdus* in *Heterorhabditis bacteriophora* and found maternal transmission: symbionts invaded the mother’s rectal gland, reaching offspring developing by intrauterine hatching and matricide. [Link](https://doi.org/10.1128/AEM.02646-07)
2. Pierantoni 1921, Pubblicazioni della Stazione Zoologica di Napoli 3, 191–222. “Gli organi luminosi simbiotici ed il loro ciclo ereditario in *Pyrosoma giganteum*.”
3. Lexikon der Biologie, Spektrum. The entry Leuchtsymbiose states that the luminous bacteria of pyrosomes colonize some follicle cells, which then enter the embryo. [Link](https://www.spektrum.de/lexikon/biologie/leuchtsymbiose/39074)
4. Mackie and Bone 1978, Proceedings of the Royal Society B. “Luminescence and associated effector activity in *Pyrosoma* (Tunicata: Pyrosomida).” Described the histology and the luminescent and ciliary responses of *Pyrosoma*. [Link](https://doi.org/10.1098/rspb.1978.0081)
5. Leisman et al. 1980, Science. “Bacterial Origin of Luminescence in Marine Animals.” Light organ extracts of squids, fishes, and pyrosomes showed bacterial luciferase activity, with pyrosome enzyme kinetics resembling *Photobacterium*, though luminous bacteria could not be cultured. [Link](https://doi.org/10.1126/science.208.4449.1271)
6. Thompson et al. 2021, ISME Communications. “Host-specific symbioses and the microbial prey of a pelagic tunicate (*Pyrosoma atlanticum*).” 16S sequencing of *Pyrosoma atlanticum* colonies found 14 pyrosome-specific or enriched *Vibrio*, *Photobacterium*, and *Aliivibrio* ASVs, including dominant novel *Vibrio* ASVs, varying among colonies. [Link](https://doi.org/10.1038/s43705-021-00007-1)
7. Hendry et al. 2013, Environmental Microbiology. “Genomic signatures of obligate host dependence in the luminous bacterial symbiont of a vertebrate.” Draft genome of the flashlight-fish luminous symbiont *Candidatus* Photodesmus katoptron was reduced by 80% relative to close relatives, lacking most amino acid synthesis genes. [Link](https://doi.org/10.1111/1462-2920.12302)
8. Hendry et al. 2018, mBio. “Ongoing Transposon-Mediated Genome Reduction in the Luminous Bacterial Symbionts of Deep-Sea Ceratioid Anglerfishes.” Sequencing of lure symbionts from two ceratioid anglerfishes found genomes of 2.1 and 2.6 Mb, about half the size of free-living *Enterovibrio* relatives. [Link](https://doi.org/10.1128/mbio.01033-18)
9. Kwan and Schmidt 2013, PLoS One. “Bacterial Endosymbiosis in a Chordate Host: Long-Term Co-Evolution and Conservation of Secondary Metabolism.” The intracellular, genome-reduced symbiont *Candidatus* Endolissoclinum faulkneri persisted through cryptic speciation of its tunicate host. [Link](https://doi.org/10.1371/journal.pone.0080822)
10. Baker et al. 2019, eLife. “Diverse deep-sea anglerfishes share a genetically reduced luminous symbiont that is acquired from the environment.” Across six deep-sea anglerfish genera, genome-reduced luminous symbionts showed no host codivergence, were shared among hosts, and were detected in seawater, indicating environmental acquisition. [Link](https://doi.org/10.7554/elife.47606)
11. Berger et al. 2021, Frontiers in Marine Science. “Microscopic and Genetic Characterization of Bacterial Symbionts With Bioluminescent Potential in *Pyrosoma atlanticum*.” Using 16S sequencing, FISH, and electron microscopy, this study identified a *Photobacterium* r33-like symbiont as the most abundant bacterium, concentrated in *Pyrosoma atlanticum* light organs. [Link](https://doi.org/10.3389/fmars.2021.606818)
12. Szklarzewicz et al. 2017, PROTOPLASMA. “Symbiotic microorganisms in Puto superbus (Leonardi, 1907) (Insecta, Hemiptera, Coccomorpha: Putoidae).” In the scale insect *Puto superbus*, entire bacteria-filled cells crossed the follicular epithelium and gathered at one pole of the oocyte during symbiont transmission. [Link](https://doi.org/10.1007/s00709-017-1135-7)
13. Maurya et al. 2025, mBio. “Host-encoded ETP2 is involved in recruiting the dynamin-like protein ETP9 to the endosymbiont division site in trypanosomatid Angomonas deanei.” A nucleus-encoded component of the endosymbiont’s division machinery was identified in the trypanosomatid *Angomonas deanei*, supporting the view that an intermediate between endosymbiont and organelle had evolved. [Link](https://doi.org/10.1128/mbio.02247-25)
14. Coale et al. 2024, Science. “Nitrogen-fixing organelle in a marine alga.” The nitrogen-fixing cyanobacterium UCYN-A was tightly integrated into a marine alga’s cell architecture and organellar division and also imported algal proteins, marking it as an early-stage organelle. [Link](https://doi.org/10.1126/science.adk1075)

## Related conjectures

- [181. A ciliate may have turned an aerobic bacterium into an organelle using an N-terminal targeting sequence](../../07-cellular-complexity/181-candidate-organelle-in-a-ciliate/conjecture.md)
- [77. Polintons, DNA viruses of a tunicate, may store antisense gene fragments in CRISPR-like arrays](../../02-gene-editors/077-spacer-arrays-in-tunicate-viruses/conjecture.md)
- [40. RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton](../../04-central-dogma/040-proposed-rna-editing-in-relic-nuclei/conjecture.md)
- [286. Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones](../../06-mobile-dna/286-dna-transfer-among-corals-and-anemones/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A genome-reduced bacterium with bioluminescence genes may be inherited by the luminous tunicate *Pyrosoma atlanticum* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/310

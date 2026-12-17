---
id: 277
title: "Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Eukaryotic viruses", "Chromosome biology", "Soil", "Plasmids", "DNA viruses", "Virology", "Metagenomics", "CRESS viruses", "satellite DNA", "ciliate genetic code", "multipartite viruses", "CRESS-like viruses; metagenomes of soil, mud, and peat", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Protein databases"]
related: [39, 312, 192, 182]
version: 1
released_at: "2026-12-17T16:21:48Z"
source: "https://conjectures.claude.com/genome-gazing/277"
---

# 277. Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments

## Teaser

Across public metagenomes, hundreds of small DNA circles rise and fall together in abundance, as the segments of one genome would.

## Significance if true

Multipartite viruses divide their genomes into segments that are packaged in separate particles. Known examples have few segments, and each additional one is thought to lower the chance that a cell receives them all. If the conjecture is correct, some small DNA viruses would, despite this cost, have hundreds of circular segments, many with a single gene. Even their replication protein would be encoded in halves, on two different circles. A virus could therefore carry many genes without a long chromosome.

## Summary

The multipartite nanoviruses have eight segments, each a single-gene DNA circle [1], and sequencing has uncovered other circles that could be viral segments [2][3][4] (Fig. 1a). Yet no virus that replicates its own genome is known to exceed 16 segments [5], although two polydnaviruses copied from wasp chromosomes package over 100 circles [6]. Public metagenomes, mostly from soil, mud, and peat, now reveal thousands of small DNA circles that share a sequence motif, and many of the circles carry one gene in a ciliate genetic code. Rather than varying independently across samples, 6,770 of these circles form 19 sets whose members rise and fall together in abundance (Fig. 1b), and sets defined at one site recur at others. A few members are predicted to encode a viral capsid or replication protein (Rep), with the nickase and helicase halves of Rep on separate circles. In the main clustering model, sets contain exactly one nickase and one helicase circle more often than chance predicts. Such sets may therefore be the genomes of small DNA viruses, each with a split Rep and several hundred single-gene segments (Fig. 1a).

![A nanovirus genome of eight single-gene DNA circles, with a whole replication protein and eight particles, is compared with a proposed soil or peat virus genome of hundreds of circles, with a split replication protein and hundreds of particles, above bars showing that most of the widely detected circles fall into 19 sets and that sets hold exactly one nickase and one helicase more often than chance in the main clustering.](figures/figure.svg)

**Fig. 1.** Sets of hundreds of DNA circles may be viral genomes. (a) A nanovirus packages eight single-gene circles separately, and one encodes a replication protein (Rep) with nickase (dark yellow) and helicase (light yellow) domains. A set (dashed box), a group of circles whose abundances rise and fall together, may form a similar genome of a soil or peat virus, with predicted Rep halves and capsid encoded on separate circles. Solid outlines mark observed features, and dashed outlines mark proposed ones. (b) Of 9,256 circles found in at least 4 of 180 metagenomic libraries and compared by abundance, a read-count model (the main clustering) places 6,770 in 19 sets (hundreds each) and 2,486 in none. (c) Bars count sets with exactly one nickase and one helicase circle, as expected of one virus, and arrows span ranges. Depending on the fit, 7–12 of 17–23 sets qualify in the main clustering, compared with 2–4 by chance (a control that assigns these circles to sets at random). An alternative clustering of the same read counts yields only 0–7 qualifying sets.

## Outcome

_None._

## Evidence

### E1. Metagenome assemblies, mostly from soil, mud, and peat, contain thousands of small circles that share a motif, including a few with virus-like genes.

In assemblies of 84,100 public sequencing runs, candidate circles were identified as closed contigs, whose two ends match. About 13,000 distinct circles, each 400–800 nucleotides long, were selected because they share a motif (ATTATATAAT) that lies roughly 50 nucleotides upstream of a start codon. These circles came from 73 libraries, mainly of soils and wetland mud in China and of peat in Sweden. To control for chance matches, five libraries were also searched for shuffled motifs, which on average occurred in no more than 11 small closed contigs per library. The shared motif was far more common, occurring in 2,032 of 2,256 such contigs from paddy soil (Fig. 2a). A further paddy site (site 1) likewise yielded 1,023–3,138 circles with the shared motif per sample, compared with at most 135 with shuffled motifs. The libraries often included a few circles that encoded a predicted nickase, helicase, or capsid protein, and these core circles were never found without the others, termed cargo. If the samples were mixtures of many viruses, each with a few segments, core circles would be common. However, each of the three core types made up only 1.3–2.4 of every 1,000 circles (Fig. 2b), which argues against such mixtures.

![Bars show a shared motif in 2,032 of 2,256 small paddy soil circles against at most 11 on average for shuffled motifs, and predicted nickase, helicase, and capsid circles, drawn as rings, form a thin bar beside a long bar of cargo circles.](figures/ev-census-chart.svg)

**Fig. 2.** Thousands of small circles in metagenome assemblies share a motif, and a few have virus-like genes. (a) Candidate circles are contigs of 400–800 nucleotides (nt) whose ends match. The shared motif occurs in 2,032 of 2,256 candidates from one paddy soil library, whereas shuffled motifs, controls with the same nucleotides reordered, occur on average in at most 11 candidates per library across five libraries. (b) Core circles encode a predicted nickase, helicase, or capsid protein. These three types, each 1.3–2.4 per 1,000 motif-bearing circles, are combined in one bar and compared with all remaining circles, termed cargo.

**Limitations.** The shared motif may not link cargo to core circles, because it could be a host or large-virus promoter. Nickase, helicase, and capsid circles co-occurred only about as often as random groups of other circles.

- **Data:** Sequence Read Archive; Farm field soil (D1); Pooled amoeba cells (D6)
- **Inputs:** Logan assemblies of 84,100 Sequence Read Archive runs, totaling 24.6 Tb and 9 million closed contigs. The circles came from 73 libraries of about 17 projects, and 65 of these libraries had at least seven circles. Their sources included paddy soil (SRR27161145), a farm field (PRJNA1102840), peat (SRR31152998), wetland mud (SRR28040981), river water (DRR852573, DRR852579), pig gut (SRR27730878), and 20 pooled amoeba cells (SRR8520209). The pig gut circles were compared with those of a mangrove soil virome (PRJNA437562). Circles were counted separately at two further paddy sites (sites 1 and 2) and in three human stool viromes (PRJNA648797, PRJNA588514).
- **Method:** The libraries of paddy sites 1 and 2 (PRJDB44552, PRJNA1222776) were assembled from the public reads with a custom program. Custom programs identified contigs of 300–6,000 nucleotides with matching 30-nucleotide ends and searched them for motifs shared within a library. Circles were distinguished by the 15 nucleotides on each side of the motif. In five libraries, the motif was compared with six shuffled motifs across all closed contigs of 400–800 nucleotides. Closed core circles were counted by profile search, and their co-occurrence was tested in the ten libraries with at least 600 circles. A second test, at the further paddy sites, used the 22 samples with at least 200 circles, and random groups of other circles served as controls in both tests. The motif search was exploratory, whereas the co-occurrence tests were specified in advance.
- **Outputs:** A catalog of motif-bearing circles with 2,911 gene families, and the numbers of circles and of closed core circles in each library.

### E2. Read pairs and DNA libraries from peat provide evidence that the assembled circles correspond to circular DNA molecules.

Circularity was tested in a peat RNA library made without phi29 amplification, a step that is biased toward small circles and can produce spurious closed contigs. If a closed contig is a true circle rather than an assembly artifact, read pairs should span the junction between its two ends. Across 520 circles, about half of the distinct read pairs (2,132 of 4,157) spanned this junction, close to the number expected of circular molecules. In unclosed contigs of similar size, by contrast, only 2 of 466 read pairs at one end reached the opposite end (Fig. 3a). These counts support circularity, but circles in an RNA library could be either RNA or residual single-stranded DNA. The same circles were therefore sought in public DNA libraries of three peat filtrates, each prepared with two kits (of nine such library pairs searched, these were the three in which protein searches found circles). One kit, which captures both single- and double-stranded DNA, recovered fragments of the circles from every filtrate. The other, which captures only double-stranded DNA, did not recover any, although double-stranded circles should have yielded about 20 fragments in total (Fig. 3b). Known single-stranded DNA viruses gave the same pattern. This contrast between kits suggests that the peat circles are DNA and argues against an exclusively double-stranded form.

![Two bar charts, the first with small drawings, show that about half of 4,157 read pairs span the junction of 520 peat circles, against 2 of 466 in unclosed contigs, and that a kit for single- and double-stranded DNA recovers circle fragments from three peat filtrates while a double-stranded-only kit recovers none, against about 20 expected of double-stranded circles.](figures/ev-circularity-chart.svg)

**Fig. 3.** Read pairs and DNA libraries suggest that 520 assembled peat circles are circular DNA. (a) In a peat RNA library, 2,132 of 4,157 read pairs join the circles’ ends, compared with 2 of 466 for similarly sized unclosed contigs (control). (b) A kit capturing single-stranded (ssDNA) and double-stranded DNA (dsDNA) recovered 350 fragments matching the circles from three peat filtrates (324, 19, and 7). A dsDNA-only kit recovered none, although one of its libraries was small. The dashed bar marks the roughly 20 fragments expected with this kit if the circles were double-stranded. Strandedness remains unresolved.

**Limitations.** Assembly or amplification artifacts are not fully excluded, because unamplified DNA has not been sequenced. Circles in the richest peat filtrate yielded both strands, whereas known single-stranded viruses there yielded one, leaving strandedness unresolved.

- **Data:** Peat RNA library (D4); Peat filtrates, paired kits (D5); Paddy soil viral fraction (D2)
- **Inputs:** Public reads from one PCR-amplified peat RNA library (SRR31152998), three peat filtrates, and filtered, DNase-treated paddy soil (PRJNA997447). Each filtrate had been prepared with Accel-NGS 1S Plus for single- and double-stranded DNA (SRR8676592, SRR8676595, SRR8676596) and with Nextera XT for double-stranded DNA (SRR8676593, SRR8676594, SRR8676597).
- **Method:** After PCR duplicates were collapsed, junction-spanning read pairs were compared with the number expected from fragment and circle lengths. In raw filtrate reads, distinct fragments were counted by exact 31-mer matches to the 520 circles and to closed contigs of single-stranded DNA viruses. The number expected of double-stranded circles was estimated from double-stranded control contigs of similar G+C content (26–36%). A difference between kits was counted as clear if it was tenfold, or zero against at least 20 fragments, while the double-stranded controls stayed within threefold. For strand counts, only the first read of each pair was used, oriented relative to the gene. The kit criteria (for the 520 circles together with the filtrates’ own closed contigs) and the 85% strand threshold were specified in advance, whereas the comparison of the 520 circles alone with the expected 20 fragments and the count of fragments exactly one circle long were exploratory.
- **Outputs:** Junction-spanning read pairs and strand ratios for each library, and distinct fragments for each filtrate and kit.

### E3. Sequence alignments and structure predictions suggest that many circles encode proteins in a ciliate genetic code, including a split replication protein and a capsid.

Many circles carry a single gene, in which the standard stop codons TAA and TAG align with glutamine in homologous proteins. Such a genetic code is known from ciliates, small DNA viruses of thawing permafrost peat [7], at least five cruciviruses [8], and some giant viruses [9]. Translated with this code, three types of gene gave predicted protein folds like those of circular Rep-encoding single-stranded (CRESS) DNA viruses (Fig. 4). These viruses normally combine a nickase and a helicase in one replication protein (Rep), but the circles appear to encode the two halves separately. One type of circle encodes a predicted nickase with the characteristic HUH motif, and another encodes a predicted superfamily 3 helicase. Database searches with the helicase domain alone returned only CRESS Reps. The third type encodes a predicted jelly-roll fold that most resembles circovirus capsids. These three core genes were not found combined in a search of closed contigs from public libraries. Signs of protein coding extend well beyond the core genes, as 43% of circles with the shared motif (the main lineage; 4,329 of 9,964 tested) showed codon periodicity, compared with 5% expected by chance. Some non-core genes are predicted to encode histones H3 and H4, TFIIB, and Rab GTPases, but most gene families (2,772 of 2,911) lack a Pfam assignment. Nevertheless, dN/dS was below 1 in nearly all measurable families (637 of 643), indicating purifying selection.

![Predicted nickase, helicase, and jelly-roll structures appear beside and superposed on solved viral proteins, with the nickase and helicase each matching over one domain.](figures/ev-fold-structure.svg)

**Fig. 4.** Separate circles are predicted to encode a nickase, helicase, and jelly-roll protein. ESMFold2 models (orange, mean pLDDT 69, 90, 87) are superposed on vientovirus Rep nuclease, circovirus Rep ATPase, and circovirus capsid protein (gray, PDB 9PQF, 8XMS, 3R0R). Respectively, 105, 123, and 155 residues align, with TM-scores of 0.44, 0.48, and 0.51 by model length and 0.70, 0.68, and 0.58 by reference length. Unaligned parts are pale. Dots mark HUH histidines, the putative catalytic tyrosine, and Walker A and B positions. The jelly-roll match is not specific to circoviruses.

**Limitations.** The circles could still derive from host DNA, because copied host genes would also show purifying selection. The full-length main helicase lacks two conserved ATPase residues and does not match any viral Rep protein.

- **Data:** Swiss-Prot; Pfam; AlphaFold Database
- **Inputs:** The 2,911 circle gene families, together with closed contigs and protein clusters from public metagenomes. The reference databases were Swiss-Prot, Pfam, PDB, BFVD, and the AlphaFold Database. Hosts were sought in 1,335 DNA and RNA libraries, 113 assemblies, and 56 protein sets. A further search covered about 9,400 libraries of cultures and single cells and 28 plankton RNA libraries, including three from Lake Taihu (SRR31899748 to SRR31899750).
- **Method:** Genes were predicted under alternative genetic codes with a custom program, and codon periodicity was tested against shuffled sequences. Homologs were sought with jackhmmer, phmmer, and DIAMOND, and the helicase domain was also queried alone from four sequences. Catalytic motifs were examined in 17 nickase and 18 helicase sequences, and core proteins were compared with Pfam profiles using hhalign. Folds were assigned by Foldseek searches with structures predicted by ESMFold2 and OpenDDE, and the closed capsid was modeled with OpenDDE alone. For dN/dS, circles of the same family from different projects were compared under several cutoffs for pairwise identity.
- **Outputs:** Domain and fold assignments and dN/dS for each gene family, codon periodicity for each circle, and core gene matches in each candidate host dataset.

### E4. Read counts in 180 public libraries group most of the widespread circles into about 20 sets of several hundred that can recur between sites.

Circles that belong to one virus should rise and fall together in abundance, whereas those in a pool shared among viruses should vary independently. A model of the read counts placed 6,770 of the 9,256 most widely detected circles in 19 sets whose members did vary together (Fig. 5a). Three of the four sets at the richest site (paddy site 1) also reappeared at paddy site 3, which contained 68–78% of their circles but only 9% of the fourth set, compared with 45–66% for matched random groups of circles (Fig. 5b). Both covariation and recurrence argue against a pool shared freely among the viruses of one site. If a set instead belongs to one virus, it should include one nickase and one helicase, termed a Rep pair. Each of the four sets at site 1 had one such pair, although gene content played no part in defining these sets. In the main model of all sites, 7–12 of about 20 sets had exactly one pair, depending on the fit (Fig. 1c). Only about 2 such sets would be expected by chance (*P* ≤ 0.001). The median fraction with a protein homolog at another site was 1.00 for core genes but only 0.40 for the other (cargo) circles. The cargo value missed the 0.70 expected of one genome shared across sites and met the criterion for a pool (at most 0.50), although whole sites, which can contain several sets, were compared. A set of several hundred circles may nonetheless form the genome of one virus.

![Bars show 6,770 of 9,256 widespread DNA circles in 19 sets whose read counts rise and fall together, and bars over a control band show that paddy site 3 held 68–78% of the circles of three site 1 sets and 9% of the fourth, against 45–66% for matched random groups.](figures/ev-sharing-chart.svg)

**Fig. 5.** Most widespread DNA circles form sets, groups whose read counts rise and fall together, and these sets can recur between sites. (a) Of 9,256 widespread circles (those found in at least 4 of 180 libraries), a read-count model places 6,770 in 19 sets and leaves 2,486 outside them. (b) Separate clustering defines four sets at paddy site 1. Bars show the percentage of each set’s circles found at paddy site 3, which is 68–78% for three sets and 9% for the fourth. The band shows the corresponding range for matched random groups of circles (control, 45–66%).

**Limitations.** Read counts cannot distinguish segments of one viral genome from satellites of a helper virus. Circle families showed the shared evolutionary history expected of a genome in only 1 of 15 comparisons between related sets.

- **Data:** Sequence Read Archive; Farm field soil (D1); Paddy soil viral fraction (D2); Wetland mud (D3)
- **Inputs:** Raw reads of 496 public libraries and 19 human stool viromes. At least 60 distinct circles were present in 180 of the libraries (36 projects). The projects with the most modeled libraries sampled paddy site 1 (PRJDB44552), site 2 (PRJNA1222776), site 3 (PRJNA1166100), other paddies (PRJNA1197763, PRJNA997447), wetland mud (PRJNA1079017), wild gibbon gut viromes (PRJNA831632), mangrove sediment (PRJNA1019012), and a farm field (PRJNA1102840). The site 1 project was deposited as RNA-Seq, but with library source “metagenomic” and under a metagenome title, and it has contigs of several hundred kilobases and few rRNA reads, as expected of DNA. Nine libraries not used in the model came from Florida seawater (an RNA virome, SRR30296724), a second seawater project (SRR23853046), and human stool (seven viromes, PRJNA648797, PRJNA588514). The sites compared at the protein level were peat (PRJNA1137330) and those of PRJNA997447, PRJNA1079017, PRJNA1019012, PRJNA1197763, PRJDB39260, PRJNA941065, PRJNA1067373, PRJNA1050320, and PRJNA517920.
- **Method:** Reads containing 25-mers chosen as unique to one circle were counted for 21,682 of the 25,522 circles in an extended catalog. Circles found in at least four of the 180 richest libraries were grouped by a latent-class model of presence and log counts, and classes with at least 150 confidently assigned circles counted as sets. The model was fitted with 24–50 classes and did not use gene content. For the fit with 19 sets, the number of classes and those to be merged were then chosen by eye with the core genes in view (a class of 142 circles with a Rep pair was kept, and two larger ones without core circles were not counted). The four sets of site 1 came from k-means clustering of that site’s read counts. Core circles were identified by profile search, and chance was estimated by assigning them to sets at random. Sets were traced between sites by exact 34-nucleotide matches around the motif, and homologs were sought by six-frame protein searches corrected for sample completeness. This tracing, the counts of Rep pairs, and a comparison of whole circles between sets by global edit distance were exploratory. The criteria for cargo homologs between sites (at least 0.70 for one shared genome, at most 0.50 for a pool) and the test for a pool at sites 1 and 2, which used separate assemblies and clusters, were specified in advance.
- **Outputs:** The set membership of each circle, the share of each set in each library, core circles per set, and the fraction of cargo with a protein homolog for each pair of sites.

## Validation

_None._

## Follow-ups

*If some soil and peat viruses divide their genomes among hundreds of single-gene DNA circles…*

### Q1. Did these viruses reach hundreds of segments by capturing host genes, one circle at a time?

Despite its cost, packaging segments separately might let a virus keep adding genes without enlarging its capsid. Circles with predicted histone or Rab GTPase genes hint at borrowing from hosts, the route by which giant klosneuviruses apparently grew from a much smaller virus [10]. A single-stranded DNA virus of beet suggests a mechanism, capturing noncoding host DNA in small circles [11] that replicate and are packaged. An answer could show whether highly divided genomes are built up gradually or split from one chromosome.

### Q2. Does the small size of the circles force these viruses to encode many proteins in pieces?

These genomes offer a natural experiment in how segment size constrains gene structure. A circle of 400–800 nucleotides encodes at most about 260 amino acids in one turn, perhaps explaining why the replication protein appears split. Splitting can go further: a fungal RNA virus apparently encodes one polymerase domain as two proteins [12], and mitochondria of the protist *Diplonema* join transcripts from nine circles into one mRNA [13]. Finding similar splits might reveal familiar enzymes hidden among the soil viruses’ many unrecognized proteins.

## Data sources

### D1. Farm field soil

Three soil samples of one farm field, with an estimated 1,200 circles

- [PRJNA1102840](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1102840)
- [SRR29230218](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230218)
- [SRR29230222](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230222)
- [SRR29230223](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230223)

### D2. Paddy soil viral fraction

Paddy soil virus-particle fraction with the richest library of the main survey, 2,141 circles

- [PRJNA997447](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA997447)
- [SRR27161145](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27161145)

### D3. Wetland mud

Wetland mud metagenome with 1,355 motif-sharing circles

- [PRJNA1079017](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1079017)
- [SRR28040981](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28040981)

### D4. Peat RNA library

Stordalen Mire peat RNA library made without phi29 amplification

- [PRJNA1137330](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1137330)
- [SRR31152998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31152998)

### D5. Peat filtrates, paired kits

Three peat filtrates, each sequenced with two library kits

- [SRR8676592](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676592)
- [SRR8676593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676593)
- [SRR8676594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676594)
- [SRR8676595](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676595)
- [SRR8676596](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676596)
- [SRR8676597](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8676597)

### D6. Pooled amoeba cells

Library amplified from 20 pooled cells of the amoeba *Pompholyxophrys*, with an estimated 670 circles

- [PRJNA517920](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA517920)
- [SRR8520209](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8520209)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [9PQF](https://www.rcsb.org/structure/9PQF)
- [8XMS](https://www.rcsb.org/structure/8XMS)
- [3R0R](https://www.rcsb.org/structure/3R0R)

## References

1. Sicard et al. 2016, PLoS Pathogens. “The Strange Lifestyle of Multipartite Viruses.” This review noted nanoviruses carry eight ssDNA segments each encoding one gene, that the assumed cost of co-infecting cells rises with segment number, and that related isolates reassort by exchanging homologous segments. [Link](https://doi.org/10.1371/journal.ppat.1005819)
2. Tisza et al. 2020, eLife. “Discovery of several thousand highly diverse circular DNA viruses.” Virion-enriched sequencing of animal samples yielded 2514 complete circular DNA genomes, including 609 unclassifiable circles, which the authors suggested might sometimes be divergent segments of multipartite viruses. [Link](https://doi.org/10.7554/elife.51971)
3. Gronenborn et al. 2018, Scientific Reports. “Analysis of DNAs associated with coconut foliar decay disease implicates a unique single-stranded DNA virus representing a new taxon.” Sequencing of coconut foliar decay samples found twelve circular DNAs, including nine alphasatellites; three of the twelve were interpreted as components of one possibly tripartite ssDNA virus representing a new taxon. [Link](https://doi.org/10.1038/s41598-018-23739-y)
4. Kraberger et al. 2019, Viruses. “Unravelling the Single-Stranded DNA Virome of the New Zealand Blackfly.” Metagenomics of New Zealand blackflies recovered two putative multicomponent CRESS viruses, each with *rep* and capsid genes on separate circles sharing a common region. [Link](https://doi.org/10.3390/v11060532)
5. Zhou et al. 2014, PLoS ONE. “Genomic and Biological Characterization of a New Cypovirus Isolated from *Dendrolimus punctatus*.” Full-length cDNA amplification identified 16 double-stranded RNA genome segments in a cypovirus of the pine moth *Dendrolimus punctatus*, and the authors held that one virion cannot package all 16. [Link](https://doi.org/10.1371/journal.pone.0113201)
6. Volkoff & Cusson 2020, Viruses. “The Unconventional Viruses of Ichneumonid Parasitoid Wasps.” This review tabulated 105 and more than 132 circular genome segments packaged by the ichnoviruses of two banchine wasps and described such segments as copies of proviral segments in the wasp genome. [Link](https://doi.org/10.3390/v12101170)
7. Trubl et al. 2025, Nature Communications. “Population ecology and biogeochemical implications of ssDNA and dsDNA viruses along a permafrost thaw gradient.” Virion-enriched permafrost thaw-gradient soils yielded 9,963 largely novel ssDNA and dsDNA viral populations, with prokaryotic hosts predicted for 38%, and putative auxiliary metabolic genes, nearly half involved in carbon processing; twelve use a ciliate genetic code. [Link](https://doi.org/10.1038/s41467-025-67057-0)
8. de la Higuera et al. 2020, mBio. “Unveiling Crucivirus Diversity by Mining Metagenomic Data.” Mining metagenomes yielded 451 crucivirus genomes, at least five of which gave complete capsid and Rep translations only under a ciliate-like relaxed genetic code. [Link](https://doi.org/10.1128/mbio.01410-20)
9. Rozhoňová 2024, thesis, ETH Zurich. “The genetic code and evolution.” Chapter 3 reports a code reading UAR as glutamine in some giant-virus genomes and interprets it as adaptation to their host. [Link](https://doi.org/10.3929/ethz-b-000706553)
10. Schulz et al. 2017, Science. “Giant viruses with an expanded complement of translation system components.” Phylogenomic analysis indicated that klosneuviruses, giant viruses found in metagenomes, derived from a much smaller virus through extensive gain of host genes. [Link](https://doi.org/10.1126/science.aal4657)
11. Catoni et al. 2018, Nature Communications. “Virus-mediated export of chromosomal DNA in plants.” In *Beta vulgaris* infected with beet curly top Iran virus, hybrid circles of viral and host DNA formed spontaneously, replicated, were packaged, and spread through the plant. [Link](https://doi.org/10.1038/s41467-018-07775-w)
12. Sutela et al. 2020, Virus Evolution. “The virome from a collection of endomycorrhizal fungi reveals new viral taxa with unprecedented genome organization.” Sequencing of mycorrhizal fungi gave evidence of an RNA virus that split the palm domain of its polymerase into two proteins, encoded on separate segments. [Link](https://doi.org/10.1093/ve/veaa076)
13. Vlcek et al. 2010, Nucleic Acids Research. “Systematically fragmented genes in a multipartite mitochondrial genome.” In *Diplonema papillatum* mitochondria, all ten recognized protein-coding genes were fragmented, with *cox1* spread over nine circular chromosomes whose transcripts were joined by trans-splicing. [Link](https://doi.org/10.1093/nar/gkq883)

## Related conjectures

- [39. Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs](../../06-mobile-dna/039-dna-swarms-in-molds/conjecture.md)
- [312. Hundreds of single-gene RNAs in plankton may form an RNA genome tenfold larger than any known](../../03-splicing/312-candidate-rna-genomes-in-plankton/conjecture.md)
- [192. A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements](../../06-mobile-dna/192-a-split-reverse-transcriptase-in-ciliates/conjecture.md)
- [182. A freshwater giant virus may use two genetic codes with mutually exclusive stop codons](../../01-genetic-codes/182-giant-virus-genetic-codes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/277

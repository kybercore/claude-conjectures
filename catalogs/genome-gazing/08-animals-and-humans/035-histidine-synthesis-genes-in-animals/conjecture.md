---
id: 35
title: "The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Invertebrates", "Horizontal transfer", "Gene evolution", "Enzymes and metabolism", "Marine", "Horizontal gene transfer", "Gene gain and loss", "Enzymes", "Gene loss", "Evolutionary genomics", "Molecular phylogenetics", "histidine biosynthesis", "essential amino acids", "horizontal gene transfer", "Sponges and cnidarians (corals, anemones, jellyfish)", "Animals", "Evolution", "Metabolism", "Genomes", "DNA reads", "RNA reads", "Protein databases"]
related: [36, 286, 33, 139]
version: 3
released_at: "2026-12-17T16:19:07Z"
source: "https://conjectures.claude.com/genome-gazing/35"
---

# 35. The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway

## Teaser

Animals are thought to have lost histidine synthesis at their origin, yet all seven genes of the pathway occur in some sponges, corals, and jellyfish.

## Significance if true

Animals are thought to need dietary histidine because the pathway that makes it was lost once, at their origin. However, genes for this pathway have been reported in some sponges and corals. If the conjecture is correct, these genes would have been inherited from the common ancestor of sponges and cnidarians, and the pathway would instead have been lost many times. Some species that retain the genes could still make histidine. Whether an animal needs histidine in its diet would then depend on its lineage.

## Summary

The histidine-synthesis pathway reported in three sponges [1] and some corals [2][3] is of uncertain origin, as it is thought to have been lost on the animal stem lineage [4]. The pathway was proposed to be ancestral, at least among stony corals [2][5], but horizontal transfer has also been suggested for several of the coral genes [3][6]. A survey of about 430 animal genomes now finds all seven genes of the pathway in scattered lineages of sponges and cnidarians (Fig. 1a), and public RNA-seq data show spliced transcripts in both phyla. In 16 genomes examined further, 102 of 111 histidine-synthesis loci lie among animal genes, which argues against contamination. The sponge and cnidarian genes also show signs of a single origin: their concatenated proteins form one clade in a phylogenetic tree, and 34 of the 39 intron positions in the coral genes recur in sponges. The two phyla may thus have inherited these genes from a common ancestor that synthesized histidine.

![A dashed common ancestor that makes histidine passes seven genes down to some sponges and cnidarians, which may still make it, while most animals show empty gene outlines and take histidine from the diet, and bars below show that histidine-synthesis genes share introns and have animal neighbors nearly as often as ordinary genes do.](figures/figure.svg)

**Fig. 1.** Shared introns suggest that sponges and cnidarians inherited histidine-synthesis genes from their common ancestor, although horizontal transfer is not excluded. (a) Scattered lineages of both phyla carry all seven genes, including fragmentary or disrupted copies. The gene set was not found in most animals. Inheritance would require about 17 losses of the pathway in animals. Solid outlines mark observations, and dashed lines mark what is proposed or not found. (b) Bars show the percentage of coral intron positions found in at least one sponge, for histidine-synthesis genes (34 of 39) and for ordinary genes, which are host genes outside the pathway (positive control, 59 of 61). (c) Bars show the percentage of loci flanked by animal genes. In four sponge and 12 cnidarian genomes, animal genes flank 102 of 111 histidine-synthesis loci, and in 15 of these genomes, animal genes flank 110 of 119 ordinary gene loci (positive control), which argues against contamination. Animal genes flank none of 80 nonanimal negative controls: 60 loci from a fungus and three unicellular relatives of animals, plus 20 random windows of a dinoflagellate genome.

## Outcome

**Being tested** *by* Anthropic

Test under way: whether the sponge and coral enzymes are active.

## Evidence

### E1. Genomes from scattered lineages of sponges and cnidarians contain all seven histidine-synthesis genes, with shared introns that suggest a single origin.

A survey of about 430 animal genomes found the full set of seven genes in members of two sponge classes (homoscleromorph and calcareous) and in diverse cnidarians, although some copies were fragmentary or disrupted. The cnidarians included stony corals of the “robust” clade (21 of 23 genera) and the “complex” clade (8 of 18 genera), along with a corallimorph, black corals, zoanthids, an anemone, and two jellyfish (Fig. 2a). However, the set was not found in demosponges (55 genera) or octocorals (26 genera), except in a few apparently mislabeled or contaminated samples (Fig. 2a). Nor was it found in ctenophores (6 genera), bilaterians (56 genera), or, unexpectedly, the homoscleromorph sponge *Plakortis*. If the genes have a single origin despite this scattered distribution, their introns should lie at the same positions in sponges and cnidarians. Indeed, 34 of the 39 intron positions in the coral genes also occurred in at least one sponge, as did 59 of the 61 positions in ordinary genes outside the pathway (Figs. 1b, 2b). Moreover, 14 of the 34 shared positions were not detected in any sampled unicellular relative of animals, a share that did not clearly exceed that in ordinary genes once these were matched for the relatives that could be compared. The introns thus fit inheritance from the common ancestor of sponges and cnidarians, and the scattered distribution would then require about 17 later losses of the pathway (Fig. 1a).

![Bars and check marks beside animal silhouettes show all seven histidine-synthesis genes in members of two sponge classes, 21 of 23 robust and 8 of 18 complex coral genera and some other cnidarians, with the set not found in demosponges, octocorals, ctenophores or bilaterians, and two columns show that 34 of 39 coral intron positions in these genes recur in sponges, against 59 of 61 in ordinary genes.](figures/ev-census-chart.svg)

**Fig. 2.** Scattered sponge and cnidarian lineages have all seven histidine-synthesis genes, whose shared introns suggest a single origin. (a) Bars show the percentage of genera with all seven genes, including fragmentary or disrupted copies, in the robust (91%) and complex (44%) clades of stony corals. Checks mark presence without counts, and crosses mark lineages where the set was not found. Apparently mislabeled or contaminated samples are excluded. (b) Below a diagram of a shared intron, bars show the percentage of coral intron positions found in at least one sponge, for histidine-synthesis genes (87%) and for ordinary genes outside the pathway (97%, positive control).

**Limitations.** Shared introns could also reflect horizontal transfer from an unsampled relative of animals. Of the introns shared by two sponge classes, corals retain nearly all in six genes but only 4 of about 23 in HisIE-HisD.

- **Data:** Sponge and cnidarian assemblies (D1); EukProt v3 proteomes (D5); Control genomes (D2)
- **Inputs:** Survey: 429 assemblies of sponges, cnidarians, ctenophores, placozoans, and bilaterians (NCBI to February 6, 2026, and Tree of Life whole-sample assemblies), with EukProt v3 [7]. Further samples: five datasets labeled as demosponges and two haplotype assemblies labeled as the octocoral *Eunicea clavigera* (GCA_976234745.1 and GCA_976237775.1). Unicellular relatives: two choanoflagellates, four filastereans, five ichthyosporeans, *Corallochytrium*, and *Parvularia*.
- **Method:** A custom program scanned six-frame translations with a profile of each gene and built spliced alignments independently of known intron positions. A gene was assigned to the host if its product was closer to animal than to bacterial, fungal, or algal proteins and if at least half of its introns lay at known animal positions. The intronless dehydratase gene was assigned by location, and the HisHF and phosphatase genes of calcareous sponges were assigned on other evidence in an exploratory step. Absence was scored only in assemblies with at least six of eight ordinary genes intact. Shared introns had to match in residue and phase (a separate comparison of HisA allowed a one-column offset). The count for ordinary genes omitted *PBGD*, which has no introns in sponges. A further test counted the genes that lay on corresponding chromosomes in all three genomes compared (*Pocillopora* and two homoscleromorphs). This test and the survey thresholds were preset. An earlier report suggested that the zoanthid *Palythoa* retains genes for making unspecified essential amino acids [8].
- **Outputs:** The state of each gene in each assembly (intact, disrupted, fragmentary, or not assigned to the host), genus counts for each animal group, and shared intron positions for each gene.

### E2. Flanking sequences in 16 sponge and cnidarian genomes show that most histidine-synthesis loci lie among animal genes, as expected of host DNA rather than contaminants.

To distinguish host genes from those of symbionts or other contaminants, 111 histidine-synthesis loci were examined in 12 cnidarians and four sponges. Animal genes flanked 102 of these loci (Figs. 1c, 3), including all seven loci in 11 of the genomes. Ordinary genes of 15 of these hosts (none was examined in *Leucosolenia*) had animal neighbors just as often (110 of 119 loci), whereas none of 80 nonanimal controls did (Fig. 3). The histidine-synthesis loci also resembled host DNA in base composition and abundance. Their GC content always lay within the range of the host genome, and their read depth was host-like (0.5–2.0 times the depth of ordinary genes) in 29 of 31 DNA sequencing runs. The 31 runs covered 13 species and included individuals other than those used for assembly. In a separate screen of the coral *Pocillopora*, all seven genes were present in each of 260 public DNA samples from wild colonies. Like an earlier analysis of one clade of stony corals [2], these results argue against contamination from symbionts, fungi, or protists.

![Three gene maps, each beside a bar, show that animal genes flank 102 of 111 histidine-synthesis loci, 110 of 119 ordinary gene loci (in 15 genomes) and 0 of 80 nonanimal controls.](figures/ev-hostdna-chart.svg)

**Fig. 3.** Most histidine-synthesis loci in four sponge and 12 cnidarian genomes lie among animal genes, as expected of host DNA. Beside gene maps, bars show that 92% of histidine-synthesis loci (102 of 111) are flanked by animal genes within 50 kb. Ordinary host genes (positive control), comprising eight genes outside the pathway in 15 of these genomes (three of them from sponges), have animal neighbors equally often (92%, 110 of 119 loci). Nonanimal DNA (negative control), comprising 60 fungal and protist loci and 20 random windows of a dinoflagellate genome, never meets this criterion (0 of 80). Totals include loci whose flanking DNA could not be classified.

**Limitations.** Contamination is not excluded in one stalked jellyfish, where flanking DNA was often inconclusive. In two corals, histidine-synthesis genes had higher nonsynonymous-to-synonymous diversity ratios than ordinary genes (0.21 and 0.32 versus 0.12), possibly reflecting weaker constraint.

- **Data:** Sponge and cnidarian assemblies (D1); Control genomes (D2); DNA sequencing runs (D3)
- **Inputs:** Twelve cnidarians: *Pocillopora* GCF_036669915.1, *Siderastrea* GCA_964017195.1, *Stephanocoenia* GCA_965112835.1, *Duncanopsammia* GCA_964258685.1, *Rhodactis* GCA_965240485.1, *Antipathes* GCA_977019255.1, *Plumapathes* GCA_964036285.1, *Palythoa* GCA_965234985.1, *Umimayanthus* GCA_977925915.1, *Actinernus* GCA_030867875.1, *Nausithoe* GCA_965183845.1, and *Calvadosia* GCA_900245855.1. Four sponges: *Corticium* GCF_963422355.1, *Oscarella* GCF_947507565.1, *Sycon* GCF_964019385.1, and *Leucosolenia* (ERZ26858995, a whole-sample assembly filed as a sponge metagenome). Nonanimal controls: *Monosiga* GCA_000002865.1, *Capsaspora* GCA_033442345.1, *Amoebidium* GCA_963693365.1, *Rhizophagus* GCA_000439145.3, and *Cladocopium* GCA_947184155.2. Ordinary genes: *ALAD*, *DHPS*, *DPH5*, *PBGD*, *PSAT*, *RPE*, *SRM*, and *UROD*. Reads: 35 public SRA DNA runs (31 usable), and public DNA samples of *Pocillopora* (260, of which 120 were examined base by base) and *Orbicella* (90).
- **Method:** Gene predictions from the survey located 111 of 112 possible loci. The 50 kb on each side was compared with eukaryotic proteins from EukProt [7] and prokaryotic Swiss-Prot proteins by DIAMOND blastx (E-value 1e−6). A custom program gave each match of at least 80 bits the taxonomic group of its best hit, ignoring same-species hits for the controls. A locus counted as flanked by animal genes if at least two matches, and at least 70% of all its matches, were closest to animal proteins. The host GC range was the 1st–99th percentile of 20-kb windows in each assembly. Relative depth was calculated from median counts of exonic 31-mers in 1.4–23 Gb per run. Thresholds were preset, and the analysis was not blind. The *Pocillopora* and *Orbicella* samples were screened separately for the seven genes and for disruptive variants.
- **Outputs:** A flank classification and GC content for each locus, and one depth ratio for each sequencing run.

### E3. Public RNA-seq data show that three sponges and diverse cnidarians produce spliced transcripts of histidine-synthesis genes.

RNA-seq runs were searched for the genes’ predicted exon–exon junctions, which occur in spliced transcripts but not in genomic DNA. RNA from *Siderastrea siderea*, a stony coral of the complex clade, contained 37 of 39 junctions but none of 39 controls made by swapping the two halves of each junction. Genomic DNA was not detected in the two RNA runs tested, which lacked the unspliced exon–intron boundaries seen in this coral’s DNA runs. Most or all of the junctions sought also appeared in other cnidarians, including two further stony corals, a corallimorph, a black coral, a zoanthid, an anemone, and two jellyfish. Even without their symbionts, three corals (*Astrangia* embryos, *Orbicella* larvae, and *Oculina* branches) contained mRNAs of all seven genes. Beyond cnidarians, the sponges *Corticium*, *Oscarella*, and *Sycon* yielded all or nearly all junctions of the HisG gene and most of those in the trifunctional HisIE-HisD gene. These transcripts indicate that members of both phyla express genes of the pathway.

**Limitations.** Transcription alone does not show that the enzymes are active. In the sponges *Corticium* and *Oscarella*, the pathway’s aminotransferase lacks one of the two arginines that normally bind the phosphate of its substrate.

- **Data:** RNA sequencing runs (D4)
- **Inputs:** Matches came from 178 public runs, including runs of *Siderastrea siderea* SRR14295604, *Rhodactis* ERR13654243, *Plumapathes* SRR3407161, *Palythoa caribaeorum* SRR3491882, *Actinernus* SRR21879160, *Calvadosia* SRR10257947, *Nausithoe* ERR14986724, *Corticium* SRR499820, *Oscarella* SRR12538881, and *Sycon* ERR466683. Further RNA data: *Astrangia* (22 libraries; PRJNA956119 and PRJNA1231118), *Oculina* (assembled transcripts; SRP328365), *Orbicella* SRP691821, *Duncanopsammia axifuga* ERR14379131, *Palythoa umbrosa* DRR932009, and *Stephanocoenia intersepta* ERR13999148.
- **Method:** Each predicted exon-exon junction was represented by a 48-nucleotide k-mer, and intronless genes were represented by k-mers of their coding sequence. These k-mers were sought in public SRA runs. For *Siderastrea siderea*, the search also included junctions with swapped halves, as a negative control, and exon-intron boundaries in DNA and RNA runs, as a control for genomic DNA.
- **Outputs:** The number of junctions detected, out of those sought, for each gene and species, and the number of k-mers detected for intronless genes.

### E4. A tree of the concatenated proteins unites the sponge and cnidarian genes in one clade, beside most of the sampled unicellular relatives of animals.

To trace the source of the genes, the seven histidine-synthesis proteins were concatenated and compared across 69 taxa, omitting bacteria and choanoflagellates. The sponge and cnidarian sequences formed one animal clade (100% ultrafast bootstrap support), although the branching among sponge classes was unresolved. This clade persisted when the omitted groups were added and when taxa were sampled more densely. Only two proteins, HisG and HisHF, supported the clade individually, but it did not rest on them alone: a concatenation of four other proteins also recovered it (73% support), and no single protein rejected it in approximately unbiased (AU) tests. If the genes came from fungi or dinoflagellates, the animal clade should lie with those donors. In the 69-taxon tree, the clade lay instead beside seven of the nine sampled unicellular holozoans, which are close relatives of animals (Fig. 4). Support for this position was 91% but fell or disappeared in two other concatenated trees. AU tests on the 69-taxon alignment left the exact sister group unresolved but rejected a position with the sampled fungi or dinoflagellates (*P* < 0.0001). The concatenated tree thus argues against these donors and is consistent with a single origin of the sponge and cnidarian genes.

![A collapsed protein tree joins sponges and cnidarians in one clade (100% support) beside seven of nine unicellular relatives of animals (91%), while dashed positions with fungi or dinoflagellates are crossed out as rejected (p < 0.0001).](figures/ev-trees-chart.svg)

**Fig. 4.** A tree of seven concatenated histidine-synthesis proteins from 69 taxa unites sponges and cnidarians in one clade, consistent with a single origin of their genes. This clade lies beside seven of nine sampled unicellular relatives of animals, although support fell or disappeared in two other concatenated trees. Dashed branches mark the positions expected if the genes came from fungi or dinoflagellates. Approximately unbiased tests, which compare alternative trees, rejected both positions but left the exact sister group unresolved. Percentages give ultrafast bootstrap support, and triangles represent collapsed groups. Other taxa and deeper branching are omitted.

**Limitations.** Horizontal transfer from an unsampled holozoan would give the same tree as vertical descent. Concatenation may hide a mixed-origin pathway: some genes lack an animal clade, and some may come from bacteria, dinoflagellates or fungi.

- **Data:** Sponge and cnidarian assemblies (D1); EukProt v3 proteomes (D5)
- **Inputs:** Animal proteins: HisG, trifunctional HisIE-HisD, HisA, HisHF, imidazoleglycerol-phosphate dehydratase, histidinol-phosphate aminotransferase, histidinol-phosphate phosphatase, and the products of eight ordinary genes, predicted from the 16 sponge and cnidarian assemblies except *Calvadosia*. Homologs from EukProt v3 [7]: unicellular holozoans (EP00120, EP00123 to EP00125, EP00127, EP00128, EP01134 to EP01137; nine are in the 69-taxon tree), choanoflagellates, fungi, dinoflagellates, and other eukaryotes. The single-gene trees (62–98 taxa) also contained 11–16 prokaryotic sequences (2–8 for ordinary genes).
- **Method:** Homologs were collected with DIAMOND (E-value below 1e−10; at least 50% coverage, or 40% for fused genes) and aligned with MAFFT, and columns at least half filled (60% for the 69-taxon and four-protein concatenations) were kept. Trees were inferred in IQ-TREE 2.0.7 with ModelFinder and 1,000 ultrafast bootstrap replicates. The 69-taxon alignment (2,572 columns; LG+F+R4 and LG+C20 models) omitted bacteria and choanoflagellates, the latter because three of their genes seem to be of another type. Trees of 81 and 89 taxa added both groups, further trees added more relatives from public data, and transfer from cnidarians was tested in a tree of 45 taxa. HisA, the aminotransferase, the dehydratase, and the phosphatase made up the four-protein concatenation. Alternative positions were generated by regrafting the animal clade, and all 105 were compared by AU tests. Single-gene thresholds were preset, and the analysis was not blind. The 40% cutoff, the concatenation, the 81- and 89-taxon trees, the regrafting, and single-gene tests against the nearest dinoflagellate group were post hoc.
- **Outputs:** Branch supports for each tree, and an AU p-value and log-likelihood difference for each alternative placement.

## Validation

_None._

## Follow-ups

*If the common ancestor of sponges and cnidarians made its own histidine…*

### Q1. Does the starvation sensor GCN2 still switch on histidine synthesis genes in corals and sponges?

Animals that retain the genes for making histidine may reveal how the starvation response worked before this amino acid became essential. During histidine starvation, the kinase GCN2 induces translation of Gcn4 [9], the yeast transcription factor that activates amino acid synthesis genes [10]. Gcn4’s mouse counterpart, ATF4, appears to be under similar translational control [11], so corals and sponges may have inherited this circuit with the pathway. Comparison with relatives that lost the genes could show whether the response repeatedly shifted from making histidine to importing it.

### Q2. Does the toxic intermediate histidinol constrain the order in which animals lose the pathway’s enzymes?

Histidine may have become essential about 17 separate times, offering a rare view of how animals dismantle a pathway. Several vertebrate lineages lost vitamin C synthesis at its last step [12], but losing only the last histidine enzyme, HisD, could cause a buildup of histidinol, which is toxic to mammalian cells [13]. HisD might therefore be lost only after an earlier step fails, or together with the two early enzymes fused to it. Species with partly disrupted pathways could show whether chemistry makes gene loss predictable.

## Data sources

### D1. Sponge and cnidarian assemblies

Genome assemblies of stony corals, black corals, zoanthids, an anemone, jellyfish, and sponges tested for host DNA

- [GCF_036669915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/)
- [GCA_964017195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964017195.1/)
- [GCA_965112835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112835.1/)
- [GCA_964258685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258685.1/)
- [GCA_965240485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965240485.1/)
- [GCA_977019255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977019255.1/)
- [GCA_964036285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964036285.1/)
- [GCA_965234985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965234985.1/)
- [GCA_977925915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977925915.1/)
- [GCA_030867875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030867875.1/)
- [GCA_965183845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965183845.1/)
- [GCA_900245855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900245855.1/)
- [GCF_963422355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963422355.1/)
- [GCF_947507565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_947507565.1/)
- [GCF_964019385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964019385.1/)
- [ERZ26858995](https://www.ebi.ac.uk/ena/browser/view/ERZ26858995)

### D2. Control genomes

Genomes of *Capsaspora*, *Amoebidium*, *Monosiga*, *Rhizophagus*, and *Cladocopium* used as nonanimal controls

- [GCA_033442345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033442345.1/)
- [GCA_963693365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963693365.1/)
- [GCA_000002865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000002865.1/)
- [GCA_000439145.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000439145.3/)
- [GCA_947184155.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947184155.2/)

### D3. DNA sequencing runs

Public whole-genome DNA runs used to compare read depth of histidine and ordinary genes

- [SRR35595710](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35595710)
- [ERR12318592](https://www.ebi.ac.uk/ena/browser/view/ERR12318592)
- [ERR12318595](https://www.ebi.ac.uk/ena/browser/view/ERR12318595)
- [ERR10168729](https://www.ebi.ac.uk/ena/browser/view/ERR10168729)
- [ERR10168727](https://www.ebi.ac.uk/ena/browser/view/ERR10168727)
- [ERR11814105](https://www.ebi.ac.uk/ena/browser/view/ERR11814105)
- [ERR14749924](https://www.ebi.ac.uk/ena/browser/view/ERR14749924)
- [ERR12737307](https://www.ebi.ac.uk/ena/browser/view/ERR12737307)
- [SRR24899270](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24899270)
- [SRR24899278](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24899278)
- [ERR13994832](https://www.ebi.ac.uk/ena/browser/view/ERR13994832)
- [ERR13999147](https://www.ebi.ac.uk/ena/browser/view/ERR13999147)
- [SRR41446015](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41446015)
- [SRR41446350](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41446350)
- [ERR14749958](https://www.ebi.ac.uk/ena/browser/view/ERR14749958)
- [SRR26955529](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26955529)
- [SRR33549786](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33549786)
- [ERR12921345](https://www.ebi.ac.uk/ena/browser/view/ERR12921345)
- [SRR26955432](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26955432)
- [ERR14048102](https://www.ebi.ac.uk/ena/browser/view/ERR14048102)
- [SRR11206360](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11206360)
- [SRR37980781](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37980781)
- [SRR21879206](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21879206)
- [SRR21879205](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21879205)
- [ERR14048091](https://www.ebi.ac.uk/ena/browser/view/ERR14048091)
- [ERR14048092](https://www.ebi.ac.uk/ena/browser/view/ERR14048092)
- [SRR13003944](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13003944)
- [ERR2216064](https://www.ebi.ac.uk/ena/browser/view/ERR2216064)
- [SRR27317640](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27317640)
- [SRR27317666](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27317666)
- [SRR27317645](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27317645)
- [SRR11880677](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11880677)
- [ERR14842669](https://www.ebi.ac.uk/ena/browser/view/ERR14842669)
- [ERR13654244](https://www.ebi.ac.uk/ena/browser/view/ERR13654244)
- [ERR13650029](https://www.ebi.ac.uk/ena/browser/view/ERR13650029)

### D4. RNA sequencing runs

Public RNA-seq runs searched for splice junctions of the histidine-synthesis genes

- [SRR14295604](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14295604)
- [SRR10257947](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10257947)
- [ERR14986724](https://www.ebi.ac.uk/ena/browser/view/ERR14986724)
- [SRR21879160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21879160)
- [SRR3407161](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3407161)
- [SRR3491882](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3491882)
- [ERR13654243](https://www.ebi.ac.uk/ena/browser/view/ERR13654243)
- [SRR499820](https://www.ncbi.nlm.nih.gov/sra/?term=SRR499820)
- [SRR12538881](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12538881)
- [ERR466683](https://www.ebi.ac.uk/ena/browser/view/ERR466683)
- [PRJNA956119](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA956119)
- [PRJNA1231118](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1231118)

### D5. EukProt v3 proteomes

Predicted proteomes of unicellular holozoans and other eukaryotes used as outgroups (EP00120, EP00123, EP00124, EP00125, EP00127, EP00128, EP01134, EP01135, EP01136, EP01137, EP00158, EP00160)

## References

1. Liu et al. 2025, BMC Genomics. “Genomic analysis reveals broad adaptability of coral-killing sponge (*Terpios hoshinota*) under environmental stress.” KEGG-based comparison of sponge genomes found histidine, arginine, and asparagine biosynthesis pathways in *Corticium candelabrum*, *Oscarella lobularis*, and *Sycon ciliatum*, but not in *Terpios hoshinota* or the demosponges *Halichondria panicea* and *Amphimedon queenslandica*. [Link](https://doi.org/10.1186/s12864-025-11962-7)
2. Ying et al. 2018, Genome Biology. “Comparative genomics reveals the distinct evolutionary trajectories of the robust and complex coral lineages.” Comparing eight anthozoan genomes, the study found a complete fungal-like histidine biosynthesis pathway in robust corals but not complex corals or anemones, inferring ancestral presence and subsequent loss. [Link](https://doi.org/10.1186/s13059-018-1552-8)
3. Zhang et al. 2026, bioRxiv. “Eleven deep-sea coral genome assemblies unveil insights into evolution, adaptation, and coral biodiversity.” Assembling eleven deep-sea coral genomes, the study scored histidine biosynthesis as complete in all ten hosts in its Fig. 2E (seven octocorals, two black corals, and a zoanthid). [Link](https://doi.org/10.64898/2026.05.06.723128)
4. Richter et al. 2018, eLife. “Gene family innovation, conservation and loss on the animal stem lineage.” Comparing 21 choanoflagellate and 21 animal gene catalogs, the study found biosynthesis pathway components for nine essential amino acids, including histidine, were lost on the animal stem lineage. [Link](https://doi.org/10.7554/elife.34226)
5. Gault et al. 2021, Science Advances. “Lineage-specific variation in the evolutionary stability of coral photosymbiosis.” Hidden-rates reconstructions across coral phylogenies inferred an azooxanthellate ancestor, and the discussion noted robust corals apparently retained an ancestral histidine biosynthesis pathway lost in complex corals. [Link](https://doi.org/10.1126/sciadv.abh4243)
6. Bhattacharya et al. 2016, eLife. “Comparative genomics explains the evolutionary success of reef-forming corals.” Phylogenomic screening of coral genomes identified 41 horizontally acquired genes, including coral-specific ATP phosphoribosyltransferase and histidinol-phosphate aminotransferase of algal/fungal or unclear origin. [Link](https://doi.org/10.7554/elife.13288)
7. Richter et al. 2022, Peer Community Journal. “EukProt: A database of genome-scale predicted proteins across the diversity of eukaryotes.” Compiled a versioned database of predicted proteomes from 993 eukaryotic species across all major supergroups, including a 196-proteome high-completeness comparative subset. [Link](https://doi.org/10.24072/pcjournal.173)
8. Yoshioka et al. 2024, Genome Biology and Evolution. “Azooxanthellate *Palythoa* (Cnidaria: Anthozoa) Genomes Reveal Toxin-related Gene Clusters and Loss of Neuronal Genes in Hexacorals.” Genomes of two azooxanthellate *Palythoa* species showed only ten lost gene families, suggesting essential-amino-acid biosynthesis genes were conserved, though no individual amino acids were named. [Link](https://doi.org/10.1093/gbe/evae197)
9. Wek et al. 1995, Molecular and Cellular Biology. “The Histidyl-tRNA Synthetase-Related Sequence in the eIF-2α Protein Kinase GCN2 Interacts with tRNA and Is Required for Activation in Response to Starvation for Different Amino Acids.” Starvation for histidine or any of several other amino acids stimulated GCN2 to phosphorylate the initiation factor eIF2, the step that induced translation of Gcn4. [Link](https://doi.org/10.1128/mcb.15.8.4497)
10. Natarajan et al. 2001, Molecular and Cellular Biology. “Transcriptional Profiling Shows that Gcn4p Is a Master Regulator of Gene Expression during Amino Acid Starvation in Yeast.” In histidine-starved budding yeast, Gcn4 was required for full induction of at least 539 genes, including genes in every amino acid biosynthetic pathway except that of cysteine. [Link](https://doi.org/10.1128/mcb.21.13.4347-4368.2001)
11. Vattem and Wek 2004, Proceedings of the National Academy of Sciences. “Reinitiation involving upstream ORFs regulates ATF4 mRNA translation in mammalian cells.” Two upstream open reading frames coupled translation of mouse ATF4 to eIF2 phosphorylation during stress, suggesting that this mechanism is conserved from yeast to mammals. [Link](https://doi.org/10.1073/pnas.0400541101)
12. Drouin et al. 2011, Current Genomics. “The Genetics of Vitamin C Loss in Vertebrates.” A review reported that vertebrates lost vitamin C synthesis repeatedly, in all studied cases through mutations in the gene for the pathway’s last enzyme. [Link](https://doi.org/10.2174/138920211796429736)
13. Hartman and Mulligan 1988, Proceedings of the National Academy of Sciences. “Two dominant-acting selectable markers for gene transfer studies in mammalian cells.” Added histidinol was toxic to cultured mammalian cells because it inhibited histidyl-tRNA synthetase, and *Salmonella* HisD protected the cells by converting histidinol to histidine. [Link](https://doi.org/10.1073/pnas.85.21.8047)

## Related conjectures

- [36. Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes](../../08-animals-and-humans/036-shikimate-pathway-in-rotifers/conjecture.md)
- [286. Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones](../../06-mobile-dna/286-dna-transfer-among-corals-and-anemones/conjecture.md)
- [33. Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI](../../02-gene-editors/033-coral-relatives-of-a-restriction-enzyme/conjecture.md)
- [139. Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria](../../07-cellular-complexity/139-bacterial-xxylt1-homolog/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/35

---
id: 324
title: "*Tetraneura* aphids carry chromosomal cassettes whose RNA may enter the root cells of foxtail millet"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Plants", "Invertebrates", "Mobile elements", "Horizontal transfer", "Soil", "Land plants", "Mobile genetic elements", "Horizontal gene transfer", "Gene transfer", "Domesticated genes", "Insects", "Plant–insect interactions", "Genome biology", "aphids", "horizontal transfer", "root RNA", "Tetraneura root aphids; foxtail millet; meadow foxtail", "Animals", "Genes and RNA", "Plants and algae", "RNA reads", "DNA reads", "Genomes"]
related: [239, 232, 78, 15]
version: 1
released_at: "2026-12-17T16:22:15Z"
source: "https://conjectures.claude.com/genome-gazing/324"
---

# 324. *Tetraneura* aphids carry chromosomal cassettes whose RNA may enter the root cells of foxtail millet

## Teaser

In some millet roots, nearly all of the aphid RNA comes from cassettes, short DNA segments that share a border sequence.

## Significance if true

Aphids are known to move some of their RNAs into the plants on which they feed. *Tetraneura* aphids, which alternate between elm galls and grass roots, carry a family of short genomic segments called cassettes. If the conjecture is correct, transcripts of these cassettes would form a new class of transferred RNA that not only reaches roots but also enters their cells. An insect’s chromosomes could thus encode a system for delivering RNA into plant cells.

## Summary

The aphid *Myzus persicae* moves a long noncoding RNA into plants as a virulence factor [1], and two of its mRNAs have been reported to reach roots [2]. Public long-read data from another aphid, *Tetraneura*, now indicate that its chromosomes contain cassettes, short DNA segments flanked by a shared 60-nucleotide border. Although these cassettes lack close matches in the genomes of foxtail millet, rice, and maize, existing RNA-seq data reveal that some roots of all three grasses contain cassette RNA (in millet and maize, with almost no other aphid RNA; Fig. 1a). In the strongest case, 4.8 Gb of a 6.6-Gb millet root library gave 45,392 cassette read-pair matches but none from other sampled regions of the aphid genome. Contamination with aphid bodies cannot explain this result, because reads from those other regions predominated in one whole-aphid library (Fig. 1b). Cassette RNA may thus be made in aphids and then enter root cells (Fig. 1a).

![While the aphid Myzus persicae moves a noncoding RNA into a leaf, RNA of Tetraneura’s chromosomal cassettes lies in a millet root and may enter a root cell, above bars showing that cassettes give all sampled aphid read pairs in one root but 0.5% in whole aphids, and that in selected millet datasets only roots contain their RNA.](figures/figure.svg)

**Fig. 1.** RNA from *Tetraneura* aphid cassettes, short chromosomal segments flanked by a shared 60-nucleotide border, may enter foxtail millet root cells. (a) The aphid *Myzus persicae* moves a noncoding RNA into host plants. *Tetraneura* cassette RNA occurs in or on some roots (solid), but its transfer from aphids and entry into cells are only proposed (dashed). (b) The root library richest in cassette RNA gave 45,392 read pairs from cassettes and none from other sampled regions of the aphid genome. In contrast, one whole-aphid library, the control for contamination with aphid bodies, gave 566 read pairs from cassettes and 123,979 from the other regions. Only part of each library was analyzed. (c) In two millet experiments chosen because they contained cassette RNA, this RNA was detected (positive) in 6 of 15 root libraries but in none of 133 control libraries from other tissues.

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq from independent foxtail millet experiments shows that some roots contain *Tetraneura* cassette RNA but almost no other aphid RNA.

In 4.8 of its 6.6 Gb, the millet root library richest in cassette RNA gave 45,392 cassette read-pair matches but none from other sampled regions of the *Tetraneura* genome. Part (1.3 Gb) of one whole-aphid library showed the reverse pattern, with only 566 cassette read-pair matches compared with 123,979 from the other regions (Fig. 2a). Contamination with aphid bodies therefore cannot explain the cassette reads in this millet root. Across two millet experiments, chosen because they were already known to contain cassette RNA, 6 of 15 root libraries were positive, compared with none of 133 libraries from other tissues (Figs. 1c, 2b). In an unselected public index, cassettes occurred alone in only 5 of 1,511 grass-root RNA studies, compared with 0 of 2,642 dicot-root, 0 of 8,527 soil, and 1 of 201 viral-metagenome studies. A maize dataset also chosen for its cassette RNA had positive roots at 4 of 7 field sites in Japan but at none of 5 sites in the US (*P* = 0.08; Fig. 2b). In some of the Japanese maize roots, cassette RNA again occurred with almost no other aphid RNA. Some rice roots also contained cassette RNA. In pooled libraries, some cassette reads ended in untemplated poly(A) tails, indicating that the reads come from RNA rather than contaminating DNA. The tails marked 39 poly(A) sites, 38% of which were preceded by the polyadenylation signal AATAAA. In this respect, the cassettes differ from millet genes, where the signal precedes 7.8% of sites, and are closer to aphid genes, where it precedes nearly half.

![Columns show a foxtail millet root with 45,392 cassette read pairs and none from other sampled aphid regions, against 566 and 123,979 read pairs in whole aphids, and a second chart shows cassette RNA in 6 of 15 millet root libraries, 0 of 133 from other tissues, and maize roots at 4 of 7 sites in Japan and 0 of 5 in the US.](figures/ev-roots-chart.svg)

**Fig. 2.** Some roots contain RNA from *Tetraneura* aphid cassettes (short DNA segments flanked by a shared border) but almost no other aphid RNA. (a) Cassettes and other sampled aphid genomic regions gave 45,392 and 0 read pairs in the millet root library richest in cassette RNA, compared with 566 and 123,979 read pairs in a whole-aphid library, the control for aphid-body contamination. Both libraries were partially analyzed. (b) In datasets chosen for containing cassette RNA, 6 of 15 millet root libraries and 0 of 133 other-tissue controls were positive, as were maize roots at 4 of 7 Japanese and 0 of 5 US field sites.

**Limitations.** Detection in roots does not establish entry into cells, because aphids may merely deposit the RNA there. Cassettes also occurred with almost no other aphid sequence in virus fractions of some bat and bird feces.

- **Data:** Foxtail millet root RNA (D3); Other grass RNA studies (D6); *Tetraneura* genome assembly (D1)
- **Inputs:** Public RNA-seq data comprised 347 libraries from 11 studies, including foxtail millet (DRP020463, and SRP327275 and SRP263368, which share 40 libraries) and rice (SRP493295, roots according to the study record). Further libraries came from millet roots (SRR40768644 to SRR40768646, ERR5518524, and ERR5518542) and field-grown maize roots (SRP227668). The root library richest in cassette RNA (DRR1164434) was analyzed with a control root (DRR1164430) and whole aphids (DRR351783). Salivary gland and carcass RNA came from gall-stage aphids (SRP336831, probably from a study [3] of the *bicycle* genes implicated in gall development [4]). The search for cell entry used 8,075 grass libraries (chromatin, bisulfite, single-cell or single-nucleus, ribosome, and small RNA). Reference genomes were those of *Tetraneura* (GCA_021307375.1) and foxtail millet (GCF_000263155.2).
- **Method:** Cassette reads were identified with specific 24-mers located within 1 kb of a border and absent from four grass genomes. Other regions were sampled with unique 24-mers more than 20 kb from any border, and reversed k-mers controlled for chance matches. Surveys typically sampled 0.2–0.3 Gb per library, and in the exploratory survey that included rice, a positive library required at least 20 cassette reads over at least 10 loci. Cassette k-mers were also sought in public data from other sources, including feces and soybean. Poly(A) sites required at least 12 untemplated adenines. Their enrichment for AATAAA or ATTAAA at positions −35 to −10 was scaled from 0 (millet) to 1 (aphid), and calling them aphid-like required at least 40 sites and a lower 95% limit above 0.5. Introns were mapped with a custom program. The signs of cell entry sought included 24-nucleotide siRNA peaks and CHG and CHH methylation. The cell-entry, poly(A), splicing, and gland tests were preset.
- **Outputs:** For each library, counts of cassette reads, other aphid reads, reversed-control reads, and cassette loci. The presence of AATAAA at each poly(A) site, the length of each intron, and the percentage unspliced in each root.

### E2. Nanopore reads from one gall colony locate cassettes within *Tetraneura* chromosomes, and DNA extracted from some grass roots also contains cassettes.

A motif search identified 494 candidate cassette sites in the *Tetraneura* genome assembly. Twelve raw Nanopore reads, each from a different locus, spanned a cassette and continued into aphid DNA on both sides, which supports a chromosomal location rather than misassembly of foreign DNA. In the aphid genome, the border that the cassettes share is associated with two kinds of virus-like sequence. First, additional copies of the border, including two divergent ones, lie beside capsid and replication genes from densoviruses (small insect viruses). Second, the chromosomes contain three similar copies of a hairpin that is inferred to be viral, and in 2 of 5 whole-aphid DNA samples, this hairpin was joined to the borders of many cassettes. DNA from grass roots was also examined, in datasets chosen because they were already known to contain cassettes. Cassette reads outnumbered other sampled aphid reads in all six maize roots and 4 of 7 turfgrass root interiors, but in none of the four whole-aphid samples compared. Together, the four turfgrass root interiors with this excess gave 674 cassette reads, compared with only 2 reads from nearby regions of the aphid genome and 4 from distant regions. Like cassette RNA, cassette DNA thus occurs in some roots with almost no other aphid sequence.

**Limitations.** A free densovirus-like element, rather than the aphid, could join cassettes to hairpins and carry cassette DNA and RNA to roots. The densovirus genes of *Tetraneura*, which need not indicate an active virus [5][6], were not detected in the root libraries tested, but a distantly related virus remains possible. The cassette DNA in roots could also lie outside cells: aphid densoviruses may circulate in plants [7], the roots were possibly unwashed, and the turfgrass result could reflect a tightly bound surface deposit. In a separate count, 36 of 180 turfgrass and maize root reads fit another cassette-positive run (feces, viromes, ants, other roots) at least 2 identity points better than any *Tetraneura* library, versus 2 of 135 reads from aphid libraries. Moreover, the excess of cassette DNA rests on one analysis and was not seen in foxtail millet, where root-associated DNA instead indicated the presence of whole aphids. Finally, about 90–310 of the 494 candidate cassette sites may be chance motif matches, and the Nanopore reads, expected to span at least 10 loci, did so only when longer reads were sampled.

- **Data:** *Tetraneura* genome assembly (D1); Gall aphid reads (D4)
- **Inputs:** The *Tetraneura* genome (GCA_021307375.1) was compared with Nanopore reads from one elm-gall colony (SRR32628560) [8]. Whole-aphid DNA came from the same colony (SRR33632138), from *T. sorini* (SRR33632137) [8], and from three other samples (SRR35391595, SRR35391596, and SRR23525765), with SRR33632138, SRR33632137, and SRR23525765 deposited under *Buchnera aphidicola*. Other DNA reads came from turfgrass (SRP684233), maize (SRP405339), and root-associated foxtail millet samples (SRP141739).
- **Method:** Cassettes were defined by a shared border, like the bracovirus proviral segments of a parasitoid wasp [9] but unlike ichnovirus segments [10]. Copies of the 60-nucleotide cassette border were found with a 34-nucleotide query (up to seven mismatches), and a candidate site required a CACTATATA motif within 2 kb. A spanning read had to extend 1.5 kb or more on both sides of a border cluster (mapping quality at least 20), and in the 12 reads reported, every border lay at least 1.5 kb from both read ends. The preset threshold of 10 spanning reads over 10 loci was applied to 150 reads of at least 2.5 kb and then, post hoc, to 150 reads of at least 6 kb. Hairpin joins were counted in raw reads and read pairs that crossed the border. Cassettes, nearby regions (2.5–8 kb away), and distant regions were each sampled with the same number of 24-mers.
- **Outputs:** Candidate cassette sites and the number of spanning reads at each locus. Hairpin joins and counts of cassette, nearby, and distant reads in each sample or sample group.

### E3. Genome assemblies of foxtail millet, rice, sorghum, and maize do not themselves contain close matches to the cassettes.

To test whether the cassette RNA in roots is ordinary plant RNA, each grass genome was searched with windows of aphid sequence around the 494 candidate cassette sites. None of these windows gave a hit of 100 nucleotides or more, whereas an equal number of random aphid windows gave one or two such hits per genome (Fig. 3a). In foxtail millet, a more sensitive search did find weak hits, but no more often for cassettes than for random aphid windows (Fig. 3b). The same search recovered all 100 millet windows used as positive controls, even after 10% of their positions were mutated (Fig. 3b). Some millet lines could still carry cassettes that the reference genome lacks, so the search was extended to other DNA from the foxtail millet genus, *Setaria*. Cassettes were not found in 12 genomes of this genus or in contigs assembled from 8,289 public *Setaria* DNA libraries. Nor were they found in 33.7 Gb of DNA reads from libraries Xiaomi-2 and Xiaomi-3. These two libraries come from the study of Xiaomi, a millet mutant that derives from cultivar Jingu21 and has cassette RNA in its roots. Together, these searches argue against the millet genome as the source of the cassette RNA in roots.

![Empty outlines under foxtail millet, rice, sorghum and maize mark zero hits for 494 aphid cassette windows, against one or two random aphid windows with a hit per genome, and bars show that a sensitive millet search finds hits for few aphid windows but for every millet control window.](figures/ev-genomes-chart.svg)

**Fig. 3.** Four grass genome assemblies lack close matches to *Tetraneura* aphid cassettes, short DNA segments flanked by a shared border. (a) Windows with a hit of at least 100 nucleotides are counted per genome for cassette windows (aphid sequence around candidate cassette sites) and for random aphid windows, the control. (b) Bars show the percentage of windows with a hit in a more sensitive foxtail millet search. This search found weak hits for 4 of 494 cassette windows and 7 of 494 random aphid windows but recovered all 100 positive controls, which are millet windows with 10% of their positions mutated.

**Limitations.** The cassettes could have arisen in a grass and diverged, because the genome search covered only four grasses. Raw reads from one *Setaria* library contained cassettes (with whole-aphid DNA), and the contig search could miss rare sequences.

- **Data:** *Tetraneura* genome assembly (D1); Grass reference genomes (D2)
- **Inputs:** Cassette and random windows from the *Tetraneura* genome (GCA_021307375.1) were compared with the foxtail millet (GCF_000263155.2), rice (GCA_001433935.1), sorghum (GCA_000003195.3), and maize (GCF_902167145.1) genomes. Further *Setaria* data comprised the 12 genomes in GenBank on December 5, 2026, contigs from indexed public DNA libraries, and Xiaomi DNA reads (SRR11839987, SRR11839988).
- **Method:** Each window extended 1.5 kb on either side of a cassette motif and was searched with blastn, with a word size of 11 in the sensitive search. Under preset criteria, a grass derivation was accepted if at least 10% of cassettes reached 98% identity over 200 nucleotides or more, and was rejected if no more than 1% reached 90% identity over that length. Contigs were searched for 80 cassette k-mers, and Xiaomi reads were searched for 5,496 k-mers.
- **Outputs:** The number of windows with a hit in each grass genome, the length and identity of each hit, and the presence of cassettes in each *Setaria* genome or DNA library.

### E4. Long genomic reads from one accession of another grass, meadow foxtail, do contain arrays of cassette-like sequence beside grass DNA.

The cassette border was also sought in meadow foxtail (*Alopecurus pratensis*), which belongs to a different genus from foxtail millet. In 11.4 Gb of sequence from one genomic library, 22 reads matched short sequences (k-mers) from the border, whereas none matched the reversed k-mers used as a control. Some of the matching reads contained an array of as many as nine border fragments beside DNA with homology to millet. Fragments within such arrays were 53–92% identical to *Tetraneura* cassettes, depending on the alignment method. In a larger sample of the same library, 43 matching reads clustered into two arrays, each spanned from end to end by two reads. For one array, both spanning reads extended on one side into grass DNA that aligned at 95% identity to the same locus of a related species, *A. aequalis*. Arrays were also present in both haplotype assemblies of a single meadow foxtail plant. Together, these results point to past entry of cassette-like DNA into a grass lineage, much as a retrotransposon family is thought to have entered flowering plants from ancient aphids or other arthropods [11].

**Limitations.** The arrays could have arrived without aphid feeding and do not show that *Tetraneura* delivers cassettes today. Aphid contamination was assessed only in a data subset, which contained one non-cassette aphid read versus four cassette-border reads.

- **Data:** Meadow foxtail long reads (D5); *Tetraneura* genome assembly (D1)
- **Inputs:** Border and cassette sequences from the *Tetraneura* genome (GCA_021307375.1) were sought in genomic long reads from one meadow foxtail accession (ERR17229098, up to 23.9 Gb) and from tall fescue (SRR35257055). Both meadow foxtail haplotype assemblies (GCA_986270105.1, GCA_986270245.1) were also searched.
- **Method:** This exploratory analysis screened reads with 3,890 border 24-mers and, as a control for chance matches, with reversed k-mers. Other aphid reads were counted in a subset of 600,000 reads. In the larger sample (23.9 Gb), borders were found with a 31-mer (up to six mismatches), and a custom program clustered reads by the next 40 nucleotides. A spanning read had to extend at least 2.5 kb on both sides of an array, and a flank was assigned to grass if at least 300 nucleotides aligned to a grass reference.
- **Outputs:** Counts of border reads in each library, border fragments in each read, and clustered and spanning reads in each array. The identity of array fragments to cassettes and of flanks to grass DNA.

## Validation

_None._

## Follow-ups

*If Tetraneura aphids send RNA from chromosomal cassettes into foxtail millet root cells…*

### Q1. Has *Tetraneura* domesticated a densovirus to deliver cassette DNA to roots alongside the RNA?

Inherited viral genes could let an animal send its DNA into plants. Some parasitoid wasps domesticated viruses to deliver genes [12] into caterpillars, and densoviruses might suit this role because their relative, adeno-associated virus, can package nonviral DNA [13] placed between its genome ends. The aphid’s genome contains candidate parts: densovirus genes beside copies of the cassette border, and a virus-like hairpin sometimes joined to cassettes. An answer could explain cassette DNA in some grass roots and reveal the wasps’ strategy in herbivores.

### Q2. Do root cells translate cassette RNA, making proteins on the aphid’s behalf?

A plant that reads an insect’s mRNA could end up building the proteins that manipulate it. Some cassette RNAs have mRNA-like poly(A) tails, and root cells might translate any that encode proteins, much as the fungus *Botrytis cinerea* translates mRNAs it receives [14] from *Arabidopsis*. The products might benefit the insect, since barley engineered to make a *Rhopalosiphum padi* effector became more susceptible to that aphid [15]. Finding plant-made cassette proteins could reveal aphid effectors overlooked because they need no secretion signal.

## Data sources

### D1. *Tetraneura* genome assembly

Reference assembly of *Tetraneura akinire* (as *T. nigriabdominalis* [3]) used to place cassettes and borders

- [GCA_021307375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021307375.1/)

### D2. Grass reference genomes

*Setaria*, rice, sorghum, and maize assemblies searched for cassette matches

- [GCF_000263155.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000263155.2/)
- [GCA_001433935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001433935.1/)
- [GCA_000003195.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000003195.3/)
- [GCF_902167145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_902167145.1/)

### D3. Foxtail millet root RNA

Foxtail millet RNA-seq runs with cassette-positive and cassette-negative roots; SRP327275 and SRP263368 share 40 libraries

- [DRR1164434](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1164434)
- [DRR1164430](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1164430)
- [DRP020463](https://www.ncbi.nlm.nih.gov/sra/?term=DRP020463)
- [SRP327275](https://www.ncbi.nlm.nih.gov/sra/?term=SRP327275)
- [SRP263368](https://www.ncbi.nlm.nih.gov/sra/?term=SRP263368)

### D4. Gall aphid reads

Nanopore and short reads of one *Tetraneura* elm-gall colony and whole-aphid RNA

- [SRR32628560](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32628560)
- [SRR33632138](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33632138)
- [DRR351783](https://www.ncbi.nlm.nih.gov/sra/?term=DRR351783)

### D5. Meadow foxtail long reads

Long DNA reads of meadow foxtail and tall fescue searched for cassette-like arrays

- [ERR17229098](https://www.ebi.ac.uk/ena/browser/view/ERR17229098)
- [SRR35257055](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35257055)

### D6. Other grass RNA studies

Rice root RNA, and proso millet RNA from roots or organ mixtures that included roots, from studies with cassette reads

- [SRP493295](https://www.ncbi.nlm.nih.gov/sra/?term=SRP493295)
- [SRP482566](https://www.ncbi.nlm.nih.gov/sra/?term=SRP482566)
- [SRP526503](https://www.ncbi.nlm.nih.gov/sra/?term=SRP526503)

## References

1. Chen et al. 2020, Proceedings of the National Academy of Sciences. “An aphid RNA transcript migrates systemically within plants and is a virulence factor.” *Myzus persicae* translocated transcripts of the novel *Ya* gene family into plants, some migrating to distal leaves, and a *Ya* lncRNA promoted aphid fecundity as a virulence factor. [Link](https://doi.org/10.1073/pnas.1918410117)
2. Song et al. 2021, Plant Diversity. “Inter-species mRNA transfer among green peach aphids, dodder parasites, and cucumber host plants.” RNA sequencing after *Myzus persicae* fed on dodder parasitizing cucumber detected three aphid mRNAs in leaves of the cucumber host, two of them also in its roots. [Link](https://doi.org/10.1016/j.pld.2021.03.004)
3. Stern and Han 2022, Genome Biology and Evolution. “Gene Structure-Based Homology Search Identifies Highly Divergent Putative Effector Gene Family.” A gene-structure classifier identified 279 candidate *bicycle* genes in a newly sequenced *Tetraneura nigriabdominalis* genome, almost all strongly overexpressed in fundatrix salivary glands relative to carcasses. [Link](https://doi.org/10.1093/gbe/evac069)
4. Korgaonkar et al. 2021, Current Biology. “A novel family of secreted insect proteins linked to plant gall development.” Genetic variation in the aphid salivary gene *dgc* was associated with gall anthocyanin gene expression in *Hormaphis cornu* galls, implicating secreted BICYCLE proteins, hypothesized to be injected, in gall development. [Link](https://doi.org/10.1016/j.cub.2021.01.104)
5. Ahmad et al. 2024, BMC Genomics. “A chromosome-level genome assembly of the Rhus gall aphid Schlechtendalia chinensis provides insight into the endogenization of Parvovirus-like DNA sequences.” Assembling the *Schlechtendalia chinensis* genome revealed 115 integrated parvovirus-like sequences, mostly VP1 coat-protein genes, with no nonstructural genes detected, from multiple independent integrations. [Link](https://doi.org/10.1186/s12864-023-09916-y)
6. Rozo-Lopez et al. 2023, bioRxiv. “Untangling an insect virome from its endogenous viral elements.” Combining RNAseq with a draft genome of *Macrosiphum euphorbiae*, the study showed that an Ambidensovirus reported from RNAseq screens was a transcribed endogenous viral element rather than an exogenous virus. [Link](https://doi.org/10.1101/2023.05.23.541933)
7. Guo et al. 2022, Frontiers in Insect Science. “Aphid Viruses: A Brief View of a Long History.” A review of aphid viruses noting that aphid densoviruses may circulate in plants without known replication there. [Link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10926426/)
8. Tong et al. 2025, Microbiology Resource Announcements. “Draft genome sequences of *Buchnera aphidicola* from three aphid species (Hemiptera: Aphididae: Eriosomatinae) associated with gall formation on elm trees.” Sequenced whole gall colonies of *Tetraneura sorini*, *T. akinire*, and *Eriosoma harunire* to assemble their *Buchnera* genomes; the source of the elm-gall reads. [Link](https://doi.org/10.1128/mra.00336-25)
9. Burke et al. 2014, PLoS Genetics. “Widespread Genome Reorganization of an Obligate Virus Mutualist.” Sequencing the *Microplitis demolitor* genome placed 25 bracovirus proviral segments in eight dispersed loci, each segment bounded by homologous AGCT-containing wasp integration motifs guiding excision. [Link](https://doi.org/10.1371/journal.pgen.1004660)
10. Legeai et al. 2020, BMC Biology. “Genomic architecture of endogenous ichnoviruses reveals distinct evolutionary pathways leading to virus domestication in parasitic wasps.” Genomes of *Hyposoter didymator* and *Campoletis sonorensis* showed ichnovirus proviral segments flanked by segment-specific direct repeats lacking a conserved excision motif, unlike bracoviruses. [Link](https://doi.org/10.1186/s12915-020-00822-3)
11. Gao et al. 2018, Molecular Biology and Evolution. “Horizontal Transfer of Non-LTR Retrotransposons from Arthropods to Flowering Plants.” Phylogenetic analyses of RTE retrotransposons across 82 plants and 42 animals suggested the angiosperm An-RTE family was likely transferred horizontally from ancient aphids or ancestral arthropods. [Link](https://doi.org/10.1093/molbev/msx275)
12. Volkoff et al. 2010, PLoS Pathogens. “Analysis of Virion Structural Components Reveals Vestiges of the Ancestral Ichnovirus Genome.” Two groups of parasitoid wasps were found to have independently domesticated viruses, keeping the particle-making genes in their own genomes and using the particles to deliver DNA into caterpillars. [Link](https://doi.org/10.1371/journal.ppat.1000923)
13. Samulski et al. 1989, Journal of Virology. “Helper-free stocks of recombinant adeno-associated viruses: normal integration does not require viral gene expression.” A nonviral marker gene bracketed by only the terminal 191 nucleotides of adeno-associated virus was amplified and packaged into virions when a helper DNA supplied viral functions. [Link](https://doi.org/10.1128/jvi.63.9.3822-3828.1989)
14. Wang et al. 2023, Cell Host & Microbe. “Plant mRNAs move into a fungal pathogen via extracellular vesicles to reduce infection.” *Arabidopsis thaliana* delivered mRNAs in extracellular vesicles into the fungal pathogen *Botrytis cinerea*, where they were translated, and the proteins from two of the mRNAs were detrimental to infection. [Link](https://doi.org/10.1016/j.chom.2023.11.020)
15. Escudero-Martinez et al. 2020, Journal of Experimental Botany. “An aphid effector promotes barley susceptibility through suppression of defence gene expression.” Transgenic barley expressing the *Rhopalosiphum padi* effector Rp1 was more susceptible to that aphid and showed reduced expression of hormone signaling genes, indicating suppressed defenses. [Link](https://doi.org/10.1093/jxb/eraa043)

## Related conjectures

- [239. Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature](../../06-mobile-dna/239-telomere-tipped-t-dnas-in-root-bacteria/conjecture.md)
- [232. Genomic imprinting may silence the maternal allele of dozens of genes in adult peanut leaves](../../05-genome-rearrangement/232-imprinting-beyond-the-seed/conjecture.md)
- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [15. Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long](../../05-genome-rearrangement/015-one-codon-exons-in-a-marine-alga/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). *Tetraneura* aphids carry chromosomal cassettes whose RNA may enter the root cells of foxtail millet (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/324

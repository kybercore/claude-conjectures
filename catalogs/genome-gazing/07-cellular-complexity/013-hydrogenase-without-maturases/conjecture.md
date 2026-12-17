---
id: 13
title: "Some bacteria may import the di-iron cofactor of their [FeFe]-hydrogenase instead of building it"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Gene evolution", "Enzymes and metabolism", "Gene gain and loss", "Enzymes", "Membrane proteins", "Gene loss", "Microbial genomics", "Bioinorganic chemistry", "[FeFe]-hydrogenase", "H-cluster maturation", "ABC transporters", "Bacteria with [FeFe]-hydrogenase HydA", "Microbes", "Metabolism", "Proteins", "Evolution", "Genomes", "DNA reads"]
related: [219, 293, 32, 311]
version: 7
released_at: "2026-12-17T16:18:49Z"
source: "https://conjectures.claude.com/genome-gazing/13"
---

# 13. Some bacteria may import the di-iron cofactor of their [FeFe]-hydrogenase instead of building it

## Teaser

Microbes could share a cofactor for hydrogen metabolism, much like vitamin B₁₂.

## Significance if true

Microbes use [FeFe]-hydrogenase to produce or consume hydrogen gas. The enzyme depends on a di-iron unit, a cofactor that each cell is thought to build for itself with proteins called maturases. However, many bacteria keep the enzyme without any detectable maturase, and these bacteria often encode a putative importer. If the conjecture is correct, importing the unit or a precursor would offer them an alternative to building it. Microbes could then share this cofactor, much as they share vitamin B₁₂.

## Summary

In the laboratory, cells that lack maturases can activate [FeFe]-hydrogenase (HydA) by taking up a synthetic di-iron unit [1][2]. In nature, some archaea and bacteria encode HydA but appear to lack one or more maturases [3][4][5], and a survey found ATP-binding cassette (ABC) transporter genes in some *hydA* neighborhoods [6]. Public genome assemblies now reveal thousands of bacteria that retain HydA without any detectable maturase, too many to be explained by assembly gaps. These maturase-less bacteria often encode a putative importer of unknown cargo, usually a particular ABC system and rarely a TonB-dependent receptor (Fig. 1a). Across HydA-encoding bacteria, such importers occurred in 56% of maturase-less genomes, compared with 13% of maturase-encoding genomes (Fig. 1b). The difference persisted among close relatives (63% compared with 29%), and for the ABC system it recurred in newly released genomes with divergent HydA. In bacteria, retention of HydA without maturases may thus be linked to these putative importers, which could take up the di-iron unit or a precursor (Fig. 1a).

![A bacterium whose maturases build the di-iron unit of FeFe-hydrogenase is compared with a maturase-less bacterium that may take it up through a putative ABC importer, above bars showing importers in 56% of maturase-less against 13% of maturase-encoding genomes and 9,106 maturase-less genomes against at most 770 expected from assembly gaps.](figures/figure.svg)

**Fig. 1.** Retention of [FeFe]-hydrogenase (HydA) in maturase-less bacteria, which lack detectable HydE, HydF, and HydG, may be linked to a putative importer. (a) Maturases build the di-iron unit of HydA (left), whereas maturase-less bacteria may import this unit or a precursor (pale yellow) through an ATP-binding cassette (ABC) system of unknown cargo (right). Dashes mark what is proposed, expected or not found, and gene positions are arbitrary. (b) Among HydA-encoding bacteria, putative importers (the ABC system or, rarely, a TonB-dependent receptor) occur in 56% of 9,581 maturase-less genomes and 13% of 11,119 genomes with maturases. In 1,377 pairs of nearest relatives (one without maturases and one with), which control for lineage, the respective values are 63% and 29%. (c) A separate search of 120,182 genomes found 9,106 maturase-less genomes encoding HydA with an intact active site, compared with at most 770 expected to appear maturase-less because of assembly gaps.

## Outcome

_None._

## Evidence

### E1. Genome assemblies reveal thousands of bacteria that encode [FeFe]-hydrogenase (HydA) without any detectable maturase, far more than assembly gaps can explain.

A search of the Genome Taxonomy Database (GTDB) identified 9,106 representative bacterial genomes that encode HydA with an intact active site but lack all three maturases, HydE, HydF, and HydG (Fig. 1c). These absences could be artifacts of either incomplete assembly or insensitive searches. However, a model of genome completeness attributed no more than 770 of them to assembly gaps, even by the widest estimate (Fig. 2). Moreover, genes that fell into such gaps should reappear in newly released assemblies of close relatives, but the maturases reappeared consistently for only 28 of the 1,269 genomes tested. The searches were also sensitive enough to recover 99.3% of HydG and 98.5% of HydE sequences from phyla that had been left out of the search profiles. To reveal any unannotated genes, 683 maturase-less genomes were then searched in all six reading frames. This search found a single HydE fragment and no HydG, whereas it detected maturases in all 200 maturase-encoding controls. Together, these tests argue that most of the absences do not result from assembly gaps or overlooked close homologs.

![Two bars compare at most 770 genomes expected to have their maturase genes in an assembly gap, drawn as a broken gene map, with 9,106 bacterial genomes observed to encode HydA without any detectable maturase.](figures/ev-absence-chart.svg)

**Fig. 2.** Bacterial genomes that encode [FeFe]-hydrogenase (HydA) without detectable maturases far outnumber those expected from assembly gaps. Bars count genomes, among 120,182 searched, that encode HydA with an intact active site but no detectable maturase (HydE, HydF, or HydG). The upper bar shows that gaps could explain at most 770 genomes, by the widest estimate from a model of genome completeness. The lower bar shows the 9,106 genomes observed, with a bracket marking the excess. Adjacent diagrams depict maturase genes that would have fallen into a gap (top) or were not detected (bottom). Gene positions are arbitrary.

**Limitations.** The maturases could be present but too divergent for the searches to detect [4]. Truly maturase-less cells could build the di-iron unit another way (e.g., ISC machinery) [3], or their HydA could be inactive [5].

- **Data:** GTDB R232 representatives (D1); Newer public genomes (D2)
- **Inputs:** The main set was 120,182 representative bacterial genomes from GTDB release R232, each at least 90% complete and at most 5% contaminated. Relatives with near-identical HydA were drawn from 519,439 bacterial and archaeal genomes released between September 4, 2025, and December 2, 2026.
- **Method:** Custom profile hidden Markov models identified HydA and the maturases, in a count separate from the importer census. Sensitivity was measured by leave-one-phylum-out recovery, and the absences expected from gaps were modeled from genome completeness. Maturases were counted as reappearing if at least half of a genome’s newly released, near-complete relatives encoded two or three of them.
- **Outputs:** Observed and expected numbers of maturase-less genomes were recorded, along with recovery rates for HydG and HydE and the maturase content of each genome’s relatives.

### E2. Raw sequencing reads from 96 maturase-less isolates support the absence of two maturases, HydG and HydE, independently of genome assembly.

HydG and HydE were sought directly in the reads of bacterial isolates whose assemblies encode HydA without any detectable maturase. If the two genes had merely been missed during assembly, they would remain in the reads in proportion to sequencing depth. In that case, the isolates together should have yielded about 27,800 matches to HydG, but they yielded only 45 (Fig. 3). Matches to HydE were similarly scarce, with 121 found compared with about 33,700 expected. Neither gene was detected in any of the 96 isolates, whereas HydA was detected in 95 of them, and both genes were detected in all 49 maturase-encoding control isolates. These shortfalls argue against faulty assembly as the reason that the isolates appear to lack the two genes.

![Beside drawings of many raw reads over two maturase genes in an assembly gap and of an assembly with almost no such reads, long dashed bars for about 27,800 expected HydG and 33,700 expected HydE matches dwarf the 45 and 121 observed in 96 maturase-less isolates.](figures/ev-reads-chart.svg)

**Fig. 3.** Raw reads support the absence of the maturases HydG and HydE from 96 maturase-less bacterial isolates, whose assemblies encode [FeFe]-hydrogenase (*hydA*) but no detectable maturase. Bars show read matches summed over these isolates. If assembly had missed both genes, sequencing depth predicts about 27,800 matches to HydG and 33,700 to HydE (top, dashed outlines). However, only 45 and 121 matches, respectively, were observed (bottom). Both maturases were detected in all 49 maturase-encoding control isolates (not shown). The reads and gene positions at left are illustrative.

**Limitations.** Most maturase-less genomes came from metagenomes and were not tested, so assembly or binning artifacts could still explain some apparent absences. Even in the isolates, the read search could not detect divergent maturase genes.

- **Data:** Raw sequencing reads
- **Inputs:** Raw genomic reads came from 96 bacterial isolates with maturase-less assemblies.
- **Method:** A custom program searched the unassembled reads for HydG and HydE sequences. Sequencing depth was used to estimate how many matches each gene would give if it were present.
- **Outputs:** For each maturase, observed and expected matches were summed over the 96 isolates.

### E3. A genome census shows that maturase-less genomes are enriched for putative importers of unknown cargo, even when compared with their close relatives.

Among HydA-encoding bacteria, 9,581 genomes without detectable maturases were compared with 11,119 that encode maturases. In this census, a putative importer (a particular ABC system or, rarely, a TonB-dependent receptor) occurred in 56% of the maturase-less genomes but in only 13% of the others (Fig. 4). A separate count, which added a third, weaker candidate (HymD), found putative importers in just 211 of 100,143 genomes without HydA. To control for lineage, the comparison was repeated in 1,377 pairs of nearest relatives on the species tree (1,199 within a family, 753 within a genus), one without maturases and one with. An importer occurred in 63% of the paired maturase-less genomes and in 29% of their maturase-encoding relatives (Fig. 4). In 517 of these pairs, only the maturase-less genome had an importer, whereas 47 pairs showed the reverse (266 compared with 20 within genera). However, the importers had been chosen for their enrichment in the census, which may inflate the contrast. The ABC system was therefore retested in two ways. First, a narrow clade of ABC binding proteins was chosen independently, using half of the taxonomic families. In the held-out half, 108 pairs had this clade only in the maturase-less genome, whereas 16 pairs showed the reverse. Second, the ABC system showed the same pattern in newly released genomes with divergent HydA, even after matching for lineage, genome size, and number of ABC ATPases (42 pairs compared with 8). By contrast, most of 72 control gene families did not show such enrichment in the same matched genomes (exceptions included one encoded near *hydA*). The association with the ABC system thus held in these newer genomes.

![Grouped bars show a putative importer in 56% of maturase-less genomes against 13% of genomes with maturases in the whole census, and in 63% against 29% among paired nearest relatives.](figures/ev-census-chart.svg)

**Fig. 4.** Putative importers are enriched in maturase-less genomes, which encode [FeFe]-hydrogenase (HydA) without detectable maturases (crosses), compared with control genomes encoding both HydA and maturases (dots). Bars show the percentage of genomes encoding a putative importer, defined as a particular ATP-binding cassette system or, rarely, a TonB-dependent receptor. In the whole census (top), importers occur in 56% of maturase-less genomes and 13% of controls. Among 1,377 pairs of nearest relatives (bottom), importers occur in 63% of maturase-less genomes and 29% of controls. The importers were chosen for their enrichment in the census, and this choice may inflate the contrast.

**Limitations.** The putative importers could carry other ligands or hitchhike with *hydA* rather than supply the di-iron unit. HydA sequences in maturase-less genomes were not detectably more decayed without an importer than with one.

- **Data:** GTDB bacterial and archaeal genomes; Pfam families (D5); PDB 3HN0 (D4)
- **Inputs:** The census drew on the Genome Taxonomy Database (GTDB), and the narrow ABC clade was analyzed in 6,772 genomes. The separate count covered 10,418 maturase-less genomes, 10,943 maturase-encoding genomes and 100,143 genomes without HydA. Newly released genomes were those that appeared after September 3, 2025. The ligand pocket of a related ABC binding protein was examined in PDB 3HN0.
- **Method:** Candidate importers, including the NMT1-like ABC system, were drawn from hydrogenase operons in an exploratory analysis and scored with profile hidden Markov models. Maturase-less genomes were paired or tested for decay only if their HydA was intact. The narrow ABC clade was chosen from 106 clades of NMT1-fold binding proteins, without the census profile. Newly released genomes were scored with that profile in one pair per taxonomic family, and their HydA was counted as divergent below 95% identity to earlier sequences. Maturase loss was modeled on HydA and species trees, and decay was compared among relatives by three measures with preset thresholds, including dN/dS.
- **Outputs:** The analyses gave the importer frequency in each class of genome, the numbers of pairs with an importer in only one member, and relative rates of maturase loss and HydA decay.

### E4. Published culture data are mixed on whether maturase-less bacteria with a putative importer make H₂ when grown without neighboring microbes.

Published H₂ measurements were compiled for maturase-less species that encode a putative importer. If these bacteria rely on their neighbors for the di-iron unit, their HydA should be inactive in pure culture. As predicted, seven species made at most a trace of H₂ when grown alone [7][8][9][10][11][12][13]; for one, *Atopobium parvulum*, the authors reported no hydrogenase gene [10], but the strain’s genome encodes a protein (WP_012808500.1) with the [FeFe]-hydrogenase catalytic domain and its three H-cluster motifs. However, two others did make H₂ in pure culture. The first, *Spirochaeta africana* [14], does not encode a detectable [NiFe]-hydrogenase that could account for the gas. The second, strain CC00311 (labeled *Gemmiger formicilis*), was found in a reanalysis of data from gut isolates [7] and accumulated 60,511 ppm H₂ on an undefined medium. HydG and HydE were not found in the sequencing reads of this strain, although HydF was checked only by annotation. A third species, *Defluviitoga tunisiensis*, also made H₂ when grown alone, but its candidate importer is a borderline match. H₂ production by these three maturase-less bacteria argues against dependence on neighbors for the di-iron unit. Such cases are rare, however. In a compendium of fermentation products [15], among HydA-encoding species without [NiFe]-hydrogenase or nitrogenase, H₂ was listed for 2 of 51 maturase-less species (one of them *S. africana*), compared with 81 of 151 with maturases. Within shared families, the corresponding counts were 1 of 19 compared with 29 of 48 species. H₂ was not always assayed, entries of “little or no H₂” were counted as none, and H₂ was not listed for any of the 13 maturase-less species without an importer.

**Limitations.** Absent H₂ could reflect H₂-consuming or poorly expressed HydA rather than a missing di-iron unit. Maturase-less *Mesotoga prima* made some H₂ alone with sulfur, yet showed hydrogenase activity only after growth with a partner [16].

- **Data:** Published H₂ culture data; Defluviitoga genomes (D3)
- **Inputs:** Published H₂ measurements were paired with genomes of the same species. The seven species with at most trace H₂ were *Olsenella umbonata* [7], *Faecalibacterium prausnitzii* [8], *Roseburia inulinivorans* [9], *Atopobium parvulum* [10], *Olsenella uli* [11], *Actinotalea subterranea* [12] and *Anaeropeptidivorans aminofermentans* [13]. Six of them lack nitrogenase and [NiFe]-hydrogenase, whereas *A. aminofermentans* encodes a [NiFe] uptake hydrogenase [13] and three adjacent nitrogenase-like genes. The *Defluviitoga* genomes were two assemblies of *D. tunisiensis* (GCF_000953715.1 and GCA_982385095.1) and one of a related species (GCA_029780115.1).
- **Method:** Maturases and putative importers were scored in most genomes with the profile hidden Markov models of the census. *D. tunisiensis* was also searched with separate profiles, *M. prima* was genotyped in a separate search, and the reads of CC00311 were searched for HydG and HydE.
- **Outputs:** Each species was scored for H₂ production, maturases, and putative importers.

## Validation

_None._

## Follow-ups

*If some bacteria without maturases activate [FeFe]-hydrogenase by importing its di-iron cofactor or a precursor…*

### Q1. Do gut bacteria make less butyrate when their neighbors supply the di-iron cofactor?

What a gut bacterium provides to its host, including beneficial butyrate, may depend on cofactors from other species. Fermenters can reroute their electrons: added heme lets aerated *Lactococcus lactis* respire [17], and some human gut bacteria make more butyrate [18] when given a hydrogenase inhibitor. Maturase-less *Roseburia inulinivorans* makes little or no hydrogen when grown alone, but imported cofactor might activate its hydrogenase and divert electrons from butyrate. Pure cultures could then overstate how much butyrate such species supply to the colon.

### Q2. Do hydrogen-consuming bacteria give the di-iron cofactor to maturase-less fermenters and collect hydrogen in return?

Many anaerobic communities run on hydrogen, and a shared cofactor could let hydrogen consumers switch on their suppliers. The sulfate reducer *Desulfovibrio vulgaris* is a plausible donor, since it grows on hydrogen [19] and makes its own [FeFe]-hydrogenase. Under nutrient stress, *D. vulgaris* can exchange molecules in close contact [20] with the fermenter *Clostridium acetobutylicum*, and similar proximity might let a maturase-less partner import the cofactor. Repayment in fuel could explain why a microbe would build a cofactor and give it away.

## Data sources

### D1. GTDB R232 representatives

Bacterial and archaeal representative genomes, ≥90% complete and ≤5% contaminated, newest genome Sep 3, 2025

### D2. Newer public genomes

Bacterial and archaeal genomes released Sep 4, 2025 to Dec 2, 2026

### D3. Defluviitoga genomes

Closed and draft genomes of *Defluviitoga tunisiensis* and a related species (GCA_029780115.1) searched for maturases and importers

- [GCF_000953715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000953715.1/)
- [GCA_029780115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029780115.1/)
- [GCA_982385095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982385095.1/)

### D4. PDB 3HN0

Crystal structure of a substrate-binding protein relative used for the cargo-cleft analysis

- [3HN0](https://www.rcsb.org/structure/3HN0)

### D5. Pfam families

Protein family profiles for HydA, NMT1-like binding proteins, and the ECF transporter subunits that HymD resembles

## References

1. Khanna et al. 2017, Energy & Environmental Science. “In vivo activation of an [FeFe] hydrogenase using synthetic cofactors.” An [FeFe] hydrogenase incorporated synthetic cofactors inside living cells, achieving artificial enzyme activation under in vivo conditions. [Link](https://doi.org/10.1039/c7ee00135e)
2. Land et al. 2019, Chemical Science. “Discovery of novel [FeFe]-hydrogenases for biocatalytic H2-production.” Feeding synthetic [2Fe]adt to *E. coli* expressing apo-[FeFe]-hydrogenases matured them in vivo, enabling purification-free screening that identified active *Solobacterium moorei* and *Thermoanaerobacter mathranii* enzymes. [Link](https://doi.org/10.1039/c9sc03717a)
3. Greening et al. 2024, Cell. “Minimal and hybrid hydrogenases are active from archaea.” Anaerobic archaea across nine phyla encoded active [FeFe] hydrogenases, including an ultraminimal H2-producing DPANN enzyme and hybrid [FeFe]-[NiFe] complexes. [Link](https://doi.org/10.1016/j.cell.2024.05.032)
4. Di Leonardo et al. 2022, Microbiology Spectrum. “Genome-Scale Mining of Acetogens of the Genus *Clostridium* Unveils Distinctive Traits in [FeFe]- and [NiFe]-Hydrogenase Content and Maturation.” HydG was undetected in five *Clostridium* acetogens, hypothesized as divergent radical SAM homologs or HydE/HydF maturation using free CO/CN⁻, pending experimental confirmation. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9431212/)
5. Meyer 2007, Cellular and Molecular Life Sciences. “[FeFe] hydrogenases and their evolution: a genomic perspective.” A genomic survey of [FeFe]-hydrogenases noted several bacterial genomes that encode the enzyme but appear to lack maturation genes, and judged that these bacteria most likely lack active enzyme. [Link](https://doi.org/10.1007/s00018-007-6477-4)
6. Poudel et al. 2016, Biochimica et Biophysica Acta (BBA) - General Subjects. “Unification of [FeFe]-hydrogenases into three structural and functional groups.” Classified [FeFe]-hydrogenases into three unified structural and functional groups, and counted an ABC transporter gene in about 28% of 714 *hydA* gene neighborhoods. [Link](https://doi.org/10.1016/j.bbagen.2016.05.034)
7. Welsh et al. 2025, Nature Microbiology. “A widespread hydrogenase supports fermentative growth of gut bacteria in healthy people.” Gut isolates including *Gemmiger formicilis* grown fermentatively on YCFA were assayed for headspace H2 and hydrogenase transcription, with most group B [FeFe]-hydrogenase encoders producing high H2. [Link](https://doi.org/10.1038/s41564-025-02154-w)
8. D’hoe et al. 2018, eLife. “Integrated culturing, modeling and transcriptomics uncovers complex interactions and emergent behavior in a three-species synthetic gut community.” *Faecalibacterium prausnitzii* A2-165 in monoculture produced formate and no hydrogen gas, unlike *Roseburia intestinalis*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6237439/)
9. Falony et al. 2009, Applied and Environmental Microbiology. “In Vitro Kinetics of Prebiotic Inulin-Type Fructan Fermentation by Butyrate-Producing Colon Bacteria: Implementation of Online Gas Chromatography for Quantitative Analysis of Carbon Dioxide and Hydrogen Gas Production.” *Roseburia inulinivorans* fermented fructose, oligofructose, and inulin to lactate, butyrate, and CO2 without H2, unlike other *Roseburia* species. [Link](https://doi.org/10.1128/AEM.00876-09)
10. Suzuki et al. 2018, PLoS ONE. “Quantification of hydrogen production by intestinal bacteria that are specifically dysregulated in Parkinson's disease.” *Atopobium parvulum* and *Bifidobacterium pseudocatenulatum* produced 559- to 2,164-fold less hydrogen than *Blautia coccoides*. [Link](https://doi.org/10.1371/journal.pone.0208313)
11. Göker et al. 2010, Standards in Genomic Sciences. “Complete genome sequence of *Olsenella uli* type strain (VPI D76D-27CT).” The *Olsenella uli* type strain fermented glucose to lactic, acetic, and formic acids and produced no hydrogen. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3035265/)
12. Semenova et al. 2022, Microorganisms. “Physiological and Genomic Characterization of *Actinotalea subterranea* sp. nov. from Oil-Degrading Methanogenic Enrichment and Reclassification of the Family Actinotaleaceae.” *Actinotalea subterranea* fermented glucose anaerobically to organic acids and CO2 without producing hydrogen. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8878594/)
13. Maus et al. 2022, Frontiers in Microbiology. “The novel oligopeptide utilizing species *Anaeropeptidivorans aminofermentans* M3/9T, its role in anaerobic digestion and occurrence as deduced from large-scale fragment recruitment analyses.” *Anaeropeptidivorans aminofermentans* produced no detectable H2 and encodes a periplasmic [NiFe] group 1a hydrogenase, a type described as uptake hydrogenases. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9682168/)
14. Zhilina et al. 1996, International Journal of Systematic Bacteriology. “Spirochaeta alkalica sp. nov., Spirochaeta africana sp. nov., and Spirochaeta asiatica sp. nov., Alkaliphilic Anaerobes from the Continental Soda Lakes in Central Asia and the East African Rift.” Pure cultures of *Spirochaeta africana* Z-7692 from Lake Magadi fermented glucose to acetate, hydrogen, ethanol, and lactate, whereas *S. asiatica* produced no hydrogen. [Link](https://doi.org/10.1099/00207713-46-1-305)
15. Hackmann & Zhang 2023, Science Advances. “The phenotype and genotype of fermentative prokaryotes.” Assembled phenotypic records, including fermentation end products, for 8,350 prokaryotes, together with 4,355 genomes. [Link](https://doi.org/10.1126/sciadv.adg8687)
16. Fadhlaoui et al. 2018, Environmental Microbiology. “Obligate sugar oxidation in *Mesotoga* spp., phylum Thermotogae, in the presence of either elemental sulfur or hydrogenotrophic sulfate‐reducers as electron acceptor.” *Mesotoga prima* and *Desulfovibrio vulgaris* grew on glucose with only their headspaces joined, whereas neither grew alone in glucose–sulfate medium. [Link](https://doi.org/10.1111/1462-2920.13995)
17. Duwat et al. 2001, Journal of Bacteriology. “Respiration Capacity of the Fermenting Bacterium Lactococcus lactis and Its Positive Effects on Growth and Survival.” When heme was present during aerated growth, the fermenting bacterium *Lactococcus lactis* respired, grew for longer, and survived markedly better. [Link](https://doi.org/10.1128/jb.183.15.4509-4516.2001)
18. Campbell et al. 2023, Microbiome. “H2 generated by fermentation in the human gut microbiome influences metabolism and competitive fitness of gut butyrate producers.” In human gut butyrate producers with a hydrogenase, high hydrogen or the hydrogenase inhibitor carbon monoxide stimulated production of butyrate, lactate, and formate. [Link](https://doi.org/10.1186/s40168-023-01565-3)
19. Valente et al. 2006, Journal of Bacteriology. “Selenium Is Involved in Regulation of Periplasmic Hydrogenase Gene Expression in Desulfovibrio vulgaris Hildenborough.” The sulfate reducer *Desulfovibrio vulgaris* grew with hydrogen as electron donor and made periplasm-facing hydrogenases, including an [FeFe] enzyme. [Link](https://doi.org/10.1128/jb.188.9.3228-3235.2006)
20. Benomar et al. 2015, Nature Communications. “Nutritional stress induces exchange of cell material and energetic coupling between bacterial species.” In an artificial consortium of *D. vulgaris* and *Clostridium acetobutylicum*, tight cell contacts were associated with an exchange of molecules, including proteins, and with increased hydrogen production. [Link](https://doi.org/10.1038/ncomms7283)

## Related conjectures

- [219. The nitroplast, a nitrogen-fixing organelle, may import an algal methyltransferase to modify its ribosomal RNA](../../07-cellular-complexity/219-nitroplast-rrna-methylation/conjecture.md)
- [293. Eukaryote-like tubulins of a marine bacterium may fold without the chaperonin CCT](../../07-cellular-complexity/293-eukaryote-like-tubulins-in-a-bacterium/conjecture.md)
- [32. The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen](../../07-cellular-complexity/032-a-candidate-substrate-for-ebg/conjecture.md)
- [311. Contractile injection systems of some bacteria may carry an RNA polymerase as cargo](../../07-cellular-complexity/311-an-rna-polymerase-as-candidate-cargo/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some bacteria may import the di-iron cofactor of their [FeFe]-hydrogenase instead of building it (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/13

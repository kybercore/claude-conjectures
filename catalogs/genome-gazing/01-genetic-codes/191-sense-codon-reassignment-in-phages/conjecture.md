---
id: 191
title: "Some inovirus-like phages may use their own tRNA to read a serine codon as glycine"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "Code and translation", "Freshwater", "Soil", "Phages and archaeal viruses", "Genetic code and translation", "Codon reassignment", "tRNA", "Virology", "Molecular evolution", "genetic code", "bacteriophage", "Uncultured inovirus-like, forest-soil, lake, and T4-like phages", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads", "Protein databases"]
related: [132, 66, 193, 43]
version: 3
released_at: "2026-12-17T16:20:54Z"
source: "https://conjectures.claude.com/genome-gazing/191"
---

# 191. Some inovirus-like phages may use their own tRNA to read a serine codon as glycine

## Teaser

A virus and its bacterial host could translate the same codon into different amino acids.

## Significance if true

Phages make their proteins on host ribosomes, yet some alter the genetic code with tRNAs of their own. In the known cases, these tRNAs reassign a stop codon. If the conjecture is correct, the tRNA of certain inovirus-like phages would instead reassign a sense codon, which already encodes an amino acid. It would insert glycine at a serine codon, even in a bacterium that uses the standard code. One codon would then specify different amino acids for a virus and its host.

## Summary

Sense codons are known or inferred to have changed meaning in some bacteria [1][2] and mitochondria [3][4][5]. This can happen when a tRNA acquires a new anticodon but keeps the identity elements that determine its amino acid [6][7]. Metagenomes from mammals, forest soil, and a lake now reveal signs of three such reassignments in phages, each accompanied by a matching tRNA gene. In the clearest case, 20 inovirus-like phages encode a tRNA that combines features of glycine tRNAs with the anticodon for the serine codon UCG. All 63 UCG codons in their coat protein genes lie where homologous proteins have glycine, but none of the 135 other serine codons do. This pattern recurs in further phages identified by the tRNA gene alone, whereas relatives in which this gene was not detected use UCG mainly for serine. Inovirus-like phages that encode this tRNA may therefore use it to read UCG as glycine.

![Two tRNA cloverleaves match the same UCG codon, a bacterial one adding serine and an inovirus-like phage's own tRNA proposed to add glycine, with bars showing that coat-gene UCG aligns with glycine in phages that have the tRNA gene and mainly with serine in relatives where it was not found.](figures/figure.svg)

**Fig. 1.** Some inovirus-like phages may use their own tRNA to read the serine codon UCG as glycine. (a) The phage tRNA shares the anticodon 5′-CGA-3′ with a bacterial serine tRNA but has features of glycine tRNAs (the G1:C72 base pair and U73). Dashed lines mark proposed charging and decoding, which have not been measured. (b) In 20 phages encoding this tRNA, all 63 coat-gene UCG codons (nine protein positions) align with glycine in homologous proteins, compared with 0 of 135 other coat-gene serine codons (control) and 0 of 13 UCG codons in other genes. (c) Bars show the shares of coat-gene UCG codons aligned with glycine or serine in homologs, excluding other residues. In further phages identified by the tRNA gene alone, 34 codons align with glycine and none with serine. In 441 relatives in which the tRNA gene was not found downstream of the coat gene, 2 codons align with glycine and 229 with serine. n, number of codons.

## Outcome

_None._

## Evidence

### E1. Coat protein alignments show that inovirus-like phages with a tRNA for the serine codon UCG use this codon where homologs have glycine.

In 20 uncultured inovirus-like phages from metagenomes of livestock and other mammals, the coat gene is followed by a tRNA gene. The encoded tRNA has features of glycine tRNAs (the G1:C72 base pair and U73), but its CGA anticodon matches the serine codon UCG (Fig. 1a). An *Escherichia coli* glycine tRNA engineered to have this anticodon inserts glycine at UCG in a strain lacking the tRNAs that normally read this codon [8]. If the phage tRNA does the same, UCG should lie where homologous proteins have glycine. This was true of the coat genes, in which all 63 UCG codons aligned with glycine, compared with 0 of 135 other serine codons (Fig. 1b). To test whether the tRNA predicts this pattern, its anticodon loop alone was used to retrieve phages from seven other studies. In their coat genes, all 34 UCG codons again aligned with glycine (Fig. 1c), compared with 0 of 84 other serine codons. By contrast, in 441 relatives without a downstream tRNA gene, UCG aligned 229 times with serine but only twice with glycine (Fig. 1c). Likewise, in a larger set of coat genes without a detected tRNA(CGA) gene, 1,019 UCG codons aligned with serine, compared with 53 that aligned with glycine. These comparisons link the preference for glycine to the phage tRNA, which may read UCG as glycine.

**Limitations.** The unknown hosts could themselves read UCG as glycine, with the phages simply following their code [9]. UCG outside the coat gene aligned with serine in close relatives (29 of 58 codons), never with glycine.

- **Data:** Livestock and other animal runs (D7); Inovirus-like phage contigs
- **Inputs:** Twenty inovirus-like phage contigs (0.4–5.2 kb, four of them near-complete genomes) from 20 metagenome runs of livestock and other mammals (14 runs from one study), and 15 related coat genes from seven other studies. For comparison, 441 relatives without a tRNA gene downstream of the coat gene, and 1,377 other UCG-containing coat genes without a detected tRNA(CGA) gene, from 67 runs selected by the anticodon loop.
- **Method:** Each serine codon was classified by the aligned residues of homologs, and UCG codons outside the coat gene were counted separately. The identity of the tRNA was inferred from its sequence. The test in phages retrieved by the anticodon loop was specified in advance and covered UCG at seven distinct positions.
- **Outputs:** Counts of UCG and other serine codons aligned with glycine or serine, in phages with and without the tRNA gene.

### E2. Protein alignments extend the pattern to a forest-soil phage that has a proline-type tRNA for the leucine codon CUG and uses this codon preferentially at proline positions.

An uncultured tailed phage from a forest-soil virome encodes a tRNA that combines the anticodon for CUG with proline identity elements (C1:G72 and A73). Similar tRNAs from actinomycetes insert proline at nonproline codons in *E. coli* [10]. Consistent with such an activity, 126 of 345 CUG codons in the phage aligned with proline in homologs and only 5 aligned with leucine, whereas most of the rest lay at variable positions. The other leucine codons showed the reverse preference, aligning 825 times with leucine but only 11 times with proline. The proline preference of CUG recurred in a second, closely related soil phage, in which 14 CUG codons aligned with proline and none with leucine, whereas CUG favored leucine in other relatives. A codon-by-codon comparison was possible with one distant relative, in which the tRNA gene was not found. Where the forest-soil phage had CUG, this relative had a proline codon 122 times but a leucine codon only 5 times. Conversely, where the relative had CUG, the forest-soil phage had a leucine codon 23 times but a proline codon only once. CUG may thus encode leucine in the relative but proline in the phage with the matching tRNA.

**Limitations.** The proline preference could reflect an unknown host that reads CUG as proline, rather than phage tRNA activity. Wider searches recovered about 980 similar tRNA genes but found no further virus with this preference.

- **Data:** Forest-soil virome and metagenome runs (D6)
- **Inputs:** One circular 96-kb phage genome from a forest-soil virome (SRR35107111) and a second, partly covered soil genome with 94% protein identity to it (raw reads of SRR28756941). For comparison, other relatives with at least 65% identity, and 85 kb of a more distant relative from another forest soil (SRR7097862, 55% mean protein identity). Homologs from public assemblies, GTDB, and IMG/VR.
- **Method:** CUG codons were masked before protein alignment. Each position with at least four homologs was scored by the residue found in at least half of the homologs, or as variable if there was none. The five other leucine codons (1,840 positions) served as controls. The more distant relative was compared in pairwise gene alignments, with CUG masked in both phages. The identity of the tRNA(CAG) was inferred from its sequence. The criteria for the main CUG counts were chosen post hoc, whereas a confirming count against other databases was specified in advance.
- **Outputs:** Counts of CUG and other leucine codons aligned with proline or leucine, and the identity elements of the tRNA.

### E3. Protein alignments add a third case, a lake phage that has an alanine-type tRNA for the arginine codon AGA and uses this codon preferentially at alanine positions.

A temperate phage from a Swedish lake mesocosm encodes a tRNA that combines the anticodon for AGA with alanine identity elements (G3:U70 and A73; Fig. 2a), a combination inferred to read AGA as alanine in basidiomycete mitochondria [5]. When the phage’s proteins were compared with homologs encoded in the standard code, 21 of the 46 AGA codons that could be aligned (of 107 in the genome) faced alanine and only 1 faced arginine (Fig. 2b). This preference persisted under other counting methods (lowest alanine-to-arginine ratio, 23:9). It was not shared by the phage’s CGN arginine codons, which aligned 294 times with arginine but only 15 times with alanine (Fig. 2b). Nor is it a general property of AGA, which favored arginine in standard-code phages without the tRNA and in the bacterial class inferred to include the host. To test whether the alanine preference extends beyond one genome, eight related phage lineages were assembled from public reads and pooled. Of their 55 distinct AGA positions, 21 aligned with alanine and 5 with arginine (Fig. 2b). These relatives therefore appear to share the preference, but only in part. Summed over the lineages, their AGA codons favored alanine in predicted late but not early genes. Overall, these codons also favored alanine less strongly than GCN alanine codons did (*P* = 0.02). Both results are consistent with mixed decoding, in which the phage tRNA and the host’s arginine tRNA would compete for AGA.

![A tRNA cloverleaf with G3:U70, A73 and the anticodon for AGA stands beside diverging bars in which the lake phage’s AGA codons align with alanine 21 times and arginine once, its CGN control codons 15 and 294 times, and the AGA positions of eight related lineages 21 and 5 times.](figures/ev-lake-chart.svg)

**Fig. 2.** A lake phage uses the arginine codon AGA preferentially at alanine positions. (a) The phage’s tRNA combines the anticodon for AGA with identity elements, nucleotides that specify alanine charging. Dashed lines mark proposed, unmeasured charging and decoding. (b) Bars show shares of codons or positions aligned with alanine or arginine in homologous proteins, excluding other residues. The phage’s AGA codons align 21 times with alanine and once with arginine, compared with 15 and 294 times for its CGN arginine codons (control, where N is any nucleotide). Eight pooled related lineages appear to share the AGA preference in part (21 alanine and 5 arginine positions, each counted once across lineages).

**Limitations.** Decoding has not been measured, so the tRNA could be inactive or merely offset phage–host codon usage differences [11]. AGA favored arginine in 23 of 44 unrelated phages with similar tRNAs, and the rest were inconclusive.

- **Data:** JGI IMG; NCBI SRA; GTDB R232
- **Inputs:** The lake phage (one 64,668-nucleotide JGI IMG contig) and 28 SRA runs, including SRR24310157, SRR24310165, SRR24908154, SRR24908155, SRR24908212, SRR27335952, SRR27868855, SRR35971140, SRR39276702, and SRR39530870. The lineages came from PRJNA531348, PRJNA1480336, PRJNA982183, PRJNA1472829, PRJNA1070576, PRJEB39306, PRJNA1340436, and three projects of the reactor lineage (PRJNA1148784, PRJEB91364, PRJNA792038). Homologs from UniRef, NR, GTDB R232, IMG/VR, and 326 standard-code phage genomes. For comparison, 315 of these phages and 796 genomes of the inferred host class, Vicinamibacteria (GTDB R232).
- **Method:** Lake phage proteins were aligned pairwise with homologs, using a custom program or BLASTP. Related phages (67–75% DNA identity to the lake phage) were assembled with MEGAHIT and grouped into lineages at 90% identity. Their proteins were aligned to 53 profiles (MAFFT, pyhmmer) with AGA masked. For the comparison with GCN, each position was counted once per lineage, and a Fisher exact test treated shared positions as independent. A second, blind count overlapped the data of the main count and included 179 related contigs. A custom program identified the tRNA(UCU), and the host was inferred from an imperfect attachment-site match. Tests of individual lineages (five or more positions each), unrelated phages, and replication in new data were specified in advance, whereas the comparison of early and late genes was exploratory.
- **Outputs:** The most frequent homolog residue at each position, alanine and arginine counts for each codon class and lineage, and the identity elements of each tRNA.

### E4. Protein alignments from four T4-like phages give weaker evidence that CGN arginine codons may encode another amino acid in genes with a reassigned stop codon.

Four uncultured T4-like phages have genes in which the stop codon UAG is inferred to encode glutamate, as in some other phages [12], rather than the glutamine reported elsewhere [13]. At least two of the four also encode a tRNA that combines an anticodon for CGN with an alanine identity element (G3:U70). To assess whether CGN has likewise changed meaning, UAG-containing genes from a pair of phages in one lineage were compared with homologs. At conserved positions, only 1 of 17 CGN codons aligned with arginine, compared with 68 of 84 other arginine codons (AGA and AGG). Instead, 10 of the 17 CGN codons aligned with alanine, close to the proportion for GCN alanine codons (53 of 84). This shift was not seen in eight genes without UAG from the remaining two phages, in which 10 of 11 CGN codons aligned with arginine. CGN therefore seems to keep its standard meaning in genes without UAG but possibly encodes alanine in genes where UAG encodes glutamate.

**Limitations.** An altered host genetic code, rather than a phage tRNA, could explain these counts. Positions where only one phage had CGN more often encoded glutamine than the expected alanine in its relative (45 versus 25).

- **Data:** Uncultured T4-like phage genomes; Protein homolog sequences
- **Inputs:** Four uncultured T4-like phage genomes from three lineages, including one from a lake (ERR13340324; contig assembled from the public reads with a custom program) and one from a river (JGI 3300069203), and homologs of their proteins.
- **Method:** Homolog residues were counted at conserved positions of aligned proteins, with AGA and AGG as the arginine control and GCN as the alanine control. A separate count covered genes without UAG. The comparison of codons within the pair and the attempted replication in the remaining two phages, which required at least 15 positions, were specified in advance.
- **Outputs:** Counts of arginine and alanine at conserved positions for each codon class.

## Validation

_None._

## Follow-ups

*If some inovirus-like phages use their tRNA to read the serine codon UCG as glycine…*

### Q1. Does the phage tRNA switch on the coat protein while turning down other phage proteins?

A codon with two meanings could let a virus control its genes without regulatory proteins. Reassignment can enable translation, as when some human gut phages read a stop codon as glutamine [14], or corrupt translation, as when recoded *Escherichia coli* mistranslates viral proteins [15]. Here, UCG aligns with glycine only in the coat gene, so the phage tRNA might supply the coat’s glycines while impairing proteins that need serine at UCG. An answer could show whether tRNA abundance balances virion assembly against replication.

### Q2. Do some tailed phages complete a codon reassignment by destroying the competing host tRNAs?

By erasing a codon’s old meaning, a virus could impose its genetic code on its host. The yeast *Ascoidea asiatica* rarely uses a codon it reads ambiguously [16], yet the forest-soil phage often uses the leucine codon CUG at proline positions. This phage might prevent ambiguity by destroying the host’s CUG-reading tRNAs, much as a defense nuclease cuts an *Escherichia coli* tRNA but spares phage T5’s version [17]. Such cleavage could reveal that one nuclease and one tRNA can redefine a codon.

## Data sources

### D1. Reactor and wastewater reads

Reactor DNA and RNA reads, and wastewater vesicle DNA (PRJEB91364), containing a related phage line and a tRNA(UCU) gene that a few reads link to it

- [PRJNA1148784](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1148784)
- [PRJEB91364](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91364)
- [PRJNA792038](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA792038)
- [SRR30282142](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30282142)
- [SRR30282143](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30282143)
- [SRR30282144](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30282144)
- [SRR30282145](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30282145)
- [SRR30282148](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30282148)
- [SRR30282149](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30282149)
- [ERR15362294](https://www.ebi.ac.uk/ena/browser/view/ERR15362294)

### D2. Deep lake metagenomes

Freshwater reads of one related phage lineage

- [PRJNA531348](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA531348)
- [SRR8894379](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8894379)
- [SRR8894381](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8894381)
- [SRR8894382](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8894382)

### D3. Other relative metagenomes and metatranscriptomes

Aquatic, lake, soil, wetland, and sediment projects containing six related phage lineages

- [PRJNA1480336](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1480336)
- [PRJNA982183](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA982183)
- [PRJNA1472829](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1472829)
- [PRJNA1070576](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1070576)
- [PRJEB39306](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB39306)
- [PRJNA1340436](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1340436)
- [ERR4603490](https://www.ebi.ac.uk/ena/browser/view/ERR4603490)

### D4. Further relative runs

Public SRA runs whose assemblies contain pieces of the related phages

- [SRR24908210](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24908210)
- [SRR39530875](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39530875)
- [SRR23548132](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23548132)
- [SRR34340292](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34340292)
- [SRR13425444](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13425444)
- [SRR29974358](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29974358)
- [SRR17326785](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17326785)
- [ERR4603491](https://www.ebi.ac.uk/ena/browser/view/ERR4603491)
- [SRR14932659](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14932659)
- [ERR15362291](https://www.ebi.ac.uk/ena/browser/view/ERR15362291)

### D5. Host class genomes

796 GTDB R232 genomes of class Vicinamibacteria, the inferred host class

### D6. Forest-soil virome and metagenome runs

Forest-soil virome containing the phage with CUG at proline positions, and the forest-soil metagenome containing its relative

- [SRR35107111](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35107111)
- [SRR7097862](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7097862)

### D7. Livestock and other animal runs

Largest of the five studies with the 20 inovirus-like phages (14 of 20 runs), followed by the seven studies of the further test, including wild herbivores (PRJNA1285886) and horse worms (PRJEB63274)

- [PRJNA1344860](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1344860)
- [PRJNA1285886](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1285886)
- [PRJNA1287231](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1287231)
- [PRJNA994540](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA994540)
- [PRJNA937069](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA937069)
- [PRJNA1203427](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1203427)
- [PRJNA1478216](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1478216)
- [PRJEB63274](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB63274)

## References

1. Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” Comparative genomics predicted that ACA, normally threonine, encodes aspartate in a monophyletic clade of uncultivated Acidimicrobiales, supported by conserved-aspartate alignments and an altered tRNA_UGU. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13819129/)
2. Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Bacterial tRNAs predicted to read CGG, normally arginine, as tryptophan did so in an *E. coli* cell-free system, where native *E. coli* synthetases sufficed, and proteomics of *Anaerococcus prevotii* found tryptophan at CGG codons. [Link](https://doi.org/10.64898/2026.11.10.764470)
3. Ling et al. 2013, Nucleic Acids Research. “Natural reassignment of CUU and CUA sense codons to alanine in *Ashbya* mitochondria.” Comparative protein alignments, mass spectrometry, and tRNA aminoacylation showed that *Ashbya gossypii* mitochondria decode CUU and CUA as alanine via an alanyl-tRNA synthetase-recognized tRNA(UAG). [Link](https://doi.org/10.1093/nar/gkt842)
4. Žihala & Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” Mitochondrial genomes of some green algae of the order Sphaeropleales use AGA and AGG, or AGG only, to encode alanine. [Link](https://doi.org/10.1093/gbe/evz210)
5. Xu 2026, GitHub. Unreviewed findings by AI agents infer that AGA encodes alanine in mitochondria of about 30 basidiomycetes, 28 of 32 genomes having a tRNA for AGA with G3:U70 and A73. [Link](https://github.com/ry-xu/genome-research)
6. Mühlhausen et al. 2016, Genome Research. “A novel nuclear genetic code alteration in yeasts and the evolution of codon reassignment in eukaryotes.” Proteomics and tRNA comparisons showed the yeast *Pachysolen tannophilus* translates CUG as alanine using an anticodon-mutated tRNA(Ala) retaining all major alanine recognition sites. [Link](https://doi.org/10.1101/gr.200931.115)
7. Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” Reviewing noncanonical tRNAs, it reported that some allo-tRNAs expressed in *E. coli* inserted the amino acid dictated by identity elements rather than anticodon. In the reviewed study (Mukai 2017), two inserted Ser at the Leu codons CUC and UUA. Three with a G3:U70 pair and an anticodon engineered to CUA inserted mainly Ala and Ser at an amber codon. [Link](https://doi.org/10.3389/fmicb.2020.596914)
8. Zürcher et al. 2025, Biochemistry. “Genetic Code-Locking Confers Stable Virus Resistance to a Recoded Organism.” In a recoded *E. coli* strain lacking the tRNAs that decode UCG and UCA, endogenous tRNAs given a CGA anticodon reassigned UCG to other amino acids, including glycine by glyT, as confirmed by mass spectrometry. [Link](https://doi.org/10.1021/acs.biochem.5c00075)
9. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Besides screening over 250,000 bacterial and archaeal genomes, the study found two gut phages predicted to read AGG as methionine like the uncultivated Bacilli that may be their hosts, despite lacking tRNA_CCU genes. [Link](https://doi.org/10.7554/elife.71402)
10. Schuntermann et al. 2024, Journal of Biological Chemistry. “The central role of transfer RNAs in mistranslation.” This review reports that tRNA-ProX genes of soil actinomycetes combine proline identity elements with alanine, asparagine, or threonine anticodons and that their expression in *E. coli* causes mistranslation of those codons with proline. [Link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11415595/)
11. Bailly-Bechet et al. 2007, Genome Research. “Causes for the intriguing presence of tRNAs in phages.” Analyzing phage and host genomes with a master equation model, it found phage tRNAs matched codons frequent in phage genes but rare in hosts, compensating compositional differences. [Link](https://doi.org/10.1101/gr.6649807)
12. Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” UAG was inferred as alanine, glutamate (127 genomes), or serine in some phages. A figure also lists 516 sense-codon calls in viral sequences, not examined in detail, none of them UCG as glycine, CUG as proline, or AGA as alanine. [Link](https://doi.org/10.3929/ethz-b-000706553)
13. Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveying gut-microbiome phages, the study found stop codon recoding, linked to suppressor tRNAs, across diverse clades predicted to infect standard-code hosts, concentrated in structural and lysis genes. [Link](https://doi.org/10.1101/2021.08.26.457843)
14. Peters et al. 2022, Nature Communications. “Experimental validation that human microbiome phages use alternative genetic coding.” Proteomics of human fecal samples gave evidence that two crAss-like phages read UAG as glutamine, and data from structural proteins supported reassignment late in infection. [Link](https://doi.org/10.1038/s41467-022-32979-6)
15. Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” In *Escherichia coli* stripped of three codons and their decoding factors, reassigning two serine codons to leucine with viral tRNAs conferred virus resistance by mistranslating viral proteins. [Link](https://doi.org/10.1038/s41586-023-05824-z)
16. Mühlhausen et al. 2018, Current Biology. “Endogenous Stochastic Decoding of the CUG Codon by Competing Ser- and Leu-tRNAs in Ascoidea asiatica.” The yeast *Ascoidea asiatica* read CUG as serine and leucine about equally, and the codon was rare and never occurred at conserved serine or leucine residues. [Link](https://doi.org/10.1016/j.cub.2018.04.085)
17. Belukhina et al. 2025, Philosophical Transactions of the Royal Society B. “Specificity and mechanism of tRNA cleavage by the AriB Toprim nuclease of the PARIS bacterial immune system.” The PARIS defense nuclease AriB, previously shown to target an *Escherichia coli* lysine tRNA but not a phage T5 variant, also cleaved host threonine and asparagine tRNAs. [Link](https://doi.org/10.1098/rstb.2024.0074)

## Related conjectures

- [132. Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine](../../01-genetic-codes/132-an-isoleucine-codon-at-leucine-sites/conjecture.md)
- [66. A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine](../../01-genetic-codes/066-split-agu-agc-codon-pair/conjecture.md)
- [193. A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine](../../01-genetic-codes/193-possible-uga-recoding-in-bacteroidota/conjecture.md)
- [43. A natural glycine tRNA may read four-base codons in an order of gut bacteria](../../01-genetic-codes/043-codon-length-in-gut-bacteria/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some inovirus-like phages may use their own tRNA to read a serine codon as glycine (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/191

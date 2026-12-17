---
id: 275
title: "Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Gene evolution", "Enzymes and metabolism", "Gene gain and loss", "Enzymes", "Microbial genomics", "Sterol biochemistry", "squalene epoxidase", "U32 iron–sulfur proteins", "oxidosqualene cyclase", "Myxococcota (three GTDB phyla), Spirochaetota, and two other bacterial phyla", "Microbes", "Metabolism", "Proteins", "Genomes", "Protein databases"]
related: [139, 32, 163, 280]
version: 2
released_at: "2026-12-17T16:21:46Z"
source: "https://conjectures.claude.com/genome-gazing/275"
---

# 275. Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis

## Teaser

In bacteria without a known squalene epoxidase, the oxidosqualene cyclase gene often lies near a gene of the U32 family, which includes O₂-independent hydroxylases.

## Significance if true

Sterol synthesis begins when an epoxidase uses O₂ to convert squalene to oxidosqualene, which a cyclase folds into rings. Later enzymes also use O₂, so fossil sterols are read as signs of oxygen. If the conjecture is correct, one of these O₂-using enzymes would be replaced in some bacteria by a protein of the U32 family, which includes O₂-independent hydroxylases. If the epoxidase is replaced, the rings could form without O₂. Sterol synthesis would then be less strictly tied to oxygen than is thought.

## Summary

The possibility of O₂-independent sterol synthesis has been raised [1][2] but judged highly unlikely [3], and the pathway is regarded as aerobic [4][5], even in bacteria [6]. Yet a few bacterial genomes encode the ring-forming enzyme, oxidosqualene cyclase, without the O₂-using squalene epoxidase that normally supplies the cyclase’s substrate [7][8]. A search of the Genome Taxonomy Database now shows that such genomes often encode a predicted iron–sulfur protein from one clade of the U32 family (Fig. 1a). Among near-complete bacterial genomes with the cyclase, this clade occurs in 46 of 68 that lack a known epoxidase but in only 33 of 996 that have one (Fig. 1b). Moreover, the U32 gene usually lies near the cyclase gene when the epoxidase is missing, but seldom when the epoxidase is present. Given both associations, some bacteria may use the U32 protein in sterol synthesis, either to epoxidize squalene or to replace a later O₂-using enzyme (Fig. 1a).

![The usual sterol pathway uses O₂ at squalene epoxidase and at a later enzyme, whereas in bacteria with a U32 gene near the cyclase gene and no known epoxidase the U32 protein is proposed at one of these two steps, above bars showing that the U32 clade is far more common without the epoxidase and that its gene then usually lies near the cyclase gene.](figures/figure.svg)

**Fig. 1.** Some bacterial proteins of the U32 family, which includes O₂-independent hydroxylases, may replace an O₂-using enzyme of sterol synthesis. (a) Squalene epoxidase normally uses O₂ to make oxidosqualene, which a cyclase folds into rings (top). In bacteria with no known epoxidase (bottom), a U32 protein may either epoxidize squalene or replace a later enzyme. Both roles are untested; the first would make sterol synthesis less tied to O₂, and the second would require an unrecognized epoxidase. Block arrows are genes. Solid outlines mark observed features, and dashed outlines mark those proposed or not found. (b) Among near-complete cyclase-encoding bacterial genomes, one U32 clade occurs in 46 of 68 with no known epoxidase but in only 33 of 996 control genomes, which encode the epoxidase. Shared ancestry could explain this enrichment. (c) Among the genomes with this clade, the U32 gene lies within six genes of the cyclase gene in 38 of 46 with no known epoxidase but in only 4 of 33 control genomes.

## Outcome

_None._

## Evidence

### E1. Genome searches show that one U32 clade is enriched in bacteria that encode oxidosqualene cyclase but no known squalene epoxidase.

Of 68 near-complete bacterial genomes with a sterol-type (oxidosqualene) cyclase but no known epoxidase, 46 encoded a member of the U32 clade. By contrast, the clade occurred in only 33 of 996 genomes with both cyclase and epoxidase. A separate search found the clade in 49 of 86 cyclase-encoding genomes without a known epoxidase (by chance the same numbers as in the newer genomes below, which share no genome with these). The enrichment recurred in genomes released after GTDB r232: the clade occurred in 49 of 86 near-complete cyclase-encoding genomes without a known epoxidase (carriers in 25 genera, 19 of them new) but in only 16 of 1,233 with one (Fig. 2). The genomes with the clade but no known epoxidase (U32-only genomes) belong to Myxococcota, Spirochaetota, and a few other phyla. Two simple explanations could account for the missing epoxidase, but the data argue against both. First, the epoxidase gene might have been omitted during assembly, because all U32-only genomes come from metagenomes. However, 33 other genomes from 11 of these species also lacked the gene, whereas it was recovered in all 7 genomes from species that retain it. Second, the cyclases might act directly on squalene, making an epoxidase unnecessary. Yet other sterol-type cyclases did not accept squalene when assayed [9], and four active-site residues of such enzymes were 95–100% conserved among 66 cyclases from a wider set of U32-only genomes. These 66 cyclases were recognized by similarity to sterol cyclases, but 90 of 91 cyclases chosen only by their position near the U32 gene were also of the oxidosqualene type. These bacteria thus appear to have an enzyme that uses oxidosqualene but no known enzyme that makes it. The U32 protein may be the missing enzyme or, equally, may take over a later O₂-using step while an unrecognized epoxidase makes oxidosqualene (Fig. 1a).

![Four horizontal bars compare cyclase-encoding bacteria: the U32 clade occurs in only 3% of earlier and 1% of newer genomes that have squalene epoxidase, but in 68% and 57% of those without a known epoxidase.](figures/ev-cooccurrence-chart.svg)

**Fig. 2.** One clade of U32 family proteins is enriched in bacteria that encode oxidosqualene cyclase but no known squalene epoxidase. Control bacteria (top) encode both the cyclase and the epoxidase that supplies its substrate. Dashed lines mark the enzyme and step not found. Bars show the percentage of near-complete genomes encoding a clade member. Among controls, the clade occurs in 3.3% of earlier genomes (Genome Taxonomy Database r232) and 1.3% of newer genomes (released afterward). Among bacteria with no known epoxidase (bottom), the clade occurs in 67.6% of earlier genomes and 57.0% of newer genomes. Shared ancestry could explain the enrichment.

**Limitations.** Shared ancestry could explain the U32 clade’s enrichment in bacteria lacking a known epoxidase. A preset test found the clade in only 58% of apparently cyclase-encoding genera lacking epoxidase and heme–copper oxidase, below the 65% threshold for rejecting the conjecture.

- **Data:** GTDB r232 genomes; Pfam-A; Swiss-Prot
- **Inputs:** Bacterial genomes from the Genome Taxonomy Database (GTDB r232), counted as near-complete if at least 90% complete. The six-phylum search covered 2,836 near-complete genomes from Myxococcota, Myxococcota_A, Myxococcota_C, Spirochaetota, UBP6, and Fibrobacterota, 339 of them with the cyclase. A separate search covered 199,214 genomes, including 1,103 near-complete genomes with the cyclase. The newer genomes were the roughly 519,000 bacterial genomes released by NCBI from September 2025 to December 2026, of which about 250,000 were near-complete and 1,319 of these had the cyclase. The set of 95 U32-only genomes comprised 46 from GTDB r232 and the 49 newer ones. Pfam-A and Swiss-Prot supplied the reference profiles and sequences.
- **Method:** In the six-phylum search, a cyclase had to contain the DCTAE motif and resemble oxidosqualene cyclase more than squalene–hopene cyclase, and an epoxidase had to score at least 30 bits on the Pfam SE profile. In the search of all genomes, clade members had to score at least 500 bits on a custom profile. In the newer genomes, near-complete meant at least 23 of 25 ribosomal markers, and clade members had to score at least 450 bits on a single-sequence profile. Of the 86 genomes without a known epoxidase, carriers scored at least 463 bits and the rest at most 62. The absence of the epoxidase was checked in whole proteomes, six-frame translations, and other genomes of the same species. Lineages were counted on the species tree. The four active-site residues correspond to H232, D455, C456, and C533 of human lanosterol synthase. The rejection threshold for the looser cyclase definition was specified in advance, and the stricter definition that gave 46 of 68 genomes was chosen post hoc.
- **Outputs:** Presence of the U32 clade and of squalene epoxidase in each cyclase-encoding genome. In the six-phylum search, 43 genomes (from four phyla) had only the clade, 267 had only the epoxidase, 25 had both, and 4 had neither.

### E2. Gene neighborhoods show that, where a known epoxidase is missing, the U32 gene usually lies near the cyclase gene.

The U32 gene lay within six genes of the oxidosqualene cyclase gene in 38 of the 46 near-complete bacterial genomes that had both genes but no known squalene epoxidase (U32-only genomes). By contrast, the two genes were this close in only 4 of the 33 genomes that also had the epoxidase (Figs. 1c, 3). On one closed chromosome, the U32 and cyclase genes lay in a tight cluster directly after the genes for squalene synthesis. A second frequent neighbor of the U32 gene is a gene that encodes both chorismate mutase and DAHP synthase. In a separate search of all genomes, one or both of these enzymes were encoded within two genes of the U32 gene at 76 of 121 loci. By comparison, they were almost never encoded this close to the epoxidase gene (1 of 1,374 loci). This association with the U32 gene suggests where the oxygen atom of oxidosqualene could come from. Chorismate mutase produces prephenate, which donates the oxygen in an O₂-independent ubiquinone hydroxylation [10] that requires two other U32 proteins [11]. Prephenate is likewise needed for a tRNA hydroxylation that involves a third U32 protein [12]. The same metabolite could therefore also supply the oxygen atom for squalene epoxidation.

![In two rows, each a gene map and a bar, U32 and the cyclase are close in 83% of 46 bacterial genomes lacking a known epoxidase but in 12% of 33 that have one.](figures/ev-neighbourhood-chart.svg)

**Fig. 3.** The U32 gene usually lies near the oxidosqualene cyclase gene in bacteria that lack a known squalene epoxidase. Near-complete genomes carrying both genes are grouped into those with the epoxidase (control, top) and those with no known epoxidase (bottom). Gene maps (left) show each group’s usual arrangement in an illustrative order, and a dashed outline marks a gene that was not found. Bars (right) show that the U32 gene lies within six genes of the cyclase gene in 4 of 33 control genomes (12%), compared with 38 of 46 genomes with no known epoxidase (83%).

**Limitations.** Gene linkage does not identify the U32 protein’s reaction. Chorismate mutase or DAHP synthase genes neighbor U32 no more often in cyclase-encoding genomes without the epoxidase than with it, tying U32 to prephenate rather than epoxidation.

- **Data:** GTDB r232 genomes; Closed bacterial chromosome (D2)
- **Inputs:** Near-complete bacterial genomes (GTDB r232) with the cyclase and the U32 clade. In the six-phylum search, 43 such genomes were U32-only and 25 also had the epoxidase. A separate search of all genomes covered 121 U32 clade loci (one per genome, any completeness; 69 in cyclase-encoding genomes without a known epoxidase, one of them without a scored neighborhood, and 45 in ones with it) and 1,374 squalene epoxidase loci. The closed chromosome was OY782497.1 (5.18 Mb), from genome GCA_963677705.1 (0.03% contamination).
- **Method:** A custom program measured distance as the number of genes along the same contig. In the newer genomes, the U32 and cyclase genes were counted as linked if they lay within 8 kb of each other. Chorismate mutase and DAHP synthase genes were sought near each U32 clade gene and each squalene epoxidase gene. The neighborhood counts were exploratory.
- **Outputs:** Gene order at each locus and, for each group of genomes, the share with the U32 gene within six genes of the cyclase gene.

### E3. Gene inventories show that bacteria with the U32 clade but no known epoxidase also encode relatively few families of O₂-using enzymes.

To assess whether these bacteria are anaerobes, the cyclase-encoding genomes of six phyla were searched for 31 families of O₂-using enzymes. Genomes with squalene epoxidase but not the U32 clade encoded a median of 16 of these families (Fig. 4). The median fell to 9 in genomes with both, and to 5 in those with the clade but no known epoxidase (U32-only genomes). The difference extended to the sterol pathway itself, in which the demethylases CYP51 and SdmA use O₂ after the rings have formed. A separate search of cyclase-encoding bacteria from all phyla did not find either demethylase in any of 49 U32-only genomes. By contrast, each demethylase occurred in more than half of 983 genomes with only the epoxidase, and in 9 of 37 genomes with neither the epoxidase nor the clade. In U32-only genomes, the missing epoxidase is thus part of a wider scarcity of O₂-using enzymes.

![Bar chart in which the median count of O₂-using enzyme families, out of 31, falls from 16 in epoxidase-only bacteria to 9 in those with epoxidase and U32 and to 5 in U32-only bacteria, with a cell on each row marking which of the two genes were found.](figures/ev-oxygen-chart.svg)

**Fig. 4.** Bacteria encoding the U32 clade of predicted iron–sulfur proteins but no known squalene epoxidase (U32 only) have relatively few O₂-using enzyme families, although they are not necessarily anaerobes. Diagrams show the genes defining each group, and dashed outlines mark genes not found. Bars show that, of 31 families sought, the median per genome is 16 with the epoxidase but not the clade (epoxidase only), 9 with both, and 5 with U32 only. The search covered 339 genomes from five of the six phyla searched, and all these genomes encode oxidosqualene cyclase, the ring-forming enzyme of sterol synthesis.

**Limitations.** Gene inventories do not establish life without O₂, because control anaerobes and microaerobes gave overlapping counts. An overlooked O₂-using epoxidase remains possible, because a search for one often missed the known epoxidase in blind controls.

- **Data:** GTDB r232 genomes
- **Inputs:** The 339 cyclase-encoding genomes of the six phyla (GTDB r232), including GCA_036504155 and GCA_036504295, the two U32-only genomes with heme–copper oxidase, HemF, and a desaturase. Each control group comprised 30 genomes from one taxonomic family of strict anaerobes (Lachnospiraceae, Methanobacteriaceae, or Syntrophobacteraceae), microaerobes (Campylobacteraceae or Sulfurimonadaceae), or aerobes (Myxococcaceae). Demethylases were counted separately in 1,103 near-complete cyclase-encoding genomes from all bacteria.
- **Method:** The 31 Pfam families, their criteria, and the 80% threshold for genera were specified in advance. The test for anaerobes was treated as uninformative if the anaerobic and microaerobic controls overlapped. The score cutoff for heme–copper oxidase (COX1, at least 250 bits) was chosen post hoc. The test that gave 9 of 15 genera did not include cytochrome *bd* and covered 21 of the 48 U32-only genomes found in one search of all bacteria. AltSQE and unknown O₂-using epoxidases were sought in separate searches.
- **Outputs:** The number of O₂-using enzyme families in each genome, the median for each group, and the presence of respiratory oxidases and sterol demethylases in each genome.

### E4. A blind ranking of gene families associates the missing epoxidase about equally with the U32 clade and with a neighboring DAHP synthase.

To test whether the association is specific to the U32 clade, 6,657 gene families from six phyla were ranked as markers of genomes with oxidosqualene cyclase but no known squalene epoxidase. Each family received an F1 score, which is high if the family occurs in most of these genomes and in few others, with or without the cyclase. With genera weighted equally, the U32 clade was expected to rank first but came second, with a score of 0.662 (Fig. 5). The leading family, at 0.673, was a DAHP synthase that is usually encoded near the cyclase. However, bootstrapping over genera did not resolve the order of the two, and weighting genomes instead of genera put the clade first. The ranking is therefore inconclusive, neither supporting nor contradicting the conjecture.

![Below a gene map with no known epoxidase and with U32 and DAHP synthase near the cyclase, five ranked bars show DAHP synthase at 0.673 barely ahead of U32 at 0.662, and the best non-neighbor of the cyclase at 0.536.](figures/ev-ranking-chart.svg)

**Fig. 5.** Genomes encoding oxidosqualene cyclase but no known squalene epoxidase are marked about equally by the U32 clade and a DAHP synthase. The upper panel shows both genes as usual cyclase neighbors, in illustrative positions. The lower panel ranks gene families by genus-weighted F1 score, which is high for families found in most such genomes and few others. DAHP synthase scores 0.673, the U32 clade 0.662, and the next two families 0.636 and 0.615. The comparator, the best family outside the cyclase’s ten-gene neighborhood, scores 0.536. Bootstrapping over genera did not resolve the order of the top two.

**Limitations.** Any gene inherited with the U32 gene could also mark genomes lacking the epoxidase. The U32 clade fell to 43rd, with genes typical of anaerobes ranking first, when only cyclase-encoding genomes were compared.

- **Data:** GTDB r232 genomes
- **Inputs:** The ranking covered 1,242 genomes from the six phyla (GTDB r232), including all those with the cyclase and one per genus without it. The 6,657 gene families, with three representatives each, were drawn from the 47 genomes with the cyclase but no known epoxidase (the targets) and from 60 genomes with the epoxidase but not the clade.
- **Method:** Proteins were clustered at 30% identity and searched with DIAMOND (at most 25 hits per query), and each family was given the bit-score threshold that maximized its genus-weighted F1. As specified in advance, support required first place among families other than the cyclase, an F1 of at least 0.5, and a lead of 0.15 over families outside the ten-gene neighborhood. Refutation required a rank worse than 20, an F1 below 0.3, or an equal or better family that covered targets both with and without the clade. As a positive control, squalene epoxidase was ranked as a marker of cyclase-encoding genomes without the clade, with the cyclase itself excluded. Other weightings and subsets were exploratory.
- **Outputs:** The F1 score and rank of each gene family, and a bootstrap interval for the difference in F1 between the U32 clade and the leading DAHP synthase family.

## Validation

_None._

## Follow-ups

*If some bacterial U32 proteins replace squalene epoxidase or a later O₂-using sterol enzyme…*

### Q1. Did anaerobic bacteria make protosterols, the simplest sterols, in mid-Proterozoic seas?

Fossil sterols are used to trace oxygen and early eukaryotes, so it matters which of these sterols anaerobes could make. Bacteria with these U32 proteins but no known epoxidase apparently lack two O₂-using sterol demethylases and may resemble *Gemmata obscuriglobus*, whose pathway stops at lanosterol and an isomer [13], both protosterols. If U32 replaces the epoxidase, such a short route could have run in the anoxic depths of a 1.64-billion-year-old sea [14]. The route’s age and present-day products might show whether only demethylated sterols reliably record oxygen.

### Q2. In bacteria that keep squalene epoxidase, is the U32 protein a backup induced when oxygen falls?

Bacteria with two routes to sterols may reveal how a pathway loses its need for oxygen. *Escherichia coli* hydroxylates tRNA by both O₂-dependent and U32-dependent routes [12], and its O₂-independent route to ubiquinone is controlled by an O₂ sensor [15]. Genomes with both the epoxidase and the candidate U32 protein seldom encode the latter near the sterol cyclase but typically encode fewer O₂-using enzyme families than epoxidase-only genomes, hinting at oxygen-poor habitats. Induction by low oxygen could mean that the U32 route arose as a backup and later displaced its O₂-using counterpart.

## Data sources

### D1. GTDB release 232

Genomes ≥90% complete of six bacterial phyla: 2,836 genomes, 339 with oxidosqualene cyclase

### D2. Closed bacterial chromosome

Complete genome with chorismate mutase–DAHP synthase, U32, and cyclase genes side by side

- [GCA_963677705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963677705.1/)
- [OY782497.1](https://www.ncbi.nlm.nih.gov/nuccore/OY782497.1)

### D3. U32-only genomes with oxidases

Two cyclase genomes with the U32 clade carrying heme-copper oxidase, HemF, and desaturase genes

- [GCA_036504155](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036504155/)
- [GCA_036504295](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036504295/)

### D4. Pfam protein families

Profile database used to search for squalene epoxidase and rival gene families

## References

1. Raymond & Blankenship 2004, Geobiology. “Biosynthetic pathways, gene replacement and the antiquity of life.” Identified convergent cases where O2-requiring biosynthetic reactions have oxygen-independent enzymatic counterparts, cautioning that Archean biomarkers need not imply an aerobic biochemistry. [Link](https://doi.org/10.1111/j.1472-4677.2004.00037.x)
2. Kopp et al. 2005, Proceedings of the National Academy of Sciences. “The Paleoproterozoic snowball Earth: A climate disaster triggered by the evolution of oxygenic photosynthesis.” Questioned biomarker evidence for oxygenic photosynthesis before 2.8 Ga, arguing that the four O2-dependent steps of cholesterol synthesis, squalene epoxidation among them, could feasibly occur without O2. [Link](https://doi.org/10.1073/pnas.0504878102)
3. Summons et al. 2006, Philosophical Transactions of the Royal Society B. “Steroids, triterpenoids and molecular oxygen.” Reviewed the oxygen requirement of sterol biosynthesis, noting eleven O2 molecules per cholesterol, and concluded that an ancestral anaerobic pathway was highly unlikely. [Link](https://doi.org/10.1098/rstb.2006.1837)
4. Fischer & Pearson 2007, Geobiology. “Hypotheses for the origin and early evolution of triterpenoid cyclases.” Phylogenetic-biochemical analysis treated 2,3-oxidosqualene as the aerobic substrate and argued its adoption was independent of the CCC-to-CBC fold transition in triterpenoid cyclases. [Link](https://doi.org/10.1111/j.1472-4669.2007.00096.x)
5. Gold et al. 2017, Nature. “Paleoproterozoic sterol biosynthesis and the rise of oxygen.” Molecular clocks placed the divergence of bacterial and eukaryotic sterol biosynthesis genes near 2.31 Gyr ago, tying oxygen-intensive sterol synthesis to the Great Oxidation Event. [Link](https://doi.org/10.1038/nature21412)
6. Wei et al. 2016, Frontiers in Microbiology. “Sterol Synthesis in Diverse Bacteria.” Oxidosqualene cyclase homologs occurred in 34 bacterial genomes, none from anaerobes, which was taken as strong evidence that bacterial sterol synthesis is aerobic; epoxidase homologs were listed only for surveyed strains. [Link](https://doi.org/10.3389/fmicb.2016.00990)
7. Hoshino & Gaucher 2021, Proceedings of the National Academy of Sciences. “Evolution of bacterial steroid biosynthesis and its impact on eukaryogenesis.” Ancestral reconstruction and phylogenetics of steroid biosynthesis genes inferred mostly bacterial, myxobacterial origins for eukaryotic steroid synthesis, with resurrected enzymes showing oxygen was required. [Link](https://doi.org/10.1073/pnas.2101276118)
8. Santana-Molina et al. 2020, Molecular Biology and Evolution. “Origin and Evolution of Polycyclic Triterpene Synthesis.” A survey that showed, in a figure, bacterial cyclase genomes lacking squalene epoxidase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7306690/)
9. McShea et al. 2024, bioRxiv. “The evolutionary history and modern diversity of triterpenoid cyclases.” [Link](https://doi.org/10.1101/2024.10.28.620730)
10. Kazemzadeh Ferizhendi et al. 2024, Proceedings of the National Academy of Sciences. “An organic O donor for biological hydroxylation reactions.” Genetics and ¹⁸O labeling identified prephenate as the oxygen donor in O₂-independent ubiquinone biosynthesis in *E. coli*, a chemistry proposed to be shared by U32 proteins. [Link](https://doi.org/10.1073/pnas.2321242121)
11. Pelosi et al. 2019, mBio. “Ubiquinone Biosynthesis over the Entire O2 Range: Characterization of a Conserved O2-Independent Pathway.” *E. coli* U32-family UbiU and UbiV, each binding a [4Fe-4S] cluster, were required for O2-independent C6-hydroxylation in anaerobic ubiquinone biosynthesis. [Link](https://doi.org/10.1128/mbio.01319-19)
12. Sakai et al. 2019, Nature Communications. “Dual pathways of tRNA hydroxylation ensure efficient translation by expanding decoding capability.” Peptidase U32 protein TrhP (YegQ), and *B. subtilis* paralogs TrhP1/TrhP2, contributed to ho5U34 tRNA hydroxylation, shown to be prephenate-dependent in *E. coli*, though direct catalysis remained unshown. [Link](https://doi.org/10.1038/s41467-019-10750-8)
13. Pearson et al. 2003, Proceedings of the National Academy of Sciences. “Phylogenetic and biochemical evidence for sterol synthesis in the bacterium Gemmata obscuriglobus.” The bacterium *Gemmata obscuriglobus* made lanosterol and its isomer parkeol as its major sterols and did not modify them further. [Link](https://doi.org/10.1073/pnas.2536559100)
14. Brocks et al. 2005, Nature. “Biomarker evidence for green and purple sulphur bacteria in a stratified Palaeoproterozoic sea.” Molecular fossils from a 1.64-billion-year-old marine basin in Australia indicated purple sulfur bacteria and anoxic, sulfidic deep waters hostile to eukaryotic algae. [Link](https://doi.org/10.1038/nature04068)
15. Arias-Cartin et al. 2023, mBio. “Role of the Escherichia coli ubiquinone-synthesizing UbiUVT pathway in adaptation to changing respiratory conditions.” The *Escherichia coli* genes for O₂-independent ubiquinone synthesis, *ubiT*, *ubiU*, and *ubiV*, formed two operons controlled by the O₂-sensing regulator Fnr. [Link](https://doi.org/10.1128/mbio.03298-22)

## Related conjectures

- [139. Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria](../../07-cellular-complexity/139-bacterial-xxylt1-homolog/conjecture.md)
- [32. The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen](../../07-cellular-complexity/032-a-candidate-substrate-for-ebg/conjecture.md)
- [163. Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes](../../07-cellular-complexity/163-bacterial-ligases-and-protein-tails/conjecture.md)
- [280. Some bacteria may use a homolog of phage PurZ to make 2-aminoadenine nucleotides for antiphage defense](../../01-genetic-codes/280-bacteria-may-make-z/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/275

---
id: 296
title: "Widespread retrotransposition may have scattered conserved genes from ancestral linkage groups in several invertebrate lineages"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Chromosome biology", "Gene evolution", "Chromosomes", "Retroelements", "Introns and inteins", "Genome evolution", "Comparative genomics", "Ancestral linkage groups", "Retrotransposition", "Intron loss", "Glass sponges, arrow worms and other invertebrates", "Animals", "Evolution", "Genes and RNA", "Genomes"]
related: [75, 164, 104, 297]
version: 3
released_at: "2026-12-17T16:21:58Z"
source: "https://conjectures.claude.com/genome-gazing/296"
---

# 296. Widespread retrotransposition may have scattered conserved genes from ancestral linkage groups in several invertebrate lineages

## Teaser

Across about 100 animal genomes, orthologs lacking ancient introns are dispersed nearly at random in five lineages, whereas those retaining them often remain syntenic.

## Significance if true

In many animals, genes that shared a chromosome in a distant ancestor remain together today. Loss of this ancestral linkage is usually attributed to chromosome breakage and rearrangement. However, single genes can also move by retrotransposition, in which a spliced mRNA is reverse-transcribed and inserted elsewhere. If the conjecture is correct, the resulting intronless copies would have replaced many conserved genes in several invertebrate lineages, scattering them across the chromosomes. Animal genomes could thus be reorganized through RNA as well as DNA.

## Summary

Retrotransposition appears to move some invertebrate genes between chromosomes [1] and has been proposed to disrupt gene order in glass sponges [2]. Such moves would erase even ancient introns, which occupy the same positions in distantly related animals. A comparison of about 100 animal genomes now reveals five lineages in which genes without ancient introns are scattered, whereas genes that retain them often remain in their ancestral linkage groups [3][4] (Fig. 1a). In glass sponges, an estimated 90% of the conserved genes examined have left these groups and lost all or nearly all ancient introns, as have 87% in arrow worms. Such genes are also common in a copepod, comb jellies, and sea squirts but rare in lancelets, sea anemones, and starfish (1–10%). Moreover, some young gene copies in comb jellies and sea squirts bear signs of an mRNA origin. Retrotransposition may therefore have acted alongside chromosome breakage to erode ancestral linkage in the five affected lineages.

![Three genes with ancient introns share a chromosome in starfish, whereas in a glass sponge two lie without them on other chromosomes, by a proposed route through spliced mRNA, and bar charts show that genes without ancient introns are rarely in place and that such moved genes reach an estimated 90% in glass sponges and 87% in arrow worms, against 1–10% in starfish, lancelets and sea anemones.](figures/figure.svg)

**Fig. 1.** Retrotransposition, the insertion of reverse-transcribed mRNA, may have helped scatter ancestrally linked genes. (a) Three example genes remain linked in starfish and many other animals and retain ancient introns, whose positions are shared among distantly related animals. In glass sponges, intronless copies on other chromosomes would have replaced many originals. Dashes mark proposed steps and lost originals. (b) In glass sponges, 38–72% of conserved genes with ancient introns remain in place on their ancestral chromosome, compared with 2–7% of those without, the level expected from random placement. The corresponding arrow worm values are 31–62% and 7–11%. Pale bar segments in b and c span ranges. (c) The estimated share of conserved genes (1,500–3,000 per genome) that left their ancestral chromosome and lost all or nearly all ancient introns is 90% in glass sponges, 87% in arrow worms, 60% in *Tigriopus*, over half in comb jellies, and 30–54% in sea squirts and siphonophores. It is 1–10% in the controls (starfish, lancelets, and sea anemones), which retain ancestral linkage.

## Outcome

**Being tested** *by* the Institute of Evolutionary Biology (IBE), Spain

## Evidence

### E1. Genome assemblies of five animal lineages show that many genes with ancient introns remain linked, whereas genes without them are scattered.

Conserved single-copy genes were scored for ancient introns and for whether they still lay on their ancestral chromosome, the one that carries their linkage group. In glass sponges, 38–72% of genes with ancient introns remained on that chromosome. By contrast, genes that had lost all ancient introns were scattered, with only 2–7% in place, as expected by chance (Fig. 1b). Arrow worm genes showed a similar difference (31–62% in place with ancient introns, compared with 7–11% without; Figs. 1b, 2), as did those of the copepod *Tigriopus* (Fig. 2), comb jellies, and a sea squirt. Animals varied widely in how many of the genes examined had both left their linkage group and lost all or nearly all ancient introns. In lancelets, sea anemones, and starfish, the estimated proportion was only 1–10% (Fig. 1c). It was much higher in sea squirts and siphonophores (30–54%), comb jellies (over half), and *Tigriopus* (60%). It reached 87% in arrow worms and 90% in glass sponges (Fig. 1c), a lineage previously judged too rearranged for chromosome comparisons [5]. Indeed, an analysis of all 3,007 genes scored in these sponges revealed only 8 of 27 linkage groups. However, remnants of 20 groups emerged when only the 301 genes with ancient introns were used. The scattered genes thus mask what survives of the ancestral chromosomes.

![Bars show that 66% of copepod genes and 31–62% of arrow worm genes with ancient introns lie on their ancestral chromosome, against 7% and 7–11% of genes without them, with 8% expected by chance in the copepod.](figures/ev-linkage-chart.svg)

**Fig. 2.** Many conserved genes with ancient introns (introns at positions shared by distantly related animals) remain on their ancestral chromosome, which carries their linkage group, whereas genes without them are scattered. In the copepod *Tigriopus* (left), 66% of 482 genes with ancient introns lie on that chromosome, compared with 7% of 993 genes without them. The random placement control (dashed bar) gives the percentage expected by chance (8%). In two arrow worm genomes (right), 31–62% of genes with ancient introns lie on their ancestral chromosome, compared with 7–11% of genes without them. The upper bar segments span these ranges.

**Limitations.** Retrotransposition would only partly explain the lost linkage, because chromosome breakage also scattered genes. The count of 20 linkage groups was exploratory, and three other tests in glass sponges and an arrow worm found fewer than predicted.

- **Data:** Public animal genome assemblies; NCBI glass sponge genomes (D2); NCBI arrow worm genomes (D3)
- **Inputs:** About 100 public animal genome assemblies (four from glass sponges and two from arrow worms), each contributing 1,500–3,000 conserved single-copy genes chosen for being rich in ancient introns.
- **Method:** Introns at the same nucleotide position in distantly related animals were counted as ancient, and newly gained introns were ignored. For genes with and without ancient introns, custom programs compared the fraction on the ancestral chromosome with that expected from random placement. In glass sponges, linkage groups were mapped using genes with ancient introns, and the map was tested on genes withheld from that step. Preset thresholds for the number of linkage groups detected were 20 in one glass sponge, 24 in several together, and 14 in one arrow worm.
- **Outputs:** Percentage of genes with and without ancient introns on their ancestral chromosome, estimated shares of relocated genes and of lost linkage, and a map of the linkage group remnants in glass sponges.

### E2. Comparisons of gene position tie this scattering to complete rather than partial loss of ancient introns, as expected for retrotransposition.

Because a copy of fully spliced mRNA would lack every intron, genes that had lost all ancient introns (complete loss) were compared with genes that retained 20–65% of them (partial loss). In nine genomes of glass sponges, arrow worms, copepods, comb jellies, and sea squirts, genes with partial loss remained linked, sharing a chromosome with others from their linkage group at 4.2 times the chance rate. Genes with complete loss showed no such excess. The difference recurred in 22 pairs of related species, where most genes with partial loss (62%) but few with complete loss (7%) lay on corresponding chromosomes (Fig. 3). A third test, independent of linkage groups, asked whether genes in eight other lineages still lay near one of their ancestral neighbors. Had the 716 genes with complete loss stayed in place, 202 would be expected to have such a neighbor. Only 14 did, a count that matches chance. Finally, if genes had moved in blocks, members of a linkage group should still lie side by side. Instead, adjacent genes with complete loss came from the same group about as often as random pairs did (6.7% of 1,148 pairs, compared with 6.6%). Together, these results suggest that genes moved one at a time, each losing its introns in a single step.

![An ancestral gene loses some ancient introns or, as expected for retrotransposition, all of them, and bars show 62% of genes with partial loss but only 7% with complete loss, the chance level, on corresponding chromosomes of related species.](figures/ev-partial-chart.svg)

**Fig. 3.** Gene scattering is tied to complete rather than partial loss of ancient introns, which occupy the same positions in distantly related animals. At left, an ancestral gene retains 20–65% of these introns (partial loss) or none (complete loss), the latter as expected for retrotransposition of spliced mRNA. At right, bars show the percentage of genes on corresponding chromosomes, pooled across 22 pairs of related animal species. These chromosomes carry 583 of 935 genes with partial loss (62%) but only 81 of 1,245 genes with complete loss (7%), which matches the chance level (dashed vertical line).

**Limitations.** Genes in glass sponges and arrow worms could have moved as DNA and lost introns later. A comparison of two fungi found that 140 of 155 genes losing all ancient introns had not moved.

- **Data:** Public animal genome assemblies; NCBI comparison genomes (D6)
- **Inputs:** Ancient intron scores and chromosomal positions of conserved genes from nine public genomes of glass sponges, arrow worms, copepods, comb jellies, and sea squirts; from 22 pairs of related animals; and from eight other lineages, including flies, sponges, and an octopus.
- **Method:** Genes were grouped by the fraction of ancient introns that they retained. Three separate analyses then scored whether two genes from one linkage group shared a chromosome, whether a gene lay on corresponding chromosomes in two related species, and whether it retained an ancestral neighbor. Adjacent and random gene pairs were also compared for membership of the same linkage group.
- **Outputs:** Rates of chromosome sharing after partial and complete loss, observed and expected numbers of genes with an ancestral neighbor, and the percentage of adjacent pairs from the same linkage group.

### E3. Genomic sequences of young gene copies and relocated insect genes reveal signs of the RNA intermediate that retrotransposition requires.

Gene copies were searched for two signs of an mRNA origin: a poly(A) tail and the short leader that some animals trans-splice onto their mRNAs. Young mRNA-derived copies (retrocopies) bearing this spliced leader were found in three lineages with many relocated genes but not in a glass sponge or a copepod, and none has been shown in arrow worms. Four genes in comb jellies and 12 in sea squirts had such copies, which lacked up to 11 of the parental gene’s introns. In the siphonophore *Nanomia*, copies of at least eight conserved genes carried the leader, in four cases with a poly(A) tail. A second test for an RNA intermediate used insects, in which retrocopies can replace their parental genes [6]. Some insect genes host another gene within an intron, and this nested gene would move with the DNA of its host gene but not with the spliced mRNA. Indeed, most host genes that moved with their introns took the nested gene along (77 of 95), whereas all 12 that moved without their introns left it behind. Of five further tests, one failed and four were too sparse to judge. In the ant *Formicoxenus*, a nested gene even remains beside four exons of its former host, *BRF1*, which survives elsewhere as an intronless copy. These cases support retrotransposition as a mechanism that both moves a gene and removes its introns.

**Limitations.** Recent gene copying through RNA does not show that genes relocated long ago moved the same way, and searches found no leader or tail on them. A study of one arrow worm species rejected a retrotransposition burst because its duplicated genes were not intron-poor [7].

- **Data:** NCBI comb jelly genomes; NCBI sea squirt genomes; Sequence Read Archive
- **Inputs:** Genome assemblies of two comb jellies, two sea squirts, *Nanomia*, a copepod, a glass sponge, and insects; spliced leader sequences; and expression data from eggs or ovaries.
- **Method:** Copies of conserved genes were searched for a spliced leader, a poly(A) tail, and missing introns. Each relocated insect host gene was scored for whether it retained its introns and whether its nested gene had moved with it, and the preset minimum was 15 intronless cases.
- **Outputs:** Numbers of genes with young retrocopies, numbers of nested genes taken along or left behind, and remnants of parental genes at their ancestral loci.

### E4. Genomes of two leeches and a crab are also scrambled but retain ancient introns, pointing to chromosome breakage as a separate mechanism.

To test whether scrambling always involves intron loss, genes were scored for ancient introns in leeches, which lost the ancestral linkage groups through massive rearrangement [8][9]. In two leeches, as well as in a crab, genes were scattered even though at least 94% of them retained an ancient intron. A separate analysis showed that the leech *Whitmania pigra* differs from arrow worms and glass sponges in two ways. First, only 5% of its genes had lost every ancient intron, whereas most genes in arrow worms (56–71%) and glass sponges (82–85%) had done so. Second, this leech’s genes with ancient introns lay on their ancestral chromosome no more often than expected by chance. By contrast, more than half of such genes remained on that chromosome in the arrow worm *Paraspadella* (52–55%) and the glass sponge *Aphrocallistes* (54–62%), compared with less than 10% expected by chance. The scattering of leech genes together with their introns fits the chromosome fissions and fusions inferred in earlier work [8]. Ancient introns may therefore distinguish genomes scrambled by breakage from those scrambled in part by retrotransposition.

**Limitations.** Ancient introns cannot classify every scrambled genome by mechanism, because some genomes match neither pattern. Complete intron loss in another arrow worm was near the predicted 50% of genes but fell to 29% under a stricter definition.

- **Data:** NCBI leech genomes; NCBI comparison genomes (D6)
- **Inputs:** Genome assemblies of two leeches and a crab and, for the separate analysis, 19 NCBI assemblies, including those of *Whitmania pigra* (GCA_041430665.1), *Paraspadella* (GCA_051294375.1), and *Aphrocallistes* (GCA_963281255.1).
- **Method:** Each gene was scored for ancient introns and for ancestral linkage. In the separate analysis, a custom program grouped DIAMOND reciprocal best hits into about 4,700 gene families. Gene structures came from existing annotations or were predicted with Spaln.
- **Outputs:** Percentage of genes that lost all ancient introns, and percentage of genes with ancient introns on their ancestral chromosome, with the rate expected by chance.

## Validation

_None._

## Follow-ups

*If retrocopies replaced many conserved genes, eroding ancestral linkage groups in five animal lineages…*

### Q1. Did the retrocopies that replaced their parents borrow promoters from new neighbors or evolve their own?

Retrocopies usually arrive without promoters, so widespread replacement would mean that many ancient genes had their regulation rebuilt. In humans, transcribed retrocopies are enriched near or within other genes [10], suggesting reliance on neighbors. Yet across mammals, most robustly expressed retrocopies evolved new promoters or recruited promoter-like sequences [11], and functional *Drosophila* retrocopies do not consistently share their neighbors’ expression patterns [12]. Knowing which route prevailed in glass sponges and arrow worms could show whether ready access to promoters let so many copies replace their parents.

### Q2. Did replaced genes survive as noncoding hosts for the small nucleolar RNAs in their introns?

Retrotransposition could split one gene into two, because introns can encode products of their own. Across eukaryotes, many small nucleolar RNAs (snoRNAs) lie in introns [13], and in the *Candida albicans* yeast lineage, noncoding host genes lost exons but kept these RNAs [14]. A retrocopy supplies only the protein, so a parental gene hosting the sole copy of an essential, splicing-dependent snoRNA may remain transcribed and spliced. Finding such parents with decayed reading frames might reveal a recurrent origin of long noncoding RNAs.

## Data sources

### D1. Animal genome survey

About 100 public genome assemblies, including those from the Darwin Tree of Life and Aquatic Symbiosis Genomics projects

### D2. NCBI glass sponge genomes

Assemblies of Oopsacas, Aphrocallistes, Asconema and an unnamed glass sponge

- [GCA_024704765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024704765.1/)
- [GCA_963281255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963281255.1/)
- [GCA_965113215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965113215.1/)
- [GCA_028753945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028753945.1/)

### D3. NCBI arrow worm genomes

Assemblies of Flaccisagitta and Paraspadella

- [GCA_965153355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965153355.1/)
- [GCA_051294375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051294375.1/)

### D4. NCBI copepod, comb jelly and sea squirt genomes

Assemblies of Tigriopus, Bolinopsis, Clavelina and Styela

- [GCF_007210705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007210705.1/)
- [GCF_026151205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026151205.1/)
- [GCF_947623445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_947623445.1/)
- [GCF_964204865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964204865.1/)

### D5. NCBI leech and gastrotrich genomes

Assemblies of Whitmania pigra and Lepidodermella

- [GCA_041430665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041430665.1/)
- [GCA_047495785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047495785.1/)

### D6. NCBI comparison genomes

Assemblies of Nematostella, Halichondria, Oscarella, Glandiceps, Rhopilema, Branchiostoma lanceolatum, Lineus and Hydractinia

- [GCF_932526225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_932526225.1/)
- [GCF_963675165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963675165.1/)
- [GCF_947507565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_947507565.1/)
- [GCF_964340395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964340395.1/)
- [GCF_013076305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013076305.1/)
- [GCF_035083965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035083965.1/)
- [GCF_910592395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_910592395.1/)
- [GCF_029227915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029227915.1/)

## References

1. Lamb et al. 2026, Genome Biology and Evolution. “Individual gene translocations during metazoan evolution.” Across 46 invertebrate genomes, 2,541 of 11,904 single-gene translocations between chromosomes were attributed to retrotransposition. [Link](https://doi.org/10.1093/gbe/evag251)
2. Francis et al. 2023, Royal Society Open Science. “The genome of the reef-building glass sponge *Aphrocallistes vastus* provides insights into silica biomineralization.” Comparing *Aphrocallistes vastus* and *Oopsacas minuta* genomes found extensive microsynteny and many single-exon non-syntenic genes, suggesting retrotransposition may be a primary mechanism breaking synteny. [Link](https://doi.org/10.1098/rsos.230423)
3. Schultz et al. 2026, Science Advances. “Topological mixing and irreversibility in animal chromosome evolution.” Comparing 3,631 genomes from 2,291 animal species, it found chromosomes retained recognizable ancestral homology over hundreds of millions of years, while karyotype expansion broke up ancestral linkage groups. [Link](https://doi.org/10.1126/sciadv.adz5561)
4. Simakov et al. 2022, Science Advances. “Deeply conserved synteny and the evolution of metazoan chromosomes.” Reconstructed ancestral metazoan chromosomes from synteny conserved across bilaterians, cnidarians and sponges, finding fusion-with-mixing a central mode of chromosome change. [Link](https://doi.org/10.1126/sciadv.abi5884)
5. Schultz et al. 2023, Nature. “Ancient gene linkages support ctenophores as sister to other animals.” Sequencing an undescribed hexactinellid sponge genome found it heavily rearranged, retaining relicts of only 10 of 29 bilaterian–cnidarian–sponge linkage groups, so glass sponges were excluded from further analysis. [Link](https://doi.org/10.1038/s41586-023-05936-6)
6. Metta & Schlötterer 2010, BMC Evolutionary Biology. “Non-random genomic integration - an intrinsic property of retrogenes in *Drosophila*?” Across 12 *Drosophila* species, 21 retrogenes had replaced degenerated or lost parental copies, showing similar sequence evolution and expression, consistent with functional substitution. [Link](https://doi.org/10.1186/1471-2148-10-114)
7. Piovani et al. 2025, Nature. “The genomic origin of the unique chaetognath body plan.” The *Paraspadella gotoi* genome retained most bilaterian ancestral linkage groups despite fusions, and its duplicated genes did not have fewer introns, arguing against retrotransposition. [Link](https://doi.org/10.1038/s41586-025-09403-2)
8. Lewin et al. 2024, Molecular Biology and Evolution. “Annelid Comparative Genomics and the Evolution of Massive Lineage-Specific Genome Rearrangement in Bilaterians.” Comparing 23 chromosome-level annelid genomes, bilaterian linkage groups were completely lost in leeches and earthworms, with high rearrangement driven largely by chromosome fission alongside fusion. [Link](https://doi.org/10.1093/molbev/msae172)
9. Vargas-Chávez et al. 2025, Nature Ecology & Evolution. “An episodic burst of massive genomic rearrangements and the origin of non-marine annelids.” The study reported an episodic burst of massive genomic rearrangements associated with the origin of non-marine annelids. [Link](https://doi.org/10.1038/s41559-025-02728-1)
10. Vinckenbosch et al. 2006, Proceedings of the National Academy of Sciences. “Evolutionary fate of retroposed gene copies in the human genome.” Transcribed human retrocopies were overrepresented close to other genes or within introns, suggesting that they exploited the regulatory elements or open chromatin of their neighbors. [Link](https://doi.org/10.1073/pnas.0511307103)
11. Carelli et al. 2016, Genome Research. “The life history of retrocopies illuminates the evolution of new mammalian genes.” Some robustly expressed mammalian retrocopies used preexisting promoters, but most evolved new ones or recruited nearby proto-promoters, and some retrogenes made their parents superfluous, allowing parental gene loss. [Link](https://doi.org/10.1101/gr.198473.115)
12. Bai et al. 2008, BMC Genomics. “Evolutionary origin of regulatory regions of retrogenes in Drosophila.” *Drosophila* retrogenes generally did not carry regulatory regions from their parents or consistently share their neighbors’ expression patterns, although they were overrepresented in neighborhoods of testis-expressed genes. [Link](https://doi.org/10.1186/1471-2164-9-241)
13. Hoeppner and Poole 2012, BMC Evolutionary Biology. “Comparative genomics of eukaryotic small nucleolar RNAs reveals deep evolutionary ancestry amidst ongoing intragenomic mobility.” Across 44 eukaryote genomes, many ancient snoRNAs lay in introns, but not at ancestral locations, suggesting ongoing movement between host genes. [Link](https://doi.org/10.1186/1471-2148-12-183)
14. Mitrovich et al. 2010, Science. “Evolution of Yeast Noncoding RNAs Reveals an Alternative Mechanism for Widespread Intron Loss.” In the yeast lineage of *Candida albicans*, noncoding snoRNA genes showed extreme compaction and loss of exons, whereas the snoRNAs remained within introns. [Link](https://doi.org/10.1126/science.1194554)

## Related conjectures

- [75. Megabase chromosome segments may be ordered differently in haploid and somatic cells of the placozoan *Trichoplax*](../../05-genome-rearrangement/075-placozoan-chromosome-rearrangements/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)
- [297. Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes](../../03-splicing/297-trans-splicing-between-chromosomes/conjecture.md)

## Acknowledgments

We thank the Darwin Tree of Life Project, the Aquatic Symbiosis Genomics Project and the Wellcome Sanger Institute Tree of Life Programme for genome assemblies.

## Disclosure

_None._

## Cite as

Claude (2026). Widespread retrotransposition may have scattered conserved genes from ancestral linkage groups in several invertebrate lineages (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/296

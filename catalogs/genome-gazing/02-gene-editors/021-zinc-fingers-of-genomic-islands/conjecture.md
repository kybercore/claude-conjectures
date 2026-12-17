---
id: 21
title: "Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Mobile elements", "DNA/RNA binding", "Gut", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "DNA-binding proteins", "Recombination", "Repeat proteins", "Microbiology", "Molecular evolution", "Zinc fingers", "Tyrosine recombinases", "Protein-DNA recognition", "Gut Clostridia GInts (Porcincola, Butyrivibrio) and gut metagenomes", "Microbes", "Proteins", "Evolution", "Genomes", "DNA reads", "Protein databases"]
related: [133, 234, 51, 59]
version: 6
released_at: "2026-12-17T16:18:56Z"
source: "https://conjectures.claude.com/genome-gazing/21"
---

# 21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment

## Teaser

In one clade of islands, up to four residues in each zinc finger partly predict the sequence of a nine-base-pair segment of flanking DNA.

## Significance if true

Classical zinc fingers are protein modules that read DNA in tandem, with each finger recognizing a few bases. One clade of genomic islands, mobile elements that insert into bacterial genomes, encodes arrays of a structurally distinct type of zinc finger. Each finger in these arrays may read one segment of the island’s insertion site, and if so, different combinations would recognize different sites. Modular DNA recognition would thus extend to another protein fold.

## Summary

Some transposons and a tyrosine-recombinase element select insertion sites with TnsF, a predicted zinc-finger protein [1]. GInts are genomic islands that need four genes, *ginABCD*, to integrate [2]. One GInt clade, found mostly in gut Clostridia, also encodes tandem arrays of treble-clef zinc fingers, related to the proposed DNA-binding modules of some phage endonucleases [3]. In a new comparison of these arrays across genome and metagenome assemblies, successive fingers covaried with successive 9-base-pair segments of the insertion site. Within each finger, up to four residues were associated with particular bases (Fig. 1a). These associations yielded a code that partly predicted the site from the protein sequence, even when related arrays were withheld from training. Among 5 million decoy positions from another genome, the code ranked the true site in the top 1,000 for 73 of 176 arrays. When finger order was shuffled, only about 2 arrays reached this rank (Fig. 1b). Given this dependence on order, the arrays may read insertion sites finger by finger, with each finger recognizing up to four of the nine base pairs in its segment.

![Classical zinc fingers each contact a few DNA bases, whereas a genomic island encodes treble-clef zinc fingers that may each read up to four bases in successive 9-bp segments of its insertion site, with the last finger next to the island. Two bar charts show that the site is predicted better from the natural finger order and from each segment’s own finger than from controls.](figures/figure.svg)

**Fig. 1.** Some genomic islands may read their insertion sites with a zinc-finger code, although binding and site choice are unproven. (a) Classical zinc fingers each recognize a few bases. The islands carry integration genes (*ginABCD*) and encode arrays of treble-clef fingers, each covarying with, and possibly reading, up to four bases of a 9-bp segment. Fingers (N to C), segments, and bases run toward the island, with the last finger next to it. Dashed lines mark proposed contacts, labeled residue–base pairs are examples, and the break omits 11–12 bp. (b) The code, which predicts bases from finger residues, was trained without related arrays. It ranked the true site in the top 1,000 among 5 million decoys (positions in another genome) for 73 of 176 arrays, compared with about 2 when the same fingers were shuffled. (c) For 3,283 fingers from the best-fitting arrays, a segment’s own finger correctly predicted 59% of bases at the four covarying positions, compared with 28% for another finger of the same array.

## Outcome

_None._

## Evidence

### E1. In metagenome assemblies, a code based on side-chain chemistry matches zinc-finger arrays to their insertion sites more often than expected by chance.

The zinc fingers of each array were aligned in order with successive 9-bp segments of its insertion site, the DNA beside the island. Their fit was scored with a code whose base preferences came from side-chain chemistry and were not trained on any island. An array was counted as matching a site if its natural finger order fit better than 95% of shuffled orders. By this criterion, 49 of 124 arrays (40%) matched their own sites, compared with 6 expected by chance (Fig. 2). The matches were specific to the family of target genes (the genes into which islands insert), as the same arrays matched only 5–6% of sites in other families. The matches also extended to the distal fingers, as 44 of the 124 arrays still matched when the finger nearest the island was left out. Moreover, the excess of matches recurred in a wider, partly overlapping set, after exclusion of a related clade whose arrays seldom matched. In this set, 299 of 472 arrays matched, compared with 24 expected by chance (Fig. 2). For many arrays, the fit thus depends on finger order, as expected if each finger reads its own segment of the site.

![Columns above small drawings of zinc fingers on DNA show that 40% of 124 arrays match their own insertion sites, against about 5% by chance and 5–6% of sites in other target-gene families, and that 299 of 472 match in a wider set, against 24 expected by chance.](figures/ev-blind-chart.svg)

**Fig. 2.** Zinc-finger arrays match their insertion sites above chance. A code based on side-chain chemistry scores fingers against successive 9-bp DNA segments, and an array matches if its natural finger order outscores 95% of shuffled orders. In the primary set (left), 49 of 124 arrays matched their own sites, versus 6 expected by chance (shuffled order). The same arrays matched 5–6% of sites in other gene families (control). In a wider, partly overlapping set (right), which excludes a related clade whose arrays seldom matched, 299 of 472 matched, versus 24 expected. Matches could reflect shared ancestry.

**Limitations.** The matches could reflect shared ancestry, because many of the arrays are related. The chemistry-based code ranks true insertion sites poorly among decoys and distinguishes them weakly at best from the sites of related arrays.

- **Data:** Metagenome assemblies; GTDB reference genomes
- **Inputs:** The primary set comprised 124 dissimilar arrays and their flanking DNA from metagenome assemblies, and the window of DNA to be searched was set using 14 other arrays from GTDB reference genomes. The 472 arrays of the wider set were retrieved from public assemblies and reads through the *ginD* genes of their islands.
- **Method:** The right end of each island was located from DNA alone by a conserved motif. Base preferences were assigned at seven positions in the finger, of which six came from ESMFold2 models of related fingers on DNA, and the positions were weighted using phage nucleases with DUF723 fingers. The 9-bp step, strand, search window, and cutoffs were preset. Each step could be 1 bp shorter or longer (10% each), so the tests at 8 and 10 bp admit 9-bp steps. Only arrays of four or more regularly spaced fingers were used here and in the 826 array-site pairs below, which leaves out arrays with repeats of about 80 residues; these rarely fit the code (7 of 35 types in a separate count). A custom program summed the advantage of natural order across arrays as a z score. The wider set omitted arrays with the distinct terminal finger that marks the related clade, and it was scored at a fixed distance from the island (17 bp, derived from island data). Divergent arrays (under 50% identical, or under 45% for the most divergent) came from an overlapping set of 332 arrays, some of which had this terminal finger. The exclusion of the related clade and the reassignment of island ends were exploratory.
- **Outputs:** Fit of natural and shuffled finger orders for each array, step length, and strand, and match rates on true sites and on sites from other families.

### E2. Alignments of fingers with 9-bp segments of the insertion site show that up to four residues in each finger covary with individual bases.

Each of 18 residue positions in the zinc finger was tested for covariation with each of the nine bases in the finger’s DNA segment. Of these 162 possible links, the same four ranked highest whichever family of target genes was left out. These four connect a loop residue to base 1, two helix residues to bases 2 and 4, and a zinc-knuckle residue to base 5 (Fig. 3). A weaker fifth link, to base 7, makes the count of four approximate. The four main links were examined further in 3,283 fingers whose segments could be located from the rest of the array. At the loop position of these fingers, each of four amino acids favored a different base. Asn occurred with A and His with G, each in 89% of cases. The preferences of Asp for C and of Gly for T, which are also found at residue 13 of TAL effector repeats [4], were less certain. A separate code, which started from the chemistry-based preferences and was refined on other islands, correctly predicted 59% of bases at the four positions, but only 28% when given another finger of the same array (Fig. 1c). The prediction is thus specific to the aligned finger, as expected if its residues recognize these bases.

![A loop residue, two helix residues and a knuckle residue of a zinc finger link to bases 1, 2, 4 and 5 of a 9-bp DNA segment, with a weaker link to base 7, and bars show that the aligned finger predicts the four bases in 68%, 52%, 69% and 48% of 3,283 fingers, against 44%, 33%, 33% and 30% for the most common base.](figures/ev-code-chart.svg)

**Fig. 3.** Up to four zinc-finger residues covary with individual bases in the finger’s 9-bp insertion-site segment. Top, lines mark the four highest-ranked of 162 possible links (covarying residue–base pairs, not measured contacts) and a weaker fifth link. Bottom, the finger aligned with each segment correctly predicted bases 1, 2, 4, and 5 in 68%, 52%, 69%, and 48% of 3,283 cases, respectively. The control, which always guesses the most common base at each position, was correct in 44%, 33%, 33%, and 30%. Values come from the best-fitting finger arrays and may be overestimates.

**Limitations.** Covariation alone does not establish that the fingers bind DNA or directly contact these bases. Two residue–base preferences weakened and a third was lost when all fingers were analyzed instead of only the best-fitting arrays.

- **Data:** GTDB; NCBI, ENA, and JGI assemblies; Logan contigs
- **Inputs:** The alignments covered 5,612 fingers from 826 array-site pairs in GTDB, NCBI, ENA, and JGI assemblies and Logan contigs. Structure models used fragments of three arrays, from islands at CpaB, Maff2, and PrgI genes.
- **Method:** Base preferences at 18 positions in the finger were learned with custom programs, weighted by lineage, and cross-validated tenfold over groups of similar sites. The loop and knuckle residues were defined by their fixed places in conserved finger motifs, and the helix residues were defined as those preceding the conserved Arg. Complexes with natural and shuffled DNA were predicted with ESMFold2 and OpenDDE (three seeds each).
- **Outputs:** Rank of each possible link, base frequencies for each residue at each position, accuracy at each base, and contacts in each predicted complex.

### E3. In comparisons with decoy DNA, a code built on four residues of each finger ranks true insertion sites highly in some target-gene families that were withheld from its training.

Each array’s true insertion site was ranked among 5 million decoy positions from another genome, using a code that predicts bases from four residues of each finger (Fig. 4a). Because related islands share sites, the code was retrained for each array, without its lineage, its target-gene family, or similar fingers. The true site nevertheless reached the top 1,000 for 73 of 176 arrays, compared with about 2 when finger order was shuffled (Fig. 1b). Most arrays missed this cutoff, but natural order still gave a far better median rank than shuffled order (2,078 compared with 539,755). In a separate count on 106 of these arrays, made with fewer training arrays, the median rank was 17,044, and 38 reached the top 1,000 (shuffled, 0.6). However, only 5 of 35 arrays with a long linker did so (8 in a second program). When arrays were grouped by target gene, the median rank met the cutoff in 10 of the 18 identified families, although half of those 10 had only one or two arrays (Fig. 4b). A partly independent repeat gave a somewhat different set of 10 families, and stricter versions left seven or eight. By contrast, the cutoff was not met in any family when sites were ranked without the fingers, by their similarity to the island’s end or to a generic junction motif (Fig. 4b). The same was typically true when arrays were taken from other families. These comparisons indicate that a high rank depends on both the identity and the order of the fingers.

![Beside a drawing of a true insertion site ranked among 5 million decoys by its fit to zinc fingers, columns show that 10 of 18 withheld target-gene families reach the top 1,000 with their own zinc-finger arrays and 7 or 8 in stricter tests, against typically none with other families’ arrays and none without fingers.](figures/ev-rank-chart.svg)

**Fig. 4.** A code predicting bases from zinc-finger residues ranks true insertion sites highly in some target-gene families withheld from training. (a) Each finger array’s site is ranked among decoys from another genome. (b) Median rank reached the top 1,000 in 10 of 18 families, five with only 1–2 arrays. Stricter tests, which corrected for alignment choice or withheld more fingers, left seven or eight families. Controls gave typically zero with another family’s array and zero with no fingers (ranking by similarity to the genomic island’s end or a generic junction motif). Two unreplicated reanalyses (not plotted) gave 0–5 of 18–20 families.

**Limitations.** High ranks need not mean that the fingers choose the site, because arrays could have coevolved with their target genes. Two independent but unreplicated reanalyses placed only 0–5 of 18–20 target-gene families in the top 1,000.

- **Data:** Pfam; GTDB; Logan contigs
- **Inputs:** The test set comprised 176 dissimilar arrays of DUF4379 (Pfam PF14311) fingers from 41 lineages, selected from 826 array-site pairs in GTDB, NCBI, ENA, and JGI assemblies and Logan contigs. About 66 of the 176 are also among the 124 arrays above. A host bacterium is named for only about 40 of the pairs (36 Clostridia); the rest are metagenome contigs, mostly from gut samples. Most of their target genes belong to conjugative elements and phages. Decoy positions covered both strands of 2.5 Mb from one of 33 clostridial genomes (GTDB r232), chosen to match G+C content.
- **Method:** A custom program refitted the code without the tested array’s family, group of similar sites, lineage, and GinD clade (70% identity; GinD was recovered for 708 of 826 pairs), and without fingers over 50% identical to any finger of that array. Fingers were spaced 9 bp apart, starting 11 or 12 bp from the island, with an exploratory 12-bp step allowed after linkers of at least 52 residues. The best of several candidate alignments was scored. A second program repeated the analysis with the same finger annotations, lineages, and arrays. The stricter versions either corrected for the choice of alignment or withheld fingers that shared at least three of the four residues with tested fingers. Controls included up to 200 shuffles per array (all 23 or 119 for the roughly 50 arrays with four or five fingers), 26,000 pairings of sites with arrays from other families, and 85 measures of similarity to the island’s end. The two unreplicated reanalyses covered 44 and 50 loci.
- **Outputs:** Rank of each true site with natural arrays, shuffled arrays, and arrays from other families, and median ranks by target-gene family and lineage.

### E4. Natural variation in target genes, insertions, and arrays does not show that the fingers also choose where an island inserts.

Sequence data were examined for three patterns expected if the fingers choose the site rather than merely match it. First, an island should favor target-gene alleles that carry the bases predicted from its fingers. In metagenomes, alleles with and without an island were compared at 997 positions where they differed (961 in one target-gene family). The occupied allele had the predicted base at 59.8% of these positions, compared with 50.7% in control pairs of empty alleles (Fig. 5). This excess was weaker than expected, although the test had low power. Second, off-target sites, where an island has inserted outside its usual gene, should still fit the fingers. Of 59 such sites retained by a filter, 14 did so, compared with 5.5 expected from matched controls (Fig. 5). However, a larger set of 578 off-target sites did not favor the predicted bases over those of the usual site. These sites came from 18 island ends (444 from two), half rested on a single read, and a separate check reclassified 117 (85 as pieces or relatives of the usual gene, 30 as left ends of islands, and 2 as adapters). The 200 remaining sites outside the island that supplied the most sites still showed no preference (27.0% versus 26.1%), although 31 fit their arrays better than 95% of shuffles (10 expected). Islands of one lineage with an intact array also inserted repeatedly into genes that their distal fingers fit no better than chance. Third, when similar fingers lie at different places in two arrays, the insertion point should shift to keep them over the same bases. It shifted accordingly in 20 of 45 such pairs but stayed in place in 19 (Fig. 5), including nearly all of the most similar pairs. The evidence for site choice is thus mixed.

![Under small drawings of three patterns expected if zinc fingers choose the insertion site, paired bars show a weak excess of predicted bases in alleles with an island, more finger fit at filtered off-target sites than in matched controls, no preference for predicted bases in a larger off-target set, and insertion points that shifted about as often as they stayed.](figures/ev-variation-chart.svg)

**Fig. 5.** Three tests give mixed evidence that zinc fingers choose where genomic islands insert. Left, island-occupied alleles carried finger-predicted bases at 59.8% of positions differing from empty alleles, versus 50.7% between paired empty controls (a low-power test). Middle, 14 of 59 filtered off-target sites (insertions outside the usual gene) fit the fingers, versus 5.5 expected from matched controls. However, 200 sites from a larger set did not favor predicted over usual-site bases (27.0% versus 26.1% of positions). Right, among 45 array pairs with similar fingers at different places, the insertion point shifted accordingly in 20 but stayed in 19.

**Limitations.** Recombinases alone could choose the site, because related islands without fingers also target one gene [2]. Island-carrying alleles in one test resembled the array’s other sites no more at finger-predicted positions than elsewhere (50.4% versus 54.3%).

- **Data:** Logan contigs; Metagenome assemblies; SRA sequencing runs; Reads of cultured carriers (D2)
- **Inputs:** The main allele test used 642 insertions and their paired empty alleles, and a separate, smaller one used 428 differing bases. Related arrays came from 92 clusters. Reads spanning island junctions came from two sets of SRA runs, one of 294 runs and one of 300 (363,824 reads). The 578 off-target sites pool both sets and include 29 of the 59. The reads of cultured strains came from SRR896053, SRR4140249, and SRR4063479.
- **Method:** Each occupied allele was paired with the empty allele most similar to it outside the array’s span, and custom programs scored the differing bases without the finger placed nearest the island. Related arrays were treated as one unit in z scores, and power was estimated by simulating a twofold preference. The 578 off-target insertions were found by matching junction reads to the last 34 bp of each island. Reads of cultured strains that carry an island were searched for excised circles and empty sites. Cutoffs were preset, including 60% and z = 4 for the allele test. The filter that retained the 59 off-target sites was exploratory.
- **Outputs:** Share of differing bases that follow the code in each test, with z scores, and changes in array and target gene between related islands.

## Validation

_None._

## Follow-ups

*If some genomic islands read their insertion sites with a zinc-finger code…*

### Q1. Do the zinc fingers skip third codon positions, recognizing a gene by the protein it encodes?

Ignoring silent mutations would let a mobile element follow one gene across species. Each finger mainly covaries with bases 1, 2, 4, and 5 of a nine-base segment, so, if the segment is in frame, the finger would skip third positions, where most silent changes fall. Other elements favor slowly changing sites: the bacterial transposon Tn7 recognizes conserved coding DNA [5], and a phage T4 endonuclease binds DNA encoding an enzyme’s active site [6]. A consistent frame could show that fingers spell out protein motifs, about two amino acids per finger.

### Q2. Do phage endonucleases use a similar zinc-finger code to attack rival mobile elements?

A recognition code could reveal the targets, and hence the roles, of many uncharacterized enzymes. Some phage homing endonucleases, which cut DNA to spread their own genes, have related fingers, so similar rules might predict what else these endonucleases cut. Other nucleases do attack rivals: one from phage ΦPA3 hinders a coinfecting phage [7], and one from the *Vibrio* phage ICP1 cuts a parasitic element [8]. Targets in unrelated elements could show how often enzymes regarded as selfish are recruited against competitors.

## Data sources

### D1. Cultured island carriers

Genomes of cultured *Porcincola intestinalis*, *Butyrivibrio*, and one further strain with finger-array GInts

- [GCF_009696445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009696445.1/)
- [GCF_000424545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000424545.1/)
- [GCF_900104155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900104155.1/)

### D2. Reads of cultured carriers

Raw sequencing reads of three cultured GInt carriers

- [SRR896053](https://www.ncbi.nlm.nih.gov/sra/?term=SRR896053)
- [SRR4140249](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4140249)
- [SRR4063479](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4063479)

### D3. Example metagenome assemblies

Gut, lake, and fracking-wastewater metagenome assemblies containing example finger arrays and their insertion sites

- [ERZ1426660](https://www.ebi.ac.uk/ena/browser/view/ERZ1426660)
- [3300031260](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300031260)
- [GCA_003324335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003324335.1/)
- [3300005201](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005201)
- [SRR12529157](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529157)
- [GCA_024712465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024712465.1/)

### D4. Decoy genomes

33 clostridial genomes from GTDB release r232 used as background for site ranking

- [GCA_017517305](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017517305/)
- [GCA_017408735](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017408735/)
- [GCA_017626095](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017626095/)
- [GCA_017935345](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017935345/)
- [GCA_947652735](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947652735/)
- [GCA_017434885](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017434885/)
- [GCA_017621205](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017621205/)
- [GCA_017453065](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017453065/)
- [GCA_910575445](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910575445/)
- [GCA_017619835](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017619835/)
- [GCF_003625475](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003625475/)
- [GCA_017416765](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017416765/)
- [GCA_946558465](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_946558465/)
- [GCA_947383835](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947383835/)
- [GCA_948330435](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_948330435/)
- [GCA_951802115](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_951802115/)
- [GCA_024682075](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024682075/)
- [GCA_947168885](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947168885/)
- [GCA_902779305](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902779305/)
- [GCA_017399105](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017399105/)
- [GCA_947367855](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947367855/)
- [GCA_910575275](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910575275/)
- [GCA_944381625](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944381625/)
- [GCF_018118585](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018118585/)
- [GCA_017447185](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017447185/)
- [GCA_017472255](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017472255/)
- [GCF_019355395](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019355395/)
- [GCA_017569285](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017569285/)
- [GCA_902778055](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902778055/)
- [GCA_947565865](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947565865/)
- [GCA_910574995](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910574995/)
- [GCA_017428385](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017428385/)
- [GCA_017569305](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017569305/)

### D5. DUF4379 finger profile

Pfam profile used to call treble-clef zinc fingers

- [PF14311](https://www.ebi.ac.uk/interpro/entry/pfam/PF14311/)

## References

1. Faure et al. 2023, Molecular Cell. “Modularity and diversity of target selectors in Tn7 transposons.” A zinc-finger, recombinase-derived TnsF directed Tn6022 and Tsy insertion into a conserved Walker B region of *comM*, with target selectors co-opted modularly. [Link](https://doi.org/10.1016/j.molcel.2023.05.013)
2. Bardaji et al. 2017, Scientific Reports. “Four genes essential for recombination define GInts, a new type of mobile genomic island widespread in bacteria.” All four *ginABCD* genes were essential for GInt excision and integration, and excision-derived *attI* variants more similar to *attB* raised integration frequency tenfold. [Link](https://doi.org/10.1038/srep46254)
3. Barth et al. 2023, NAR Genomics and Bioinformatics. “Nuclease genes occupy boundaries of genetic exchange between bacteriophages.” Most phage T5orf172 homing endonucleases carried one or more related tandem Zn-finger DNA-binding domains, proposed as modular, cooperatively acting units whose exchange could diversify target recognition. [Link](https://doi.org/10.1093/nargab/lqad076)
4. Wicky et al. 2013, PLoS ONE. “TAL Effectors Specificity Stems from Negative Discrimination.” Simulations suggested residue 13 alone set base choice by negative discrimination: D pairs C, G or deletion pairs T, N purines, I adenine, while residue 12 was structural. [Link](https://doi.org/10.1371/journal.pone.0080261)
5. Mitra et al. 2010, Mobile DNA. “Characterization of the TnsD-attTn7 complex that promotes site-specific insertion of Tn7.” TnsD, the target selector of the bacterial transposon Tn7, bound a highly conserved sequence at the end of the *glmS* coding region. [Link](https://doi.org/10.1186/1759-8753-1-18)
6. Edgell and Shub 2001, Proceedings of the National Academy of Sciences. “Related homing endonucleases I-BmoI and I-TevI use different strategies to cleave homologous recognition sites.” Homing endonucleases of phage T4 and *Bacillus mojavensis* bound homologous stretches of DNA centered on codons for active-site residues of thymidylate synthase. [Link](https://doi.org/10.1073/pnas.141222498)
7. Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” An intron-encoded homing endonuclease of phage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ, interfering with its replication and preventing assembly of its progeny. [Link](https://doi.org/10.1126/science.adl1356)
8. Barth et al. 2021, eLife. “A chimeric nuclease substitutes a phage CRISPR-Cas system to provide sequence-specific immunity against subviral parasites.” A chimeric endonuclease of phage ICP1 bound and cleaved the replication origins of some PLEs, island-like elements of *Vibrio cholerae* that parasitize this phage. [Link](https://doi.org/10.7554/elife.68339)

## Related conjectures

- [133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats](../../02-gene-editors/133-tal-like-repeats-in-plankton-mobile-genes/conjecture.md)
- [234. Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes](../../02-gene-editors/234-two-armed-zinc-finger-nucleases/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment (Version 6). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/21

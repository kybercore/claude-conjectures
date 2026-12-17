---
id: 82
title: "Some phage and bacterial TIGR-Tas guides may recognize overlapping half-sites, and others may target protein-coding DNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Phages", "Bacteria", "RNA-guided systems", "CRISPR", "Phages and archaeal viruses", "Microbial genomics", "RNA biology", "TIGR-Tas", "Guide RNA", "DNA target recognition", "Phages and bacteria", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Structures"]
related: [31, 276, 56, 189]
version: 2
released_at: "2026-12-17T16:19:40Z"
source: "https://conjectures.claude.com/genome-gazing/82"
---

# 82. Some phage and bacterial TIGR-Tas guides may recognize overlapping half-sites, and others may target protein-coding DNA

## Teaser

In some systems, a guide RNA’s two targeting segments end in complementary bases unusually often, as expected if both recognize the same DNA base pair.

## Significance if true

Like CRISPR-Cas, the TIGR-Tas systems of phages and bacteria use guide RNAs to target DNA. Each TIGR guide has two spacers, which are thought to pair with adjacent half-sites on opposite strands. The natural targets are largely unknown. If the conjecture is correct, some guides would tend to bind within protein-coding genes. Others would bind overlapping half-sites, as do the guides of related recombinases. Reading the same base pair from both strands would thus be a recurring way to recognize DNA.

## Summary

TIGR guides are encoded in arrays built from dual repeats or stem-loops. A guide’s two spacers, each pairing over eight or nine bases [1], are thought to meet at the center of a 16- or 18-bp site and have not shown obvious covariation [2] (Fig. 1a). Public sequence assemblies now reveal two kinds of covariation. In dual-repeat arrays where the last (ninth) spacer base varies, the two ninth bases are complementary in 46% of 1,193 guides, compared with 29% of spacer pairs shuffled within arrays (Fig. 1b). This excess is expected if both bases recognize the same base pair, shortening the site from 18 to 17 bp. Stem-loop guides show a similar excess and best match natural DNA at this shorter length. In dual-repeat arrays where the ninth base is fixed, the two spacers instead have a modest tendency to share one reading frame. These patterns may mean that some guides with a variable ninth base recognize 17-bp sites with overlapping halves, and that some with a fixed ninth base target protein-coding DNA (Fig. 1a).

![Three TIGR guide RNAs are drawn on their DNA targets (the published 18-bp site with adjacent halves, a proposed 17-bp site whose halves share one base pair, and a 16-bp site proposed to lie inside a gene) above bar charts of complementary ninth bases exceeding shuffled pairs and a modest reading-frame score beside that of real genes.](figures/figure.svg)

**Fig. 1.** Some TIGR-Tas guide RNAs may recognize overlapping half-sites, and others may target protein-coding DNA. (a) In the published model, a guide’s two spacers (A and B) pair with adjacent DNA segments (half-sites, light blue) on opposite strands. Dashes mark proposed targets, where variable ninth spacer bases recognize one shared base pair (G–C, for example) or where guides with a fixed ninth base, whose spacers tend to share a reading frame, bind coding DNA. (b) Ninth bases of spacer pairs are complementary in 543 of 1,193 guides (46%) from dual-repeat arrays with a variable ninth base and in 43% of 2,290 guides from stem-loop arrays. The shuffled control, which combines spacers from different guides of the same array, gives 29% and 25%, respectively. (c) Targets predicted by joining a dual-repeat guide’s spacers without their fixed ninth bases modestly fit one reading frame (n = 3,177 guides). The targets’ log odds of being one coding sequence rather than two independent pieces average 0.048 above the shuffled control, compared with 0.181 for 16-mers from real genes (positive control).

## Outcome

_None._

## Evidence

### E1. Sequences of dual-repeat arrays with a variable ninth spacer base show an excess of guides whose two ninth bases are complementary.

Because a guide’s two spacers (A and B) pair with opposite DNA strands, they should be complementary to each other wherever their half-sites overlap. In arrays where the last (ninth) spacer base varies, the two ninth bases were complementary in 543 of 1,193 guides (46%), compared with 29% of shuffled spacer pairs from the same arrays (z = 12.4; Fig. 2). When guides were grouped by Tas protein, this excess recurred in 30 of 34 groups with at least eight guides. A separate analysis of all viral contigs in the IMG/VR database found the excess in 72 of 80 Tas groups. Three controls showed that the excess is specific to a guide’s variable ninth bases. First, it did not extend to other combinations of spacer positions (z ≤ 2.9). Second, when B was combined with the next guide’s A (adjacent-guide control), the excess disappeared overall (246 of 877 pairs were complementary, compared with 277 expected; Fig. 2) and occurred in only 8 of 28 Tas groups. Third, where the ninth base is a fixed part of the repeat, the half-sites meet at the eighth bases, which were complementary only at chance level (827 of 3,177 guides, compared with 818 expected; Fig. 2). These results fit an overlap in which both variable ninth bases recognize the target’s central base pair.

![Paired bars beside drawings of the bases compared show that a guide’s two variable ninth bases are complementary in 46% of guides against 29% of shuffled pairs, whereas the ninth bases of adjacent guides and the eighth bases of guides with a fixed ninth base show no overall excess.](figures/ev-pairing-chart.svg)

**Fig. 2.** In dual-repeat arrays, a guide’s two variable ninth spacer bases are complementary more often than expected from shuffled pairs (spacers reassorted within arrays). Brackets (left) link the bases compared, and bars (right) show how often they are complementary. Within guides, 543 of 1,193 pairs are complementary (46%, compared with 29% expected). The adjacent-guide control, which combines spacer B with the next guide’s spacer A, shows no overall excess (246 of 877, compared with 277 expected). Neither does the eighth-base control, which compares eighth bases in guides whose ninth base is fixed (827 of 3,177, compared with 818 expected).

**Limitations.** Complementarity could reflect pairing within the guide RNA rather than overlap, although structures argue against this. The central target bases lie apart in the TasR structure, so overlap would require the shared base pair to open.

- **Data:** IMG/VR (D5); NCBI (D1); Protein Data Bank (D8)
- **Inputs:** Contig regions from JGI, ENA, NCBI (to February 6, 2026), Logan and IMG/VR, preselected for TIGR-like arrays, supplied 1,193 distinct guides in 177 arrays with a variable ninth base. The separate analysis used arrays identified in IMG/VR v4.1. Tas structures included PDB entries 9MTY, 9W03 and 9W04.
- **Method:** The ninth base was counted as variable if it was C or T in at least 20% of an array’s spacers. A custom program tallied Watson-Crick complements for all 81 combinations of positions in spacers A and B. Expected counts came from shuffling B spacers among the guides of each array, which preserves base composition. The tally was repeated for each group of Tas proteins, clustered at 50% identity, and distances between bases were measured in the structures.
- **Outputs:** Observed and expected numbers of guides and adjacent-guide control pairs with complementary bases, by combination of positions, by pair of ninth bases and by Tas protein group.

### E2. Sequences of stem-loop arrays extend the excess of complementary ninth bases to a second type of TIGR array.

To test whether the complementarity is confined to dual-repeat arrays, the ninth bases of the two spacers were compared in stem-loop arrays, in which each guide is bounded by a base-paired stem. Of 2,290 stem-loop guides with nine-base spacers, 43% had complementary ninth bases, compared with 25% of shuffled spacer pairs (z = 13.7, counting related arrays once; Fig. 1b). As in dual-repeat arrays, the excess was specific to the ninth bases (z ≤ 3.2 for other combinations of spacer positions). An independently written program reproduced both percentages in 5,276 guides from viral contigs in the IMG/VR database (z = 11.5). The excess also appeared outside this database, in a separate analysis of 4,125 guides (46%, compared with 25% of shuffled pairs; z = 16.8). The complementarity therefore does not depend on a particular array type or program. An overlap of half-sites, which could explain the complementarity, has a precedent in the related IS110 bridge RNAs, whose left and right guide segments recognize the same core dinucleotide [3].

**Limitations.** The complementarity could reflect capture of both spacers from one DNA fragment rather than overlapping half-sites. Capture itself remains unproven: complementarity was expected to fade along arrays as guides age, but it did not.

- **Data:** IMG/VR (D5); ENA (D2); Logan (D4)
- **Inputs:** The main set of 2,290 stem-loop guides came from ENA, JGI, Logan and NCBI contigs. The IMG/VR set came from a search of all 15,722,824 records in that database (v4.1).
- **Method:** Custom programs detected arrays that had at least three stem-loop guides with nine-base spacers and lay within 1.5 kb of a Tas gene. Shuffled pairs combined each spacer A with the other B spacers of its array in the main set, and of its merged group of related arrays in the other two sets. The main set was restricted to guides with loops of at most seven bases, and for z scores its arrays were merged if they shared a guide or a Tas lineage (70% identity). The IMG/VR set was restricted to arrays on the same strand as the Tas gene, and these were merged if they shared a guide, a viral operational taxonomic unit or Tas proteins of at least 90% identity.
- **Outputs:** Percentages of guides and of shuffled pairs with complementary ninth bases, z scores for other combinations of spacer positions, and the excess in successive thirds of the arrays.

### E3. Searches of viral and metagenomic DNA show that stem-loop guides best match sites of 17 bp, the length expected if their spacers share one base pair.

For stem-loop guides with nine-base spacers, natural DNA was searched with the first eight bases of each spacer. If a guide’s two ninth bases recognize the same base pair, these eight-base segments should match on either side of it, spanning 17 bp rather than 18. In viral DNA, such 17-bp matches were indeed 6.6% more frequent for one set of guides than for shuffled spacer pairs (z = 5.0). This enrichment reached 12% for a second set, from the IMG/VR database (z = 8.6). By contrast, matches of 16 or 18 bp were not enriched. In a separate search of metagenome assemblies, 4,455 guides showed the same pattern, favoring 17 bp over other lengths (z = 7.8). Their 17-bp matches were enriched by 12%, compared with 30% for a positive control of intact natural 17-mers. Moreover, when a guide’s ninth bases were complementary, they tended to predict the central base of the matching DNA (z = 4.6). Together, the matches fit a site in which two eight-base segments flank a single central base pair.

**Limitations.** Sequence matches do not identify targets, because spacer pairs could simply resemble natural DNA. A stem-loop protein’s cryo-EM structure showed an 18-bp rather than 17-bp site, although its guide has 10-base spacers [4].

- **Data:** IMG/VR (D5); INPHARED (D7); GTDB r232 (D6)
- **Inputs:** Stem-loop and dual-repeat guides were used to search viral contigs (IMG/VR v4.1) and metagenome assemblies. Neighboring matches were sought in IMG/VR, INPHARED phage genomes, GTDB r232 genomes and, separately, 214.7 Gb of contig regions.
- **Method:** Custom programs counted matches to the first eight bases of spacer A and the reverse complement of the first eight of spacer B at several spacings, for guides and for shuffled pairs. The ninth bases were omitted in the viral search and held constant in the metagenome search. Exact matches to two guides of the same or related arrays were counted as neighboring if they lay within 25 kb on one contig and each central base fit one of its guide’s ninth bases. In the search of contig regions, this last condition was exploratory, and both guides came from one array. Counts for the two sets of stem-loop guides were summed post hoc and compared with two preset controls, made from pieces of one bacterial genome or of different genomes. The check of the predicted central base and the test of site length in dual-repeat guides were also preset.
- **Outputs:** Enrichment of matches over shuffled pairs at each site length, as a percentage and a z score, and numbers of neighboring matches for guides and controls.

### E4. Sequences of dual-repeat arrays with a fixed ninth base show a different pattern, a modest tendency for a guide’s two spacers to share one reading frame.

To predict each guide’s target, spacer A was joined to the reverse complement of spacer B, as in the published model [2] (Fig. 1a). The resulting 16-mer, which omits the fixed ninth bases, was scored for its fit to one continuous coding sequence. Across 3,177 guides, this codon-frame score averaged 0.048 log-likelihood units above that of shuffled spacer pairs (z = 6.3; Figs. 1c, 3). Although this pooled signal was weaker than that of 16-mers from real genes (0.181 units), it recurred in four reanalyses of separately identified arrays. The signal required spacers from the same guide, as it disappeared when B was combined with the next guide’s A (adjacent-guide control; z = −1.6; Fig. 3). It also disappeared when the frame was shifted by leaving one ninth base between the spacers (17-mers; z = −1.0; Fig. 3). Likewise, a second score that allowed gaps of up to two bases showed a shared frame only when the spacers abutted (z = 5.7), and only when B was reverse-complemented (z = 0.2 for the same-strand control). A frame that continues from one half-site into the other is expected if the targets tend to lie within protein-coding genes.

![Bars beside drawings of the sequences scored show that a guide’s joined spacers fit one reading frame better than shuffled pairs but less well than real genes, and that the signal disappears with the next guide’s spacer A or with a ninth base kept between the spacers.](figures/ev-frame-chart.svg)

**Fig. 3.** In dual-repeat arrays with a fixed ninth spacer base, a guide’s two spacers modestly favor one reading frame. Diagrams (left) show the scored sequences with illustrative codon positions. Bars (right) give mean fit to one frame relative to spacer pairs shuffled within arrays. Joining spacer A to the same guide’s reverse-complemented spacer B, without ninth bases, scores 0.048 (z = 6.3). The signal disappears when B joins the next guide’s A (adjacent guides, −0.014) or when a single ninth base separates the spacers (shifted 17-mers, −0.008). As a positive control, 16-mers from real genes score 0.181.

**Limitations.** Gene targeting remains an inference, because a low-power search found no natural targets beyond chance. Guides with a variable ninth base showed only a weak shared reading frame that did not support overlapping half-sites.

- **Data:** JGI (D3); ENA (D2); IMG/VR (D5)
- **Inputs:** Guides came from 303 sets of contig regions (JGI, ENA, NCBI, Logan and IMG/VR) that had been preselected for TIGR-like arrays. Protein-coding genes came from the same contigs as the arrays.
- **Method:** A custom program detected arrays of at least four guides with a 36-nt period and placed their repeat borders by a single rule. The ninth base was counted as fixed if it was C or T in fewer than 5% of an array’s spacers. Where guides differed at three or fewer of their 16 spacer bases, only one was kept. A three-periodic model of the genes gave the likelihood of the joined spacers as one coding sequence and as two independent pieces. The codon-frame score was the log ratio of these likelihoods, minus the mean for shuffled pairs. The same model scored 16-mers from real genes after they were split in two.
- **Outputs:** Mean codon-frame scores and z scores for the guides, the controls and 16-mers from real genes. The 3,177 distinct guides with a fixed ninth base came from 424 of the 1,263 dual-repeat arrays detected.

## Validation

_None._

## Follow-ups

*If some TIGR-Tas guides recognize overlapping half-sites and others target protein-coding DNA…*

### Q1. Do overlapping half-sites give a guide’s second spacer a foothold on the opposite DNA strand?

Reading one base pair twice seems redundant, but it might help a guide RNA with the basic problem of opening the double helix. Bacterial Cas9 appears to start unwinding at a flanking motif [5], whereas phage and bacterial Tas proteins read both strands without such a motif [6]. With overlap, whichever spacer binds first would split the shared pair, exposing a base where the second spacer can start pairing. Such a handover could explain the overlap and suggest how related recombinases open their targets.

## Data sources

### D1. NCBI

Assembled contigs searched for TIGR arrays

### D2. ENA

Assembled contigs searched for TIGR arrays and matching sites

### D3. JGI

Metagenome contigs searched for TIGR arrays

### D4. Logan

Contigs assembled from public sequencing runs, searched for arrays and matching sites

### D5. IMG/VR

Viral contigs searched for arrays and matching sites, with version 4.1 used for whole-database searches

### D6. GTDB r232

Prokaryotic genomes searched for matching sites and used as a source of control DNA

### D7. INPHARED

Phage genomes searched for matching sites

### D8. Protein Data Bank

Structures of Tas proteins bound to guide RNA

- [9MTY](https://www.rcsb.org/structure/9MTY)
- [9W03](https://www.rcsb.org/structure/9W03)
- [9W04](https://www.rcsb.org/structure/9W04)
- [21KL](https://www.rcsb.org/structure/21KL)

## References

1. Guan et al. 2026, bioRxiv. “Asymmetric DNA targeting by RNA-guided TIGR-Tas systems.” Structural and biochemical work on *Peromyscus leucopus* TasA and Salicola phage TasH found asymmetric, stepwise formation of two RNA-DNA heteroduplexes preceding coordinated cleavage. [Link](https://doi.org/10.64898/2026.08.11.744272)
2. Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” TIGR tigRNA spacers A and B paired opposite target strands without obvious covariation; TasR tolerated 1–2-bp gaps, SpTIGR spacers totaled 16 nt, and no adaptation proteins were found. [Link](https://doi.org/10.1126/science.adv9789)
3. Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” Covariation analysis and IS621 experiments showed bridge RNA left and right guides each base-pair with the CT core dinucleotide, so top- and bottom-strand pairings overlap at the core. [Link](https://doi.org/10.1038/s41586-024-07552-4)
4. Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” This study annotated 6,685 TIGR arrays, solved TasR ribonucleoprotein structures, and showed that catalytically dead TasR and nuclease-lacking TasA repressed transcription in an RNA-guided manner. [Link](https://doi.org/10.64898/2026.09.09.750476)
5. Sternberg et al. 2014, Nature. “DNA interrogation by the CRISPR RNA-guided endonuclease Cas9.” Bacterial Cas9 ignored fully complementary DNA that lacked a short adjacent motif, and competition experiments indicated that strand separation began at this motif and proceeded directionally. [Link](https://doi.org/10.1038/nature13011)
6. Ruden 2025, Genes. “TIGR-Tas and the Expanding Universe of RNA-Guided Genome Editing Systems: A New Era Beyond CRISPR-Cas.” A review described Tas proteins as using a dual-spacer guide RNA to recognize both strands of target DNA without requiring an adjacent motif. [Link](https://doi.org/10.3390/genes16080896)

## Related conjectures

- [31. A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites](../../02-gene-editors/031-predicted-rna-guided-phage-nucleases/conjecture.md)
- [276. A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps](../../02-gene-editors/276-gap-free-vipr-guides/conjecture.md)
- [56. Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons](../../02-gene-editors/056-protein-repeats-that-match-phage-genes/conjecture.md)
- [189. CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/189-crispr-like-arrays-inside-phage-genes/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some phage and bacterial TIGR-Tas guides may recognize overlapping half-sites, and others may target protein-coding DNA (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/82

---
id: 135
title: "Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Invertebrates", "Mobile elements", "DNA/RNA binding", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "Transposons", "DNA-binding proteins", "Repeat proteins", "Tandem repeats", "Insects", "Mobile DNA", "Molecular evolution", "Helitrons", "Protein-DNA recognition", "Helitrons of moths, true bugs, and a few spiders", "Animals", "Proteins", "Evolution", "Genomes", "DNA reads", "Structures"]
related: [133, 23, 21, 51]
version: 2
released_at: "2026-12-17T16:20:17Z"
source: "https://conjectures.claude.com/genome-gazing/135"
---

# 135. Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code

## Teaser

A transposase may read DNA by a simple rule that could influence which transposons jump.

## Significance if true

Few proteins besides zinc fingers and TAL effectors are known to read DNA by a modular code. If the conjecture is correct, some insect Helitron transposases would use such a code, with successive protein units reading successive DNA repeats at one end of their transposon. Because both the units and the repeats vary among Helitron copies, the code could influence which copies move. An enzyme and its DNA target would then evolve together by a simple rule. In effect, these transposons would carry both a DNA signature and the means to read it.

## Summary

A reconstructed bat Helitron needs its 5′ end to transpose [1], and insect Helitrons can carry four-base tandem repeats near this end [2][3]. Genome assemblies now show that an array of 15-residue units in the transposase often predicts the sequence of such repeats. Units with histidine at one position predict G as the third base of the corresponding repeat (CTGA), whereas units with asparagine predict C (CTCA; Fig. 1a). This rule was tested on 156 Helitron families not used to derive it, all with both unit types and similar numbers of units and repeats. Every prediction was correct in 90 of these families, compared with 21 when the units were shuffled. Moreover, when related Helitrons from separate species had different arrays, their repeats usually differed as the rule predicts (Fig. 1b, c). Some insect Helitron transposases may thus recognize their transposon’s 5′ end through this array, using about one unit per repeat to distinguish G from C.

![Beside a bat Helitron whose transposase binds its 5′ end, an insect Helitron transposase lines up His and Asn units with the G and C of its own CTGA and CTCA repeats through dashed, proposed contacts, and bars show that every prediction is correct in 90 of 156 families against 21 when shuffled and that repeats change with the units in 88 of 107 related pairs and against them in 2.](figures/figure.svg)

**Fig. 1.** Some insect Helitron transposases may recognize their transposon’s 5′ end through 15-residue units. (a) In a bat transposase structure, other regions contact the bases of the transposon’s 5′ end, which is needed for transposition (the transposase’s units are not resolved). In insects, histidine (His) units predict G, and asparagine (Asn) units predict C, at the third base of successive four-base DNA repeats. One butterfly’s pattern illustrates this rule, with units ordered last to first beneath their consensus sequence. The gene encodes the transposase (arrow). Dashed lines mark proposed binding. (b) The rule was tested on 156 Helitron families not used to derive it, all with both unit types and similar numbers of units and repeats. Every prediction was correct in 90 families, compared with 21 when the same units were shuffled as a control. (c) Among 107 cross-species pairs of related Helitrons with different unit arrays, repeats changed mostly as predicted in 88 and mostly in the opposite direction in 2.

## Outcome

_None._

## Evidence

### E1. Held-out genome assemblies show that the order of units in the transposase predicts the 5′ DNA repeats in more than half of testable Helitron families.

The transposase of some arthropod Helitrons contains an array of 15-residue units N-terminal to its nuclease domain. These units come in two main types, with His or Asn as the fourth residue, and the four-base repeats at the transposon’s 5′ end likewise come in two main types, with G or C as the third base. A rule derived from a training set of assemblies links units to repeats: with the last unit aligned to the first repeat, His predicts G and Asn predicts C (Fig. 2a). Of 548 Helitron families held out from this training set, 156 were testable because they had both unit types and were length-matched, with similar numbers of units and repeats. In 90 of these families, the array matched its own 5′ end, meaning that every prediction was correct. By contrast, only 21 families matched when the units were shuffled, and 17 when they were reversed (Fig. 2b). This result was replicated in assemblies released in 2026, in which 52 of 79 further testable families matched (10 after shuffling). The rule’s spacing, about one unit per four bases, resembles that of STPR [4], a DNA-binding domain annotated in Helitron-like elements [5]. However, silkworm STPR units mainly read DNA shape [4], whereas each His or Asn unit predicts one base, as in the TAL effector code [6][7].

![Beside an example in which His and Asn units line up with G and C in the DNA repeats in native order but not when shuffled, columns show that 90 of 156 held-out Helitron families match in native unit order, against 21 shuffled and 17 reversed, and that 52 of 79 families from 2026 assemblies match, against 10 shuffled.](figures/ev-blind-chart.svg)

**Fig. 2.** Transposase unit order predicts 5′ DNA repeats in over half of testable Helitron families, those with both His and Asn units and similar numbers of units and repeats. (a) Read last to first, each 15-residue unit predicts one repeat’s third base. A match means that every prediction is correct. (b) Of 156 testable families held out from training, 90 matched in native order, compared with 21 and 17 in controls with the same units shuffled or reversed, respectively. Of 79 further families from assemblies released in 2026, 52 matched, compared with 10 in the shuffled control.

**Limitations.** Binding is untested, so the units could correlate with the repeats without recognizing them. Only 32% of 5′ ends per family matched predictions when disrupted copies and those without one unit per repeat were included.

- **Data:** NCBI GenBank assemblies; NCBI RefSeq assemblies
- **Inputs:** Eukaryote assemblies from NCBI GenBank and RefSeq, divided into a training set (3,899 assemblies) and a held-out test set (2,773). The held-out families, those without a member in the training set, comprised 4,914 elements of the main group, Helitron1. Apart from a few snails, nearly all species with the unit were arthropods (insects, spiders, and a water louse). The 2026 set, released from February to November, covered 2,073 invertebrate species with one assembly each, all but two absent from the training and test sets. Ten natural arrays and their ends were used for structure modeling.
- **Method:** A custom program searched six-frame translations for units (consensus PEV[H/N]RAAVKKYQQKH) and identified the repeats from the DNA alone. Elements were grouped into families by the domain that follows the array (50% of amino acid 4-mers shared), and each family was counted once. Of the 359 held-out families with 5′ repeats, 237 were length-matched, meaning that the number of repeats equaled the number of units or exceeded it by one. Units were aligned to repeats without sliding, starting from a loosely identified first repeat (NNSA), and an Asn with Thr three residues later was taken to predict G. In a separate count, 34 of 51 families were predicted with this alignment, but 14 of 33 when the count began at the first CTSA repeat, against about 5 and about 4 by chance. The rule, programs, and cutoffs were specified in advance, and the rule was applied unchanged to the 2026 set. Structures were modeled with ESMFold2, without alignments, and the controls included reversed and G/C-exchanged ends.
- **Outputs:** For each family, the variable residue of each unit, the third base of each repeat, and the share of bases predicted.

### E2. Arthropod genome assemblies show that the units predict length-matched 5′ ends better than the nearest relative’s end does, and suggest that units and repeats change together between species.

To test whether matches between units and repeats merely reflect shared descent, each Helitron’s repeats were predicted both from its own array of units and from a relative’s 5′ end. The array predicted every scored repeat in 70 of 109 held-out, length-matched families, some related to one another. By contrast, the nearest relative’s end succeeded in at most 19 families, and even the best end from three related families, selected for its fit to the observed repeats, succeeded in at most 53 (Fig. 3a). The array kept both advantages in length-matched families from assemblies released in 2026. The matches thus exceed what descent alone predicts, provided that ends are length-matched and families are narrowly defined. Moreover, predictive power was concentrated in one residue: the His/Asn position predicted 88% of the repeats’ third bases, whereas other positions reached at most 55%. A further test, which asked whether the repeats change when the array does, used 107 cross-species pairs of Helitrons that were neighbors on a transposase tree but had different arrays. The repeats had changed as the rule predicts (G with His, C with Asn) in 88 pairs and against the rule in only 2 (Fig. 3b). This result suggests that units and repeats change together, much as plant VANC proteins [8] and geminivirus Rep proteins [9] are proposed to coevolve with their DNA targets.

![Two bar charts, each beneath a small drawing of its test, show that a Helitron’s own units predict every scored 5′ repeat in 70 of 109 length-matched families, against at most 19 for the nearest relative’s end and at most 53 for the best end in three related families, and that repeats changed as the units predict in 88 of 107 cross-species pairs and the opposite way in 2.](figures/ev-kin-chart.svg)

**Fig. 3.** Helitron transposase units (15-residue segments) predict 5′ DNA repeats and may change with them. Histidine predicts G, and asparagine predicts C, at a repeat’s third base. (a) Among 109 narrowly defined, length-matched families (similar unit and repeat numbers), a family’s own units predicted every scored repeat in 70. Controls for shared descent (the nearest relative’s 5′ end and the best-fitting end in three related families) succeeded in at most 19 and 53, respectively. (b) Among 107 cross-species pairs of related Helitrons with different units, repeats changed mostly as predicted in 88 and mostly in the opposite direction in 2.

**Limitations.** Coinheritance could explain the matches without protein recognition, because recombination could move units and repeats together. The His/Asn codon’s first nucleotide usually predicted repeats even in units with other amino acids, possibly implicating DNA rather than protein.

- **Data:** NCBI arthropod genome assemblies
- **Inputs:** Helitron1 elements from the 4,389 arthropod assemblies of the training (1,971) and test (2,418) sets, and from the 2,073 assemblies released in 2026. The transposase tree was built from 1,350 distinct length-matched elements, drawn from 416 assemblies.
- **Method:** In a separate analysis of the training and test assemblies, custom programs ranked relatives by the domain following the array and counted each family once. Other unit positions and each coding nucleotide were also tested as predictors of the third base. On an average-linkage tree of amino acid 3-mers, pairs with different arrays of equal length, and without shared branches, were chosen blind to the repeats. A pair was counted as following the rule if more of its changes followed the rule than opposed it. The main tests and cutoffs were specified in advance, whereas the analyses of pairs, shuffled repeats, other-species relatives and other amino acids were exploratory.
- **Outputs:** The number of families predicted in full by the array and by each relative’s end. The number of pairs whose repeats changed with or against the rule.

### E3. Within genome assemblies, units and repeats match in about half of intact Helitron copies, and matches are enriched among copies that have multiplied.

Of 1,075 Helitron copies with an intact transposase gene, 55% encoded an array of units that matched their own 5′ end by predicting every scored repeat, compared with 9% when ends were swapped between families (Fig. 4a). To test whether matching is associated with multiplication, young intact copies in each genome were grouped by their combination of array and end. Matches made up 60% of the combinations that had multiplied to two or more loci but only 35% of those found at a single locus (Fig. 4b). However, matched combinations had no detectable advantage over those whose end instead matched the array of a related copy in the same genome. Related copies might therefore use one another’s transposases, although this is untested. The 5′ end also appears to matter in nonautonomous copies, which lack a transposase of their own. Among 507,000 such copies, mutations that break a repeat had spread to other loci less often than mutations downstream of the repeats (odds ratio 0.30). This deficit was small or absent among copies duplicated by the host rather than by transposition (odds ratios 0.84–1.05). Together, these results suggest that matches become enriched as copies multiply, and that intact repeats, or the 5′ end in general, are needed for transposition.

![Two column charts, with a small drawing of each case beneath its column, show that 55% of 1,075 intact Helitron copies match their own 5′ end against 9% with ends swapped between families, and that 60% of array–end combinations at two or more loci match against 35% at a single locus.](figures/ev-copies-chart.svg)

**Fig. 4.** Transposase units match 5′ repeats in about half of intact Helitron copies, and more often in multiplied copies. In a match, the array of 15-residue units predicts every scored repeat’s third base (checkmarks), with histidine predicting G and asparagine predicting C. (a) Of 1,075 copies with intact transposase genes, 55% match their own end, whereas 9% match another family’s (swapped control). (b) Young intact copies (at most 1% divergent from a same-genome relative) in 59 family-in-genome groups (26 families) are grouped by array and end. Among these combinations, 60% of those at multiple loci (multiplied) match, compared with 35% of those at a single locus (control).

**Limitations.** A match may reflect shared descent of the transposase gene and its 5′ end rather than recognition. Nonautonomous copies lacked the expected depletion of G/C substitutions that abolish a match, although this test had little power.

- **Data:** NCBI GenBank assemblies; NCBI RefSeq assemblies; Lepidopteran genome assemblies
- **Inputs:** Helitron copies in 6,672 assemblies from NCBI GenBank and RefSeq. Closely related copies were compared in 215 groups, each one family in one genome (120 families), and 59 such groups (26 families, 50 species) were used to assess multiplication. The 507,000 nonautonomous copies came from 493 species, and nonautonomous ends were also examined in lepidopteran genomes.
- **Method:** A transposase gene was counted as intact if it had at least 300 uninterrupted codons. The 1,075 copies were not filtered by length, although a match required similar numbers of units and repeats, and swapped ends had equal length and G count. Copies of one family were compared within each genome, and loci were distinguished by their flanking DNA. The most closely related copies were identified from transposase DNA, and their matches were scored where their arrays differed. The advantage of a match was assessed with Mantel–Haenszel estimates that excluded each family’s commonest combination. A mutation was taken to have spread if related copies at different loci shared it. The anticipated match rates and the criterion against unit-by-unit recognition were specified in advance.
- **Outputs:** The share of intact copies that matched their own end and, for each family, the share of matched combinations by number of loci.

### E4. Long reads directly show matching units and repeats in one moth, and link signs of recent Helitron activity to one of several predicted repeat patterns in one butterfly.

A single PacBio HiFi read can span both a Helitron’s 5′ end and the DNA encoding its array of units, so matches can be tested without assembly. In one pine moth (*Bupalus piniaria*), 14 of 17 distinct array–end combinations matched, compared with 2 of 262 when ends were swapped between copies (Fig. 5a). The matched ends were diverse, with 13 patterns of G and C at the third bases of their repeats. Long reads also capture new insertions and deletions of Helitron DNA, which appear in only one read and were taken as signs of recent activity. In one Helitron family of one butterfly (*Erebia disa*), these events mostly involved copies with the pattern GGCGG, which three of the animal’s transposase genes predict. Within this family, the pattern occurred in only 13% of reads covering a 5′ end (18,975 of 145,836) but in all 12 single-read insertions accepted in the main analysis (Fig. 5b). Likewise, new deletions occurred in 102 of 5,346 reads with this pattern but in only 24 of 33,472 other reads. In GGCGG copies, deletion endpoints clustered at the presumed cut site, the CTAG at the transposon’s 3′ end. Of the 33 endpoints within 150 nucleotides of this site, 24 lay within 7 nucleotides of it. Chance would place only 5% of them so close, and this clustering suggests that the transposase cut these copies.

![Two bar charts, each beneath its insect and a small drawing of 5′ repeats, show that 14 of 17 array–end combinations match in one pine moth, against 2 of 262 with swapped ends, and that in one butterfly the repeat pattern GGCGG is in all 12 new insertions and 102 of 126 new deletions but only 13% of reads covering a 5′ end.](figures/ev-reads-chart.svg)

**Fig. 5.** Long reads show Helitron transposase units matching 5′ repeats and link signs of activity to one repeat pattern. (a) In a match, an array of 15-residue units predicts each repeat’s third base (histidine predicts G, and asparagine predicts C). In one moth, 14 of 17 array–end combinations match, versus 2 of 262 with ends swapped between copies. (b) In one Helitron family of one butterfly, pattern GGCGG occurs in all 12 new (single-read) insertions and 102 of 126 new deletions, versus 18,975 of all 145,836 reads covering a 5′ end. Two other predicted patterns lacked insertions and excess deletions.

**Limitations.** Transposition remains an inference, partly because the apparent insertions could be PCR artifacts. Matching was weaker in other insects than in the moth, and in a snail it was rarer than in controls with swapped ends.

- **Data:** ENA/SRA PacBio HiFi reads; Hi-C and RNA-seq runs; NCBI genome assemblies (D1)
- **Inputs:** To test matching, 1,918 reads were selected from the PacBio HiFi runs of one snail and 12 insects, including *B. piniaria* (ERR15996643). The *E. disa* data came from one male and comprised HiFi run ERR13660088, assemblies GCA_964271725.1 and GCA_964271665.1, Hi-C run ERR13670047, and RNA-seq run ERR14986712. Deletions were compared across the HiFi runs of 176 arthropod species. Insertions were also examined in *Helicoverpa assulta* (ERR12364885) and in 101 further families.
- **Method:** Reads were selected with markers from known elements, and each distinct array–end combination required two reads. A custom program accepted a single-read insertion if its flanks adjoined in an assembly and its insert matched a donor copy (at most 2 substitutions per kb). Confirmation was sought in Hi-C reads and in an independent analysis of the same HiFi run. Deletion rates were compared among internally similar *E. disa* copies and again in a blind reanalysis, with looser definitions of similarity chosen post hoc. A pattern was counted as deletion-prone if it had at least five deletions at five times the rate of other patterns. Across species, rates were compared within each of 207 family samples (Mantel–Haenszel estimates). The HiFi analyses were exploratory, although the predicted patterns for these samples were specified in advance.
- **Outputs:** The predicted and observed bases of each array–end combination. The pattern, length, site, flanks, and donor of each insertion. The numbers of reads and new deletions for each pattern, and the ratio of deletion rates at predicted and other patterns.

## Validation

_None._

## Follow-ups

*If some insect Helitron transposases recognize their transposon’s 5′ end through a modular code…*

### Q1. Do Helitrons switch DNA specificity to escape the nonautonomous copies that borrow their transposase?

Transposons have their own parasites, which may explain why a working enzyme and its target keep changing. Nonautonomous copies drove a *mariner* transposon family extinct [10] in laboratory *Drosophila*, but divergence may offer protection, since even closely related *mariner* elements mobilized one another poorly [11] in vitro. A modular code could ease such divergence, letting a Helitron change one amino acid and one base at a time. Faster change in heavily exploited families could show that this conflict splits transposons into independent lineages.

### Q2. Does the transposase’s code also steer new Helitron copies toward matching repeats in host DNA?

Where a transposon lands determines which genes it affects, and a code could make that predictable. Adeno-associated virus offers a precedent: its Rep protein binds similar four-base repeats in viral and human DNA [12] and favors integration near its binding sites [13]. Helitron transposases that read four-base repeats might likewise dock at matching microsatellites or older copies and insert nearby. An answer could show whether a few amino acids set both which copies move and where they accumulate.

## Data sources

### D1. NCBI genome assemblies

GenBank and RefSeq eukaryote assemblies; 3,899 to fix the rule, 2,773 for the test

- [GCA_977969895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977969895.1/)
- [GCA_964276505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964276505.1/)
- [GCA_963855885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963855885.1/)
- [GCA_964270545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270545.1/)
- [GCA_964187945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187945.1/)
- [GCA_964275215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964275215.1/)
- [GCA_920104075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_920104075.1/)
- [GCA_964338655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964338655.1/)
- [GCA_947579855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947579855.1/)
- [GCA_037576405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037576405.1/)

### D2. HiFi reads, 13 species

One PacBio HiFi run each for 12 insects and one snail, incl. *Bupalus piniaria*

- [ERR15996643](https://www.ebi.ac.uk/ena/browser/view/ERR15996643)
- [ERR12736874](https://www.ebi.ac.uk/ena/browser/view/ERR12736874)
- [ERR15282537](https://www.ebi.ac.uk/ena/browser/view/ERR15282537)
- [SRR26490616](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26490616)
- [SRR20681666](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20681666)
- [ERR14151083](https://www.ebi.ac.uk/ena/browser/view/ERR14151083)
- [ERR13762697](https://www.ebi.ac.uk/ena/browser/view/ERR13762697)
- [ERR15499466](https://www.ebi.ac.uk/ena/browser/view/ERR15499466)
- [ERR13957086](https://www.ebi.ac.uk/ena/browser/view/ERR13957086)
- [ERR15743645](https://www.ebi.ac.uk/ena/browser/view/ERR15743645)
- [ERR14151132](https://www.ebi.ac.uk/ena/browser/view/ERR14151132)
- [ERR13800515](https://www.ebi.ac.uk/ena/browser/view/ERR13800515)
- [SRR31450961](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31450961)

### D3. Erebia disa data

PacBio HiFi, Hi-C, and RNA runs of one male *Erebia disa*, with two haplotype assemblies

- [ERR13660088](https://www.ebi.ac.uk/ena/browser/view/ERR13660088)
- [ERR13670047](https://www.ebi.ac.uk/ena/browser/view/ERR13670047)
- [ERR14986712](https://www.ebi.ac.uk/ena/browser/view/ERR14986712)
- [GCA_964271725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964271725.1/)
- [GCA_964271665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964271665.1/)

### D4. Further species with HiFi runs

HiFi runs of *Erebia bubastis*, *Horisme tersata*, *Sideridis reticulatus*, *Coleophora mayrella*, and *Helicoverpa assulta*, with assemblies of the first three

- [ERR13485744](https://www.ebi.ac.uk/ena/browser/view/ERR13485744)
- [GCA_964270845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270845.1/)
- [GCA_964270625.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270625.1/)
- [ERR13957076](https://www.ebi.ac.uk/ena/browser/view/ERR13957076)
- [GCA_964341575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964341575.1/)
- [GCA_964341595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964341595.1/)
- [ERR15896228](https://www.ebi.ac.uk/ena/browser/view/ERR15896228)
- [GCA_977072245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977072245.1/)
- [GCA_977072255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977072255.1/)
- [ERR15499496](https://www.ebi.ac.uk/ena/browser/view/ERR15499496)
- [ERR12364885](https://www.ebi.ac.uk/ena/browser/view/ERR12364885)

## References

1. Grabundzija et al. 2016, Nature Communications. “A *Helitron* transposon reconstructed from bats reveals a novel mechanism of genome shuffling in eukaryotes.” A reconstructed bat Helitron, *Helraiser*, transposed in human cells, required its left end and N-terminal DNA-binding domain, formed circular intermediates, and mobilized nonautonomous *HelibatN1* and *HelibatN3*. [Link](https://doi.org/10.1038/ncomms10716)
2. Yang & Barbash 2008, Genome Biology. “Abundant and species-specific DINE-1 transposable elements in 12 *Drosophila* genomes.” Surveying *DINE-1* across 12 *Drosophila* genomes, the study described a conserved 5′ block A containing a variable-length GTCY-rich (CCGT)n(CTGT)n microsatellite beside subterminal inverted repeats. [Link](https://doi.org/10.1186/gb-2008-9-2-r39)
3. Coates 2015, BMC Genomics. “Horizontal transfer of a non-autonomous *Helitron* among insect and viral genomes.” Annotated Hel-2 Helitrons across Lepidoptera and insect viruses, finding insect copies carried a variable-length (CTGT)n microsatellite downstream of the 5′ subterminal inverted repeat. [Link](https://doi.org/10.1186/s12864-015-1318-6)
4. Yu et al. 2016, Nucleic Acids Research. “Structures of an all-α protein running along the DNA major groove.” In crystal structures of silkworm FMBP-1, each 23-residue STPR repeat covered four base pairs in the major groove, read mainly by shape. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4856987/)
5. Li et al. 2024, Nucleic Acids Research. “Discovery of numerous novel *Helitron*-like elements in eukaryote genomes using HELIANO.” Surveyed Helitron-like elements across eukaryote genomes with HELIANO and annotated STPR domains in them. [Link](https://doi.org/10.1093/nar/gkae679)
6. Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Showed that two hypervariable residues in each tandem repeat of *Xanthomonas* TAL effectors recognize one DNA base pair, enabling prediction and design of new specificities. [Link](https://doi.org/10.1126/science.1178811)
7. Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” Showed that in *Xanthomonas* TAL effectors a repeat-variable residue pair specifies one target nucleotide per repeat, without apparent context dependence, enabling target prediction. [Link](https://doi.org/10.1126/science.1178817)
8. Hosaka et al. 2017, Nature Communications. “Evolution of sequence-specific anti-silencing systems in *Arabidopsis*.” *Arabidopsis* VANC anti-silencing proteins bind short tandem motifs of their transposons and were proposed to coevolve with them. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5735166/)
9. Argüello-Astorga and Ruiz-Medrano 2001, Archives of Virology. “An iteron-related domain is associated to Motif 1 in the replication proteins of geminiviruses: identification of potential interacting amino acid-base pairs by a comparative approach.” An iteron-related domain is associated to motif 1 in the replication proteins of geminiviruses. [Link](https://doi.org/10.1007/s007050170072)
10. Robillard et al. 2016, Proceedings of the National Academy of Sciences. “Experimental evolution reveals hyperparasitic interactions among transposable elements.” In experimental *Drosophila melanogaster* populations, nonautonomous *mariner* copies hijacked the transposition machinery of active copies and drove the whole family to extinction within 100 generations. [Link](https://doi.org/10.1073/pnas.1524143113)
11. Lampe et al. 2001, Molecular Biology and Evolution. “Loss of Transposase-DNA Interaction May Underlie the Divergence of mariner Family Transposable Elements and the Ability of More than One mariner to Occupy the Same Genome.” In vitro, only very closely related *mariner* elements (about 84% identical) cross-mobilized, and they did so inefficiently, suggesting that minor changes in both transposase and ends might isolate elements functionally. [Link](https://doi.org/10.1093/oxfordjournals.molbev.a003896)
12. Weitzman et al. 1994, Proceedings of the National Academy of Sciences. “Adeno-associated virus (AAV) Rep proteins mediate complex formation between AAV DNA and its integration site in human DNA.” Adeno-associated virus Rep proteins bound a GCTC repeat at the human integration locus and very similar sequences in the viral ends, holding both DNAs in one complex. [Link](https://doi.org/10.1073/pnas.91.13.5808)
13. Hüser et al. 2010, PLoS Pathogens. “Integration Preferences of Wildtype AAV-2 for Consensus Rep-Binding Sites at Numerous Loci in the Human Genome.” Adeno-associated virus type 2 insertions were enriched near consensus Rep-binding sites at numerous human loci, whereas vectors lacking Rep integrated randomly. [Link](https://doi.org/10.1371/journal.ppat.1000985)

## Related conjectures

- [133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats](../../02-gene-editors/133-tal-like-repeats-in-plankton-mobile-genes/conjecture.md)
- [23. Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat](../../02-gene-editors/023-wolbachia-family-repeat-code/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/135

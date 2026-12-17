---
id: 288
title: "The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Archaea", "RNA editing", "RNA processing", "RNA-guided systems", "Code and translation", "CRISPR", "RNA editing and modification", "Splicing and RNA processing", "Genetic code and translation", "tRNA", "Introns and inteins", "Guide RNAs", "Modified bases", "RNA biology", "Archaeal genomics", "tRNA introns", "kink-turn", "pseudouridine", "Archaea, mostly DPANN and Thermoproteota", "Microbes", "Genes and RNA", "Evolution", "Genomes"]
related: [69, 175, 202, 201]
version: 1
released_at: "2026-12-17T16:21:54Z"
source: "https://conjectures.claude.com/genome-gazing/288"
---

# 288. The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor

## Teaser

In 101 archaeal genera, the intron is predicted to form a guide-like hairpin and can pair with the tRNA beside the anticodon’s central uridine.

## Significance if true

H/ACA guide RNAs direct the enzyme Cbf5 to convert selected uridines in other RNAs to pseudouridine. Although some tRNA introns guide a different modification, ribose methylation, no tRNA intron is known to act as an H/ACA guide. If the conjecture is correct, the tyrosine tRNA intron of certain archaea would play this role by directing Cbf5 to the anticodon, so one gene would supply both guide and target. Introns would thus guide more than one kind of modification in their host tRNAs.

## Summary

Archaeal H/ACA guides are hairpins that contain a sharp bend, called a kink-turn, and typically pair with their target RNA on both sides of the selected uridine [1][2]. In *Sulfolobus islandicus*, a freestanding H/ACA guide targets uridine 35 (U35) in the anticodon of tRNA-Tyr [3]. A census of tRNA introns from one genome per archaeal genus now reveals a simpler, guide-like motif: a predicted kink-turn hairpin followed by a short stretch that can pair with the tRNA on one side of U35. This motif occurs in the tRNA-Tyr introns of 101 of 1,355 genera, but in only 10 of 16,052 introns of other tRNAs. The hairpin’s predicted stem, which stays paired as its sequence evolves, places the kink-turn eight nucleotides from the pairing stretch, as in active *Pyrococcus abyssi* guides [1]. With these features, the hairpin may act as an H/ACA guide that directs Cbf5 to U35 of its own tRNA precursor (Fig. 1a).

![Two rows compare Sulfolobus islandicus, where a guide RNA from a separate gene directs Cbf5 to U35 of tRNA-Tyr, with archaea in which a predicted hairpin in the tRNA's own intron may do so, above bar charts showing that this motif is rare in other tRNA introns and favors an eight-nucleotide spacing.](figures/figure.svg)

**Fig. 1.** The tRNA-Tyr intron of some archaea may guide pseudouridylation of its own precursor (pre-tRNA). (a) In *Sulfolobus islandicus*, a freestanding H/ACA guide RNA from a separate gene directs the enzyme Cbf5 to convert uridine 35 (U35) to pseudouridine (Ψ35). The intron may direct Cbf5 through a guide-like motif, a predicted hairpin with a kink-turn (sharp bend) followed by a stretch that can pair on only one side of U35. Dashes mark predicted or proposed features. (b) The motif occurs in tRNA-Tyr introns of 101 of 1,355 genera (7.5%), compared with 10 of 16,052 control introns from other tRNAs. Splicing remains a strong rival explanation for the motif. (c) Among 3,067 tRNA-Tyr introns from more recently released genomes, 174 have eight nucleotides (nt) between the predicted kink-turn and the pairing stretch, as in active *Pyrococcus abyssi* guides, whereas no other spacing (control) occurs in more than 21 introns.

## Outcome

_None._

## Evidence

### E1. In genomes of 101 archaeal genera, the tRNA-Tyr intron contains a predicted guide-like motif that is rare in other tRNA introns.

In a census of archaea, the tRNA introns of one genome per genus were searched for a two-part motif. The first part is a predicted hairpin whose stem contains the two G·A pairs typical of a kink-turn and ends eight nucleotides downstream of them. The second part, the pairing stretch, begins where the stem ends and can form five base pairs with exon nucleotides 30–34, which lie just before U35 in the anticodon arm. The complete motif occurred in the tRNA-Tyr introns of 101 of 1,355 genera, compared with only 10 of 16,052 introns of other tRNAs (Fig. 1b). The eight-nucleotide spacing between kink-turn and stretch recurred in more recently released genomes, whose introns may partly repeat those of the census. Among 3,067 distinct tRNA-Tyr introns from these genomes, 174 had the stretch at this spacing, whereas no other spacing occurred in more than 21 (Fig. 1c). The predicted kink-turn thus lies at one preferred distance from a sequence that can pair beside U35. Stretches away from the splice site were tested further. Between related introns not selected for the motif, a stretch beginning 11 or more nucleotides from the intron end was 87% identical, compared with 73% for other non-stem nucleotides (30 families). Among newer tRNA-Tyr genes less than 85% identical to any in GTDB R232, the motif occurred away from the splice site in 30 of 183 family-level groups, compared with a mean of 5.3 in shuffles that preserve every predicted helix.

**Limitations.** The motif could instead serve splicing, because its pairing stretch often lies at the splice site. Between related introns, changes in the stretch preserved pairing at about chance level (53 of 108, versus 50 expected).

- **Data:** GTDB R232 (D1); GenBank and RefSeq archaea (D3)
- **Inputs:** The census used the best genome of each genus among 9,499 of the 10,122 archaeal representatives in the Genome Taxonomy Database (GTDB R232, genomes to September 2025). Other tRNAs were represented by one intron per tRNA type and genus. The more recent set comprised 33,025 archaeal GenBank and RefSeq genomes dated September 2025 to December 2026, with at most three per named species.
- **Method:** A custom program searched each intron for a predicted kink-turn stem followed by a five-pair stretch at the eight-nucleotide spacing. For stretches at the splice site, taxonomic class and exact position were counted separately, under a looser definition that allowed a one-nucleotide shift in the stem. Covariation was scored by pairing each stretch of four or more pairs with its own exon and with the consensus exon sequence. The more recent genomes were searched with rule-based tRNA detection and a fixed definition of the motif. Conservation was scored between two related introns (60–90% identical) at the columns marked by a third intron with the motif, and averaged by family. Each newer gene was shuffled 1,000 times with every nucleotide paired in its predicted fold, every five-pair stretch and the last ten nucleotides held in place. Thresholds for the census, for covariation and for these shuffles were specified in advance.
- **Outputs:** Presence of the motif was recorded by genus and tRNA. Each genus with the motif was scored for the position of its stretch relative to the splice site and for the exon that the stretch favored.

### E2. Sequences of tRNA-Tyr introns contain the motif more often than shuffled versions with the same structure, and the predicted stem shows covariation.

Because the motif could be a by-product of the bulge-helix-bulge structure used in splicing, tRNA-Tyr introns were compared with shuffled versions that preserve this structure. This test used fewer genomes and required only four of the motif’s five base pairs with the exon, so its counts are not comparable with those of the census. Real introns contained the motif in 78 of 971 genera, nearly all in the phyla Nanobdellota and Thermoproteota, whereas shuffled introns contained it in a mean of 3.0 genera (Fig. 2a). The excess was still 14-fold when the shuffles preserved the whole predicted fold, but it narrowed to 4.7-fold under stricter shuffles that preserved the sequence of every helix (Fig. 2a). Covariation provided a second test, because a true stem should stay paired as its sequence changes. Each of seven stem positions was examined in introns that matched the rest of the motif. Six positions were paired in nearly all of the taxonomic families represented (at least 40 of 44–46), but in only about half of the families after permutation (*P* = 0.0005; Fig. 2b). Likewise, the stems of sister genera differed by compensatory double substitutions more often than permutation predicted (*P* = 0.0025). Both patterns support the predicted stem.

![Two bar charts, under small drawings of the intron motif and of an example stem pair that changes from G–C to A–U, show that real tRNA-Tyr introns contain the motif in 78 of 971 archaeal genera against means of 3.0, 5.6 and 16.7 for three shuffled controls, and that six of seven predicted stem positions are paired in at least 40 of 44–46 families against about half after permutation.](figures/ev-shuffles-chart.svg)

**Fig. 2.** Archaeal tRNA-Tyr introns are enriched for a motif comprising a predicted kink-turn hairpin and an exon-pairing stretch. (a) Real introns contain the motif (at least four of five exon base pairs) in 78 of 971 genera, compared with means of 3.0, 5.6, and 16.7 for shuffled controls preserving the bulge-helix-bulge splicing structure, whole predicted fold, or helix sequences, respectively. (b) The predicted stem shows covariation, staying paired as its sequence changes. Six of seven positions are each paired in at least 40 of 44–46 taxonomic families (lower bound plotted), compared with about half in the permuted control, which estimates chance pairing. Lettered bases are examples.

**Limitations.** The motif’s enrichment partly reflects RNA folding and possibly shared ancestry. With four of five exon base pairs required, tRNA-Trp introns matched the motif, at their most frequent spacing, about as often as tRNA-Tyr introns.

- **Data:** GTDB R232 (D1); NCBI genome assemblies
- **Inputs:** The analysis used one NCBI assembly for each of 1,958 of the 2,669 archaeal genera in GTDB R232. With one intron taken per genus and anticodon, these supplied 1,034 tRNA-Tyr introns, 1,110 tRNA-Trp introns and 12,661 control introns of other tRNAs, all at position 37/38 and 12–150 nucleotides long. Excluding the 63 tRNA-Tyr introns inspected to design the search left 971.
- **Method:** Infernal 1.1.5 identified tRNAs (tRNAscan-SE 2.0.12 archaeal model, score ≥25), and ViennaRNA 2.7.2 folded each intron with its anticodon arm. A custom program required 5′ GA opposite 3′ NNNGA, at least six of seven stem pairs and at least four pairs with nucleotides 30–34. Each shuffle was run 100 times (100 and 300 in the two recounts that gave the family-level threefold excess), and the stricter shuffles rearranged only loop nucleotides. Each stem pair was tested in one intron per family, selected for a five-pair stretch and for five or more of the other six stem pairs. One-sided tests used 2,000 permutations for stem pairs (minimum *P* = 0.0005) and 400 for sister genera (minimum *P* = 0.0025). The spacing and the tenfold threshold were specified in advance, whereas the definition of the motif, the stricter shuffles and the splice-site subset were exploratory.
- **Outputs:** Observed and mean shuffled counts were recorded by genus and by family, and base pairing was recorded for each stem position.

### E3. Predicted RNA folds show that the hairpin matches active *Pyrococcus abyssi* H/ACA guides in stem length but usually lacks their second guide arm and ACA box.

The predicted hairpin resembles known H/ACA guides in two respects. First, its two G·A pairs and eight-nucleotide spacing give the stem a length of ten positions, as in 14 of 15 active guide folds in a study of *Pyrococcus abyssi* [1], which also described an H/ACA-like motif in a tRNA-Pro gene without identifying a target. Second, the hairpin appears to leave its proposed target, U35, unpaired, as a guide must. The only evidence for this is that the hairpin usually placed a nonpairing base opposite U35 (U in 30 of 60 introns and C in 14). The structure that the intron forms for splicing, by contrast, nearly always placed a potential partner there (G or A in 926 of 971 introns). In two other respects, however, the hairpin is usually simpler than canonical guides, which have two guide arms, one to pair on each side of the target, and end in an ACA box. Most introns had room for only one arm, the pairing stretch, and most hairpins lacked the box. Similarly reduced guides nevertheless occur in *Pyrobaculum* [2], and four *Sulfolobus islandicus* guides that lack the box are active [3].

**Limitations.** A guide-like hairpin could instead contribute to RNA stability, splicing or enzyme recognition. U35 appeared modified in a species with only a predicted freestanding guide, so the hairpin may not be needed.

- **Data:** Archaeal tRNA intron sequences; Published guide RNA structures
- **Inputs:** The comparison used intron hairpins from 298 genera, 15 published active (productive) guide folds from *Pyrococcus abyssi* [1] and predicted freestanding U35 guides from 77 Sulfolobales species. Bases opposite U35 came from the 971 tRNA-Tyr introns of the shuffle test, 60 of which had the motif with a five-pair stretch. Public RNA libraries (SRA SRP552157, SRP552185) came from *Pyrodictium abyssi*, whose variant hairpin falls outside the definition of the motif, and from *Sulfolobus acidocaldarius*, which lacks the hairpin but has a predicted freestanding guide.
- **Method:** Stem length was counted with both G·A pairs included and compared with that of the published guides [1]. The base just before the pairing stretch was taken to lie opposite U35, and U and C were treated as nonpairing. Pseudouridine 35 in unspliced precursors was inferred from the RNA libraries in an exploratory analysis. In *Pyrodictium abyssi*, intron read depth relative to exons was compared with the median for other tRNA introns.
- **Outputs:** The second guide arm was recorded by genus, the base opposite U35 was recorded by intron, and the spacing of freestanding guides was recorded by species, each in a separate set.

### E4. Gene searches show that archaea with the motif usually encode Cbf5 but also an apparently intact Pus7, an enzyme that could modify U35 without a guide.

Cbf5, the pseudouridine synthase that the hairpin would need in order to act as a guide, was found in 446 of the 483 genomes with the motif, here defined more loosely to allow a one-nucleotide shift in the stem. However, a second synthase, Pus7, can also make pseudouridine 35. This activity is deficient in the Sulfolobales that use a freestanding guide for U35 [1][4], but the Pus7 sequence suggested such a deficiency in only 9 of 294 genera with the motif. The enzyme appeared intact in 224 of the 294, about the same share as in other archaeal genera, and was not found or could not be classified in the rest. In most genera with the motif, Pus7 might therefore modify U35 whether or not the hairpin is a guide.

**Limitations.** Pus7 or a freestanding guide, not the hairpin, remains the default explanation for pseudouridine 35. Pus7 appeared deficient in far fewer motif-bearing genera than the expected half, although a failed Pus7 control invalidates this test.

- **Data:** Archaeal genome assemblies; Protein sequences
- **Inputs:** Cbf5 and Gar1 were sought in 483 genomes with the motif, and Pus7 was examined in 294 genera with the motif and 1,499 other genera.
- **Method:** The motif was identified under the looser definition throughout. For the Pus7 analysis, a genus was counted as having the motif if at least half of its genomes contained it. Pus7 was classified as apparently intact or deficient from one residue, by an exploratory rule chosen after the sequences had been inspected.
- **Outputs:** Detection of Cbf5 and Gar1 was recorded by genome, and Pus7 status was recorded by genus.

## Validation

_None._

## Follow-ups

*If the tyrosine tRNA intron of some archaea guides pseudouridylation of its own precursor…*

### Q1. Does Cbf5 hold the precursor back from splicing until uridine 35 has become pseudouridine?

A built-in guide could double as quality control, keeping unmodified tRNAs out of translation. The tyrosine intron’s guide sequence often lies at the splice site, and in euryarchaeal tryptophan tRNA precursors, a fold proposed for self-guided methylation excludes the splicing fold [5]. Because *Pyrococcus furiosus* Cbf5 complexes release their target once pseudouridine forms [6], the tyrosine guide might block splicing until then. Finding such a checkpoint could explain why the guide usually coexists with Pus7, an enzyme that can make this modification unaided.

### Q2. Did the freestanding uridine 35 guide of *Sulfolobus* begin as a tRNA intron?

New guide RNAs could evolve from archaeal tRNA introns, which already pair with their exons for splicing. The excised tryptophan tRNA intron of *Haloferax volcanii* still guides methylation [7] in vitro. In Thermoproteales archaea, introns appear to have moved between tRNA genes [8]. A relocated tyrosine intron might keep working even with one guide arm, since many putative *Pyrobaculum* guides also lack a second arm [2]. The answer could trace a path from ordinary intron to built-in guide to independent gene.

## Data sources

### D1. GTDB R232

Genome Taxonomy Database archaeal species representatives and taxonomy, released 2026-04-15 (genomes to September 2025)

### D2. Motif-carrying genome assemblies

NCBI GenBank and RefSeq assemblies of 78 archaeal genera with the motif in the 971-genus test

- [GCA_011041895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011041895.1/)
- [GCA_025058215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025058215.1/)
- [GCA_043812455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043812455.1/)
- [GCA_046704905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046704905.1/)
- [GCA_963845175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963845175.1/)
- [GCA_038897715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038897715.1/)
- [GCA_964502785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964502785.1/)
- [GCA_964632045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964632045.1/)
- [GCA_964531355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964531355.1/)
- [GCA_964561995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964561995.1/)
- [GCA_964481835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964481835.1/)
- [GCA_964372205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964372205.1/)
- [GCA_038828875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038828875.1/)
- [GCA_964540015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964540015.1/)
- [GCA_043826105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043826105.1/)
- [GCA_964406965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964406965.1/)
- [GCA_964627005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964627005.1/)
- [GCA_015520265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015520265.1/)
- [GCA_029637525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029637525.1/)
- [GCA_017857595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017857595.1/)
- [GCF_051933805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_051933805.1/)
- [GCA_024707015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024707015.1/)
- [GCA_021162845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021162845.1/)
- [GCA_025061115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025061115.1/)
- [GCA_038727515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038727515.1/)
- [GCA_964472575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964472575.1/)
- [GCA_040514325.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040514325.1/)
- [GCA_043803105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043803105.1/)
- [GCA_047602885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047602885.1/)
- [GCA_964576505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964576505.1/)
- [GCA_015662475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015662475.1/)
- [GCA_964464955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964464955.1/)
- [GCA_964640255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964640255.1/)
- [GCA_964529905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964529905.1/)
- [GCA_038883995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038883995.1/)
- [GCA_964354685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964354685.1/)
- [GCA_964544335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964544335.1/)
- [GCA_964611985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964611985.1/)
- [GCA_964645415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964645415.1/)
- [GCA_038849525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038849525.1/)
- [GCA_964615085.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964615085.1/)
- [GCA_964466845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964466845.1/)
- [GCA_964570335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964570335.1/)
- [GCA_964615385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964615385.1/)
- [GCA_013153145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013153145.1/)
- [GCA_964550525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964550525.1/)
- [GCA_964580745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964580745.1/)
- [GCA_029258885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029258885.1/)
- [GCA_964455655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964455655.1/)
- [GCA_964578345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964578345.1/)
- [GCA_964359945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964359945.1/)
- [GCA_964517845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964517845.1/)
- [GCF_000092465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000092465.1/)
- [GCA_038884615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038884615.1/)
- [GCA_964438385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964438385.1/)
- [GCA_964390375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964390375.1/)
- [GCA_036481345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036481345.1/)
- [GCA_964361585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964361585.1/)
- [GCA_964362035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964362035.1/)
- [GCA_964504135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964504135.1/)
- [GCA_964491045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964491045.1/)
- [GCA_029258915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029258915.1/)
- [GCA_964625205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964625205.1/)
- [GCA_964626365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964626365.1/)
- [GCA_964432865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964432865.1/)
- [GCA_964559675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964559675.1/)
- [GCF_001462395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001462395.1/)
- [GCA_964434685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964434685.1/)
- [GCA_038870935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038870935.1/)
- [GCA_964497015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964497015.1/)
- [GCA_964589485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964589485.1/)
- [GCA_964593285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964593285.1/)
- [GCA_041649755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041649755.1/)
- [GCA_964613695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964613695.1/)
- [GCA_038046365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038046365.1/)
- [GCA_043813525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043813525.1/)
- [GCA_964344285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964344285.1/)
- [GCA_964464055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964464055.1/)

### D3. GenBank and RefSeq archaea

33,025 public archaeal genome assemblies dated 2025-09-03 to 2026-12-03, scanned with a fixed detector

### D4. tRNAscan-SE archaeal model

Archaeal tRNA covariance model of tRNAscan-SE 2.0.12, used to call tRNAs and introns

## References

1. Toffano-Nioche et al. 2015, Nucleic Acids Research. “Revisiting the structure/function relationships of H/ACA(-like) RNAs: a unified model for Euryarchaea and Crenarchaea.” Productive *Pyrococcus abyssi* H/ACA folds required a 10-bp GA stem, Sulfolobales U35 tRNA modification relied on guide RNAs, and an H/ACA-like motif lay within a tRNA-Pro gene. [Link](https://doi.org/10.1093/nar/gkv756)
2. Bernick et al. 2012, RNA. “Discovery of *Pyrobaculum* small RNA families with atypical pseudouridine guide RNA features.” Ten *Pyrobaculum* pseudouridine guide sRNA families formed kink-turn-interrupted single hairpins; half lacked the 3′ ACA and many carried only a single 3′ guide region. [Link](https://doi.org/10.1261/rna.031385.111)
3. Li et al. 2024, Nucleic Acids Research. “Landscape of RNA pseudouridylation in archaeon *Sulfolobus islandicus*.” In *Sulfolobus islandicus*, deleting the H/ACA RNA sR115 abolished pseudouridine 35 in tRNA-Tyr, and the reconstituted guide complex made it in vitro. [Link](https://doi.org/10.1093/nar/gkae096)
4. Muller et al. 2009, Nucleic Acids Research. “Deficiency of the tRNATyr:Ψ35-synthase aPus7 in Archaea of the Sulfolobales order might be rescued by the H/ACA sRNA-guided machinery.” H/ACA RNAs that might guide pseudouridine 35 of pre-tRNA-Tyr were predicted in four Sulfolobales species and *Aeropyrum pernix*, and the reconstituted *Sulfolobus solfataricus* guide complex was active in vitro. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2651775/)
5. Bortolin 2003, Nucleic Acids Research. “In vitro RNP assembly and methylation guide activity of an unusual box C/D RNA, cis-acting archaeal pre-tRNATrp.” In euryarchaeal tryptophan tRNA precursors, a fold proposed for self-guided methylation excluded the splicing fold, and footprinting suggested that protein binding might switch the RNA to its methylation fold. [Link](https://doi.org/10.1093/nar/gkg860)
6. Wang et al. 2015, Nucleic Acids Research. “Accurate placement of substrate RNA by Gar1 in H/ACA RNA-guided pseudouridylation.” In *Pyrococcus furiosus* H/ACA complexes, pseudouridine formation led the partner protein Gar1 to pull out a Cbf5 loop that positions the target, promoting release of the modified RNA. [Link](https://doi.org/10.1093/nar/gkv757)
7. Singh et al. 2004, Journal of Biological Chemistry. “Sequential 2′-O-Methylation of Archaeal Pre-tRNATrp Nucleotides Is Guided by the Intron-encoded but trans-Acting Box C/D Ribonucleoprotein of Pre-tRNA.” In vitro, the *Haloferax volcanii* tryptophan tRNA intron guided methylation of separate precursor molecules, either from within another precursor or after excision. [Link](https://doi.org/10.1074/jbc.m408868200)
8. Fujishima et al. 2010, Molecular Biology and Evolution. “Large-Scale tRNA Intron Transposition in the Archaeal Order Thermoproteales Represents a Novel Mechanism of Intron Gain.” Comparison of 286 tRNA introns in seven Thermoproteales species indicated that introns had moved between tRNA genes at least seven times. [Link](https://doi.org/10.1093/molbev/msq111)

## Related conjectures

- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)
- [175. Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing](../../03-splicing/175-u6-like-elements-inside-introns/conjecture.md)
- [202. Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme](../../03-splicing/202-inserts-in-phage-trna-genes/conjecture.md)
- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/288

---
id: 262
title: "A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Invertebrates", "Vertebrates", "Chromosome biology", "Mobile elements", "Mobile genetic elements", "Transposons", "Chromosomes", "Chromatin biology", "Transposon biology", "nucleosome positioning", "DNA transposons", "terminal inverted repeats", "Kolobok DNA transposons", "Sola1 DNA transposons of animals, diatoms, and oomycetes", "Animals", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "Structures"]
related: [319, 135, 178, 192]
version: 1
released_at: "2026-12-17T16:21:35Z"
source: "https://conjectures.claude.com/genome-gazing/262"
---

# 262. A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence

## Teaser

In most animal Sola1 families, the two transposon ends carry different conserved sequences that lie kilobases apart but may together form one nucleosome-positioning sequence.

## Significance if true

Distant DNA sites can be brought together by base pairing, sequence-specific proteins, or loop extrusion. Histones, by contrast, normally package DNA locally, with each octamer wrapping one continuous stretch into a nucleosome. If the conjecture is correct, one histone octamer would instead wrap two stretches that lie kilobases apart in the cut-and-paste transposon Sola1, holding the ends of the element together during transposition. The proteins that package DNA could thus also let distant sites recognize each other.

## Summary

In vitro, one histone octamer can join two separate fragments of a synthetic nucleosome-positioning sequence [1], and nucleosomes inside the rice transposon *mPing* have been proposed to draw its ends together [2]. Animal genome assemblies now show that the widespread Sola1 transposons [3] usually carry two different conserved sequences, one at each end (Fig. 1a). Sequence profiles trained on Sola1 found this pair in 1,317 of 2,068 animal Sola1 families, whereas only 11 had the same sequence at both ends (Fig. 1b). When pooled across families, the two sequences resemble a long and a short part of one nucleosome-positioning sequence. These parts have shifted or duplicated together in several lineages, and their nucleotides covary where the parts would touch on a nucleosome. In Sola1, and perhaps in some Kolobok transposons that also carry both parts, a single octamer may thus bind a split positioning sequence and bring the two transposon ends together (Fig. 1a).

![A histone octamer usually wraps one continuous stretch of DNA but is proposed to wrap a long and a short part from opposite ends of the Sola1 transposon, holding the ends together and looping out the kilobases between them, while bars show one long and one short part in most animal Sola1 families, with a weaker contrast from a profile trained without Sola1, and the strict layout in 42% of Sola1 families against 0.03% of control families.](figures/figure.svg)

**Fig. 1.** One histone octamer may bridge the two ends of animal Sola1 transposons. (a) An octamer usually wraps one continuous DNA stretch. Sola1 ends, pooled across families, resemble a long and a short part of one nucleosome-positioning sequence and may share an octamer (dashed) that would hold them together, although chromatin contact maps have not shown this bridge. (b) Among 2,068 animal Sola1 families, sequence profiles trained on Sola1 found a different part at each end in 1,317 and the same part twice in 11. A profile trained without Sola1, on satellite repeats and other transposons, gave a weaker contrast (263 vs. 92 families). (c) A stricter search with Sola1-trained profiles required both parts to lie equally far from their respective transposon termini. It found this layout in 1,151 of 2,760 eukaryotic Sola1 families (42%) and in 7 of 21,377 families (0.03%) of control transposons, which belong to four other superfamilies with asymmetric ends (hAT, P, piggyBac, and Transib).

## Outcome

_None._

## Evidence

### E1. Genome assemblies show that most animal Sola1 families have two different end sequences that, when pooled across families, resemble two parts of one nucleosome-positioning sequence.

The pooled ends of 400 insect Sola1 families were compared with a 147-bp nucleosome-positioning sequence derived from satellite repeats and from other transposons. One end resembled the first 23–32 bp of this sequence, whereas the other resembled about 90 bp of the remainder (correlations of 0.39–0.79; Fig. 2a). Fitting both ends to the whole sequence defined a 33-bp short part and a 114-bp long part. Individual animal Sola1 families were then searched for these parts with sequence profiles trained on Sola1. Of 2,068 families, 1,317 had a different part at each end, whereas only 11 had the same part twice (Fig. 2b). The contrast was weaker with an independent profile, trained without Sola1 (different parts in 263 families, the same part in 92; Fig. 1b). The two parts also occupied consistent positions and, at their fitted lengths, lay equally far from their respective transposon termini (usually 35–36 bp). A stricter search with Sola1-trained profiles found this arrangement in 1,151 of 2,760 eukaryotic Sola1 families (1,137 of 2,205 in animals and 14 of 555 in other eukaryotes). By comparison, four other superfamilies with asymmetric ends (hAT, P, piggyBac, and Transib) showed the arrangement in only 7 of 21,377 families (Figs. 1c, 2b). It also appeared in 14 of 16,898 Tc1, 3 of 2,141 mariner, and 17 of 11,718 unclassified families; several of these matches have 4-bp target site duplications, as Sola1 does. Three families labeled Zator that showed the arrangement match the Sola1 transposase domain better and are probably Sola1. Another superfamily, Kolobok [4], carried both parts in 342 families, but always at unequal distances from the termini.

![A map links the two ends of a Sola1 transposon to 33-bp and 114-bp parts of a nucleosome-positioning sequence, and bars show different parts in 64% of animal Sola1 families against 0.5% with the same part twice, and both parts equally far from the termini in 42% of eukaryotic Sola1 families against 0.03% of control families.](figures/ev-ends-chart.svg)

**Fig. 2.** Most animal Sola1 transposon families have two different ends. (a) Pooled insect Sola1 ends resemble short and long parts of one 147-bp nucleosome-positioning sequence. (b) Left, Sola1-trained sequence profiles detected different parts at the two ends in 1,317 of 2,068 animal families and the same part twice in 11. A profile trained without Sola1 gave a weaker contrast (263 vs. 92, not plotted). Right, a stricter search found the full layout (both parts equally far from their termini) in 1,151 of 2,760 eukaryotic Sola1 families and in 7 of 21,377 families from control superfamilies with asymmetric ends (hAT, P, piggyBac, and Transib).

**Limitations.** The two end sequences could instead be distinct transposase binding sites. The independent profile that tests the nucleosome-positioning pattern found different parts in only 74% of families matched at both ends, below the 80% expected.

- **Data:** Public genome assemblies; GTDB r232 genomes; public metagenome contigs
- **Inputs:** Public genome assemblies supplied three sets of Sola1 families: 400 from insects for pooling, 2,068 from animals for counting parts, and 2,760 from eukaryotes for comparison with other superfamilies.
- **Method:** Animal Sola1 families were identified by their terminal inverted repeats, target site duplications, and transposase domain. A custom program scored their ends with first-order position-specific profiles, which started from the positioning sequence and were trained on Sola1 with fivefold cross-validation by genus. The independent profile was built from satellite repeats and other superfamilies, and its threshold (different parts in 80% of families that matched at both ends) was preset. The stricter search used profiles trained on all animal Sola1 families, with cutoffs of 10 bits for the short part and 12 bits for the long part. It also required the two parts to be in register, meaning that their distances from the termini, at the fitted lengths, agreed within 2 bp. Every family was counted; the 1,151 Sola1 families in register came from 392 genera.
- **Outputs:** The pooled ends gave correlations (r) with the positioning sequence for four segments of the long part. In each family, each end was assigned the long part, the short part, or neither.

### E2. Genome comparisons show that the two parts have shifted or duplicated together in several lineages and covary at a predicted nucleosome contact.

To test whether the two parts shift together during evolution, their distances from the Sola1 termini were measured in animal, protist, and fungal genomes. In echinoderms, both parts had shifted inward by one helical turn of DNA in 110 Sola1 families (counted as one evolutionary event), whereas only 8 families had unequal shifts. Likewise, both parts were duplicated in oomycetes and in one Sola1 clade found mainly in animals. In addition, the distance between the parts was largely constant in the shortest nonautonomous elements, where the pair spanned 172–180 bp in 69 of 105 families. Nucleotide covariation was examined next, because a shared octamer would bring the short part into contact with one stretch of the long part, on the adjacent turn of nucleosomal DNA. Across a phylogeny of 596 insect Sola1 families, the short part covaried most strongly with this stretch, among 183 positions tested along the opposite transposon end (z = 3.7). A second analysis slid one part along the other and scored covariation at 2,639 placements. The placement expected on a nucleosome ranked first in two larger Sola1 sets and in Kolobok families selected for carrying both parts (z = 4.1–5.4). Together, these results suggest that the parts are spatially linked.

**Limitations.** A nonhistone protein that binds both transposon ends could instead couple the two parts, as a transcription factor dimer couples nucleosomal DNA turns in vitro [5]. The short part moved alone in five of its eight shifts between sister lineages.

- **Data:** Public genome assemblies; Diatom and oomycete assemblies (D7)
- **Inputs:** Shifts and duplications were sought in 927 assemblies of protists (including diatoms and oomycetes), fungi, sponges, and echinoderms and in Sola1 families from 517 animal assemblies. The shortest non-autonomous elements were those in which the parts and the DNA between them spanned less than 260 bp. The first covariation analysis drew on 131 insect assemblies, and the second used two Sola1 sets (4,329 and 23,764 families) and 1,589 Kolobok families.
- **Method:** A custom program located each part separately, and shifts were compared between sister lineages on a transposase phylogeny. In both analyses, covariation was scored by independent contrasts, using nucleotide couplings learned from unsplit positioning sequences outside Sola1 (possibly including Kolobok sequences in the second). The first analysis used a transposase phylogeny and took the contact position from an exploratory analysis of other genomes. Its rules, including removal of near-identical families, were fixed after an initial test of 609 families (preset threshold, z = 3) and before the 596 families were examined. The second analysis used preset thresholds and trees built from nucleotides outside the positions covered by the learned couplings.
- **Outputs:** The analyses gave the shifts and duplications in each lineage, the span of each short non-autonomous family, and a covariation z-score for each placement.

### E3. Published reconstitutions show that one octamer can hold two fragments of synthetic DNA, but structure predictions do not clearly support such a particle for Sola1.

In published work, a histone octamer was assembled on only 112 bp of the synthetic 601 positioning sequence. This particle captured the remaining 33 bp as a separate fragment and then migrated in gels like a whole nucleosome [1]. A nucleosome made from the same two fragments also protected both from exonuclease III and has been crystallized [6]. Joining two DNA molecules in this way needs only one octamer, unlike the in vitro association of whole nucleosomes that carry identical sequences [7]. In new structure predictions, the co-folding program OpenDDE reproduced the two-fragment nucleosome in all five models. The outcome was less clear when a human octamer was modeled with the two natural ends of a sponge, zebrafish, or beetle Sola1 element. The short part took its proposed position and orientation in 5 of 15 such models, compared with 3 of 30 controls with shuffled or reversed parts (*P* = 0.07). Both parts were placed together in only 3 of 15 models, all of the beetle element, compared with 1 of 30 controls. A two-part nucleosome is therefore physically possible with synthetic DNA but remains hypothetical for Sola1.

**Limitations.** One Sola1 end could wrap an octamer alone because its long part adjoins more transposon DNA. Even the Sola1 models that placed the short part as proposed had many clashes between DNA atoms.

- **Data:** 601 sequence experiments; Public genome assemblies; Predicted protein structure models
- **Inputs:** The published experiments used 601 fragments of 112 and 33 bp [1]. The predictions used a human histone octamer and the ends of Sola1 elements from the sponge *Terpios hoshinota* (JBMBYB010001155.1), zebrafish (CP137041.2), and the beetle *Tetropium* (OZ060250.1).
- **Method:** The published particles were detected by their mobility in gels [1]. In an exploratory analysis, complexes of the octamer with natural, shuffled, or reversed parts were predicted with OpenDDE and ESMFold2. The position of the short part was scored at three histone contact sites, in windows of 8–12 bp that were chosen post hoc. Natural and control parts were compared by a one-sided Fisher’s exact test.
- **Outputs:** Each model gave the position and orientation of the parts and the number of clashing DNA atom pairs.

### E4. In most chromatin datasets, the Sola1 parts do not strongly position separate nucleosomes, but contact maps do not show a shared nucleosome either.

To test for a separate nucleosome on each part, fragments of nucleosome length were counted in seven sets of zebrafish and insect CUT&RUN or ChIP libraries. Fragments centered on the predicted nucleosome were enriched 3.8-fold at whole, unsplit positioning sequences. By contrast, they were enriched only 1.3-fold at the long part and 1.4-fold at the short part (Fig. 3a). To test for a shared nucleosome, chromatin contact maps were searched for an excess of ligations between the two parts. Zebrafish Micro-C did not show such an excess, nor did pooled Micro-C and nuclease Hi-C from a comb jelly, a moth, and a beetle (199 ligations observed compared with 228 expected; Fig. 3b). Because the shared nucleosome is proposed to form during transposition, Sola1 excision was also examined. In the butterfly *Lysandra coridon*, Hi-C revealed excised, circularized copies of a family with both parts. However, a family lacking the short part also yielded such copies, albeit in fewer individuals (*P* = 0.07). In a gastrotrich, a microscopic aquatic animal, even a family with neither part is excised. Excision and circularization therefore do not require both parts.

![Under drawings of separate and shared nucleosomes, bars show nucleosome-length fragments enriched 3.8-fold at whole positioning sequences but only 1.3-fold and 1.4-fold at the long and short Sola1 parts, and 199 ligations between the parts against 228 expected from neighboring windows.](figures/ev-chromatin-chart.svg)

**Fig. 3.** The long and short parts of the Sola1 transposon’s putative nucleosome-positioning sequence show little sign of separate or shared nucleosomes. (a) Enrichment is the ratio of observed to expected nucleosome-length fragments centered on predicted nucleosomes. Across seven zebrafish and insect datasets, enrichment was 3.8-fold at whole, unsplit positioning sequences (control), 1.3-fold at the long part, and 1.4-fold at the short part (2-fold in two datasets). (b) Chromatin contact maps count ligations between DNA segments that lie close together. A shared nucleosome should increase ligations between the parts, but pooled comb jelly, moth, and beetle maps showed 199, compared with 228 expected from neighboring windows.

**Limitations.** Contact maps could miss a transient bridge because the mapped samples have no known Sola1 activity. The short Sola1 part reached twofold fragment enrichment, the level indicating a separate nucleosome, in two of seven datasets.

- **Data:** CUT&RUN/ChIP sequencing runs; Micro-C chromatin data; Reference genome assemblies (D6)
- **Inputs:** CUT&RUN or ChIP libraries came from zebrafish (112 runs, assembly GCA_033170195.3), mosquito (28 runs, GCF_002204515.2), Indian meal moth (25 runs, GCF_027563975.2), and silkworm (GCF_030269925.1; two cross-linked ChIP runs, one input, and one whole-genome run). The sheared control comprised four zebrafish runs. Micro-C covered zebrafish (SRR39037084 to SRR39037087), reconstituted yeast chromatin (PRJNA910579), the comb jelly *Mnemiopsis leidyi* (SRR28164569 to SRR28164575), and, for Kolobok, two anthozoans and an ant. Nuclease Hi-C covered the moth *Ostrinia furnacalis* (DRR462672) and the beetle *Onthophagus sagittarius* (SRR24422128). Excised copies were sought in *L. coridon* Hi-C (53 runs, PRJEB50432).
- **Method:** A custom program counted 140–165-bp fragments whose centers lay within 2 bp of the predicted nucleosome midpoint (dyad), and expected counts allowed for fragment length, cut site, and detectability. Ligations in the pooled contact maps were counted in elements of 1.6–8 kb and compared with neighboring windows. The Micro-C tests were preset, as were the enrichment thresholds, which were defined for 140–159-bp fragments within 10 bp of the dyad. For each *L. coridon* family, butterflies with five or more distinct circle junctions were counted, and the counts were compared by Fisher’s exact test.
- **Outputs:** The analyses gave fold enrichments for each library set, ligation counts for each contact map, and the number of butterflies with circularized copies of each family.

## Validation

_None._

## Follow-ups

*If one histone octamer bridges the two ends of Sola1 transposons…*

### Q1. Does Sola1 use its histone bridge to transpose just after a replication fork has passed?

Cut-and-paste transposons can multiply by jumping from replicated into unreplicated DNA, so sensing replication could drive their spread. The maize transposon *Ds* appears to detect replication through DNA methylation, yet in petunia cells replication enhanced transposition even without methylation [8]. In *Drosophila*, nucleosomes re-form and rearrange behind the fork [9], and such rebuilding may briefly let both Sola1 ends share one octamer. An answer could show whether chromatin assembly signals to a transposon that it has been copied, even in hosts lacking DNA methylation.

### Q2. When transcription partly unwraps a nucleosome, can the exposed histones capture a distant enhancer?

Histone bridges like Sola1’s might link genes to distant regulatory DNA, a role usually credited to specialized proteins. Transcription partly unwraps a gene’s first nucleosome [10] in *Drosophila* cells, and nucleosomes unwrapped by RNA polymerase II can bind an additional DNA segment [11] in vitro. Enhancers may supply that segment, since predicted transcription factor binding sites intrinsically favor nucleosomes [12] yet are generally depleted of them in human cells. An answer might reveal enhancer contacts that are created by transcription and briefly held by a shared octamer.

## Data sources

### D1. Zebrafish nuclease libraries

*Danio rerio* CUT&RUN, H3K9me3 CUT&RUN, and native ChIP reads from embryos, sperm, oocytes, and muscle

- [SRR14703478](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703478)
- [SRR14703479](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703479)
- [SRR14703480](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703480)
- [SRR14703481](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703481)
- [SRR14703482](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703482)
- [SRR14703483](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703483)
- [SRR14703484](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703484)
- [SRR14703485](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703485)
- [SRR14703486](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703486)
- [SRR14703487](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703487)
- [SRR14703488](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703488)
- [SRR14703489](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703489)
- [SRR14703490](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703490)
- [SRR14703491](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703491)
- [SRR14703492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703492)
- [SRR14703493](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703493)
- [SRR14703494](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703494)
- [SRR14703495](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703495)
- [SRR14703497](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703497)
- [SRR14703498](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703498)
- [SRR14703499](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703499)
- [SRR14703500](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703500)
- [SRR14703501](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703501)
- [SRR14703502](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703502)
- [SRR14703503](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14703503)
- [SRR16706091](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706091)
- [SRR16706092](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706092)
- [SRR16706093](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706093)
- [SRR16706094](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706094)
- [SRR16706095](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706095)
- [SRR16706096](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16706096)
- [SRR28037565](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037565)
- [SRR28037566](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037566)
- [SRR28037567](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037567)
- [SRR28037568](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037568)
- [SRR28037569](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037569)
- [SRR28037570](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037570)
- [SRR28037571](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037571)
- [SRR28037572](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037572)
- [SRR28037573](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037573)
- [SRR28037574](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037574)
- [SRR28037575](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037575)
- [SRR28037576](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037576)
- [SRR28037577](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037577)
- [SRR28037578](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037578)
- [SRR28037579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037579)
- [SRR28037580](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037580)
- [SRR28037581](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037581)
- [SRR28037582](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037582)
- [SRR28037583](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037583)
- [SRR28037584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037584)
- [SRR28037585](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037585)
- [SRR28037586](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037586)
- [SRR28037587](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037587)
- [SRR28037588](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037588)
- [SRR28037589](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037589)
- [SRR28037590](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037590)
- [SRR28037591](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037591)
- [SRR28037595](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037595)
- [SRR28037596](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037596)
- [SRR28037597](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037597)
- [SRR28037600](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037600)
- [SRR28037601](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037601)
- [SRR28037602](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037602)
- [SRR28037605](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037605)
- [SRR28037606](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037606)
- [SRR28037607](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037607)
- [SRR28037610](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037610)
- [SRR28037611](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037611)
- [SRR28037612](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037612)
- [SRR28037614](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037614)
- [SRR28037615](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037615)
- [SRR28037617](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037617)
- [SRR28037618](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037618)
- [SRR28037619](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28037619)
- [SRR7235511](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235511)
- [SRR7235512](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235512)
- [SRR7235513](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235513)
- [SRR7235524](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235524)
- [SRR7235525](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235525)
- [SRR7235528](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235528)
- [SRR7235529](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235529)
- [SRR7235530](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235530)
- [SRR7235531](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235531)
- [SRR7235546](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235546)
- [SRR7235547](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235547)
- [SRR7235548](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235548)
- [SRR7235552](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235552)
- [SRR7235553](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235553)
- [SRR7235554](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235554)
- [SRR7235555](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235555)
- [SRR7235556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235556)
- [SRR7235487](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235487)
- [SRR7235488](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235488)
- [SRR7235489](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235489)
- [SRR7235490](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235490)
- [SRR7235491](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235491)
- [SRR7235493](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235493)
- [SRR7235494](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235494)
- [SRR7235495](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235495)
- [SRR7235496](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235496)
- [SRR7235497](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235497)
- [SRR7235500](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235500)
- [SRR7235502](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235502)
- [SRR7235503](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235503)
- [SRR7235505](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235505)
- [SRR7235506](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235506)
- [SRR7235507](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235507)
- [SRR7235508](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235508)
- [SRR7235509](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7235509)
- [SRR7762352](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7762352)
- [SRR7762353](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7762353)

### D2. Insect nuclease libraries

*Aedes aegypti* and *Plodia interpunctella* CUT&RUN, *Bombyx mori* cross-linked, micrococcal-nuclease ChIP reads, and one *B. mori* whole-genome run (SRR33676112)

- [SRR34300752](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300752)
- [SRR34300756](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300756)
- [SRR34300760](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300760)
- [SRR34300764](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300764)
- [SRR34300768](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300768)
- [SRR34300772](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300772)
- [SRR34300788](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300788)
- [SRR34300792](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300792)
- [SRR34300796](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300796)
- [SRR34300800](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300800)
- [SRR34300804](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300804)
- [SRR34300808](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300808)
- [SRR34300812](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300812)
- [SRR34300816](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300816)
- [SRR34300820](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300820)
- [SRR34300824](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300824)
- [SRR34300828](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300828)
- [SRR34300832](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34300832)
- [SRR37226660](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226660)
- [SRR37226662](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226662)
- [SRR37226664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226664)
- [SRR37226666](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226666)
- [SRR37226668](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226668)
- [SRR37226670](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226670)
- [SRR37226672](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226672)
- [SRR37226674](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226674)
- [SRR37226676](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226676)
- [SRR37226678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37226678)
- [SRR36834804](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834804)
- [SRR36834805](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834805)
- [SRR36834806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834806)
- [SRR36834807](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834807)
- [SRR36834810](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834810)
- [SRR36834811](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834811)
- [SRR36834812](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834812)
- [SRR36834813](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834813)
- [SRR36834814](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834814)
- [SRR36834816](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834816)
- [SRR36834820](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834820)
- [SRR36834821](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834821)
- [SRR36834822](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834822)
- [SRR36834823](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834823)
- [SRR36834824](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834824)
- [SRR36834825](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834825)
- [SRR36834826](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834826)
- [SRR36834831](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834831)
- [SRR36834832](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834832)
- [SRR36834833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834833)
- [SRR36834834](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834834)
- [SRR36834835](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834835)
- [SRR36834836](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834836)
- [SRR36834837](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834837)
- [SRR36834838](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36834838)
- [SRR13170361](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13170361)
- [SRR13170362](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13170362)
- [SRR13170363](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13170363)
- [SRR33676112](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33676112)

### D3. Zebrafish Micro-C

*Danio rerio* Micro-C read pairs used to look for ligations between the two parts

- [SRR39037084](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037084)
- [SRR39037085](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037085)
- [SRR39037086](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037086)
- [SRR39037087](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39037087)

### D4. Further Micro-C and Hi-C

Comb jelly Micro-C, moth and beetle nuclease Hi-C, and *Lysandra coridon* Hi-C (PRJEB50432; provided by the Tree of Life Programme at the Wellcome Sanger Institute and available from the European Nucleotide Archive)

- [SRR28164569](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164569)
- [SRR28164570](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164570)
- [SRR28164571](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164571)
- [SRR28164572](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164572)
- [SRR28164573](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164573)
- [SRR28164574](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164574)
- [SRR28164575](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164575)
- [DRR462672](https://www.ncbi.nlm.nih.gov/sra/?term=DRR462672)
- [SRR24422128](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24422128)
- [ERR13599625](https://www.ebi.ac.uk/ena/browser/view/ERR13599625)
- [ERR14054891](https://www.ebi.ac.uk/ena/browser/view/ERR14054891)
- [ERR15318558](https://www.ebi.ac.uk/ena/browser/view/ERR15318558)
- [ERR15318559](https://www.ebi.ac.uk/ena/browser/view/ERR15318559)
- [ERR15318560](https://www.ebi.ac.uk/ena/browser/view/ERR15318560)
- [ERR15318561](https://www.ebi.ac.uk/ena/browser/view/ERR15318561)
- [ERR15318562](https://www.ebi.ac.uk/ena/browser/view/ERR15318562)
- [ERR15318563](https://www.ebi.ac.uk/ena/browser/view/ERR15318563)
- [ERR15323842](https://www.ebi.ac.uk/ena/browser/view/ERR15323842)
- [ERR15323843](https://www.ebi.ac.uk/ena/browser/view/ERR15323843)
- [ERR15323844](https://www.ebi.ac.uk/ena/browser/view/ERR15323844)
- [ERR15323845](https://www.ebi.ac.uk/ena/browser/view/ERR15323845)
- [ERR15323846](https://www.ebi.ac.uk/ena/browser/view/ERR15323846)
- [ERR15323847](https://www.ebi.ac.uk/ena/browser/view/ERR15323847)
- [ERR15323848](https://www.ebi.ac.uk/ena/browser/view/ERR15323848)
- [ERR15323849](https://www.ebi.ac.uk/ena/browser/view/ERR15323849)
- [ERR15323850](https://www.ebi.ac.uk/ena/browser/view/ERR15323850)
- [ERR15323851](https://www.ebi.ac.uk/ena/browser/view/ERR15323851)
- [ERR15323852](https://www.ebi.ac.uk/ena/browser/view/ERR15323852)
- [ERR15323853](https://www.ebi.ac.uk/ena/browser/view/ERR15323853)
- [ERR15323854](https://www.ebi.ac.uk/ena/browser/view/ERR15323854)
- [ERR15323855](https://www.ebi.ac.uk/ena/browser/view/ERR15323855)
- [ERR15323856](https://www.ebi.ac.uk/ena/browser/view/ERR15323856)
- [ERR15323857](https://www.ebi.ac.uk/ena/browser/view/ERR15323857)
- [ERR15333712](https://www.ebi.ac.uk/ena/browser/view/ERR15333712)
- [ERR15333713](https://www.ebi.ac.uk/ena/browser/view/ERR15333713)
- [ERR15333714](https://www.ebi.ac.uk/ena/browser/view/ERR15333714)
- [ERR15333715](https://www.ebi.ac.uk/ena/browser/view/ERR15333715)
- [ERR15333716](https://www.ebi.ac.uk/ena/browser/view/ERR15333716)
- [ERR15333717](https://www.ebi.ac.uk/ena/browser/view/ERR15333717)
- [ERR15333718](https://www.ebi.ac.uk/ena/browser/view/ERR15333718)
- [ERR15333719](https://www.ebi.ac.uk/ena/browser/view/ERR15333719)
- [ERR15333720](https://www.ebi.ac.uk/ena/browser/view/ERR15333720)
- [ERR15333721](https://www.ebi.ac.uk/ena/browser/view/ERR15333721)
- [ERR15333722](https://www.ebi.ac.uk/ena/browser/view/ERR15333722)
- [ERR15333723](https://www.ebi.ac.uk/ena/browser/view/ERR15333723)
- [ERR15333724](https://www.ebi.ac.uk/ena/browser/view/ERR15333724)
- [ERR15333725](https://www.ebi.ac.uk/ena/browser/view/ERR15333725)
- [ERR15337477](https://www.ebi.ac.uk/ena/browser/view/ERR15337477)
- [ERR15337478](https://www.ebi.ac.uk/ena/browser/view/ERR15337478)
- [ERR15337479](https://www.ebi.ac.uk/ena/browser/view/ERR15337479)
- [ERR15337480](https://www.ebi.ac.uk/ena/browser/view/ERR15337480)
- [ERR15337481](https://www.ebi.ac.uk/ena/browser/view/ERR15337481)
- [ERR15338615](https://www.ebi.ac.uk/ena/browser/view/ERR15338615)
- [ERR15338616](https://www.ebi.ac.uk/ena/browser/view/ERR15338616)
- [ERR15338617](https://www.ebi.ac.uk/ena/browser/view/ERR15338617)
- [ERR15338618](https://www.ebi.ac.uk/ena/browser/view/ERR15338618)
- [ERR15338619](https://www.ebi.ac.uk/ena/browser/view/ERR15338619)
- [ERR15338620](https://www.ebi.ac.uk/ena/browser/view/ERR15338620)
- [ERR15338820](https://www.ebi.ac.uk/ena/browser/view/ERR15338820)
- [ERR15349293](https://www.ebi.ac.uk/ena/browser/view/ERR15349293)
- [ERR15349294](https://www.ebi.ac.uk/ena/browser/view/ERR15349294)
- [ERR15349295](https://www.ebi.ac.uk/ena/browser/view/ERR15349295)

### D5. Sheared zebrafish DNA

*Danio rerio* whole-genome reads used as a sheared-DNA control for centering

- [SRR25920544](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25920544)
- [SRR25920392](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25920392)
- [SRR25920486](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25920486)
- [SRR29006347](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29006347)

### D6. Reference genome assemblies

Assemblies of zebrafish, *Aedes aegypti*, *Plodia interpunctella*, and *Bombyx mori* for mapping nuclease reads

- [GCA_033170195.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033170195.3/)
- [GCF_002204515.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002204515.2/)
- [GCF_027563975.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027563975.2/)
- [GCF_030269925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030269925.1/)

### D7. Diatom and oomycete assemblies

Assemblies of *Nitzschia*, *Pseudo-nitzschia*, *Psammoneis*, *Heterosigma*, *Phytophthora*, and *Globisporangium* examined for shifted or duplicated parts

- [GCA_019154785.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019154785.2/)
- [GCA_037355855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037355855.1/)
- [GCA_016586335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016586335.1/)
- [GCA_008632985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_008632985.1/)
- [GCA_964200215.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200215.2/)
- [GCA_026225685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026225685.1/)
- [GCA_044231605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044231605.1/)

## References

1. Mayanagi et al. 2019, Scientific Reports. “Structural visualization of key steps in nucleosome reorganization by human FACT.” Cryo-EM of 601-based 112-bp octasomes showed phosphorylated FACT AID replacing missing DNA on histones; the octasome captured 33-bp or 43-bp DNA, and added 43-bp DNA displaced FACT, reforming double-strand-break nucleosomes. [Link](https://doi.org/10.1038/s41598-019-46617-7)
2. Redd et al. 2023, Mobile DNA. “Mobility of mPing and its associated elements is regulated by both internal and terminal sequences.” Yeast mutagenesis of *mPing* and *mPong* linked GC-raising internal substitutions to higher transposition, prompting the untested hypothesis that internal nucleosomes bring terminal inverted repeats together. [Link](https://doi.org/10.1186/s13100-023-00289-3)
3. Bao et al. 2009, Molecular Biology and Evolution. “New Superfamilies of Eukaryotic DNA Transposons and Their Internal Divisions.” Described the Sola DNA transposon superfamily, encoding novel DDD-transposases with 4-bp target duplications, split into Sola1–3 groups and found in bacteria through metazoans. [Link](https://doi.org/10.1093/molbev/msp013)
4. Kojima & Bao 2022, Mobile DNA. “A unique eukaryotic lineage of composite-like DNA transposons encoding a DDD/E transposase and a His-Me finger homing endonuclease.” Described KolobokP, a lineage of the TTAA-targeting Kolobok DNA transposon superfamily that itself shows no strong target preference. [Link](https://doi.org/10.1186/s13100-022-00281-3)
5. Zhu et al. 2018, Nature. “The interaction landscape between transcription factors and the nucleosome.” On nucleosomal DNA in vitro, binding of the T-box factor brachyury coupled sequences about 80 bp apart, indicating a dimer that spans both DNA gyres. [Link](https://doi.org/10.1038/s41586-018-0549-5)
6. Tsunaka et al. 2016, Genes & Development. “Integrated molecular mechanism directing nucleosome reorganization by human FACT.” Structural and biochemical work on human FACT showed the SPT16 Mid domain and AID segment displacing H2A-H2B and disrupting the H3 αN helix to strip nucleosomal DNA. [Link](https://doi.org/10.1101/gad.274183.115)
7. Nishikawa & Ohyama 2013, Nucleic Acids Research. “Selective association between nucleosomes with identical DNA sequences.” Using atomic force microscopy and interaction assays on reconstituted nucleosome arrays, nucleosomes carrying identical DNA sequences preferentially associated with each other in vitro in the presence of Mg2+. [Link](https://doi.org/10.1093/nar/gks1269)
8. Ros and Kunze 2001, Genetics. “Regulation of Activator/Dissociation Transposition by Replication and DNA Methylation.” In petunia cells, excision of maize *Ds* depended on which DNA strand was methylated, and replication enhanced transposition of unmethylated *Ds* more than eightfold. [Link](https://doi.org/10.1093/genetics/157.4.1723)
9. Ramachandran and Henikoff 2016, Cell. “Transcriptional Regulators Compete with Nucleosomes Post-replication.” In *Drosophila*, the characteristic nucleosome landscape at promoters and enhancers was lost upon replication and reemerged minutes after the fork had passed. [Link](https://doi.org/10.1016/j.cell.2016.02.062)
10. Ramachandran et al. 2017, Molecular Cell. “Transcription and Remodeling Produce Asymmetrically Unwrapped Nucleosomal Intermediates.” In *Drosophila* cells, the first nucleosome downstream of transcription start sites formed unwrapped intermediates, and reducing RNA polymerase II elongation decreased the unwrapping. [Link](https://doi.org/10.1016/j.molcel.2017.11.015)
11. Kujirai et al. 2018, Science. “Structural basis of the nucleosome transition during RNA polymerase II passage.” In cryo-electron microscopy structures, RNA polymerase II peeled DNA from an intact octamer, and nucleosomes at one of four pause sites bound a “foreign” DNA segment. [Link](https://doi.org/10.1126/science.aau9904)
12. Nie et al. 2014, BMC Genomics. “Nucleosome organization in the vicinity of transcription factor binding sites in the human genome.” Computationally inferred human transcription factor binding sites encoded high nucleosome occupancy in vitro but were generally depleted of nucleosomes in two cell lines. [Link](https://doi.org/10.1186/1471-2164-15-493)

## Related conjectures

- [319. Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome](../../02-gene-editors/319-dna-recognition-by-hatm-transposases/conjecture.md)
- [135. Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code](../../02-gene-editors/135-a-possible-dna-recognition-code-in-insect/conjecture.md)
- [178. Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences](../../02-gene-editors/178-palindromes-in-coding-dna/conjecture.md)
- [192. A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements](../../06-mobile-dna/192-a-split-reverse-transcriptase-in-ciliates/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/262

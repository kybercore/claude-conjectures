---
id: 113
title: "The parasitic worm *Neoechinorhynchus agilis* may remove hairpin-forming introns from its mRNAs without the spliceosome"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Invertebrates", "RNA processing", "Splicing and RNA processing", "Introns and inteins", "RNA biology", "Evolutionary genomics", "non-canonical splicing", "RNA ligation", "Acanthocephala", "Thorny-headed worm Neoechinorhynchus agilis (Acanthocephala)", "Animals", "Genes and RNA", "Evolution", "RNA reads", "Genomes", "DNA reads"]
related: [69, 322, 202, 175]
version: 3
released_at: "2026-12-17T16:20:01Z"
source: "https://conjectures.claude.com/genome-gazing/113"
---

# 113. The parasitic worm *Neoechinorhynchus agilis* may remove hairpin-forming introns from its mRNAs without the spliceosome

## Teaser

In rare mRNA reads, an unrelated RNA exactly replaces a hairpin intron, suggesting that both intron ends can be cleaved before the exons are ligated.

## Significance if true

In animals, the spliceosome removes nearly all introns from pre-mRNA. A different route, RNA cleavage followed by ligation, is known to splice *XBP1* mRNA and to excise transposons imprecisely from exons. If the conjecture is correct, such a route in a parasitic thorny-headed worm would also remove some introns that fold into hairpins, a large class that includes many transposon remnants. Splicing without the spliceosome could thus have helped some transposons become introns.

## Summary

Splicing without the spliceosome is established for *XBP1* mRNA [1] and has been proposed for some short human introns [2] and for protist introns with base-paired ends [3][4]. Poly(A) RNA-seq of 74 wild thorny-headed worms (*Neoechinorhynchus agilis*) [5] now reveals thousands of introns that lack GT-AG ends yet are excised almost exactly. Most are hairpin introns, whose two ends are predicted to base-pair. In rare reads, an unrelated RNA (the whole intron of a tRNA) had been inserted between two exons in place of the original intron (Fig. 1a). Such inserts occurred at 47 non-GT-AG introns, with or without hairpins, but at only one GT-AG intron (Fig. 1b), although GT-AG introns yielded several times as many reads. The inserts indicate that both exons had free ends at once, a state that the spliceosome does not normally produce. The worm may therefore remove some hairpin introns without the spliceosome, by cleaving them at both ends and ligating the exons (Fig. 1a).

![A spliceosome frees one exon end as it removes a GT-AG intron, whereas a worm hairpin intron may be cleaved at both ends and its exons ligated, rarely around a tRNA intron, and bars show tRNA-intron inserts at 47 non-GT-AG introns against one GT-AG intron, and predicted stems in 78% of non-GT-AG against 2.7% of GT-AG and GC-AG introns.](figures/figure.svg)

**Fig. 1.** The parasitic worm *Neoechinorhynchus agilis* may remove some hairpin introns, whose ends are predicted to base-pair into a stem, without the spliceosome. (a) The spliceosome normally frees only the upstream exon as the intron forms a lariat. Cleavage at both ends of a hairpin intron would instead free both exons (gray boxes) for ligation to each other or, rarely, to an unrelated RNA. Solid lines mark observations, and dashed lines mark proposals or predictions. (b) Bars count introns replaced by a whole tRNA intron in rare poly(A) RNA reads from 74 worms. Such inserts replaced 47 non-GT-AG introns, with or without hairpins, but only one control GT-AG intron, although GT-AG introns yielded several times as many reads. (c) Stems were predicted in 78% of 5,063 non-GT-AG introns, which lack canonical ends (GT-AG, GC-AG, or AT-AC), compared with 2.7% of the 23,614 GT-AG and GC-AG introns that served as controls.

## Outcome

_None._

## Evidence

### E1. RNA and DNA reads show nearly exact excision of thousands of non-GT-AG introns, most of them hairpins, from *N. agilis* mRNAs.

In poly(A) RNA-seq of 74 wild worms, 5,063 of 28,814 introns lacked canonical ends (GT-AG, GC-AG, or AT-AC). The two ends were predicted to base-pair into a stem in 78% of these non-GT-AG introns, compared with 2.7% of GT-AG and GC-AG introns (Figs. 1c, 2a) (the 136 AT-AC introns were not scored; at the same cutoff, 96 of them have such a stem). After further filtering, 2,447 of 3,037 non-GT-AG introns had such a stem and were counted as hairpin introns. Their excision varied little, with about 95.5% of spliced reads joining the exons at one position, the main junction. Two controls argue that the hairpins are truly removed from RNA. First, they are not simply missing from the genome: in a separate count, DNA reads showed the spliced junction for only 15 of 3,345 stem-forming candidate introns (Fig. 2b). Second, they are unlikely to be lost through template switching, in which reverse transcriptase jumps across a hairpin [6]. This artifact should also affect hairpins within exons, yet these were missing from only 0.02% of reads, compared with 94% for introns with similar stems (Fig. 2b). How hairpin introns are removed is unknown, but their origin suggests one possible route. Many are remnants of hAT DNA transposons (205 securely identified and about 1,100 estimated in a broader set). They could therefore be targets of SOS splicing, a spliceosome-independent pathway that imprecisely excises exonic DNA transposons from mRNA when their inverted repeats pair [7].

![Bar charts, with each case drawn beside its bar, show a predicted stem in 78% of 5,063 non-GT-AG introns against 2.7% of GT-AG and GC-AG introns, and hairpin introns missing from 94% of RNA reads against 0.02% for exonic hairpins, while DNA reads show the spliced junction for only 15 of 3,345 candidate introns.](figures/ev-census-chart.svg)

**Fig. 2.** Most non-GT-AG introns of *Neoechinorhynchus agilis* are predicted hairpins that are excised almost exactly from mRNA. (a) The two ends are predicted to pair into a stem in 78% of non-GT-AG introns, compared with 2.7% of GT-AG and GC-AG introns. (b) Hairpin introns (stem-forming non-GT-AG introns) are missing from 94% of RNA reads, compared with 0.02% for exonic hairpins, which control for reverse transcriptase jumping across hairpins. The genomic DNA control tests for absence from the genome and shows spliced junctions for only 15 of 3,345 stem-forming candidate introns.

**Limitations.** The spliceosome could still act on hairpin introns, because they share a minimum length with GT-AG introns. Antisense RNA also lost 18% of testable non-GT-AG introns, versus 1.3% of canonical introns, possibly through template switching.

- **Data:** Poly(A) RNA reads (D1); Genomic DNA reads (D3); Genome assembly (D2)
- **Inputs:** 74 *N. agilis* poly(A) RNA-seq runs (SRR32341091 to SRR32341164), each from one wild-caught worm and all prepared in one project with the NEBNext Ultra II Directional kit. Three genomic DNA runs (SRR29486907, SRR32677535, and SRR32648367) and the 46-Mb genome assembly GCA_051530055.1.
- **Method:** Reads were aligned to the genome without assuming any splice-site sequence, and gaps of 20–50,000 nucleotides were detected with a custom program. A gap was counted as an intron if it had at least five reads in each of two or more worms, made up at least 20% of local reads, and was absent from two DNA runs (a filter omitted from the separate count). Further filters excluded near-canonical, multimapped, indel-associated, repeat-flanked, and low-DNA-coverage sites. Hairpins required a stem score above the 95th percentile of three null distributions, and 767 exonic hairpins served as controls. Removal from antisense RNA was scored at introns with at least 50 antisense reads, unspliced or spliced (ten times the strand leakage of these directional libraries), and required at least 20 antisense junction reads (five times the leakage). The stricter rule, which is closer to the one specified in advance, required 50 unspliced antisense reads at both borders; the wider rule was exploratory. In the broader set of 4,496 introns, Buster-type hAT remnants were identified by the transposon terminus, and their total was estimated with a mixture model. The intron criteria and main-junction threshold were specified in advance, and the length comparison was exploratory.
- **Outputs:** For each intron, its terminal dinucleotides, length, and stem score; its junction reads in RNA and DNA; and the share of spliced reads at its main junction.

### E2. Poly(A) RNA reads contain rare inserts of unrelated RNA that exactly replace hairpin introns, suggesting that some of these introns are cleaved at both ends.

In 74 *N. agilis* worms sequenced in one project with one kit, rare reads had a whole tRNA intron inserted between two exons. Such inserts replaced 47 non-GT-AG introns, with or without hairpins, but only one GT-AG intron (Fig. 1b), although GT-AG introns yielded several times as many reads. A second count, which also included pieces of the pre-rRNA spacer ITS2, found at least 38 exact inserts at hairpin introns. At this rate, matched GT-AG introns would have had 133 such inserts, but they had only the one already noted (Fig. 3b). The inserts indicate that both exons had free ends at once, whereas a spliceosome normally frees only the upstream exon (Figs. 1a, 3a). Free ends could also yield two other products. First, the ligase RTCB can join U6 snRNA to free 5′-hydroxyl ends in vitro [8], so U6 fusions could mark a freed downstream exon. Of 964 U6 fusions in the worm, 68 lay at the first nucleotide after a hairpin intron, compared with about one expected. Second, an intron or exon freed at both ends could be ligated into a circle, the form taken by nonconventional introns in one *Euglena* gene [9]. Reads from 23 of the 74 worms suggested such circles for 261 of 2,079 long non-GT-AG introns, with or without hairpins, but for none of 2,999 mostly stemless GT-AG controls and, in another count, for 4 of 889 GT-AG introns with stems (34 expected). Apparent exon circles occurred at 48 of 344 exons flanked by two hairpin introns, compared with 0 of 255 flanked by one and 1 of 275 flanked by none. In fish-gut RNA containing reads of another worm species (one library), 7 U6 fusions and 3 tRNA-intron inserts marked non-GT-AG introns, compared with 1 mark at GT-AG introns with five times the reads. By the main criteria, which took inserts of any sequence at hairpin introns only and counted each upload separately, the marks numbered 8 compared with 5, still at least an eightfold excess per spliced read. Inserts, fusions and apparent circles thus all fit the ligation of free ends.

![A hairpin intron with proposed cuts at both ends is replaced by unrelated RNA in a read, beside bars showing at least 38 exact inserts at hairpin introns and 1 at matched GT-AG introns, where 133 were expected.](figures/ev-ligation-chart.svg)

**Fig. 3.** Rare inserts of unrelated RNA exactly replace hairpin introns, whose ends are predicted to base-pair, suggesting that some of these introns are cleaved at both ends. (a) Two proposed cuts free both exons, allowing unrelated RNA to be ligated between them. (b) Solid bars count exact inserts of tRNA introns or pre-rRNA spacer (ITS2) pieces in poly(A) RNA reads from 30 of 74 *Neoechinorhynchus agilis* worms. Hairpin introns had at least 38 inserts, whereas control GT-AG introns, matched for retention and expression, had one, found by a separate search of all 74 worms. The dashed bar shows the 133 inserts expected in these controls at the hairpin-intron rate.

**Limitations.** The free ends could reflect RNA decay or repair rather than routine intron removal. Short inserts were enriched only about twofold at hairpin introns (8- to 13-fold excluding same-gene inserts), versus at least tenfold expected.

- **Data:** Poly(A) RNA reads (D1); Genomic DNA reads (D3); Heterosentis RNA reads (D5)
- **Inputs:** 74 *N. agilis* poly(A) RNA-seq runs without RNase R treatment (SRR32341091 to SRR32341164), three genomic DNA runs (SRR29486907, SRR32677535, and SRR32648367), and assembly GCA_051530055.1. Tests in other species used public RNA reads from the tunicate *Oikopleura*, one unstranded RNA run from the related worm *Heterosentis* (SRR21461437, BioProject PRJNA877466), and held-out reads of another worm species, from three anchovy (*Coilia nasus*) intestine uploads that share reads (SRR26114199 to SRR26114201, PRJNA1019015) and five other runs (SRR26114203, SRR26114204, SRR26106026, SRR34890053 and SRR35169961).
- **Method:** Reads were searched for whole tRNA introns (13 or 18 nucleotides), ITS2 pieces or any short insert (9–34 nucleotides) between exons, and for fusions of the U6 snRNA 3′ end, whose partner RNAs were assigned to nuclear, mitochondrial or (in the fish-gut library) fish transcripts. The negative controls for tRNA-intron inserts were 870 exonic TA sites, the antisense strand and genomic DNA. Expected insert counts came from introns matched for retention and expression. Intron circles were inferred from reads that join an intron’s end to its start, and exon circles were inferred from back-splice junctions at randomly chosen exons. The count of all short inserts and the stop-codon test of tRNA-intron inserts were specified in advance, whereas the stop-codon count of ITS2 inserts, the count of stops completed by the next exon and the count of U6 fusions to mitochondrial RNA were exploratory. The exclusion of inserts from the same gene was exploratory.
- **Outputs:** Counts of inserts and U6 fusions per splice junction and of apparent circles per intron or exon.

### E3. The same poly(A) reads reveal lariats, the signature of a spliceosome, at GT-AG introns but not at hairpin introns, although few were expected there.

A spliceosome releases each intron as a lariat, and reads that cross the lariat’s branch often have a mismatch at the branch point. In *N. agilis*, such mismatched reads occurred at 21 of 5,429 GT-AG introns but at none of 2,705 hairpin introns (Fig. 4). At the GT-AG rate, they would have occurred at 11–19 hairpin introns. However, a stem could hide the branch, and allowing for stems lowered this expectation to only 3–8 introns (Fig. 4). A second trace of the spliceosome, a short fragment from the end of the upstream exon, gave a similar result. This fragment appeared at 6 of 1,709 non-GT-AG introns, compared with 43 expected. Yet this expectation fell to 6–17 introns when it was based on the weakest canonical introns. Hairpin introns also lacked the terminal sequences that the minor spliceosome recognizes. Together, these results weigh against removal by a spliceosome, but only weakly.

![In two chart rows, a GT-AG intron yields a lariat, seen at 21 of 5,429 introns, and a hairpin intron points to a dashed lariat, seen at none of 2,705, where 11–19 were expected at the GT-AG rate and 3–8 allowing for stems.](figures/ev-lariats-chart.svg)

**Fig. 4.** Lariats, the branched introns that spliceosomes release, were not detected at *Neoechinorhynchus agilis* hairpin introns, although few were expected. Lariat reads are poly(A) RNA reads that cross the branch with a mismatch. They occurred at 21 of 5,429 canonical GT-AG introns (control, top) but at none of 2,705 hairpin introns (bottom), whose ends are predicted to pair into a stem. Dashed boxes span the counts expected if a spliceosome removes hairpin introns, either 11–19 at the detection rate of GT-AG introns matched for length and read depth, or 3–8 if stems hide branches.

**Limitations.** A divergent spliceosome could escape detection if its lariats were short-lived or hidden. A search not requiring the mismatch found branch-like reads at 3–4 hairpin introns, more than predicted without a spliceosome but near background.

- **Data:** Poly(A) RNA reads (D1); Small RNA reads (D4); Cnidarian/tunicate RNA reads
- **Inputs:** 2.3 billion reads from 74 *N. agilis* poly(A) RNA-seq runs (SRR32341091 to SRR32341164), assembly GCA_051530055.1 and one *N. agilis* small-RNA library (SRR29530064). RNA runs from two control species, the sea anemone *Nematostella* and the tunicate *Oikopleura* (35 *Oikopleura* runs, 23 of them held out).
- **Method:** Two programs searched introns of at least 60 nucleotides for branch-like reads, which join the interior of an intron to its first nucleotide, and a mismatch at this junction was scored as evidence of a lariat. The hairpin introns were a separately selected, unfiltered set, and background was estimated at control positions. Expected counts were based on GT-AG introns of matched length and read depth. To allow for stems, they were reduced according to the detection rate at stem-forming introns of the control species. The end chemistry of small RNAs was inferred from the library adapter. The cutoffs for branch-like reads and for the stem controls were specified in advance, and the allowance for stems and two scoring rules were exploratory.
- **Outputs:** Branch-like reads, branch-point mismatches and short upstream-exon fragments per intron, and counts of small-RNA reads that begin or end at intron boundaries.

### E4. Spliced reads from two thorny-headed worm species further show that exon skipping, although rare, is more frequent between non-GT-AG introns than between canonical introns.

In a small share of *N. agilis* reads, the outer splice sites of two neighboring introns were joined, so that the exon between them was skipped. Over all 74 worms, skipping reads made up 1.26% of spliced reads at non-GT-AG pairs, compared with 0.07% at canonical pairs and 0.003% at mixed pairs (one non-GT-AG and one canonical intron). Across 62 tested worms, such reads occurred at 697 of 780 pairs of non-GT-AG introns. Had these introns behaved like matched canonical introns, only 63–91 pairs would have shown skipping (Fig. 5). The excess recurred in a second thorny-headed worm, *Heterosentis*, whose RNA was sequenced by another laboratory [10]: 107 of 318 non-GT-AG pairs showed skipping (59 on two or more distinct reads), compared with 5 predicted. By contrast, the excess was not found in the tunicate *Fritillaria*, which removes its non-GT-AG introns with a spliceosome [11][12]. Nor was it found in a tunicate presumed to do the same, *Oikopleura dioica* (7 of 566 pairs, compared with 8 predicted; Fig. 5). Among the introns compared, excess skipping therefore sets the worms’ non-GT-AG introns apart from those attributed to a spliceosome.

![Under a drawing of a read that lacks the exon between two introns, paired columns show skipping reads at 697 of 780 non-GT-AG intron pairs in N. agilis against 63–91 predicted from canonical pairs, 107 of 318 in Heterosentis against 5, and 7 of 566 in the tunicate Oikopleura dioica against 8.](figures/ev-skipping-chart.svg)

**Fig. 5.** Exon skipping between non-GT-AG introns, although rare, exceeds predictions in two thorny-headed worms. Solid bars show the percentage of neighboring non-GT-AG intron pairs with any skipping read, which lacks the intervening exon (inset). Dashed bars show predictions from matched canonical (GT-AG or GC-AG) pairs. Skipping occurred at 697 of 780 pairs in *Neoechinorhynchus agilis* (63–91 predicted, depending on matching criteria) and 107 of 318 in *Heterosentis* (5 predicted). The tunicate control, *Oikopleura dioica*, presumably removes non-GT-AG introns with a spliceosome and shows no excess (7 of 566, compared with 8 predicted).

**Limitations.** Exon skipping is a side product and does not show which machinery routinely removes these introns. The *Heterosentis* result rests on RNA alone and could reflect template switching by reverse transcriptase.

- **Data:** Poly(A) RNA reads (D1); Heterosentis RNA reads (D5); Tunicate RNA reads
- **Inputs:** 74 *N. agilis* poly(A) RNA-seq runs (SRR32341091 to SRR32341164), one *Heterosentis* RNA run (SRR21461437), one *Fritillaria* RNA run and RNA runs from *O. dioica*.
- **Method:** Two introns were counted as a pair if they were neighbors on one strand, separated by an exon of 8–1,000 nucleotides. Predicted counts came from the share of canonical pairs with skipping reads, after matching by read depth alone (91 pairs) or also by exon length and reading frame (63 pairs). The tunicates were compared using one aligner. Pairs were defined in an exploratory analysis of 12 worms, and the test in the other 62 was specified in advance.
- **Outputs:** Exon-skipping and spliced reads per intron pair, and observed and predicted numbers of pairs with skipping for each pair class and species.

## Validation

_None._

## Follow-ups

*If a parasitic worm removes some hairpin introns by cleavage and ligation, without the spliceosome…*

### Q1. Does a transposon’s preferred insertion site double as an RNA cleavage site, creating ready-made introns?

Whether a transposon breaks a gene or becomes an intron may depend on the few bases it targets. Insertion usually duplicates these bases, and certain transposons in two algae take one splice site from the duplication [13]. Many of the worm’s hairpins derive from Buster-type hAT transposons, whose active insect members have their own target preference [14], so one motif may flank both hairpin ends. Cleavage and ligation there could restore the mRNA exactly and explain why this family yielded so many introns.

### Q2. Can cleavage and ligation make one mRNA from a worm gene broken inside a hairpin intron?

Introns removed by cleavage and ligation could free a protein-coding gene from having to stay in one piece. Transfer RNA splicing, which also cuts and ligates, builds some tRNAs from separate transcripts [15] in the archaeon *Caldivirga maquilingensis* and can join two engineered mRNAs [16] in budding yeast. Rare reads show the worm’s exons joined to other RNAs, so the worm’s ligase may also link two transcripts held together by hairpin arms. Such splicing might show that transposon remnants let genes survive rearrangement or exchange exons.

## Data sources

### D1. Poly(A) RNA reads

Poly(A) RNA-seq of 74 wild-caught *Neoechinorhynchus agilis*, one worm per run

- [SRR32341129](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341129)
- [SRR32341157](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341157)
- [SRR32341121](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341121)
- [SRR32341104](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341104)
- [SRR32341111](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341111)
- [SRR32341160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341160)
- [SRR32341164](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341164)
- [SRR32341115](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341115)
- [SRR32341126](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341126)
- [SRR32341143](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341143)
- [SRR32341152](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341152)
- [SRR32341149](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341149)
- [SRR32341139](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341139)
- [SRR32341101](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341101)
- [SRR32341109](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341109)
- [SRR32341114](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341114)
- [SRR32341099](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341099)
- [SRR32341125](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341125)
- [SRR32341098](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341098)
- [SRR32341130](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341130)
- [SRR32341097](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341097)
- [SRR32341127](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341127)
- [SRR32341092](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341092)
- [SRR32341134](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341134)
- [SRR32341095](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341095)
- [SRR32341158](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341158)
- [SRR32341155](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341155)
- [SRR32341153](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341153)
- [SRR32341156](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341156)
- [SRR32341151](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341151)
- [SRR32341140](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341140)
- [SRR32341148](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341148)
- [SRR32341128](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341128)
- [SRR32341119](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341119)
- [SRR32341096](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341096)
- [SRR32341145](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341145)
- [SRR32341105](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341105)
- [SRR32341137](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341137)
- [SRR32341135](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341135)
- [SRR32341132](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341132)
- [SRR32341113](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341113)
- [SRR32341146](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341146)
- [SRR32341107](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341107)
- [SRR32341154](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341154)
- [SRR32341112](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341112)
- [SRR32341091](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341091)
- [SRR32341123](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341123)
- [SRR32341159](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341159)
- [SRR32341133](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341133)
- [SRR32341106](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341106)
- [SRR32341147](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341147)
- [SRR32341102](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341102)
- [SRR32341162](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341162)
- [SRR32341122](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341122)
- [SRR32341108](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341108)
- [SRR32341103](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341103)
- [SRR32341110](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341110)
- [SRR32341142](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341142)
- [SRR32341094](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341094)
- [SRR32341120](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341120)
- [SRR32341161](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341161)
- [SRR32341136](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341136)
- [SRR32341150](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341150)
- [SRR32341138](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341138)
- [SRR32341116](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341116)
- [SRR32341118](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341118)
- [SRR32341141](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341141)
- [SRR32341163](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341163)
- [SRR32341093](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341093)
- [SRR32341117](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341117)
- [SRR32341131](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341131)
- [SRR32341144](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341144)
- [SRR32341124](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341124)
- [SRR32341100](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32341100)

### D2. Genome assembly

Deposited 46-Mb genome assembly of *Neoechinorhynchus agilis*

- [GCA_051530055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051530055.1/)

### D3. Genomic DNA reads

Genomic DNA sequencing of *Neoechinorhynchus agilis*

- [SRR29486907](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29486907)
- [SRR32677535](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32677535)
- [SRR32648367](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32648367)

### D4. Small RNA reads

Pooled small-RNA library of *Neoechinorhynchus agilis*

- [SRR29530064](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29530064)

### D5. Heterosentis RNA reads

Transcriptome of a second acanthocephalan, filed as *Heterosentis pseudobagri*

- [SRR21461437](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21461437)
- [PRJNA877466](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA877466)

## References

1. Jurkin et al. 2014, The EMBO Journal. “The mammalian tRNA ligase complex mediates splicing of XBP1 mRNA and controls antibody secretion in plasma cells.” Showed that RTCB with its cofactor archease ligated IRE1-cleaved *XBP1* mRNA exon halves in unconventional cytoplasmic splicing, and RTCB-deficient mouse plasma cells lacked XBP1s and secreted fewer antibodies. [Link](https://doi.org/10.15252/embj.201490332)
2. Abebrese et al. 2017, PLoS ONE. “Identification of human short introns.” RNA-Seq of ten human cell lines identified about 3,000 short introns, enriched for IRE1 sites; non-canonical ones were proposed to be excised by non-spliceosomal enzymes. [Link](https://doi.org/10.1371/journal.pone.0175393)
3. Thakur et al. 2025, RNA. “Splice site diversity and abundance of noncanonical introns in diplonemids (Diplonemea, Euglenozoa).” Across six diplonemids with near-complete U2 spliceosomal components, most *Artemidia* and *Namystynia* introns were noncanonical with base-paired ends, and RNase III-family excision was proposed. [Link](https://doi.org/10.1261/rna.080641.125)
4. Milanowski et al. 2016, BMC Evolutionary Biology. “Intermediate introns in nuclear genes of euglenids – are they a distinct type?” Analyzing *tubB*, *hsp90*, and *gapC* introns of six *Euglena agilis* strains, it characterized nonconventional introns with noncanonical borders and end-pairing RNA structures, apparently not spliceosome-excised. [Link](https://doi.org/10.1186/s12862-016-0620-5)
5. Cozzarolo et al. 2025, BMC Genomics. “Transcriptional profiles of the fish parasite *Neoechinorhynchus agilis* (Acanthocephala) emphasize energetic stress in males and high cell-division activity in females.” Sequenced poly(A) RNA from 74 individual *Neoechinorhynchus agilis* worms from wild mullets (BioProject PRJNA1223661) and found sex-biased expression tied to energy metabolism in males and cell division in females. [Link](https://doi.org/10.1186/s12864-025-12298-y)
6. Houseley & Tollervey 2010, PLoS ONE. “Apparent Non-Canonical Trans-Splicing Is Generated by Reverse Transcriptase In Vitro.” An apparent noncanonical intron in a yeast ncRNA, flanked by short repeats at the base of a predicted hairpin, arose from reverse transcriptase template switching, which also generated apparent trans-splicing, exon shuffles, and sense-antisense fusions *in vitro*. [Link](https://doi.org/10.1371/journal.pone.0012271)
7. Zhao et al. 2025, bioRxiv (published in Nature). “An RNA Splicing System that Excises Transposons from Animal mRNAs.” Described spliceosome-independent SOS splicing, triggered by paired inverted terminal repeats, which excised DNA transposons from *C. elegans* mRNAs and from reporter mRNAs in human cells using AKAP17A, CAAP1, and RTCB ligase. [Link](https://doi.org/10.1101/2025.02.14.638102)
8. Moldovan et al. 2019, Proceedings of the National Academy of Sciences. “RNA ligation precedes the retrotransposition of U6/LINE-1 chimeric RNA.” Showed that the RNA ligase RTCB can join U6 snRNA to L1 or other cellular RNAs, and that chimeric U6/L1 RNAs occur in human cells. [Link](https://doi.org/10.1073/pnas.1805404116)
9. Gumińska et al. 2021, Journal of Molecular Biology. “A New Type of Circular RNA derived from Nonconventional Introns in Nuclear Genes of Euglenids.” In the *Euglena gracilis* *tubA* gene, nonconventional introns were present only as full-length circles, whereas conventional introns were excised as lariats; whether the spliceosome acts was left open. [Link](https://doi.org/10.1016/j.jmb.2020.166758)
10. Gao et al. 2023, BMC Genomics. “The mitochondrial genome of *Heterosentis pseudobagri* (Wang & Zhang, 1987) Pichelin & Cribb, 1999 reveals novel aspects of tRNA genes evolution in Acanthocephala.” Sequenced the mitogenome of the acanthocephalan *Heterosentis pseudobagri* and, to confirm its unusual tRNA genes, the transcriptome of a second specimen (BioProject PRJNA877466). [Link](https://doi.org/10.1186/s12864-023-09177-9)
11. Henriet et al. 2019, Current Biology. “Evolution of the U2 Spliceosome for Processing Numerous and Highly Diverse Non-canonical Introns in the Chordate *Fritillaria borealis*.” The study examined how the U2 spliceosome evolved to process numerous and highly diverse non-canonical introns in the chordate *Fritillaria borealis*. [Link](https://doi.org/10.1016/j.cub.2019.07.092)
12. Soo et al. 2026, Nucleic Acids Research. “Deployment of non-canonical splicing in tunicate genomes is mediated by divergent U2AF function and changing m6A modification in U1 and U6 snRNA.” In *Fritillaria borealis*, where 95% of introns are non-GT/AG, duplicated divergent U2AF subunits recognized noncanonical 3′ ends and snRNA m6A patterns shifted within a conserved U2 spliceosome. [Link](https://doi.org/10.1093/nar/gkag659)
13. Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” In the algae *Micromonas pusilla* and *Aureococcus anophagefferens*, short transposons carried one splice site and co-opted the other from gene sequence duplicated on insertion, allowing perfect splicing. [Link](https://doi.org/10.1038/nature20110)
14. Arensburger et al. 2011, Genetics. “Phylogenetic and Functional Characterization of the hAT Transposon Superfamily.” The Buster family of hAT transposons, which included active elements from a mosquito and a flour beetle, differed from the Ac family in target-site selection. [Link](https://doi.org/10.1534/genetics.111.126813)
15. Fujishima et al. 2009, Proceedings of the National Academy of Sciences. “Tri-split tRNA is a transfer RNA made from 3 transcripts that provides insight into the evolution of fragmented tRNAs in archaea.” In the archaeon *Caldivirga maquilingensis*, separately transcribed tRNA fragments were spliced together, and their intervening sequences closely matched tRNA introns at the same positions in related species. [Link](https://doi.org/10.1073/pnas.0808246106)
16. Segni et al. 2008, Proceedings of the National Academy of Sciences. “Cis- and trans-splicing of mRNAs mediated by tRNA sequences in eukaryotic cells.” In *Saccharomyces cerevisiae*, two pre-mRNAs, each fused to one half of a pre-tRNA, were spliced together at the predicted tRNA sites, producing a chimeric mRNA. [Link](https://doi.org/10.1073/pnas.0800420105)

## Related conjectures

- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)
- [322. The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells](../../03-splicing/322-mitd1-and-mrna-deletions/conjecture.md)
- [202. Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme](../../03-splicing/202-inserts-in-phage-trna-genes/conjecture.md)
- [175. Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing](../../03-splicing/175-u6-like-elements-inside-introns/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The parasitic worm *Neoechinorhynchus agilis* may remove hairpin-forming introns from its mRNAs without the spliceosome (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/113

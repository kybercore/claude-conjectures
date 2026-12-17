---
id: 242
title: "*Patescibacteriota* may harbor small, overlooked genetic elements that stack in tandem without encoding a recombinase"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Mobile elements", "Mobile genetic elements", "Recombination", "Tandem repeats", "Microbial genetics", "Molecular evolution", "tRNA genes", "Genomic islands", "Patescibacteriota genomes", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [206, 225, 21, 301]
version: 1
released_at: "2026-12-17T16:21:23Z"
source: "https://conjectures.claude.com/genome-gazing/242"
---

# 242. *Patescibacteriota* may harbor small, overlooked genetic elements that stack in tandem without encoding a recombinase

## Teaser

A search across this phylum found about 7,000 short DNA segments that end in a shared 23-nucleotide motif and typically carry one or two genes.

## Significance if true

Bacteria acquire genes on genomic islands, blocks of DNA that a recombinase inserts into the chromosome, often at tRNA genes. Islands typically encode this enzyme, and many genome surveys use its gene to find them. If the conjecture is correct, small elements in the phylum *Patescibacteriota* would accumulate in tandem without encoding a recombinase, although an enzyme encoded elsewhere could move single elements. Some bacteria would thus carry genetic elements that such surveys overlook.

## Summary

Genomic islands can accumulate in tandem at one site, as in *Dehalococcoides* [1], where many lack an integrase gene [2]. However, a published map of islands in prokaryotes excludes elements that lack this gene or are shorter than 2 kb [3]. A search of *Patescibacteriota* genomes now reveals about 7,000 DNA segments, termed units, that end in a shared 23-nucleotide motif. A typical unit carries one or two genes, is only about 1 kb long, and does not encode a recombinase, so the island map would miss it (Fig. 1a). About 40% of the units lie end to end in arrays, which often begin a short distance downstream of a tRNA gene. Within a species, the arrays show little turnover, but units directly following a tRNA gene are occasionally gained or lost at precise boundaries. The recombinase-free units may therefore represent overlooked genetic elements that stack in tandem, often near tRNA genes.

![Two chromosome maps contrast a typical genomic island, which encodes its own recombinase, with small recombinase-free Patescibacteriota units that stack after a tRNA gene and that island surveys would miss, above bars showing that tandem arrays far exceed chance and that about half of the arrays follow a tRNA gene.](figures/figure.svg)

**Fig. 1.** *Patescibacteriota* may harbor small recombinase-free elements that stack in tandem, often near tRNA genes. (a) A typical genomic island is inserted by its own recombinase, whose gene many surveys use to find islands. Units, DNA segments of about 1 kb ending in a shared 23-nucleotide motif, typically lack this gene and would be missed. An enzyme encoded elsewhere might move single units, although tandem arrays of units rarely change within species. Dashed lines mark proposed or expected features. (b) The 519 *Patescibacteriota* genomes held back from training the motif search profile contain 107 arrays (63 with only two motifs), compared with about 12 expected from as many motifs placed at random (control). (c) In a wider search, 314 of 629 arrays with at least three motifs (50%) have their first motif within 3.5 kb downstream of a same-strand tRNA gene, compared with 11.6% of random positions on the same contigs (control).

## Outcome

_None._

## Evidence

### E1. Genomes of 10,944 *Patescibacteriota* species together contain thousands of recombinase-free units that end in a shared motif and often lie in tandem arrays.

One genome per species was searched with sequence profiles of the shared 23-nt motif, termed the arm. A DNA segment was counted as a unit if it ran from a tRNA gene or an arm to the end of the next arm. Depending on the profile, the search found about 7,000–7,900 units, compared with 178–432 chance matches with decoy profiles (these find far fewer arms; with as many arms placed at random, about 1,200 units are expected). Units in the largest set were typically about 1 kb long and carried one or two genes. Serine recombinase genes, however, occurred in only 95 of 7,134 units of up to 5 kb in the main search (a tyrosine integrase domain occurred in 13 more; Fig. 2a), although this size cap excludes most recombinase-bearing segments, which are longer, and random DNA segments of similar length contain such genes even less often. The arms often recurred at short intervals, so that about 40% of the units lay end to end in arrays. In all, 1,095 arrays were found, whereas decoy profiles or reversed DNA gave at most 6 (Fig. 2b). Arrays occurred in 13–17 classes of the phylum and, in smaller numbers, in other phyla (98 arrays in 15,402 genomes, compared with 6 in reversed DNA). An independently built profile was then applied to 519 of the *Patescibacteriota* genomes, which had been held back from its training. This profile detected 107 arrays (Fig. 1b) but did not detect any when reversed (the reversed profile found 35 arms, compared with 766; as many arms as the true profile found, placed at random, give about 12 arrays). Newer genomes also yielded arrays, so the tandem arrangement is reproducible.

![With drawings of one unit and of a tandem array, bars show 7,134 units in 10,944 Patescibacteriota genomes, 95 of them with a serine recombinase gene, against 178–432 decoy matches and about 1,200 expected from randomly placed arms, and 1,095 arrays against at most six with decoy profiles or reversed DNA.](figures/ev-arrays-chart.svg)

**Fig. 2.** *Patescibacteriota* genomes together contain thousands of recombinase-free units, DNA segments ending in a shared motif (the arm). (a) The main search found 7,134 units, compared with about 1,200 expected from randomly placed arms and 178–432 found with decoy profiles (control search patterns). Only 95 units encode a serine recombinase (13 more encode a tyrosine integrase domain), although the 5-kb size cap excludes most recombinase-bearing segments. (b) Tandem arrays, runs of at least two nearby arms (three for the 40% share), numbered 1,095, compared with at most 6 with decoy profiles or reversed DNA (sequences read backward). Drawings are not to scale.

**Limitations.** The arrays could have formed without a site-specific enzyme, through RecA-mediated recombination or replication slippage between near-identical arms. In the held-back genomes, 63 of 107 arrays have only two arms, the minimum required.

- **Data:** GTDB R232 genomes (D1); NCBI Patescibacteriota genomes (D2)
- **Inputs:** The main search covered the 10,944 *Patescibacteriota* species representatives in the Genome Taxonomy Database (GTDB R232; genomes to September 3, 2025), 519 of which were held back from the training of the independent profile. The newer set comprised 6,187 genomes that NCBI assigns to the phylum (September 2025 to November 2026). Other phyla were represented by a sample of 15,402 genomes.
- **Method:** A custom program scored arms against a position matrix, with cutoffs of 19 bits for units (17 bits in the main search, except for a lone arm after a tRNA gene), 21 bits for arm counts, and 17 bits for arrays (21 bits for the set of 1,095; 20 bits with the independent profile in the held-back genomes). Recombinase genes were identified with hidden Markov models (HMMs), and tRNA genes were identified with ARAGORN. Each of the 1,095 arrays had at least two same-strand arms up to 5 kb apart, whereas the share of units in arrays was based on at least three arms up to 3.5 kb apart. The held-back genomes were searched blind for at least two arms 0.3–6 kb apart. In the newer genomes, an array required three or more same-strand copies of GTTC[CT]AA[ACT].TCG at intervals of 150–3,500 nt, and the reversed pattern served as a decoy. The IntI search used one custom HMM (score threshold 350).
- **Outputs:** Each genome yielded counts of arms, units, and arrays, with matching counts for the decoy and reversed controls.

### E2. Genome coordinates show that the arrays often begin a short distance downstream of a tRNA gene.

The DNA upstream of each array was searched for a tRNA gene on the same strand. About half of the arrays with enough upstream sequence to assess (423 of 808) had such a gene within 3.5 kb of their first arm, compared with 5.9% of random positions in the same genomes (Fig. 3). These arrays had been found with a profile trained using tRNA ends, but the pattern persisted with a profile trained on sequences away from tRNA genes. With this second profile, about half of the arrays (314 of 629) again followed a tRNA gene, compared with 8.2% of random positions in the same genomes and 11.6% of random positions on the same contigs (Figs. 1c, 3). In the genomes held back for testing, 54% of the assessed arrays followed a tRNA gene within 3.5 kb, an estimated 3.7-fold enrichment over randomly placed tRNA ends. The link to tRNA genes extends to sequence, as the arms share the T-loop motif GTTC and a short core (tRNA positions 71–73) with tRNA 3′ ends.

![A map shows a tRNA gene within 3.5 kb of the first arm of a tandem array, above bars in which about half of the arrays from two searches follow a tRNA gene, against 5.9% to 11.6% of random positions.](figures/ev-trna-chart.svg)

**Fig. 3.** About half of assessed *Patescibacteriota* arrays follow a tRNA gene. The map shows an array of units, DNA segments ending in a shared motif (arm). Bars show the share of arrays with a same-strand tRNA gene within 3.5 kb upstream of their first arm. This share is 52% for arrays found with a search profile trained using tRNA ends, vs. 5.9% for random control positions in the same genomes. With a profile trained away from tRNA genes, it is 50%, vs. 8.2% for random positions in the same genomes and 11.6% on the same contigs.

**Limitations.** The arrays could simply occupy a general hotspot, because many mobile elements integrate at tRNA genes [4]. In held-back genomes, arrays were enriched 2.6-fold within 6 kb of tRNA genes, below the predicted threefold minimum.

- **Data:** GTDB R232 genomes (D1); tRNA gene annotations
- **Inputs:** Two profiles supplied 808 arrays of two or more arms and 629 arrays of three or more arms from the GTDB R232 representatives, and the 519 held-back genomes supplied 72 arrays. The sequence comparison covered 8,925 arms.
- **Method:** tRNA genes were identified with ARAGORN for the 808 arrays and, for the 629 arrays and the held-back genomes, with custom programs that detect features of the tRNA cloverleaf. An array was counted as following a tRNA gene if its first arm lay within 3.5 kb or 6 kb downstream of a same-strand tRNA 3′ end. In the held-back genomes, the chance count for 6 kb came from 20 random placements of the same-strand tRNA ends on each array’s contig. For 3.5 kb, each array’s chance probability p was rescaled as 1 − (1 − p)^(3.5/6), and the values were summed. The 6 kb test and its threefold threshold were specified in advance, and the 3.5 kb analysis was exploratory. In arms scoring at least 15 bits, the seven nucleotides before the unit junction were matched against the local tRNA end and a random one.
- **Outputs:** The analysis gave the observed and chance shares of arrays following a tRNA gene for each profile and window, and the matches to local and random tRNA ends for each arm.

### E3. Comparisons of related genomes show occasional precise gain or loss of units that directly follow a tRNA gene, but little turnover within arrays.

To detect gain or loss, pairs of genomes from the same species were searched for loci at which one genome carried a unit and the other lacked exactly that segment. Such a difference was found in 36 of 5,313 pairwise comparisons of recombinase-free units that directly follow a tRNA gene, but was not found in any of 37,101 comparisons of 10,060 random segments (Fig. 4). None of these 36 cases, however, lay in an array of three or more arms. Two further analyses gave mixed evidence on whether the units are former genomic islands that lost their recombinase and are decaying in place. As expected of such remnants, units following tRNA genes were gained or lost less often than islands that encode a recombinase (11 of 581 loci compared with 25 of 179 loci; one-sided *P* = 3 × 10⁻⁹). Yet in a separate count within genera, this gap was absent among more diverged genomes (48 of 75 units and 20 of 52 longer segments were precisely absent below 95% flank identity). Across species, however, copies of a unit usually had different neighbors on both sides (161 of 184 pairs of copies), whereas control gene segments of similar size seldom did (139 of 881 comparisons). Because a change of neighbors can indicate relocation, this contrast argues against decay in place.

![Two genomes of one species differ by exactly one unit after a tRNA gene, and bars show this difference in 36 of 5,313 comparisons against 0 of 37,101 comparisons of random segments, with none of the 36 cases in an array of three or more arms.](figures/ev-turnover-chart.svg)

**Fig. 4.** *Patescibacteriota* units, recombinase-free DNA segments ending in a shared motif (arm), are occasionally gained or lost. The upper diagram shows precise gain or loss, in which one of two genomes of the same species lacks exactly the unit. The chart below counts such cases, which occurred in 36 of 5,313 pairwise comparisons (0.7%) of units directly following a tRNA gene. None of these 36 cases lay in tandem arrays of three or more arms. In 37,101 comparisons of 10,060 random segments of the same length as the units (control), none of the segments was precisely gained or lost.

**Limitations.** Genomic islands that accumulate [2] and then decay [5] would leave the same arrays. Low turnover within arrays rests mostly on near-identical genomes, where 1 of 1,153 junctions varied, versus 4 of 52 in more diverged genomes.

- **Data:** GTDB R232 genomes (D1)
- **Inputs:** The comparisons drew on the 10,944 GTDB R232 representatives and 5,055 further genomes of the same species (genomes to September 3, 2025). They included 449 array loci, 581 recombinase-free units following tRNA genes, islands that encode a recombinase, and 127 unit families shared across species. Array growth was tested in public assemblies.
- **Method:** Pairs of genomes from the same species were searched for filled and empty sites with exact junctions, and random segments of equal length served as controls. A one-sided test compared the frequency of gain or loss between islands and units. Across species, the neighbors on both sides of each unit copy were compared. In the sequencing runs, flanking DNA was counted as changed if it was unlike the reference. Array growth was tested by counting the variable arrays that differed more on the tRNA side or on the other side (144 against 91), and the count was corrected post hoc for two matching artifacts. The growth test, its thresholds (at least 75% expected, under 60% counted as failure) and the fivefold threshold for the sequencing runs were specified in advance.
- **Outputs:** Each locus was scored for gain or loss, and each pair of unit copies was scored for changed neighbors and for the type of upstream site (tRNA gene or arm).

### E4. Genome coordinates also show that *Patescibacteriota* genes for large serine recombinases, candidate enzymes for moving the units, often face a tRNA end.

To move site-specifically, a recombinase-free unit would need an enzyme encoded elsewhere. The candidates examined were large serine recombinases, which integrate a mobile element by recombining its *attP* site with an *attB* site in the chromosome [6]. About half of the genes with a large serine recombinase domain (6,492 of 12,761) were oriented to face a tRNA end, compared with only 3.3% of tyrosine integrase genes (most of which resemble housekeeping Xer recombinases in size; Fig. 5). Recombination by the serine recombinases is proposed to occur at the tRNA 3′ end, with the crossover at tRNA nucleotides 71–72 (the data allow 71–74). The GTTC motif, which tRNA genes share with arms, lies closer to this crossover in the tRNA gene (19 nt away) than in the arm (24 nt away). A similar offset is known for a *Listeria* prophage serine integrase, whose recognition motif lies 5 bp closer to the crossover in *attB* than in *attP* [7]. By this analogy, the tRNA end could act as *attB*, and the arm could act as *attP* (Fig. 5).

![Below a gene map with a dashed link to the two ends of a unit that the enzyme may move, two bars show that 6,492 of 12,761 large serine recombinase genes of Patescibacteriota (51%) face a tRNA end, against 3.3% of tyrosine integrase genes.](figures/ev-enzyme-chart.svg)

**Fig. 5.** In *Patescibacteriota*, large serine recombinase genes often face a tRNA end. The right map shows how the recombinases may move units, short recombinase-free DNA segments ending in a shared motif (the arm). Dashed arrows mark the proposed, untested recombination sites in the chromosome (tRNA end, *attB*) and the unit (arm, *attP*). Bars show that 6,492 of 12,761 genes with a large serine recombinase domain (51%) face a tRNA end, compared with 3.3% of control genes encoding tyrosine integrases, a separate recombinase family.

**Limitations.** Gene orientation and motif spacing alone do not show that these recombinases move the units. The arms resembled serine recombinase sites from other genomes about as much as sites from their own genome.

- **Data:** GTDB R232 genomes (D1); Serine recombinase genes
- **Inputs:** The analysis covered the large serine recombinase-domain genes of the 10,944 *Patescibacteriota* representatives in GTDB R232, as well as 838 genomes with arrays.
- **Method:** Orientation toward tRNA ends was scored for the serine recombinase-domain genes and, for comparison, for tyrosine integrase genes. The crossover was placed where sequence identity between copies begins. Similarity was scored between the arms of recombinase-free units and recombinase sites from the same genome or from other genomes.
- **Outputs:** The analysis gave the orientation of each recombinase gene relative to a tRNA end and a similarity score for each comparison group.

## Validation

_None._

## Follow-ups

*If Patescibacteriota harbor small recombinase-free genetic elements that stack in tandem, often near tRNA genes…*

### Q1. Does stacking let *Patescibacteriota* build up defenses against phages, one or two genes at a time?

Bacteria with little DNA to spare may resist viruses in unusually economical ways. Groundwater *Patescibacteriota* carry a relatively high density of defense systems [8] in small genomes [9], and an element could encode a whole defense in about 1 kb. Other bacteria stack similarly short gene cassettes in arrays called integrons, and in one *Vibrio cholerae* strain, nearly 10% of cassettes encode previously unknown antiphage functions [10]. The elements might reveal new kinds of immunity and show that unrelated arrays converged on the same role.

### Q2. Do the elements borrow an upstream tRNA gene’s promoter, so that their order sets their expression?

Transfer RNA genes are familiar landing sites for mobile DNA but may also switch on what arrives. Stacked elements often follow a tRNA gene on the same strand, and if insertion displaces that gene’s terminator, transcription could continue into any genes facing the same way. Animal R2 retrotransposons likewise rely on cotranscription with their target rRNA gene [11], and in one *Pseudomonas aeruginosa* integron, the cassette nearer the promoter is transcribed more [12]. An answer could show whether a housekeeping gene turns separately acquired elements into an operon.

## Data sources

### D1. GTDB R232 genomes

10,944 *Patescibacteriota* species representatives and 5,055 further genomes of their species, to 2025-09-03

### D2. NCBI Patescibacteriota genomes

6,187 *Patescibacteriota* genomes by NCBI taxonomy names, searched with an arm seed

### D3. TIGER/Islander island map

Genomic islands mapped in 458,681 genomes; omits islands under 2 kb or without an integrase

## References

1. McMurdie et al. 2009, PLoS Genetics. “Localized Plasticity in the Streamlined Genomes of Vinyl Chloride Respiring *Dehalococcoides*.” *Dehalococcoides* genomes carried repeated *ssrA* direct repeats downstream of *ssrA* (11 in strain VS), flanking tandem genomic islands carrying *vcrAB* and most strain-specific *rdhA*. [Link](https://doi.org/10.1371/journal.pgen.1000714)
2. McMurdie et al. 2011, BMC Genomics. “Site-Specific Mobilization of Vinyl Chloride Respiration Islands by a Mechanism Common in *Dehalococcoides*.” Across *Dehalococcoides*, 31 tandem *ssrA*-specific islands occurred; 16 carried a CcrB-like serine recombinase module, whereas 15 lacked integrases and were proposed to mobilize by accretion. [Link](https://doi.org/10.1186/1471-2164-12-287)
3. Yu et al. 2025, Microbiology Resource Announcements. “The TIGER/Islander resource for genomic islands.” Mapping islands across 458,681 prokaryotic genomes yielded 1,757,053 assignments, excluding islands under 2 kbp or over 200 kbp and requiring an integrase gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12424338/)
4. Hackl et al. 2020, bioRxiv. “Novel integrative elements and genomic plasticity in ocean ecosystems.” Across 623 *Prochlorococcus* genomes, cargo-carrying transposons (tycheposons) excised and integrated at seven tRNA genes, remodeling larger genomic islands containing most flexible genes. [Link](https://doi.org/10.1101/2020.12.28.424599)
5. Guédon et al. 2017, Genes. “The Obscure World of Integrative and Mobilizable Elements, Highly Widespread Elements that Pirate Bacterial Conjugative Systems.” Reviewed integrative and mobilizable elements, including their decay into cis-mobilizable elements that lose integration and transfer genes but keep attL and attR, forming tandems. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704250/)
6. Durrant et al. 2022, Nature Biotechnology. “Systematic discovery of recombinases for efficient integration of large DNA sequences into the human genome.” A comparative genomics pipeline across bacterial genomes cataloged 6,207 unique large serine recombinases with reconstructed attP/attB sites, expanding known diversity over 100-fold. [Link](https://doi.org/10.1038/s41587-022-01494-w)
7. Rutherford et al. 2013, Nucleic Acids Research. “Attachment site recognition and regulation of directionality by the serine integrases.” The zinc-domain recognition motif in *Listeria* integrase attB sat 5 bp closer to the crossover than in attP, reorienting the coiled-coil motifs and governing directionality. [Link](https://doi.org/10.1093/nar/gkt580)
8. Li et al. 2025, Nature Communications. “The defensome of prokaryotes in aquifers.” Among prokaryotes in groundwater from across China, candidate phyla radiation bacteria, largely *Patescibacteriota*, had a comparatively high density and diversity of defense systems. [Link](https://doi.org/10.1038/s41467-025-61467-w)
9. Tian et al. 2020, Microbiome. “Small and mighty: adaptation of superphylum Patescibacteria to groundwater environment drives their genome simplicity.” Groundwater *Patescibacteriota* had reduced genomes of about 1 Mbp and lacked CRISPR defense, possibly evading phages by other means. [Link](https://doi.org/10.1186/s40168-020-00825-w)
10. Darracq et al. 2025, Science. “Sedentary chromosomal integrons as biobanks of bacterial antiphage defense systems.” Many cassettes of sedentary chromosomal integrons encoded small variants of known antiphage systems, and nearly 10% of all cassettes in one *Vibrio cholerae* strain encoded novel antiphage functions. [Link](https://doi.org/10.1126/science.ads0768)
11. Eickbush and Eickbush 2015, Microbiology Spectrum. “Integration, Regulation, and Long-Term Stability of R2 Retrotransposons.” R2 retrotransposons inserted exclusively in the 28S rRNA genes of animals and were expressed through cotranscription with those genes and self-cleavage by a ribozyme. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0011-2014)
12. Fonseca and Vicente 2015, F1000Research. “Polycistronic transcription of fused cassettes and identification of translation initiation signals in an unusual gene cassette array from Pseudomonas aeruginosa.” In an integron cassette array from *Pseudomonas aeruginosa*, the cassette closer to the promoter had a higher transcription level, indicating that position affected transcript amounts. [Link](https://doi.org/10.12688/f1000research.2-99.v3)

## Related conjectures

- [206. A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes](../../06-mobile-dna/206-mobile-element-with-two-integrases/conjecture.md)
- [225. Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria](../../02-gene-editors/225-gene-cassette-arrays-in-flavobacteria/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes](../../02-gene-editors/301-candidate-repeat-binding-proteins-in-bacteria/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). *Patescibacteriota* may harbor small, overlooked genetic elements that stack in tandem without encoding a recombinase (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/242

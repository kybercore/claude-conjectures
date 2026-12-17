---
id: 266
title: "Spacing between divergently transcribed bacterial genes may evolve preferentially by whole turns of the DNA helix"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Chromosome biology", "Gene regulation", "Mutation", "Molecular evolution", "Bacterial genomics", "intergenic spacers", "indels", "DNA helical repeat", "Bacteria, mainly Actinomycetota and Pseudomonadota", "Microbes", "Evolution", "Genes and RNA", "Genomes"]
related: [237, 120, 314, 119]
version: 3
released_at: "2026-12-17T16:21:40Z"
source: "https://conjectures.claude.com/genome-gazing/266"
---

# 266. Spacing between divergently transcribed bacterial genes may evolve preferentially by whole turns of the DNA helix

## Teaser

In sister species, one-turn differences in the spacing of divergently transcribed genes are 22% more frequent than expected, a preference nearly absent between convergent genes.

## Significance if true

Gene regulation can require two protein-binding sites to lie on the same face of the DNA helix. A half-turn change in their separation breaks this alignment, whereas a whole-turn change preserves it. A few families of bacterial regulatory sequences appear to have changed length by whole turns. If the conjecture is correct, similar changes in the promoter-containing DNA between divergently transcribed genes would make this pattern genome-wide. The helical turn would then join the codon as a favored unit of length change in bacterial DNA.

## Summary

Inserting half turns of DNA upstream of the *araBAD* promoter impairs its repression, whereas whole turns of about 11 bp have little effect [1][2]. Spacing differences of about one turn also occur naturally among CRISPR leaders [3], *Vibrio* enhancers [4], and some transcription factor sites [5][6]. Genomes of sister species, pooled across bacteria and archaea, now reveal a similar pattern in the DNA between genes transcribed away from each other. In these divergent spacers, length differences of one turn were 22% more frequent than expected from a smooth background fitted across sizes, whereas those of 1.5 turns were 18% less frequent (Fig. 1a, b). This whole-turn preference was weaker between tandemly oriented genes and nearly absent between convergent genes, whose promoters lie outside the spacer (Fig. 1c). The contrast with convergent genes recurred in several partly overlapping genome sets and was usually largest in Actinomycetota. In bacteria, promoter-containing divergent spacers may thus evolve preferentially by net changes of whole helical turns (best-fit period about 11.3 bp).

![A DNA helix between two divergent genes is one turn longer, a more frequent change that keeps two proposed proteins on the same face, or 1.5 turns longer, a less frequent change that puts them on opposite faces, above bars showing these changes 22% above and 18% below expectation and a whole-turn preference that is strongest in divergent, a little under half in tandem and near zero in convergent spacers.](figures/figure.svg)

**Fig. 1.** Divergent spacers, the DNA between genes transcribed away from each other, may evolve preferentially by whole helical turns in bacteria. (a) Net length changes between sister species are drawn as gains. One turn (11–12 bp) could keep bound proteins on the same helix face, whereas 1.5 turns (17 bp) could place them on opposite faces. Dashes mark proposed features. (b) In divergent spacers pooled across bacteria and archaea, one-turn changes are 22% more frequent, and 1.5-turn changes 18% less frequent, than expected from a smooth background fitted across change sizes. (c) Whole-turn preference is the log amplitude of the oscillation in frequency across change sizes (0 = none). It is 0.14 (interval 0.13–0.15) in divergent spacers and 0.062 in tandem spacers, which separate genes transcribed in the same direction. The preference is near zero in convergent spacers (control), which separate genes transcribed toward each other and lack those genes’ promoters. Each n counts length changes.

## Outcome

_None._

## Evidence

### E1. Genomes of sister species, pooled across bacteria and archaea, show that divergent spacers differ in length by one helical turn more often than expected.

Comparisons of sister species in 2,063 genera yielded 273,491 net length changes, each the sum of all indels in one divergent spacer. At the *araBAD* promoter, one turn is estimated at about 11 bp in vivo [2], longer than the canonical 10.5 bp. Changes of one turn (11–12 bp) were 22% more frequent than a smooth background predicted, whereas those of 1.5 turns (17 bp) were 18% less frequent (Fig. 2). This first peak and trough were followed by further peaks near 23, 33, and 45 bp. The period of this oscillation (11.0–11.4 bp) matches the helical repeat inferred in vivo at *araBAD* (11.1 bp) [2], not the 3-bp steps favored by deletions in bacterial pseudogenes [7]. Controls argued against the oscillation being an artifact of misannotated gene starts or wrongly paired spacers. To compare spacer types, the whole-turn preference was measured as the log amplitude of the oscillation, on a scale where 0.35 means about twice as many whole-turn as half-turn changes. The preference was 0.14 (interval 0.13–0.15) in divergent spacers, which lie upstream of both flanking genes. It was about half as strong in tandem spacers, which lie upstream of only one, and near zero in convergent spacers, which lie upstream of neither (Fig. 1c). Upstream of tRNA genes, the preference reached full strength (0.15–0.19) even when the neighboring gene was not transcribed divergently. The preference may therefore be linked to promoters rather than to divergent orientation.

![Paired columns show one-turn changes at 122% and 1.5-turn changes at 82% of their expected frequencies, each above a drawing of a divergent spacer that differs by that much DNA between two sister species.](figures/ev-representatives-chart.svg)

**Fig. 2.** Divergent spacers, the DNA between genes transcribed away from each other, differ between sister species by one helical turn more often than expected. Bars show frequencies of net length changes (summed indels per spacer) relative to a smooth background fitted across change sizes (dashed bars, 100%). Among 273,491 changes pooled from 2,063 bacterial and archaeal genera, those of one turn (11–12 bp, left) occur at 122% of the expected frequency, whereas those of 1.5 turns (17 bp, right) occur at 82%. Drawings below show each length difference, which can reflect a gain or a loss.

**Limitations.** The one-turn peak could partly reflect a general deletion bias seen even inside genes. In genomes about twice as distantly related, the whole-turn preference was halved for net length changes, though not for cleanly aligned indels.

- **Data:** NCBI GenBank/RefSeq assemblies, one per GTDB species (D2)
- **Inputs:** 19,991 NCBI assemblies, one per species in Genome Taxonomy Database (GTDB) release 226, of which 1,208 were archaeal and about 16,300 were annotated. They formed 4,763 disjoint sister pairs, with 273,491 changes in divergent spacers, 950,890 in tandem spacers, and 249,458 in convergent spacers.
- **Method:** A custom program counted net length changes of 4–70 bp in each spacer type. A cosine was fitted to the frequencies of change sizes relative to a smooth background, and its period was scanned with fixed and with free phase. The control for misannotation used coordinates independent of gene starts, and several subsets of the same genomes were analyzed separately. The threshold for distant pairs, the test with a tandem control and the promoter-motif test were specified in advance. The convergent control and the 11.2 bp period were exploratory choices informed by these data.
- **Outputs:** The frequency of each change size relative to the smooth background, the whole-turn preference of each spacer type and subset, and the best-fitting period for divergent spacers.

### E2. Gene coordinates from further sets of related genomes, pooled across taxa, again show a stronger preference for whole turns in divergent than in convergent spacers.

Net length changes were read directly from gene coordinates, without sequence alignment, in three partly overlapping sets of NCBI genomes. The main analysis used evolutionarily older changes, for which at least three of the six flanking proteins also differed. In the first set, the whole-turn preference (log amplitude) was near zero in convergent spacers, which served as the control, but 0.19 higher in divergent spacers (95% CI 0.18–0.21; Fig. 3). This excess had a best-fitting period of 11.3 bp and was still 0.11 for changes longer than those of the one-turn peak. The overall excess recurred in the other two sets (0.20 in each) and in 10,439 further pairs of sister species (0.18; Fig. 3). Most of the excess (0.15 in two sets) also remained when the spacer types were matched for length, short repeats, and A/T periodicity, a known 11-bp sequence pattern [8][9]. Earlier work showed that divergent transcription start sites favor particular spacings [10] and that, in *Buchnera*, spacer length is best conserved between divergent genes [11]. The pooled data now suggest that when divergent spacers do lengthen or shorten, the net change favors whole turns.

![In three NCBI genome sets and further sister species, bars for divergent spacers (genes pointing apart) show a whole-turn preference 0.19, 0.20, 0.20 and 0.18 above the zero line of the control, convergent spacers (genes pointing together).](figures/ev-pooled-chart.svg)

**Fig. 3.** Net length changes favor whole DNA turns more in divergent spacers, between genes transcribed apart, than in control convergent spacers, between genes transcribed toward each other. Bent arrows mark promoters. Bars show whole-turn preference (log amplitude of the oscillation in frequency across change sizes) in excess of the control. This excess is 0.19 (95% CI 0.18–0.21), 0.20, and 0.20 in three partly overlapping NCBI genome sets and 0.18 in further sister-species pairs. NCBI counts are evolutionarily older changes (at least three of six flanking proteins also differ) in divergent spacers, compared with 319,340, 590,922, and 23,299 in convergent spacers.

**Limitations.** The whole-turn excess could arise from the gain and loss of helically phased regulatory modules. Evolutionarily recent length changes best fit a period of 9.5–9.6 bp, short of the canonical 10.5-bp helical turn.

- **Data:** NCBI GenBank/RefSeq assemblies (D1); GTDB release 232 representatives
- **Inputs:** Gene coordinates from NCBI GenBank and RefSeq assemblies up to February 2026, for spacers of 30–700 bp on contigs of at least 20 kb. The first set contained 175,112 changes in divergent spacers and 319,340 in convergent spacers, the second contained 334,668 and 590,922, and the third contained 13,129 and 23,299. The 10,439 further sister pairs were GTDB release 232 representatives that were not among the GTDB release 226 sister-species genomes.
- **Method:** A custom program identified orthologous spacers from the strands and lengths of six consecutive genes and excluded array-like loci. In the further sister pairs, it used the lengths and protein identity of the two flanking genes. A logistic regression related spacer type to length change (7–60 bp), with an 11.2 bp cosine and a quadratic background in log length change, and periods of 9–14 bp were scanned. Intervals for the first two sets came from 300 bootstrap draws over species clusters, which were defined by shared proteins, and the third set used an independent implementation. The criteria specified in advance were a period of 10.8–11.6 bp and a lower 95% confidence bound on the excess above 0.03 overall and above zero beyond the one-turn peak.
- **Outputs:** The net length change of each matched spacer. For each genome set and range of change sizes, the whole-turn preference, its excess over convergent spacers, and the best-fitting period.

### E3. Genomes grouped by phylum show that the contrast between divergent and convergent spacers is clearest in Actinomycetota, especially *Streptomyces*, and is uncertain in Bacillota.

The excess whole-turn preference of divergent over convergent spacers was estimated separately for 93 well-sampled species clusters in the first of the three NCBI genome sets. The excess was positive in 86% of these clusters but varied among them more than expected by chance. An exploratory analysis grouped a wider selection of 221 large clusters by phylum. The excess (log amplitude) was 0.34 in Actinomycetota and 0.18 in Pseudomonadota (Fig. 4). By contrast, the estimate for Bacillota (0.05) could not be distinguished from zero, partly because their convergent as well as their divergent spacers favored whole turns. Three further analyses did detect an excess in Bacillota (0.09–0.14), but all three again ranked Actinomycetota first. Even without *Streptomyces*, Actinomycetota had an excess of 0.22–0.28 in these analyses. A fourth analysis, balanced by class, gave a pooled excess of only 0.11 (0.22 in *Streptomyces* and 0.09 in the remaining genomes; Fig. 4). The excess is therefore pronounced in *Streptomyces* but is not confined to this genus.

![Five bars run from a zero line marked by a convergent spacer to show how much more divergent spacers favor whole DNA turns: Actinomycetota (0.34) leads Pseudomonadota (0.18) and an uncertain Bacillota (0.05), and a class-balanced analysis puts Streptomyces (0.22) ahead of all other genomes (0.09).](figures/ev-phyla-chart.svg)

**Fig. 4.** Whole-turn preference, the tendency of intergenic spacers to gain or lose whole DNA turns, is compared across bacteria. Bars show its excess in divergent spacers, which contain promoters (bent arrows), over each group’s convergent spacers (control), which lack them. In an exploratory comparison (top), the excess is 0.34 in Actinomycetota (33 of 43 clusters are *Streptomyces*), 0.18 in Pseudomonadota and 0.05 in Bacillota. The Bacillota confidence interval (CI) includes zero, although three further analyses detected an excess (0.09–0.14, not plotted). An analysis balanced by taxonomic class (bottom) gives 0.22 in *Streptomyces* and 0.09 in the remaining genomes.

**Limitations.** The ranking of phyla could depend on the genera sampled, because most Actinomycetota clusters were *Streptomyces*. Some datasets showed no excess in several groups, including Bacillota and thermophiles, and archaea showed only a weak whole-turn preference.

- **Data:** NCBI GenBank/RefSeq assemblies (D1); GTDB release 232 taxonomy (D3); Recent NCBI isolate genomes (D4)
- **Inputs:** Older changes of the first NCBI set, in which 221 of the 260 largest species clusters had GTDB release 232 taxonomy. Two samples of GTDB release 232 representatives, one limited to genera A–L (without *Streptomyces*) and the other a random 1,923 of 6,675 genera. A further 1,002 NCBI isolate genomes released from September 3, 2025, to December 3, 2026 (478 disjoint sister pairs in 304 genera). A class-balanced set of 75,422 changes.
- **Method:** A custom program estimated the excess for each phylum, class, and genus. Species clusters were bootstrapped to obtain confidence intervals. A cluster counted as well sampled if both spacer types had at least 150 changes, and the Q statistic was used to test for heterogeneity among these clusters. Isolate genomes were included if they had no more than 200 contigs and an N50 of at least 50 kb.
- **Outputs:** The excess whole-turn preference of each species cluster, genus, class, and phylum, and of each dataset as a whole.

### E4. Indel positions in tandem spacers partly support selection as the cause of the preference, but comparisons of recent and older changes do not separate selection from mutation in turn-sized steps.

The whole-turn preference could arise from selection against changes that rotate upstream DNA by half a turn relative to the promoter (Fig. 1a). If so, whole turns should be favored mainly upstream of the promoter. In partial agreement, single indels in tandem spacers showed a stronger preference far upstream of the gene start (beyond 65 bp; log amplitude 0.21–0.26) than close to it (within 45 bp; 0.03–0.11). The preference was likewise stronger upstream than downstream of transcription start sites (in data mostly from *Streptomyces*) and of riboswitches (0.24 compared with 0.05). Alternatively, mutation itself could act in turn-sized steps, in which case recent changes should already favor whole turns. Gradual selection, by contrast, would leave recent changes with less than half the excess preference (divergent minus convergent) of older ones. Between species, younger single indels did favor whole turns as strongly as older ones, which argues against gradual selection. Similarly, recent changes had almost the same excess as older ones (ratio 0.97) in each of two NCBI sets, as expected from mutation or from selection that acts immediately. However, this ratio fell to 0.47 (95% CI 0.03–0.87) for changes longer than those of the one-turn peak in one set, and the most recent changes generally had a smaller excess or none. Whether the excess builds up over time therefore remains unsettled.

**Limitations.** Promoter-linked mutation in turn-sized steps fits the data about as well as selection does. New or rare variants already favored whole turns even in control spacers between convergent genes, sometimes more strongly than in divergent spacers.

- **Data:** NCBI GenBank/RefSeq assemblies (D1); Logan assemblies; GTDB release 232 representatives; published transcription start maps
- **Inputs:** Single indels in the tandem and divergent spacers of GTDB release 232 representatives from 1,923 genera, and published transcription start maps of up to 19 genomes. Riboswitch and leader elements in the 10,439 further sister pairs and, for a second comparison outside Bacillota, in 38,014 more pairs. Recent changes of the first NCBI set (6,101 in divergent and 8,056 in convergent spacers) and of the second (10,892 and 15,014). Variants from 9,587 strains of 649 species and from further NCBI gene coordinates. For a separate test, 628 new changes in divergent spacers between strains, 585 of them from short-read Logan assemblies of public isolates.
- **Method:** A custom program measured how far each single indel lay from the gene start and from the end of the upstream gene. The comparison around transcription start sites used mapped starts and the GTDB release 226 sister-species genomes. A change counted as recent if all proteins were identical across the 12 or 22 genes centered on its spacer, and as most recent if a single contig differed from ten or more others. Gradual selection was tested by comparing the 95% interval of the recent-to-older ratio with 0.5. The overall ratio test (7–60 bp), the test of new changes between strains and the comparison of variants in 649 species were specified in advance, whereas further analyses of subsets of recent changes were exploratory.
- **Outputs:** The whole-turn preference in each range of distances from the flanking genes, the excess in each age group, and the recent-to-older ratio of this excess in each genome set.

## Validation

_None._

## Follow-ups

*If spacing between divergently transcribed bacterial genes evolves preferentially by whole helical turns of DNA…*

### Q1. Do whole-turn changes that are normally silent alter gene expression when stress shifts DNA supercoiling?

Whole-turn changes may supply variation that is hidden in one environment but adaptive in another. In diverse bacteria, supercoiling helps relay environmental changes to genes [12], and in *Escherichia coli*, spacing within a promoter affects its response to supercoiling [13]. The favored 11.3-bp step is close to the 11.1-bp turn inferred in vivo at *araBAD*, so a change in DNA twist would misalign binding sites further for each added step. An answer could show whether related species evolve different stress responses through spacing alone.

### Q2. Do one-turn duplications create new binding sites for regulators that recognize direct repeats?

How regulatory networks grow may depend on which binding sites arise most easily. In *Streptomyces*, where the whole-turn preference is pronounced, the activator PimR binds a motif repeated every 11 bp [14], and in *Escherichia coli*, DnaA binding depends on motif spacing [15]. If one-turn changes include tandem duplications, one mutation could convert a lone motif into a PimR-type repeat without misaligning neighboring sites. Tracing these events might show that regulators binding direct repeats, unlike those binding palindromes, have a shortcut to new targets.

## Data sources

### D1. NCBI GenBank/RefSeq assemblies

Gene coordinates of public assemblies used to measure spacer lengths and their differences

- [GCA_031661015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031661015.1/)
- [GCA_013114915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013114915.1/)

### D2. NCBI GenBank/RefSeq assemblies, one per GTDB species

19,991 bacterial and archaeal genomes, one per species, used to count sister-species length changes

### D3. GTDB release 232 taxonomy

Species, genus, and phylum labels for 221 species-cluster representatives

### D4. Recent NCBI isolate genomes

1,002 isolate genomes released Sep 2025 to Dec 2026, 304 genera, used to count spacer length changes in sister pairs

## References

1. Dunn et al. 1984, Proceedings of the National Academy of Sciences. “An operator at -280 base pairs that is required for repression of araBAD operon promoter: addition of DNA helical turns between the operator and promoter cyclically hinders repression.” Inserting half-integral helical turns between the −280 *araC* operator and PBAD impaired *araBAD* repression, whereas 0, +11, and +31 bp insertions left repression nearly normal. [Link](https://doi.org/10.1073/pnas.81.16.5017)
2. Lee & Schleif 1989, Proceedings of the National Academy of Sciences. “In vivo DNA loops in araCBAD: size limits and helical repeat.” As *araI*–*araO2* spacing varied, *araBAD* promoter activity oscillated with 11.1 bp periodicity, implying an in vivo helical repeat of 11.1 bp per turn. [Link](https://doi.org/10.1073/pnas.86.2.476)
3. Santiago-Frangos et al. 2021, Current Biology. “Distribution and phasing of sequence motifs that facilitate CRISPR adaptation.” Across 15,274 CRISPR leaders, IHF binding sites and subtype-specific upstream motifs were identified, and the phasing of these motifs was critical for CRISPR adaptation. Leaders of closely related strains frequently differed by indels of 10–12 bp. [Link](https://doi.org/10.1016/j.cub.2021.05.068)
4. Brunwasser-Meirom et al. 2016, Nature Communications. “Using synthetic bacterial enhancers to reveal a looping-based mechanism for quenching-like repression.” Enhancers were predicted to tolerate 10–11 bp but not 5–6 bp indels, and looping lengths of 61 *Vibrio qrr* enhancers formed clusters about 11 bp apart. [Link](https://doi.org/10.1038/ncomms10407)
5. Shahid et al. 2025, Molecular Microbiology. “NrdR in Streptococcus and Listeria spp.: DNA Helix Phase Dependence of the Bacterial Ribonucleotide Reductase Repressor.” A genome survey found most *Streptococcus* species have 25–26 bp spacers between paired NrdR boxes, about one helix turn longer than the usual 15–16 bp elsewhere. [Link](https://doi.org/10.1111/mmi.15349)
6. Suvorova & Gelfand 2021, Frontiers in Microbiology. “Comparative Analysis of the IclR-Family of Bacterial Transcription Factors and Their DNA-Binding Motifs: Structure, Positioning, Co-Evolution, Regulon Content.” Comparative genomics predicted 4809 IclR-family binding sites, mostly centered 20–80 nt upstream of gene starts, with positional preferences oscillating at roughly one DNA-turn intervals. [Link](https://doi.org/10.3389/fmicb.2021.675815)
7. Danneels et al. 2018, Genome Biology and Evolution. “Patterns of Nucleotide Deletion and Insertion Inferred from Bacterial Pseudogenes.” Across 857 independent indels in bacterial pseudogenes, deletions but not insertions were biased toward lengths that were multiples of 3 nt, attributed to alternative end-joining. [Link](https://doi.org/10.1093/gbe/evy140)
8. Larsabal & Danchin 2005, BMC Bioinformatics. “Genomes are covered with ubiquitous 11 bp periodic patterns, the "class A flexible patterns".” Periodic T-skeleton patterns generating the 11 bp bias occurred indifferently in coding and noncoding regions, covering up to half of the genome in most prokaryotes, without relation to gene position. [Link](https://doi.org/10.1186/1471-2105-6-206)
9. Hosid et al. 2004, BMC Molecular Biology. “Sequence periodicity of *Escherichia coli* is concentrated in intergenic regions.” In *Escherichia coli* K-12, AA/TT dinucleotide periodicity near 11 bp was concentrated in intergenic regions, with a best-fit period of 11.3 ± 0.4 bp. [Link](https://doi.org/10.1186/1471-2199-5-14)
10. Warman et al. 2020, bioRxiv. “Widespread divergent transcription from prokaryotic promoters.” Divergent TSS pairs were most often 18 bp apart and were also enriched at 29, 23, 12, 10, or 7 bp, matching symmetrical pairing of −10 elements and TSSs on opposite strands. [Link](https://doi.org/10.1101/2020.01.31.928960)
11. Degnan et al. 2011, PLoS Genetics. “Sequence Conservation and Functional Constraint on Intergenic Spacers in Reduced Genomes of the Obligate Symbiont *Buchnera*.” Between two *Buchnera* species, intergenic spacer lengths correlated at 0.87 for divergent, 0.80 for convergent, and 0.78 for tandem genes. [Link](https://doi.org/10.1371/journal.pgen.1002252)
12. Forquet et al. 2021, mSystems. “Role of the Discriminator Sequence in the Supercoiling Sensitivity of Bacterial Promoters.” In distantly related bacteria, transcriptional responses to supercoiling changes, including those caused by environmental stresses, were associated with the sequence of one promoter element, the discriminator. [Link](https://doi.org/10.1128/msystems.00978-21)
13. Forquet et al. 2022, Nucleic Acids Research. “Quantitative contribution of the spacer length in the supercoiling-sensitivity of bacterial promoters.” In *Escherichia coli*, the distance between the −35 and −10 promoter elements affected expression after supercoiling changed, as predicted by a model of their relative rotation. [Link](https://doi.org/10.1093/nar/gkac579)
14. Barreales et al. 2018, Applied and Environmental Microbiology. “Promoter Engineering Reveals the Importance of Heptameric Direct Repeats for DNA Binding by Streptomyces Antibiotic Regulatory Protein–Large ATP-Binding Regulator of the LuxR Family (SARP-LAL) Regulators in Streptomyces natalensis.” In *Streptomyces natalensis*, binding sites defined for the SARP-type antibiotic regulator PimR comprised two 7-bp direct repeats separated by 4 bp (an 11-bp period), and binding appeared cooperative. [Link](https://doi.org/10.1128/aem.00246-18)
15. Stringer et al. 2024, Microbiology. “Mapping the Escherichia coli DnaA-binding landscape reveals a preference for binding pairs of closely spaced DNA sites.” In *Escherichia coli*, the regulator DnaA preferentially bound paired 9-bp motifs separated by 2 or 3 bp, and mutating either motif or altering their spacing disrupted binding. [Link](https://doi.org/10.1099/mic.0.001474)

## Related conjectures

- [237. Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some *Bacteroidales*](../../05-genome-rearrangement/237-two-turn-dna-periodicity/conjecture.md)
- [120. Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps](../../06-mobile-dna/120-seven-base-pair-steps-in-viral-dna/conjecture.md)
- [314. Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins](../../06-mobile-dna/314-rod-virus-capsid-homologs-in-bacteria/conjecture.md)
- [119. DNA methylation in *Naegleria* amoebae may target gapped palindromes that span about one helical turn](../../01-genetic-codes/119-methylation-at-gapped-palindromes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Spacing between divergently transcribed bacterial genes may evolve preferentially by whole turns of the DNA helix (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/266

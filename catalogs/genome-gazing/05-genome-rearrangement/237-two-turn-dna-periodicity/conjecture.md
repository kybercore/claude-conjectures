---
id: 237
title: "Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some *Bacteroidales*"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Chromosome biology", "Gut", "Chromosomes", "Recombination", "Microbial genomics", "Molecular evolution", "DNA sequence periodicity", "silent-site allele frequencies", "Prevotella", "73 Bacteroidales species", "Microbes", "Evolution", "Genes and RNA", "Genomes"]
related: [314, 266, 120, 262]
version: 1
released_at: "2026-12-17T16:21:20Z"
source: "https://conjectures.claude.com/genome-gazing/237"
---

# 237. Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some *Bacteroidales*

## Teaser

In hundreds of bacterial genomes, base composition oscillates roughly once every two turns of the DNA helix and stays in phase over about a kilobase.

## Significance if true

In a typical bacterial genome, particular bases tend to recur about once per turn of the DNA helix. In some members of the order *Bacteroidales*, however, the pattern repeats about every two turns. If the conjecture is correct, weak selection or gene conversion would maintain this longer periodicity by favoring the bases that fit it, both within and between genes. Through such a pattern, a genome could encode the spacing of proteins bound along its DNA.

## Summary

Earlier studies linked the one-turn periodicity of about 11 bp [1][2] to selection [3][4], but scans tuned to this period [5][6] would miss a two-turn pattern. An exploratory scan of 9,112 genomes from *Bacteroidales* and one order of *Verrucomicrobiota* now reveals 358 with a 21–22-bp periodicity that stays in phase over about a kilobase. Because this pattern predicts a preferred base at each position, alleles can be scored for their fit (Fig. 1a). In polymorphism data pooled from 73 *Bacteroidales* species with periodic genomes, alleles that fit the pattern, or the one-turn component within it, were slightly more common than those that did not. This excess appeared at both silent and intergenic sites and nearly vanished when the prediction was shifted out of phase (Fig. 1b). Weak selection on the DNA itself, or gene conversion biased toward the preferred base, may produce the excess and so maintain the periodicity (Fig. 1a).

![DNA helices carry a preferred base every turn in a typical bacterium and every two turns in some Bacteroidales, where mutation gives an allele that does not fit and a dashed arrow for weak selection or gene conversion leads back to the allele that fits, above bars showing that the slight excess of alleles that fit nearly vanishes out of phase and that new alleles that improve fit reach the higher frequency in 8 of 8 species.](figures/figure.svg)

**Fig. 1.** Weak selection or gene conversion may maintain a 21–22-bp sequence periodicity in some *Bacteroidales*. (a) Preferred bases (dots) recur about every helical turn in typical bacteria but every two turns in 358 genomes, mostly *Bacteroidales*. Alleles fit when they match these bases, and dashed lines mark proposed steps. (b) In a different set of *Bacteroidales* genomes, pooled slopes relate an allele’s chance of being more common to its fit to the periodicity, including the dominant one-turn component. Unchanging mutation bias alone predicts 0, whereas selection or a decaying periodicity predicts 1. Slopes are 0.61 at silent sites and 0.60 at intergenic sites, compared with 0.03 and 0.04 in the out-of-phase control, which shifts the predicted positions (arrows) of preferred bases. (c) In all eight *Bacteroidales* species, among silent mutations that change fit most, those that improve it reach slightly higher mean frequencies than those that worsen it, arguing against decay alone in these species.

## Outcome

_None._

## Evidence

### E1. Assemblies of 358 bacterial genomes, nearly all from *Bacteroidales*, contain a 21–22-bp periodicity that stays in phase over about a kilobase.

Public genome assemblies were scanned for a pattern in base composition that repeats about every two helical turns. Such a pattern combines a one-turn component, as seen in other bacteria [2][7], with a two-turn component that makes each turn differ from the next. The scan found the pattern in 349 *Bacteroidales* genomes and nine from the *Verrucomicrobiota* order RFP12, together 4% of the genomes in these orders (Fig. 2a). The pattern’s phase drifted only slowly along the DNA, with coherence halving every 1.0–1.2 kb in one *Prevotella* genome. In the 238 genomes with the strongest signal, the pattern also resembled a palindrome, with a symmetry score of 0.92 (Fig. 2b). For comparison, simulated palindromes scored 0.927, and nonpalindromic simulations scored 0.68. Such symmetry could reflect a protein dimer that binds every two turns. A partial precedent is the protein DifH, which binds 22-bp repeats at a limited set of loci in *Phocaeicola vulgatus* (*Bacteroidales*) [8]. Other bacterial proteins have been proposed to polymerize on constant-size tandem repeats, tentatively including 20–23-nt units [9] (about two turns), or, in a disputed in vitro study, to sheathe DNA [10]. Likewise, a sequence-specific protein may line the chromosome at sites marked by the periodicity.

![Under DNA with a preferred base every two helical turns for about a kilobase, bars count 349 Bacteroidales and nine Verrucomicrobiota genomes with the periodicity among 9,112 scanned, and a second chart shows symmetry scores of 0.92 for the 238 genomes with the strongest signal, 0.927 for simulated palindromes and 0.68 for simulated nonpalindromes.](figures/ev-signal-chart.svg)

**Fig. 2.** An exploratory scan of 9,112 genomes found 358 with a 21–22-bp periodicity in base composition. (a) Preferred bases (dots and ticks) recur every two helical turns and stay in phase over about a kilobase. Bars count the 349 *Bacteroidales* and nine *Verrucomicrobiota* genomes with this pattern. (b) Palindromic symmetry, the pattern’s resemblance to its reverse complement, scored 0.92 in the 238 genomes with the strongest signal, vs. 0.927 for simulated palindromes and 0.68 for nonpalindromes (control patterns simulated without symmetry). Such symmetry is not unique, since 40 other strongly periodic genomes scored 0.98 (not shown).

**Limitations.** Periodicity alone does not show protein binding, because processes such as DNA repair in constant-length steps could also produce it. The selection tests used different genomes and do not address long-range phase or protein binding.

- **Data:** GTDB release 232 (D1); NCBI GenBank/RefSeq assemblies (D5)
- **Inputs:** From a collection of 197,466 genomes, all 9,112 *Bacteroidales* and RFP12 genomes were scored, together with the 1,510 most strongly periodic others (54 phyla, at most four per family). The 358 genomes with the periodicity span 26 genera and include 207 *Prevotella* genomes (for example, NC_022111.1). The 948 comparison genomes came from the 1,510 others.
- **Method:** A custom program measured periodicity in base composition, odd harmonics and phase coherence by distance. The criteria for the 21–22-bp periodicity included a z score above 8 at long distances and above 4 for odd harmonics. Autocorrelation at 300–1,100 bp also had to exceed 0.25 of that at 60–250 bp. These cutoffs were chosen after the data were inspected. Another 275 genomes with long-range phase were excluded because they lacked firm odd harmonics or had a 10.50-bp period. Palindromic (dyad) symmetry was measured with a strand-independent test.
- **Outputs:** The odd-harmonic statistic of each genome, symmetry scores, phase coherence by distance, and the set of genomes that met the cutoffs.

### E2. Polymorphism data pooled from 73 *Bacteroidales* species show a slight excess of alleles that fit the periodicity or its one-turn component.

In 17 species with periodic genomes, the two alleles at each SNP were scored for their fit to the periodicity of the flanking DNA. The better-fitting allele was the more common one at just over half of silent SNPs (median 52.3%; Fig. 3a). To test whether selection could explain this slight excess, an allele’s chance of being more common was regressed on its fit. Selection alone should give a slope of 1, as would a decaying periodicity, whereas a stationary (unchanging) mutational bias should give 0. At silent sites, the pooled slope was 0.61 (95% CI 0.56–0.66) but fell to 0.03 when the periodicity was shifted out of phase (the phase control; Fig. 3b). At least 16 of the 17 species had clearly positive slopes, which argues against a stationary bias alone. Pooled and two-turn slopes (0.61, 0.63) exceeded the 0.27–0.49 of a mutation-only simulation at a diversity (θ = 0.15) above any measured. At A/T and G/C SNPs, which are not subject to GC-biased gene conversion, the slope remained above those of the simulation and the phase control. Another 56 species also showed a slight excess at silent sites (median 50.7%; Fig. 3a), with a similar slope even when only the two-turn component was scored. The excess extended to their intergenic sites, with a pooled slope of 0.60 (0.04 in the phase control; Fig. 1b) and clearly positive slopes in 21 of the 56 species. Codon usage alone therefore does not explain the excess, which may reflect weak selection on the DNA itself or gene conversion biased toward the better-fitting allele.

![The better-fitting allele is the more common one at a median 52.3% of silent SNPs in 17 Bacteroidales species and 50.7% in 56 others, and slopes of 0.61 for the periodicity and for its one-turn component compare with 0.03 in the out-of-phase control.](figures/ev-alleles-chart.svg)

**Fig. 3.** Alleles that fit the flanking DNA’s periodicity (regularly spaced preferred bases) are in slight excess across 73 pooled *Bacteroidales* species. (a) The better-fitting allele is more common at a median 52.3% of silent SNPs in 17 species and 50.7% in 56 others. (b) Pooled slopes relate an allele’s chance of being more common to its fit. The slope is 0.61 for the whole periodicity (95% CI 0.56–0.66) and 0.61 for its one-turn (about 11-bp) component. The slope falls to 0.03 in the out-of-phase control, which turns the two-turn and one-turn components each by a quarter of its own period.

**Limitations.** Codon selection or changing mutational bias could contribute to the excess. The two-turn slope was significant in only 12 of 17 species, a sample that was mostly non-independent *Prevotella* and omitted *Porphyromonas* with imprecise, near-zero slopes.

- **Data:** GTDB release 232 (D1); NCBI GenBank/RefSeq assemblies (D5); Control genomes (D4)
- **Inputs:** GenBank and RefSeq assemblies of 20 species with periodic genomes (7–60 genomes each), chosen from 301 screened in GTDB R232. The 17 with adequate power were 13 *Prevotella* (including *P. histicola*, GCF_018128125.1), *Alloprevotella tannerae* (GCF_000159995.1), *Porphyromonas pasteri* (GCF_000700805.1), *Onthomorpha* sp004551865 (GCA_945871865.1), and UBA6398 sp963660485 (GCA_963591155.1). Another 57 *Bacteroidales* species from 12 genera were chosen for a two-turn spectral peak, and 56 of them gave estimates. The four nonperiodic species were Prevotella copri_B, P. copri_K, *Bacteroides fragilis*, and *B. caccae*.
- **Method:** The 20 species needed a two-turn spectral peak of at least 1.15 times background or a one-turn peak of at least twice background, and 12 qualified on the one-turn peak alone. Genomes were aligned with minimap2, and genes were predicted with pyrodigal. A custom program scored fit from monomorphic flanking DNA, omitting the nearest 6 bp on each side. Major-allele status was related to fit by logistic regression at nonsingleton biallelic SNPs. Slopes were bootstrapped in 50-kb blocks and pooled by random effects. The 17 species were those of the 20 with a standard error below 0.3, whereas all 56 further species with an estimate were pooled (39 met this limit at silent sites and 16 at intergenic sites). This test and its threshold (a slope of at least 0.45 after adjustment for neighboring bases and gene composition) were specified in advance.
- **Outputs:** The folded slope and its standard error for each species, with two-turn, one-turn, and phase-control estimates, and pooled slopes by site class (silent or intergenic) and SNP type.

### E3. Outgroup comparisons in eight species show that newly arisen silent alleles also reach slightly higher frequencies when they improve the fit to the periodicity.

To test whether the excess of better-fitting alleles is merely the remnant of a decaying ancestral periodicity, outgroup genomes were used to identify the newly arisen (derived) allele at each silent SNP. Under selection, but not under decay alone, derived alleles that improve the fit should reach higher frequencies than those that worsen it, as reported for the periodicity of nucleosomal DNA in *Drosophila* [11]. Indeed, all eight species, six of them *Prevotella*, showed this difference in mean frequency at the SNPs with the largest effect on fit (Figs. 1c, 4a). The selection coefficient, estimated from allele frequencies on the assumption of a constant population size, also rose with fit to the periodicity (pooled slope 1.31, 95% CI 1.14–1.49; Fig. 4b). By contrast, rotating the phase of the periodicity (the phase control) in four of the species gave slopes of only −0.46 to 0.21 (Fig. 4b). In addition, changes that improve the fit were enriched among fixed differences between species relative to polymorphisms within them (pooled McDonald–Kreitman ratio 1.37, 95% CI 1.22–1.54). Together, these results argue against decay as the sole explanation in the eight species.

![New silent alleles that improve fit to the periodicity have the higher mean frequency in all eight species and those that worsen it in none, and the estimated selection coefficient rises with fit with a slope of 1.31, against −0.46 to 0.21 in an out-of-phase control and zero expected from decay alone.](figures/ev-polarised-chart.svg)

**Fig. 4.** New silent alleles reach slightly higher frequencies when they improve fit (match to the periodicity’s preferred bases), arguing against decay of an ancestral periodicity as the sole explanation in these eight species. (a) Outgroups identify new alleles. At SNPs that change fit most, improving alleles have a higher mean frequency than worsening alleles in all eight species (six *Prevotella*). (b) The estimated selection coefficient rises with fit (pooled slope 1.31, 95% CI 1.14–1.49), whereas decay alone predicts zero slope. The out-of-phase control, which shifts the periodicity along the sequence, gives slopes of −0.46 to 0.21 in four of the species.

**Limitations.** The trends could reflect codon context or a recently lost mutational bias rather than selection for periodicity. Decay remains possible in 17 other species, where an imprecise test found no clear frequency advantage for better-fitting alleles.

- **Data:** GTDB release 232 (D1); Outgroup genomes (D3); Species reference genomes (D2)
- **Inputs:** Fourfold-degenerate sites in *Prevotella melaninogenica*, P. melaninogenica_B, *P. nanceiensis*, *P. intermedia*, *P. jejuni*, *P.* sp963644035, *Alloprevotella tannerae*, and UBA6398 sp963660485. The outgroups of each species were two GTDB R232 representatives of the same genus, at Mash distances of 0.045–0.126 (for example, GCF_000613945.1 and GCF_031191185.1 for *P. intermedia*). Polymorphic intergenic indels came from 54 species with the periodicity and 20 without it.
- **Method:** Orthologs were identified as MMseqs2 reciprocal best hits (at least 50% identity and 70% coverage) and aligned by codon. A custom program modeled the frequency spectra of derived alleles while allowing for polarization error [12], which was estimated at monomorphic sites. Spectra were projected to ten genomes, divided into five bins of fit and bootstrapped 20 times. Mean frequencies were compared in the half of SNPs that change fit most. The McDonald-Kreitman ratio is the ratio of improving to worsening changes among fixed differences divided by that among polymorphisms. Fixed and polymorphic indels were compared for how often they span whole periods rather than half periods. The thresholds for the pooled slope (a lower confidence limit above 0.2) and for individual species (a frequency difference above 0.05 or a McDonald-Kreitman ratio above 1.5) were specified in advance. The separate frequency test required a lower confidence limit above 0.5. The limit on outgroup distance (Mash distance 0.13) was chosen post hoc and excluded two species with positive slopes (*P. salivae* and *P. oris*).
- **Outputs:** For each species, the polarized slope, mean frequencies of derived alleles that improve or worsen the fit, counts of fixed and polymorphic changes, and the McDonald-Kreitman ratio with its *P* value. For each species group, the slope comparing fixed with polymorphic indels.

## Validation

_None._

## Follow-ups

*If weak selection or gene conversion maintains a two-turn (21–22-bp) DNA periodicity in some Bacteroidales…*

### Q1. Does the periodicity arise and fade as lineages gain and lose one DNA-packaging protein?

Gaining a single DNA-binding protein could change which bases are favored throughout a genome. In the archaeon *Thermococcus kodakarensis*, periodic motifs help position histones [13], whereas such periodicity is undetectable genome-wide [14] in two halophilic archaea whose histones bind sparsely. The two-turn pattern is patchy even within the genus *Prevotella* yet recurs in another phylum, as if following a transferable gene. An answer might show whether a chromosomal protein arrives first and its positioning code evolves afterward.

### Q2. Does the periodicity act as a one-way filter on gene transfer between close relatives?

Weak selection, summed over thousands of bases, could influence which foreign genes a bacterium keeps. *Pseudomonas aeruginosa* seems to selectively retain acquired genes with codon usage like its own [15], and bacterial chromosomes appear to disfavor incoming genes with misoriented architectural motifs [16]. Selection would penalize DNA lacking the pattern only in periodic species, so these might donate marginally useful genes more readily than they accept them. Such asymmetry could show that base spacing steers gene flow, even among *Prevotella* species.

## Data sources

### D1. GTDB release 232

Species clusters, representatives, and genome-quality metadata used to choose conspecific *Bacteroidales* genomes and outgroups

### D2. Species reference genomes

One reference assembly each for 17 of the 73 *Bacteroidales* species in the allele-frequency tests

- [GCF_000477535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000477535.1/)
- [GCF_900637655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637655.1/)
- [GCF_019375915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019375915.1/)
- [GCF_018128125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018128125.1/)
- [GCF_002763535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002763535.1/)
- [GCF_018128105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018128105.1/)
- [GCF_900454935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900454935.1/)
- [GCF_020735905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020735905.1/)
- [GCF_018127965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018127965.1/)
- [GCF_019930605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019930605.1/)
- [GCF_040427935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040427935.1/)
- [GCF_000185145.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000185145.2/)
- [GCA_963644035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963644035.1/)
- [GCF_000159995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000159995.1/)
- [GCA_963591155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963591155.1/)
- [GCF_000700805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000700805.1/)
- [GCA_945871865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_945871865.1/)

### D3. Outgroup genomes

Two congeneric assemblies per polarized species, used to orient derived alleles

- [GCF_000163055.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000163055.2/)
- [GCA_052173735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052173735.1/)
- [GCF_000613945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000613945.1/)
- [GCF_031191185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031191185.1/)
- [GCF_018127925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018127925.1/)
- [GCF_000144405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000144405.1/)
- [GCF_013267595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013267595.1/)
- [GCF_018127965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018127965.1/)
- [GCA_963586715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963586715.1/)
- [GCA_963661195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963661195.1/)
- [GCF_015259125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015259125.1/)
- [GCA_015259305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015259305.1/)
- [GCA_963626585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963626585.1/)
- [GCA_963644855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963644855.1/)

### D4. Control genomes

References of Prevotella copri_B, P. copri_K, *Bacteroides fragilis*, and *B. caccae*, lacking the periodicity

- [GCF_026015735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026015735.1/)
- [GCF_026015665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026015665.1/)
- [GCF_018292185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018292185.1/)
- [GCF_016889745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016889745.1/)

### D5. NCBI GenBank/RefSeq assemblies

Conspecific public genome assemblies, isolates and metagenome-assembled, 7–55 per species in the 17-species set

## References

1. Larsabal & Danchin 2005, BMC Bioinformatics. “Genomes are covered with ubiquitous 11 bp periodic patterns, the "class A flexible patterns".” Ubiquitous about 11-bp periodic T-skeleton patterns covered up to half of prokaryotic genomes, generated the 11-bp bias, and were hypothesized to shape the nucleoid. [Link](https://doi.org/10.1186/1471-2105-6-206)
2. Worning et al. 2000, Nucleic Acids Research. “Structural analysis of DNA sequence: evidence for lateral gene transfer in *Thermotoga maritima*.” Structural periodicity analysis of 24 complete genomes found a typical 11-bp period in Bacteria, 10 bp in Archaea, and 10.2 bp in *Saccharomyces cerevisiae*. [Link](https://pubmed.ncbi.nlm.nih.gov/10637321/)
3. Atzinger & Lawrence 2020, PLoS Genetics. “Selection for ancient periodic motifs that do not impart DNA bending.” Dinucleotide periodicity (about 10–11 bp) was under selection, showed a single genomic period, extended over at least a kilobase in *E. coli*, and occurred in some large lytic phages, including two *Erwinia* phages. A binding partner, such as a helicase, motor protein, or other processive protein, was considered likely, but the results were judged inconsistent with a role in DNA compaction. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7537859/)
4. Cohanim et al. 2006, Journal of Molecular Evolution. “Specific Selection Pressure at the Third Codon Positions: Contribution to 10- to 11-Base Periodicity in Prokaryotic Genomes.” Proposed that specific selection pressure at third codon positions contributed to the 10–11-base periodicity observed in prokaryotic genomes. [Link](https://doi.org/10.1007/s00239-005-0258-1)
5. Abel & Mrázek 2012, BMC Genomics. “Differences in DNA curvature-related sequence periodicity between prokaryotic chromosomes and phages, and relationship to chromosomal prophage content.” Across 168 large phage genomes, curvature-related A-tract periodicity scored within 9.5–11.5 bp periods was weaker than in 1025 prokaryotic chromosomes, strong signals being generally absent. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3431218/)
6. Mrázek 2010, Journal of Bacteriology. “Comparative Analysis of Sequence Periodicity among Prokaryotic Genomes Points to Differences in Nucleoid Structure and a Relationship to Gene Expression.” Applied a method for mapping periodic signals near the DNA helical repeat along chromosomes to 1,025 prokaryotic chromosomes, and found the signal confined to several segments in most genomes, with large differences among prokaryotes in its strength and persistence. [Link](https://doi.org/10.1128/JB.00149-10)
7. Lehmann et al. 2014, Nucleic Acids Research. “The structural code of cyanobacterial genomes.” Strong about 11-bp AT-tract periodicity was largely confined to the unicellular SPM cyanobacterial clade, sat mainly in coding regions, and was encoded preferentially at first and third codon positions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4132750/)
8. Rassadkina et al. 2026, bioRxiv. “A microbiota-dependent fitness locus promotes intraspecies competition and cell envelope resilience in gut bacterium *Phocaeicola vulgatus*.” ChIP-seq showed that DifH, an HU-HIG protein of *Phocaeicola vulgatus*, bound repeats of a 22-bp unit at its own promoter and a limited set of other loci; only a small subset of the motif’s genomic sites was occupied. [Link](https://doi.org/10.64898/2026.11.24.768882)
9. Subirana & Messeguer 2020, Journal of Bacteriology. “Unique Features of Tandem Repeats in Bacteria.” Noncoding tandem repeats of constant size (52 nt, or 20–23 and 40–43 nt) recurred in unrelated bacteria without sequence conservation. Proteins polymerizing on them were proposed to stabilize the nucleoid, tentatively for the shorter class. [Link](https://doi.org/10.1128/JB.00229-20)
10. Hocher et al. 2023, Nature Microbiology. “Histones with an unconventional DNA-binding mode in vitro are major chromatin constituents in the bacterium *Bdellovibrio bacteriovorus*.” The *Bdellovibrio bacteriovorus* histone Bd0055 bound DNA end-on in vitro, forming a sheath of dimers encasing straight DNA at one dimer per 2.5 bp. By contrast, Hu et al. 2024 (Nucleic Acids Research, doi:10.1093/nar/gkae485) found that it bends DNA. [Link](https://doi.org/10.1038/s41564-023-01492-x)
11. Langley et al. 2014, PLoS Genetics. “Nucleosomes Shape DNA Polymorphism and Divergence.” In *Drosophila melanogaster*, SNP frequency spectra showed about 10-bp periodic skews across nucleosomes paralleling divergence, with preferred alleles at higher frequencies, implicating selection. [Link](https://doi.org/10.1371/journal.pgen.1004457)
12. Glémin et al. 2015, Genome Research. “Quantification of GC-biased gene conversion in the human genome.” Simulations showed polarization errors biased gBGC inference from derived allele frequency spectra, so the proposed method incorporated polarization errors while jointly estimating gBGC and mutation bias. [Link](https://doi.org/10.1101/gr.185488.114)
13. Nalabothula et al. 2013, BMC Genomics. “Archaeal nucleosome positioning in vivo and in vitro is directed by primary sequence motifs.” In *Thermococcus kodakarensis* and *Methanothermobacter thermautotrophicus*, archaeal nucleosomes were positioned by the same sequence motifs as eukaryotic nucleosomes, including helically phased dinucleotide repeats. [Link](https://doi.org/10.1186/1471-2164-14-391)
14. Sakrikar et al. 2023, mBio. “The Hypersaline Archaeal Histones HpyA and HstA Are DNA Binding Proteins That Defy Categorization According to Commonly Used Functional Criteria.” The sole histones of *Halobacterium salinarum* and *Haloferax volcanii* bound the genome infrequently, and the genome-wide dinucleotide periodicity known to facilitate histone binding was undetectable in both species. [Link](https://doi.org/10.1128/mbio.03449-22)
15. Callens et al. 2021, Microbial Genomics. “Evolutionary responses to codon usage of horizontally transferred genes in Pseudomonas aeruginosa: gene retention, amelioration and compensatory evolution.” In *Pseudomonas aeruginosa*, codon usage of transferred genes converged toward that of the core genome, apparently mainly through selective retention of genes whose usage was already similar. [Link](https://doi.org/10.1099/mgen.0.000587)
16. Hendrickson et al. 2018, PLoS Genetics. “Chromosome architecture constrains horizontal gene transfer in bacteria.” In bacterial genomes, eight-base architectural motifs in recently acquired genes were more strand-biased nearer the replication terminus, suggesting selection against acquiring genes with wrongly oriented motifs. [Link](https://doi.org/10.1371/journal.pgen.1007421)

## Related conjectures

- [314. Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins](../../06-mobile-dna/314-rod-virus-capsid-homologs-in-bacteria/conjecture.md)
- [266. Spacing between divergently transcribed bacterial genes may evolve preferentially by whole turns of the DNA helix](../../05-genome-rearrangement/266-helical-turns-between-genes/conjecture.md)
- [120. Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps](../../06-mobile-dna/120-seven-base-pair-steps-in-viral-dna/conjecture.md)
- [262. A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence](../../06-mobile-dna/262-a-nucleosome-in-two-parts/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Weak selection or gene conversion may maintain a two-turn DNA sequence periodicity in some *Bacteroidales* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/237

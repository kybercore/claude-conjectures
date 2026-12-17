---
id: 168
title: "Restriction-like nucleases may cut DNA at short palindromes in sponge, sea anemone, and catshark samples"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Invertebrates", "Vertebrates", "DNA/RNA binding", "Marine", "DNA-binding and RNA-binding proteins", "Nucleases", "Data artifacts", "Fishes", "Molecular biology", "Genomics", "restriction-like cutting", "read-end motifs", "sponge symbionts", "Catshark Scyliorhinus, sea anemones, sponge Murus, and its microbes", "Animals", "Microbes", "Genes and RNA", "DNA reads"]
related: [33, 264, 31, 119]
version: 4
released_at: "2026-12-17T16:20:38Z"
source: "https://conjectures.claude.com/genome-gazing/168"
---

# 168. Restriction-like nucleases may cut DNA at short palindromes in sponge, sea anemone, and catshark samples

## Teaser

Sequencing reads start within these degenerate palindromes up to 322 times as often as expected, at positions that imply restriction-like sticky ends.

## Significance if true

Bacteria make restriction enzymes that cut DNA at short palindromes. Apart from isolated reports, animal nucleases are thought to lack this specificity. If the conjecture is correct, some DNA from catshark muscle, sea anemones, and a sponge would be cut at such palindromes, probably after death or cell lysis. Because sequencing reads begin at these cuts, public archives could reveal new nucleases, whether microbial or animal. Genomic data would thus record enzyme activity as well as DNA sequence.

## Summary

Animal DNA does not always break at random. Particular motifs mark the ends of cell-free DNA [1][2] and the programmed chromosome breaks of a nematode [3], and even apoptotic cleavage, sometimes described as nonspecific [4], favors symmetric sequences [5][6]. Restriction enzymes, however, have only rarely been reported from animals [7]. Public sequencing data now reveal a restriction-like pattern in the sponge *Murus hirondellei*, two sea anemones, and two catshark muscle samples. In each case, reads start preferentially within short, degenerate palindromes, at positions that imply four-base sticky ends (Fig. 1a). Reads from the sponge, for example, start at TCATGA about 249 times as often as at nearby positions. Reads from its abundant microbes show a similar excess, so the pattern is not confined to the host genome. The DNA in these samples may therefore have been cut at short palindromes before sequencing, probably by nucleases acting after death or cell lysis.

![Reads start at scattered positions in a typical animal sample but line up within a palindrome in some sponge, sea anemone, and catshark samples, suggesting an unidentified nuclease that leaves four-base sticky ends, and bars show 11.5- to 322-fold excesses of read starts, against 3.5 or less in controls, and 60 of 61 microbial groups in the sponge sample cut like the host.](figures/figure.svg)

**Fig. 1.** Unidentified nucleases (microbial or animal) may cut DNA at short, degenerate palindromes in some animal samples. (a) Sequencing reads start (dots) at DNA breaks, so aligned starts (sponge palindrome shown) suggest a restriction-like cut (dashed, proposed) leaving four-base sticky ends, probably after death or lysis. (b) Bars show observed divided by expected read starts at the marked position in each palindrome (log scale, where 1 means no excess and n counts samples). Starts are enriched about 249-fold in the sponge *Murus*, 322-fold in the sea anemone *Entacmaea* (higher of two species, vs. 11.8-fold at another palindrome in *Anthopleura*, not shown), and 26.8- and 11.5-fold in catshark muscle (scored at CYRGAA, where Y is C or T and R is A or G). Control bars give the highest ratio at unrelated palindromes (*Murus*, 0.8), at positions shifted from the cut (*Entacmaea*, 3.5), and in blood (catshark, 0.87). (c) In *Murus*, 60 of 61 microbial groups (contigs sorted by composition and coverage) appear cut at 0.53–1.49 times the rate of host DNA. The one uncut group is probably a contaminant.

## Outcome

**Being tested** *by* Anthropic

## Evidence

### E1. PacBio HiFi reads from the sponge *Murus hirondellei* start at the palindrome TCATGA far more often than expected.

Each read begins at a DNA break, so a site-specific nuclease should concentrate read starts at the position that it cuts. In DNA from the sponge host, 1,244 starts mapped to T^CATGA (^ marks the cut), about 249 times the number expected from nearby positions. Three observations argue against an artifact of read mapping or library preparation. First, starts were not enriched at four unrelated palindromes (0.3- to 0.8-fold). Second, the excess at T^CATGA recurred in microbial reads (154- and 168-fold) when two samples of the same sponge were sequenced after amplification. Third, the excess did not appear in five unrelated organisms sequenced in the same way. The data also indicate the structure of the DNA ends. Cutting both strands at T^CATGA would leave the central CATG on both fragments, so reads from the two fragments should overlap by four nucleotides. The overlap had exactly this length in all eight affected sequencing runs examined from *Murus* and other species. The reads thus imply four-base 5′ sticky ends, like those left by a restriction enzyme (Fig. 1a).

**Limitations.** The default explanation is that a microbe or phage, not the sponge, supplies the nuclease. Only 30–44% of excess read starts lay at sequences with a palindromic center, so the site is degenerate.

- **Data:** Sequence Read Archive; Logan SRA assemblies (D5); PacBio HiFi reads
- **Inputs:** Sampled reads from one *Murus hirondellei* PacBio HiFi run (ERR14842685, PRJEB88306) and that run’s Logan contigs of at least 3 kb. Two amplified *Murus* libraries (ERR14842683 and, from the second sample, ERR14842686). Amplified control runs from *Hydra*, a moss, a moth, a mussel, and an acoel worm, all with the same amplification primer (ERR15170288, ERR15378469, ERR14886540, ERR14842644, ERR14749946).
- **Method:** The sites in all species were identified in an exploratory screen. A custom program mapped the first and last 60 nucleotides of each read to contigs and counted both ends as starts. The host count at T^CATGA used 40-mers and took its expected value from six nearby positions, each shifted by a few nucleotides. Counts for the unrelated palindromes (^GTAC, ^GATC, ^AGCT, and ^GCGC) and the amplified libraries used exact, unique 31-mers and took their expected values from site frequencies in the contigs. The five control runs and one amplified *Murus* library were scored by the ratio of CATGA to the control sequence GTACA at read starts.
- **Outputs:** Observed read starts, expected read starts, and their ratio for each palindrome and run.

### E2. HiFi reads from two sea anemones also start preferentially at palindromes, which differ between the species.

In *Entacmaea quadricolor*, 11,641 read starts mapped to TC^AATTGA (^ marks the cut), 322 times the number expected from the frequency of this palindrome inside reads (Figs. 1b, 2). The position of the cut was precise, as a shift of even one nucleotide reduced the excess to 3.5-fold or less. The sequence of the site was more variable: starts were also enriched at other palindromes centered on AATT and at some nonpalindromic variants, although sequences with a palindromic center accounted for 72–94% of the excess starts. A weaker excess at AATTGA (2.9-fold) also appeared in an *Entacmaea* individual that another laboratory sequenced with short reads. In the second species, *Anthopleura elegantissima*, the preferred site was instead T^MATKA (M is A or C, and K is G or T), which includes the T^CATGA site of the sponge *Murus*. Starts were enriched 11.8-fold at T^MATKA, compared with at most 1.8-fold at nearby positions and unrelated palindromes. Another count in *A. elegantissima* reads (SRR31568874), at sites conserved between anemones and thus from the host, gave a 13-fold excess, compared with 1.0- and 1.4-fold in two related species. In both anemones, as in the sponge, the position of the cut implies four-base 5′ sticky ends.

![Beside each sea anemone’s palindrome, drawn with reads stacked at the cut and one shifted read, log-scale bars show that read starts are 322 times the expected number at TC^AATTGA in Entacmaea quadricolor, against at most 3.5 at shifted positions, and 11.8 times at T^MATKA in Anthopleura elegantissima, against at most 1.8 at nearby positions and unrelated palindromes.](figures/ev-anemone-chart.svg)

**Fig. 2.** PacBio HiFi reads from two sea anemones start preferentially at different palindromes (^ marks the implied cut). Drawn reads mark start positions, not counts. Bars give read starts divided by the number expected from each site’s frequency inside reads, in one run per species. In *Entacmaea quadricolor* (top), starts are enriched 322-fold at TC^AATTGA, compared with at most 3.5-fold at control positions shifted by one base or more. In *Anthopleura elegantissima* (bottom), starts are enriched 11.8-fold at T^MATKA, compared with at most 1.8-fold at control sites, which are nearby positions or unrelated palindromes.

**Limitations.** Microbes or laboratory carryover could explain the cuts, because the sites include bacterial restriction targets [8]. One of 44 bait-capture controls from other species showed stronger AATTGA read-start enrichment than nearly all 27 positive *Entacmaea* runs.

- **Data:** Sequence Read Archive; PacBio HiFi reads; newly assembled contigs
- **Inputs:** One PacBio HiFi run each of *Entacmaea quadricolor* (SRR28033111, PRJNA1076568) and *Anthopleura elegantissima* (SRR31568874), with their contigs, and the *Entacmaea* genome (GCA_024752375.1). Runs of *Stichodactyla haddoni* (SRR28033109) and *Heteractis doreensis* (SRR28033110) from the *Entacmaea* project, and *Entacmaea* short reads from another laboratory (SRR8614884). A further 149 bait-capture libraries, 105 from *Entacmaea* (SRR28032742 and SRR31716547 are one data set deposited twice) and 44 from other species (PRJNA1198303, PRJNA1077370), and six *Anthopleura* nanopore runs (PRJNA700526). For the survey, 93 cnidarian and 70 sponge HiFi runs.
- **Method:** A custom program mapped read ends to the contigs of the same run, counted them as starts, and recovered the sequence on both sides of each break. The count at each palindrome or nearby (shifted) position was divided by the count expected from read interiors. In the bait-capture libraries, starts at ^AATTGA were compared with starts at scrambled control sequences. The survey used the first reads of each run.
- **Outputs:** Observed and expected read starts at each palindrome in each run, and their ratio.

### E3. Illumina reads from two catshark muscle samples start preferentially at another palindrome, whereas reads from blood do not.

In the cloudy catshark (*Scyliorhinus torazame*), the preferred site was the degenerate palindrome TT^CYRGAA (Y is C or T, and R is A or G). Cutting at the marked position (^) would leave four-base sticky ends, as in the sponge and anemones, and would yield reads that begin with CYRGAA. In the two muscle samples, this sequence was 26.8 and 11.5 times as frequent at read starts as inside reads. By contrast, the ratio was 0.87 and 0.86 in two blood samples from the same sequencing batch, and it did not exceed 2.8 in a shallow screen of other cartilaginous fishes (Fig. 3). These ratios ignore the bases before the cut, which also affect how often a site is cut. When the reads were mapped to recover those bases, one variant of the site, TT^CCAGAA, was 141 and 69 times as frequent at read starts in the two muscle samples as inside blood reads. Finally, the cuts were not confined to the shark’s genome: both muscle samples contained a bacterium of the class Mollicutes that was nearly undetectable in blood, and its DNA was cut along with the host’s nuclear and mitochondrial DNA.

![Read starts line up within the palindrome TTCYRGAA in cloudy catshark muscle but are scattered in blood, and bars show that CYRGAA is 26.8 and 11.5 times as frequent at read starts as inside reads in two muscle samples, against 0.87 and 0.86 in two blood controls and at most 2.8 in 258 runs from other cartilaginous fishes.](figures/ev-catshark-chart.svg)

**Fig. 3.** Illumina reads from cloudy catshark muscle start preferentially within the palindrome TTCYRGAA, whereas control reads from blood in the same sequencing batch do not. Reads (left) illustrate this contrast, with dots marking their starts. Bars (right) give the frequency of CYRGAA at read starts divided by its frequency inside reads. This ratio is 26.8 and 11.5 in two muscle samples, compared with 0.87 and 0.86 in two blood controls (10 million reads each). The bottom bar shows the highest ratio, 2.8, in a shallow screen of 258 sequencing runs from other cartilaginous fishes (60,000 read pairs each).

**Limitations.** Sample handling or postmortem microbial growth could also explain the cuts, as the source of the enzyme remains undecided. Blood controls came from genetically different fish, so the muscle-versus-blood contrast is confounded.

- **Data:** Sequence Read Archive; Illumina, Hi-C, and HiFi reads; Logan SRA assemblies (D5); newly assembled contigs
- **Inputs:** For the cloudy catshark, PCR-free Illumina runs (PRJNA1202043) of muscle (SRR34002500, SRR34002502) and blood (SRR34002501, SRR34002503), with Logan contigs and contigs assembled from the public reads of SRR34002502 by a custom program. A Hi-C run of a third muscle sample (SRR34002504) and ten HiFi runs of a third blood sample (SRR34024595 to SRR34024598, SRR34024603 to SRR34024608). For the small-spotted catshark, ten runs of one fish (including ERR13697887, ERR13697890, and ERR13697891). Hi-C (SRR10119466), whole-genome (ERR3316081, ERR3316085), and 49 PacBio (SAMEA994730) runs of a second fish, with 14 control Hi-C runs from the same study and a genome assembly (GCA_902713615.1).
- **Method:** The four CYRGAA sequences were counted without mapping at the starts and in the interiors of 10 million reads per run. The screen of other cartilaginous fishes used 60,000 read pairs from each of 258 runs. A custom program also mapped read starts to contigs, and starts at TT^CCAGAA were compared with the rate expected from the interiors of blood reads. In Mollicute and host DNA from the more heavily cut muscle, starts at three shorter sites (T^CCAGA, T^CTGGA, and T^CTAGA) were compared with starts at nearby positions. In the small-spotted catsharks, starts were counted both without mapping and at uniquely mapped sites. Mollicute load was estimated from contig 24-mers, 16S sequences, and 58 ribosomal-protein and EF-Tu peptides.
- **Outputs:** Fold excess of read starts in host and Mollicute DNA for each variant of the site and each run, and Mollicute coverage in each run.

### E4. HiFi reads indicate that the DNA of abundant, well-sampled microbes in the sponge *Murus* is cut about as often as host DNA.

Genes for restriction-modification systems are widespread among the symbionts of another sponge [9], so a symbiont could supply the nuclease in *Murus*. A microbe with such a system protects its DNA by methylation and should therefore stand out as uncut. However, when the microbial contigs from *Murus* were sorted by composition and coverage, 60 of the 61 resulting groups were cut (Fig. 1c). Their cutting rates, measured from read starts at the main site (T^CATGA), were 0.53–1.49 times that of host DNA (Fig. 4). The one uncut group, *Delftia acidovorans*, appears in thousands of unrelated sequencing runs, which suggests a reagent contaminant that entered after the cutting. A protected microbe could have been hidden within a group, but uncut contigs were no more numerous overall than expected by chance. Such a microbe could also have escaped assembly, but grouping whole reads did not reveal an abundant resident microbe with protected DNA either. These results weakly argue against an abundant, protected microbe as the source of the nuclease in this sample. Whatever the source, the cuts are probably made after death or cell lysis, because they affect host and microbial DNA alike.

![A range plot with a cut or intact site in each row shows that 60 of 61 microbial groups in the sponge Murus are cut at TCATGA at 0.53 to 1.49 times the host rate, whereas a microbe protected by methylation should be uncut, and the one uncut group is Delftia, a probable contaminant.](figures/ev-microbes-chart.svg)

**Fig. 4.** HiFi reads indicate that DNA of abundant, well-sampled microbes in the sponge *Murus* is cut about as often as host DNA. Cutting rates are measured from read starts at TCATGA, relative to host DNA (control, top). The bar spans 0.53–1.49 times the host rate and covers 60 of 61 groups of microbial contigs, sorted by composition and coverage. The remaining group, *Delftia acidovorans*, is uncut but is probably a contaminant. Dashed outlines show a hypothetical microbe protected from its own nuclease by methylation (Me), with an expected relative rate of at most 0.10.

**Limitations.** Similar cutting of host and microbial DNA does not identify the nuclease’s source. A repeat-rich group of reads fell short of the expected minimum cutting rate, as did the probable contaminant *Delftia*.

- **Data:** Sequence Read Archive; Logan SRA assemblies (D5); PacBio HiFi reads
- **Inputs:** The *Murus hirondellei* HiFi run (ERR14842685), its Logan contigs of at least 3 kb, and 447,859 microbe-like reads selected from every second read by GC content and CpG observed/expected ratio. Two amplified *Murus* libraries (ERR14842683, ERR14842686).
- **Method:** Microbial contigs were identified by Prodigal coding density, ribosomal-protein markers, CpG content, and coverage, and were grouped by 4-mer composition, GC content, and coverage. Read starts in each group were scored at seven variants of the site against the microbe-wide rate, and separately at T^CATGA against the host. Whole reads were grouped by k-means on tetranucleotide counts and scored at five variants, and the origin of each weakly cut group was judged from four of its reads. A group was adequately sampled if at least 15 cut ends (read starts at the site) were predicted. By thresholds specified in advance, it counted as protected at a relative rate of at most 0.10 and as cut at 0.25 or more, subject to 95% Poisson bounds. Protection was simulated by setting a group’s cut ends to zero and regrouping. The microbe-wide comparison and the exclusion of *Delftia* were exploratory.
- **Outputs:** Relative cutting rate, 95% Poisson interval, and class (cut, protected, or intermediate) for each group, and observed and expected numbers of uncut contigs.

## Validation

_None._

## Follow-ups

*If short DNA palindromes are cut by unidentified nucleases in some catshark, sea anemone, and sponge samples…*

### Q1. Are these nucleases dormant antiviral enzymes that switch on when a cell’s nucleotide levels fall?

What looks like DNA decay in a specimen may be an immune defense set off by accident. Classical restriction enzymes spare their owner’s methylated DNA, yet no abundant resident microbe in the sponge appeared protected. Some bacterial antiviral nucleases are instead kept inactive: one needs an activating protease [10], and the sequence-specific GajA is inhibited by normal nucleotide levels [11], which infection, death, or lysis could lower. Finding a similar switch might reveal restriction-like enzymes that sense cellular distress rather than foreign DNA.

### Q2. Do microbial nucleases leave a palindromic signature on the host’s cell-free DNA during infection?

DNA shed by dying cells could record which microbial enzymes are active in a living animal. In mice, the ends of this cell-free DNA reflect the preferences of host nucleases [12], but bacteria may contribute too, since intracellular *Neisseria gonorrhoeae* releases restriction enzymes that damage human chromosomes [13]. If the unidentified nucleases are microbial and act after lysis, infections might likewise leave host fragments ending at the invader’s target palindromes. Such ends could reveal a microbial step in host DNA breakdown.

## Data sources

### D1. Murus sponge HiFi reads

PacBio HiFi reads of the sponge *Murus hirondellei*, two samples of one sponge, incl. amplified libraries

- [PRJEB88306](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB88306)
- [ERR14842685](https://www.ebi.ac.uk/ena/browser/view/ERR14842685)
- [ERR14842683](https://www.ebi.ac.uk/ena/browser/view/ERR14842683)
- [ERR14842686](https://www.ebi.ac.uk/ena/browser/view/ERR14842686)

### D2. Cloudy catshark reads

*Scyliorhinus torazame* muscle and blood Illumina, Hi-C, and HiFi runs

- [PRJNA1202043](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202043)
- [SRR34002500](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002500)
- [SRR34002501](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002501)
- [SRR34002502](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002502)
- [SRR34002503](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002503)
- [SRR34002504](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34002504)
- [SRR34024595](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024595)
- [SRR34024596](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024596)
- [SRR34024597](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024597)
- [SRR34024598](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024598)
- [SRR34024603](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024603)
- [SRR34024604](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024604)
- [SRR34024605](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024605)
- [SRR34024606](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024606)
- [SRR34024607](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024607)
- [SRR34024608](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34024608)

### D3. Small-spotted catshark reads

*Scyliorhinus canicula* Illumina runs of one fish (ERR13697891 is a mate-pair run), and a Hi-C run, two whole-genome runs, and 49 PacBio runs (SAMEA994730) of a second fish

- [ERR13697887](https://www.ebi.ac.uk/ena/browser/view/ERR13697887)
- [ERR13697890](https://www.ebi.ac.uk/ena/browser/view/ERR13697890)
- [ERR13697891](https://www.ebi.ac.uk/ena/browser/view/ERR13697891)
- [SRR10119466](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10119466)
- [ERR3316081](https://www.ebi.ac.uk/ena/browser/view/ERR3316081)
- [ERR3316085](https://www.ebi.ac.uk/ena/browser/view/ERR3316085)

### D4. Sea anemone HiFi reads

PacBio HiFi reads of *Entacmaea quadricolor* and *Anthopleura elegantissima*

- [PRJNA1076568](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1076568)
- [SRR28033111](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033111)
- [SRR31568874](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31568874)

### D5. Logan SRA assemblies

Public contig assemblies of Sequence Read Archive runs, used for *Murus* read starts and the catshark Mollicute

## References

1. Jiang et al. 2020, Cancer Discovery. “Plasma DNA End-Motif Profiling as a Fragmentomic Marker in Cancer, Pregnancy, and Transplantation.” Profiled 4-mer end motifs of human plasma DNA, finding greater motif diversity and reduced CCCA in hepatocellular carcinoma, with profiles clustering by tissue of origin. [Link](https://doi.org/10.1158/2159-8290.cd-19-0622)
2. Kim et al. 2023, Human Genomics. “Multidimensional fragmentomic profiling of cell-free DNA released from patient-derived organoids.” Whole-genome sequencing of cell-free DNA from human organoid media found short fragments from proliferating organoids enriched for a palindromic 3 bp end motif, absent in apoptotic organoids and plasma. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10613368/)
3. Dockendorff et al. 2022, Current Biology. “The nematode *Oscheius tipulae* as a genetic model for programmed DNA elimination.” The study presented the nematode *Oscheius tipulae* as a genetic model for programmed DNA elimination. [Link](https://doi.org/10.1016/j.cub.2022.10.043)
4. Haimovici et al. 2024, The EMBO Journal. “The caspase-activated DNase promotes cellular senescence.” Showed caspase-activated DNase drives senescence in cells and aging mice, describing it as a sequence-nonspecific nuclease whose cleavage is mainly constrained by chromatin structure. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11329656/)
5. Allan et al. 2012, Journal of Molecular Biology. “Micrococcal Nuclease Does Not Substantially Bias Nucleosome Mapping.” In nucleosome mapping, caspase-activated DNase showed some sequence specificity, with rotational symmetry of purines and pyrimidines at its preferred cleavage sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3314939/)
6. Bettecken et al. 2012, Journal of Biomolecular Structure and Dynamics. “Apoptotic cleavage of DNA in human lymphocyte chromatin shows high sequence specificity.” Sequenced nucleosome-size fragments from apoptotic human lymphocyte chromatin, finding a consensus of complementary symmetry (TAAAgTAcTTTA) at cutting sites, resembling prokaryotic restriction sites. [Link](https://doi.org/10.1080/07391102.2012.677772)
7. Lao & Chen 1986, Scientia Sinica Series B. “HsaI: a restriction enzyme from human being.” Isolated from human embryos the restriction enzyme HsaI, apparently an isoschizomer of EcoRI. [Link](https://pubmed.ncbi.nlm.nih.gov/3033822/)
8. Halden et al. 1989, Nucleic Acids Research. “Identification of a novel site specific endonuclease produced by *Mycoplasma fermentans*: discovery while characterizing DNA binding proteins in T lymphocyte cell lines.” Discovered the restriction enzyme MfeI, which cuts C^AATTG, in nuclear extracts of T cells contaminated with *Mycoplasma fermentans*. [Link](https://doi.org/10.1093/nar/17.9.3491)
9. Slaby et al. 2017, The ISME Journal. “Metagenomic binning of a marine sponge microbiome reveals unity in defense but metabolic specialization.” Hybrid Illumina–PacBio binning of the *Aplysina aerophoba* microbiome yielded 37 genomes, with enriched restriction-modification genes present in all 13 symbiont phyla recovered. [Link](https://doi.org/10.1038/ismej.2017.101)
10. Tuck et al. 2025, Science. “Recurrent acquisition of nuclease-protease pairs in antiviral immunity.” A nuclease acquired by multiple, otherwise unrelated bacterial antiviral systems was a proenzyme that cleaved DNA only after activation by its partner protease. [Link](https://doi.org/10.1126/science.aea8769)
11. Cheng et al. 2021, Nucleic Acids Research. “A nucleotide-sensing endonuclease from the Gabija bacterial defense system.” GajA, a sequence-specific DNA nicking enzyme of the bacterial Gabija defense system, could be fully inhibited by physiological nucleotide concentrations, suggesting activation by nucleotide depletion during phage infection. [Link](https://doi.org/10.1093/nar/gkab277)
12. Han et al. 2020, The American Journal of Human Genetics. “The Biology of Cell-free DNA Fragmentation and the Roles of DNASE1, DNASE1L3, and DFFB.” Comparison of cell-free DNA ends in nuclease-deficient and wild-type mice showed that DNASE1, DNASE1L3, and DFFB each had a specific cutting preference. [Link](https://doi.org/10.1016/j.ajhg.2020.01.008)
13. Weyler et al. 2014, PLoS ONE. “Restriction Endonucleases from Invasive Neisseria gonorrhoeae Cause Double-Strand Breaks and Distort Mitosis in Epithelial Cells during Infection.” Intracellular *Neisseria gonorrhoeae* released restriction endonucleases that entered the nucleus and damaged human chromosomal DNA. [Link](https://doi.org/10.1371/journal.pone.0114208)

## Related conjectures

- [33. Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI](../../02-gene-editors/033-coral-relatives-of-a-restriction-enzyme/conjecture.md)
- [264. Phages may encode solitary restriction enzymes that target sites missing from their own genomes](../../02-gene-editors/264-solitary-phage-nucleases/conjecture.md)
- [31. A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites](../../02-gene-editors/031-predicted-rna-guided-phage-nucleases/conjecture.md)
- [119. DNA methylation in *Naegleria* amoebae may target gapped palindromes that span about one helical turn](../../01-genetic-codes/119-methylation-at-gapped-palindromes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Restriction-like nucleases may cut DNA at short palindromes in sponge, sea anemone, and catshark samples (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/168

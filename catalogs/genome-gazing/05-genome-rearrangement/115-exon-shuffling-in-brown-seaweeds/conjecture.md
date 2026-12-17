---
id: 115
title: "Ectocarpales brown seaweeds may shuffle receptor exons into new, heritable combinations at an intronic palindrome"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Protists and algae", "Genome rearrangement", "DNA/RNA binding", "Immunity and defense", "Marine", "DNA-binding and RNA-binding proteins", "Recombination", "Introns and inteins", "Tandem repeats", "Immunity", "Algae", "Evolutionary genomics", "DNA recombination and repair", "exon shuffling", "intron palindrome", "brown algae", "Ectocarpales brown seaweeds", "Plants and algae", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads", "Structures"]
related: [53, 15, 168, 55]
version: 4
released_at: "2026-12-17T16:20:03Z"
source: "https://conjectures.claude.com/genome-gazing/115"
---

# 115. Ectocarpales brown seaweeds may shuffle receptor exons into new, heritable combinations at an intronic palindrome

## Teaser

In 12 genome assemblies, the breakpoints of apparent exon swaps are about 16 times denser at the palindrome’s center than in nearby DNA.

## Significance if true

Exon shuffling, by which new proteins evolve from existing parts, is usually attributed to recombination at varied sites within introns, often between repeated or transposon-derived sequences. Vertebrate lymphocytes do rearrange antibody genes at specific sites, but these changes are not inherited. If the conjecture is correct, shuffling in brown seaweeds of the order Ectocarpales would be both site-specific and heritable, occurring preferentially at a short palindrome in the introns of candidate immune receptor genes. Intron sequences could thus determine where new protein architectures arise.

## Summary

Some brown seaweed receptors are encoded by arrays of exons, with one exon per leucine-rich repeat, and have been proposed to diversify through somatic recombination [1] or alternative splicing [2]. Related arrays also appear to swap exons [3], leaving breakpoints where the sequence switches from matching one array to matching another. Ectocarpales genome assemblies now show that such breakpoints cluster at a 14-nucleotide palindrome shared by many introns (Fig. 1a). In 12 assemblies (effectively three genera), breakpoints were about 16 times denser at the palindrome center than nearby (Fig. 1b). The center itself, normally GC or TA, was sometimes a three-nucleotide hybrid of the two, consistent with rejoining after a staggered DNA break. Sequencing reads further showed that exon order at the palindrome was stable within the cultured clones examined but differed between strains of a species. These seaweeds may thus shuffle receptor exons at the palindrome center (Fig. 1a), through slow, inherited change rather than somatic recombination.

![Two rows compare usual exon shuffling, anywhere in introns, with Ectocarpales receptor genes that may swap exons at a palindrome center to give an inherited combination and a new receptor, above bars showing breakpoints about 16 times denser at the center than nearby and, in one-way comparisons, more often found in only one strain than breakpoints elsewhere.](figures/figure.svg)

**Fig. 1.** Ectocarpales brown seaweeds may heritably shuffle receptor exons at an intronic palindrome. (a) Exon swaps are usually attributed to recombination anywhere in introns, whereas swaps between Ectocarpales receptor genes (gold and gray) may favor the palindrome center (GC or TA, with n denoting any base). Each swap leaves a new exon combination and a breakpoint, where the sequence switches from matching one gene to matching another. Solid lines mark observations, and dashed lines mark proposals. (b) In 12 genome assemblies (effectively three genera), breakpoints are about 16 times denser at the palindrome center than in control intron DNA 32–60 nucleotides (nt) away, where breakpoint density is set to 1. However, some simulations of recombination between matching sequences reproduce this excess. (c) In five pairs of strains, 218 of 626 one-way comparisons (35%) found a palindrome-center breakpoint in only one strain of a pair, compared with 52 of 392 (13%) for controls elsewhere. Shared breakpoints were counted once per direction. Because exon order was stable within the cultured clones examined, these differences between strains suggest inherited change.

## Outcome

**Being tested** *by* Anthropic

## Evidence

### E1. Genome assemblies of Ectocarpales show that the breakpoints of apparent exon swaps in receptor genes cluster at the center of an intronic palindrome.

In Ectocarpales assemblies, some published previously [4], many introns in arrays of leucine-rich repeat (LRR) exons shared a palindrome, either GCCnAC-GC-GTnGGC (n, any base) or a form centered on TA. To locate past swaps relative to this palindrome, each array was compared with related ones, which stood in for its unknown parent arrays. A switch from matching one related array to matching another marked a breakpoint (Fig. 2a). In 12 assemblies (effectively three genera), breakpoints were about 16 times denser at the palindrome center than 32–60 nucleotides away (Fig. 2b). Six programs all detected such an excess, with estimates of about 5- to 63-fold. This excess could reflect a DNA break or simply mean that introns recombine where their sequences match (homology-driven joining). Such joining relies on microhomology (nucleotides that both parents share at the breakpoint), yet even breakpoints without microhomology showed an excess, although a smaller one (4.9- and 6.4-fold in two sets of assemblies). Moreover, in a test of 30 assemblies, breakpoints with little microhomology (up to seven nucleotides) were 46 times more frequent at the center than at equally short matches elsewhere (Fig. 2b). Support for a DNA break thus lies in breakpoints with little or no microhomology, not in the overall excess.

![An exon array switches from matching one related array to matching another at an intronic palindrome, and bars show breakpoints at the palindrome center exceeding their controls about 16-fold overall, 4.9- and 6.4-fold without microhomology and 46-fold with little microhomology.](figures/ev-breakpoints-chart.svg)

**Fig. 2.** In Ectocarpales, breakpoints of apparent exon swaps cluster at an intronic palindrome’s center. (a) At a breakpoint, an array of leucine-rich repeat (LRR) exons switches from matching one related array to matching another (n, any base). (b) Relative to positions 32–60 nucleotides (nt) away, breakpoints at the center are enriched about 16-fold overall and, in two assembly sets, 4.9- and 6.4-fold without microhomology (nucleotides both related arrays share at the breakpoint). Breakpoints with little microhomology are enriched 46-fold relative to equally short matches elsewhere. Controls equal 1. Simulated recombination between matching sequences can reproduce the overall enrichment and, when related arrays stand in for the parents, the 46-fold one.

**Limitations.** Breakpoint clustering could reflect homology-driven joining rather than a DNA break. Simulations of such joining could reach even the 46-fold excess of low-microhomology breakpoints when related arrays replaced the true parents, as in the real data.

- **Data:** Ectocarpales genome assemblies (D1); GenBank assemblies
- **Inputs:** Overlapping sets of up to 30 GenBank assemblies were analyzed, among them *Ectocarpus* Ec32 (GCA_004764655.1), *Ectocarpus* CCAP 1310/34 (GCA_902705575.1), *Cladosiphon okamuranus*, *Pylaiella littoralis*, and *Scytosiphon promiscuus*. The set of 30 included two genera that may lie outside the Ectocarpales (*Heribaudiella* and *Porterinema*). One assembly of *Feldmannia mitchelliae* (GCA_964200535.2) was also searched for the palindrome.
- **Method:** Arrays of three or more LRR exons were compared within each assembly by BLASTN or ungapped alignment. In the set of 12 assemblies, the two sides of a breakpoint had to match different loci (at least 30 nucleotides, 93% identity). Breakpoint rates at sites of equal microhomology were compared by a Mantel-Haenszel ratio, restricted to introns aligned at their palindromes. This restriction, the density measure, the rule for locating palindromes, and the cutoff for short microhomologies (five or fewer nucleotides) were exploratory, whereas the unrestricted ratio and the test of short microhomologies itself (17 assemblies) were specified in advance.
- **Outputs:** Position and microhomology length of each breakpoint, fold excess of breakpoints at the palindrome and at decoy motifs, and rate ratios for observed and simulated breakpoints.

### E2. DNA reads show that exon order at the palindrome is stable within the cultured clones examined but differs between strains, indicating slow, inherited change.

Exon order was inferred from reads that spanned a palindrome and both of its flanks. Somatic recombination would create new orders within a clone, whereas inherited swaps would distinguish strains of the same species. Within clones, long reads from 11 strains spanned a palindrome 82,915 times but showed only one doubtful and three unresolved new orders. Nor was any reliable new order found in short reads from 19 strains or in a reanalysis of 137 gametophytes (products of meiosis) from a *Scytosiphon* hybrid [5]. Between strains, by contrast, exon order did vary in each of four genera. Depending on the genus and on whether the center was GC or TA, two strains differed at 1% to about 70% of the palindromes whose flanks occurred in both (Fig. 3). Likewise, in the assemblies of five strain pairs, 35% of one-way comparisons of breakpoints at the palindrome center found the breakpoint in only one strain, compared with 13% elsewhere (at most 48% and 20% with each breakpoint counted once; Fig. 1c). Reads from five strains confirmed nearly all the central breakpoints tested (328 of 339), so these are not assembly errors. The differences between strains accumulate slowly, as calibration with the *Ectocarpus* mutation rate [5] indicated that even the fastest sites change only about once in ten million generations.

![Beside drawings of one seaweed clone and of two strains, a bar chart shows one doubtful and three unresolved candidates for a new exon order in 82,915 long-read spans within clones and no reliable one in short reads, whereas two strains differ at 1% (lowest) to about 70% (highest) of palindromes.](figures/ev-strains-chart.svg)

**Fig. 3.** Exon order at an intronic palindrome was stable within the cultured brown seaweed clones examined but differed between strains, indicating inherited change. Letters denote arbitrary exons. Within clones (top), long reads spanned a palindrome and both flanks 82,915 times and showed no reliable new order (one doubtful and three unresolved candidates), excluding 70 ambiguous reads. Short reads showed no reliable new order. Between strains of a species (bottom), exon order differed at 1% (lowest) to about 70% (highest) of palindromes whose flanks occurred in both strains, depending on the genus and on whether the palindrome center was GC or TA.

**Limitations.** Some strain differences may reflect repeat content rather than exon swaps. Somatic recombination could be missed, because infected, wounded, and spore-forming tissues were undersampled; ambiguous reads, if recombinant, would raise its upper limit to one palindrome copy in 840.

- **Data:** Sequencing read runs (D3); SRA and ENA
- **Inputs:** Exon order was scored in long reads of 11 clonal brown seaweed strains (including SRR35430040), in short reads of 19 strains and of 30 gametophytes from one *Ectocarpus* sporophyte (PRJNA838449), and in 137 *Scytosiphon* gametophytes. Strains were compared in *Scytosiphon*, *Sphaerotrichia*, *Ectocarpus*, and *Myriotrichia*. Junctions were checked in short reads of five assembled strains (ERR12682739, ERR12682675, ERR12682661, ERR12682717, ERR12682686). DNA ends were sought in nanopore runs (39 of 43 in PRJEB72149) and in Hi-C libraries of *Ectocarpus* (SRR28831805) and two other algae, *Phaeosaccion* (ERR13438739–ERR13438741, listed as Omni-C) and *Veerella* (ERR15992216, ERR15992217).
- **Method:** In each read, the two flanks of a palindrome were compared with those in the assembly and in other strains, and the detection rate was measured with simulated junctions. Junctions from the set of 30 assemblies were compared between strains in both directions. A junction (about 100 nucleotides) was counted as confirmed if at least three reads contained it. DNA ends were counted around each palindrome center as read starts, Hi-C ligation junctions, and nanopore adapter ends.
- **Outputs:** Numbers of spanning reads and new exon orders per palindrome and strain, presence of each junction in one or both strains, and DNA ends per position.

### E3. Genome assemblies also contain palindromes with hybrid centers, consistent with swaps made by a two-nucleotide staggered break followed by end joining.

Most palindromes in the assemblies had a two-nucleotide center, GC or TA, but about a tenth had three central nucleotides. These longer centers could arise from a staggered break that leaves the GC or TA as a 3′ overhang on each half of the palindrome. Identical overhangs would anneal and restore a normal center, whereas a GC overhang and a TA overhang would overlap by one mismatched base pair. Repair of this mismatch would yield a hybrid center, GCA or GTA (Fig. 4a). In 12 assemblies, such hybrids made up 50% of three-nucleotide centers (199 of 400), compared with 17% expected from random insertion of a nucleotide (Fig. 4b). Two other analyses put the hybrid share at about a third. Moreover, when the origin of both halves could be traced from their flanks, most hybrids (23 of 36) did join a GC half to a TA half. Such joins require TA-centered palindromes, so hybrids should be less common in genomes with hardly any of these palindromes. Indeed, in one analysis, the hybrid share was only 16% in two such genomes, compared with 36% in seven others (Fig. 4b). The frequency, origin and distribution of hybrids are thus consistent with the joining of staggered ends at the center.

![A drawing shows GC and TA palindrome halves joining by a mismatch into GCA or GTA, and bars show 50% hybrids against 17% expected from random insertion, and 36% in assemblies with TA centers against 16% in those with hardly any.](figures/ev-hybrids-chart.svg)

**Fig. 4.** Hybrid palindrome centers (GCA or GTA) in brown seaweeds are consistent with end joining. (a) In the proposed mechanism, staggered breaks leave GC and TA overhangs that join with one mismatch, whose repair yields a hybrid. (b) Hybrids made up 199 of 400 three-nucleotide centers (50%), compared with 17% expected from random insertion of one nucleotide. In a separate analysis, they made up 185 of 519 (36%) in genomes with TA centers and 26 of 167 (16%) in genomes with hardly any, although another analysis found 28% where TA centers were scarce.

**Limitations.** Hybrid centers could arise by other mechanisms, such as DNA hairpin opening. Joining GC to TA cannot explain every hybrid, because in one analysis hybrids exceeded chance (28% versus 17%) even where TA-centered palindromes were scarce.

- **Data:** Ectocarpales genome assemblies (D1); GenBank assemblies
- **Inputs:** Palindromes were taken from the LRR exon arrays of 12 assemblies (11 Ectocarpales and one *Laminaria digitata*) and, separately, of nine and of ten assemblies. A further test of tracing the halves used 12 further assemblies, from *Ectocarpus* (four, including GCA_964200065.2), *Myriotrichia* (GCA_964200105.2, GCA_964200515.2), *Chordaria* (GCA_964200645.2), *Laminarionema* (GCA_964200145.2), *Pleurocladia* (GCA_964200135.2), *Porterinema* (GCA_964200465.2), *Scytosiphon* (GCA_964200365.2), and *Sphaerotrichia* (GCA_964200055.2).
- **Method:** In the sets of 12 and nine assemblies, a custom program located palindromes from a position weight model of their arms. Each center was counted together with its reverse complement. Each half was traced to the GC or TA form by the closest matches to its flank among palindromes with two-nucleotide centers. In the 12 further assemblies, chosen post hoc, tracing was checked on simulated insertions and joins. The thresholds for these controls and the predictions for each overhang were specified in advance.
- **Outputs:** Length and sequence of each center, parental form of each traced half, and share of hybrids in each group of assemblies.

### E4. Genome assemblies and RNA-seq do not link a PacI-like candidate nuclease to the breakpoints, leaving the cause of the proposed break unknown.

The assemblies revealed a gene of about 160 codons that is nested, on the opposite strand, in the first intron of some receptor genes. In a profile search of known structures, the predicted protein best matched the HNH restriction endonuclease PacI [6], whose catalytic arginine and tyrosine it shares. Because PacI leaves two-nucleotide 3′ overhangs, the seaweed protein is a candidate for making the proposed break. However, three kinds of evidence fell short of tying the protein to the breakpoints. First, although the gene and the palindrome tended to occur in the same brown algal assemblies, each also occurred alone, and their association reflects essentially one evolutionary event. Second, in RNA-seq of three Ectocarpales, only gene copies classed as disrupted were clearly transcribed from their own strand. Third, although a nuclease that acts locally (in cis) should concentrate breakpoints near its gene, the excess of breakpoints at the palindrome center in 12 assemblies was about the same in arrays with and without a nearby copy (ratio 0.99, 95% interval 0.54–1.69; Fig. 5). This comparison, supported by a second one, limits any local effect to about twofold.

![Two receptor gene maps, one with a PacI-like gene in its first intron and one without, stand beside two bars of nearly equal length: a 16.4-fold and a 15.9-fold excess of breakpoints at the palindrome center in 12 assemblies (stratified ratio 0.99).](figures/ev-nuclease-chart.svg)

**Fig. 5.** Breakpoints, where the sequence switches from matching one leucine-rich repeat (LRR) exon array to another, cluster similarly with or without a nearby PacI-like candidate nuclease gene. Left, arrays lie within 5 kb of this gene or lack a nearby copy (control). The dashed arrow marks proposed cutting at an intronic palindrome. Right, bars show breakpoint density at the palindrome center relative to DNA 32–60 nucleotides away in 12 Ectocarpales assemblies. This excess is 16.4-fold near the gene and 15.9-fold in control arrays, and their ratio is stratified by assembly. Distant cutting, or even a local effect, remains possible.

**Limitations.** These negative results do not exclude the candidate nuclease, because it could cut far from its gene. The protein has not been shown to be made or to cut DNA; the gene may be a passenger.

- **Data:** Ectocarpales genome assemblies (D1); Sequencing read runs (D3); Protein Data Bank structures (D4)
- **Inputs:** The gene was examined at 316 loci (42 intact) in 18 of 28 brown algal assemblies (27 further loci in a second assembly of one species are not in this total) and was sought in 24 more, two of them from related classes of algae. The assemblies included a fragmented one of *Macrocystis pyrifera* (GCA_012273945.1). Each breakpoint comparison used 12 Ectocarpales assemblies. RNA-seq runs came from *Ectocarpus* Ec32 and Ec25 (SRR26291804, SRR21517806 and 22 more), *Scytosiphon* (SRR26596377, SRR26596370 and 10 more) and *Pylaiella* (ERR13103836, ERR13103837 and 3 more). Solved structures included PacI (PDB 3LDY, 3M7K).
- **Method:** The gene was identified by screening about 74,000 proteins for their presence or absence across genomes, and its copies were located with profile hidden Markov models. The protein was compared with 77,227 structure profiles. An array was counted as near the gene if a match lay within 5 kb. The ratio between the two classes of array was stratified by assembly. The comparison of arrays with and without a nearby gene copy was exploratory.
- **Outputs:** Position and integrity of each copy, palindromes per assembly, fold excess of breakpoints in each class of array, and spliced reads on the gene.

## Validation

_None._

## Follow-ups

*If some brown seaweeds shuffle receptor exons into new, heritable combinations at an intronic palindrome…*

### Q1. Does the palindrome also let exons flip backward, reversibly silencing individual receptor repeats?

Silencing parts of a gene without deleting them would create a hidden reserve of variation. An exon cut out between matching palindromes could rejoin backward and restore both palindromes, much as phage P1’s Cre recombinase can invert DNA between symmetric sites [7] in vitro. Splicing should skip the flipped exon, a loss the receptor may tolerate, since some brown algal repeat exons are already alternatively spliced [2]. Exons reactivated by a second flip could show that these seaweeds reuse repeats silenced generations earlier.

### Q2. Can a single exon swap change a seaweed’s resistance to the parasite *Eurychasma dicksonii*?

Heritable exon shuffling could give a seaweed population a broader immune repertoire than any individual carries. Brown algal strains range from highly susceptible to symptom-free [8] when exposed to the oomycete *Eurychasma*. Strain differences in exon order may contribute, because each shuffled exon encodes one leucine-rich repeat, and in flax, such repeats can determine the specificity of rust resistance [9]. Resistance traced to one swap could show that the seaweeds’ candidate receptors detect parasites and gain new targets by recombining existing repeats.

## Data sources

### D1. Ectocarpales genome assemblies

*Ectocarpus*, *Scytosiphon*, *Myriotrichia* and other Ectocarpales assemblies used for breakpoint and hybrid counts

- [GCA_004764655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004764655.1/)
- [GCA_902705575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902705575.1/)
- [GCA_001742925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001742925.1/)
- [GCA_964200295.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200295.2/)
- [GCA_964200315.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200315.2/)
- [GCA_964200265.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200265.2/)
- [GCA_964200495.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200495.2/)
- [GCA_964200085.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200085.2/)
- [GCA_964200205.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200205.2/)
- [GCA_964200275.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200275.2/)
- [GCA_964200375.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200375.2/)
- [GCA_964200485.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200485.2/)
- [GCA_964200335.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200335.2/)
- [GCA_964200365.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200365.2/)
- [GCA_964200115.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200115.2/)
- [GCA_964200065.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200065.2/)
- [GCA_964200645.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200645.2/)
- [GCA_964200135.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200135.2/)
- [GCA_964200105.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200105.2/)
- [GCA_964200515.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200515.2/)
- [GCA_964200055.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200055.2/)
- [GCA_964200155.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200155.2/)
- [GCA_964200145.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200145.2/)
- [GCA_964200625.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200625.2/)
- [GCA_964200465.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200465.2/)
- [GCA_964200285.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200285.2/)
- [GCA_964200585.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200585.2/)
- [GCA_964275335.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964275335.2/)
- [GCA_964200395.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200395.2/)
- [GCA_964200615.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200615.2/)
- [GCA_964200255.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200255.2/)
- [GCA_964200165.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200165.2/)
- [GCA_964200095.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200095.2/)
- [GCA_964200125.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200125.2/)
- [GCA_964200405.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200405.2/)
- [GCA_964200435.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200435.2/)
- [GCA_964200545.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200545.2/)
- [GCA_964200305.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200305.2/)
- [GCA_964200565.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200565.2/)

### D2. Other algal assemblies

*Saccharina japonica*, *Laminaria digitata*, *Veerella*, *Macrocystis pyrifera*, *Nereocystis luetkeana*, *Feldmannia mitchelliae*, and *Desmarestia dudresnayi* assemblies

- [GCA_048937375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048937375.1/)
- [GCA_046627945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046627945.1/)
- [GCA_964200635.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200635.2/)
- [GCA_977862215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977862215.1/)
- [GCA_012273945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012273945.1/)
- [GCA_031763025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031763025.1/)
- [GCA_031213475.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031213475.2/)
- [GCA_964200535.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200535.2/)
- [GCA_964200505.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200505.2/)

### D3. Sequencing read runs

Whole-genome, Hi-C, and RNA runs of brown seaweed strains, and Hi-C runs of *Phaeosaccion* and *Veerella*, in SRA and ENA

- [SRR35430040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35430040)
- [ERR12682739](https://www.ebi.ac.uk/ena/browser/view/ERR12682739)
- [ERR12682675](https://www.ebi.ac.uk/ena/browser/view/ERR12682675)
- [ERR12682661](https://www.ebi.ac.uk/ena/browser/view/ERR12682661)
- [ERR12682717](https://www.ebi.ac.uk/ena/browser/view/ERR12682717)
- [ERR12682686](https://www.ebi.ac.uk/ena/browser/view/ERR12682686)
- [SRR28831805](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28831805)
- [ERR13438739](https://www.ebi.ac.uk/ena/browser/view/ERR13438739)
- [ERR13438740](https://www.ebi.ac.uk/ena/browser/view/ERR13438740)
- [ERR13438741](https://www.ebi.ac.uk/ena/browser/view/ERR13438741)
- [ERR15992216](https://www.ebi.ac.uk/ena/browser/view/ERR15992216)
- [ERR15992217](https://www.ebi.ac.uk/ena/browser/view/ERR15992217)
- [SRR26291804](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26291804)
- [SRR21517806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21517806)
- [SRR26596377](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26596377)
- [SRR26596370](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26596370)
- [ERR13103836](https://www.ebi.ac.uk/ena/browser/view/ERR13103836)
- [ERR13103837](https://www.ebi.ac.uk/ena/browser/view/ERR13103837)
- [PRJNA838449](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA838449)
- [PRJEB72149](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB72149)

### D4. Protein Data Bank structures

Solved structures of restriction endonucleases PacI and DraIII

- [3LDY](https://www.rcsb.org/structure/3LDY)
- [3M7K](https://www.rcsb.org/structure/3M7K)
- [4L0K](https://www.rcsb.org/structure/4L0K)

### D5. Pfam

Protein family profiles used to find recombinase-family reading frames

## References

1. Zambounis et al. 2012, Molecular Biology and Evolution. “Highly Dynamic Exon Shuffling in Candidate Pathogen Receptors ... What if Brown Algae Were Capable of Adaptive Immunity?” Mining the *Ectocarpus siliculosus* genome showed LRR and TPR repeats each encoded by single exons undergoing intense shuffling, prompting a hypothesis of controlled somatic recombination generating immune receptor diversity. [Link](https://doi.org/10.1093/molbev/msr296)
2. Teng et al. 2024, Frontiers in Plant Science. “Exon shuffling and alternative splicing of ROCO genes in brown algae enables a diverse repertoire of candidate immune receptors.” Surveying 111 ROCO genes in four brown algae, it noted no reported somatically recombined loci or recombinases and favored alternative splicing of shuffled LRR exons for receptor diversity. [Link](https://doi.org/10.3389/fpls.2024.1445022)
3. Cock et al. 2012, Advances in Botanical Research. “The *Ectocarpus* Genome and Brown Algal Genomics.” Reviewing the *Ectocarpus* genome, it reported phylogenetic evidence for recombination between ROCO family members that swaps LRR exons, and proposed that intron copies become new exons. [Link](https://doi.org/10.1016/B978-0-12-391499-6.00005-0)
4. Denoeud et al. 2024, bioRxiv. “Evolutionary genomics of the emergence of brown algae as key components of coastal ecosystems.” Generated and compared 60 new genomes spanning all major brown algal orders, linking early gene-family gains and horizontal transfers to the emergence of brown algae. [Link](https://doi.org/10.1101/2024.02.19.579948)
5. Krasovec et al. 2023, Molecular Biology and Evolution. “Low Spontaneous Mutation Rate in Complex Multicellular Eukaryotes with a Haploid–Diploid Life Cycle.” Parent–offspring sequencing of 30 *Ectocarpus* gametophytes estimated a base substitution rate of 4.07 × 10^-10 per site per generation, unusually low for multicellular eukaryotes. [Link](https://doi.org/10.1093/molbev/msad105)
6. Shen et al. 2010, Structure. “Unusual Target Site Disruption by the Rare-Cutting HNH Restriction Endonuclease PacI.” The study concerned unusual disruption of the target site by PacI, a rare-cutting HNH-family restriction endonuclease. [Link](https://doi.org/10.1016/j.str.2010.03.009)
7. Hoess et al. 1986, Nucleic Acids Research. “The role of the loxP spacer region in PI site-specific recombination.” In vitro, the phage P1 recombinase Cre inverted the DNA between two *loxP* sites with symmetric spacers as often as it excised that DNA. [Link](https://doi.org/10.1093/nar/14.5.2287)
8. Gachon et al. 2008, Applied and Environmental Microbiology. “Detection of Differential Host Susceptibility to the Marine Oomycete Pathogen Eurychasma dicksonii by Real-Time PCR: Not All Algae Are Equal.” Clonal brown algal strains exposed to the oomycete *Eurychasma dicksonii* ranged from high susceptibility to complete absence of symptoms, arguing for a genetic basis of resistance. [Link](https://doi.org/10.1128/aem.01885-08)
9. Ellis et al. 1999, The Plant Cell. “Identification of Regions in Alleles of the Flax Rust Resistance Gene L That Determine Differences in Gene-for-Gene Specificity.” The predicted flax rust resistance proteins L6 and L11 differed solely in their leucine-rich repeat region, indicating that this region can determine specificity. [Link](https://doi.org/10.1105/tpc.11.3.495)

## Related conjectures

- [53. In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences](../../02-gene-editors/053-meiotic-crossovers-in-brown-algae/conjecture.md)
- [15. Some genes in the marine alga *Storeatula* may evolve by shuffling exons only one codon long](../../05-genome-rearrangement/015-one-codon-exons-in-a-marine-alga/conjecture.md)
- [168. Restriction-like nucleases may cut DNA at short palindromes in sponge, sea anemone, and catshark samples](../../02-gene-editors/168-animal-dna-cut-at-palindromes/conjecture.md)
- [55. Gar cells may switch expression between two CD2-family genes by somatic DNA inversion](../../05-genome-rearrangement/055-an-invertible-exon-in-gars/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Ectocarpales brown seaweeds may shuffle receptor exons into new, heritable combinations at an intronic palindrome (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/115

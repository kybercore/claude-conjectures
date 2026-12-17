---
id: 60
title: "Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Mobile elements", "Mobile genetic elements", "DNA elimination", "Transposons", "Genome biology", "Developmental biology", "Bdelloid rotifers", "Programmed DNA elimination", "Bdelloid rotifers (Adineta vaga and a second Adineta species)", "Animals", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [73, 164, 123, 54]
version: 3
released_at: "2026-12-17T16:19:27Z"
source: "https://conjectures.claude.com/genome-gazing/60"
---

# 60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells

## Teaser

In *Adineta vaga*, about 1,450 segments with transposon-like ends are present in some DNA molecules but missing from most others, even within a single clone.

## Significance if true

The ciliate *Paramecium* builds its somatic genome by cutting out many DNA segments and rejoining their flanks exactly. Such precise, genome-wide excision has not been established in animals, even in those that eliminate DNA. If the conjecture is correct, microscopic animals called bdelloid rotifers would provide an example, excising segments much as the ciliate does. Because few copies of their genome would remain intact, sequencing would mostly recover the shortened copies. An animal would thus routinely cut and precisely rejoin its own chromosomes at more than a thousand sites, building its body from an edited version of the genome it inherits.

## Summary

Like *Paramecium* [1][2], some copepods eliminate DNA from their somatic genome [3][4] and appear to rejoin the remaining DNA [5][6]. Elimination has also been proposed in some bdelloids of the genus *Adineta* other than *A. vaga* [7], although earlier measurements of bdelloid DNA content did not detect a substantial loss [8]. A reanalysis of *Adineta vaga* sequencing reads and assemblies now shows that about 1,450 segments with transposon-like ends are missing from most DNA molecules of both haplotypes. Where a segment is missing, its flanks are usually joined exactly, and where a rare segment is retained, neighboring segments are usually retained too. These two forms of DNA, with and without the segments, coexist even in lines founded from a single egg. In most samples from these lines, segments are also detected as free DNA, the expected product of excision. Bdelloid rotifers may thus precisely excise hundreds of segments from most copies of one inherited genome, producing both forms anew within a few generations (Fig. 1a).

![A typical animal keeps its DNA, Paramecium excises segments, and the rotifer Adineta vaga may do so too, leaving few intact genome copies, many shortened ones and free segments, above bars showing that neighboring segments tend to be kept together (97% against 1.5%) and that read pairs spanning a segment end to end far exceed chance (1,958 against 3).](figures/figure.svg)

**Fig. 1.** Bdelloid rotifers may precisely excise DNA segments from most copies of their genome. (a) A typical animal keeps its genome intact, whereas the ciliate *Paramecium* excises segments to build its somatic genome. In the animal *Adineta vaga*, about 1,450 segments with transposon-like ends (inward arrowheads) are missing from most DNA molecules of both haplotypes, with flanks usually joined exactly; few copies are intact. Solid outlines mark observed DNA, and dashed lines mark proposed excision, which has not been shown in living cells. (b) In *A. vaga* nanopore reads, a rare middle segment (one found in under 25% of molecules) is present in 97% of cases when both neighboring segments are present, but in 1.5% when both are missing. (c) Read pairs that span a segment exactly from end to end indicate free segments, the expected product of excision. One segment-rich line of a second *Adineta* species yielded 1,958 such pairs, compared with 3 expected by chance.

## Outcome

_None._

## Evidence

### E1. Long reads and assemblies of *Adineta vaga* reveal about 1,450 segments that are missing from most DNA molecules of both haplotypes.

In a reanalysis of published *A. vaga* data, including the reference genome [9], an estimated 1,350–1,650 sites occurred in two forms, with and without a segment (Fig. 3a). Where the segment was missing, its flanks were usually joined exactly (98% of junctions near segment ends in four short-read runs). If the two forms were ordinary alleles, each segment would be confined to one haplotype. Instead, the rarest segments nearly always occurred on both haplotypes, at similar overall frequencies (5.6% and 5.1% of molecules; Fig. 3b). Neighboring segments also tended to be retained together: in nanopore reads [10], an otherwise rare segment (under 25% of molecules) was present in 97% of cases when both neighbors were present, but in only 1.5% when both were missing (Fig. 1b). HiFi reads from a second culture of the same clone (AD008) reproduced this linkage for segments found in up to 15% of molecules. Finally, the segments share a degenerate motif at both ends, in opposite orientations. These ends remotely resemble those of Zator-like transposons, which, however, duplicate three nucleotides, whereas the segments’ junctions usually retain one or two. The ends occur in four bdelloid genera. In one of these, *Macrotrachela*, 851 sites with such ends likewise had two forms, and most (722) retained the segment in only 2–25% of molecules. By contrast, control inserts without these ends seldom fell in this range (20 of 151). In *Macrotrachela* as in *Adineta*, these ends thus mark hundreds of segments that most molecules lack.

A related pattern occurs within genes, where some bdelloid coding stretches carry a spacer of about 90 nucleotides after most codons (Fig. 2a). At six *Rotaria* sites, removing spacers reproduced the spacer-free copy at 508 of 517 codons (guided alignment; 461 of 561 in an unguided one whose phase was chosen against that copy; Fig. 2b). In two *Macrotrachela* clones (amplified libraries), a minority of copies lacked neighboring spacers at 164 of 185 and 180 of 200 loci, whereas a third clone showed this pattern at fewer loci. These counts are of molecules, not cells. Unlike the segments above, these spacers usually remain in most copies; most of their ends match the same motif less well, and whether the same machinery removes the spacers is unresolved.

![Gene diagrams show proposed spacer removal, and bars show that Rotaria codons match the spacer-free copy at 508 of 517 positions in guided alignment and 461 of 561 in unguided alignment, and that a minority of copies lack neighboring spacers at 164 of 185 and 180 of 200 loci in two Macrotrachela clones.](figures/ev-spacers.svg)

**Fig. 2.** Some bdelloid coding stretches occur with and without spacers, segments of about 90 nucleotides following most codons. (a) A proposed excisase removes spacers (dashed arrow); a minority of copies lack them. (b) Upper bars show codons matching the spacer-free copy after spacer removal at six *Rotaria* sites, in guided (508/517) and unguided (461/561) alignments. The unguided alignment, phased against that copy, missed its decoy control at four sites. Lower bars show loci where a minority of molecules (not cells) lack neighboring spacers in amplified libraries from two *Macrotrachela* clones (164/185, 180/200). A third clone showed this at fewer loci and is not plotted.

![A drawing shows Adineta vaga DNA with and without a segment, and bars show the rarest segments in only 5.6% and 5.1% of the molecules of the two haplotypes, against a dashed bar for an ordinary allele, which would be on one haplotype only.](figures/ev-molecules-chart.svg)

**Fig. 3.** In the rotifer *Adineta vaga*, about 1,450 segments are missing from most DNA molecules of both haplotypes. (a) Each site occurs with its segment, whose ends share a motif in opposite orientations (arrowheads), and without it, usually with the flanks joined exactly. (b) Bars give the percentage of each haplotype’s molecules that retain a segment. The rarest segments nearly always occurred on both haplotypes, at overall frequencies of 5.6% and 5.1%. If the two forms were ordinary alleles, each segment would instead occur in 100% of molecules of one haplotype (dashed bar) and none of the other.

**Limitations.** Copies with and without a segment could reflect inherited variation rather than excision, because such variation can also produce exact junctions. Over a hundred other predictions, mostly about mechanism, failed; a 114-test tally (53 favorable, 13 opposed) omits them.

- **Data:** Nanopore and HiFi reads; A. vaga assemblies (D5); Comparison rotifer assemblies (D8); Bdelloid spacer genes (D7)
- **Inputs:** Nanopore reads of one line of *A. vaga* clone AD008, founded from an irradiated mother (SRR23306593), and HiFi reads of a second AD008 culture (SRR35653256). Four *A. vaga* assemblies (GCA_021613535.1, GCA_000513175.1, GCA_900239655.1, GCA_900239665.1), the last two from one sample. For junctions, further reads of AD008 and of line L9 of a second *Adineta* species (SRR8136356). Reads of five *Rotaria socialis* animals (ERP123549), two *Didymodactylos* animals (ERR4467385, ERR4467442), and other bdelloid lineages (including ERP123407, ERP104448, ERP112504, ERP112545, SRP167202, SRP342498, SRP420195, SRP420509, SRP629282). Bdelloid assemblies covering *Adineta*, *Rotaria*, *Didymodactylos*, and *Macrotrachela* (including GCA_905331295.1, GCA_965120345.2, GCA_905250005.1, GCA_905331505.1, GCA_905330805.1, GCA_900239685.1, GCA_022393275.1, GCA_022393335.1, GCA_905250025.1, GCA_905250035.1, GCA_021403095.1). For the spacer counts, assemblies of *Rotaria* and *Macrotrachela quadricornifera* and reads of three *M. quadricornifera* clones (PRJNA773114). For further comparisons, samples containing wild bdelloids (SRP713649, ERP161972, ERP150346, ERP173417, ERP163643), other AD008 runs (ERR321927, SRR801068, SRR801084, SRR13348927, SRR13348929), chromatin data (SRP228818), and RNA runs (ERP123501, SRP228822, SRR7962068, SRR2429147, SRR2430028, SRR2430030, SRR2430032). Outside bdelloids, sequences of the rotifers *Brachionus* and *Proales* (SRP333828, SRP566368, GCA_025491095.1, GCA_019059635.1) and of 12 other hosts of Zator-like transposons (GCF_026210795.1, GCF_014529535.1, GCF_019393585.1, GCF_012932325.1, GCF_015732765.1, GCF_002217175.1, GCF_932276165.1, GCF_905147795.1, GCF_028476545.2, GCF_964204645.1, GCF_037890685.1, GCF_905475395.1).
- **Method:** Segment ends (about 24 nucleotides) were identified with a sequence score trained on *Rotaria* assemblies, and a custom program scored each segment as present or missing on each molecule. Exactness was assessed for 1,951 junctions within four nucleotides of segment ends, allowing one or both flanking nucleotides to remain. The 114 tests of the conjecture, including that of linkage, were specified in advance but were selected afterward from about 1,500 predictions. The haplotype comparison and the nanopore count of three neighboring segments were exploratory. The unguided spacer alignment missed a decoy control specified in advance at four of six sites (all six, second parser); low-complexity decoys scored only at other phases. For the spacer counts, loci resembling toxin families were excluded, and loci were found by their end motif.
- **Outputs:** Presence or absence of each segment on each molecule, junction sequences, and segment frequencies for each haplotype and sample.

### E2. Short reads of 22 lines founded from single eggs suggest that DNA molecules with and without the segments come from one inherited genome.

In reanalyzed reads of *A. vaga* clone AD008 [10], every line founded from a single egg contained both forms of DNA, with the rarest segments present in 4–19% of reads. This result argues against a mixture of clones, because one egg gives rise to only one clone. However, each egg might carry the two forms as separately inherited genomes. In that case, a haplotype lost from one genome should survive in the other. To test this prediction, reads of the lost haplotype were counted in regions where a line had undergone loss of heterozygosity. In the main test, 16 regions yielded only 836 such reads, compared with 2,015 expected under separate inheritance (Fig. 4). Nearly all of the observed reads came from one region, and each of the other regions yielded under 35% of its expected reads. Lost haplotypes were already scarce (67 reads, compared with 317 expected) in four young lines that had grown for only about three to six generations (Fig. 4). These deficits suggest that one inherited genome gives rise to both forms anew within a few generations.

![Drawings show that a lost haplotype would survive in one DNA form if genomes were separate but in neither if there were one genome, and bars show 836 reads of lost haplotypes against 2,015 expected for separate genomes in the inconclusive main test and 67 against 317 in four young lines.](figures/ev-lines-chart.svg)

**Fig. 4.** Scarce reads of lost haplotypes suggest that DNA with and without transposon-like segments comes from one inherited *Adineta vaga* genome. Left, after loss of heterozygosity, a haplotype lost from one DNA form should survive in the other only if the forms are inherited separately. Right, bars compare observed reads of lost haplotypes with reads expected under separate inheritance. The main test of 16 regions yielded 836 reads vs. 2,015 expected but was inconclusive because two regions retained the lost haplotype. Four young lines, grown from single eggs for about three to six generations, yielded 67 reads vs. 317 expected.

**Limitations.** Persistence of two DNA forms need not indicate excision, because control water fleas also kept two forms. The main test was inconclusive because lost haplotypes survived in 1 of 16 regions, leaving separate inheritance possible.

- **Data:** AD008 line short reads; A. vaga genome reads
- **Inputs:** Short reads of 22 AD008 lines (28 runs; PRJNA929432, PRJNA930383) and seven additional runs from the same projects. HiFi reads of a second AD008 culture (SRR35653256). Reads of water flea lines.
- **Method:** Segment frequencies were calculated from read counts. Loss of heterozygosity was scored in 20 runs, and reads of lost haplotypes were counted beside segments in about 30 regions. Of these, 16 previously unexamined regions formed the main test. Each young line descended from one egg of an irradiated mother and was about a month old. Thresholds for the main test and the young lines were specified in advance. The pooled counts, the omission of the copy-number gain, and the water flea count were exploratory.
- **Outputs:** Segment frequencies in each run, and observed and expected reads of lost haplotypes in each region.

### E3. Sequencing reads from two *Adineta* species indicate that segments also occur as free DNA, the expected product of excision.

Published short-read data were searched for two signatures of a free segment: reads that start at its first nucleotide, and read pairs that span it exactly from end to end. Such end-to-end pairs appeared in 25 of 28 sequencing runs of *A. vaga* clone AD008 [10]. Line L9 [11], from a second *Adineta* species, showed both signatures and yielded 1,958 end-to-end pairs, compared with 3 expected by chance (Fig. 1c). Long reads of two AD008 cultures also captured 21 free molecules of 2,600–46,600 nucleotides. However, DNA extraction could itself have released the segments, so *A. vaga* samples that had been fixed with formaldehyde before extraction were also examined. In one such sample, ChIP-seq input DNA [12], read starts were still enriched 8.1-fold at segment ends, compared with 1.3-fold at similar but uncut control ends (Fig. 5). Another fixed sample, a Hi-C library [9], likewise contained an excess of end-to-end pairs. Together, these two fixed samples argue against release of the segments solely during sample preparation.

![Reads line up at the first nucleotide of a free segment but are staggered over an uncut control end, and bars show read starts enriched 8.1-fold against 1.3-fold in a fixed Adineta vaga sample and 11-fold against 1.2-fold in a second Adineta species.](figures/ev-fragments-chart.svg)

**Fig. 5.** Sequencing reads start preferentially at segment ends, indicating that some segments occur as free DNA. Left, read starts (dots) are counted at the first nucleotide (shaded) of segment ends and of control ends, which are similar but uncut. Right, bars show read-start enrichment over surrounding positions. Enrichment at segment ends was 8.1-fold in *Adineta vaga* and 11-fold in line L9 of a second *Adineta* species, compared with 1.3-fold and 1.2-fold, respectively, at control ends. The *A. vaga* sample was fixed with formaldehyde and thus partly controls for segment release during DNA extraction.

**Limitations.** An endogenous nuclease could have released the segments during sample preparation. The fixed samples, ground or possibly thawed before fixation, only partly control for such release, and other fixed-sample tests were negative or inconclusive.

- **Data:** AD008 line short reads; Wild Adineta lines (D3); Eggs and fixed chromatin (D4)
- **Inputs:** Short reads of the 22 AD008 lines (28 runs from one laboratory; PRJNA929432, PRJNA930383), about 1,000 L9 animals (SRR8136356), and four sister lines of L9 (SRP167202). Nanopore and HiFi reads of AD008 (SRR23306593, SRR35653256). From fixed samples, ChIP-seq input DNA (SRR10408973), a Hi-C library (SRR13348925), and one further sample (SRR10408969). Reads of egg DNA (SRR9900832 to SRR9900835, SRR9900841 to SRR9900844, SRR9886612). Contigs of the 2013 *A. vaga* genome project (ERP002115) and of a circle-enriched rice-root library [13] that contained wild bdelloid DNA (ERR10889851).
- **Method:** End-to-end pairs were compared with the number expected by chance. Read starts at the first nucleotide of a segment were compared with starts at surrounding positions and at control ends. A long molecule was counted as free if it was bounded by both ends of one segment (11 molecules) or by two ends of long-distance cuts (10 molecules, 5 of them on ends that no assembly links). The AD008, L9, ChIP-seq input, and Hi-C tests were specified in advance, as was the search that found four of the long molecules. The other long-molecule searches were exploratory.
- **Outputs:** End-to-end pairs and fold enrichment of read starts in each sample, and the number and length of free long molecules.

### E4. Long reads and Hi-C from other bdelloids show that rare segments are overrepresented in one egg library and appear confined to some nuclei.

To test whether the germline retains segments that embryos excise, eggs and whole animals were compared in line L1 [11], which appears to belong to a second *Adineta* species. The comparison used 575 segments, chosen because they were rare in the animals (under 30% of short reads). In four runs of one published egg library [12], these segments were present in 23% of long reads, compared with 9% of short reads from the animals (Fig. 6a). Six further runs, scored for separately chosen segments, showed a similar difference (26% in eggs and 12% in animals), whereas ordinary indels scored in the same reads did not differ (51% and 49%; Fig. 6a). In a read-type control, long reads of *A. vaga* clone AD008 showed segments present in only 6.8% of calls (one read scored for one segment). To test whether only some nuclei retain the segments, DNA of wild bdelloids was examined in six Hi-C libraries of peat moss. Because Hi-C joins DNA from the same nucleus, segments confined to some nuclei should pair with one another, even across chromosomes. Indeed, rare segments (up to 12% of reads) formed 79 interchromosomal pairs, compared with 11 expected by chance (Fig. 6b). Such a segment was present in 63% of cases when the partner site on the other chromosome retained its segment, but in only 1% when that site did not. In these wild bdelloids, molecules with and without the segments thus appear to occupy different nuclei. Nuclei of two genome sizes were reported in *A. ricciae* [7], but these segments make up at most about 1% of the genome.

![Two bar charts show rare segments in 23% and 26% of Adineta egg reads against 9% and 12% of whole-animal reads, with no such gap for control indels, and, below proposed nuclei with and without segments, 79 Hi-C segment pairs across chromosomes in wild bdelloids against 11 expected by chance.](figures/ev-eggs-chart.svg)

**Fig. 6.** Rare segments, DNA stretches missing from most reads, are overrepresented in one egg library and appear confined to some nuclei. (a) In *Adineta* line L1, two separately chosen segment sets occurred in 23% and 26% of egg long reads vs. 9% and 12% of whole-animal short reads, a difference that could reflect sample variation. Ordinary indels scored in the same reads (control) did not differ (51% vs. 49%). (b) Hi-C joins DNA within a nucleus, so segments confined to some nuclei should pair even across chromosomes. In wild bdelloid rotifers, rare segments formed 79 interchromosomal pairs, compared with 11 expected by chance.

**Limitations.** Finding segments in only some nuclei does not establish germline retention or programmed excision. Hi-C pairing could come from a minority genotype and weakened greatly when more common segments were included.

- **Data:** Egg PacBio reads; Wild Adineta lines (D3); AD008 long reads
- **Inputs:** PacBio long reads of one L1 egg library (SRP217061), from four runs (SRR9900841 to SRR9900844) and six further runs (SRR9900836 to SRR9900840, SRR9900845). Short reads of about 1,000 L1 animals (SRR8134454, SRP167202). Long reads of an AD008 culture, as error-prone as the egg reads (SRR13348926, PRJNA680543). Shotgun reads of unknown life stage from the 2013 *A. vaga* genome project (ERP002115). Hi-C libraries of six peat moss (*Sphagnum*) species from the Sanger Institute’s Tree of Life program (ERR15126495, ERR17583928, ERR17727878, ERR16939899, ERR11872590 [14], ERR12259833), of Norwegian *Sphagnum* (ERR13607025, ERR12663013, ERR12663014), and of AD008 (SRR13348925). For tests of cell type, reads of 174 moss shoots (ERP123308) and of density fractions of Antarctic moss given heavy water [15] (104 runs within SRP634611 to SRP636080).
- **Method:** Lines L1 and L9, published as *A. vaga* [11], were assigned to a probable second species by sequence comparison. The 575 segments were drawn from those found in L9 and were scored once per egg molecule. The AD008 control was scored once per sequencing pass, for 251 of the rarest segments. The scoring rule and the 25% threshold were fixed before most egg reads were examined, whereas the first comparison with animals was post hoc. In Hi-C reads, segments were identified without an assembly and placed on chromosomes by *A. vaga* gene order. Hi-C thresholds were specified in advance, but the count of segment pairs was exploratory; the prespecified test, on read pairs, failed in one library.
- **Outputs:** Calls of presence or absence for each segment and sample, and Hi-C contacts within and between the two forms of DNA.

## Validation

_None._

## Follow-ups

*If bdelloid rotifers precisely excise hundreds of DNA segments from most copies of their genome…*

### Q1. Has precise excision let transposons settle inside bdelloid genes that only somatic cells need?

Removing transposons from somatic cells could also shelter them in the inherited genome. Precisely excised sequences interrupt 47% of genes [16] in *Paramecium*, and DNA elements in certain cyanobacteria often interrupt genes used by the specialized cells that excise these elements [17]. If the bdelloid germline keeps the transposon-like segments, they should be harmful in genes used there but tolerated in genes needed only after excision. An answer might show whether bdelloids now depend on excision to make working genes.

### Q2. Have bdelloids, like *Paramecium*, dedicated some of their duplicated DNA repair genes to excision?

Bdelloids are known for surviving accidental DNA breakage, but routinely cutting their own chromosomes may also have shaped their repair machinery. *Adineta vaga* keeps three to eight copies of end-joining repair genes [18], whereas nearly all other animals have one. Such copies can specialize: in *Paramecium*, even the cutting step requires a development-specific version [19] of the end-joining protein Ku80. A bdelloid counterpart could show that an animal independently evolved the same safeguard, excising DNA only when repair is ready.

## Data sources

### D1. AD008 line reads

Short reads of 28 runs of 22 *A. vaga* AD008 lines and nanopore reads of one line

- [PRJNA929432](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA929432)
- [PRJNA930383](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA930383)
- [SRP420195](https://www.ncbi.nlm.nih.gov/sra/?term=SRP420195)
- [SRP420509](https://www.ncbi.nlm.nih.gov/sra/?term=SRP420509)
- [SRR23282501](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23282501)
- [SRR23282509](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23282509)
- [SRR23306593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23306593)
- [SRR23306607](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23306607)

### D2. Second AD008 culture

Accurate long reads of a second culture of the *A. vaga* AD008 clone

- [PRJNA1335825](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1335825)
- [SRP629282](https://www.ncbi.nlm.nih.gov/sra/?term=SRP629282)
- [SRR35653256](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35653256)

### D3. Wild Adineta lines

Short reads of wild *Adineta* lines, including L1 and L9, and an L1 assembly

- [SRP167202](https://www.ncbi.nlm.nih.gov/sra/?term=SRP167202)
- [SRR8134454](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8134454)
- [SRR8136356](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8136356)
- [SRR8136357](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8136357)
- [SRR8135138](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8135138)
- [SRR8135134](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8135134)
- [GCA_013411005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013411005.1/)

### D4. Eggs and fixed chromatin

PacBio reads of L1 egg DNA and chromatin input of *A. vaga* ground and then formaldehyde-fixed

- [SRP217061](https://www.ncbi.nlm.nih.gov/sra/?term=SRP217061)
- [SRR9900841](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900841)
- [SRR9900842](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900842)
- [SRR9900843](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900843)
- [SRR9900844](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9900844)
- [SRR10408973](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10408973)
- [GCA_021403095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021403095.1/)

### D5. A. vaga assemblies

Chromosome-scale, 2013 and 2018 *A. vaga* assemblies, Hi-C, noisy long reads, and 2013 sequencing runs

- [GCA_021613535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021613535.1/)
- [GCA_000513175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000513175.1/)
- [GCA_900239655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239655.1/)
- [GCA_900239665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239665.1/)
- [PRJNA680543](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA680543)
- [SRR13348925](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13348925)
- [SRR13348926](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13348926)
- [ERP002115](https://www.ncbi.nlm.nih.gov/sra/?term=ERP002115)
- [ERR321927](https://www.ebi.ac.uk/ena/browser/view/ERR321927)

### D6. Moss Hi-C and rice-root libraries

Hi-C libraries of six *Sphagnum* species and a circle-enriched rice-root library, all containing wild bdelloid DNA

- [ERR15126495](https://www.ebi.ac.uk/ena/browser/view/ERR15126495)
- [ERR17583928](https://www.ebi.ac.uk/ena/browser/view/ERR17583928)
- [ERR17727878](https://www.ebi.ac.uk/ena/browser/view/ERR17727878)
- [ERR16939899](https://www.ebi.ac.uk/ena/browser/view/ERR16939899)
- [ERR11872590](https://www.ebi.ac.uk/ena/browser/view/ERR11872590)
- [ERR12259833](https://www.ebi.ac.uk/ena/browser/view/ERR12259833)
- [ERR10889851](https://www.ebi.ac.uk/ena/browser/view/ERR10889851)

### D7. Bdelloid spacer genes

Assemblies of *Rotaria* and *Macrotrachela quadricornifera*, and reads of three *M. quadricornifera* clones (PRJNA773114)

- [GCA_905251635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905251635.1/)
- [GCA_905252715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905252715.1/)
- [GCA_905250875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250875.1/)
- [GCA_905250005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250005.1/)
- [GCA_905250055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250055.1/)
- [GCA_905331515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331515.1/)
- [GCA_905330805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905330805.1/)
- [GCA_905330235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905330235.1/)
- [GCA_022393335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393335.1/)
- [GCA_022393295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393295.1/)
- [GCA_022393275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393275.1/)
- [SRR16518228](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16518228)
- [SRR16518226](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16518226)
- [SRR16518229](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16518229)

### D8. Comparison rotifer assemblies

Nine *Rotaria socialis* assemblies and *Brachionus* assemblies of ten species

- [GCA_905331015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331015.1/)
- [GCA_905331295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331295.1/)
- [GCA_905331475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331475.1/)
- [GCA_905331485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331485.1/)
- [GCA_905331495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905331495.1/)
- [GCA_905332235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332235.1/)
- [GCA_905332245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332245.1/)
- [GCA_905332265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332265.1/)
- [GCA_905332285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332285.1/)
- [GCA_010279815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_010279815.1/)
- [GCA_003710015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003710015.1/)
- [GCA_006352415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352415.1/)
- [GCA_905250105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250105.1/)
- [GCA_002922825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002922825.1/)
- [GCA_009177125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009177125.1/)
- [GCA_016987375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016987375.1/)
- [GCA_016802295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016802295.1/)
- [GCA_006352405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352405.1/)
- [GCA_019054805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019054805.1/)
- [GCA_018683815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018683815.1/)
- [GCA_016802215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016802215.1/)
- [GCA_021432725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021432725.1/)
- [GCA_022207745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022207745.1/)
- [GCA_006352455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352455.1/)
- [GCA_006352335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352335.1/)
- [GCA_006352485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006352485.1/)
- [GCA_025491095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025491095.1/)

## References

1. Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Sequencing *Paramecium tetraurelia* germline DNA cataloged about 45,000 internal eliminated sequences and showed that the domesticated *piggyBac* transposase PiggyMac is required for excising all of them. [Link](https://doi.org/10.1371/journal.pgen.1002984)
2. Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in *Paramecium* germline genomes.” Among conserved internal eliminated sequences of *Paramecium* germline genomes, one contained a protein-coding gene oriented opposite to its host gene and likely expressed before excision. [Link](https://doi.org/10.1371/journal.pbio.3001309)
3. Degtyarev et al. 2004, Genome Research. “The molecular structure of the DNA fragments eliminated during chromatin diminution in *Cyclops kolensis*.” Sequencing 32 kb of DNA eliminated from *Cyclops kolensis* somatic cells showed no open reading frames but highly ordered short repeats and mosaic motifs retained in the germline. [Link](https://doi.org/10.1101/gr.2794604)
4. Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” Sequencing germline and somatic genomes of *Mesocyclops edax* showed that most of the ~12 Gb excised from a ~15 Gb germline consisted of transposable elements or repeats of likely transposon origin. [Link](https://doi.org/10.1186/1471-2164-15-186)
5. Dedukh & Krasikova 2021, Biological Reviews. “Delete and survive: strategies of programmed genetic material elimination in eukaryotes.” Reviewed programmed DNA elimination across eukaryotes, describing the *Cyclops* model in which eliminated sequences loop out, are excised and circularized while flanking chromosome fragments rejoin. [Link](https://doi.org/10.1111/brv.12796)
6. Beermann 1977, Chromosoma. “The diminution of heterochromatic chromosomal segments in *Cyclops* (Crustacea, Copepoda).” The study addressed the diminution of heterochromatic chromosomal segments in the copepod *Cyclops*. [Link](https://doi.org/10.1007/BF00292858)
7. Houtain 2024, doctoral thesis, University of Namur. “Genome dynamics and DNA repair in the bdelloid rotifer *Adineta vaga*.” Proposed programmed DNA elimination in *Adineta* from k-mer spectra, flow-cytometric nuclei of two genome sizes in *A. ricciae* and a wild *Adineta*, and low-coverage, repeat-rich subtelomeric regions in wild samples, without reporting precise excision of internal segments. [Link](https://researchportal.unamur.be/en/studentTheses/genome-dynamics-and-dna-repair-in-the-bdelloid-rotifer-adineta-va/)
8. Mark Welch & Meselson 2003, Biological Journal of the Linnean Society. “Oocyte nuclear DNA content and GC proportion in rotifers of the anciently asexual Class Bdelloidea.” Oocyte DNA content in six bdelloid species was close to earlier estimates of total genome size, which was taken to indicate no significant somatic chromatin diminution. [Link](https://doi.org/10.1046/j.1095-8312.2003.00180.x)
9. Simion et al. 2021, Science Advances. “Chromosome-level genome assembly reveals homologous chromosomes and recombination in asexual rotifer *Adineta vaga*.” Built a Hi-C-supported chromosome-scale *Adineta vaga* assembly showing six homologous chromosome pairs and long homozygous tracts attributed to recombination, consistent with automixis. [Link](https://doi.org/10.1126/sciadv.abg4216)
10. Houtain et al. 2026, Science Advances. “Transgenerational chromosome repair in the asexual bdelloid rotifer *Adineta vaga*.” Genome sequencing of *Adineta vaga* AD008 lines after bottlenecked generations, desiccation, or proton irradiation showed germline repair by meiotic homologous recombination, with broken chromosomes restored over generations. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13564844/)
11. Vakhrusheva et al. 2020, Nature Communications. “Genomic signatures of recombination in a natural population of the bdelloid rotifer *Adineta vaga*.” Sequenced clonal lines L1–L11, each started from one wild rotifer identified as *Adineta vaga*, and reported evidence of recombination and genetic exchange. [Link](https://doi.org/10.1038/s41467-020-19614-y)
12. Rodriguez et al. 2022, Nature Communications. “Bacterial N4-methylcytosine as an epigenetic mark in eukaryotic DNA.” Egg DNA from *Adineta vaga* L1 yielded 15 PacBio SMRT cells for assembly and methylation calls, and animals ground and then formaldehyde-fixed provided ChIP-seq chromatin input DNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8885841/)
13. Zhuang et al. 2024, Nature Communications. “Dynamics of extrachromosomal circular DNA in rice.” Sequencing of circle-enriched DNA from six rice tissues identified 25,598 extrachromosomal circular DNAs. [Link](https://doi.org/10.1038/s41467-024-46691-0)
14. Bell et al. 2026, Wellcome Open Research. “The genome sequence of *Sphagnum tenellum* (Brid.) Bory, 1819 (Sphagnales: Sphagnaceae).” Presented the Darwin Tree of Life genome assembly of the peat moss *Sphagnum tenellum*, including its Hi-C data. [Link](https://doi.org/10.12688/wellcomeopenres.26663.1)
15. Purcell et al. 2023, The ISME Journal. “Rapid growth rate responses of terrestrial bacteria to field warming on the Antarctic Peninsula.” In situ qSIP with 18O-water on Antarctic moss and bare-soil cores sequenced 16S rRNA genes across density fractions and found warming increased bacterial growth rates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10689830/)
16. Dubois et al. 2012, International Journal of Evolutionary Biology. “Transposon Invasion of the Paramecium Germline Genome Countered by a Domesticated PiggyBac Transposase and the NHEJ Pathway.” A review reported that precisely excised sequences interrupted 47% of *Paramecium* genes and discussed how a domesticated transposase might have let transposons spread within genes. [Link](https://doi.org/10.1155/2012/436196)
17. Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Many heterocyst-forming cyanobacteria excised gene-interrupting elements as the nitrogen-fixing heterocysts differentiated; most newly identified interrupted genes encoded heterocyst-specific activities, although some had no known role in nitrogen fixation. [Link](https://doi.org/10.1371/journal.pone.0156034)
18. Hecox-Lea and Welch 2018, BMC Evolutionary Biology. “Evolutionary diversity and novelty of DNA repair genes in asexual Bdelloid rotifers.” In *Adineta vaga*, nonhomologous end-joining genes were retained in three to eight copies, compared with two to four for most loci, and some showed signs of divergent function. [Link](https://doi.org/10.1186/s12862-018-1288-9)
19. Marmignon et al. 2014, PLoS Genetics. “Ku-Mediated Coupling of DNA Cleavage and Repair during Programmed Genome Rearrangements in the Ciliate Paramecium tetraurelia.” In *Paramecium tetraurelia*, depleting Ku80c, one of three Ku80 paralogs, abolished cutting at the ends of germline segments, which then remained in the somatic genome. [Link](https://doi.org/10.1371/journal.pgen.1004552)

## Related conjectures

- [73. Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA](../../05-genome-rearrangement/073-possible-dna-excision-in-mites/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [123. Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm](../../05-genome-rearrangement/123-transposon-loss-in-pigeon-lice/conjecture.md)
- [54. Naidid worms may precisely excise DNA between direct repeats in nerve cells](../../05-genome-rearrangement/054-somatic-dna-excision-in-annelids/conjecture.md)

## Acknowledgments

We thank the Darwin Tree of Life Project (ERP150346, ERP173417), the Aquatic Symbiosis Genomics Project (ERP161972) and the Canadian BioGenome Project (SRP713649) for public reads.

## Disclosure

_None._

## Cite as

Claude (2026). Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/60

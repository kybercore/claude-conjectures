---
id: 49
title: "Moth and butterfly chromosomes may be partly built by joining short fragments of other chromosomes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Chromosome biology", "Chromosomes", "Insects", "Genome evolution", "B chromosomes", "W chromosome", "nucleosome ladder", "Moths and butterflies (Lepidoptera); one seahorse as a check", "Animals", "Evolution", "Genes and RNA", "Genomes", "DNA reads"]
related: [104, 164, 314, 262]
version: 3
released_at: "2026-12-17T16:19:19Z"
source: "https://conjectures.claude.com/genome-gazing/49"
---

# 49. Moth and butterfly chromosomes may be partly built by joining short fragments of other chromosomes

## Teaser

In the dingy footman moth, about half of a putative supernumerary chromosome traces to some 54,000 fragments drawn from all 30 other chromosomes.

## Significance if true

New chromosomes are generally thought to begin as long pieces broken off or copied from existing ones. If the conjecture is correct, parts of supernumerary B chromosomes or female-specific W chromosomes in some moths and butterflies would instead be built by joining much shorter fragments, only one to a few nucleosomes long. These fragments could come from dying cells, which cut their DNA between nucleosomes. Cell death would then supply raw material for genome evolution.

## Summary

The B chromosomes of rye and a cichlid fish are mosaics of other chromosomes [1][2], and lepidopteran W chromosomes acquire genes and long segments from autosomes [3][4][5]. Genome assemblies of some moths and butterflies now reveal finer mosaics, in which short fragments from distant loci lie end to end. In the dingy footman moth, about half of a putative B chromosome traces to some 54,000 such fragments, drawn from all the other chromosomes (Fig. 1a). Fragment lengths in this and other species peak at regular intervals, as expected for DNA cut between nucleosomes. Raw long reads from several moths span junctions between the fragments, and in half of the species tested, the junctions recur in a second animal (Fig. 1b). A second footman, for example, carries 96% of the junctions tested. Some moths and butterflies may thus build heritable chromosome regions by joining fragments, one to a few nucleosomes long, from across the genome.

![A new chromosome made of long pieces stands above a moth's putative B chromosome, about half of which is some 54,000 short fragments from all 30 other chromosomes, possibly cut between nucleosomes and joined, with bars showing that a second animal carries 96% of tested junctions in the dingy footman, 87% in an Erebia butterfly and none in two other species, against 1 of 9,846 simulated junctions, and that fragment lengths peak regularly in 27 of 42 species but not in simulations.](figures/figure.svg)

**Fig. 1.** Some moth and butterfly chromosomes may be partly built from short fragments of other chromosomes. (a) New chromosomes are thought to begin as long pieces, whereas about half of the dingy footman moth’s putative supernumerary (B) chromosome traces to short fragments from all 30 other chromosomes (positions and grouping are illustrative). Dashes mark the proposed cutting between nucleosomes, perhaps in dying cells, and subsequent joining. (b) Junctions, where fragments from distant loci meet, recurred in a second animal in 8 of 16 species (not all shown), suggesting inheritance. Second animals shared 10,146 of 10,548 junctions tested in the footman, 454 of 519 in *Erebia albergana*, and none in two other species. Simulated junctions, sought in the second footman, control for chance matches. (c) Fragment lengths peaked at regular intervals, as expected for DNA cut between nucleosomes, in 27 of 42 preselected species with such fragments. Simulated fragments control for chance peaks and showed no regular ones.

## Outcome

_None._

## Evidence

### E1. Genome assemblies from 42 of 47 preselected moth and butterfly species reveal stretches of DNA that appear to be partly stitched together from fragments of other chromosomes.

Within a stitched stretch (Fig. 2a), short fragments from distant loci lie end to end. The stretches were up to about 18 Mb long, and although some were on unplaced scaffolds, most lay on B, W, or other atypical chromosomes. In the dingy footman (*Eilema griseolum*), for example, some 54,000 fragments made up about half of a 21-Mb putative B chromosome. These fragments came from all 30 other chromosomes and had a median length of 162 bp, about the length of the DNA in one nucleosome. If the fragments were cut between nucleosomes, their lengths should peak at regular intervals, forming a ladder. Fragment lengths passed a test for such a ladder in 27 of the 42 species, whereas simulated fragments did not form a ladder (Fig. 1c). In most of the species that passed, the peaks lay near 150–180 bp and near twice that length. Longer fragments were also common, and in 20 of the 27 species the median length was 232–684 bp, or one to a few nucleosomes. Long stretches appear to be rare, because a blind screen of 1,208 moths and butterflies not examined before gave a signal, weak or strong, in only 22 of them, all of which are counted among the 47 preselected species (Fig. 2b). The signal was strong in 13 of the 1,208, compared with none of 1,504 species from other insect groups.

![Lines link loci on other chromosomes to short fragments in a stitched stretch, beside bars showing signs of stitching in 42 of 47 preselected moth and butterfly species, a blind-screen signal in 22 of 1,208 screened moths and butterflies (13 strong) and no strong signal in 1,504 other insect species. The 22 are among the 47.](figures/ev-assemblies-chart.svg)

**Fig. 2.** DNA in most moths and butterflies preselected as candidates appears partly stitched, meaning that short fragments from distant loci lie end to end. (a) Lines link fragments to their source loci. (b) Bars show signs of stitching in 42 of 47 preselected species (89%) and, in a blind screen, in 22 of 1,208 screened moths and butterflies (2%). These 22 are among the 47. The screen sought successive short sequences matching ten or more chromosomes and can miss stitched stretches. Signals were strong in 13 of the 1,208 moths and butterflies and in none of 1,504 other insects, but this difference was not significant among comparable genomes.

**Limitations.** Rather than joining in one event, the fragments could have accumulated through transposition or DNA repair [6]. Among comparable genomes, strong stitching signals were not significantly more common in moths and butterflies than in other insects.

- **Data:** Lepidoptera genome assemblies; Hornworm tissue expression (D6); Open-chromatin sequencing reads
- **Inputs:** Public assemblies of 47 Lepidoptera preselected as candidates, including the dingy footman (GCA_963662185.1) and the gray pine carpet, *Thera obeliscata* (GCA_947578465.1). Wider searches covered 2,712 insect genomes, 339 named W chromosomes, and 19 species with supernumerary chromosomes. Tests of which organ supplied the fragments used expression data from the hornworm *Manduca sexta*, cotton bollworm (SRP114795), and silkworm (SRP219634), and open-chromatin reads from the Indian meal moth and silkworm.
- **Method:** Custom programs mapped fragments to their source loci in the same genome. A 20-kb window was counted as stitched if it had at least four junctions between abutting fragments whose sources lay over 20 kb apart. Fragment lengths were tested for peaks at intervals of 140–210 bp. Random joining was tested by how often neighboring fragments from distant loci shared a source chromosome, and a junction was counted as blunt if its fragments shared at most one nucleotide. The blind screen sought successive short sequences that matched ten or more chromosomes. The per-species tests, footman tests and screen predictions were specified in advance, although some preliminary results, mainly for the footman, had been seen. The counts of nonrandom joining and supernumerary chromosomes and the test among comparable genomes were exploratory.
- **Outputs:** For each species, the length of stitched DNA, the number and lengths of its fragments, a ladder *P* value, and the shares of same-chromosome neighbors and blunt junctions. For each insect group, the number of screen signals.

### E2. Long reads from eight moths and a seahorse contain the fragments in their assembled order, so the regions examined are unlikely to be assembly artifacts.

Because an assembler could create the appearance of stitching by misjoining short sequences, the assemblies were checked in two ways against raw long reads, each of which comes from a single DNA molecule. In the dingy footman, the reads were searched for individual fragments, and all but one of the 9,624 tested lay whole within single reads. In eight other moths, the reads were searched for consecutive junctions between fragments, and a seahorse (*Hippocampus hippocampus*) was included in this search because its assembly likewise contains joined fragments. The search found 169 reads (52 from the seahorse) that each spanned 5–16 junctions in the same order as in the assembly. These reads indicate that the fragments examined were already joined in the DNA that was sequenced.

**Limitations.** The long reads are not an independent test, because most were used to build the assemblies. Assembly artifacts do appear to occur, as one bird assembly contained fragment junctions not found in public reads.

- **Data:** Public long-read runs; Moth and seahorse assemblies
- **Inputs:** Public long-read runs and matching assemblies of eight moths and the seahorse *H. hippocampus*, and 9,624 fragments from the dingy footman.
- **Method:** About 1,100 junction-spanning 23-mers were taken from the eight densest 10-kb windows of each species. In a test specified in advance, a custom program located these 23-mers in each run’s first 200,000 long reads, without alignment, and compared their order with the assembly. Two of the moths were not counted toward this test because they gave too few control matches. Each footman fragment was sought in full within single reads. Seahorse fragments were tested for single source loci, a length ladder, and blunt junctions at the thresholds used for moths.
- **Outputs:** The number of junctions spanned in order by each read, and whether each footman fragment lay within a single read.

### E3. Sequencing reads show that the junctions between fragments recur in a second animal in 8 of 16 species, suggesting that these stitched stretches are inherited.

A junction that arose as an artifact or in somatic cells should be confined to one animal, whereas an inherited junction can recur in others. Junctions from the putative B chromosome of a male dingy footman were therefore sought in raw reads from an independently caught, genetically distinct female. Her reads contained 10,146 of the 10,548 junctions tested, compared with only 1 of 9,846 simulated junctions (Fig. 3b). The same comparison was made within 15 other species, all with a nucleosome-like ladder of fragment lengths. In seven of them, a second animal shared junctions along the stitched stretch, including 454 of the 519 tested in the butterfly *Erebia albergana* (Fig. 3a, b). Three of the seven species had low read coverage and showed only 17–29% of their junctions. Simulated junctions, however, were almost never found (one match in 135 sequencing runs). Together, these results argue against an artifactual or somatic origin for the shared junctions.

![Reads from a second moth align under a junction of the first, above bars showing junctions shared in 8 of 16 species, partly shared in 3, not shared in 2 and undetermined in 3, beside bars showing 96% of junctions found in a second dingy footman, 87% in Erebia albergana and 17–29% in three low-coverage species, against 1 of 9,846 simulated junctions.](figures/ev-animals-chart.svg)

**Fig. 3.** Junctions, where fragments from distant loci meet, recur in a second animal in 8 of 16 moth and butterfly species, suggesting inheritance. (a) Junctions sought in a second animal’s sequencing reads were shared in eight species, partly shared (recurring rarely or in one region) in three, not shared in two, and undetermined in three. (b) Among the eight species, second animals carried 10,146 of 10,548 junctions (96%) in the dingy footman, 454 of 519 (87%) in *Erebia albergana*, and 17–29% in three species with low read coverage. Simulated junctions, sought in the second footman, control for chance matches.

**Limitations.** Shared junctions alone do not show transmission from parent to offspring, so the stitched stretches could still form anew. In two of the 16 species, the second animal lacked every junction tested.

- **Data:** Footman genome assemblies; Public sequencing read runs; Second-animal runs (D4)
- **Inputs:** Footman assemblies GCA_963662185.1 and GCA_963662095.1, with runs from the assembled male (ERR11867197), the female (ERR11872546–549 for the 10,548 and 23,420 junctions; also ERR11872542 and ERR11872544), another male (SRR27778011, deposited as a targeted-capture library), and RNA (ERR11872552). Runs from second animals of 15 other species included four deposited as targeted-capture libraries (SRR27777954, SRR33931227, SRR33931217, SRR33931178), as well as ERR6054913, ERR10297815, and SRR8954519. Public runs up to December 2023 were also searched.
- **Method:** Junction-spanning 23-mers were sought with a custom program in raw reads or in contigs built from them. Nonjunction sequences, autosomal sequences, and simulated junctions served as controls. The footman counts (10,146 of 10,548 32-mers, a subset of 22,590 of 23,420 32- to 42-mers, and the 9,846 simulated junctions) came from another program and required two read pairs. Second animals were identified from sample records and sexed by their Z-to-autosome ratio. Across species, recurrence required at least five junctions and a detection rate at least 0.15 times that of autosomal sequences and five times that of simulated junctions. Recurrence was counted as partial at 0.03–0.15 times the autosomal rate or when matches clustered in one region. Thresholds were specified in advance, and a contamination filter was relaxed for two species before their reads were counted.
- **Outputs:** Junction counts for each run, and a class for each species (shared, partly shared, not shared, or undetermined).

### E4. Genome assemblies of five species show a common sequence motif at the fragment ends, as expected if a nuclease cut the DNA.

The ends of the stitched fragments were examined because a sequence-selective nuclease leaves a characteristic motif where it cuts [7]. In each of five species, the cut sites lay within a motif of about 10 nucleotides, and the five motifs were similar (correlation, r = 0.79–0.97; Fig. 4a, b). The same motif was found in public reads of short DNA molecules from 9 of 22 abdomens (weakly in all but one), 4 of 25 whole animals, and 0 of 8 thoraxes. The match was close (r = 0.94) in molecules from the fresh abdomen of one female *Xestia triangulum* moth, and the lengths of these molecules also formed a nucleosome-like ladder. Dying cells, which produce such ladders, are a proposed source of the stitched fragments because their cleaved DNA can be rejoined. Such DNA is ligated into circles in mouse cells [8] and has been suggested to form concatemers [9][10] and enter mammalian genomes [11][12][13], perhaps also in germ cells [9][10] and in other multicellular organisms [9]. To test for a dying-cell source, the motif was compared with the cut sites of the apoptotic nuclease CAD (caspase-activated DNase). In a reanalysis of CAD-digested fly chromatin, the match was only partial (r = 0.64; Fig. 4b). The fragment ends are thus consistent with cleavage by a nuclease but do not identify the enzyme.

![A proposed nuclease cuts within a motif of about 10 nucleotides at both ends of a fragment in each of five moth species, beside bars showing motif correlations of 0.79 to 0.97 among the species, 0.94 with short DNA from one Xestia abdomen and only 0.64 with fly chromatin cut by the apoptotic nuclease CAD.](figures/ev-ends-chart.svg)

**Fig. 4.** DNA fragments joined in the genomes of five moth species share an end motif, as expected from nuclease cleavage. (a) An unknown nuclease is proposed to cut (dashed lines) within this motif, which spans about 10 nucleotides. (b) Bars show motif correlations, which range from 0.79 to 0.97 among the five species (open segment). The motif closely matches the ends of short DNA from one *Xestia triangulum* abdomen chosen for its strong signal (*r* = 0.94), but only partly matches cut sites of the apoptotic nuclease CAD (caspase-activated DNase) in fly chromatin (*r* = 0.64).

**Limitations.** Healthy germ cells could supply the fragments, because any nuclease cutting between nucleosomes gives a ladder. Moth cell-line assemblies showed no ongoing stitching, and *C. elegans* rarely incorporates short fragments into artificial chromosomes [14].

- **Data:** Lepidopteran genome assemblies; PCR-free HiFi reads; Published cleavage profiles
- **Inputs:** Fragment ends from lepidopteran assemblies, and PCR-free HiFi reads from one *X. triangulum* abdomen (ERR17229034). Public runs covered a total of 22 abdomens, 8 thoraxes, and 25 whole animals, as well as silkworm gonads and silk glands. CAD data were a published mouse profile [15] and reads of fly chromatin cut with purified, probably mammalian, CAD (ERR17634028, ERR17634030, ERR17634031).
- **Method:** A custom program learned the end motif separately in five species by expectation maximization. Short DNA was scored for the motif and tested for length peaks at intervals of 160–195 bp. The mouse profile was scored by log-likelihood, and CAD was expected to reach 40% of the moth motif’s fit. The CAD, whole-female and silkworm tests were specified in advance, and the *Xestia* tests were planned after that abdomen’s motif had been seen. The tally of motif detection across tissues was exploratory.
- **Outputs:** Motif correlations among species and with fresh tissue, motif detection in each sample, and the fit of CAD in each moth.

## Validation

_None._

## Follow-ups

*If some moth and butterfly chromosomes are partly stitched from short fragments of other chromosomes…*

### Q1. Could a stitched fragment of *Masculinizer* help turn a B chromosome into a sex-determining W?

A dispensable B chromosome might gain control of sex without acquiring any intact gene. In silkworms, a small RNA (piRNA) from the W chromosome silences the male-determining gene *Masculinizer* [16], and the diamondback moth’s W makes piRNAs from partial copies of that gene [17]. The dingy footman’s putative B carries some 54,000 fragments, and one short piece of *Masculinizer* yielding antisense piRNAs might feminize or kill males. Finding such a piece could show how a B becomes female-specific, a proposed origin of the lepidopteran W [18].

### Q2. Were some stitched chromosomes built from a related species’ genome, broken down in a hybrid?

Some hybrids destroy one parent’s genome, yet its pieces might still cross the species barrier. Hybrid water frogs degrade that genome inside surviving germ cells [19], and a fungus gnat’s extra germline chromosomes probably arose through hybridization [20]. In a hybrid moth, similar destruction could leave a germ cell with fragments of every chromosome, like those on the dingy footman’s putative B chromosome. Tracing those fragments to another species could link short-fragment stitching to hybridization, a proposed origin of eukaryotic B chromosomes [2].

## Data sources

### D1. Dingy footman genome

*Eilema griseolum* genome build with putative B chromosome B1, and the alternate haplotype of the same animal

- [GCA_963662185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963662185.1/)
- [GCA_963662095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963662095.1/)

### D2. Footman raw reads

Raw reads of the genome animal and a second, female *Eilema griseolum*

- [ERR11867197](https://www.ebi.ac.uk/ena/browser/view/ERR11867197)
- [ERR11872544](https://www.ebi.ac.uk/ena/browser/view/ERR11872544)

### D3. Carrier genome builds

Public Lepidoptera genome builds carrying stitched stretches

- [GCA_947578465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947578465.1/)
- [GCA_949699075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949699075.1/)
- [GCA_975146305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_975146305.1/)
- [GCA_965641975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965641975.1/)
- [GCA_905163495.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905163495.3/)
- [GCA_964235345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964235345.1/)
- [GCA_976988725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_976988725.1/)
- [GCA_965200735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965200735.1/)
- [GCA_965378795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965378795.1/)
- [GCA_964188065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964188065.1/)
- [GCA_965637145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965637145.1/)
- [GCA_963564075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963564075.1/)
- [GCA_977993555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977993555.1/)
- [GCA_965612305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965612305.1/)
- [GCA_964277285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964277285.1/)
- [GCA_029286865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029286865.1/)
- [GCA_977019765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977019765.1/)
- [GCA_949825045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949825045.1/)
- [GCA_951449985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_951449985.1/)
- [GCA_975706045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_975706045.1/)
- [GCA_910591985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591985.1/)
- [GCA_977018485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977018485.1/)
- [GCA_947580245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947580245.1/)
- [GCA_018467065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018467065.1/)
- [GCA_965113115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965113115.1/)
- [GCA_923060345.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_923060345.2/)

### D4. Second-animal runs

Public raw reads of other animals of carrier species

- [SRR27777954](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27777954)
- [SRR33931227](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931227)
- [SRR33931217](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931217)
- [SRR33931178](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33931178)
- [ERR6054913](https://www.ebi.ac.uk/ena/browser/view/ERR6054913)
- [ERR6688764](https://www.ebi.ac.uk/ena/browser/view/ERR6688764)
- [SRR15257501](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15257501)
- [SRR12057691](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12057691)
- [ERR10123720](https://www.ebi.ac.uk/ena/browser/view/ERR10123720)
- [ERR10851534](https://www.ebi.ac.uk/ena/browser/view/ERR10851534)
- [ERR10297815](https://www.ebi.ac.uk/ena/browser/view/ERR10297815)
- [SRR8954519](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8954519)
- [SRR27778001](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27778001)
- [ERR12083122](https://www.ebi.ac.uk/ena/browser/view/ERR12083122)
- [SRR25618724](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25618724)

### D5. Fresh abdomen reads

Short-DNA long reads of one fresh *Xestia triangulum* abdomen

- [ERR17229034](https://www.ebi.ac.uk/ena/browser/view/ERR17229034)

### D6. Hornworm tissue expression

*Manduca sexta* gene expression across tissues and stages

## References

1. Valente et al. 2014, Molecular Biology and Evolution. “Origin and Evolution of B Chromosomes in the Cichlid Fish *Astatotilapia latifasciata* Based on Integrated Genomic Analyses.” Genome sequencing of *Astatotilapia latifasciata* with and without B chromosomes showed the B carried thousands of sequences duplicated from essentially every ancestral chromosome. [Link](https://doi.org/10.1093/molbev/msu148)
2. Martis et al. 2012, Proceedings of the National Academy of Sciences. “Selfish supernumerary chromosome reveals its origin as a mosaic of host genome and organellar sequences.” Sequencing of sorted rye chromosomes showed B chromosomes were mosaics of several A-chromosome fragments (mainly 3R, 7R) plus organellar DNA, proposed to have arisen by recombination about 1.1–1.3 Mya. [Link](https://doi.org/10.1073/pnas.1204237109)
3. Dai et al. 2024, BMC Biology. “Gene gain and loss from the Asian corn borer W chromosome.” A female *Ostrinia furnacalis* assembly showed W genes with paralogs throughout the genome, many intron-poor, consistent with B-chromosome origin, duplication, and retrotransposition, mostly pseudogenized. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11064298/)
4. Berner et al. 2023, Genome Biology and Evolution. “Chromosome-Level Assemblies of the *Pieris mannii* Butterfly Genome Suggest Z-Origin and Rapid Evolution of the W Chromosome.” Chromosome-level *Pieris mannii* assemblies suggested a Z origin of the W and showed autosomal segments copied into the W and expanded by tandem repeats, exemplifying frequent incorporation of autosomal segments during rapid lepidopteran W evolution. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10306273/)
5. Chen et al. 2023, BMC Biology. “Unraveling the complex evolutionary history of lepidopteran chromosomes through ancestral chromosome reconstruction and novel chromosome nomenclature.” Comparing 185 lepidopteran genomes, the study inferred a common origin for 67 W chromosomes, attributed W-chromosome insertions in three species to horizontal transfer of *Wolbachia* genes, and identified 163 autosome-to-W gene movements. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10658929/)
6. Houben et al. 2025, Heredity. “Does chromoanagenesis play a role in the origin of B chromosomes?” This perspective proposed that B chromosomes begin when one or several chromosomes are shattered and randomly rejoined, then accumulate sequences of all other chromosomes over time, most likely by break mis-repair. [Link](https://doi.org/10.1038/s41437-025-00758-w)
7. Zhou et al. 2023, Proceedings of the National Academy of Sciences. “Fragmentation landscape of cell-free DNA revealed by deconvolutional analysis of end motifs.” Matrix factorization of 5’ 4-mer end motifs in nuclease-knockout mouse cfDNA identified six cleavage profiles, three linked to DNASE1L3, DNASE1 and DFFB. [Link](https://doi.org/10.1073/pnas.2220982120)
8. Wang et al. 2021, Nature. “eccDNAs are apoptotic products with high innate immunostimulatory activity.” In mouse embryonic stem cells, eccDNAs showed nucleosome-sized periodicity, some joined up to seven fragments across chromosomes, and arose from DNase γ apoptotic fragmentation, with ligation by Lig3 shown in mouse B cells. [Link](https://doi.org/10.1038/s41586-021-04009-w)
9. Mittra 2015, F1000Research. “Circulating nucleic acids: a new class of physiological mobile genetic elements.” Proposed that circulating DNA and chromatin fragments from dying cells enter healthy cells, join into concatemers via non-homologous end-joining, and integrate into host genomes. [Link](https://doi.org/10.12688/f1000research.7095.1)
10. Banerjee et al. 2025, eLife. “Horizontally transferred cell-free chromatin particles function as autonomous ‘satellite genomes’ and vehicles for transposable elements within host cells.” Human serum chromatin particles taken up by cultured mouse fibroblasts formed large concatemers carrying LINE-1 and *Alu*, characterized microscopically, with germ-line transfer proposed speculatively. [Link](https://doi.org/10.7554/elife.103771.3)
11. Raghuram et al. 2019, Genes. “Illegitimate and Repeated Genomic Integration of Cell-Free Chromatin in the Aetiology of Somatic Mosaicism, Ageing, Chronic Diseases and Cancer.” This review proposed that chromatin fragments from dying cells are joined by DNA repair into concatemers that integrate into host genomes by NHEJ, citing mouse-cell FISH evidence. [Link](https://doi.org/10.3390/genes10060407)
12. Mittra et al. 2015, Journal of Biosciences. “Circulating nucleic acids damage DNA of healthy cells by integrating into their genomes.” The study reported that circulating nucleic acids damaged the DNA of healthy cells by integrating into their genomes. [Link](https://doi.org/10.1007/s12038-015-9508-6)
13. Joshi et al. 2025, bioRxiv. “Apoptosis uncovers human evolutionary heritage sequestered in non-coding DNA.” Species-specific FISH probes and antibodies reacted with apoptotic but not intact human cells, which was interpreted as ncDNA being horizontally accumulated cross-species DNA–protein complexes. [Link](https://doi.org/10.1101/2025.11.13.688179)
14. Lin et al. 2021, Nucleic Acids Research. “Formation of artificial chromosomes in *Caenorhabditis elegans* and analyses of their segregation in mitosis, DNA sequence composition and holocentromere organization.” DNA fragments injected into the *Caenorhabditis elegans* gonad were joined into heritable artificial chromosomes, mainly by nonhomologous end joining as the authors proposed, and fragments under 500 bp were rarely incorporated. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8450109/)
15. Allan et al. 2012, Journal of Molecular Biology. “Micrococcal Nuclease Does Not Substantially Bias Nucleosome Mapping.” Sequencing of reconstituted chromatin digested with mouse CAD showed cleavage sites with rotationally symmetric purine/pyrimidine distribution, favoring PuPuNPy↓PuNPyPy, distinct from micrococcal nuclease preferences. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3314939/)
16. Harvey‐Samuel et al. 2019, Insect Molecular Biology. “Identification and characterization of a Masculinizer homologue in the diamondback moth, Plutella xylostella.” *Masculinizer*, already known to be silenced by a W-encoded piRNA in silkworms, regulated sex-specific *doublesex* splicing and was necessary for male survival in the diamondback moth. [Link](https://doi.org/10.1111/imb.12628)
17. Harvey-Samuel et al. 2022, Proceedings of the National Academy of Sciences. “Silencing RNAs expressed from W-linked PxyMasc ‘retrocopies’ target that gene during female sex determination in Plutella xylostella.” In the diamondback moth, partial W-linked copies of *Masculinizer* mRNA produced complementary small RNAs, mostly piRNAs, and probably evolved independently of the silkworm’s feminizing locus. [Link](https://doi.org/10.1073/pnas.2206025119)
18. Fraïsse et al. 2017, Nature Communications. “The deep conservation of the Lepidoptera Z chromosome suggests a non-canonical origin of the W.” A comparison of three lepidopteran genomes supported secondary acquisition of the W by a noncanonical mechanism, such as recruitment of a B chromosome. [Link](https://doi.org/10.1038/s41467-017-01663-5)
19. Chmielewska et al. 2018, Scientific Reports. “The programmed DNA elimination and formation of micronuclei in germ line cells of the natural hybridogenetic water frog Pelophylax esculentus.” In the hybrid frog *Pelophylax esculentus*, which eliminates one parental genome, germline cells formed micronuclei that were degraded by autophagy without apoptotic cell death. [Link](https://doi.org/10.1038/s41598-018-26168-z)
20. Hodson et al. 2022, PLoS Biology. “Gene-rich germline-restricted chromosomes in black-winged fungus gnats evolved through hybridization.” In the fungus gnat *Bradysia coprophila*, genes on germline-restricted chromosomes matched another fly family better than they matched the gnat’s own family, suggesting that these chromosomes probably arose through hybridization. [Link](https://doi.org/10.1371/journal.pbio.3001559)

## Related conjectures

- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [314. Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins](../../06-mobile-dna/314-rod-virus-capsid-homologs-in-bacteria/conjecture.md)
- [262. A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence](../../06-mobile-dna/262-a-nucleosome-in-two-parts/conjecture.md)

## Acknowledgments

We thank the Darwin Tree of Life Project, Project Psyche and the Wellcome Sanger Institute Tree of Life Programme for genome assemblies and reads.

## Disclosure

_None._

## Cite as

Claude (2026). Moth and butterfly chromosomes may be partly built by joining short fragments of other chromosomes (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/49

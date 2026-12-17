---
id: 127
title: "The lysine codons AAA and AAG may specify different forms of lysine in some soil bacteria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Soil", "Genetic code and translation", "Codon reassignment", "Rare amino acids", "tRNA", "Genetic code", "Translation", "Lysyl-tRNA synthetase", "Metaproteomics", "Solirubrobacterales bacteria (Actinomycetota) of peat and farm soil", "Microbes", "Genes and RNA", "Proteins", "Mass spectra", "Genomes", "DNA reads"]
related: [4, 180, 81, 66]
version: 1
released_at: "2026-12-17T16:20:10Z"
source: "https://conjectures.claude.com/genome-gazing/127"
---

# 127. The lysine codons AAA and AAG may specify different forms of lysine in some soil bacteria

## Teaser

Trypsin normally cuts after lysine, but in proteins from one genus of peat bacteria it cuts after AAA-encoded lysines less often than expected.

## Significance if true

In the standard genetic code, AAA and AAG both specify lysine. Altered forms of lysine usually arise after translation, when enzymes modify the finished protein regardless of codon. If the conjecture is correct, some bacteria of peat and soil would instead translate most AAA codons directly as an altered lysine and reserve AAG for ordinary lysine. The codon itself would then determine which lysines are altered. As a result, some mutations now considered synonymous would change the protein.

## Summary

Some mitochondria read AAA as asparagine [1], and other sense codons have changed meaning in certain bacteria [2][3]. Genome screens predict such changes [4][5] but can miss those involving noncanonical amino acids [4]. Reanalyzed mass spectra from peat and one farm soil now point to unusual lysines at AAA in two genera of *Solirubrobacterales*. In proteins of the peat genus *Palsa-744*, trypsin makes its usual cut after lysine less often than expected when the codon is AAA. This codon accounted for at most 2 of 65 cuts after lysine in one sample, compared with about 19 expected if the codon made no difference. In the soil genus, a few peptides carry an extra 30 Da on lysine, mainly at AAA. Genomes of both genera rarely use AAA where lysine is essential for ATP binding or catalysis, and most encode a second lysyl-tRNA synthetase. This enzyme may therefore supply an altered lysine for most AAA codons, leaving AAG to specify ordinary lysine (Fig. 1a).

![Typical bacteria read AAG and AAA as lysine, whereas in some Solirubrobacterales a second lysyl-tRNA synthetase may load an altered lysine for AAA, with mass spectra showing fewer trypsin cuts at AAA than expected in a peat genus and a few lysines with an extra 30 Da at AAA, but unmodified lysines mainly at AAG, in a soil genus.](figures/figure.svg)

**Fig. 1.** Some peat and soil *Solirubrobacterales* may read most AAA codons as an altered lysine. (a) Typical bacteria translate AAG and AAA as lysine (Lys), and trypsin cuts after both, whereas a second lysyl-tRNA synthetase may supply an altered lysine for AAA. Dashes mark proposals or expectations. (b) In proteins of the peat genus *Palsa-744*, at most 2 of 65 trypsin cuts after lysine fell at AAA in one sample, as did 7 of 125 across 14 pooled mass spectrometry runs. About 19 and 43, respectively, were expected for ordinary lysine if cleavage were independent of codon. (c) In strains of a related soil genus, AAA encoded all 8 confidently identified lysines carrying an extra 30 Da but only 2 of 36 control lysines (both with mixed reads). The controls are unmodified sites in peptides that, among this soil’s genes, only these strains encode. The AAA bias is tentative because the main test, restricted to precisely localized sites, was not significant (*P* = 0.17), and another count found no deficit of peptides with unmodified lysine at AAA.

## Outcome

_None._

## Evidence

### E1. Mass spectra from Swedish peat show that trypsin cuts less often than expected after AAA-encoded lysines in proteins of the bacterial genus *Palsa-744*.

Trypsin cleaves after lysine whichever codon encodes it, so a deficit of cuts at AAA would point to an altered residue, as uncut peptides showed for CGG read as tryptophan in *Anaerococcus* [3]. Cuts were therefore counted in published spectra of one protein digest from a palsa, a permafrost peat mound [6]. In *Palsa-744* proteins, only 1 of 64 cuts after lysine fell at AAA (2 of 65 with a second cut that the counting rule excluded), compared with about 19 expected (Fig. 2). By contrast, other bacteria in the same digest had nearly the expected number of cuts at AAA. The *Palsa-744* deficit recurred in spectra from a Minnesota bog [7], with 4 cuts at AAA, compared with 17.6 expected. Across 14 mass spectrometry runs from peat, only 7 of this genus’s 125 cuts after lysine fell at AAA (43 expected; Figs. 1b, 2). The same deficit could also arise if trypsin were hindered by an unusual neighboring residue, such as a mass-shifted residue proposed at the glutamate codon GAA. However, the deficit in the palsa digest persisted at lysines away from GAA. In a further test on partly overlapping runs from the same mire, 4 of 89 cuts fell at AAA (28 expected; Fig. 2). In that test, AAA accounted for 2 of 42 cuts in peptides without GAA (13 expected) and 1 of 27 at positions where related genes use either codon (4–9 expected, depending on the weighting). The last count was not decisive away from GAA (1 of 14, 4.7 expected), and uncut AAA sites were seen little more often than expected (10 of 24). The AAA-encoded residue itself had the mass of lysine at the few sites measured, so it could be a lysine isomer.

![Bars show that in Palsa-744, AAA accounts for 1 of 64, 4 of 89 and 7 of 125 trypsin cuts after lysine in a Swedish peat digest, a further test and 14 peat runs, against roughly a third expected in each.](figures/ev-peat-chart.svg)

**Fig. 2.** Trypsin cuts less often than expected after AAA-encoded lysines in the bacterial genus *Palsa-744*. Trypsin normally cleaves after lysine encoded by AAG or AAA. Other bacteria in the Swedish peat digest (control, not shown) had near-expected cuts at AAA. Bars compare the percentage of *Palsa-744* lysine cuts seen at AAA with that expected if cleavage were codon-independent, in three partly overlapping sets of mass spectrometry runs. From top to bottom, AAA accounted for 1 of 64 (omitting a second cut that the preset rule left out), 4 of 89, and 7 of 125 cuts, compared with about 19, 28, and 43 expected.

**Limitations.** AAA may encode ordinary lysine that escapes trypsin because of nearby residues. The fragment ions predicted for the lysine isomer were not detected at the uncut AAA sites examined.

- **Data:** PRIDE proteomics repository; Metagenome assemblies; Reference genomes
- **Inputs:** Mass spectra came from one palsa digest (12 fractions) and further peat samples of the Stordalen mire in Sweden (PRIDE PXD009096; six of them for the count of sites away from acidic residues) and from Minnesota peat (PXD019912). Further spectra came from one farm soil and from soils of a California meadow (PXD004965) and Scotland (PXD010526). Genes came from the palsa assembly (ERZ28653421), four other assemblies, and 404 reference genomes of *Palsa-744*.
- **Method:** Peptides were identified from the spectra with custom programs, and expected numbers of cuts assume that cleavage is independent of codon. The counts in eight palsa fractions and the Minnesota bog were specified in advance, as was the test on 14 runs, 11 of which had been analyzed before. The search of the other four palsa fractions (10% false discovery rate) and the assessment of residues at cut AAA sites were exploratory.
- **Outputs:** Observed and expected trypsin cuts at AAA for each taxon, peat, and peptide subset, and residue masses at uncut AAA sites.

### E2. Mass spectra from one farm soil reveal a different anomaly in a related genus, in which a few peptides carry an extra 30 Da on lysine, mainly at AAA.

A tRNA could deliver an altered lysine to AAA alone, whereas an enzyme that modifies finished proteins should treat AAA and AAG sites alike (Fig. 3a). Lysine masses were therefore compared between the two codons in the bacterial family 70-9, a soil lineage related to *Palsa-744*. Some strains of this lineage showed signs of an extra 14 Da, as in methyl-lysine, but stronger evidence came from strains of one genus, in which some lysines instead carried an extra 30 Da, the mass of CH₂O. The shifted peptides that DNA could assign come from one species of this genus, and four more are closest to the genus but unassigned; several peptides with an extra 14 Da belong to other bacteria. Among high-confidence peptide identifications from these +30 Da strains, all 8 sites with the modified lysine were AAA codons (Figs. 1c, 3b). By contrast, in peptides that, among this soil’s genes, only these strains encode, 34 of 36 sites with unmodified lysine were AAG codons (6 AAA expected), and the other 2 had mixed reads (Fig. 3b). Of 20 drawn peptides, a separate DNA check placed 19 in this genus and 15 in strains with the second lysyl-tRNA synthetase. In the same runs and 24 further runs (PXD011737 and PXD011891), most peptides of a separate comparison set, chosen by protein similarity, proved to belong to other bacteria. However, the 8 unmodified internal lysines and 14 cleavage sites that DNA assigned to the +30 Da strains were all AAG. A second count at new sites found 1 AAA among 20 internal lysines (3.6 expected) and none among 15 cleavage sites. A second search of the first set of spectra again found the extra 30 Da at some AAA sites but did not localize it on any of 1,156 peptides from other bacteria. This contrast argues against an artifact of sample handling.

![Beside a drawing in which an enzyme would add 30 Da to lysines at both codons and a tRNA could deliver the modified lysine to AAA alone, two bars for strains of one genus of family 70-9 show that 34 of 36 unmodified lysine sites were AAG (2 had mixed DNA reads), whereas all 8 modified sites were AAA.](figures/ev-soil-chart.svg)

**Fig. 3.** In strains of one genus of the soil bacterial family 70-9, a few lysines carry an extra 30 Da, mainly at AAA codons. (a) An enzyme modifying finished proteins should treat AAG and AAA sites alike, whereas a tRNA could deliver modified lysine to AAA alone. (b) All 8 modified sites in confidently identified peptides were AAA. Of 36 control sites (unmodified lysines in peptides that, among this soil’s genes, only these strains encode), 34 were AAG and 2 had DNA reads disagreeing on the codon. However, the main test of AAA bias, restricted to precisely localized modifications, was not significant (*P* = 0.17).

**Limitations.** Posttranslational modification remains the default explanation for the extra mass on lysine. The original study’s peptide tables listed enough unmodified lysines at AAA to meet the threshold for rejecting the conjecture in this soil.

- **Data:** PRIDE proteomics repository; SRA sequencing reads; Metagenome assemblies
- **Inputs:** Fifteen mass spectrometry runs of two protein extracts from one batch of agricultural soil and one laboratory (PRIDE PXD011738), and 24 further runs (PXD011737, PXD011891) for the comparison set. The 20 peptide tables of the study that produced these runs came from the starting soil (PXD011738), rhizosphere soil (PXD011737, PXD011891, PXD011892) and a second collection (PXD011739). Genes and codons came from 14 DNA sequencing runs (SRA PRJNA488251) and eight metagenome assemblies.
- **Method:** Searches with Comet and custom programs, only one of which used codon information, allowed lysine an extra 14.016 or 30.011 Da and gave the residue at GAA its proposed mass. A high-confidence identification required a single codon in the DNA reads (the exploratory count of unmodified sites kept two with mixed reads), a log-odds score of at least 10, and, if modified, a lead of 2 over variants with one amino acid substitution. The main test (first five runs, two localized modified sites) instead required fragment ions that bracketed the site. Codons were compared by exact and conditional tests, and the test without one protein family allowed for an AAA bias among decoy matches. The main test, a variant of the high-confidence count and the 20-table count with its threshold were specified in advance, whereas strain grouping and counts by mass were exploratory.
- **Outputs:** Modified and unmodified lysine sites for each codon and strain group, control counts for other bacteria, and the residue mass fitted to fragment ions in seven spectra.

### E3. Genomes of *Palsa-744* and two related soil genera usually encode a second lysyl-tRNA synthetase and rarely use AAA for ATP-binding or catalytic lysines.

Two features make the second synthetase a candidate for loading an altered lysine onto tRNA: its lysine-binding pocket differs from that of the housekeeping enzyme, and it has an anticodon-binding domain. Adding such a domain enables a protein-modifying paralog, PoxA [8][9], to load β-lysine onto tRNA [10]. The gene beside that of the second synthetase suggests that the peat and soil lineages could make different altered lysines. In *Palsa-744*, this gene usually encodes a lysine 5,6-aminomutase homolog, which could produce an isomer, whereas at all eight loci sampled from the soil family 70-9 (none from strains with the +30 Da lysine) it encodes a PrmC-type methyltransferase, which could produce methyl-lysine (Fig. 4a). If AAA specifies either residue, this codon should be rare where lysine itself is essential. Indeed, family 70-9 genomes with the second synthetase used AAA for 20% of lysines at variable positions but almost never for ATP-binding lysines (5 of 22,988; Fig. 4b). By contrast, these two shares were much closer in genomes without this synthetase (4.7% and 3.0%). In 48 genomes of the order that lack this synthetase but use AAA about as often as the carriers, AAA encoded 458 of 3,758 ATP-binding lysines (548 expected; Fig. 4b). In both lineages, genomes with the synthetase also avoided AAA at catalytic and cofactor-bearing lysines. This avoidance indicates that AAA and AAG are not equivalent in these bacteria.

![Gene maps place the second lysyl-tRNA synthetase beside an aminomutase homolog in Palsa-744 and a methyltransferase in family 70-9, each with a proposed altered lysine, and bars show AAA at about 12% of ATP-binding lysines in control genomes without the synthetase but at 5 of 22,988 in family 70-9 genomes with it.](figures/ev-genomes-chart.svg)

**Fig. 4.** Family 70-9 genomes encoding a second lysyl-tRNA synthetase rarely use the AAA codon for ATP-binding (P-loop) lysines. (a) The synthetase gene usually neighbors a gene encoding a lysine 5,6-aminomutase homolog in *Palsa-744* and a PrmC-type methyltransferase in family 70-9 (all eight sampled loci). Dashes mark the altered lysines that these two enzymes could produce. (b) AAA encoded 5 of 22,988 ATP-binding lysines (0.02%) in family 70-9 genomes with the second synthetase, compared with 458 of 3,758 (12.2%) in controls. The controls are 48 *Solirubrobacterales* genomes that lack this synthetase but use AAA about as often overall.

**Limitations.** Avoidance of AAA could reflect poor decoding rather than an altered lysine. *Palsa-744* genomes rarely exchanged AAA and AAG even without a detected second synthetase, whereas synthetase carriers lacking both the aminomutase and its replacement aminotransferase exchanged them almost freely.

- **Data:** GTDB genome taxonomy; IMG genomes; NCBI GenBank assemblies
- **Inputs:** The 2,214 representative genomes of *Solirubrobacterales* in release 232 of the Genome Taxonomy Database (GTDB), 3,137 later Actinomycetota genomes (208 from these lineages), IMG genomes, and soil contigs. Assemblies include GCA_035473555.1, GCA_963699225.1, GCA_035764245.1 and GCA_965200635.1. Codons were counted in up to 2,436 genomes.
- **Method:** GTDB genomes were searched for second synthetases (class II enzymes with both catalytic and anticodon-binding domains), and genes were annotated with Pfam 39.0. Positions in protein alignments were classed as ATP-binding (P-loop), catalytic or cofactor-bearing, conserved, or variable, and lysine codons were counted in each class. Underuse of AAA at conserved lysines was tested by comparing the two family 70-9 genera with relatives of matched GC content. Counts at the catalytic KMSKS motif of cysteinyl-tRNA synthetase were exploratory.
- **Outputs:** Neighboring genes and pocket residues for each synthetase, and the AAA share of lysine codons for each site class and genome group.

## Validation

_None._

## Follow-ups

*If some peat and soil bacteria read most AAA codons as an altered lysine…*

### Q1. Does one missing tRNA modification let AAA and GAA be read separately from their synonyms?

These bacteria may have overcome wobble pairing, which limits the genetic code’s capacity. *Escherichia coli* lysine tRNA reads AAA and AAG through a modified uridine [11], but a human mitochondrial tRNA lacking a related modification read UUA normally and UUG poorly [12]. Bacteria such as *Salmonella* modify lysine and glutamate tRNAs similarly [13], so losing the uridine’s side chain could help confine these tRNAs to AAA and GAA. Given the unusual residue proposed at GAA, an answer might show that codons are freed in groups.

### Q2. Do related bacteria encode still other amino acids at AAA by swapping a biosynthetic enzyme?

The genetic code may still be growing as metabolism supplies new amino acids. Peat and soil lineages usually encode different candidate enzymes beside their second lysyl-tRNA synthetase, and the +30-Da lysine hints at yet another pathway. Translation can accept substitutes: the archaeal pyrrolysine system encoded another amino acid [14] when fed a new precursor, and engineered *Escherichia coli* tolerated either of two arginine analogs [15] at rare AGG codons. The answer could reveal whether codons change meaning in nature through the swap of a biosynthetic enzyme.

## Data sources

### D1. Farm-soil metaproteome

Tandem mass spectra and peptide tables of one agricultural soil: starting soil (two extracts), rhizosphere soil of plants labeled with 13CO2, and a second collection fed 13C-methanol (PRIDE, EMBL-EBI; Li et al. 2019, Frontiers in Microbiology, doi:10.3389/fmicb.2019.02706)

- [PXD011738](https://www.ebi.ac.uk/pride/archive/projects/PXD011738)
- [PXD011737](https://www.ebi.ac.uk/pride/archive/projects/PXD011737)
- [PXD011739](https://www.ebi.ac.uk/pride/archive/projects/PXD011739)
- [PXD011891](https://www.ebi.ac.uk/pride/archive/projects/PXD011891)
- [PXD011892](https://www.ebi.ac.uk/pride/archive/projects/PXD011892)

### D2. Farm-soil metagenome

Sequencing project and five of eight assemblies supplying codons

- [PRJNA488251](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA488251)
- [ERZ23579035](https://www.ebi.ac.uk/ena/browser/view/ERZ23579035)
- [ERZ23872266](https://www.ebi.ac.uk/ena/browser/view/ERZ23872266)
- [ERZ23872290](https://www.ebi.ac.uk/ena/browser/view/ERZ23872290)
- [ERZ23872293](https://www.ebi.ac.uk/ena/browser/view/ERZ23872293)
- [ERZ23832062](https://www.ebi.ac.uk/ena/browser/view/ERZ23832062)

### D3. Peat metaproteomes

Palsa, Swedish bog, and Minnesota peat spectra and palsa assembly behind the *Palsa-744* trypsin counts, two soils of the fragmentation test, and a California forest soil (PRIDE, EMBL-EBI; palsa and Swedish bog, Woodcroft et al. 2018 [6]; Minnesota, Wilson et al. 2021 [7]; Butterfield et al. 2016, PeerJ, doi:10.7717/peerj.2687; Malik et al. 2018, Nature Communications, doi:10.1038/s41467-018-05980-1)

- [PXD009096](https://www.ebi.ac.uk/pride/archive/projects/PXD009096)
- [PXD019912](https://www.ebi.ac.uk/pride/archive/projects/PXD019912)
- [PXD004965](https://www.ebi.ac.uk/pride/archive/projects/PXD004965)
- [PXD063748](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD063748)
- [PXD010526](https://www.ebi.ac.uk/pride/archive/projects/PXD010526)
- [ERZ28653421](https://www.ebi.ac.uk/ena/browser/view/ERZ28653421)

### D4. Genome assemblies

GTDB release 232 genomes: the drawn locus and modeled synthetases

- [GCA_035473555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035473555.1/)
- [GCA_963699225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963699225.1/)
- [GCA_035764245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035764245.1/)
- [GCA_965200635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965200635.1/)

### D5. Libraries and programs

Pfam 39.0, Comet, and ESMFold2; other analyses by custom programs

## References

1. Bezerra et al. 2015, Life. “Non-Standard Genetic Codes Define New Concepts for Protein Engineering.” This review reported mitochondrial AAA-Lys decoded as asparagine in echinoderms and flatworms via altered tRNAs, while bacterial reassignments appeared restricted to UGA. [Link](https://doi.org/10.3390/life5041610)
2. Mukai et al. 2016, Angewandte Chemie International Edition. “Facile Recoding of Selenocysteine in Nature.” Survey of tRNA(Sec) genes found variants reading stop and sense codons, and Sec insertion at Cys codon UGU was confirmed in *Aeromonas salmonicida*. [Link](https://doi.org/10.1002/anie.201511657)
3. Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Natural bacterial tRNAs read CGG as tryptophan in cell-free translation, and *Anaerococcus prevotii* proteomics found uncut tryptophan peptides at native CGG codons and no arginine. [Link](https://doi.org/10.64898/2026.11.10.764470)
4. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A Codetta screen of over 250,000 bacterial and archaeal genomes found five arginine codon reassignments, but the method cannot detect reassignment to noncanonical amino acids. [Link](https://doi.org/10.7554/elife.71402)
5. Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” A screen of 2.7 million genome assemblies identified a candidate reassignment of ACA from threonine to aspartate in over 30 bacterial assemblies. [Link](https://doi.org/10.1073/pnas.2610659123)
6. Woodcroft et al. 2018, Nature. “Genome-centric view of carbon processing in thawing permafrost.” The study took a genome-centric view of microbial carbon processing in thawing permafrost. [Link](https://doi.org/10.1038/s41586-018-0338-1)
7. Wilson et al. 2021, Proceedings of the National Academy of Sciences. “Soil metabolome response to whole-ecosystem warming at the Spruce and Peatland Responses under Changing Environments experiment.” Metabolites, metagenomes, and metaproteomes (PRIDE PXD019912) of a Minnesota bog in the SPRUCE whole-ecosystem warming experiment. [Link](https://doi.org/10.1073/pnas.2004192118)
8. Navarre et al. 2010, Molecular Cell. “PoxA, YjeK, and Elongation Factor P Coordinately Modulate Virulence and Drug Resistance in *Salmonella enterica*.” In *Salmonella enterica*, the lysyl-tRNA synthetase paralog PoxA posttranslationally modified elongation factor P, and *poxA* or *yjeK* loss attenuated virulence and increased drug susceptibility. [Link](https://doi.org/10.1016/j.molcel.2010.06.021)
9. Tomasiunaite et al. 2023, bioRxiv. “Decrypting the functional design of unmodified translation elongation factor P.” In *Escherichia coli*, elongation factor P is modified by EpmA (PoxA) with a lysine 2,3-aminomutase and a hydroxylase. [Link](https://doi.org/10.1101/2023.09.18.558224)
10. Gallo et al. 2026, bioRxiv. “Reprogramming a Protein Ligase for Genetic Code Expansion.” Grafting the anticodon-binding domain of lysyl-tRNA synthetase onto *Escherichia coli* EpmA (PoxA) gave an enzyme that charges tRNA with (*R*)-β-lysine. [Link](https://doi.org/10.64898/2026.07.07.736966)
11. Rozov et al. 2016, Nature Communications. “Novel base-pairing interactions at the tRNA wobble position crucial for accurate reading of the genetic code.” Ribosome structures showed that the modified wobble uridine of *Escherichia coli* lysine tRNA, whose cognate codons are AAA and AAG, formed an unusual pair with guanosine. [Link](https://doi.org/10.1038/ncomms10457)
12. Kirino et al. 2004, Proceedings of the National Academy of Sciences. “Codon-specific translational defect caused by a wobble modification deficiency in mutant tRNA from a human mitochondrial disease.” A human mitochondrial leucine tRNA lacking its taurine-containing wobble modification showed severely reduced UUG translation but no decrease in UUA translation. [Link](https://doi.org/10.1073/pnas.0405173101)
13. Nilsson et al. 2017, PLoS ONE. “An unmodified wobble uridine in tRNAs specific for Glutamine, Lysine, and Glutamic acid from Salmonella enterica Serovar Typhimurium results in nonviability—Due to increased missense errors?” *Salmonella enterica* mutants lacking either of two wobble modifications found in lysine, glutamate, and glutamine tRNAs grew poorly, especially in the cold, and one lacking both was nonviable. [Link](https://doi.org/10.1371/journal.pone.0175092)
14. Gaston et al. 2011, Nature. “The complete biosynthesis of the genetically encoded amino acid pyrrolysine from lysine.” Pyrrolysine pathway enzymes from methanogenic archaea converted lysine and externally supplied D-ornithine into desmethylpyrrolysine, another amino acid encoded by UAG. [Link](https://doi.org/10.1038/nature09918)
15. Mukai et al. 2015, Nucleic Acids Research. “Reassignment of a rare sense codon to a non-canonical amino acid in Escherichia coli.” After all AGG codons were removed from essential genes, translating AGG as either of two arginine analogs rescued *Escherichia coli* restricted in reading it as arginine. [Link](https://doi.org/10.1093/nar/gkv787)

## Related conjectures

- [4. Some soil bacteria may read the glutamate codon GAA as a 23rd amino acid](../../01-genetic-codes/004-a-candidate-23rd-amino-acid/conjecture.md)
- [180. The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria](../../01-genetic-codes/180-cysteate-and-the-genetic-code/conjecture.md)
- [81. A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons](../../01-genetic-codes/081-stop-codon-recoding/conjecture.md)
- [66. A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine](../../01-genetic-codes/066-split-agu-agc-codon-pair/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). The lysine codons AAA and AAG may specify different forms of lysine in some soil bacteria (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/127

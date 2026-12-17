---
id: 89
title: "Normally synonymous codons UGU and UGC may encode cysteine and tryptophan, respectively, in pygmy woodlouse mitochondria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Invertebrates", "Code and translation", "Organelles and symbiosis", "Genetic code and translation", "Evolutionary genomics", "Mitochondrial translation", "genetic code", "codon reassignment", "tRNA anticodon", "Pygmy woodlice (Trichoniscidae) and other isopods", "Animals", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [66, 199, 30, 121]
version: 1
released_at: "2026-12-17T16:19:45Z"
source: "https://conjectures.claude.com/genome-gazing/89"
---

# 89. Normally synonymous codons UGU and UGC may encode cysteine and tryptophan, respectively, in pygmy woodlouse mitochondria

## Teaser

One tRNA normally reads both codons as cysteine, but in 12 species its anticodon has changed, and UGC aligns mainly with conserved tryptophans.

## Significance if true

Codons differing only in a final U or C are synonymous in every natural genetic code published by 2021. In pygmy woodlouse mitochondria, however, UGU aligns mainly with conserved cysteines and UGC with conserved tryptophans. If the conjecture is correct, pygmy woodlice would be the first animals known to assign such a pair to two different amino acids. Splitting such pairs could give genetic codes up to eight more assignable codons than assumed.

## Summary

Wobble pairing normally lets one tRNA, with G at the first anticodon position, read both cysteine codons, UGU and UGC [1]. Such pairing is thought to prevent U- and C-ending codons from acquiring separate meanings [2]. In *Escherichia coli*, however, an engineered tRNA with the anticodon ACA weakly read UGU without detectably reading UGC [3]. Mitochondrial gene alignments from 12 species of pygmy woodlice (Trichoniscidae) now place these two codons at different conserved positions in an animal lineage. UGC occurs 85 times at conserved tryptophan positions and only once at a conserved cysteine, whereas UGU remains mainly at cysteines. Raw DNA reads from three species confirm the three or four UGC codons examined in each, and RNA reads from 10 species suggest that transcripts retain UGC. In all 12 species, the anticodon of the cysteine tRNA (tRNA-Cys) has also changed from the usual GCA to ACA, matching that of the engineered tRNA. Together, these findings suggest that pygmy woodlouse mitochondria may read UGC as tryptophan while retaining UGU for cysteine (Fig. 1a).

![In other isopods one cysteine tRNA with anticodon GCA reads both UGU and UGC, whereas in pygmy woodlice the anticodon is ACA and an unknown tRNA may read UGC as tryptophan, above bar charts showing pygmy woodlouse UGC mainly at conserved tryptophans and the ACA anticodon in all 12 species but in none of 25 other isopod lineages.](figures/figure.svg)

**Fig. 1.** Pygmy woodlouse mitochondria may read UGU as cysteine (Cys) but UGC as tryptophan (Trp). (a) The cysteine tRNA (tRNA-Cys) usually reads both codons through its first anticodon base, the wobble G, which A replaces in pygmy woodlice. In these species, UGU occurs mainly at conserved Cys and UGC mainly at conserved Trp. Solid lines mark observations and dashed lines mark proposed decoding. (b) Bars show the share of codons at conserved tryptophans versus cysteines (positions where at least 80% of reference animals agree), excluding other positions. Control UGC counts are 28 versus 13,856 in other animals (3,707 mitochondria with the usual tRNA-Cys) and 1 versus 8 in four other isopods. In 12 pygmy woodlouse species, counts are 2 versus 68 for UGU and 85 versus 1 for UGC. (c) Among 25 other isopod lineages, the tRNA-Cys anticodon GCA was found in 22 and ACA in none, whereas all 12 pygmy woodlouse species have ACA. This anticodon change could be coincidental to the UGC shift.

## Outcome

_None._

## Evidence

### E1. Mitochondrial gene alignments from 12 pygmy woodlouse species place UGC mainly at conserved tryptophan positions, whereas UGU remains mainly at conserved cysteine positions.

Each codon’s meaning in pygmy woodlice (Trichoniscidae) was inferred from the amino acid that other animals conserve where the codon occurs. As expected for a cysteine codon, 68 of 131 pygmy woodlouse UGU codons fell at conserved cysteines and only 2 at tryptophans (Fig. 1b). By contrast, 85 of 109 UGC codons fell at conserved tryptophans, spanning 42 positions in eight genes, and only 1 fell at a cysteine (Figs. 1b, 2). The share of UGC codons at tryptophan (78%) resembled those of the tryptophan codons UGA (78%) and UGG (82%). Three further counts with different alignments also placed UGC at tryptophan rather than cysteine, which argues against an alignment artifact. In four outgroup isopods, UGC instead fell at cysteine eight times and at tryptophan once (Figs. 1b, 2). Likewise, in 3,707 animal mitochondria with the usual cysteine tRNA, UGC fell at cysteine 13,856 times and at tryptophan 28 times (Fig. 1b). A census of 651,874 species-level groups of mitochondrial sequences did not find a split pair of U- and C-ending codons in any other animal. Together, the results suggest that UGC is read as tryptophan in these pygmy woodlice.

![Four outgroup isopods have a GCA cysteine anticodon and UGC mostly at conserved cysteine, whereas 12 pygmy woodlouse species have ACA, with UGC almost always at tryptophan but UGU still at cysteine.](figures/ev-codons-chart.svg)

**Fig. 2.** Pygmy woodlouse mitochondria appear to split the cysteine codons between two amino acids. Generic cloverleaves show the cysteine tRNA’s wobble base (first anticodon position), which is G in outgroup isopods (the control, top) but A in pygmy woodlice (bottom). Bars show the percentages of codons aligned with conserved cysteine (Cys) versus conserved tryptophan (Trp), where conserved means shared by 80% of reference animals. In outgroup isopods, UGC favors cysteine (8 of 9 codons). In pygmy woodlice, UGC instead favors tryptophan (85 of 86), whereas UGU favors cysteine (68 of 70).

**Limitations.** Without protein data, alignments cannot rule out that UGC is read as both tryptophan and cysteine. The pattern arose once, so species are not independent replicates, and the results for five species rest on only a few tryptophan positions.

- **Data:** NCBI assemblies; SRA sequencing runs; RefSeq arthropod genomes
- **Inputs:** Assemblies and Logan contigs of public runs from 12 Trichoniscidae species in seven genera (including GCA_034700045.1, SRR22764587, ERR14151077, ERR14886531, and ERR15232676), plus *Protonethes* in one further count. The outgroups *Mesoniscus graniger*, *Porcellio scaber* (JAQIXM010000208.1), *Armadillidium nasatum* (SEYY01012601.1), and *Asellus aquaticus* (OZ125854.1). Alternative references from 406 nonisopod animals and 150 RefSeq arthropods. For the census, 8.3 million mitochondrial sequences.
- **Method:** Contigs were aligned to mitochondrial protein families with a custom program (BLOSUM62). In the main 12-species count, positions counted as conserved if over half of at least five animal references were ungapped and at least 80% of those agreed. Further counts used 13 species (162 UGC codons at tryptophan, 0 at cysteine), nonisopod references (94 and 0 codons), or arthropod references with mostly different runs (100 and 0 codons). Census groups with at least 200 aligned codons were ranked by Fisher’s test, a low-count reassignment screen, and within-run pooling.
- **Outputs:** For each species, counts of UGU, UGC, UGA, and UGG at conserved tryptophan, conserved cysteine, and other positions.

### E2. Raw long DNA reads from three pygmy woodlouse species confirm UGC at conserved tryptophan positions, which argues against assembly error.

An assembly error, a nuclear copy of mitochondrial DNA, or a contaminant could place UGC at conserved tryptophan positions in assembled sequences without any change in the genetic code. In those cases, reads from the true mitochondrial genome would show a usual tryptophan codon at the same positions. Codons were therefore counted directly in raw PacBio HiFi reads from three pygmy woodlouse species. UGC was present in all 795 reads across four conserved tryptophan positions in *Titanethes albus* and in all 158 reads across three positions in *Cyphonethes herzegowinensis*. In *Alpioniscus heroldi*, 834 of 837 reads had UGC across three positions, and the exceptions came from a second match to the flanking sequence. An independent bulk-sample barcode, 97% identical to that of the pygmy woodlouse *Haplophthalmus danicus*, also had UGC at a conserved tryptophan position in *cox1*. This agreement across reads and species indicates that the UGC codons examined belong to the mitochondrial genome.

**Limitations.** The long reads directly confirm only a minority of the UGC codons that the assemblies place at tryptophans. The counts cover just 3 of the 12 species, each at three or four conserved tryptophan positions.

- **Data:** PacBio HiFi runs; Bulk-sample barcode run
- **Inputs:** PacBio HiFi runs of *Titanethes albus* (ERR14151077), *Cyphonethes herzegowinensis* (ERR15232676), and *Alpioniscus heroldi* (ERR14886531), and one bulk-sample barcode run (SRR15593701).
- **Method:** Conserved tryptophan positions with UGC in the assembly were located in raw reads by their flanking sequence. The codon at each position was tallied, and sequence variants were counted if they were seen at least twice.
- **Outputs:** For each species, the number of reads with UGC and the total number of reads counted.

### E3. Mitochondrial tRNA genes show that the shift of UGC to tryptophan positions is accompanied by a change in the cysteine tRNA’s anticodon from GCA to ACA.

In mitochondrial assemblies, the cysteine tRNA (tRNA-Cys) had the anticodon ACA in all 12 pygmy woodlouse species, whereas four outgroup isopods had the usual GCA (Fig. 2). In a wider set of 25 other isopod lineages, GCA was found at this locus in 22 and ACA in none (Fig. 1c). Long DNA reads from three pygmy woodlouse species agreed with the assemblies: 566 reads had ACA and none had GCA. As predicted, all ten tested relatives of the pygmy woodlouse *Haplophthalmus danicus* combined the ACA anticodon with UGC at tryptophan positions. The change puts A in place of the wobble G that lets tRNA-Cys read both UGU and UGC (Fig. 1a). In *Escherichia coli*, engineered tRNAs with a wobble A mostly preferred U-ending codons, and one tRNA with ACA read UGU with 3.6% efficiency without detectably reading UGC (below 0.2%) [3]. Conversion of the wobble A to inosine would make pygmy woodlouse tRNA-Cys read the tryptophan codon UGA, but UGA did not occur at any conserved cysteine, which argues against this modification. One hypothesis is that the altered tRNA-Cys outcompetes a tryptophan-charged tRNA at UGU but is outcompeted at UGC.

**Limitations.** The tRNA that reads UGC is unknown, and the anticodon change, a single evolutionary event, could be coincidental. The mite *Histiostoma feroniarum* also has the ACA anticodon [4] yet uses UGC at two or three conserved cysteines and at no tryptophans.

- **Data:** SRA sequencing runs; Outgroup isopod mitochondria (D3); PacBio HiFi runs
- **Inputs:** Contigs from public sequencing runs of 12 Trichoniscidae species and sequences of four outgroup isopods. A wider set of 13 Trichoniscidae species and 25 other isopod lineages, 14 of them *Armadillidium* or *Porcellio*. PacBio HiFi reads (ERR14151077, ERR15232676, and ERR14886531). The RefSeq mitochondrial genome of the mite *Histiostoma feroniarum* (NC_038207.1).
- **Method:** The tRNA genes were identified with custom hairpin-scanning and homology-search programs, and the location of tRNA-Cys was compared with the usual gene order (*nad2*, tRNA-Cys, tRNA-Tyr, *cox1*). Anticodons were tallied in raw reads, and variants were counted if seen at least twice. The prediction for ten relatives of *Haplophthalmus danicus* was specified in advance.
- **Outputs:** The tRNA-Cys anticodon of each species or lineage, and the number of long reads supporting each anticodon.

### E4. RNA reads from pygmy woodlice retain both the UGC codons and the ACA anticodon, which argues against mRNA editing or a second tRNA allele as the explanation.

Editing of UGC to UGA or UGG in mRNA would restore tryptophan without changing the genetic code. However, RNA-seq reads from the pygmy woodlice *Titanethes albus* and *Alpioniscus heroldi* retained UGC at all ten *cox1* positions examined, with other codons in less than 1% of reads. Across about 130 sites in 10 pygmy woodlouse species, other codons likewise stayed below 2% of reads in 204 of 206 pileups (sets of reads covering one site). A second anticodon allele could also affect decoding, because woodlice maintain two-allele (heteroplasmic) sites that let one locus encode two tRNAs [5][6]. One such site occurs in an individual of the pygmy woodlouse *Trichoniscus pusillus* [5]. Yet cysteine tRNA transcripts retained the anticodon ACA in five species, at 1,900-fold to 25,000-fold coverage. In a separate analysis, a second wobble base appeared in only 33 of 10,716 cysteine tRNA reads (six species) and in none of 809 tryptophan tRNA reads (five species). Thus, neither mRNA editing nor a second tRNA allele appears to explain UGC at tryptophan positions.

**Limitations.** Reads from mRNA and precursor tRNA cannot exclude editing or modification of a mature anticodon, which could change how UGC is read. The control for detecting a second tRNA allele succeeded in only one species.

- **Data:** Woodlouse RNA-seq runs; BioProject PRJNA916870
- **Inputs:** For *cox1*, RNA runs of *Titanethes albus* (four runs from two projects) and *Alpioniscus heroldi*. For cysteine tRNA transcripts, runs of *Trichoniscus pusillus* and *Hyloniscus riparius* (PRJNA916870), *Hyloniscus beckeri*, *Alpioniscus balthasari*, and *Alpioniscus iapodicus*. For the separate analysis of UGC sites and wobble bases, RNA reads from 10 pygmy woodlouse species.
- **Method:** RNA reads were aligned to mitochondrial UGC positions and to the cysteine and tryptophan tRNA loci. The share of reads that differed from the reference codon was calculated for each pileup. In the 10-species analysis, a pileup counted as unedited if this share was below 2%. Nucleotides at the wobble position (base 34) were tallied in the tRNA transcripts. The control for detecting a second allele had a preset threshold, whereas inferring sensitivity from other heteroplasmic tRNA genes was exploratory.
- **Outputs:** For each pileup, the share of reads with a codon other than UGC. For each species, the anticodon nucleotides in cysteine and tryptophan tRNA transcripts.

## Validation

_None._

## Follow-ups

*If pygmy woodlouse mitochondria read UGU as cysteine but UGC as tryptophan…*

### Q1. Is UGU misread as tryptophan when pygmy woodlice run short of cysteine?

A genetic code that rests on competing tRNAs may be sensitive to diet. The pygmy woodlouse tryptophan tRNA might read UGC through an unmodified wobble uridine, which in some *Neurospora crassa* mitochondrial tRNAs appears to read whole four-codon families [7]. Tryptophan tRNA could then compete with cysteine-charged tRNA for UGU, much as rival tRNAs give one codon two meanings [8] in the yeast *Ascoidea asiatica*. Excess errors during cysteine shortage could reveal a cost that normally keeps U- and C-ending codons synonymous.

### Q2. Did cysteinyl-tRNA synthetase already ignore the wobble base before the code changed?

Nuclear genes may determine which changes to a mitochondrial code are possible. Nucleus-encoded synthetases, which in bilaterians accommodate structurally fragile mitochondrial tRNAs [9], often check anticodons before charging tRNAs, yet the pygmy woodlouse enzyme presumably tolerates the switch from GCA to ACA. This tolerance may have come first: nuclear code changes in yeasts may have involved synthetases that ignore anticodons [10]. Equal tolerance in woodlice that retain GCA could show that the enzyme enabled the new code rather than adapted to it.

## Data sources

### D1. Pygmy woodlouse runs

Public DNA and RNA sequencing runs of Trichoniscidae species used for codons, anticodons, and reads

- [SRR22764587](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764587)
- [ERR14151077](https://www.ebi.ac.uk/ena/browser/view/ERR14151077)
- [ERR14835526](https://www.ebi.ac.uk/ena/browser/view/ERR14835526)
- [ERR14886531](https://www.ebi.ac.uk/ena/browser/view/ERR14886531)
- [ERR15232676](https://www.ebi.ac.uk/ena/browser/view/ERR15232676)
- [ERR14835877](https://www.ebi.ac.uk/ena/browser/view/ERR14835877)
- [ERR14835527](https://www.ebi.ac.uk/ena/browser/view/ERR14835527)
- [ERR15350389](https://www.ebi.ac.uk/ena/browser/view/ERR15350389)
- [ERR15350390](https://www.ebi.ac.uk/ena/browser/view/ERR15350390)
- [ERR14835528](https://www.ebi.ac.uk/ena/browser/view/ERR14835528)
- [SRR27386477](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386477)
- [ERR14835524](https://www.ebi.ac.uk/ena/browser/view/ERR14835524)
- [SRR27386467](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386467)
- [SRR22938947](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22938947)
- [SRR22938943](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22938943)
- [SRR27386475](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386475)

### D2. Haplophthalmus danicus assembly

Genome assembly and mitochondrial contig of *Haplophthalmus danicus*

- [GCA_034700045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034700045.1/)
- [JAQGCT010000009.1](https://www.ncbi.nlm.nih.gov/nuccore/JAQGCT010000009.1)

### D3. Outgroup isopod mitochondria

Mitochondrial sequences of *Porcellio scaber*, *Armadillidium nasatum*, and *Asellus aquaticus*

- [JAQIXM010000208.1](https://www.ncbi.nlm.nih.gov/nuccore/JAQIXM010000208.1)
- [SEYY01012601.1](https://www.ncbi.nlm.nih.gov/nuccore/SEYY01012601.1)
- [OZ125854.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ125854.1)

### D4. Independent barcode run

Independent bulk-sample barcode reads, 97% identical to *Haplophthalmus danicus*

- [SRR15593701](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15593701)

### D5. Woodlouse RNA-seq project

RNA sequencing project of *Trichoniscus pusillus* and *Hyloniscus riparius*

- [PRJNA916870](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA916870)

## References

1. Crick 1966, Journal of Molecular Biology. “Codon—anticodon pairing: The wobble hypothesis.” This work proposed the wobble hypothesis for codon–anticodon pairing, as its title states. [Link](https://doi.org/10.1016/s0022-2836%2866%2980022-0)
2. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found arginine codon reassignments and noted that pairing rules prevent separate meanings for U- and C-ending codons, never observed in known codes. [Link](https://doi.org/10.7554/elife.71402)
3. Schmitt et al. 2024, Frontiers in Genetics. “Codon decoding by orthogonal tRNAs interrogates the in vivo preferences of unmodified adenosine in the wobble position.” Orthogonal *M. jannaschii* A34 tRNAs in *E. coli* mostly preferred U-ending codons (ACA read UGU 3.6%, UGC undetected), yet several read C-ending codons substantially. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11066159/)
4. Xue et al. 2018, BMC Genomics. “The mitochondrial genomes of sarcoptiform mites: are any transfer RNA genes really lost?” Sequencing the *Histiostoma feroniarum* mitogenome identified a tRNA-Cys with anticodon ACA instead of GCA, while Cys codon usage remained similar to other sarcoptiform mites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6006854/)
5. Doublet et al. 2008, PLoS ONE. “A Thirty Million Year-Old Inherited Heteroplasmy.” A G/A heteroplasmy in an Ala/Val tRNA anticodon occurred across 16 oniscid species, including one *Trichoniscus pusillus* individual; *Armadillidium vulgare* used the standard invertebrate mitochondrial code. [Link](https://doi.org/10.1371/journal.pone.0002938)
6. Chandler et al. 2015, G3: Genes, Genomes, Genetics. “Multiple Conserved Heteroplasmic Sites in tRNA Genes in the Mitochondrial Genomes of Terrestrial Isopods (Oniscidea).” Complete mitochondrial genomes of *Trachelipus rathkei* and *Cylisticus convexus* revealed three shared heteroplasmic tRNA anticodon sites (Ala/Val, Leu1/Leu2, Arg/Gly), creating dual tRNA genes, two of them newly described. [Link](https://doi.org/10.1534/g3.115.018283)
7. Heckman et al. 1980, Proceedings of the National Academy of Sciences. “Novel features in the genetic code and codon reading patterns in Neurospora crassa mitochondria based on sequences of six mitochondrial tRNAs.” In *Neurospora crassa* mitochondria, tRNAs with an unmodified wobble uridine were inferred to read four-codon families, whereas a modified uridine appeared to restrict the tryptophan tRNA to two codons. [Link](https://doi.org/10.1073/pnas.77.6.3159)
8. Mühlhausen et al. 2018, Current Biology. “Endogenous Stochastic Decoding of the CUG Codon by Competing Ser- and Leu-tRNAs in Ascoidea asiatica.” In the yeast *Ascoidea asiatica*, two tRNAs read CUG as serine or leucine about equally often, and the codon’s rarity and placement indicated that this ambiguity was harmful. [Link](https://doi.org/10.1016/j.cub.2018.04.085)
9. Kuhle et al. 2020, Nature Communications. “Relaxed sequence constraints favor mutational freedom in idiosyncratic metazoan mitochondrial tRNAs.” In bilaterian animals, nucleus-encoded synthetases recognized mitochondrial tRNAs by their structure, which relaxed the constraints on tRNA sequence. [Link](https://doi.org/10.1038/s41467-020-14725-y)
10. Mühlhausen et al. 2016, Genome Research. “A novel nuclear genetic code alteration in yeasts and the evolution of codon reassignment in eukaryotes.” The yeast *Pachysolen tannophilus* read nuclear CUG codons as alanine and carried an anticodon-mutated alanine tRNA, and reassignment was proposed to involve tRNAs whose synthetases ignore the anticodon. [Link](https://doi.org/10.1101/gr.200931.115)

## Related conjectures

- [66. A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine](../../01-genetic-codes/066-split-agu-agc-codon-pair/conjecture.md)
- [199. Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate](../../01-genetic-codes/199-a-possible-codon-reassignment-in-archaea/conjecture.md)
- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)
- [121. The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine](../../01-genetic-codes/121-a-possible-two-base-codon-in-wasps/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Normally synonymous codons UGU and UGC may encode cysteine and tryptophan, respectively, in pygmy woodlouse mitochondria (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/89

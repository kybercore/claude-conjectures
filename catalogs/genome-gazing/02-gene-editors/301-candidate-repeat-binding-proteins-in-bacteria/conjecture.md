---
id: 301
title: "Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "DNA/RNA binding", "Protein structure", "DNA-binding and RNA-binding proteins", "DNA-binding proteins", "Tandem repeats", "Microbial genomics", "Protein-DNA recognition", "DUF6261", "Tandem repeat arrays", "Residue-base co-variation", "Bacteroidota (Porphyromonas, Parabacteroides) and other bacteria", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases", "DNA reads"]
related: [178, 21, 228, 133]
version: 1
released_at: "2026-12-17T16:22:01Z"
source: "https://conjectures.claude.com/genome-gazing/301"
---

# 301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes

## Teaser

Three-quarters of the DUF6261 gene lineages tested have a repeat array just upstream, and bases in the repeat covary weakly with residues in the protein.

## Significance if true

Bacterial genomes can contain noncoding arrays in which a short DNA sequence is repeated in tandem. Many such arrays lack a known binding partner, but others, including plasmid centromeres, are bound by a protein encoded beside them. If the conjecture is correct, the small helical proteins of DUF6261 (a family of unknown function) and their relatives would likewise bind the arrays next to their genes. Some repeats dismissed as products of replication slippage would thus be protein-binding sites.

## Summary

Some prokaryotic tandem arrays [1] keep a constant repeat length (20–23, 40–43 or 52 nt) despite varying in sequence [2], prompting speculation that a protein polymerizes along them [2][3]. Other arrays are bound by a protein encoded beside them, such as the plasmid protein ParR [4][5] or the toxin StaN, whose relatives’ genes are also enriched beside tandem repeats [6]. Genome surveys now show that DUF6261 (domain of unknown function 6261) proteins are also commonly encoded beside arrays. Of 489 gene lineages, 75% have an array just upstream, compared with 3% of control flanking regions. Arrays are likewise enriched beside the genes of related proteins, which have one or two helical units. Among these relatives, 20–22-bp repeats are less often palindromic beside two-unit genes than beside one-unit genes. Moreover, bases in the arrays beside DUF6261 genes covary weakly with six residues of the protein. Together, these associations suggest that DUF6261 proteins and their relatives may bind the double-stranded DNA of the arrays beside their genes (Fig. 1a).

![Plasmid ParR proteins sit on the DNA repeats beside their gene, and dashed DUF6261 proteins sit likewise on the repeats beside theirs, above bars showing repeats beside 75% of DUF6261 gene lineages against 3% of controls and 68% of paralog pairs assigned to their own repeats by candidate residues against 59% by control residues.](figures/figure.svg)

**Fig. 1.** Bacterial DUF6261 (domain of unknown function 6261) proteins and their relatives may bind tandem DNA repeats beside their genes. (a) The plasmid protein ParR binds repeats (gold) beside its gene (solid outlines), whereas the proposed binding by DUF6261 proteins (dashed outlines) is untested. Copy numbers are illustrative. (b) Repeats, mostly 41–42 bp each, lie within 600 bp upstream of 75% of 489 DUF6261 gene lineages (groups with at least 70% protein identity), compared with 3% of 415 control genes from elsewhere on the same contigs. (c) Six residues (one mid-protein) of DUF6261 proteins covary weakly with bases in the repeats. Circles and triangles denote alternative residues or bases. Bars show how often 1,828 pairs of distantly related paralogs were assigned to their own repeats. Assignment was correct for 68% of protein pairs using the six candidate residues (one mid-protein) and 59% using matched control residues from elsewhere in the protein, compared with 50% expected by chance.

## Outcome

_None._

## Evidence

### E1. Genome surveys show that tandem repeat arrays are enriched beside the genes of DUF6261 and four other protein families.

Of 489 DUF6261 gene lineages set aside for testing, 75% had a tandem array just upstream, compared with 3% of control flanking regions (4–8% in other counts that matched controls for the length of upstream noncoding DNA; Figs. 1b, 2). Separate counts gave 31–72% of genes, depending on how strictly arrays were called, compared with less than 3% of control genes. These noncoding, non-CRISPR arrays mostly had repeats of 41 or 42 bp, matching the repeat length reported upstream of one family member, *hagB* of *Porphyromonas gingivalis* [7]. Arrays of 20–22- or 40–44-bp repeats were likewise enriched beside genes from four of five other families, including relatives of DUF6261 and one apparently unrelated family. In these four families, 10–24% of genes adjoined such an array, compared with 0.5–1.4% of control genes of the same size. This proximity makes DUF6261 proteins and their relatives candidates for binding the arrays. Among the relatives, the symmetry of 20–22-bp repeats also differed between genes that encode one helical unit and those that encode two. By a lenient definition, these repeats were often palindromic both beside one-unit genes (52% of arrays) and away from either kind of gene (38%, or 35% and 21% in the genomes that carry one-unit and two-unit genes, respectively). Beside two-unit genes, however, they were palindromic in only 6% of arrays. This contrast between one-unit and two-unit genes recurred in a second survey and held within two families (nonpalindromic in 94% of 330 arrays beside two-unit genes and 56% of 622 beside one-unit genes). In these two families, the contrast fits the speculation that one-unit proteins bind palindromes as homodimers, whereas two-unit proteins bind nonpalindromic repeats as monomers.

![Under a map of the region searched upstream of a DUF6261 gene and its control region, bars show tandem repeat arrays beside 75% of DUF6261 gene lineages against 3% of control regions, and beside 10–24% of genes in four other families against 0.5–1.4% of same-size control genes.](figures/ev-neighbours-chart.svg)

**Fig. 2.** Tandem repeat arrays are enriched beside genes of DUF6261 (domain of unknown function 6261) and four other families. The map, with illustrative sizes and repeat number, shows a DUF6261 gene, its array, and a control region upstream of another gene. The upper bars show arrays within 600 bp upstream of 75% of DUF6261 gene lineages (groups with at least 70% protein identity) and in 3% of control regions. The lower bars show arrays beside 10–24% of genes in the other families and 0.5–1.4% of control genes of the same size, with lighter segments spanning these ranges.

**Limitations.** Proximity does not show binding, because the arrays could simply be inherited with the genes. Published studies link one family member to the cell surface and adhesion; only missing signal peptides suggest these proteins are cytoplasmic.

- **Data:** Pfam DUF6261 family (D1)
- **Inputs:** The surveys of DUF6261 (Pfam PF19775) used 656 held-out gene lineages, of which 489 were scored, and 40,892 noncoding Bacteroidota arrays of 40–44-bp repeats. Several of the other families match Pfam 39.0 entries, including DUF15557, DUF15140, and DUF13862, the last of which is not detectably related to DUF6261. The first palindrome survey covered 111,654 genomes, and the second covered 87,195 other genomes plus metagenome contigs.
- **Method:** The 600 bp upstream of each DUF6261 gene was searched for arrays (two adjacent 40–43-bp units at least 60% identical), as was the region upstream of another gene more than 2 kb away on the same contig (415 controls). Each lineage (two-unit proteins at least 70% identical) was represented by one gene with 600 bp assembled on each side. All were under 70% identical to the proteins used to find the pattern, and 64% of the 233 under 50% identical had an array. Other families were compared with control genes of the same size, per gene (800-bp window) or per genus (1-kb window). Under the lenient definition, a 20–22-bp repeat was a palindrome if its self-complementarity exceeded that of shuffled repeats (*P* ≤ 0.05). The stricter definition used the consensus sequence alone. One-unit proteins longer than 175 residues were excluded, and frequencies in the first survey were averaged over groups of genes with at least 50% identity (267 one-unit and 428 two-unit groups). The held-out test and the second survey were specified in advance, whereas the two-family comparison was exploratory.
- **Outputs:** Each gene, lineage or genus was scored for an adjacent array, and each array was scored for repeat length, repeat symmetry and a nearby DUF6261 or related gene.

### E2. Sequence comparisons further show that residues of DUF6261 proteins and some relatives covary weakly with bases in the adjacent array.

To find residues that might recognize DNA, DUF6261 proteins were searched for positions that change together with bases in the adjacent array. This search identified six candidate residues: three near the N terminus, one mid-protein, and two about three-quarters along. The leading N-terminal candidate was recovered in genomes set aside for testing, where it ranked first for covariation among 242 aligned positions. Because such covariation can arise through shared descent alone, the candidates were compared with matched control residues from elsewhere in the protein. Between sister lineages, substitutions at the candidate residues were concordant with base changes in the array in 59% of cases, compared with 51% at the control residues (Fig. 3a). Each set of residues was also used to assign pairs of distantly related paralogs to their respective arrays. The candidates gave the correct assignment for 68% of 1,828 pairs, compared with 59% for the control residues (Fig. 1c). Similarly, in eight related families that showed covariation, paralogs were assigned correctly 911 times and incorrectly 265 times (Fig. 3b). Together, these results provide only weak evidence that individual residues recognize individual bases. In further analyses of DUF6261, however, one residue in each of the two helical units followed one base of a palindrome within the repeat (the second unit’s residue less strongly), first in 1,466 proteins and then in 791 others; a separate count of 461 agreed.

![Under small drawings of proteins and their adjacent arrays, bars show that between sister lineages 59% of substitutions at candidate DUF6261 residues and 51% at control residues are concordant with base changes, and that paralogs in eight related families are assigned to arrays correctly 911 times and incorrectly 265 times.](figures/ev-residues-chart.svg)

**Fig. 3.** Residues of DUF6261 proteins and some relatives covary weakly with bases in adjacent repeat arrays. Circles and triangles mark variants at illustrative positions. (a) Between sister lineages, 59% of substitutions at candidate DNA-recognizing residues were concordant with base changes (in the direction a trained rule predicts, with 50% expected by chance), compared with 51% at matched control residues from elsewhere in the protein. (b) In eight related families that showed covariation, residues were used to assign paralogs to arrays, giving 911 assignments to the paralog’s own array (correct) and 265 to another paralog’s array (incorrect). However, four blind tests (three underpowered) did not confirm covariation in related families.

**Limitations.** Covariation between residues and bases could reflect shared descent rather than DNA recognition. Blind tests in related families did not confirm covariation, and several predictions failed in DUF6261 and relatives.

- **Data:** GTDB r232 genomes (D2)
- **Inputs:** The DUF6261 tests covered 242 aligned positions, 585 held-out genomes and 1,828 pairs of distantly related paralogs. The related families, all of which have arrays of 21-bp repeats, came from GTDB r232 genomes and comprised the three in which covariation was discovered and 11 others. Further analyses used 1,466 DUF6261 proteins with adjacent 41- or 42-bp arrays from GTDB r232 genomes and 791 others, under 60% identical to them, from public genome and metagenome assemblies.
- **Method:** Covariation was scored with custom programs, and some DUF6261 analyses excluded the test clades from training. Joint changes in residues and bases were counted in pairs of sister lineages. For assignment, both arrays of a pair were scored against each of its two paralogs. Candidate residues were chosen in an exploratory analysis, whereas the blind tests (four families) and the further predictions were specified in advance. In the further analyses, positions, bases and strand were fixed on the first set.
- **Outputs:** Each paralog pair received an array assignment, and each pair of sister lineages was scored for concordance between substitutions and base changes.

### E3. Reads from gut virus fractions show that the allele at one *Parabacteroides goldsteinii* DUF6261 locus predicts which of two distant arrays has a coverage peak.

Virus fractions (filtrates) of animal gut samples were examined for peaks in read coverage, which mark chromosomal DNA that persists outside cells, possibly with protein bound. Peaks were scored at two arrays, X and Y, that lie far from any DUF6261 gene and are shared by nearly all *P. goldsteinii* strains. The strains vary, however, at one DUF6261 locus, whose alleles *a* and *b* differ in the adjacent array and at six residues in the protein’s N-terminal arm. X more closely resembles the array of allele *a*, whereas Y more closely resembles that of allele *b*. Accordingly, 27 of 30 sequencing runs with allele *a* had a peak at X, and none had a peak at Y. Conversely, 14 of 16 runs with allele *b* had a peak at Y, and only one had a peak at X (Fig. 4). Metagenome assemblies showed the same pattern. In the sequencing runs, the peak at X accompanied allele *a* in more than one strain lineage, which argues against an effect of strain background. Moreover, 19 runs of unfiltered stool from other animals contained allele *a* but lacked this peak, arguing against extra replication of X in most cells as its cause. Together, these results fit the proposal that each form of the protein selectively binds arrays resembling the one beside its gene.

![A grid of bars, with drawn alleles as rows and the distant arrays that resemble them as columns, shows that 27 of 30 virus-fraction runs with DUF6261 allele a have a coverage peak at array X and none at Y, that 14 of 16 with allele b have a peak at Y and one at X, and that none of 19 unfiltered stool runs (13 called as allele a) has a peak at X.](figures/ev-versions-chart.svg)

**Fig. 4.** In gut virus fractions (filtrates), the allele at one *Parabacteroides goldsteinii* DUF6261 locus predicts which distant tandem array has a read coverage peak, marking DNA persisting outside cells. Array X (left) had peaks in 27 of 30 allele *a* runs, and array Y (right) in 14 of 16 allele *b* runs. X is marginally more like the array adjacent to *a*, whereas Y is more like that adjacent to *b*. The unfiltered stool control (bottom), which tests for extra replication of X within cells, lacked the peak, although a few other unfiltered runs had peaks.

**Limitations.** Coverage peaks could reflect DNA carried in particles or replicated in rare cells rather than protein binding. The protein’s arm residues alone did not predict peaks at distant arrays in a separate analysis.

- **Data:** GTDB r232 genomes (D2); NCBI isolate genomes (D3); SRA gut runs (D4)
- **Inputs:** Reads came from 232 animal virus fractions (13 studies), of which 46 (nine studies) contained a single allele, and from 23 runs of unfiltered (whole) stool in one mouse study (PRJEB73455). Further inputs were assemblies of public SRA runs and 111 *P. goldsteinii* genomes, comprising 40 isolates and 71 bins that were at least 90% complete.
- **Method:** X and Y are at least 8 kb from the nearest DUF6261 gene, and resemblance between arrays was measured by correlating nucleotide profiles. Reads were mapped by exact k-mer matches, and a run was assigned an allele when at least five reads covered the arm and 85% of them agreed. A peak was called when read depth averaged over both flanks of an array (0.15–1.5 kb away) was at least 8 and at least four times that of the background and of DNA 13–16 kb away. In assemblies, an association with an allele required *P* < 0.01 and at least a threefold excess of peaks with the matching allele. The thresholds for peaks and associations were specified in advance. Strain lineages (genomes within a 31-mer distance of 0.002) were detected by their distinguishing k-mers. A search for recombinants between the arm and the adjacent array covered 2,881 gene copies from five *Parabacteroides* loci and 34 further copies from *P. goldsteinii*.
- **Outputs:** Each run was scored for its allele and for a coverage peak at each array, and each pair of arrays received a nucleotide profile correlation.

## Validation

_None._

## Follow-ups

*If DUF6261 proteins and their relatives bind the tandem DNA repeats beside their genes…*

### Q1. Do variant repeats within an array let DUF6261 proteins evolve to recognize new DNA sequences?

How a protein and its binding site evolve together is puzzling, because changing either alone can break the pair. A tandem array could ease this constraint, with old repeats keeping a DUF6261 protein bound while new variants spread. Similarly, diverging copies of a signal gene let new signal–receptor pairs evolve [8] in *Bacillus*, and changing repeats may drive a centromere protein’s evolution [9] in *Drosophila*. Tracing how *Parabacteroides goldsteinii* alleles came to differ in both protein and array might show whether the repeats change first.

### Q2. Do DUF6261 alleles influence which chromosome segments a bacterium passes to other cells?

A bacterium that protects only some of the DNA it releases could bias which genes spread. In *Parabacteroides goldsteinii*, a strain’s allele at one DUF6261 locus predicts which of two distant arrays has its flanking DNA overrepresented in gut filtrates. Bound protein might shield this DNA or steer it into vesicles, which in *Pseudomonas aeruginosa* preferentially enclose certain chromosomal regions [10]. If related bacteria take up the DNA, finding excess recombination near these arrays could show that alleles guide gene exchange, much as mouse PRDM9 variants activate different recombination hotspots [11].

## Data sources

### D1. Pfam DUF6261 family

Profile defining DUF6261 helical rod proteins, including *Porphyromonas gingivalis* HagB

- [PF19775](https://www.ebi.ac.uk/interpro/entry/pfam/PF19775/)

### D2. GTDB r232 genomes

Bacterial genomes for related-family paralog tests and *Parabacteroides* allele searches

### D3. NCBI isolate genomes

*Parabacteroides goldsteinii* isolates and genome bins carrying the two DUF6261 alleles

### D4. SRA gut runs

Raw reads of animal gut virus fractions and mouse stool used for allele counts

- [PRJEB73455](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB73455)
- [PRJNA812410](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA812410)

### D5. SRA run assemblies

Assemblies of public gut sequencing runs used for a separate allele count

## References

1. Subirana & Messeguer 2019, BMC Evolutionary Biology. “Satellites in the prokaryote world.” A survey of 261 prokaryotic genomes found satellites unevenly distributed, abundant in *Methanosarcina*, with transposed noncoding long-repeat satellite families only in *Leptospira interrogans* and *Methanocella conradii*. [Link](https://doi.org/10.1186/s12862-019-1504-2)
2. Subirana & Messeguer 2020, Journal of Bacteriology. “Unique Features of Tandem Repeats in Bacteria.” Surveyed tandem repeats across 12,233 bacterial genomes and found noncoding satellites in 85 genomes sharing a constant repeat size despite variable sequence, suggesting selective constraint. [Link](https://doi.org/10.1128/jb.00229-20)
3. Subirana & Messeguer 2021, International Journal of Molecular Sciences. “Tandem Repeats in *Bacillus*: Unique Features and Taxonomic Distribution.” Across 176 *Bacillus* genomes, most tandem repeats had constant 20–21- or 52-nt units of variable sequence, attributed speculatively to a protein that polymerizes along the DNA or small-RNA transcription. [Link](https://doi.org/10.3390/ijms22105373)
4. Møller-Jensen et al. 2007, The EMBO Journal. “Structural analysis of the ParR/parC plasmid partition complex.” Structural, genetic, and biochemical work showed ParR dimers forming an outward-facing helical scaffold around which centromere-like *parC* DNA was wrapped in the plasmid partition complex. [Link](https://doi.org/10.1038/sj.emboj.7601864)
5. Schumacher et al. 2007, Nature. “Segrosome structure revealed by a complex of ParR with centromere DNA.” Structural study of plasmid pSK41 ParR bound to its centromere of 20-bp tandem repeats showed dimer-of-dimers forming a super-helical array wrapping DNA into a solenoid segrosome. [Link](https://doi.org/10.1038/nature06392)
6. Boyle et al. 2026, bioRxiv. “Genomic DNA repeats act as an antitoxin for a widespread Schlafen immune effector.” The Schlafen toxin StaN bound *staI* repeat DNA cooperatively through its winged helix-turn-helix; tandem direct repeats were 7.9-fold enriched within 200 nt of relatives’ genes that encode a single HTH. [Link](https://doi.org/10.64898/2026.11.13.766530)
7. Progulske-Fox et al. 1995, Oral Microbiology and Immunology. “The cloning, expression and sequence analysis of a second *Porphyromonas gingivalis* gene that codes for a protein involved in hemagglutination.” Cloned and sequenced *Porphyromonas gingivalis* *hagB*, a 350-residue protein whose antiserum inhibited hemagglutination, indicating a second hemagglutination-related gene distinct from *hagA*. [Link](https://pubmed.ncbi.nlm.nih.gov/8596675/)
8. Even-Tov et al. 2016, PLoS Biology. “Transient Duplication-Dependent Divergence and Horizontal Transfer Underlie the Evolutionary Dynamics of Bacterial Cell–Cell Signaling.” In *Bacillus* Rap–Phr signaling, duplication and divergence of the signal gene *phr* created the promiscuous intermediate needed for signal and receptor to evolve a new specificity. [Link](https://doi.org/10.1371/journal.pbio.2000330)
9. Malik and Henikoff 2001, Genetics. “Adaptive Evolution of Cid, a Centromere-Specific Histone in Drosophila.” In *Drosophila*, the centromeric histone Cid showed signs of adaptive evolution, proposed to be a response to changing satellite repeats at centromeres. [Link](https://doi.org/10.1093/genetics/157.3.1293)
10. Bitto et al. 2017, Scientific Reports. “Bacterial membrane vesicles transport their DNA cargo into host cells.” DNA inside the outer membrane vesicles of *Pseudomonas aeruginosa* was consistently enriched for specific regions of the bacterial chromosome. [Link](https://doi.org/10.1038/s41598-017-07288-4)
11. Billings et al. 2013, Genome Biology. “DNA binding specificities of the long zinc-finger recombination protein PRDM9.” Variants of the mouse protein PRDM9 activated different meiotic recombination hotspots, and their allele-specific binding to hotspot DNA in vitro paralleled their activity in vivo. [Link](https://doi.org/10.1186/gb-2013-14-4-r35)

## Related conjectures

- [178. Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences](../../02-gene-editors/178-palindromes-in-coding-dna/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [228. A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats](../../02-gene-editors/228-a-predicted-nuclease-beside-dna-repeats/conjecture.md)
- [133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats](../../02-gene-editors/133-tal-like-repeats-in-plankton-mobile-genes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/301

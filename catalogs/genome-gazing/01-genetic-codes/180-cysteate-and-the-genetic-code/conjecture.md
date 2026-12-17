---
id: 180
title: "The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Enzymes and metabolism", "Soil", "Genetic code and translation", "Rare amino acids", "Codon reassignment", "Genetic code evolution", "Environmental microbiology", "genetic code", "noncanonical amino acids", "peatland bacteria", "RAAP-2 bacteria of peat and mine drainage", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Mass spectra", "Genomes", "Protein databases"]
related: [4, 127, 132, 81]
version: 1
released_at: "2026-12-17T16:20:46Z"
source: "https://conjectures.claude.com/genome-gazing/180"
---

# 180. The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria

## Teaser

These bacteria were predicted to read ACA as aspartate, but mass spectra from one bog show the mass of cysteate at one ACA-encoded position.

## Significance if true

Selenocysteine and pyrrolysine are the only known natural additions to the standard set of genetically encoded amino acids, and neither is common. If the conjecture is correct, some peat bacteria would add another, the negatively charged amino acid cysteate, by reassigning a codon that normally specifies threonine. Unlike the known additions, cysteate would be common in the proteins of these bacteria, especially in regions outside the cell. Changing the meaning of a single codon could therefore alter the chemistry of a cell’s surface.

## Summary

Genome analyses have predicted that a clade of the bacterial family RAAP-2 reads the threonine codon ACA as aspartate [1][2], and such predictions can be tested by experiment [3]. The prediction of [2] came from Codetta, which chooses only among the 20 standard amino acids, so a noncanonical residue would appear as a similarly used standard amino acid [4]. Public mass spectra from one bog inhabited by this clade now show that the residue at one ACA-encoded position in a repeat protein has the mass of cysteate, 150.994 Da, rather than that of threonine or aspartate. Sequence alignments also point to an anionic residue, because related bacteria often have aspartate at conserved positions where the clade has ACA. Yet ACA, unlike the aspartate codons, is enriched in extracellular protein regions. In addition, most of the clade’s 30 genomes carry candidate genes for making cysteate and loading it onto tRNA. These bacteria may thus translate ACA as cysteate, which would then occur in about a third of their proteins (Fig. 1a).

![The codon ACA gives threonine in most bacteria but may give negatively charged cysteate in a clade of RAAP-2 peat bacteria, especially outside the cell, above bar charts showing that one ACA-encoded residue has the mass of cysteate rather than threonine and that ACA, unlike the aspartate codons, is enriched in extracellular protein regions.](figures/figure.svg)

**Fig. 1.** Some peat bacteria of the family RAAP-2 may translate the threonine codon ACA as the noncanonical amino acid cysteate. (a) Most bacteria read ACA as threonine, whereas one RAAP-2 clade may insert cysteate, which would add negative charge to perhaps a third of proteins, especially outside the cell. Solid outlines mark observations, dashed outlines mark proposals, and residue positions are illustrative. (b) In mass spectra of a bog peptide, the residue at one ACA-encoded position has the mass of cysteate (150.994 Da) rather than that of threonine (101.048 Da), although oxidized cysteine would also match. (c) Bars give enrichment, the ratio of a codon’s frequency in extracellular regions to that in cytosolic regions (1 = no enrichment), in 438 single-pass membrane proteins of the clade. The ratio is 7.69 for ACA, compared with 0.57 for GAT and 0.76 for GAC. GAT and GAC serve as controls because they encode aspartate, the previously predicted reading of ACA.

## Outcome

_None._

## Evidence

### E1. Mass spectra from one bog show that the residue at one ACA-encoded position in a repeat protein has the mass of cysteate.

Public metaproteome spectra from a Minnesota bog were searched for peptides with cysteate at ACA-encoded positions. One peptide, from a family of repeat proteins inferred to belong to the RAAP-2 clade, contained a residue of the expected mass, 150.994 Da (Fig. 1b). In DNA from other peat cores of the same bog, the codon at this position was indeed ACA. The measured mass fits neither threonine, the standard reading of ACA, nor aspartate, the previously predicted reading. Three other residues (phosphonoalanine and two chlorine-containing forms of aspartate) have nearly the same mass but, unlike cysteate, do not explain why fragments of the peptide lost SO₃ and CO. The peptide gave a clear match in one mass spectrometry run and weaker matches in samples from two other plots of the bog. Two further peptides, each spanning three ACA positions, fit cysteate by total mass, although one of them scored below the best match obtained with a deliberately incorrect mass. Matches with threonine or aspartate at ACA positions also occurred, but these were misidentified peptides or were too weak to localize the residue. Together, the spectra support the presence of a residue with the mass of cysteate in this family of repeat proteins.

**Limitations.** The residue could be artifactually oxidized cysteine, which has the same mass. Decoy sequences outscored or tied the main match in three of its four spectra, although decoys also outscored about half of known peptides.

- **Data:** PRIDE proteomics repository; Peat metaproteome spectra; Bog DNA sequencing reads
- **Inputs:** Public metaproteome spectra from the SPRUCE bog in Minnesota (PXD019912), and bog DNA reads covering the matched ACA position and a cysteine codon of a peat Acidobacteriota bacterium. Separate searches used seven runs from shallower SPRUCE samples and peat proteomes from Stordalen Mire (PXD009096).
- **Method:** Spectra were searched against protein sequences in which ACA was translated as cysteate (150.994 Da, or threonine plus 49.946 Da), and the codon at the matched position was read from bog DNA. The ordinary cysteine of the Acidobacteriota bacterium provided an internal reference for mass and fragmentation.
- **Outputs:** The residue mass at each matched ACA position, compared with the masses of cysteate, threonine, and aspartate.

### E2. Genomes from one clade of RAAP-2 bacteria also suggest that ACA encodes an anionic residue and show that the codon is enriched in extracellular protein regions.

To infer which side chains are favored at ACA positions, proteins encoded by six genomes of the clade were aligned with homologs from related bacteria. Of 1,078 conserved positions at which the clade had ACA, 340 aligned with aspartate and 238 with threonine, but only 8 with cysteine (Fig. 2a). These counts weigh against cysteine as the usual reading of ACA, an alternative that the spectra left open. The preference for aspartate instead supports an anionic residue, yet ACA was not distributed like the aspartate codons, GAT and GAC. In 438 single-pass membrane proteins, these two codons were less frequent in extracellular than in cytosolic regions (ratios of 0.57 and 0.76, respectively; Fig. 2b). ACA, by contrast, was enriched 7.69-fold in the extracellular regions (Figs. 1c, 2b). Pooled sequences of the membrane kinase PknB, for example, had 700 ACA positions outside the cell and 17 inside. Most of the inner part is the conserved kinase domain, but ACA was still about 11-fold denser outside than in the cytosolic linker, whereas other threonine codons were only about twofold denser outside than inside. Despite this bias, about one in three ACA positions lay in a cytosolic protein. Overall, 26–44% of the proteins encoded by each of the clade’s 30 genomes had an ACA position, so cysteate would extend well beyond the repeat proteins seen in the spectra.

![Where the RAAP-2 clade has ACA, relatives have anionic aspartate at 340 conserved positions, threonine at 238 and cysteine at 8, and ACA is 7.69 times as frequent in extracellular as in cytosolic regions of 438 membrane proteins, whereas the aspartate codons GAT and GAC favor the cytosolic side.](figures/ev-codons-chart.svg)

**Fig. 2.** In one clade of RAAP-2 bacteria, the threonine codon ACA may encode an anionic residue and is enriched in extracellular protein regions. (a) Of 1,078 conserved positions with ACA in six genomes of the clade, related bacteria have aspartate at 340, threonine at 238, and cysteine, an alternative reading of ACA, at 8. Other residues are omitted. (b) Bars show codon frequency in extracellular regions divided by that in cytosolic regions of 438 single-pass membrane proteins. This ratio is 7.69 for ACA, compared with 0.57 for GAT and 0.76 for GAC, the aspartate codons that serve as controls.

**Limitations.** Genome comparisons do not identify the amino acid inserted at ACA, which could be ordinary aspartate. Exported proteins depleted in methionine and cysteine still use ACA, arguing against a sulfur-containing residue such as cysteate.

- **Data:** Bacterial genome assemblies; Protein sequence alignments
- **Inputs:** The clade’s 30 genomes, from bacteria of soil, peat, caves, and mines, and protein alignments with their relatives. PknB sequences supplied 717 ACA positions, and 26 of the genomes supplied CcmC sequences.
- **Method:** A custom program aligned proteins of the clade with those of relatives, and the relatives’ residue was recorded at each conserved position where a clade gene had ACA. ACA positions were also assigned to the extracellular or cytosolic side of the membrane and were counted at active-site cysteines and at the functional aspartates of CcmC.
- **Outputs:** The residue in relatives at each conserved ACA position, the number of ACA positions on each side of the membrane, and the share of each genome’s proteins that have an ACA position.

### E3. Genome comparisons within the family RAAP-2 identify candidate genes for making cysteate and loading it onto tRNA.

The 30 genomes of the clade proposed to read ACA as cysteate were compared with those of the other 520 RAAP-2 species to find genes that set the clade apart. Six genes were present in at least 22 of the clade’s genomes but had no close homolog in any of the other 520 species. One of the six, found in 26 genomes, encodes a protein that shares sequence motifs with cysteate synthase and may convert phosphoserine and sulfite to cysteate. To enter proteins, this cysteate would then have to be loaded onto the tRNA that decodes ACA. Three more of the six genes encode an adenylation domain, a carrier protein, and a condensation domain, which together might perform this step without an aminoacyl-tRNA synthetase. These four genes could thus form a route that supplies cysteate for translation.

**Limitations.** Gene content alone does not exclude that the ACA-decoding tRNA carries ordinary aspartate [2]. Three of the four candidates also occur beside exporter genes on two contigs that come from other lineages and lack this tRNA.

- **Data:** GTDB; GenBank nucleotide records
- **Inputs:** The clade’s 30 genomes, and genomes representing the other 520 RAAP-2 species in the Genome Taxonomy Database (GTDB, release R232). The candidate operon (synthase, adenylation domain, and carrier protein) lies at CAVYPR010000001.1:977853-980901.
- **Method:** The 3,097 genes of one genome from the clade were searched against both sets of genomes. A gene was retained if it had a close homolog (at least 50% identity) in 22 or more of the 30 genomes and in none of the other 520. The candidate synthase was identified from the sequence motifs of cysteate synthase.
- **Outputs:** The presence or absence of close homologs of each gene, and the six genes that were retained.

## Validation

_None._

## Follow-ups

*If some peat bacteria translate the threonine codon ACA as cysteate…*

### Q1. Does a modified anticodon or a stricter ribosome stop the cysteate tRNA from also reading ACG?

The more finely cells distinguish codons, the more amino acids a genetic code can hold. Wobble pairing would normally let a tRNA for ACA also read ACG, putting cysteate where threonine belongs. To separate a similar pair, AUA (isoleucine) and AUG (methionine), bacteria and archaea generally modify an anticodon base [5], but *Mycoplasma mobile* appears to rely on its ribosome [6]. An answer could show how one A-ending sense codon gains its own amino acid, which never happens in the standard code.

### Q2. Does cysteate’s charge replace attached sugars in keeping flexible surface proteins extended?

A new amino acid could let genes specify directly what other cells add after translation. Glycosylation may keep flexible protein segments extended; bacteria can attach sugars to threonine [7], and *Mycobacterium tuberculosis* adds mannose to some exported proteins [8]. Charge might serve instead, because disordered proteins in vitro can expand with net charge at low salt [9], and cysteate, unlike aspartate, would stay fully charged in acidic, mineral-poor bogs. Finding cysteate where relatives have sugar-bearing threonines could explain ACA’s enrichment in extracellular protein regions.

## Data sources

### D1. Bog metaproteome spectra

Public mass spectra of one bog, where the cysteate mass was found at ACA

- [PXD019912](https://www.ebi.ac.uk/pride/archive/projects/PXD019912)

### D2. Stordalen peat metaproteome

Stordalen Mire peat proteomes, searched with no candidate at ACA

- [PXD009096](https://www.ebi.ac.uk/pride/archive/projects/PXD009096)

### D3. RAAP-2 reference genomes

Genomes of family RAAP-2 in GTDB release R232, used for gene-content comparison

### D4. Candidate-gene contig

Contig of a genome in the GTDB placeholder genus CAVYPR01, carrying the candidate operon (synthase, A domain, and carrier) and, about 390 kb away, the C domain gene

- [CAVYPR010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/CAVYPR010000001.1)

## References

1. Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” A fast k-mer method inferred genetic codes across thousands of bacterial and archaeal assemblies, identifying candidate variants including the first archaeal sense codon reassignment. Preprint: https://doi.org/10.64898/2026.04.02.715157 [Link](https://doi.org/10.1073/pnas.2610659123)
2. Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” Predicted reassignment of ACA from threonine to aspartate in a RAAP-2 clade. [Link](https://doi.org/10.1099/mgen.0.001896)
3. Kim et al. 2026, preprint. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Experimental tests of predicted reassignments of the arginine codon CGG to tryptophan in bacteria. [Link](https://doi.org/10.64898/2026.11.10.764470)
4. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A screen of over 250,000 bacterial and archaeal genomes with Codetta, a method that infers each codon's amino acid from sequence data, found five new reassignments of arginine codons; the method cannot detect reassignment to a noncanonical amino acid. [Link](https://doi.org/10.7554/eLife.71402)
5. Mandal et al. 2010, Proceedings of the National Academy of Sciences. “Agmatidine, a modified cytidine in the anticodon of archaeal tRNA Ile, base pairs with adenosine but not with guanosine.” The modified anticodon base that separates AUA from AUG in the archaeon *Haloarcula marismortui* was identified as agmatidine, revealing a strategy very similar to that of bacteria. [Link](https://doi.org/10.1073/pnas.0914869107)
6. Taniguchi et al. 2013, Nucleic Acids Research. “Decoding system for the AUA codon by tRNA Ile with the UAU anticodon in Mycoplasma mobile.” A *Mycoplasma mobile* tRNA with an unmodified anticodon distinguished AUA from AUG on that bacterium’s ribosomes but not on those of *Escherichia coli*. [Link](https://doi.org/10.1093/nar/gks1344)
7. Karlic et al. 2025, PROTEOMICS. “Glycoproteomics and Its Role in Understanding Bacterial O‐Linked Glycosylation.” A review described bacterial O-linked glycosylation of serine, threonine, or tyrosine residues, carried out by enzymes whose targets included surface and periplasmic proteins. [Link](https://doi.org/10.1002/pmic.202400256)
8. VanderVen et al. 2005, Science. “Export-Mediated Assembly of Mycobacterial Glycoproteins Parallels Eukaryotic Pathways.” Protein O-mannosylation in *Mycobacterium tuberculosis* required specific translocation processes and was initiated by a membrane protein homologous to eukaryotic mannosyltransferases. [Link](https://doi.org/10.1126/science.1114347)
9. Müller-Späth et al. 2010, Proceedings of the National Academy of Sciences. “Charge interactions can dominate the dimensions of intrinsically disordered proteins.” Single-molecule measurements showed that intrinsically disordered proteins could expand at low ionic strength, to a degree that correlated with their net charge. [Link](https://doi.org/10.1073/pnas.1001743107)

## Related conjectures

- [4. Some soil bacteria may read the glutamate codon GAA as a 23rd amino acid](../../01-genetic-codes/004-a-candidate-23rd-amino-acid/conjecture.md)
- [127. The lysine codons AAA and AAG may specify different forms of lysine in some soil bacteria](../../01-genetic-codes/127-a-possible-second-meaning-for-aaa/conjecture.md)
- [132. Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine](../../01-genetic-codes/132-an-isoleucine-codon-at-leucine-sites/conjecture.md)
- [81. A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons](../../01-genetic-codes/081-stop-codon-recoding/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/180

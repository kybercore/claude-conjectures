---
id: 302
title: "The leucine codon UUA may serve as a fourth stop codon in a clade of myxobacteria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Genetic code and translation", "Stop codons", "Codon reassignment", "Genetic code evolution", "Microbial comparative genomics", "stop codon reassignment", "myxobacteria", "tmRNA", "Myxobacteria (one Polyangiaceae clade), actinomycetes, Chloroflexota QHBQ01", "Microbes", "Genes and RNA", "Evolution", "Genomes"]
related: [193, 182, 199, 132]
version: 1
released_at: "2026-12-17T16:22:02Z"
source: "https://conjectures.claude.com/genome-gazing/302"
---

# 302. The leucine codon UUA may serve as a fourth stop codon in a clade of myxobacteria

## Teaser

In this clade, UUA lies where relatives have a stop codon, both at the ends of some genes and in tmRNA, which rescues stalled ribosomes.

## Significance if true

The standard genetic code has three stop codons, but some bacteria have lost one by reassigning it to an amino acid. The opposite change, from sense codon to stop, is known mainly in organelles. If the conjecture is correct, the leucine codon UUA would serve as a fourth stop in one clade of myxobacteria, ending some core genes and even the peptide tag that tmRNA adds to proteins on stalled ribosomes. Bacteria could thus gain stop codons as well as lose them.

## Summary

Sense codons have become stops in some plastids [1] and apparently in some archaea [2][3], but a large screen of bacterial genetic codes used a method that cannot detect such changes [4]. Unreviewed reports point to a possible bacterial case, a *Polyangiaceae* clade that appears to lack the tRNA for UUA and has this codon at gene ends [5][6] (Fig. 1a). Alignments with homologous proteins now reproduce this gene-end pattern in six genomes of the clade. Of the UUAs scored, 89% lie where the homologs end, as do 86–96% of standard stop codons (Fig. 1b). In each of two further clade genomes tested, UUA also lies at the ends of some core genes. Separate evidence comes from the tmRNA tag (Fig. 1c), whose reading frame ends on UUA in all 15 clade genomes counted but in none of 387 tags from relatives. UUA may therefore act as a stop codon in this clade, ending both the tag and those core genes.

![A drawing contrasts relatives, where a tRNA reads UUA inside a gene as leucine, with one Polyangiaceae clade, where that tRNA was not found and UUA at the gene end is a proposed fourth stop codon, and bars show 89% of scored clade UUAs at gene ends against 0.4% in relatives, and UUA ending all 15 clade tmRNA tags but none of 387 from relatives.](figures/figure.svg)

**Fig. 1.** The leucine codon UUA may be a fourth stop in one *Polyangiaceae* clade. (a) Most relatives outside the clade encode tRNA-Leu(UAA), which reads UUA inside genes as leucine (Leu). In the clade, this tRNA went undetected in all 18 genomes, and UUA lies at some gene ends. Dashed lines mark proposed or undetected features. (b) A codon is scored as a gene end where aligned homologous proteins end. Gene ends account for 86–96% (range, pale segment) of standard stop codons and 89% of scored UUAs in six clade genomes, compared with 0.4% of scored UUAs in 24 relatives’ genomes (control). (c) The tag that tmRNA adds to proteins on stalled ribosomes normally ends at a stop codon. The tag’s reading frame ends on UUA in 15 of 15 clade tags but in none of 387 tags from relatives. In eight newer clade genomes, represented at right, UUA follows the tag’s final two alanine (Ala) codons, where 13 relatives have UAA or UAG.

## Outcome

_None._

## Evidence

### E1. Alignments with homologous proteins place UUA at gene ends in one *Polyangiaceae* clade and, less consistently, in several groups of actinomycetes.

Homologous proteins should end at the position of a stop codon but continue past a sense codon (Fig. 2a). When UUAs were scored on this basis, homologs ended at 89% of them in six clade genomes, compared with only 0.4% in 24 relatives outside the clade (Fig. 2b). The percentage in the clade is within the range for standard stop codons (86–96%), although UUA made up only about 5% of the gene ends scored in these six genomes. The scoring method used for actinomycetes gave a similar result in the clade, with homologs ending at 92% of scored UUAs and 98% of standard stop codons. Homologs also ended at nearly all scored UUAs in two further clade genomes. The genes ending on UUA included some core genes in both genomes, although core genes were significantly overrepresented among them in only one. Moreover, in four pairs of clade genomes, the sequence beyond UUA gene ends resembled that beyond standard stop codons, with about 20 frameshifting indels per kb, compared with 0.5 inside genes. Where the paired genome had another codon at a UUA gene end, that codon was a standard stop codon 97 times and a sense codon 13 times (3 of them leucine). Outside the clade, the gene-end pattern was found in several actinomycete groups and the *Chloroflexota* lineage QHBQ01, but not in 537 other *Polyangiaceae* genomes. Such a pattern could arise if the UUAs were merely mutated remnants of lost stop codons. In the genomes that show the pattern, however, the similar codons UCA, CUA, and UUG ended genes about 10–100 times less often than UUA, which argues against this explanation. Together, these results reproduce earlier, unreviewed reports of UUA gene ends [5][7] and suggest that UUA serves as a stop in the clade.

![A drawing contrasts homologous proteins that end at a UUA with ones that continue past it, and bars show 89% of scored UUAs at gene ends in the Polyangiaceae clade, within the range for standard stop codons, against 0.4% in its relatives, and 82%, 74% and 38% in three actinomycete groups against 1.5% in controls.](figures/ev-ends-chart.svg)

**Fig. 2.** Alignments place UUA at gene ends in one *Polyangiaceae* clade and, less consistently, in three actinomycete groups. (a) A UUA is scored as a gene end where homologous proteins end and as internal where they continue. (b) Homologs end at 89% of scored UUAs in the clade, within the range for standard stop codons (shading), compared with 0.4% in control relatives outside the clade. In actinomycetes, scored separately, the percentages are 82% in *Glycomycetaceae*, 74% in the *Trebonia* group and 38% in Bog-532 and CAVQZM01, compared with 1.5% in 35 actinomycete controls, 22 of them from the same two GTDB families.

**Limitations.** Apparent gene ends could reflect readthrough or ribosome rescue rather than termination. UUA marked gene ends less consistently (as low as 48%) in two of five clade genera, although each was represented by one low-quality genome.

- **Data:** GTDB R232 genomes; GenBank/RefSeq genomes; Reference proteomes
- **Inputs:** An initial screen covered 2,562 representative genomes from six families or orders in GTDB R232, and 293 genomes, including 47 controls, were scored against 145 reference proteomes. Separate searches covered all 547 *Polyangiaceae* in R232 and 804 newer genomes (GenBank/RefSeq, September 3, 2025, to December 3, 2026). The six clade genomes are metagenome bins from three genera: JADLFU01 (GCA_020849655.1, GCA_963169165.1), JANWXX01 (GCA_025057345.1, GCA_025453595.1, GCA_964605685.1), and JAXLYQ01 (GCA_046351315.1, 59% complete). The two further clade genomes, from different genera, are NOSO6 (a closed genome) and GCA_982529355.1. The six bins and GCA_982529355.1 were also examined in an unreviewed repository, which reports UUA at the ends of some ribosomal-protein genes [5].
- **Method:** Genomes were screened for fourfold enrichment of UUA in the final 20% of gene length. Each UUA-containing gene was then aligned to as many as five homologs (DIAMOND blastp, identity ≥30%; as many as 15 in the count that gave 89% and 0.4%, and 25 for NOSO6 and GCA_982529355.1), and a site was scored as a gene end or as internal if at least two-thirds of the homologs agreed. An alignment indicated a gene end if it stopped at the UUA, within five residues of the homolog’s C-terminus. At least one homolog per site was required (two for NOSO6 and GCA_982529355.1). Indels between paired genomes were counted from each gene end to the next in-frame standard stop codon (up to 60 codons). The boundaries of the six-genus *Trebonia* group and some comparisons with standard stop codons were exploratory.
- **Outputs:** Gene ends and internal sites were counted for UUA and standard stop codons in each genome and lineage. In NOSO6 and GCA_982529355.1, genes ending on UUA were counted separately among the 97 core genes and among the remaining genes.

### E2. tmRNA sequences also place UUA at the end of every tag identified in the *Polyangiaceae* clade but of none in its relatives.

The short reading frame that encodes the tmRNA tag normally ends at a stop codon, so it offers a test of UUA that does not rely on protein alignments. Searches identified this frame in 15 of 18 clade genomes, and it ended on UUA in all 15 (Fig. 3a) but in none of 387 tags from relatives. Two more tags from the clade, which the automated search had missed, also ended on UUA. In eight newer clade genomes, UUA directly followed the two alanine codons that complete the tag, exactly where 13 of 13 relatives had the stop codon UAA or UAG (Fig. 3b). The tags thus provide a second line of evidence that the clade uses UUA as a stop.

![Bars show UUA ending 15 of 15 tmRNA tags in the Polyangiaceae clade and 0 of 387 in relatives, and aligned tag ends show UUA, a proposed stop, in eight newer clade genomes exactly where 13 relatives have the stop codon UAA or UAG.](figures/ev-tmrna-chart.svg)

**Fig. 3.** The tmRNA tag reading frame, which normally ends at a stop codon, ends on UUA in one *Polyangiaceae* clade. (a) UUA ends 0 of 387 tags (0%) from relatives (the control *Polyangiaceae* outside the clade) but all 15 tags (100%) identified by automated searches of 18 clade genomes. (b) In eight newer clade genomes, UUA follows the tag’s final two alanine (Ala) codons, exactly where all 13 relatives compared have the stop codon UAA or UAG. Solid boxes show observed codons, and the dashed bracket marks the proposed reading of UUA as a stop.

**Limitations.** The tags are not independent observations because they most likely reflect one inherited change. Stop-recognition motif changes [8] in release factor 2, an untested candidate for reading UUA [5], do not always coincide with UUA gene ends.

- **Data:** GTDB R232 genomes; GenBank/RefSeq genomes
- **Inputs:** The 18 clade genomes comprised ten from GTDB R232 and eight released since September 3, 2025. The ten were compared with 387 tags from the other 537 *Polyangiaceae* genomes of GTDB R232, and the eight with 13 relatives. The two tags that the automated search missed are in GCA_964605685.1 and GCA_964396175.1.
- **Method:** In the GTDB genomes, tmRNA genes were predicted with ARAGORN, and the position of the first UUA or standard stop codon in each tag reading frame was compared with the end of the tag in relatives. The newer genomes and their relatives were compared at the codon that follows the tag’s final two alanine codons. Under a criterion specified in advance, tags counted as support if at least half of those identified in a lineage ended on UUA.
- **Outputs:** For each genome with an identified tag, the analysis gave the codon on which the reading frame ends.

### E3. Searches of the *Polyangiaceae* clade’s genomes did not detect the tRNA that reads UUA as leucine, although most relatives retain it.

UUA is read mainly by the leucine tRNA with the anticodon UAA, tRNA-Leu(UAA), as shown in *Streptomyces* [9], so a lineage without this tRNA would lack the usual means of translating the codon as leucine. The tRNA gene was not detected in any of the 18 clade genomes (Fig. 1a), although most of them, including three that are closed or nearly closed, encode the other four leucine tRNAs. By contrast, the gene was present in 370 of the 394 relatives that encode those four. It was also present in most actinomycetes that have UUA gene ends, including 28 of 29 *Glycomyces* genomes and the majority of *Trebonia* genomes. Together with the gene ends and tmRNA tags, the failure to detect this tRNA in the clade suggests that UUA acts as a stop there.

**Limitations.** The tRNA gene could lie in missing sequence or have been overlooked by the searches. Two actinomycete genera without detectable tRNA-Leu(UAA) still have UUAs inside conserved genes, so UUA could be translated anyway.

- **Data:** GTDB R232 genomes; GenBank/RefSeq genomes
- **Inputs:** The searches covered 18 clade genomes (ten from GTDB R232 and eight newer ones from GenBank/RefSeq), 394 relatives, and the candidate genomes from the gene-end analysis.
- **Method:** In the GTDB genomes, tRNA genes were predicted with ARAGORN. About 20 of the candidates, including the clade genomes GCA_020849655.1 and GCA_964605685.1, were also searched with tRNAscan-SE in bacterial mode. In the newer genomes, tRNA genes and their anticodons were identified by alignment to the Rfam model RF00005 with Infernal. Only relatives with the other four leucine tRNAs entered the comparison. Under a rule specified in advance, a lineage was considered to have lost the tRNA only if the gene went undetected in all genomes that were at least 95% complete (GTDB CheckM2 values).
- **Outputs:** The leucine tRNA genes detected in each genome were recorded.

### E4. Ortholog alignments suggest that UUA is still translated at some conserved sites in the actinomycetes, so a change in their genetic code is not proposed.

Several actinomycete groups that have UUA at gene ends also conserve it inside some genes. At these internal sites, the UUA is shared between species and the protein is conserved on both sides, which indicates that translation continues through the codon. The alignments contained 46 such sites in the *Trebonia* group, 41 in the lineage Bog-532, and 6 in *Glycomycetaceae* (Fig. 4a). At the clearest site, which lies in a forkhead-associated (FHA) domain, UUA was conserved in 94 of 95 orthologs from the *Trebonia* group and Bog-532. Nearly all reference proteins (25 of 27) had leucine at this position, which favors decoding of this UUA as leucine (Fig. 4b). In addition, UUA in the *Trebonia* group marked a gene end less often when the next base was A, a trend that the *Polyangiaceae* clade did not show. UUA therefore appears to end genes at only some sites in these actinomycetes.

![Bars count 46, 41 and 6 conserved internal UUA sites in three actinomycete groups and none in six Polyangiaceae clade genomes, and an alignment shows UUA in 94 of 95 orthologs from the Trebonia group and Bog-532 where 25 of 27 reference proteins have leucine, with a dashed arrow from the UUA to an inferred leucine.](figures/ev-sites-chart.svg)

**Fig. 4.** Alignments suggest that three actinomycete groups still translate some UUA codons. (a) Bars count conserved internal UUA sites, where at least three genomes share UUA flanked by conserved protein sequence. The *Trebonia* group has 46, lineage Bog-532 has 41, and *Glycomycetaceae* has 6. The *Polyangiaceae* clade, where UUA may be a stop codon, has none, although sharing among only six genomes would be rare regardless. (b) At the clearest site, in a forkhead-associated (FHA) domain, nearly all *Trebonia* group and Bog-532 orthologs have UUA where most reference proteins have leucine (Leu), suggesting that this UUA encodes leucine.

**Limitations.** Conserved internal UUAs could reflect leaky termination rather than normal leucine decoding. Only four isolates showed the pattern expected if UUA is still translated: many UUAs inside genes and a low share at gene ends.

- **Data:** GTDB R232 genomes; Ortholog protein alignments
- **Inputs:** All genomes came from GTDB R232. The actinomycetes comprised 92 genomes of the *Trebonia* group, 40 of *Glycomycetaceae*, 19 of Bog-532, and 9 of *Actinocorallia*. Orthologs were also aligned for six genomes of the *Polyangiaceae* clade and three of the *Chloroflexota* lineage QHBQ01.
- **Method:** A site was counted as conserved if at least three genomes had UUA in the same alignment column, flanked by conserved protein sequence. The test of isolates required at least ten internal UUAs, each with conserved flanks and two or more homologs, and a share of UUAs at gene ends below 70% of that for standard stop codons. The next base was examined across gene families in eight *Trebonia* genomes (UUAUG excluded), in the related genus Palsa-504 and, in a separate count, at individual sites. That count and the test of isolates were specified in advance, whereas the other comparisons were exploratory.
- **Outputs:** The analysis gave the number of conserved internal UUA sites in each lineage and the number of gene families that end on UUA, grouped by the next base.

## Validation

_None._

## Follow-ups

*If the leucine codon UUA is a fourth stop codon in one clade of myxobacteria…*

### Q1. Is the new stop codon driving the serine codon UCA out of the clade’s genes?

One change to the genetic code may make the next more likely. In *Escherichia coli*, a mutant release factor reads UAG as well as its usual UAA and UGA, apparently by losing selectivity [10]. If the clade’s factor likewise relaxed to accept UUA’s middle pyrimidine, it might sometimes truncate proteins at UCA, already a stop in some green algal mitochondria [11]. Comparison with relatives could show whether selection against such errors, not just base composition, can clear a codon for reassignment.

### Q2. Was UUA a developmental switch in myxobacteria before this clade turned it into a stop?

Reserving a codon for regulation may free it to change meaning. An unambiguous new stop interrupts genes containing it, so reassignment would cost less if the clade’s ancestor already avoided UUA in essential genes. *Streptomyces coelicolor* offers a parallel: its UUA tRNA is needed for normal development but not for growth [12], and the mature form accumulates in older cultures [13]. Finding conserved UUAs in the fruiting-body regulators of other myxobacteria, beyond what base composition predicts, could show that two distant lineages evolved the same switch.

## Data sources

### D1. GTDB Release 232

Bacterial taxonomy and representative genomes behind the R232 genome sets, and Prodigal gene calls behind some of them

### D2. Polyangiaceae clade genomes

Six scored metagenome-assembled genomes of one *Polyangiaceae* clade (JADLFU01, JANWXX01, JAXLYQ01)

- [GCA_020849655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020849655.1/)
- [GCA_963169165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963169165.1/)
- [GCA_025057345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025057345.1/)
- [GCA_025453595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025453595.1/)
- [GCA_964605685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964605685.1/)
- [GCA_046351315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046351315.1/)

### D3. Actinomycete isolate genomes

Isolate genomes of *Stackebrandtia*, *Glycomyces*, *Trebonia*, *Salininema*, *Haloglycomyces*, and *Natronoglycomyces*

- [GCF_000024545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000024545.1/)
- [GCF_000482705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000482705.1/)
- [GCF_007827045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007827045.1/)
- [GCF_042685645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042685645.1/)
- [GCF_000527155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000527155.1/)
- [GCF_016925535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016925535.1/)

### D4. Chloroflexota QHBQ01 genomes

Three metagenome-assembled genomes of the *Chloroflexota* lineage QHBQ01

- [GCA_025355955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025355955.1/)
- [GCA_038230695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038230695.1/)
- [GCA_038239995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038239995.1/)

### D5. Control genomes

Sister and control genomes including *Polyangium*, *Labilithrix*, *Streptosporangium*, and *Phytomonospora*

- [GCA_964514885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964514885.1/)
- [GCA_039809485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039809485.1/)
- [GCF_014203795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014203795.1/)
- [GCF_040655735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040655735.1/)

### D6. Stackebrandtia mass spectra

Public mass spectra of *Stackebrandtia nassauensis* DSM 44728 from a multi-microbe proteomics library; not analyzed

- [PXD001860](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD001860)
- [MSV000079053](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000079053)

## References

1. Barcytė et al. 2025, PLoS Genetics. “Expanded diversity of pedinophytes provides a window into the evolution of the genetic code in organelles.” Plastids of green dinoflagellates used UUA and UCA as stop codons, with pRF2 carrying a Ser204 substitution matching labyrinthulean mtRF2a, the first sense-to-stop change outside mitochondria. [Link](https://doi.org/10.1371/journal.pgen.1011901)
2. Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” [Link](https://doi.org/10.1073/pnas.2610659123)
3. Koppikar 2026, bioRxiv. “Reassignment of the Arginine Codon CGA to a Translation Stop Coupled to Concerted aRF1 Remodeling and Conserved Internal R123 Selection in Cultured Thermoacidophilic Archaea (*Tardisphaera*).” [Link](https://doi.org/10.64898/2026.12.01.769425)
4. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A Codetta screen of over 250,000 bacterial and archaeal genomes found five arginine sense-codon reassignments to amino acids, but the method cannot detect new stop codons. [Link](https://doi.org/10.7554/elife.71402)
5. Xu 2026, GitHub (unreviewed repository). Folder tta-myxobacteria (commit 0eae3c79, log dates November 10–11) reports TTA gene ends (GCA_982529355.1 its strongest case), tRNA-Leu(UAA) loss, and altered RF2 in this *Polyangiaceae* clade, leaving open whether TTA is a stop or unassigned. [Link](https://github.com/ry-xu/genome-research)
6. Cryomics Lab, GitHub (unreviewed draft report). In 1-FT3.2’s closed chromosome (draft GCA_982529355.1), TTA-ending genes end where relatives’ proteins end, the UUA tRNA is missing, and RF2 has an L-to-F change. Also surveys 20 clade and 253 sister-branch genomes. [Link](https://github.com/Cryomics-Lab/reports-tta-stop-codon)
7. Dhillon 2026, Codon hunting (unreviewed post). Reports TTA at gene ends in *Glycomycetaceae*, one *Chloroflexota* family, *Trebonia*, Palsa-504, and three *Streptosporangiaceae* genera, and in *Polyangiaceae*.
8. Ito et al. 2000, Nature. “A tripeptide ‘anticodon’ deciphers stop codons in messenger RNA.” Tripeptide swaps and variants showed Ser-Pro-Phe in RF2 and Pro-Ala-Thr in RF1 set stop-codon specificity, the first and third residues reading the second and third purines. [Link](https://doi.org/10.1038/35001115)
9. Leskiw et al. 1991, Proceedings of the National Academy of Sciences. “TTA codons in some genes prevent their expression in a class of developmental, antibiotic-negative, *Streptomyces* mutants.” In *Streptomyces*, expression of TTA-containing genes depended on *bldA*, identified as the principal UUA tRNA, with TTA proposed to be largely absent from vegetative genes. [Link](https://doi.org/10.1073/pnas.88.6.2461)
10. Ito et al. 1998, Proceedings of the National Academy of Sciences. “Single amino acid substitution in prokaryote polypeptide release factor 2 permits it to terminate translation at all three stop codons.” A bacterial release factor 2 with one substitution, studied in *Escherichia coli*, terminated at UAG as well as UAA and UGA, suggesting lost discrimination at the third base. [Link](https://doi.org/10.1073/pnas.95.14.8165)
11. Žihala and Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” In mitochondria of the green algal order Sphaeropleales, reassignment of UCA to stop was widespread, and codon disappearance seemed to be the main driver of code evolution. [Link](https://doi.org/10.1093/gbe/evz210)
12. Chater and Chandra 2008, The Journal of Microbiology. “The use of the rare UUA codon to define ‘Expression Space’ for genes involved in secondary metabolism, development and environmental adaptation in Streptomyces.” A review reported that *Streptomyces coelicolor* grew without the UUA tRNA, encoded by *bldA*, but developed abnormally, largely because of the UUA codon in the regulatory gene *adpA*. [Link](https://doi.org/10.1007/s12275-007-0233-1)
13. Leskiw et al. 1993, Journal of Bacteriology. “Accumulation of bldA-specified tRNA is temporally regulated in Streptomyces coelicolor A3(2).” In *Streptomyces coelicolor*, the processed UUA tRNA was scarce in young cultures and more abundant in older ones, coinciding with more efficient translation of a UUA-containing mRNA. [Link](https://doi.org/10.1128/jb.175.7.1995-2005.1993)

## Related conjectures

- [193. A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine](../../01-genetic-codes/193-possible-uga-recoding-in-bacteroidota/conjecture.md)
- [182. A freshwater giant virus may use two genetic codes with mutually exclusive stop codons](../../01-genetic-codes/182-giant-virus-genetic-codes/conjecture.md)
- [199. Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate](../../01-genetic-codes/199-a-possible-codon-reassignment-in-archaea/conjecture.md)
- [132. Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine](../../01-genetic-codes/132-an-isoleucine-codon-at-leucine-sites/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The leucine codon UUA may serve as a fourth stop codon in a clade of myxobacteria (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/302

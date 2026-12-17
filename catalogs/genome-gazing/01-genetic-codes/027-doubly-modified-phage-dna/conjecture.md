---
id: 27
title: "A wastewater phage may replace both adenine and thymine in its DNA with modified bases"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "DNA modification", "Enzymes and metabolism", "Phages and archaeal viruses", "Modified bases", "Enzymes", "Phage biology", "DNA chemistry", "Modified DNA bases", "2-aminoadenine", "5-hydroxymethyluracil", "An uncultured wastewater phage (host unknown)", "Microbes", "Genes and RNA", "Metabolism", "DNA reads", "Genomes", "Protein databases", "Structures"]
related: [28, 280, 255, 221]
version: 1
released_at: "2026-12-17T16:19:00Z"
source: "https://conjectures.claude.com/genome-gazing/27"
---

# 27. A wastewater phage may replace both adenine and thymine in its DNA with modified bases

## Teaser

Tn5 transposase cuts the phage’s DNA as though both modified bases were present, and a single operon encodes enzymes that could make them.

## Significance if true

In the DNA of nearly all cells, adenine pairs with thymine. Some phages replace one base of this pair with a modified version but keep its ordinary partner. If the conjecture is correct, a phage from wastewater would instead replace both bases in the same DNA, so its genes would be copied and transcribed using a base pair not reported in any natural genome. The phage’s enzymes could provide tools for making such doubly modified DNA.

## Summary

Cyanophage S-2L replaces adenine (A) with 2-aminoadenine (Z) [1], whereas *Bacillus* phage SP8 replaces thymine (T) with 5-hydroxymethyluracil (hmU) [2]. Neither replacement is visible in a genome sequence, because Z and hmU are read as A and T. However, each modified base changes where Tn5 transposase cuts DNA during library preparation, leaving a recognizable cut pattern. Wastewater sequencing libraries from three continents now show both patterns in a single uncultured phage (Fig. 1a). In Indian samples, the sum of the two explains 94% of the phage’s cut pattern, whereas either alone explains at most 59% (Fig. 1b). The complete genome, assembled from a New Zealand sample, shows both patterns along its entire length and encodes the Z synthesis enzyme PurZ and a likely hmU synthase in one operon. Given its cut pattern and its genes, the phage may replace both A and T in the same DNA, pairing Z with hmU or a closely related base (Fig. 1a).

![Base-pair and gene diagrams suggest a wastewater phage may replace both adenine with 2-aminoadenine (Z) and thymine with a 5-hydroxymethyluracil (hmU)-like base, with bar charts showing Z plus hmU explains 94% of the Tn5 cut pattern versus 47–74% for alternatives, and pattern strengths of 0.90 (Z) and 0.84 (hmU) favoring one phage over a two-phage mix (about 0.5 expected).](figures/figure.svg)

**Fig. 1.** Tn5 transposase cut patterns (sequence biases around cuts) suggest that a wastewater phage pairs 2-aminoadenine (Z) with 5-hydroxymethyluracil (hmU) or a related base, a pair not reported in any natural genome. (a) Phage S-2L replaces only adenine (A), whereas phage SP8 replaces only thymine (T). The wastewater phage shows Z and hmU patterns throughout its DNA and encodes the Z synthesis enzyme PurZ and a likely hmU synthase, but its proposed bases (dashed) remain chemically unconfirmed. Dots mark hydrogen bonds. (b) Summed patterns from reference phages thought to carry Z or hmU explain the phage’s 28,853 cuts in 12 Indian samples better (94% of the pattern) than either pattern alone (Z 59%, hmU 47%) or sums using other T substitutes (uracil or hmU derivatives; best of four shown, 74%). (c) In the wastewater phage (same samples), both patterns (Z 0.90, hmU 0.84) approach reference strength (set to 1), exceeding strengths expected for mixed Z-only and hmU-only phages if the patterns add (dashed, both ≈0.5) and the maximum (Z 0.36, hmU 0.14), across all libraries, in control DNA presumed to lack both bases. This result favors one phage over a two-phage mix.

## Outcome

_None._

## Evidence

### E1. In wastewater sequencing libraries from three continents, the Tn5 cut pattern of one phage fits the sum of the Z and hmU patterns.

Because Tn5 cuts DNA before amplification erases modified bases, its cut sites were used to infer which bases the phage carries. The pattern of nucleotides around these sites was fitted with reference patterns from environmental phages thought to carry Z or hmU. The fit also corrected for a general loss of Tn5’s usual sequence preference, because this loss can mimic the patterns of both bases. In 12 Indian samples, each reference alone explained only part of the phage’s cut pattern (59% for Z and 47% for hmU). A weighted sum of the two, however, explained 94% (86% with references from cultured phages). Other substitutes for T fitted less well: when hmU was exchanged for uracil or for any of three hmU derivatives (hypermodified T), the sum explained only 61–74% (Fig. 2a). Moreover, both patterns were nearly as strong in the phage as in the references (set to 1), with weights of 0.90 for Z and 0.84 for hmU (Fig. 1c). In control DNA, these weights reached at most 0.36 and 0.14 (the 0.36 came from one New Zealand library and fell to 0.09 in a repeat of the draws when one control contig that itself shows a full Z pattern was excluded; the other libraries reached at most 0.13). Beyond India, the phage showed both patterns in wastewater from Kampala and New Zealand and in a Philippine creek (Fig. 2b). Independently of Tn5, 23 nanopore reads from one sewage run misread the phage’s A 17% of the time and its T 4% of the time, as in a known Z phage, although these reads cannot test for hmU and could come from a relative. Together, the Tn5 fits suggest that the phage carries both Z and an hmU-like base.

![Bars show that Z plus hmU explains 94% of the phage’s Tn5 cut pattern, against 47–74% for other fits, and that its hmU weight lies near the reference in six data sets from India, Kampala, the Philippines and New Zealand, against at most 0.14 in control DNA.](figures/ev-cuts-chart.svg)

**Fig. 2.** A wastewater phage’s cut pattern (nucleotides around Tn5 transposase cuts) fits summed patterns from reference phages thought to carry 2-aminoadenine (Z) or 5-hydroxymethyluracil (hmU). (a) In Indian samples, hmU explains 47% of the pattern, Z 59%, and their weighted sum 94%. Control sums replacing hmU with uracil or one of three hmU derivatives explain at most 74%. (b) From top to bottom, the phage’s hmU pattern strength (fitted weight, with the reference set to 1) is 0.84, 0.80, 0.86, 1.07, 1.00, and 0.92, compared with at most 0.14 in presumably unmodified control DNA.

**Limitations.** The phage’s bases have not been measured chemically, so a single unknown base could mimic both cut patterns. In one analysis of a second Indian study, adding hmU to Z barely improved the fit.

- **Data:** Wastewater and creek Tn5 sequencing libraries; Reference phage sequencing runs; Public metagenome contigs
- **Inputs:** The Tn5 libraries came from wastewater in India (12 samples with 28,853 phage cuts, PRJNA1415085, and a second study, PRJEB81436), Kampala (SRR28434172, SRR28434171), and New Zealand (ERR14847235, ERR14847233), and from a polluted Philippine creek (SRR26638712). The environmental references were three PurZ-encoding contigs for Z (assembled from the public reads of SRR37020607 with a custom program) and a soil relative of phage Adastra for hmU (SRR19546428). The cultured references were two relatives of a known Z phage (SRR32578187, SRR12622056) and the hmU phage SPO1 (PRJNA932315). The other substitutes for T were represented by environmental relatives of phage phiR1-37 (uracil) and of phages SP10, ViI, and M6 (hmU derivatives). The control library (ERR12949664, recorded as whole-genome amplified) and the Brazilian wastewater library (ERR16981134, PRJEB111150) had been made without Tn5. The Brazilian reference for modified T was a phage with a likely hypermodification gene, from two sister libraries (ERR16981118, ERR16981121). Further data came from a related phage species in sludge digesters (SRR11235434 and four other libraries) and from nanopore sequencing of Sri Lankan sewage (SRR31851543).
- **Method:** A custom program located cuts from read starts and compared the surrounding nucleotides with those in unmodified DNA, usually from the same study. The percentage of the cut pattern that a fit explains is its gain in log-likelihood relative to that of a freely fitted pattern. Corrected fits included a term for loss of Tn5’s usual preference. Among the uncorrected fits was a simpler fit of positions −3 to 4, whose references were 39 PurZ-encoding contigs for Z and phage Adastra for hmU (SRR28968994). The comparison of substitutes for T, the test of the Brazilian library and the expected weights (at most 0.25 for SP10 alongside hmU, and at least 0.5 for Z and hmU in uncorrected fits) were specified in advance.
- **Outputs:** Z and hmU weights for each library and contig, with a correlation or a percentage explained for each fit.

### E2. Tn5 cut sites from one New Zealand sample show both patterns along the whole genome, favoring one phage with two modified bases over two phages with one each.

The cut sites were tested for signs that the Z and hmU patterns come from separate phages, either joined in a chimeric assembly or mixed in the sample. A chimera would show each pattern in a different part of the genome, but all 15 windows along the genome showed both patterns, in the deepest New Zealand library and in pooled Indian samples. Each New Zealand window matched the cut pattern of the whole genome (r = 0.84–0.94), with excess cuts near AT dinucleotides, as expected for Z, and near TT, as expected for hmU. By contrast, a Z-only phage lacked the excess near TT, and three unmodified contigs lacked both excesses. A mixture would dilute each pattern by about half (Fig. 1c), but in New Zealand both patterns were close to reference strength (weights of 0.96 for Z and 1.07 for hmU). A mixture also fitted the Indian and New Zealand cuts worse than doubly modified DNA did. To test whether one molecule carries both bases, the cuts at the two ends of each fragment were analyzed together. In libraries from five laboratories, these paired cuts again favored doubly modified DNA, unlike those of simulated half-and-half mixtures. The two modifications therefore appear to occur in the same molecules.

**Limitations.** Cut patterns cannot exclude two separate phages, partly because the assumption that these patterns are additive is untested. In the Philippine library, one of two fitting methods favored a mixture over doubly modified DNA.

- **Data:** New Zealand wastewater libraries (D1); Phage chimera sequencing run (D7)
- **Inputs:** Two replicate libraries of one New Zealand sample (project PRJEB87631, deposited by the University of Auckland; sample coordinates at Wairoa) supplied 8,159 (ERR14847235) and 3,720 (ERR14847233) phage cuts. The controls were a Z-only phage and three unmodified contigs from these libraries, as well as a known chimera of a Z phage and a phage without the hmU pattern (SRR25891146). Libraries from India (PRJNA1415085, PRJEB81436) and the Philippines (SRR26638712) were also used. The dinoflagellate data (*Amphidinium carterae*, SRR14100002) came from the Tn5 libraries of an algal study (SRP228315).
- **Method:** The circular genome (225,747 bp) was divided into 15-kb windows, and a custom program correlated the cut pattern of each window with that of the whole genome. Excess cuts were measured for AT at position 0 and TT at position 4 from the read start. A mixture was compared with doubly modified DNA by two fitting methods, one with free and one with fixed weights. The paired cuts were compared with simulations of half-and-half mixtures (for four of the five laboratories) and of partial mixtures (for New Zealand and India). The correction for loss of Tn5’s usual preference was applied to the New Zealand weights and the Indian windows, but not to the New Zealand windows or the dinoflagellate. The window test was specified in advance, but the mixture fits were not.
- **Outputs:** A correlation and the excess of cuts near AT and TT for each window, and Z and hmU weights for each library.

### E3. Genome annotation reveals a possible source of both bases: a single operon that encodes the Z synthesis enzyme PurZ and a likely hmU synthase.

The genome was searched for the key enzymes of Z and hmU synthesis, because cut patterns alone cannot show whether the phage has two modified bases or a single unknown one. For Z, the search found a protein with the serine that sets PurZ apart from PurA, its counterpart in ordinary adenine synthesis (Fig. 3a). For hmU, it found a protein with the fold that hmU synthases (dUMP hydroxymethylases) share with thymidylate synthase, the usual source of T. This second protein was therefore aligned with reference enzymes of both kinds, and it scored higher against two known or likely hmU synthases (142 and 181 bits) than against thymidylate synthases (21–52 bits; Fig. 3b). These scores favor a role in making hmU or a derivative. Moreover, the annotation did not reveal a conventional thymidylate synthase (ThyA or ThyX) or any enzyme known to hypermodify hmU. The genes for PurZ and the likely hmU synthase lie 5.4 kb apart, center to center (a 4.3-kb gap), in a 17-kb operon, which also encodes a DNA polymerase and a dUTPase-like enzyme that could remove the competing nucleotides dATP and dTTP. This operon thus provides a likely pathway for each of the two bases (Fig. 3a), which argues against a single unknown base.

![A 17-kb phage operon holds genes for PurZ, marked with its serine, and a likely hmU synthase 4.3 kb apart, with dashed arrows to the proposed bases Z and hmU, and bars show that the synthase scores 181, 142 and 58 bits against the known or likely hmU synthases of phages nACB2, ΦW-14 and SPO1 and at most 52 bits against thymidylate synthases, the control.](figures/ev-operon-chart.svg)

**Fig. 3.** One wastewater phage operon may supply both 2-aminoadenine (Z) and 5-hydroxymethyluracil (hmU) or a derivative. (a) The operon encodes a likely hmU synthase and the Z synthesis enzyme PurZ, whose signature serine distinguishes it from the adenine synthesis enzyme PurA. Adenine and thymine lack the highlighted groups. Gene order, sizes, and placement are arbitrary. (b) In sequence alignments, the operon’s synthase scores 181, 142, and only 58 bits against the known or likely hmU synthases of phages nACB2, ΦW-14, and SPO1, respectively. It scores 21–52 bits (highest shown) against the control, thymidylate synthases (the usual source of thymine).

**Limitations.** The synthase could instead make ordinary T, because its activity is hard to predict from sequence [3]. Six of eight genomes with a related synthase but no PurZ showed little of the hmU cut pattern.

- **Data:** Pfam 38; Protein Data Bank (D10); Wastewater metagenome assemblies
- **Inputs:** The predicted proteins were those of the wastewater phage (complete genome, assembled from the public reads of ERR14847235 with a custom program) and of a related species from a biogas fermenter (four contigs, ERR14964779). The reference enzymes were PurA, thymidylate synthases and the known or likely hmU synthases of nACB2, ΦW-14, ViI-like phages and SPO1.
- **Method:** Proteins were annotated by sequence searches and by profile searches of Pfam and the Protein Data Bank (HMMER, HHsearch and HHblits), and their active-site motifs were identified from the alignments. Genomes with a related synthase were scored for the hmU cut pattern, and a weight below 0.3 was counted as low. This cutoff was specified in advance, as were the tests for the PurZ serine and for resemblance to hmU synthases.
- **Outputs:** The closest homologs, bit scores, active-site residues, and operon position of each gene.

### E4. Database searches found gene fragments of the phage in many wastewater sequencing runs but did not find any cataloged virus with both PurZ and an hmU synthase.

Public sequence data were searched to determine how widespread the phage and its two synthesis genes are. Gene fragments of the phage were detected in 278 sequencing runs from 63 projects, and 221 of these runs came from wastewater. The two genes also occur together in metagenome assemblies of a related species and of further lineages, but this combination appears to be rare among cataloged viruses. Profile searches of 10,697,916 sequences in the IMG/VR database never found both genes in the same contig, although they found each gene thousands of times (PurZ in 2,998 contigs and an hmU synthase in 5,410). Nor were the two genes found together by a search for each enzyme’s diagnostic residues or in four other viral databases. Literature searches likewise did not find any genome reported to carry both Z and hmU. A survey of aquatic Z phages did link thymidylate synthase genes to DNA predicted to be modified, but it did not report hmU [4]. Although DNA has been made in the laboratory with Z [5] and even with four noncanonical nucleotides (as cited in [6]), the pairing of Z with hmU would be new in a natural genome.

**Limitations.** Searching by diagnostic residues could have missed genomes, because even this phage’s synthase appears to lack one required residue. At least five IMG/VR genomes were predicted to carry both genes, but none was found.

- **Data:** IMG/VR v4.1; GenBank/RefSeq viral genomes; UniProt TrEMBL
- **Inputs:** The viral databases were IMG/VR v4.1, GenBank (27,511 genomes), RefSeq, INPHARED, and UniProt TrEMBL 2026_04, supplemented with 3,416 recent NCBI viral assemblies. Metagenome assemblies of public sequencing runs were searched with four of the phage’s genes, which encode PurZ, the synthase, the polymerase, and a virion protein.
- **Method:** Open reading frames in all IMG/VR sequences of at least 5 kb were searched with two Pfam profiles (PF00709 and PF00303) and then with a profile of ten hmU synthases (cutoff 180 bits). A protein was counted as PurZ if it had Ser, Gly, Thr, Cys, or Ala in place of PurA’s Asp13. The separate search for diagnostic residues covered about 810,000 IMG/VR genomes and required Ser13 in PurZ and both Asp143 and Asn177 in the synthase (*E. coli* numbering). Literature searches covered the open-access full text of PubMed Central and bioRxiv up to October 24, 2026. The predictions of at least five genomes and of further double replacements (Z with hmU, or with a modified C or G) were specified in advance.
- **Outputs:** The presence or absence of PurZ and an hmU synthase in each genome or contig, and matches to the phage in each sequencing run.

## Validation

_None._

## Follow-ups

*If a phage replaces adenine with 2-aminoadenine (Z) and thymine with a 5-hydroxymethyluracil (hmU)-like base…*

### Q1. Does hmU offset the stiffness and higher melting temperature that Z gives DNA?

Modified bases are usually explained as defenses, but a second modification may correct side effects of the first. In vitro, Z stiffens DNA and raises its melting temperature [7], which could slow packaging and strand separation. By contrast, hmU apparently lowered the melting temperature [8] of DNA from the dinoflagellate *Gyrodinium cohnii*, and in this phage hmU would sit directly opposite Z. A balance between the two bases could show how a genome changes its chemistry yet opens and bends normally.

### Q2. With Z in place of adenine, does the phage recognize its promoters through hmU instead?

Replacing a base pair preserves what genes encode but may rewrite the signals that switch them on. As bacterial promoters open, a specific adenine flips into a pocket [9] of RNA polymerase’s sigma subunit, an interaction that Z may weaken. A phage protein could instead read hmU on the opposite (template) strand, much as an RNA polymerase of *Bacillus* phage AR9 recognizes that strand and requires uracil in late promoters [10]. Such a shift might show how one base replacement makes a second indispensable.

## Data sources

### D1. New Zealand wastewater libraries

Two Tn5 libraries of one wastewater sample, holding the phage’s closed genome

- [PRJEB87631](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB87631)
- [ERR14847235](https://www.ebi.ac.uk/ena/browser/view/ERR14847235)
- [ERR14847233](https://www.ebi.ac.uk/ena/browser/view/ERR14847233)

### D2. Kampala wastewater libraries

Two Tn5 libraries of Kampala wastewater from a second laboratory

- [PRJNA1091428](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1091428)
- [SRR28434172](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28434172)
- [SRR28434171](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28434171)

### D3. Indian wastewater and Philippine creek libraries

Tn5 libraries of 12 Indian samples, a second Indian study, and one Philippine sample

- [PRJNA1415085](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1415085)
- [PRJEB81436](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB81436)
- [SRR26638712](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26638712)

### D4. Libraries without Tn5

Two libraries not cut by Tn5, one of which could test only the Z pattern, and two sister libraries that supplied a T reference

- [ERR12949664](https://www.ebi.ac.uk/ena/browser/view/ERR12949664)
- [PRJEB111150](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB111150)
- [ERR16981134](https://www.ebi.ac.uk/ena/browser/view/ERR16981134)
- [ERR16981118](https://www.ebi.ac.uk/ena/browser/view/ERR16981118)
- [ERR16981121](https://www.ebi.ac.uk/ena/browser/view/ERR16981121)

### D5. Reference phage libraries

*Bacillus* phages Adastra and SPO1 (hmU), a soil relative of Adastra, cultured *Acinetobacter* phages with Z, and an Indian sample with PurZ-encoding contigs

- [SRR28968994](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28968994)
- [PRJNA932315](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA932315)
- [SRR23373753](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373753)
- [SRR23373810](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373810)
- [SRR23373833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23373833)
- [SRR32578187](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32578187)
- [SRR12622056](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12622056)
- [SRR19546428](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19546428)
- [SRR37020607](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37020607)

### D6. Second species

Assembly from a Dutch biogas fermenter and sludge digester Tn5 libraries

- [ERR14964779](https://www.ebi.ac.uk/ena/browser/view/ERR14964779)
- [SRR11235434](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11235434)

### D7. Phage chimera sequencing run

Tn5 library holding a contig that joins a Z phage to a second phage

- [SRR25891146](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25891146)

### D8. Sri Lankan sewage nanopore run

Nanopore reads of sewage in which misreading rates at A and T were compared

- [SRR31851543](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31851543)

### D9. Algal Tn5 libraries

Tn5 libraries of one algal study, among them the dinoflagellate *Amphidinium carterae*

- [SRP228315](https://www.ncbi.nlm.nih.gov/sra/?term=SRP228315)
- [SRR14100002](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14100002)

### D10. Protein Data Bank

Known structures compared with models of the synthase and dUTPase-like enzyme

- [5JNH](https://www.rcsb.org/structure/5JNH)
- [5B6E](https://www.rcsb.org/structure/5B6E)
- [6AUJ](https://www.rcsb.org/structure/6AUJ)
- [1W2Y](https://www.rcsb.org/structure/1W2Y)

## References

1. Czernecki et al. 2021, Nature Communications. “How cyanophage S-2L rejects adenine and incorporates 2-aminoadenine to saturate hydrogen bonding in its DNA.” Showed that cyanophage S-2L’s PrimPol accepts both A and Z, while phage-encoded DatZ specifically hydrolyzes dATP to deoxyadenosine, sparing dZTP and thereby excluding adenine. [Link](https://doi.org/10.1038/s41467-021-22626-x)
2. Flodman et al. 2020, Frontiers in Microbiology. “In vitro Type II Restriction of Bacteriophage DNA With Modified Pyrimidines.” Nucleoside LC-MS analysis of *Bacillus* phage SP8 DNA confirmed 5-hydroxymethyldeoxyuridine replaced 100% of thymidine, alongside genome sequencing and restriction enzyme profiling. [Link](https://doi.org/10.3389/fmicb.2020.604618)
3. Kropinski et al. 2018, Viruses. “The Sequence of Two Bacteriophages with Hypermodified Bases Reveals Novel Phage-Host Interactions.” Genome sequencing of *Delftia* phage ΦW-14 and *Bacillus* phage SP-15, where about half of thymine is hypermodified, identified putative hydroxymethyluracil synthases resembling thymidylate synthases. [Link](https://doi.org/10.3390/v10050217)
4. Yang et al. 2026, Nucleic Acids Research. “Association studies of phage metagenomes from aquatic environment identify known and potentially new key players in the 2,6-diaminopurine biosynthesis pathway.” Enrichment of 2-aminoadenine phages from aquatic metagenomes identified 116 associated protein domains, recapitulating the dZ pathway and proposing new polymerases and nucleoside 2-deoxyribosyltransferase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13820954/)
5. Yang et al. 2026, Viruses. “Type II Restriction of 2-Aminoadenosine (dZ)-Modified DNA and Production of dZ-Modified Plasmid in *E. coli*.” Using Q5 polymerase and synthetic dZTP, PCR amplification of pBR322 fragments yielded DNA with 98.6% dZ incorporation by LC-MS, used to test 147 restriction enzymes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12944874/)
6. Danchin & Fang 2016, Microbial Biotechnology. “Unknown unknowns: essential genes in quest for function.” This perspective on unassigned essential genes of the minimal *Mycoplasma mycoides* JCVI-syn3.0 noted that *Escherichia coli* had thymine replaced by 5-chlorouracil and four noncanonical nucleotides polymerized *in vivo*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4993169/)
7. Cristofalo et al. 2019, Biophysical Journal. “Nanomechanics of Diaminopurine-Substituted DNA.” Replacing adenine with Z (2,6-diaminopurine) raised the melting temperature and bending stiffness of DNA in vitro, although it also favored conformations other than the usual B-form helix. [Link](https://doi.org/10.1016/j.bpj.2019.01.027)
8. Rae 1973, Proceedings of the National Academy of Sciences. “5-Hydroxymethyluracil in the DNA of a Dinoflagellate.” DNA of the dinoflagellate *Gyrodinium cohnii*, with hmU replacing about 37% of thymine, melted as though its G+C content were 35.6% rather than the actual 41.3%. [Link](https://doi.org/10.1073/pnas.70.4.1141)
9. Karpen and DeHaseth 2015, Biomolecules. “Base Flipping in Open Complex Formation at Bacterial Promoters.” In reviewed studies of bacterial promoter opening, the −11 adenine of the nontemplate strand flipped into a hydrophobic pocket, stacking against a tyrosine of the σ70 subunit. [Link](https://doi.org/10.3390/biom5020668)
10. Sokolova et al. 2017, Nucleic Acids Research. “A non-canonical multisubunit RNA polymerase encoded by the AR9 phage recognizes the template strand of its uracil-containing promoters.” In vitro, an RNA polymerase of phage AR9, whose DNA contains uracil, recognized the template strand of late promoters and required uracil rather than thymine at conserved positions. [Link](https://doi.org/10.1093/nar/gkx264)

## Related conjectures

- [28. A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine](../../01-genetic-codes/028-signs-of-modified-adenine-in-viral-dna/conjecture.md)
- [280. Some bacteria may use a homolog of phage PurZ to make 2-aminoadenine nucleotides for antiphage defense](../../01-genetic-codes/280-bacteria-may-make-z/conjecture.md)
- [255. Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA](../../01-genetic-codes/255-modified-cytosine-in-gut-phages/conjecture.md)
- [221. Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages](../../01-genetic-codes/221-a-nearly-guanine-free-dna-strand/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A wastewater phage may replace both adenine and thymine in its DNA with modified bases (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/27

---
id: 10
title: "Some soil protists may recode their mitochondrial RNA from U to G at hundreds of sites"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "DNA modification", "Organelles and symbiosis", "Soil", "RNA editing and modification", "Mitochondria", "Modified bases", "Protists", "Mitochondrial genomes", "U-to-G differences", "Template strand", "Cercozoa", "Uncultured soil and peat-bog protists; cercozoan amoeba Kraken", "Microbes", "Genes and RNA", "RNA reads", "DNA reads", "Genomes"]
related: [84, 97, 93, 5]
version: 7
released_at: "2026-12-17T16:18:46Z"
source: "https://conjectures.claude.com/genome-gazing/10"
---

# 10. Some soil protists may recode their mitochondrial RNA from U to G at hundreds of sites

## Teaser

Cells would have a previously unknown way to change the protein that a gene encodes.

## Significance if true

RNA editing can recode an mRNA by converting one base into another. Most known conversions add or remove amino groups, reactions that cannot turn U into G. If the conjecture is correct, U-to-G substitutions would predominate in the mitochondria of some soil and peat-bog protists, with the G made by a new kind of editing enzyme or specified by a nonstandard DNA base. Either way, cells would have a previously unknown means of changing what a gene encodes.

## Summary

Some protists edit their mitochondrial RNA heavily by converting A to inosine and C to U [1]. U-to-G conversion is much rarer, occurring at the 5′ ends of *Acanthamoeba* mitochondrial tRNAs [2], at one *Physarum* site [3], and occasionally in dinoflagellates [4][5]. However, a new analysis of public soil and peat sequences reveals uncultured protists whose mitochondrial RNA shows G instead of U at hundreds of sites where the DNA has T (Fig. 1a). In one soil sample, 386 of 387 RNA–DNA differences were of this type. The DNA also appears unusual at many such sites in nanopore sequencing, which is sensitive to nonstandard bases. In one run of Danish soil DNA, the template base opposite the T was miscalled in 73 of 170 readings, but the T itself was only rarely miscalled (Fig. 1c). These protists may thus recode their RNA from U to G, through an unidentified editing enzyme or a template base that is nonstandard at many sites.

![A T in mitochondrial DNA gives U in the RNA of a typical cell but G in some soil and peat protists, through a proposed editing enzyme or nonstandard template base, above bars showing that T-to-G far outnumbers other RNA-DNA differences in one soil sample and that nanopore reads often miscall the template base.](figures/figure.svg)

**Fig. 1.** Some soil and peat-bog protists may recode mitochondrial RNA from U to G. (a) Transcription typically yields U where the DNA coding strand has T, but these protists’ RNA shows G at hundreds of such positions (T-to-G sites), which would alter proteins. An unidentified editing enzyme or a nonstandard template base (A*) could be responsible. Solid lines mark observations, and dashed lines mark proposals, including an unconfirmed template A (A?). (b) In one forest soil sample, 386 of 387 RNA–DNA differences were T-to-G. (c) Nanopore sequencing can miscall nonstandard bases. In one run of Danish soil DNA, T-to-G sites were miscalled in 73 of 170 template-strand readings (43%, ten molecules) but in only 2 of 436 coding-strand readings (0.5%), where each reading is one base call at one site. Control PCR copies, which come from related protists and contain only standard bases, were miscalled in 2 of 76 readings (2.6%) at corresponding positions.

## Outcome

_None._

## Evidence

### E1. Public sequences from soil and peat-bog protists reveal hundreds of mitochondrial T-to-G sites, where the DNA has T but the RNA shows G.

When RNA contigs from peat were aligned to the mitochondrial DNA of one uncultured protist lineage, 432 of the 449 mismatches in contigs with at least 95% identity were T-to-G. Because different samples can contain different strains, raw RNA and DNA reads were then compared within one soil sample from Harvard Forest, and again nearly all differences (386 of 387) were T-to-G (Fig. 1b). At these sites, G appeared in at least 98% of both forward and reverse RNA reads but in only 0.9% of DNA reads. RNA from a related protist in one peat sample likewise showed G at its own T-to-G sites but not at other T positions used as controls, which argues against a sequencing artifact. Sparse RNA data extended the pattern to the cercozoan amoeba *Kraken*, in which 18 of 21 differences between RNA and DNA assemblies were T-to-G. Such sites occur in rRNAs, tRNAs, and mRNAs, and almost all of the substitutions in open reading frames were nonsynonymous (172 of 174 in peat). In a separate count, all 64 internal stop codons covered by RNA read as glutamate codons. These substitutions would therefore alter proteins and, unlike a variant genetic code [6], would do so through the RNA sequence itself.

**Limitations.** A sister strain or unsampled gene copy could encode the G, because the soil RNA and DNA were extracted separately. The T-to-G share of RNA–DNA differences dropped to 43–49% in Swedish peat when related strains were included.

- **Data:** Swedish peat assemblies (D1); Harvard Forest soil reads; Algal culture reads
- **Inputs:** 177 peat RNA libraries and 25 kb of one lineage’s mitochondrial DNA. For the second peat comparison, 342 of 372 Swedish peat assemblies. Raw DNA (SRR7093796) and RNA (SRR7540366) reads from one Harvard Forest soil incubation, paired by sample name. DNA (SRR23247664) and RNA (SRR30280426) reads from Stordalen Mire peat. *Kraken* reads detected in algal culture RCC7137 (PRJEB72149), with RNA from a second sample.
- **Method:** A custom program aligned RNA contigs to mitochondrial DNA, with every mismatch lowering the percent identity, and separate programs counted differences in raw reads. The second peat comparison used a 95% identity cutoff that was specified in advance. Sites in open reading frames came from a parallel count that did not penalize T-to-G mismatches. Another analysis used a 93% read-identity cutoff, which admits related strains. In each of 18 public samples, bases at the sites were counted on RNA and DNA fragments carrying the strain alleles of that sample’s DNA. DNA libraries were searched by k-mer for G-encoding sequences.
- **Outputs:** RNA-DNA differences by substitution type and identity cutoff. Share of RNA and DNA reads with G at the sites, by read direction. Codon change at each site in an open reading frame.

### E2. Nanopore reads from two laboratories often miscall the template strand at T-to-G sites, which points to an anomaly in the extracted DNA itself.

In existing nanopore reads of native DNA, base calls at T-to-G sites were compared between the two strands, because a nonstandard base can cause miscalls on the strand that carries it. In one run of Danish soil DNA, 73 of 170 calls on the template strand (ten molecules) differed from the expected A. On the coding strand, only 2 of 436 calls differed from the expected T (Fig. 2). This asymmetry recurred in other Danish soils and in mine-drainage DNA that a second laboratory had sequenced with a different pore type. In the mine-drainage DNA, whose T-to-G sites were inferred from a relative, 138 of 195 template-strand calls were wrong, far more than the 7.4 expected from sequence context (Fig. 2). By contrast, control PCR copies, which contain only standard bases and come from related protists, were rarely miscalled at the corresponding positions (2 of 76 calls from about eight molecules). Although these results do not identify the template base, they suggest that at many sites in the extracted DNA this base is not a standard A.

![Five bars show nanopore miscalls in 43% of template-strand calls against 0.5% of coding-strand calls in Danish soil, 71% against 3.8% expected in a second laboratory’s mine-drainage DNA, and 2.6% in control PCR copies.](figures/ev-nanopore-chart.svg)

**Fig. 2.** Nanopore reads of native protist DNA often miscall the template strand at T-to-G sites (T in DNA, G in RNA). A proposed nonstandard template base could cause miscalls. In one Danish soil run, 73 of 170 template-strand calls (ten molecules) were wrong, compared with 2 of 436 coding-strand calls. In mine-drainage DNA, whose sites were inferred from a relative, 138 of 195 template-strand calls were wrong, versus 7.4 expected from sequence context. In control PCR copies from related protists, which contain only standard bases, 2 of 76 calls at corresponding positions were wrong.

**Limitations.** The miscalls could reflect DNA damage during or after extraction. In one Danish run, though not in further soils, 5 of 20 template molecules appeared nearly normal at sites almost always recoded in other samples.

- **Data:** Danish soil nanopore reads; Second-laboratory nanopore run; PCR-amplified protist DNA
- **Inputs:** Nanopore reads from the first Danish soil run (ERR11630394), a second Danish run (ERR11523675), and eight more Danish soils and raised-bog samples sequenced by the first run’s laboratory (including ERR17627314). A mine-drainage run from a second laboratory (SRR33906692, R9.4.1 pore). PCR-amplified DNA of related protists. As a reference for ribonucleotide miscalls, M13 DNA with single ribonucleotides (PRJNA928310; runs SRR23241242, SRR23241243, SRR27195610, and SRR27195614; controls SRR23241244 and SRR27195613).
- **Method:** Each read crossing a site gave one base call, and miscalls were compared with a sequence-context error model. The main analysis of the first Danish run, unlike that of the second Danish run, was specified in advance. It used molecules at least 93% identical to the reference and 233 of the 259 specified sites, scored where most coding-strand reads had T. The wider analysis of that run used a separate site list and templates with eight or more calls. For the mine-drainage run, an identity cutoff of 85% was used, and the counts shown came from read pileups. PCR copies were scored where coding-sense reads had T.
- **Outputs:** Miscalls and total base calls for each strand and run. Miscalls expected from sequence context.

### E3. Short-read DNA data also single out the template strand, which some libraries lose or occasionally miscopy at T-to-G sites.

Short reads were sorted by strand of origin, because the polymerases used in library preparation could stall or make errors at a nonstandard base. In one library, the template strand was largely lost where T-to-G sites were dense, supplying only 2% of reads there but 47% far from the sites (Fig. 3a). In a library from Harvard Forest soil, this strand was instead miscopied, with errors in 59 of 2,187 base calls at the sites, compared with 5 of 2,461 for the coding strand (Fig. 3b). Unlike the changes in the RNA, these errors replaced T with A at least as often as with G. Both the loss and the miscopying fit an altered template A that usually still pairs with T. Such a base could nevertheless lead to G in the RNA in two ways. First, it could guide an editing enzyme, much as has been proposed for a DNA mark in *Physarum* [7], whose insertional editing requires the native template and its associated factors [8]. Second, mitochondrial RNA polymerase might treat the base as C and insert G directly, by analogy with human DNA polymerases, which can insert G or C opposite an oxidized A (8-oxoadenine) [9].

![Columns above drawings of the two DNA strands show that the template strand supplies 47% of one library’s reads far from T-to-G sites but 2% where sites are dense, and that a Harvard Forest soil library has errors in 59 of 2,187 template-strand base calls against 5 of 2,461 for the coding strand.](figures/ev-copies-chart.svg)

**Fig. 3.** Some short-read DNA libraries lose or occasionally miscopy the template strand at T-to-G sites, where protist mitochondrial DNA has T but RNA has G. Both patterns fit a proposed nonstandard base (A*) opposite the T. (a) In one library, the template strand supplies 47% of reads in control regions more than 200 nucleotides from sites but 2% where sites are dense. Site spacing is illustrative. (b) In a Harvard Forest soil library, errors at the sites affect 59 of 2,187 base calls (2.7%) from the template strand, compared with 5 of 2,461 (0.2%) from the control coding strand.

**Limitations.** RNA editing without any altered DNA base remains the leading single explanation. Direct insertion of G by RNA polymerase lacks support, because library polymerases inserted T at the sites 97% of the time.

- **Data:** Paired-end DNA library; Greenland soil DNA libraries; Relative species DNA reads
- **Inputs:** The first read of each pair in DNA library SRR8555700. The Harvard Forest DNA library, five Greenland soil libraries, and DNA libraries from other locations. DNA reads of related protists.
- **Method:** Each read’s strand of origin was inferred from its direction. The template strand’s share of reads was compared by site density and by distance from the sites (over 200 nucleotides counted as far), with controls matched in sequence over seven nucleotides. The observation of strand loss and the Harvard Forest count were exploratory. Tests of direct insertion sought G in DNA copies from a Greenland sister lineage, estimated the share of unaltered templates, and compared U retention in RNA at closely spaced and lone sites. The last two tests and the two tests of strand loss were specified in advance.
- **Outputs:** Ratio of template-strand to coding-strand copies in each library. Rate of bases other than T on each strand.

### E4. Sequence searches identify an AlkB-like gene family that tends to accompany T-to-G sites in the samples examined.

Sequences of the amoeba *Kraken*, which has T-to-G sites, contain an expanded family of about 80 genes for predicted mitochondrial proteins. These proteins combine HMG boxes with a fold weakly resembling that of the iron-dependent AlkB enzymes, which act on nucleic acid bases. Profile searches detected the family in samples of eight lineages that have T-to-G sites (one case is uncertain) but not in a control set of relatives, drawn from three genera, that appear to lack the sites. The proteins are therefore candidates for a role in producing the G in the RNA, and one hypothesis is that they act by altering the template base.

**Limitations.** Co-occurrence, mostly in mixed samples, does not show that these proteins act on T-to-G sites. The family also appeared in one relative without the sites and two soil samples that seemingly lack them.

- **Data:** *Kraken* reads from an algal culture; Multi-lineage sample data
- **Inputs:** *Kraken* reads detected in algal culture RCC7137. Samples of eight lineages with T-to-G sites, which in three lineages were inferred from DNA alone. Samples of the control relatives from three genera.
- **Method:** The family was discovered in *Kraken*. Each sample was then searched with the family’s sequence profile, and the matches were counted. One lineage was itself found through the family, and counts were not made for most of about ten further lineages. The scaling test and the tests to assign the genes to an organism were specified in advance.
- **Outputs:** Number of family genes in each lineage and genus.

## Validation

_None._

## Follow-ups

*If some soil and peat-bog protists recode their mitochondrial RNA from U to G…*

### Q1. Did U-to-G recoding spread by masking the mutations that oxidized guanine causes?

Unrepaired DNA damage may determine which kind of RNA editing a genome needs. Editing, once present, may let otherwise harmful mutations persist [10], and these protists’ internal stop codons, where covered by RNA, read as glutamate codons, as if recoding were undoing G-to-T changes. Oxidized guanine causes G-to-T mutations [11] in repair-deficient mice, and some nematodes and fungi have lost enzymes that counter this damage [12]. Finding similar losses in these protists, but not in nonrecoding relatives, could explain how a normally rare conversion reached hundreds of sites.

### Q2. Does recoding perpetuate itself, with recoded RNA guiding the modification of newly copied DNA?

Protein sequence written partly in DNA modifications would need its own means of inheritance. If modified template adenines specify the Gs, new template strands must be marked afresh, and pairing with recoded RNA would expose those adenines as A–G mismatches. RNA can guide DNA modification: it maintains some methylation [13] in plants and, in vitro, directs human RNA-editing enzymes to modify DNA adenines mismatched with C [14]. An answer could show whether transcripts, rather than site-specific proteins, specify where each generation recodes.

## Data sources

### D1. Swedish peat assemblies

Public assemblies of 246 RNA and 126 DNA peat libraries compared at mitochondrial sites

- [SRR9648364](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9648364)
- [SRR23214421](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23214421)

### D2. Harvard Forest soil

DNA and RNA runs of one soil incubation, paired by sample name

- [SRR7093796](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7093796)
- [SRR7540366](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7540366)

### D3. Stordalen Mire sample

DNA and RNA runs from one field sample, July 2015, 10–14 cm

- [SRR23247664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23247664)
- [SRR30280426](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280426)

### D4. Danish soil nanopore

Native nanopore reads of soil DNA containing a T-to-G lineage

- [ERR11630394](https://www.ebi.ac.uk/ena/browser/view/ERR11630394)
- [ERR11523675](https://www.ebi.ac.uk/ena/browser/view/ERR11523675)
- [ERR17627391](https://www.ebi.ac.uk/ena/browser/view/ERR17627391)
- [ERR17627314](https://www.ebi.ac.uk/ena/browser/view/ERR17627314)
- [ERR17627339](https://www.ebi.ac.uk/ena/browser/view/ERR17627339)
- [ERR17627315](https://www.ebi.ac.uk/ena/browser/view/ERR17627315)
- [ERR17627371](https://www.ebi.ac.uk/ena/browser/view/ERR17627371)
- [ERR17627398](https://www.ebi.ac.uk/ena/browser/view/ERR17627398)
- [ERR17627334](https://www.ebi.ac.uk/ena/browser/view/ERR17627334)
- [PRJEB58634](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB58634)
- [PRJEB114667](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB114667)

### D5. Second-laboratory nanopore

Native nanopore reads of acid mine drainage on an R9.4.1 pore from another laboratory

- [SRR33906692](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33906692)

### D6. Strand-share DNA library

Paired short DNA reads used to count template-strand share near sites

- [SRR8555700](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8555700)

## References

1. Yabuki et al. 2025, Microbes and Environments. “Massive RNA Editing in Ascetosporean Mitochondria.” Mitochondrial transcripts of two cultured paradinid ascetosporeans underwent extensive A-to-I and C-to-U editing of genes interrupted by in-frame stops, with no other substitution types observed. [Link](https://doi.org/10.1264/jsme2.me24070)
2. Lonergan & Gray 1993, Science. “Editing of Transfer RNAs in *Acanthamoeba castellanii* Mitochondria.” Mitochondrial tRNAs of *Acanthamoeba castellanii* carried posttranscriptional U-to-A, U-to-G, and A-to-G conversions in the acceptor stem that corrected mismatched base pairs. [Link](https://doi.org/10.1126/science.8430334)
3. Bundschuh et al. 2011, Nucleic Acids Research. “Complete characterization of the edited transcriptome of the mitochondrion of *Physarum polycephalum* using deep sequencing of RNA.” Among 1,333 editing events in *Physarum polycephalum* mitochondrial RNA, one was a U-to-G conversion. [Link](https://doi.org/10.1093/nar/gkr180)
4. Mungpakdee et al. 2014, Genome Biology and Evolution. “Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome.” Among at least 471 RNA edits in *Symbiodinium minutum* plastid minicircle transcripts, A-to-G dominated (55%), while U/G, G/U, and A/U transversions were very rare. [Link](https://doi.org/10.1093/gbe/evu109)
5. Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” Mapping nuclear RNA editing in *Symbiodinium microadriaticum* found all 12 substitution types, with T-to-G the rarest, about 20-fold less common than C-to-T. [Link](https://doi.org/10.1371/journal.pgen.1006619)
6. Macher et al. 2023, mBio. “Single-Cell Genomics Reveals the Divergent Mitochondrial Genomes of Retaria (Foraminifera and Radiolaria).” Alignments of radiolarian mitochondrial proteins indicated in-frame TGA and TAG encode tryptophan and tyrosine, while TAA occasionally encodes tyrosine but mainly terminates translation. [Link](https://doi.org/10.1128/mbio.00302-23)
7. Chen et al. 2012, PLoS Computational Biology. “Comparison of Insertional RNA Editing in Myxomycetes.” Comparing *Physarum* and *Didymium* editing sites found no conserved flanking motif and proposed that distant information places a DNA marker near sites directing co-transcriptional editing. [Link](https://doi.org/10.1371/journal.pcbi.1002400)
8. Byrne & Gott 2002, RNA. “Cotranscriptional editing of *Physarum* mitochondrial RNA requires local features of the native template.” Chimeric *Physarum* mitochondrial templates stayed edited at natural sites while deproteinized exogenous DNA did not, implicating unidentified template-associated factors and small local cis regions. [Link](https://doi.org/10.1017/s1355838202024081)
9. Servius et al. 2022, Journal of Biological Chemistry. “Rapid excision of oxidized adenine by human thymine DNA glycosylase.” Human thymine DNA glycosylase excised 8-oxoadenine far faster from G·oxoA than T·oxoA pairs, noting that polymerases insert dGTP or dCTP opposite oxoA and that oxoA halts RNA polymerase II. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9800633/)
10. Gray 2012, Biochemistry. “Evolutionary Origin of RNA Editing.” A review described a neutral model in which editing machinery exists before it is needed and then lets mutations persist that selection would otherwise purge. [Link](https://doi.org/10.1021/bi300419r)
11. Ohno et al. 2014, Scientific Reports. “8-oxoguanine causes spontaneous de novo germline mutations in mice.” Mice lacking MTH1, OGG1, and MUTYH accumulated 8-oxoguanine in the nuclear DNA of gonadal cells, and 99% of the germline mutations observed were G-to-T. [Link](https://doi.org/10.1038/srep04689)
12. Jansson et al. 2010, Genome Integrity. “Evolutionary loss of 8-oxo-G repair components among eukaryotes.” A survey of eukaryotes found that *Caenorhabditis* nematodes lacked homologs of all three 8-oxoguanine repair enzymes examined, and that fungi showed many patterns of retention and loss. [Link](https://doi.org/10.1186/2041-9414-1-12)
13. Burgess et al. 2022, The Plant Cell. “Ovule siRNAs methylate protein-coding genes in trans.” Small RNAs, known to maintain asymmetric DNA methylation at plant transposons, also triggered methylation of protein-coding genes in female tissue of *Brassica rapa*. [Link](https://doi.org/10.1093/plcell/koac197)
14. Zheng et al. 2017, Nucleic Acids Research. “DNA editing in DNA/RNA hybrids by adenosine deaminases that act on RNA.” Human ADAR enzymes deaminated DNA adenines in DNA–RNA hybrids, aided by A–C mismatches and an enzyme mutation, and guide RNAs directed editing to six sites in phage DNA. [Link](https://doi.org/10.1093/nar/gkx050)

## Related conjectures

- [84. Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA](../../02-gene-editors/084-repeat-proteins-and-rnadna-differences/conjecture.md)
- [97. Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria](../../03-splicing/097-dna-breaks-and-rna-editing/conjecture.md)
- [93. Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA](../../03-splicing/093-insertional-rna-editing-in-amoebae/conjecture.md)
- [5. Genes of the alga *Emiliania huxleyi* may carry a modified base mainly on their sense strand](../../01-genetic-codes/005-sense-strand-dna-mark/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some soil protists may recode their mitochondrial RNA from U to G at hundreds of sites (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/10

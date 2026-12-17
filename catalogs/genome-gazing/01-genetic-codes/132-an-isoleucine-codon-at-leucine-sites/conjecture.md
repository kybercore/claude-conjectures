---
id: 132
title: "Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Mobile elements", "Freshwater", "Genetic code and translation", "Mobile genetic elements", "Codon reassignment", "tRNA", "Plasmids", "Genetic code evolution", "Microbial genomics", "codon reassignment", "tRNA identity", "extrachromosomal elements", "Giant freshwater DNA elements of uncultured bacteria", "Microbes", "Genes and RNA", "Evolution", "Genomes", "RNA reads"]
related: [191, 200, 199, 63]
version: 1
released_at: "2026-12-17T16:20:14Z"
source: "https://conjectures.claude.com/genome-gazing/132"
---

# 132. Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine

## Teaser

A DNA element from Lake Mendota uses AUA mostly where homologous proteins have leucine, and it encodes a matching tRNA with features of leucine tRNAs.

## Significance if true

The genetic code is nearly universal, and bacteria rarely reassign a codon from one amino acid to another. If the conjecture is correct, some giant DNA elements carried by lake bacteria would be an exception, reading the isoleucine codon AUA mostly as leucine. By supplying a tRNA for this codon, such an element could bring the new meaning into a host whose genes still use AUA for isoleucine. Two genetic codes would then coexist in one cell.

## Summary

A codon can gain a new meaning when its tRNA is charged with a different amino acid [1][2][3]. Reassignment has been reported for stop codons in phages [4][5], some of which encode their own tRNAs for the new code [4][6] and are predicted to infect standard-code bacteria [4]. Reassignment has also been reported for arginine codons in bacteria [7][8] and predicted for a bacterial threonine codon [9][10]. Metagenomes from Lake Mendota now reveal a further candidate, the isoleucine codon AUA, in a circular, probably extrachromosomal DNA element of about 500 kb (Fig. 1a). This element uses AUA mostly where homologous proteins, including bacterial ones, have leucine. Of 96 AUA codons in conserved regions, 82 align with leucine and only 4 with isoleucine in a relative that almost never uses AUA (Fig. 1b). Four related lineages from other lakes share this bias. Moreover, transcribed genes of the Mendota element encode a tRNA whose anticodon matches AUA but whose structure has features of leucine tRNAs. The element and its AUA-using lake relatives may thus read this codon mostly as leucine (Fig. 1a, c).

![A host tRNA reads the codon AUA as isoleucine, while a leucine-like tRNA from a giant circular DNA element is proposed to read it mostly as leucine in the same lake bacterium, and bars show that the element’s AUA aligns mostly with leucine in a relative, unlike the control codon AUU, and that its tRNA shares a set of four bases with most short-armed leucine tRNAs but with none of 54 other tRNA(UAU).](figures/figure.svg)

**Fig. 1.** Some giant DNA elements may read the isoleucine codon AUA mostly as leucine. (a) A probably extrachromosomal element of about 500 kb from Lake Mendota encodes a tRNA(UAU) that matches AUA with its anticodon and has four leucine-type bases (A15, G21, U48, and A73; dots), whereas the element’s unidentified host presumably reads AUA as isoleucine. One bacterium may thus use two codes (host mRNA, left; element mRNA, right). Solid lines mark known or observed features, except the host’s presumed isoleucine reading, and dashed lines mark proposed ones. (b) In conserved regions, a nearly AUA-free relative has leucine at 82 of the element’s 96 AUA sites and isoleucine at 4. At 51 sites where the element uses the control isoleucine codon AUU, this relative has leucine at 6 and isoleucine at 30. (c) All four leucine-type bases occur in both of the element’s tRNA(UAU) genes and in 31 of 37 genes for short-armed leucine tRNAs, which lack a long variable arm, but in none of 54 control AUA-matching tRNA(UAU) genes from other genomes. Neither charging nor decoding has been measured.

## Outcome

_None._

## Evidence

### E1. Codon alignments show that the Lake Mendota element and four related lineages use AUA mostly where a relative with almost no AUA codons has leucine.

A distant relative of the Mendota element, from Lake Loclat, almost never uses AUA, so its protein sequences do not depend on how this codon is read. In conserved regions, this relative had leucine at 82 of the 96 sites where the element has AUA, and isoleucine at only 4 (Fig. 2). Four related lineages from other lakes showed the same bias. However, about 95% of the AUA codons are followed by G, suggesting an alternative to reassignment. The elements avoid the DNA sequence CTAG, which arises wherever G follows the leucine codon CUA, and mutation of CTAG to ATAG would place AUA at leucine sites even if AUA still encoded isoleucine. Three controls argue against this explanation. First, AUA was not rarer at the most conserved leucine sites, where isoleucine should be least tolerated. Second, mutation alone should create ATAG in every reading frame and between genes, yet the Mendota element had a large excess of in-frame ATAG (992 copies, compared with 2 in another nearly AUA-free relative), a smaller excess elsewhere inside genes (691 copies, compared with 318), and no excess between genes. Third, in 12 unrelated microbial lineages that also avoid CTAG, AUA followed by G aligned more often with isoleucine (41–59% of sites) than with leucine (10–22%; Fig. 2). These results favor reassignment of AUA over mutation alone.

![Under small generic gene-to-protein alignments, paired columns show that the Mendota element’s AUA aligns with leucine at 82 of 96 sites and with isoleucine at 4, whereas isoleucine leads at its AUU codons and at AUA followed by G in 12 unrelated CTAG-avoiding lineages.](figures/ev-relatives-chart.svg)

**Fig. 2.** The Mendota DNA element uses AUA mostly where a nearly AUA-free relative has leucine. Drawings show generic codon-to-residue alignments. In conserved regions (left), 82 of 96 AUA sites align with leucine and 4 with isoleucine, compared with 6 and 30 of 51 sites for the isoleucine control, AUU. Twelve unrelated microbial lineages that, like the element, avoid the sequence CTAG (right) test whether CTAG-to-ATAG mutation alone places AUA at leucine sites. These lineages’ AUA followed by G aligns with leucine in bacterial homologs at 10–22% of sites and with isoleucine at 41–59%. Upper bar segments span these ranges across lineages.

**Limitations.** Alignments disfavor but do not exclude mutation placing AUA at leucine sites without reassignment. A reassigned AUA should seldom replace isoleucine codons, yet one test found an AUC-to-AUA rate within the range of silent changes.

- **Data:** JGI IMG metagenomes; ENA/SRA sequencing runs; Logan assemblies
- **Inputs:** The Mendota element (about 500 kb, closed as a 519-kb circle in raw reads of run SRR27421332; about 450 kb in the fragments analyzed; JGI 3300042400, run SRR27420602). Two nearly AUA-free relatives from Lake Loclat (PRJEB38681), one of 440 kb for the alignments and one of 388 kb (ENA ERZ1426759) for the ATAG counts. AUA-using lineages from Lake Erie (JGI 3300008261), northeastern Germany (PRJEB47226), Rimov reservoir in Czechia (ERR12084903) and a Canadian lake (ERZ28593657). For the wider survey, Logan assemblies of 28 public runs from outside Lake Mendota. For the CTAG controls, Logan assemblies of 216 further runs, raw reads of relatives (ERR4221447, ERR4221778, ERR4210557, ERR11456087, ERR11530598, ERR11447917), seven GTDB genomes, contigs of four JGI metagenomes (3300020153, 3300031372, 3300044961, 3300050291), and homologs from 2,022 GTDB genomes.
- **Method:** A custom program built ungapped alignments of conserved regions between exact five-residue matches, with AUA masked. The codons AUU, AUC, CUN, and UUA and reversed protein sequences served as controls. For the AUU and CUU controls, sites where the relative had the same codon were not counted. The unrelated lineages had CTAG at 5% or less of its expected frequency, G after at least 60% of AUA codons, and no tRNA(UAU) gene detected by tRNAscan-SE. They were aligned with bacterial homologs of 50–70% identity. The tRNA(UAU) gene was also sought in the relatives’ raw reads and was used to select runs for the wider survey. The test of codon interchange among Mendota variants was specified in advance, as was the wider survey’s low-powered test (scored per run). The survey’s other test (scored per lineage) followed a pilot. A protein language model gave upper 95% bounds on the isoleucine share at 814 AUA sites of relatives. Trees were inferred with custom programs and IQ-TREE 3.1.3.
- **Outputs:** Aligned amino acid at each codon site, leucine and isoleucine counts per lineage, and branch support.

### E2. Homologous proteins from diverse bacteria also have leucine far more often than isoleucine where the Mendota element uses AUA.

For a comparison beyond its relatives, the Mendota element’s proteins were aligned with homologs from 2,022 bacterial genomes. Homologs with 50–70% amino acid identity had leucine at 60 of 74 AUA sites and isoleucine at only 2 (Fig. 3). A second set of 200 genomes gave a similar result at largely the same sites, with leucine at 39 of 53 AUA sites and isoleucine at only 1. This bias toward leucine distinguished AUA from the other isoleucine codons, AUC and AUU. At highly conserved sites in the larger set, AUA in its usual context (followed by G) aligned with leucine 35 times and never with isoleucine (Fig. 3). In the same context, AUC and AUU instead aligned more often with isoleucine (30 times) than with leucine (13 times). The bias also set the element apart from most neighboring microbes, because in core genes of microbes from the same water, AUA aligned with leucine about as rarely as AUC and AUU did (9.6% of AUA sites, compared with 9.0% of AUC and AUU sites). Likewise, isoleucine outnumbered leucine at AUA in all seven candidate host genera, including the leading candidate, *Limnocylindrus* (Chloroflexota). Together, these comparisons suggest that the element’s AUA codons are read mostly as leucine. Similar predictions for AUA were doubted in mitochondria [11][12] and listed without comment for five viral sequences [6] and one bacterial assembly [10].

![Beside an alignment in which the Mendota element’s AUA, isoleucine in the standard code, faces leucine in bacterial homologs, paired bars show leucine at 60 of 74 AUA sites and isoleucine at 2, and at highly conserved sites 35 against 0 for AUA but 13 against 30 for the control codons AUC and AUU.](figures/ev-homologues-chart.svg)

**Fig. 3.** Bacterial homologs mostly have leucine where the Mendota element, a giant DNA element, uses the isoleucine codon AUA. The left panel shows a generic alignment. At upper right, homologs of 50–70% amino acid identity have leucine at 60 of 74 AUA sites and isoleucine at 2. The lower right panel counts codons followed by G at highly conserved sites (at least 95% agreement among 10 or more bacterial classes). There, AUA aligns with leucine 35 times and never with isoleucine, whereas the isoleucine control (the element’s AUC and AUU codons) aligns with leucine 13 times and isoleucine 30 times.

**Limitations.** Protein alignments can mislead because leucine and isoleucine often replace each other. The main comparisons rest on few AUA sites, and three genes supplied most leucine sites in the smaller genome set.

- **Data:** GTDB genomes
- **Inputs:** Genes of the element’s 341-kb contig (843 AUA sites). A set of 2,022 bacterial genomes. A separate set of 200 genomes (GTDB release 232, one per genus) from Acidimicrobiia, Gaiellales, Gemmatimonadota, Burkholderiales, Verrucomicrobiota, and Nanopelagicales. Two Chloroflexota sets of 881 Limnocylindria and 300 other genomes. Core genes assembled from the same water as the element (9,869 AUA sites). For the host search, 27 hand-picked conserved proteins of the element, proteins of GTDB species representatives and IMG/VR v4.1, and more than 170,000 proteomes.
- **Method:** AUA was masked in all alignments. DIAMOND aligned the element’s proteins to the 2,022 genomes and the core genes to about 670 genomes, and each taxonomic class cast one vote at sites covered by at least three classes. In homologs of 40–70% identity from the 2,022 genomes, a site was counted as highly conserved if 10 or more classes covered it and at least 95% of them agreed. For the 200-genome and Chloroflexota sets, a custom Smith-Waterman program (BLOSUM62) aligned the element’s proteins to six-frame translations, and each site was assigned the commonest residue type among at least three genomes. The expected shares and the minimum of 100 sites per identity range were specified in advance. The exploratory host search used closest protein matches and gene trees (IQ-TREE 3.1.3, FastTree 2.2.0).
- **Outputs:** Aligned amino acid at each site, leucine and isoleucine shares per codon and identity range, and the closest bacterial class per conserved protein.

### E3. Gene sequences show that the Mendota element encodes a tRNA whose anticodon matches AUA but whose structure has features of leucine tRNAs.

The Mendota element has two genes for tRNA(UAU), whose anticodon is complementary to AUA. This anticodon does not ensure charging with isoleucine, as shown in *Lactobacillus plantarum* [13]. Nor does it preclude charging with leucine, because leucyl-tRNA synthetase, at least in *Escherichia coli*, ignores the anticodon and recognizes identity determinants elsewhere in the tRNA. Although the element’s tRNA is short-armed, lacking the long variable arm of most leucine tRNAs, it has all seven of the determinants examined, three of which distinguish leucine tRNAs from others. By contrast, none of 434 short-armed non-leucine tRNAs from 13 selected bacterial genomes had all seven (Fig. 4b). The element’s tRNA also resembles leucine tRNAs in its three-pair D stem and in the nucleotides A73, A15, U48, and G21 (Fig. 4a). These four nucleotides occurred together in 31 of 37 surveyed short-armed tRNAs with leucine anticodons (Fig. 4b), but only rarely in a wider survey of short-armed bacterial and viral tRNA(UAU) genes. Among the lake elements, the leucine-like tRNA(UAU) is associated with AUA use, as it was detected in all five AUA-using lineages but not in three relatives that almost never use AUA (two incompletely assembled). In raw reads, four kinds of nearly AUA-free relatives, all of one group, also lacked exact matches to this gene in at least one run each. By contrast, this type of gene was present in all nine runs (one by near matches) of three AUA-using lineages found in a further search. At least one of these three lineages is among the five above. Structure and distribution thus make this tRNA a candidate for reading AUA as leucine, as proposed for a leucine-charged nematode tRNA(UAU) [14][15].

![A cloverleaf marks the UAU anticodon and leucine-like features of the Mendota element’s tRNA (two genes), and bars show its four marked bases in 31 of 37 short-armed leucine tRNAs against 0 of 54 other tRNA(UAU) genes, and its seven leucine determinants together in 0 of 434 short-armed non-leucine tRNAs.](figures/ev-trna-chart.svg)

**Fig. 4.** The Mendota element’s tRNA matches the isoleucine codon AUA but resembles leucine tRNAs. (a) A generic cloverleaf marks the tRNA’s leucine-like features. (b) The four marked bases co-occur in both of the element’s genes for this tRNA, in 31 of 37 short-armed leucine tRNAs (lacking a long variable arm), and in none of 54 other tRNA(UAU) controls, although rare cases appeared in a wider survey. All seven examined leucine determinants, features recognized by *Escherichia coli* leucyl-tRNA synthetase, co-occur in both element genes but in none of 434 short-armed bacterial non-leucine tRNA controls, although some isoleucine tRNAs have six. Charging and decoding remain unmeasured.

**Limitations.** Leucine-like structure alone does not show that this tRNA carries leucine or reads AUA, and neither has been measured. In several viruses whose tRNA(UAU) also has leucine-like features, AUA instead aligns preferentially with isoleucine.

- **Data:** JGI IMG metagenomes; Public genome tRNA genes
- **Inputs:** Two tRNA(UAU) genes on a 45.7-kb contig of the Mendota element (JGI 3300042400), and tRNA genes of its AUA-using and nearly AUA-free relatives, including a 48-kb Canadian contig (IMG 3300045402). A panel of 16,914 tRNA genes from 392 public genomes, and 434 short-armed non-leucine tRNAs from 13 selected genomes. For the wider survey, 27,717 GTDB bacterial genomes (about two-thirds Actinomycetota) and IMG/VR v4.1.
- **Method:** Infernal (Rfam RF00005) and a custom program located tRNA genes, whose structural features were surveyed in exploratory analyses. The tRNA(UAU) locus was sampled in all five AUA-using lake lineages (the fifth in raw reads of run ERR12084903). The element’s tRNA and the 434 comparison tRNAs were scored for published determinants of the *E. coli* leucyl- and isoleucyl-tRNA synthetases. Amino acid specificity was predicted, with anticodons masked, by tRNAscan-SE models and three custom classifiers. For viruses whose tRNA(UAU) had A73, A15, U48, G21, and a three-pair D stem, residues at AUA sites were counted post hoc in homologs of 45–80% identity. The same features were noted post hoc in the tRNA(CAU) of T4-type phages, which in T4 accepts isoleucine [16].
- **Outputs:** Anticodon, variable-arm length, structural features, and identity determinants per tRNA gene, and presence of a tRNA(UAU) gene per lineage.

### E4. Lake Mendota metatranscriptomes show that the element produces mRNAs containing AUA and that its tRNA(UAU) genes are transcribed.

RNA assemblies from two days of sampling in Lake Mendota were searched for the element’s transcripts. Its flagellin mRNA was detected in 27 of the 28 assemblies, whereas none of 44 assemblies from two control lakes yielded any of the element’s transcripts. Across six of the element’s mRNAs, AUA was far more frequent than in other G+C-rich transcripts from Lake Mendota (8.2 compared with 0.6 per 1,000 codons). Even the nine genes detected most often in deeper assemblies did not avoid AUA (11.4 per 1,000 codons, compared with 7.9 across the element’s largest contig). This usage is consistent with efficient decoding of AUA. Transcripts of tRNA(UAU), the candidate for this decoding, were sought in the raw reads of 42 RNA runs that matched the element, most of them from Lake Mendota. Ten fragments from strand-specific runs spanned the anticodon, and nine of them came from the sense strand, indicating that the tRNA genes are transcribed.

**Limitations.** Transcripts do not reveal which amino acid is inserted at AUA. The tRNA(UAU) appeared only within longer, unprocessed RNA, at 1.8–3.2 times the read density of adjacent sequence rather than the expected fivefold.

- **Data:** JGI GEODES metatranscriptomes; Logan assemblies; SRA RNA runs
- **Inputs:** JGI GEODES RNA assemblies of 28 Lake Mendota samples and 44 control-lake samples. Deeper Logan assemblies of 104 public RNA runs, comprising 36 from Lake Mendota, 67 from the control lakes and one excluded as mislabeled (SRR6823694). For the tRNA search, raw reads of 42 RNA runs selected for matches to the element, mostly from Lake Mendota. Sixteen Lake Mendota RNA runs from 2020 (PRJNA758276). Mendota element contigs from 28 JGI DNA assemblies of the lake, the largest contig 341 kb (JGI 3300042400).
- **Method:** RNA assemblies were searched for exact 20-mers and 24-mers of the element with a custom program. A match required two 20-mers per contig, a cutoff chosen after a control with unrelated DNA but before RNA was examined. In-frame AUA was counted per 1,000 codons, anticodon-spanning fragments were counted by strand, and read density over the tRNA locus was measured across all 42 runs. The unrelated-DNA and control-lake tests were specified in advance, whereas the exclusion of the mislabeled run and the AUA count in the nine genes were post hoc.
- **Outputs:** Detection per gene and sample, AUA frequency per set of transcripts, anticodon-spanning fragments per strand, and read density across the tRNA locus.

## Validation

_None._

## Follow-ups

*If some giant DNA elements read the isoleucine codon AUA mostly as leucine…*

### Q1. Did the new code evolve because it masks mutations caused by DNA methylation at CTAG?

Changing the genetic code should damage proteins, yet here it may have protected them. Although the Mendota element lacks the intergenic ATAG excess expected from mutation alone, the elements avoid CTAG, and about 95% of the AUA codons precede G, as if CTAG-to-ATAG mutations kept changing leucine to isoleucine until a tRNA masked them. Methylation could be responsible: CTAG carries N4-methylcytosine [17] in the archaeon *Haloferax volcanii*, and one *Salmonella* system adding this mark raises C-to-A mutation about 500-fold [18] at its own targets. An answer might show that methylation can steer which codon changes meaning.

### Q2. Do the elements impose their code by disabling the host’s own AUA-reading tRNA?

Two genomes that share ribosomes may compete over the genetic code itself. In the yeast *Ascoidea asiatica*, a codon contested by serine and leucine tRNAs avoids conserved leucine sites [19], yet the Mendota element uses AUA at such sites, as if unopposed. The element might cleave its bacterial host’s rival tRNA or block TilS, the tRNA-modifying enzyme that enables AUA reading [20] in *Escherichia coli*. Either activity could explain why some elements almost never use AUA whereas others use it mostly at leucine sites.

## Data sources

### D1. Lake Mendota metagenome

JGI assembly of 8 Nov 2005 holding the element’s 341-kb and 45.7-kb contigs

- [3300042400](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300042400)
- [SRR27420602](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27420602)

### D2. Lake Loclat metagenome

Co-assembly of 44 Lake Loclat samples holding the 440-kb nearly AUA-free relative

- [PRJEB38681](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38681)
- [3300045730](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045730)
- [ERZ1426830](https://www.ebi.ac.uk/ena/browser/view/ERZ1426830)

### D3. Lake Erie metagenome

Western Basin sample of 2014 holding the 31 analyzed contigs of an AUA-using relative

- [3300008261](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008261)

### D4. Other lake relatives

Assemblies with two more nearly AUA-free relatives (Lake Mendota, 3300049596; Canada, 3300045402), a Mendota relative that rarely uses AUA (3300042291), and German, Czech, and Canadian AUA-using relatives

- [3300049596](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300049596)
- [3300045402](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045402)
- [ERR12084903](https://www.ebi.ac.uk/ena/browser/view/ERR12084903)
- [3300042291](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300042291)
- [PRJEB47226](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB47226)
- [ERZ28593657](https://www.ebi.ac.uk/ena/browser/view/ERZ28593657)

### D5. GTDB release r232

Public genomes behind the 200-genome homolog set and the host search

### D6. *Limnocylindrus* genomes

Public *Limnocylindrus* genomes used for the host search, including Lake Mendota MAGs

- [GCA_044341795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044341795.1/)
- [GCA_044236365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044236365.1/)
- [GCA_038914275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038914275.1/)
- [PRJNA1158976](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1158976)

### D7. Further genomes

Genomes of Bay et al. 2025 included in the wide searches

- [PMC12638822](https://pmc.ncbi.nlm.nih.gov/articles/PMC12638822/)

## References

1. Vargas-Rodriguez et al. 2021, Proceedings of the National Academy of Sciences. “Bacterial translation machinery for deliberate mistranslation of the genetic code.” Some duplicated, seemingly canonical bacterial aminoacyl-tRNA synthetases were repurposed for deliberate mistranslation, letting a single sense codon encode two amino acids. [Link](https://doi.org/10.1073/pnas.2110797118)
2. Mukai et al. 2017, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Identified bacterial allo-tRNAs, some of which inserted an amino acid set by their identity elements rather than their anticodon in *Escherichia coli*. Species with the anticodon UAU were the most abundant group, but none of six converted to amber suppressors supported translation, and two caused cell death. [Link](https://doi.org/10.1093/nar/gkw898)
3. Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” Engineered *Escherichia coli* reading two serine codons as leucine blocked viral infection, and synthetic genes relying on those codons for leucine could not function elsewhere. [Link](https://doi.org/10.1038/s41586-023-05824-z)
4. Borges et al. 2022, Nature Microbiology. “Widespread stop-codon recoding in bacteriophages may regulate translation of lytic genes.” Among 9,422 gut phage genomes, 473 were predicted to reassign TAG or TGA, mostly in phages predicted to infect standard-code bacteria, and suppressor tRNAs were found in 40% of TAG-recoded and 35% of TGA-to-tryptophan genomes. [Link](https://doi.org/10.1038/s41564-022-01128-6)
5. Peters et al. 2022, Nature Communications. “Experimental validation that human microbiome phages use alternative genetic coding.” Metaproteomics of human fecal samples detected glutamine at in-frame TAG codons in proteins of two crAss-like phages. [Link](https://doi.org/10.1038/s41467-022-32979-6)
6. Rozhoňová 2024, ETH Zurich doctoral thesis. “The genetic code and evolution.” A Codetta screen of 15.7 million IMG/VR sequences described eight stop-codon reassignments in viruses; its supplementary figure also lists 516 sense-codon calls, which were not examined. [Link](https://doi.org/10.3929/ethz-b-000706553)
7. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found five new sense reassignments, all of arginine codons (AGG, CGA, CGG), and reported none affecting AUA. [Link](https://doi.org/10.7554/elife.71402)
8. Kim et al. 2026, preprint. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Natural tRNAs read CGG as tryptophan in *Escherichia coli* cell-free translation, and proteomics of *Anaerococcus prevotii* detected tryptophan at six CGG codons and arginine at none. [Link](https://doi.org/10.64898/2026.11.10.764470)
9. Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” Alignments and tRNA features predicted that the threonine codon ACA encodes aspartate in a clade of uncultivated Acidimicrobiales bacteria. [Link](https://doi.org/10.1099/mgen.0.001896)
10. Melnykov 2026, Proceedings of the National Academy of Sciences. “Alternative genetic codes in bacteria and archaea identified with a fast k-mer–based algorithm.” A screen of prokaryotic assemblies predicted further sense-codon reassignments, including ACA as aspartate. Its per-assembly table lists AUA as leucine, without comment, for one of 3.1 million bacterial assemblies (GCA_963793415.1, a 3.2-Mb Solirubrobacterales genome from fjord sediment). [Link](https://doi.org/10.1073/pnas.2610659123) [Table](https://doi.org/10.5281/zenodo.20837797)
11. Noutahi et al. 2017, Bioinformatics. “CoreTracker: accurate codon reassignment prediction, applied to mitochondrial genomes.” An alignment-based method predicted AUA as leucine in some metazoan mitochondria, and the authors considered this call most likely a false positive. [Link](https://academic.oup.com/bioinformatics/article/33/21/3331/3892396)
12. Žihala & Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” One method predicted AUA as leucine in mitochondria of a few green algae, but the authors did not find a matching tRNA and favored methionine. [Link](https://doi.org/10.1093/gbe/evz210)
13. Tomikawa et al. 2018, The Journal of Biochemistry. “Characterization of redundant tRNAIles with CAU and UAU anticodons in *Lactobacillus plantarum*.” In *Lactobacillus plantarum*, TilS-modified tRNAIle2(LAU) was charged with isoleucine, whereas unmodified tRNAIle2(UAU) from the redundant UAU genes was not. [Link](https://pubmed.ncbi.nlm.nih.gov/29092074/)
14. Hamashima et al. 2012, Nucleic Acids Research. “Nematode-specific tRNAs that decode an alternative genetic code for leucine.” Nematode-specific tRNAs with the anticodons CCC and UAU were charged with leucine in vitro. [Link](https://doi.org/10.1093/nar/gkr1226)
15. Hamashima et al. 2015, PLoS ONE. “Analysis of Genetic Code Ambiguity Arising from Nematode-Specific Misacylated tRNAs.” Leucine-charging nematode tRNAs, which could in theory decode GGG and AUA as leucine, matured and reached the *C. elegans* cytoplasm, yet proteomics detected no Gly-to-Leu misincorporation at GGG codons under normal growth. [Link](https://doi.org/10.1371/journal.pone.0116981)
16. Albers & Czech 2016, Life. “Exploiting tRNAs to Boost Virulence.” A review table lists an isoleucine-accepting tRNA among those encoded by phage T4. [Link](https://doi.org/10.3390/life6010004)
17. Ouellette et al. 2015, Frontiers in Microbiology. “Genome-wide DNA methylation analysis of Haloferax volcanii H26 and identification of DNA methyltransferase related PD-(D/E)XK nuclease family protein HVO_A0006.” Genome-wide methylation analysis of the archaeon *Haloferax volcanii* found two modified motifs, one of them CTAG with N4-methylcytosine. [Link](https://doi.org/10.3389/fmicb.2015.00251)
18. Cherry 2021, mBio. “Extreme C-to-A Hypermutation at a Site of Cytosine-N4 Methylation.” A *Salmonella enterica* restriction-modification system raised C-to-A mutation about 500-fold at the cytosines it N4-methylated, whereas two other *Salmonella* N4 methyltransferases lacked such large effects. [Link](https://doi.org/10.1128/mbio.00172-21)
19. Mühlhausen et al. 2018, Current Biology. “Endogenous Stochastic Decoding of the CUG Codon by Competing Ser- and Leu-tRNAs in Ascoidea asiatica.” In the yeast *Ascoidea asiatica*, CUG encoded both serine and leucine and never occupied conserved sites for either, whereas related yeasts had lost one competing tRNA’s function. [Link](https://doi.org/10.1016/j.cub.2018.04.085)
20. Soma et al. 2003, Molecular Cell. “An RNA-Modifying Enzyme that Governs Both the Codon and Amino Acid Specificities of Isoleucine tRNA.” In *Escherichia coli* and *Bacillus subtilis*, the essential enzyme TilS formed lysidine, the anticodon modification that switches an isoleucine tRNA from reading AUG to AUA. [Link](https://doi.org/10.1016/s1097-2765%2803%2900346-0)

## Related conjectures

- [191. Some inovirus-like phages may use their own tRNA to read a serine codon as glycine](../../01-genetic-codes/191-sense-codon-reassignment-in-phages/conjecture.md)
- [200. Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin](../../01-genetic-codes/200-viral-trnas-with-an-extra-hairpin/conjecture.md)
- [199. Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate](../../01-genetic-codes/199-a-possible-codon-reassignment-in-archaea/conjecture.md)
- [63. Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases](../../01-genetic-codes/063-giant-bacterial-trnas/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/132

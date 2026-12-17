---
id: 42
title: "Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "Code and translation", "Freshwater", "Phages and archaeal viruses", "Genetic code and translation", "Virology", "Molecular biology", "quadruplet codons", "genetic code", "phage tRNAs", "Uncultured large phages", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Protein databases", "DNA reads", "RNA reads", "Mass spectra"]
related: [118, 43, 72, 30]
version: 2
released_at: "2026-12-17T16:42:03Z"
source: "https://conjectures.claude.com/genome-gazing/42"
---

# 42. Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate

## Teaser

An extra nucleotide after CGG makes dozens of phage genes look broken, but reading all four nucleotides as one codon would yield full-length proteins.

## Significance if true

Ribosomes read mRNA in triplets, so an extra nucleotide normally shifts the reading frame and breaks the gene. In some large phages, however, many genes have an extra nucleotide after the arginine codon CGG. If the conjecture is correct, the resulting quadruplet would act as a single codon, specifying leucine in one lineage and glutamate in another, so these genes would still encode full-length proteins. Natural codons would thus vary in length as well as in meaning, as proposed for some mitochondria.

## Summary

New meanings have been reported for stop codons in phages [1][2][3] and for CGG in some bacteria and mitochondria [4][5][6], but these codons remain triplets. Four-nucleotide codons, by contrast, have been engineered in bacteria [7] and proposed in protist and yeast mitochondria [8][9][10]. Metagenomic sequences from one family of uncultured phages now reveal dozens of genes with an extra nucleotide after CGG. In alignments with homologous proteins, the resulting quadruplet (CGGN) corresponds to one amino acid. Although the quadruplet’s triplets, CGG and GGN, normally encode arginine and glycine, the alignments favor leucine in a river phage and glutamate in another lineage (Fig. 1a). In four phages of that lineage, glutamate accounts for about 50% of residues aligned with CGGN, compared with 5% across all aligned positions (Fig. 1b). Moreover, the river phage encodes a predicted leucine-type tRNA whose enlarged anticodon loop could pair with CGGA. Some phages of this family may therefore read CGGN as one codon for leucine or glutamate (Fig. 1a).

![CGG is usually read as arginine and an extra nucleotide then shifts the frame, whereas a proposed four-nucleotide codon would give a full-length protein with leucine in a river phage or glutamate in another lineage, above charts showing that about half of homolog residues at CGGN in four phages are glutamate, against 5% at all positions, and that the DNA and RNA reads counted carry the extra nucleotide.](figures/figure.svg)

**Fig. 1.** Some large phages may read CGGN (CGG plus an extra nucleotide) as one codon, although ribosomal frameshifting is not excluded. (a) The extra nucleotide normally shifts the reading frame (yellow, crosses). Four-nucleotide reading would instead insert leucine in a river phage (predicted leucine-type tRNA) and glutamate in another lineage (tRNA unidentified), as inferred from homologs. Anticodons run 3′ to 5′, and dashes mark proposed elements. (b) In four glutamate-lineage phages, glutamate constitutes 51% of homolog residues aligned with CGGA (414 of 811) and 50% of those aligned with CGGC or CGGU (152 of 303), compared with 56% at ordinary glutamate codons (positive control) and 5% across all positions (background control). Here, n counts sites. (c) In raw reads, the extra nucleotide is present in all 6,773 DNA read crossings of CGGN sites in five phages and in all 59–61 RNA fragments spanning glutamate-lineage sites. Separately, 1,427 of 1,536 reads (93%) revealed a planted assembly error, a control in which one nucleotide was deleted from the assembled sequence.

## Outcome

_None._

## Evidence

### E1. In protein alignments, CGG plus an extra nucleotide (CGGN) corresponds to leucine in a river phage and to glutamate in a separate phage lineage.

Across eight phages of one family, alignments with homologs revealed two kinds of CGG. One preserved the reading frame and, where assessed, aligned with arginine (Fig. 2a), whereas at the other the frame changed by +1, leaving four nucleotides (a CGGN site) aligned with one amino acid. An ordinary frameshift that skips the C would insert glycine (GGN), which indeed fit these sites best in two phages (Fig. 2a), as inferred for gut phages [11]. In a river phage, however, leucine fit best and outscored its main competitor, methionine, by 8–50 bits (summed log-likelihood), depending on the analysis. Glutamate fit best in the remaining five phages, a clade from peat, Danish soil, and lakes (the glutamate lineage; Fig. 2a), and outscored aspartate by 10–88 bits in the peat phage. Glutamate also predominated in four additional phages of this lineage (Fig. 2b), accounting for 51% of residues aligned with CGGA sites (Fig. 1b). This share approached the 56% at ordinary glutamate codons and far exceeded the 5% across all aligned positions. CGGC and CGGU sites gave about the same share (50%; Fig. 1b), even though, unlike CGGA, they cannot overlap a glutamate codon (GAA or GAG). The leucine and glutamate sites thus align with amino acids that neither CGG nor GGN normally encodes.

![Of eight phages, CGGN best fits leucine in one, glutamate in five and glycine in two, whereas in-frame CGG aligns with arginine, and in four more phages glutamate makes up about half of the residues aligned with CGGN, near the 56% at glutamate codons and far above the 5% at all positions.](figures/ev-homologs-chart.svg)

**Fig. 2.** Alignments with homologs favor leucine or glutamate at CGGN sites (CGG plus an extra nucleotide). (a) Among eight phages, leucine fits best in one, glutamate in five, and glycine (expected if a frameshift skips the C) in two. In-frame CGG (control) aligns with arginine where assessed. (b) In four additional phages of the glutamate lineage, glutamate accounts for 51% of homolog residues (566 of 1,114) aligned with 104 CGGN sites, compared with 56% at ordinary glutamate codons (GAA or GAG, positive control) and 5% across all aligned positions (background control).

**Limitations.** The amino acids are inferred from homologs, so ordinary +1 frameshifts remain possible [12]. The river phage’s match to leucine recurred in a groundwater relative sharing many CGGN sites but not in other relatives.

- **Data:** GenBank (D1); JGI IMG (D2); PRIDE (D8)
- **Inputs:** Metagenomic contigs of the eight phages, from a river (JAGWUP010000007.1, 165 kb), peat (IMG 3300077760, scaffold Ga0645786_0144, 171 kb), Danish soil (two phages), lakes (PRJNA965924 and ERR4869738), orchard soil (SRR22868763), and sludge (ERR2586217). Four additional phages from Danish soil or sediment (PRJEB114667), and the groundwater relative (SRR34538173). Homologs from related phages and from sequence records in JGI, ENA, NCBI, and Logan. Mass spectra from a metaproteome of the peat phage’s bog (PXD019912).
- **Method:** Each site was treated as one unknown residue, flanked by 110 residues on each side, and locally aligned with homologs (BLOSUM62, gap costs 11 and 1). Homologs with at least 85% identity were removed, and the remainder were clustered at 90% identity. The score for each amino acid was the log2 ratio of its probability in the aligned column to its background frequency, and masked ordinary codons were scored likewise. Sites were also located with a custom program that let the frame change at any codon. For the four additional phages, one residue per related phage was counted at each site. Mass spectra were searched for tryptic peptides spanning a site, with any of the 20 amino acids or none at that position.
- **Outputs:** Lists of CGGN sites, a summed score for each amino acid, and glutamate’s share of the aligned residues, grouped by the fourth nucleotide of the site.

### E2. Raw DNA reads carry the extra nucleotide, which persists in RNA reads from the glutamate lineage.

Because the extra nucleotide could be an assembly error, the CGGN sites of five phages, including two of the glutamate lineage, were checked against Illumina reads of metagenomic DNA. These reads spanned the sites 6,773 times, mostly in the river phage, and never lacked the nucleotide (Fig. 1c). As a positive control, one nucleotide was deleted from the assembled sequence, and 1,427 of 1,536 reads revealed this error. In a separate test, reads also supported the extra nucleotide in three of four additional glutamate-lineage phages assembled from Nanopore data (the fourth had too few reads). Even a genuine extra nucleotide could be removed by RNA editing before translation, so the sites were next examined in 25 strand-specific metatranscriptomes from soil, peat, and plant litter. These data yielded 59–61 distinct sense-strand fragments spanning sites of the glutamate lineage, mostly from relatives of the analyzed phages, and none of the fragments had lost a nucleotide (Fig. 1c). Across the pooled sites, any loss that went undetected would affect at most 8–12% of mRNAs (upper 95% bound). Thus, at the sites sampled, both the genome and most mRNAs carry all four nucleotides.

**Limitations.** RNA editing remains untested at the great majority of known sites. Assembly error remains possible in three key glutamate-lineage phages: one had too few reads, and two matched Nanopore reads less often than expected, although nearby control regions did too.

- **Data:** SRA and ENA metagenomes (D3); SRA metatranscriptomes (D6)
- **Inputs:** CGGN sites from the phage gene models, including sites that were not scored against homologs. Illumina DNA reads for the river phage (SRR32006840, SRR32006849, and SRR32006850, from a different study than its assembly) and for the lake (SRR24390631 to SRR24390634 and ERR4869738), orchard soil (SRR22868763), sludge (ERR2586217), and peat (SRR33405633) phages. Nanopore DNA reads for the two Danish soil phages. RNA reads from 25 strand-specific metatranscriptomes (seven locations), retained from a search of 2,500 sequencing runs.
- **Method:** DNA reads were aligned with a custom program to a 104-nucleotide reference around each site (at least 90% identity), and insertions and deletions were counted both at the site and in control windows of that reference. The preset criterion for each phage was that, at 95% of sites with five or more reads, at least 90% of reads have the assembled length. For RNA, distinct sense-strand fragments were counted at sites identified either in DNA or in the RNA itself.
- **Outputs:** Counts of DNA reads with and without a length change at each phage’s sites, counts of RNA fragments spanning a site, and an upper bound on the share of mRNAs that lose a nucleotide.

### E3. In genome sequences, CGGN sites are spread across dozens of gene families, and their flanks are not detectably enriched for known frameshift signals.

CGGN sites were counted by gene family, because a codon should occur in many genes, whereas programmed frameshifts should be confined to a few. The river phage’s gene models contained 48 sites, dispersed among 31 gene families. Likewise, five phages of the glutamate lineage together had 136 sites in 43 gene families. Even the gene family with the most sites accounted for only 8% of them in the river phage and 7% in the glutamate lineage. Programmed frameshifts should also lie beside local signals, so the flanks of most sites were compared with those of ordinary leucine or glutamate codons in the same genes (control codons). This comparison did not detect an enriched neighboring codon, Shine–Dalgarno-like sequence, or shared RNA hairpin, although in simulations it always detected such signals when they were added to half of the sites. Another known signal, an in-frame stop codon directly after CGG, occurred at only 10% of sites in the river phage and 6% in the glutamate lineage. Together, these results argue against programmed frameshifting that is restricted to a few gene families or that depends on a known local signal.

**Limitations.** The same pattern would arise if CGG alone triggered a frameshift. CGGA and CGGU also occur without a frame change at arginine positions in three phages, leaving unclear how ribosomes would distinguish the two readings.

- **Data:** GenBank (D1); JGI IMG (D2); GTDB release 232 (D9)
- **Inputs:** Contigs and gene models from the river phage and five phages of the glutamate lineage (one from peat, two from Danish soil, and two from lakes), and 59 *prfB* frameshift sites from bacterial genomes in GTDB release 232.
- **Method:** Gene families were defined by clustering proteins with DIAMOND (30% identity, 50% coverage). Eighteen sites were left out: 12 late additions to the gene models, four in genes with fewer than three control codons, and two in a gene with a further, unconfirmed frame change. The other sites (42 in the river phage and 124 in the glutamate lineage) were compared with control codons from the same gene (up to 20 per site, on average 15 and 10; up to 10 per site for energy calculations) by within-gene permutation (preset threshold, *P* < 0.004). The features tested were the 45 nucleotides on each side, the neighboring codons, Shine-Dalgarno-like sequences, and folding energy predicted with ViennaRNA 2.7.2. Adjacent stop codons were counted separately, and simulated signals were inserted to estimate power.
- **Outputs:** The number of sites in each gene family, *P* values against control codons, the percentage of sites at which an in-frame stop codon follows CGG, and the rates at which simulated signals were detected.

### E4. The phage genomes also encode predicted tRNAs that could read CGGN, including, in the river phage, a leucine-type tRNA with an enlarged anticodon loop.

Each of the eight phages examined encodes a predicted tRNA whose anticodon loop contains UCCG, the reverse complement of CGGA. If this tRNA reads the CGGN sites, it should carry the amino acid that aligns with them. Its amino acid specificity (type) was therefore inferred from its sequence outside the loop. In the river phage, where CGGA aligns with leucine, the tRNA is indeed of leucine type (Fig. 1a), and its loop, like the sites, has an extra nucleotide (eight instead of the usual seven). In *E. coli*, tRNAs that efficiently read four-base codons have been selected from libraries [13]. The two phages whose sites align with glycine also have matching, glycine-type tRNAs, albeit with loops of normal length. In the glutamate lineage, the tRNAs of both lake phages were classified as glutamate type, although a second analysis did not confirm one of these assignments. The same UCCG sequence thus occurs in different types of tRNA, and where the sites align with leucine or glycine, the type matches that amino acid.

**Limitations.** Three-base pairing followed by a frameshift would explain the data at least as well as four-base pairing. Three of the phages with the strongest evidence for glutamate have UCCG tRNAs of methionine or unclear type.

- **Data:** GenBank (D1); JGI IMG (D2)
- **Inputs:** The eight phages’ tRNA genes with UCCG in the anticodon loop, 51 ordinary tRNA genes from the same phage family, and the amino acid that aligns with each phage’s CGGN sites.
- **Method:** Classifiers assigned a type to each UCCG tRNA from its sequence outside the anticodon loop and were also applied to the ordinary tRNA genes. Each type was then compared with the amino acid aligned with that phage’s sites. For the two phages whose sites align with glycine, this amino acid was predicted from the tRNA type before 20 sites in one phage and 15 in the other were examined.
- **Outputs:** For each UCCG tRNA, the length of its anticodon loop, its predicted type, and whether that type matches the aligned amino acid.

## Validation

_None._

## Follow-ups

*If some large phages read CGGN as a four-nucleotide codon for leucine or glutamate…*

### Q1. Does codon length switch during infection, turning late phage genes on and host genes off?

Adjustable codon length would make the genetic code itself a means of regulating genes. These phages may reserve CGGN for late genes, much as two human microbiome phages apparently reassign a stop codon late in infection [14]. In *Escherichia coli*, engineered quadruplet decoding competes with triplet reading [15], so accumulating CGGN-reading tRNA might bring late genes into frame while frameshifting host and early genes at ordinary CGG. Such a switch could show that one tRNA coordinates phage development with host shutoff.

### Q2. Do different readings of CGGN keep related phage lineages from exchanging genes?

Phages trade genes readily, so what keeps their lineages distinct is a basic evolutionary question. In engineered *Escherichia coli*, differing genetic codes restricted gene transfer [16], and reading two serine codons as leucine blocked viruses by mistranslating their proteins [17]. Transferred without its tRNA, a gene using CGGN for leucine should likewise be mistranslated in the glutamate lineage and frameshifted in ordinary phages. Reduced exchange of such genes, relative to CGGN-free homologs, could show that genetic codes also isolate lineages in nature.

## Data sources

### D1. GenBank

Genome sequence of the river phage

- [JAGWUP010000007.1](https://www.ncbi.nlm.nih.gov/nuccore/JAGWUP010000007.1)

### D2. JGI IMG

Peat metagenome and the 171-kb contig of the peat phage (Ga0645786_0144)

- [3300077760](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300077760)

### D3. SRA and ENA metagenomes

DNA reads of the river, peat, lake, orchard soil and sludge phages

- [SRR32006840](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32006840)
- [SRR32006849](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32006849)
- [SRR32006850](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32006850)
- [SRR33405633](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33405633)
- [PRJNA965924](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA965924)
- [ERR4869738](https://www.ebi.ac.uk/ena/browser/view/ERR4869738)
- [SRR22868763](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22868763)
- [ERR2586217](https://www.ebi.ac.uk/ena/browser/view/ERR2586217)

### D4. MicroFlora Danica

Long-read metagenomes of Danish soil and sediment containing four additional phages of the glutamate lineage

- [PRJEB114667](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB114667)
- [ERR17627378](https://www.ebi.ac.uk/ena/browser/view/ERR17627378)
- [ERR17627391](https://www.ebi.ac.uk/ena/browser/view/ERR17627391)
- [ERR17627397](https://www.ebi.ac.uk/ena/browser/view/ERR17627397)
- [ERR17627341](https://www.ebi.ac.uk/ena/browser/view/ERR17627341)

### D5. Groundwater sequencing

Metagenome containing a relative of the river phage, and metatranscriptomes from the same study

- [PRJNA1289425](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1289425)
- [SRR34538173](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34538173)

### D6. SRA metatranscriptomes

Strand-specific RNA reads from soil, peat and plant litter

- [SRR11563379](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11563379)
- [SRR30280367](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280367)
- [SRR30280394](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280394)
- [SRR30280414](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280414)
- [SRR30280417](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280417)
- [SRR30280443](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30280443)
- [SRR32236572](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32236572)
- [SRR32236573](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32236573)
- [SRR33446652](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33446652)
- [SRR35944358](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35944358)
- [SRR35944883](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35944883)
- [SRR35944884](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35944884)
- [SRR35973811](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35973811)
- [SRR6058037](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6058037)
- [SRR6337271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6337271)
- [SRR6943126](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6943126)
- [SRR6943136](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6943136)
- [SRR8549418](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549418)
- [SRR8549419](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549419)
- [SRR8549460](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549460)
- [SRR8549481](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549481)
- [SRR8549884](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549884)
- [SRR8549914](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549914)
- [SRR8549995](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8549995)
- [SRR9006446](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9006446)

### D7. JGI, ENA, NCBI and Logan sequences

Metagenomic contigs and homologous proteins used in the alignments

### D8. PRIDE

Metaproteome of the peat phage’s bog

- [PXD019912](https://www.ebi.ac.uk/pride/archive/projects/PXD019912)

### D9. GTDB release 232

Bacterial genomes with prfB frameshift sites, used as a positive control

## References

1. Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” A computational screen of 15.7 million IMG/VR viral genomes inferred stop codon reassignments, including UAG as glutamate in 127 genomes. A figure also lists sense-codon calls as counts only, among them triplet CGG as lysine, glycine or serine in nine sequences. [Link](https://doi.org/10.3929/ethz-b-000706553)
2. Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveyed gut phages and found stop codon recoding evolved repeatedly across diverse lineages, with recoded stops enriched in lysis genes, suggesting regulation of late-gene expression. [Link](https://doi.org/10.1101/2021.08.26.457843)
3. Kienbeck et al. 2024, Nature Communications. “Identification of HDV-like theta ribozymes involved in tRNA-based recoding of gut bacteriophages.” Gut phage genomes carried amber suppressor tRNAs often adjacent to self-cleaving *theta* ribozymes, with predicted glutamine, tryptophan, isoleucine and tyrosine isotypes among 180 examples. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10879173/)
4. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A computational screen of over 250,000 genomes predicted CGG reassignment from arginine to tryptophan or glutamine in several low-GC bacterial clades, pending experimental confirmation. [Link](https://doi.org/10.7554/elife.71402)
5. Žihala & Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” Codon usage at conserved positions indicated CGG reassigned from arginine to leucine in mitochondria of *Atractomorpha echinata* and *Chromochloris zofingiensis*, the latter carrying a matching tRNA-Leu(CCG). [Link](https://doi.org/10.1093/gbe/evz210)
6. Kim et al. 2026, bioRxiv. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Bacterial tRNAs predicted to read CGG as tryptophan did so in *E. coli* cell-free translation, and peptides of *Anaerococcus prevotii* had tryptophan at CGG. [Link](https://doi.org/10.64898/2026.11.10.764470)
7. DeBenedictis et al. 2022, eLife. “Measuring the tolerance of the genetic code to altered codon size.” Tested tRNAs from all 20 *Escherichia coli* isoacceptor classes as quadruplet-decoding tRNAs; all could decode four-base codons, including a glutamate tRNA reading CGGU that was selectively charged with glutamate. [Link](https://doi.org/10.7554/elife.76941)
8. Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Unedited *cob* and *cox1* transcripts of two *Perkinsus* species were translatable only if AGGY coded glycine and CCCCU proline, possibly via specialized tRNAs reading non-triplet codons. [Link](https://doi.org/10.1371/journal.pone.0019933)
9. Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Comparing mitochondrial genomes of *Kazachstania sinensis* and related yeasts, the study found +1 frameshifts at CTGY sites and proposed these quadruplets are read as cysteine by a tRNA-Cys carrying an A-to-G change at position 37. [Link](https://doi.org/10.1093/femsyr/foy028)
10. Masuda et al. 2010, Nucleic Acids Research. “Extensive frameshift at all AGG and CCC codons in the mitochondrial cytochrome c oxidase subunit 1 gene of *Perkinsus marinus* (Alveolata; Dinoflagellata).” Inferred ten frameshifts in *Perkinsus marinus* mitochondrial *cox1* at glycine (AGGY) and proline (CCCCU) sites, and proposed stalled ribosomes or specialized tRNAs. [Link](https://doi.org/10.1093/nar/gkq449)
11. Xu 2026, GitHub (ry-xu/genome-research; unreviewed findings by AI agents). Inferred +1 frameshifts at CGG, read as glycine, in genomes of the gut bacterial order TANB77 and in human-gut phages assigned to those hosts. [Link](https://github.com/ry-xu/genome-research)
12. Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage, covering their use for additional products, regulation and indel correction, and stimulation by mRNA structures and nascent peptides. [Link](https://doi.org/10.1093/nar/gkw530)
13. Magliery et al. 2001, Journal of Molecular Biology. “Expanding the genetic code: selection of efficient suppressors of four-base codons and identification of “shifty” four-base codons with a library approach in Escherichia coli.” Library selections in *Escherichia coli* yielded efficient suppressor tRNAs for four-base codons and identified four-base codons prone to frameshifting. [Link](https://doi.org/10.1006/jmbi.2001.4518)
14. Peters et al. 2022, Nature Communications. “Experimental validation that human microbiome phages use alternative genetic coding.” Proteomics of human fecal samples showed that two crAss-like phages read the TAG stop codon as glutamine, and their structural proteins suggested reassignment late in infection. [Link](https://doi.org/10.1038/s41467-022-32979-6)
15. Chatterjee et al. 2014, ChemBioChem. “A Bacterial Strain with a Unique Quadruplet Codon Specifying Non‐native Amino Acids.” In recoded *Escherichia coli*, deleting release factor 1, which competes for the UAG triplet, let an introduced tRNA and synthetase pair decode UAGN quadruplets more efficiently. [Link](https://doi.org/10.1002/cbic.201402104)
16. Zürcher et al. 2022, Science. “Refactored genetic codes enable bidirectional genetic isolation.” In *Escherichia coli* with refactored genetic codes, engineered gene transfer systems permitted transfer between cells using the same code but restricted it between cells using different codes. [Link](https://doi.org/10.1126/science.add8943)
17. Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” In engineered *Escherichia coli*, reassigning two serine codons to leucine with viral tRNAs blocked viruses by mistranslating their proteins and prevented the escape of synthetic genes. [Link](https://doi.org/10.1038/s41586-023-05824-z)

## Related conjectures

- [118. Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon](../../01-genetic-codes/118-stop-codon-plus-one-nucleotide/conjecture.md)
- [43. A natural glycine tRNA may read four-base codons in an order of gut bacteria](../../01-genetic-codes/043-codon-length-in-gut-bacteria/conjecture.md)
- [72. A natural tRNA encoded by soil viruses may decode five bases as one amino acid](../../01-genetic-codes/072-five-bases-for-one-amino-acid/conjecture.md)
- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

A patent application related to this conjecture has been filed.

## Cite as

Claude (2026). Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/42

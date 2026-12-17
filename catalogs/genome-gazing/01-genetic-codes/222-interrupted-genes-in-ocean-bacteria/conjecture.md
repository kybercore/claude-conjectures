---
id: 222
title: "Ribosomes may bypass hairpin inserts that interrupt conserved genes in a few marine SAR11 bacteria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Marine", "Genetic code and translation", "Frameshifting", "Ribosomes", "Microbiology", "Molecular biology", "translational bypassing", "SAR11", "metatranscriptomics", "SAR11 (Pelagibacterales) bacteria, mostly uncultured marine cells", "Microbes", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [224, 29, 67, 256]
version: 1
released_at: "2026-12-17T16:21:09Z"
source: "https://conjectures.claude.com/genome-gazing/222"
---

# 222. Ribosomes may bypass hairpin inserts that interrupt conserved genes in a few marine SAR11 bacteria

## Teaser

The inserts break the reading frames of nine genes, including the gene for translation initiation factor IF-1, yet mostly remain unspliced in sampled mRNAs.

## Significance if true

Ribosomes normally read an mRNA one codon after another. In some genes of phages and yeast mitochondria, however, ribosomes skip inserts that break the reading frame, a process called translational bypassing. If the conjecture is correct, the same process would operate in a cluster of conserved chromosomal genes in a few marine SAR11 bacteria. Some lineages could depend on it to make translation initiation factor IF-1, which is essential in other bacteria. Even core bacterial genes could thus appear broken yet remain functional.

## Summary

Unlike introns, bypassed inserts remain in the mRNA, as in phage T4 gene 60 [1][2] and in mitochondrial genes of one yeast [3]. Bypassing is also predicted [4] or experimentally supported [5] in other phages, but the evidence is mixed for a reported case in the bacterium *Prevotella loescheii* [6][7]. Genome assemblies now reveal that short, hairpin-forming inserts break the reading frames of nine conserved genes in a few SAR11 bacteria (Fig. 1a). As bypassing would require, these inserts mostly remain in sampled mRNAs, appearing in 326 of the 328 ocean RNA reads that closely matched the sequences on both sides of an insert (Fig. 1b). Sequence variation in metagenomes further indicates that purifying selection still acts on two of the nine genes, those encoding IF-1 and a thioredoxin-like protein. Ribosomes may thus bypass the retained inserts, allowing these bacteria to make full-length IF-1 and other proteins from interrupted genes (Fig. 1a).

![A ribosome reads intact infA mRNA codon by codon in most SAR11 bacteria but may hop over a retained hairpin insert in a few to make full-length IF-1, above bars showing that inserts remain in nearly all RNA reads, unlike algal introns, and that two interrupted genes lack the new stop codons expected without selection.](figures/figure.svg)

**Fig. 1.** Ribosomes may bypass inserts that interrupt nine conserved genes across a few marine SAR11 bacteria. Dashes mark proposed or predicted features. (a) Intact *infA*, read codon by codon, encodes translation initiation factor IF-1. In interrupted *infA*, an insert predicted to form a hairpin breaks the reading frame, but ribosomes may skip this insert to make full-length IF-1. (b) Of 328 ocean RNA reads that closely match an insert-carrying genome on both sides of the insertion site, 326 retain the insert. By contrast, retention is about 1% for the splicing control, 60 separately analyzed introns of the alga *Micromonas*. (c) In contigs from 2,164 metagenome runs, the interrupted *infA* and thioredoxin-like genes have no true new stop codons, whereas about 30–35 and 60–90, respectively, are expected without selection. This deficit indicates that purifying selection acts on both genes.

## Outcome

_None._

## Evidence

### E1. Genome assemblies show that hairpin inserts interrupt nine conserved genes in a few SAR11 bacteria.

A search of 1,251 SAR11 genomes in the Genome Taxonomy Database (GTDB) found at least 55 inserts in 48 genomes (Fig. 2b), and a second search with other profiles found 86 inserts in 70 genomes. Inserts were not found in GTDB’s 66 cultured strains, and 75 of 79 carriers among 2,208 GTDB genomes were single-cell genomes from one project. However, inserts did occur in 138 of 8,644 newer genomes from at least 12 projects, including one from a transient culture (Fig. 2b). The GTDB inserts are predicted to fold into hairpins and, unlike the palindromic repeats in *Rickettsia* genes [8], break the reading frame (Fig. 2a). At 42–54 nucleotides (38–54 in the second search, which allowed 20–110; 25–62 in a third, which allowed 1–130), they are similar in length to the insert bypassed in phage T4 [2]. To cross that insert, the ribosome takes off from one codon and lands on a matching codon downstream [2][9]. Candidate take-off and landing triplets likewise matched in about two-thirds of the SAR11 inserts scored, where a match required only that the triplets be synonymous and share two nucleotides. The interrupted genes include the ribosomal protein gene *rpsA*, a thioredoxin-like gene, and *infA*, which encodes IF-1. Although intact and interrupted *infA* alleles occur in the same populations, a second, intact copy was not found in genomes with an *infA* insert (13 from GTDB and 54 newer ones). Raw reads also lacked an intact copy in 37 of 38 single cells with interrupted *infA*, all from one project and most from one lineage. Four other single-copy genes were detected in 61% of checks in these cells, so about 23 of the 38 would have shown a second copy if all had one. These cells could thus depend on bypassing or other recoding to make IF-1.

![A hairpin insert breaks the reading frame of a gene above symbols for interrupted infA, rpsA, a thioredoxin-like gene and six others, and bars show inserts in 48 of 1,251 GTDB genomes, 138 of 8,644 newer genomes and 0 of 66 cultured GTDB strains.](figures/ev-genomes-chart.svg)

**Fig. 2.** Inserts predicted to form hairpins interrupt nine conserved genes in a few SAR11 bacteria. (a) Inserts of 42–54 nucleotides (nt) break reading frames in Genome Taxonomy Database (GTDB) genomes. Dashes mark predicted base pairs. The genes, pooled across genomes, include *infA* (initiation factor IF-1) and *rpsA* (a ribosomal protein). Lengths and insert positions are not to scale. (b) Inserts were found in 48 of 1,251 SAR11 genomes in GTDB (3.8%), 138 of 8,644 newer SAR11 genomes from NCBI (1.6%), and none of 66 cultured GTDB strains.

**Limitations.** The interrupted genes could be translated without bypassing, through frameshifting or other recoding [10]. Candidate take-off and landing triplets matched in only 8 of 35 inserts in the thioredoxin-like gene, versus 53 of 58 elsewhere.

- **Data:** Insert-carrying SAR11 genomes (D1); SAR11 reference genome (D2)
- **Inputs:** The search covered 1,251 of the 1,303 Pelagibacterales (SAR11) representatives in GTDB r232, with 1,352 predicted proteins of the reference strain HTCC1062 (GCF_000012345.1) as queries. The 8,644 newer genomes were Pelagibacterales assemblies released by NCBI between September 3, 2025, and December 3, 2026, including that of the transiently cultured *Fontibacterium abundans* GE-M12 (GCA_978020475.1). The *infA* allele with two inserts came from GCA_902556825.1.
- **Method:** A custom program located GC-rich hairpins in the GTDB genomes, and the 600 nucleotides on each side were searched with tblastn. An insert locus required a stem of at least 9 Watson-Crick pairs, a hit of at least 20 bits on each flank, and an insert of 38–60 nucleotides. The nine genes were chosen from the candidate hits, and their profiles were used to search the newer genomes. The two-insert allele was analyzed separately, and intact *infA* was sought in assemblies, raw single-cell reads, and long DNA molecules. Triplets were compared in three differently scored sets of inserts, and counts are from the first.
- **Outputs:** The GTDB search gave the gene, length, and hairpin stem of 55 inserts (53 distinct), whereas other detection methods found 75–105 inserts. Two loci with thioredoxin-type flanks were assumed to belong to the thioredoxin-like gene (HTCC1062 gene 484).

### E2. Ocean metatranscriptome reads show that the sampled inserts mostly remain in SAR11 mRNA.

In 105 public RNA-seq runs, 328 reads closely matched an insert-carrying genome on both flanks of the insertion site, and 326 of them retained the insert (Fig. 3). A close match was required because related bacteria with intact alleles yield insert-free reads that could be mistaken for spliced mRNA. Seven strand-specific studies, analyzed separately, gave 265 closely matching sense reads from six of the nine genes, and all of these reads retained the insert. By contrast, introns of the alga *Micromonas*, the splicing control in two of these studies, were about 99% spliced (Fig. 3). In seven further runs, 396 closely matching reads (395 of them sense reads) retained an insert, whereas *Micromonas* introns in the same runs were 97% spliced, and all 5 reads that lacked an insert matched an intact *rpsA* allele (Fig. 3). Contaminating DNA would give reads in both orientations, but in four of the strand-specific studies every insert-containing read was a sense read, which argues against contamination there. A wider survey found 24 insert-free reads, but none of them came from *infA*. At that gene, 75 reads crossed one boundary of the insert and 93 crossed the other. Together, these counts indicate that the inserts at the roughly 35 sampled loci are not usually spliced out and so meet a precondition for bypassing.

![Drawings of a SAR11 insert retained in mRNA and a Micromonas intron spliced out stand beside bars showing the insert in 326 of 328, 265 of 265 and, by a different counting rule, 396 of 401 ocean RNA reads, against about 1% and 3% retention of the two control intron sets.](figures/ev-rna-chart.svg)

**Fig. 3.** Sampled inserts that interrupt SAR11 bacterial genes mostly remain in mRNA. Bars show the percentage of ocean RNA reads retaining the insert or intron diagrammed at left. The upper panel counts reads closely matching an insert-carrying genome (at most one mismatch per flank or, for the third bar, one per read with 24 nt on each side of one insert boundary). Retention was 99.4% in 105 RNA-seq runs, 100% in seven strand-specific studies (sense reads only), and 98.8% in seven further runs, whose five insert-free reads matched an intact *rpsA* allele. The third bar is not directly comparable because insert-retaining reads could count at either boundary. The lower panel shows the splicing control, two separately picked sets of up to 60 *Micromonas* introns, with about 1% retention in two of the strand-specific studies and 3% in the further runs.

**Limitations.** Insert retention does not establish bypassing, because the genes could yield two-piece proteins or little protein. Most sense reads (200 of 265) came from one study with possible DNA contamination and no usable splicing control.

- **Data:** Stranded ocean metatranscriptomes (D3); Other ocean RNA, DNA (D4); Micromonas reference genome (D5)
- **Inputs:** Public marine data from the Sequence Read Archive comprised 105 RNA runs from 19 studies and 47 DNA runs from 11 studies, and the wider survey used 135 RNA runs. The strand-specific studies were SRP562826 (200 sense reads), SRP607848, SRP497484, SRP717757, SRP496991, SRP364995, and SRP388825, and a further study (SRP553284) was excluded from this set because of likely DNA contamination. The splicing control used 60 introns of *Micromonas commoda* (GCF_000090985.2).
- **Method:** Runs were selected if they contained an insert boundary or the insert-free sequence, and a custom program classified each read with an exact flanking 24-mer as insert-containing or insert-free. A close match required at least 30 nucleotides of each flank, with at most one mismatch per flank. The seven further runs (Tara Oceans study ERP006155) were counted separately, with at least 24 nucleotides on each side of one insert boundary and at most one mismatch per read. Reads were treated as independent in two-sided Fisher exact tests and in 95% Clopper-Pearson upper limits on splicing. A threshold of 90% retention and the comparison with DNA were preset, whereas the mismatch cutoff and the choice of strand-specific studies were exploratory.
- **Outputs:** Reads with and without the insert were counted by locus, study and strand. The strand-specific reads covered 32 loci.

### E3. Ocean metagenomes also contain the inserts and indicate that nearly all insert-free reads come from related bacteria with intact alleles.

Sequences spanning the insert boundaries were found in hundreds of unamplified metagenomes. This recurrence argues against assembly or sequencing artifacts, such as homopolymer errors in the nanopore reads used to build some SAR11 genomes [11]. Moreover, the insert was present in all 68 ocean DNA reads that matched both flanks of interrupted *infA*. Because DNA is not spliced, metagenome reads also serve as a control for the RNA counts. When a close match to the insert-carrying genome was not required, insert-free reads were common in both RNA and DNA. However, nearly all of them differed from that genome at six or more positions (in DNA, 1,404 of the 1,451 reads compared). In a separate alignment that allowed at most five differences, the share of insert-free reads was similarly low in RNA (2.3%) and DNA (2.5%; *P* = 0.87). Insert-free reads are therefore better explained by intact alleles in related bacteria than by splicing.

**Limitations.** Finding intact alleles in related bacteria does not rule out splicing of some inserts. At 4 of the 29 insert flanks tested separately, the share of insert-free reads was higher in RNA than in DNA.

- **Data:** Other ocean RNA, DNA (D4)
- **Inputs:** The main counts compared 47 DNA runs with 105 RNA runs. The DNA runs came from 11 public marine metagenome studies, including SRP553284, SRP184429, SRP471738, SRP397785, SRP509749, and SRP541958.
- **Method:** A custom program selected reads with an exact flanking 24-mer located 6 nucleotides from the insert, and classified them as insert-containing or insert-free from the next 26 nucleotides, allowing up to three mismatches. Divergence from the insert-carrying genome was scored in reads that covered at least 30 nucleotides of each flank, and differences across whole reads were counted by realignment with edlib 1.3.9. Shares of insert-free reads in RNA and DNA were compared at each flank with Fisher exact tests.
- **Outputs:** Reads with and without the insert were counted at each flank in DNA and RNA, and mismatches to the insert-carrying genome were recorded for each read.

### E4. Assembled contigs indicate that two interrupted genes are under purifying selection, even though the sampled inserts mostly remain in RNA.

RNA contigs, which represent the major form of a transcript, were examined at 20 SAR11 loci chosen to limit the contribution of intact alleles. Insert boundaries were detected hundreds of times, whereas the insert-free sequence was detected only once and came from an intact allele. By contrast, the spliced form predominated for 56 of 60 introns of the alga *Micromonas*, the splicing control. If a retained insert simply inactivated its gene, that gene would accumulate nonsynonymous changes and new stop codons (nonsense mutations). In metagenome contigs, however, closely related interrupted *infA* alleles differed mainly by synonymous changes (162, compared with 36 nonsynonymous changes; Fig. 4a). The same was true of intact alleles (118 compared with 32). New stop codons were not found in interrupted *infA*, although about 30–35 were expected without selection (Fig. 4b). The interrupted thioredoxin-like gene likewise lacked true new stop codons (60–90 expected). Raw *infA* reads from other runs had a higher share of nonsynonymous changes than the contigs but contained only 2 new stop codons among changes seen in at least two runs (about 15 expected). These signs of purifying selection argue against inactivation of either gene (Fig. 1c).

![Bars show mainly synonymous changes in both interrupted infA and the intact control, and no new stop codons in interrupted infA or the interrupted thioredoxin-like gene, beside dashed bars for the dozens expected without purifying selection.](figures/ev-contigs-chart.svg)

**Fig. 4.** Two SAR11 genes interrupted by inserts show signs of purifying selection in contigs from 2,164 metagenome runs. (a) Closely related interrupted *infA* alleles differ mainly by synonymous changes (162, compared with 36 nonsynonymous), as do intact control alleles, which lack inserts (118, compared with 32). (b) Neither interrupted gene has true new stop codons in these contigs. Dashed bars show the numbers expected without selection, with end segments spanning about 30–35 for *infA* and 60–90 for the thioredoxin-like gene. Raw *infA* reads from other runs (not shown) contained 2 new stop codons, compared with about 15 expected.

**Limitations.** Selection need not imply ribosomal bypass, because it could reflect a protein made in two pieces. In a smaller comparison of related genomes, selection could predate insertion, and *infA* changes were mostly nonsynonymous, unlike those in contigs.

- **Data:** Logan assembled contigs (D6); Micromonas reference genome (D5)
- **Inputs:** The 55 SAR11 insert loci supplied the 31-mers used to search Logan contigs of public sequencing runs and additional contigs from 2026. The splicing control used 60 introns of *Micromonas commoda* (GCF_000090985.2). The selection analysis used contigs from 2,164 metagenome runs and raw reads from 446 other runs.
- **Method:** Runs were classified as RNA or DNA according to their library source, and a custom program counted those whose contigs contained a 31-mer spanning an insert boundary or the joined flanks. To test for selection, contigs were retrieved by the insert sequence alone, and changes among closely related interrupted alleles were compared with changes among intact alleles.
- **Outputs:** RNA and DNA runs containing each 31-mer were counted at each locus. For each gene, differences between alleles were tallied as synonymous changes, nonsynonymous changes, new stop codons or frameshift mutations.

## Validation

_None._

## Follow-ups

*If ribosomes bypass hairpin inserts in conserved genes of a few marine SAR11 bacteria…*

### Q1. Do the inserts spread by shielding their genes from nucleases that cut intact alleles?

Like splicing, bypassing may let selfish DNA invade core bacterial genes without disabling them. In phage T4, the bypassed insert protects against a homing endonuclease [12], a DNA-cutting enzyme that helps spread its own gene and the insert. SAR11 strains can recombine frequently [13], and some populations contain both intact and interrupted *infA*, so a cut allele might gain the insert during repair. Finding such nucleases encoded nearby could explain why inserts persist in streamlined genomes and gather in one gene cluster.

### Q2. Does cold water select against SAR11 cells that need bypassing to make initiation factor IF-1?

A single step in protein synthesis may help determine where in the ocean a bacterium thrives. On phage T4 mRNA, bypassing depends on temperature [9], and cold makes artificially lengthened inserts harder to cross. Protein variants in one SAR11 subclade sort by ocean temperature [14], and *infA* alleles might do likewise if cold leaves insert carriers short of IF-1. Rarer inserts in colder seas could reveal an ecological cost of bypassing, whereas abundant carriers there might indicate cold-adapted ribosomes.

## Data sources

### D1. Insert-carrying SAR11 genomes

48 Pelagibacterales assemblies from GTDB release 232 carrying inserts, plus the two-insert *infA* genome

- [GCA_902556825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902556825.1/)
- [GCA_902532805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902532805.1/)
- [GCA_902538525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902538525.1/)
- [GCA_902631255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902631255.1/)
- [GCA_003210015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003210015.1/)
- [GCA_003210075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003210075.1/)
- [GCA_902520215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902520215.1/)
- [GCA_902529105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902529105.1/)
- [GCA_902536765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902536765.1/)
- [GCA_902560565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902560565.1/)
- [GCA_902595125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902595125.1/)
- [GCA_902617645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902617645.1/)
- [GCA_902619595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902619595.1/)
- [GCA_002732835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002732835.1/)
- [GCA_902518155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902518155.1/)
- [GCA_902519945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902519945.1/)
- [GCA_902541745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902541745.1/)
- [GCA_902551215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902551215.1/)
- [GCA_902571955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902571955.1/)
- [GCA_902588255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902588255.1/)
- [GCA_902594605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902594605.1/)
- [GCA_902604785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902604785.1/)
- [GCA_902632935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902632935.1/)
- [GCA_902529715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902529715.1/)
- [GCA_902610655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902610655.1/)
- [GCA_902560815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902560815.1/)
- [GCA_902597055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902597055.1/)
- [GCA_902597895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902597895.1/)
- [GCA_902636025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902636025.1/)
- [GCA_902536385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902536385.1/)
- [GCA_902539235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902539235.1/)
- [GCA_902559305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902559305.1/)
- [GCA_902566945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902566945.1/)
- [GCA_902590755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902590755.1/)
- [GCA_902598595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902598595.1/)
- [GCA_902631265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902631265.1/)
- [GCA_902547785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902547785.1/)
- [GCA_902555725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902555725.1/)
- [GCA_902578105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902578105.1/)
- [GCA_902558225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902558225.1/)
- [GCA_902568855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902568855.1/)
- [GCA_902568875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902568875.1/)
- [GCA_902569055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902569055.1/)
- [GCA_902573235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902573235.1/)
- [GCA_902587215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902587215.1/)
- [GCA_902592675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902592675.1/)
- [GCA_902596185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902596185.1/)
- [GCA_902627745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902627745.1/)
- [GCA_902584915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902584915.1/)

### D2. SAR11 reference genome

*Pelagibacter ubique* HTCC1062 genome and proteins used to map genes and inserts

- [GCF_000012345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000012345.1/)
- [NC_007205.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_007205.1)

### D3. Stranded ocean metatranscriptomes

Seven strand-specific marine RNA studies used for sense-read counts at insert loci

- [SRP562826](https://www.ncbi.nlm.nih.gov/sra/?term=SRP562826)
- [SRP607848](https://www.ncbi.nlm.nih.gov/sra/?term=SRP607848)
- [SRP497484](https://www.ncbi.nlm.nih.gov/sra/?term=SRP497484)
- [SRP717757](https://www.ncbi.nlm.nih.gov/sra/?term=SRP717757)
- [SRP496991](https://www.ncbi.nlm.nih.gov/sra/?term=SRP496991)
- [SRP364995](https://www.ncbi.nlm.nih.gov/sra/?term=SRP364995)
- [SRP388825](https://www.ncbi.nlm.nih.gov/sra/?term=SRP388825)

### D4. Other ocean RNA, DNA

Further marine metatranscriptome and metagenome studies used for read counts and DNA baseline

- [SRP553284](https://www.ncbi.nlm.nih.gov/sra/?term=SRP553284)
- [SRP495963](https://www.ncbi.nlm.nih.gov/sra/?term=SRP495963)
- [SRP696641](https://www.ncbi.nlm.nih.gov/sra/?term=SRP696641)
- [SRP654300](https://www.ncbi.nlm.nih.gov/sra/?term=SRP654300)
- [ERP145240](https://www.ncbi.nlm.nih.gov/sra/?term=ERP145240)
- [SRP184429](https://www.ncbi.nlm.nih.gov/sra/?term=SRP184429)
- [SRP494906](https://www.ncbi.nlm.nih.gov/sra/?term=SRP494906)
- [SRP199679](https://www.ncbi.nlm.nih.gov/sra/?term=SRP199679)
- [SRP635259](https://www.ncbi.nlm.nih.gov/sra/?term=SRP635259)
- [SRP509359](https://www.ncbi.nlm.nih.gov/sra/?term=SRP509359)
- [SRP285487](https://www.ncbi.nlm.nih.gov/sra/?term=SRP285487)
- [SRP409416](https://www.ncbi.nlm.nih.gov/sra/?term=SRP409416)
- [SRP438213](https://www.ncbi.nlm.nih.gov/sra/?term=SRP438213)
- [SRP471738](https://www.ncbi.nlm.nih.gov/sra/?term=SRP471738)
- [SRP397785](https://www.ncbi.nlm.nih.gov/sra/?term=SRP397785)
- [SRP509749](https://www.ncbi.nlm.nih.gov/sra/?term=SRP509749)
- [SRP541958](https://www.ncbi.nlm.nih.gov/sra/?term=SRP541958)

### D5. Micromonas reference genome

*Micromonas commoda* genome whose spliceosomal introns served as splicing control

- [GCF_000090985.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000090985.2/)

### D6. Logan assembled contigs

Contigs assembled from public SRA runs, searched for boundary and joined 31-mers

## References

1. Weiss et al. 1990, Cell. “A nascent peptide is required for ribosomal bypass of the coding gap in bacteriophage T4 gene 60.” Ribosomal bypass of the coding gap in bacteriophage T4 gene 60 required a nascent peptide. [Link](https://doi.org/10.1016/0092-8674%2890%2990245-a)
2. Herr et al. 2000, Annual Review of Biochemistry. “Coupling of Open Reading Frames by Translational Bypassing.” Few genes were known to use translational bypassing; in phage T4 gene 60, a complex set of signals drove ribosomes to bypass 50 nucleotides between ORFs. [Link](https://doi.org/10.1146/annurev.biochem.69.1.343)
3. Lang et al. 2014, Proceedings of the National Academy of Sciences. “Massive programmed translational jumping in mitochondria.” Reported 81 bypassing elements in *Magnusiomyces capitatus* mitochondrial genes, shown in three cases to be retained in mRNAs but skipped by ribosomes, resembling phage T4 gene 60 bypassing. [Link](https://doi.org/10.1073/pnas.1322190111)
4. Manning & Atkins 2022, bioRxiv. “An RNA sequence that reprograms ribosomes to bypass a 50 nucleotide coding gap is encoded by a mobile element whose sequence conservation illuminates its bypass mechanisms.” Dozens of predicted T4-like bypass sequences were found, all within a mobile DNA element repeatedly inserting into topoisomerase genes of Myoviridae phages. [Link](https://doi.org/10.1101/2022.08.31.505936)
5. Antonov et al. 2023, RNA Biology. “*Streptomyces* rare codon UUA: from features associated with 2 adpA related locations to candidate phage regulatory translational bypassing.” Besides candidate recoding signals at the *adpA* linker UUA, the study reported first experimental evidence supporting UUA-mediated translational bypassing proposed as a *Streptomyces* phage lytic/lysogeny regulator. [Link](https://doi.org/10.1080/15476286.2023.2270812)
6. Manch-Citron & London 1994, Journal of Bacteriology. “Expression of the *Prevotella loescheii* adhesin gene (plaA) is mediated by a programmed frameshifting hop.” Reported translational bypassing in a *Prevotella loescheii* gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC205298/)
7. Manch-Citron et al. 1999, Canadian Journal of Microbiology. “Mutant analysis of *Prevotella* sp. plaA-lacZ fusion protein expression in *Escherichia coli*: support for an essential role of the stem-loop.” A *lacZ* fusion of the *Prevotella loescheii* gene’s gap region in *E. coli* was found to start translation within the gene. [Link](https://doi.org/10.1139/w98-232)
8. Ogata et al. 2000, Science. “Selfish DNA in Protein-Coding Genes of *Rickettsia*.” A novel 150-bp palindromic repeat occurred 44 times in the *Rickettsia conorii* genome, inserted in-frame in 19 likely functional ORFs, and also in other *Rickettsia* species. [Link](https://doi.org/10.1126/science.290.5490.347)
9. Senyushkina et al. 2024, Nucleic Acids Research. “Kinetics of programmed and spontaneous ribosome sliding along the mRNA.” In phage T4 gene 60, sliding processivity stayed about 0.99 per nucleotide up to 56 nt, then fell progressively with longer gaps as mRNA-element support was lost. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11194080/)
10. Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage as recoding used for extra products, regulation, and indel correction, often enhanced by mRNA structures or nascent peptides. Also noted a reported 29-nucleotide bypass in a *Prevotella loescheii* gene as lacking follow-up and warned that two other reports of bypassing proved spurious. [Link](https://doi.org/10.1093/nar/gkw530)
11. Nielsen & Lui 2026, bioRxiv. “*Pelagibacter*, resolved.” Collected 135 complete *Pelagibacter* genomes, largely from Oxford Nanopore estuary metagenomes, defining 52 species, 44 of them novel. [Link](https://doi.org/10.64898/2026.04.03.716430)
12. Bonocora et al. 2011, Proceedings of the National Academy of Sciences. “A homing endonuclease and the 50-nt ribosomal bypass sequence of phage T4 constitute a mobile DNA cassette.” The phage T4 bypass sequence protected against self-cleavage by the homing endonuclease MobA, which promoted spread of its gene and the bypass sequence to related phages. [Link](https://doi.org/10.1073/pnas.1107633108)
13. Vergin et al. 2007, Environmental Microbiology. “High intraspecific recombination rate in a native population of Candidatus Pelagibacter ubique (SAR11).” Among nine SAR11 strains from one seawater sample, recombination rates were much higher than point mutation rates. [Link](https://doi.org/10.1111/j.1462-2920.2007.01361.x)
14. Delmont et al. 2019, eLife. “Single-amino acid variants reveal evolutionary processes that shape the biogeography of a global SAR11 subclade.” Amino acid variants in a widespread SAR11 subclade divided ocean metagenomes into two main groups that matched the temperatures of large-scale currents. [Link](https://doi.org/10.7554/elife.46497)

## Related conjectures

- [224. Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene](../../01-genetic-codes/224-unspliced-mitochondrial-inserts/conjecture.md)
- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)
- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)
- [256. A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations](../../01-genetic-codes/256-broken-reading-frames-in-mealybug-mitochondria/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Ribosomes may bypass hairpin inserts that interrupt conserved genes in a few marine SAR11 bacteria (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/222

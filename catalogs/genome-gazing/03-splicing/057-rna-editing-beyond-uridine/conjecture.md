---
id: 57
title: "An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "RNA-guided systems", "Organelles and symbiosis", "CRISPR", "RNA editing and modification", "Mitochondria", "Protists", "RNA biology", "Protistology", "Kinetoplastids", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads"]
related: [24, 97, 93, 84]
version: 1
released_at: "2026-12-17T16:19:24Z"
source: "https://conjectures.claude.com/genome-gazing/57"
---

# 57. An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs

## Teaser

Several mRNAs of this trypanosome relative contain hundreds of apparent guanosines that their genes lack, and the number added per site is nearly always even.

## Significance if true

In trypanosomes and other kinetoplastid protists, many mitochondrial genes lack part of their coding sequence, which is supplied after transcription by RNA editing. This editing is directed by guide RNAs and has long been thought to insert and delete only uridine. If the conjecture is correct, one uncultured kinetoplastid would be an exception, completing its mRNAs with guanosine or inosine as well. A conserved RNA editing system could thus evolve to insert a new kind of nucleotide.

## Summary

Some protists insert guanosine (G) into mitochondrial RNA [1][2], and in a relative of kinetoplastids, six apparent G additions were judged more likely to be inosine, which is sequenced as G [3]. In kinetoplastids themselves, the only known insertions are of uridine (U) [4][5][6]. However, public RNA data now show that mRNAs of an uncultured kinetoplastid from fish tanks also gain nucleotides read as G (Fig. 1a). Part of its *cox1* mRNA contains 324 such nucleotides that are absent from the gene, which was sequenced from other samples. Across five mRNAs, 221 of the 222 sites that gain G receive an even number of G residues, whereas fewer than half of U gains are even. In a marine strain of this organism, editing proceeds from 3′ to 5′, as in trypanosomes, and yields mRNAs complementary to candidate guide RNA genes. Thus, in addition to U, this kinetoplastid may insert G or inosine, nearly always in even numbers per site.

![An mRNA editing site gains only U in a typical kinetoplastid but U and two G in a fish-tank kinetoplastid, drawn below as guanosine or inosine in a dashed box, above bars showing 324 G and 546 U added to cox1 mRNA, with no added G found in a relative, and even gains at nearly all G-gaining sites but fewer than half of U-gaining sites.](figures/figure.svg)

**Fig. 1.** An uncultured kinetoplastid from fish tanks may insert guanosine (G) or inosine, as well as uridine (U), into mitochondrial mRNA. (a) At an example editing site (the interval between consecutive A or C residues), a typical kinetoplastid inserts only U, whereas the fish-tank kinetoplastid also appears to insert G or inosine, which is sequenced as G. Arrows show RNA editing. Solid lines mark observed features, and dashed lines mark proposed ones. (b) Compared with its gene, which was sequenced from other samples, a 1,349-nucleotide region of the fish-tank kinetoplastid's *cox1* mRNA gained 324 G (or inosine) and 546 U. No added G was found in the control, *Cruzella marina*, a typical relative that edits with U alone. (c) Across five mRNAs, 221 of 222 G-gaining sites received an even number of G, whereas 169 of 393 U-gaining sites received an even number of U. About 50% of gains would be even by chance.

## Outcome

_None._

## Evidence

### E1. DNA and RNA assemblies indicate that five mitochondrial mRNAs of a fish-tank kinetoplastid gain G (or inosine) as well as U.

A survey of public data found about 370 kinetoplastid mRNA segments edited with U alone, whereas the *cox1* mRNA of an uncultured fish-tank kinetoplastid had gained both U and G. A 1,349-nucleotide region of this mRNA, assembled as two contigs, matched the gene at all 290 A and C residues. Between these residues, the region had gained 324 G and 546 U, without losing any G (Fig. 1b). The added G did not appear to be gene-encoded, because it was absent from 173 *cox1* DNA fragments. In a 31-mer search of assemblies from about 37 million public runs, none of the 46 DNA runs that contained the gene contained edited sequence. At conserved *cox1* codons, reading the added nucleotide as G gave the amino acid of related kinetoplastids in 39 of 47 cases, compared with at most 2 for A, C, or U. Apparent G can also arise when an encoded A is deaminated to inosine, as presumed in another kinetoplastid’s rRNA [7], but every A in the *cox1* region was unchanged. The comparison with DNA also covered four more genes (*cob*, *nad1*, *nad5*, and *nad7*) and other strains of this lineage, including a marine strain. Pooled over strains, the mRNAs of these four genes had gained 759 G and lost none. By contrast, the same comparison did not find added G in *Cruzella marina*, a relative that edits with U alone. Another relative, from forest soil, probably does add G, because its edited *cox1* mRNA contained 141 G that its unedited RNA lacked. Together, these results suggest that the fish-tank kinetoplastid inserts a nucleotide other than U (Fig. 1a).

**Limitations.** Sequencing alone cannot firmly distinguish inserted G from inserted A rapidly deaminated to inosine. DNA and RNA mostly came from different samples; matched-sample DNA, which also lacked the added G, gave only 13 fragments.

- **Data:** Public environmental RNA runs; Fish-tank RNA runs (D1); *cox1* protein sequences
- **Inputs:** Assemblies of 18,495 public environmental RNA runs, 2,532 of which contained kinetoplastid-like mitochondrial sequences of at least 250 nucleotides. Fish-tank kinetoplastid RNA from PRJNA1149071 (runs SRR30276802, SRR30276805, SRR30276806, SRR30276810, SRR30276813, SRR30276814) and plant roots (SRR32293608, SRR24329942), with DNA from SRR24472945 and SRR33723406 (the latter assembled from the public reads with a custom program). DNA for *cob*, *nad1*, *nad5*, and *nad7* (SRR22366009, SRR22366010, SRR22366011, SRR29270558, SRR29270572, SRR29270583, SRR29270592, SRR31380154, SRR35743261, SRR37149906, SRR37911496, SRR37911540). *Cruzella marina* DNA (ERR12035201) and RNA (ERR13669942). Forest-soil RNA from Spain (SRR5820856) and France (SRR6244107). Six samples with matched DNA and RNA (SRR25727962 and SRR25727165; DRR699191, DRR699193, DRR699195 and DRR699210, DRR699214, DRR699218; SRR37824875 and SRR37901797; SRR34217541 and SRR34217549). For primer annealing, random-primed RNA of the marine strain and of a species associated with the seaweed *Pyropia* (SRP692852, SRP705977, SRP424375, SRP554650, SRP423389), with 426 separate mouse RNA runs as the inosine control.
- **Method:** In the survey of public RNA runs, each mRNA segment was counted once per strain group. Custom programs aligned unedited and edited sequences on their longest shared series of A and C, and G and U gains were counted where the overlap had at most one A or C mismatch. For *cob*, *nad1*, *nad5*, and *nad7*, DNA contigs had to match at every A and C (an exploratory criterion), and libraries containing edited sequence were excluded as RNA. Two of the comparisons in matched samples were also exploratory. To estimate primer annealing, 36,700 antisense read starts were counted by the template nucleotide under the six-nucleotide primer.
- **Outputs:** For each sequence pair, the numbers of A and C matched in order and of G and U added or removed. The frequency of primer annealing opposite added nucleotides, relative to gene-encoded G and A.

### E2. Assembled mRNAs of the fish-tank kinetoplastid show that G, unlike U, is nearly always added in even numbers at each site.

Gains of G and U were counted at each editing site, defined as the interval between consecutive A or C residues. By chance, about half of these gains would be even. However, in five genes of the fish-tank strain (*cox1*, *cob*, *nad1*, *nad4*, and *nad5*, with gains measured against DNA for *cox1* and against unedited RNA for the other four), 221 of 222 G-gaining sites received an even number of G residues, whether adjacent or separated by U (as in GUUUG; Figs. 1c, 2). By contrast, 169 of 393 U-gaining sites received an even number of U (Figs. 1c, 2). Control mRNAs edited with U alone (over 1,200 pairs of unedited and edited sequences) likewise did not show a pattern of even gains. The even-gain pattern also held in three genes of the marine strain (two of them also among the five), at 171 of 173 G-gaining sites. It also held at all 91 such sites in *cox1* of another kinetoplastid species, associated with the seaweed *Pyropia*. To test whether the even numbers follow from the limited choice of codons, nine mRNAs were computationally recoded with synonymous codons that kept every A and C. In these recoded sequences, only 56–57% of G gains were even, compared with nearly all in the real mRNAs (Fig. 2). The pattern thus recurs across genes and strains, and codon choice does not explain it.

![An example editing site gains two G and three U, and three bars show even gains at nearly all G-gaining sites of the fish-tank kinetoplastid, whereas its U gains and the G gains of recoded control mRNAs lie near the half expected by chance.](figures/ev-pairs-chart.svg)

**Fig. 2.** In the fish-tank kinetoplastid, RNA editing nearly always adds G, unlike U, in even numbers. The diagram shows an example editing site, the interval between consecutive A or C residues. Bars show even gains at 221 of 222 G-gaining sites and 169 of 393 U-gaining sites in five genes, compared with about half expected by chance. In the synonymous-codon control (nine mRNAs computationally recoded with synonymous codons that keep every A and C), 56–57% of G gains were even. A marine strain and another kinetoplastid species share the even-gain pattern, unlike a forest-soil relative (not shown).

**Limitations.** Even-numbered gains do not reveal how G is added, and no G-adding enzyme has been identified. A forest-soil relative lacks the pattern: only 38 of 85 G gains in its *cox1* were even.

- **Data:** Fish-tank RNA runs (D1); Marine strain RNA (D3); Forest-soil RNA and DNA (D5)
- **Inputs:** Unedited and edited sequences of the fish-tank and marine strains (PRJNA1149071, PRJNA1452457, PRJNA1473548), including the three marine-strain genes (*cob*, *nad4* and a *cox3*-like gene). Sequences of *cox1* from the *Pyropia*-associated species (SRR31861457, SRR31861458), which was selected on the basis of its editing enzymes. Forest-soil mRNA pairs. As controls, mRNA pairs edited with U alone and reads of the U-editing kinetoplastids *Vickermania* (SRR31549352) and *Perkinsela* (ERR14857152).
- **Method:** Custom programs paired unedited and edited contigs and counted the G and U gained between consecutive A or C nucleotides, which are not edited in the fish-tank *cox1*. The analysis that identified even gains was exploratory, whereas the tests in the three marine-strain genes and the *Pyropia*-associated species were specified in advance.
- **Outputs:** Counts of the G and U gained at each site, and the share of sites with an even gain in each set of genes.

### E3. Raw reads of partially edited mRNAs, mainly from a marine strain, indicate that G and U are added in the 3′-to-5′ direction of trypanosome editing.

Raw RNA reads were searched for editing intermediates, which contain both unedited and edited sequence. If editing proceeds from 3′ to 5′, as in trypanosomes, only the 3′ part of each intermediate should be edited. This was the case in all 1,869 read alignments that captured a *cox1* or *nad7* intermediate in the marine strain. The direction was the same in the fish-tank strain and close relatives (105 cases, compared with 1 reversed) and in the forest-soil relative. The intermediates do not appear to be library artifacts, because most preserved the gene’s sequence of A and C across the boundary between their unedited and edited parts, unlike chimeras in the two libraries examined. In some marine-strain intermediates, an editing site was itself only partly filled. If filling could stop at any nucleotide, only 39–45% of these sites should have gained an even number of G. Instead, the number was even in 841 of 842 read alignments, and two other ways of counting gave similar results. Editing thus advances from the 3′ end, and in the marine strain the even numbers are already present before a site is complete.

**Limitations.** Some apparent intermediates in one study could be chimeras, because unedited and edited parts often met at microhomologies. Reads from 11 other studies supported 3′-to-5′ editing, but uncorrected alignments gave a mixed direction for 111 molecules.

- **Data:** Marine strain RNA (D3); Fish-tank RNA runs (D1); Forest-soil RNA and DNA (D5)
- **Inputs:** Marine-strain RNA reads (SRR38170069, SRR38170071, SRR38947101, with SRR38170070 in one reanalysis) from studies of the seaweed *Ulva prolifera* (PRJNA1452457) and the parasitic barnacle *Parasacculina sinensis* (PRJNA1473548). Fish-tank strain runs, including SRR30276805, SRR30276806, SRR32293608, SRR24329939 and SRR24329942. Forest-soil runs (SRR8437612, SRR5820856). Runs from 11 other studies (SRR23609116, SRR28221576, SRR31142586, SRR5992923, SRR10023615, SRR18249314, SRR10742212, SRR31542470, SRR7059832, SRR14135877, SRR32559094). Another *Ulva* study containing the marine strain or a nearly identical one (PRJNA610663; runs SRR11261910, SRR11261912, SRR11261916, SRR11261917, SRR11261918).
- **Method:** Custom programs retrieved reads by exact matches to both unedited and edited sequence. A read alignment required 14 unedited nucleotides on one side of an editing site and 14 edited nucleotides on the other. The reanalyses used separate programs with looser matching. Among the 1,869 alignments, mates were counted separately and about 220 reads were counted twice. The direction test was specified in advance, as was the 95% criterion for even gains in the 11 other studies.
- **Outputs:** For each molecule, the end edited first and the number of G at any partially filled site.

### E4. Public DNA sequences contain candidate guide RNA genes that are complementary to the edited mRNAs, including at sites that gain G.

Guide RNA genes were sought in DNA from a mixed seawater culture that contained a close relative of the fish-tank kinetoplastid. The search found 79 candidates that paired over at least 25 nucleotides with edited mRNAs of the marine strain, but not with unedited sequence. By contrast, scrambled sequences gave at most 5 matches of this length. A second search, in soil and bioreactor DNA that contained the unedited *cox1* gene, found 39 such matches to edited mRNAs, compared with 1 for scrambled sequences. If guide RNAs specify the added G, they should have C or U at the opposite position. To test this prediction, candidate genes were aligned with the mRNAs without requiring the G residues at G-gaining sites to pair. In these alignments, C or U lay opposite 694 of 740 such G residues, compared with about half expected by chance. Public small-RNA libraries also contained five probable mature guide RNAs, which matched candidate genes and paired with edited mRNA. Together, these results are consistent with guide RNAs directing the insertion of G.

**Limitations.** Pairing does not exclude guide-independent G insertion, which appears to occur in the slime mold *Physarum* [2]. The matches could be nonspecific, because guide RNAs of other kinetoplastids can pair with the fish-tank lineage’s *cox1* mRNA.

- **Data:** Mixed seawater culture DNA (D4); Marine strain RNA (D3); Forest-soil RNA and DNA (D5)
- **Inputs:** DNA from a coculture of *Synechococcus* PCC 7002 with a natural community from Qingdao (SRR15674825, PRJNA752793), and soil and bioreactor DNA (SRR24472945, SRR14271359). Edited mRNAs of nine marine-strain genes. For the forest-soil relative, Californian soil DNA (SRR5215204) and Spanish soil RNA (SRR5820856). Small-RNA libraries from SRR10895461 and PRJNA1120970 (SRR29313854, SRR29313856), with candidate guide RNA genes from SRR40148283, SRR40148285, SRR37911496 and SRR38333447.
- **Method:** A custom program searched assembled DNA (raw reads for the soil and bioreactor samples) for ungapped, mismatch-free pairing with edited mRNAs, allowing G:U wobble pairs. Reads from 321 public small-RNA libraries, chosen by 18S rRNA matches, were compared with about 7,000 candidate genes. Under an exploratory rule, a small RNA had to match a candidate gene over at least 21 nucleotides, with only U residues beyond the match. The 12 RNAs that did so were tested for pairing with edited mRNA, tolerating mismatches at the ends.
- **Outputs:** Counts of the assembled DNA sequences or reads, some of them redundant, that pair with edited mRNA, compared with counts for scrambled sequences.

## Validation

_None._

## Follow-ups

*If a kinetoplastid inserts guanosine or inosine as well as uridine into mitochondrial mRNAs…*

### Q1. Does G enter as GG doublets that the older U-editing machinery then splits apart?

An ancient editing system could acquire a new nucleotide through one added step. The fish-tank lineage nearly always adds G (or inosine) in even numbers, including at its marine strain’s unfinished sites and at mixed sites like GUUUG, as if GG were added, then split. Both reactions have parallels: some bacterial enzymes add only CC to tRNA [8], and in *Trypanosoma brucei*, extensive U editing leaves no long G run intact [9]. Finding GG intermediates could show that G insertion restores an ancestral sequence, which ordinary U editing completes.

### Q2. Can a misplaced G be removed, or must G insertion be right the first time?

How an editing system handles mistakes determines whether it can build messages by trial and error. In *Trypanosoma brucei*, editing removes as well as adds U [10], so the misedited stretches common in unfinished mRNAs [11] might be revised. By contrast, no G deletions were found in five mRNAs of the fish-tank lineage, and the odd-numbered gains that single removals would leave are rare. An answer could reveal a hidden proofreading step, or show that guide RNAs can direct accurate insertion without one.

## Data sources

### D1. Fish-tank RNA runs

Public RNA of biofilters and plant roots containing the fish-tank kinetoplastid

- [PRJNA1149071](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1149071)
- [SRR30276802](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276802)
- [SRR30276805](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276805)
- [SRR30276806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276806)
- [SRR30276810](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276810)
- [SRR30276813](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276813)
- [SRR30276814](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276814)
- [SRR32293608](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32293608)
- [SRR24329939](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24329939)
- [SRR24329942](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24329942)

### D2. *cox1* gene in DNA

DNA contigs containing the unedited *cox1* gene

- [SRR24472945](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24472945)
- [SRR33723406](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33723406)
- [SRR14271359](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14271359)

### D3. Marine strain RNA

Raw RNA of *Ulva prolifera* and *Parasacculina sinensis* samples with partially edited molecules

- [PRJNA1452457](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1452457)
- [PRJNA1473548](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1473548)
- [PRJNA610663](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA610663)
- [SRR38170069](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38170069)
- [SRR38170070](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38170070)
- [SRR38170071](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38170071)
- [SRR38947101](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38947101)

### D4. Mixed seawater culture DNA

DNA of a Qingdao *Synechococcus* coculture containing candidate guide RNA genes

- [PRJNA752793](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA752793)
- [SRR15674825](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15674825)

### D5. Forest-soil RNA and DNA

Spanish and French forest-soil RNA and Californian soil DNA for the forest-soil relative

- [SRR5820856](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5820856)
- [SRR6244107](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6244107)
- [SRR5215204](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5215204)

### D6. *Pyropia*-associated species RNA

RNA of the seaweed *Pyropia* containing another G-adding kinetoplastid species

- [SRR31861457](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31861457)
- [SRR31861458](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31861458)

### D7. Control kinetoplastid reads

Reads of the U-editing kinetoplastids *Vickermania* and *Perkinsela* (controls)

- [SRR31549352](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31549352)
- [ERR14857152](https://www.ebi.ac.uk/ena/browser/view/ERR14857152)

### D8. Everglades periphyton library

Everglades periphyton library with circular fragments bearing candidate guide RNA genes

- [SRR38333447](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38333447)

### D9. Forest-soil relative soil run

Soil run with further partially edited molecules of the forest-soil relative

- [SRR8437612](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8437612)

## References

1. Yang et al. 2017, Genome Biology and Evolution. “Mitochondrial Genome Evolution and a Novel RNA Editing System in Deep-Branching Heteroloboseids.” Mitochondrial RNAs of heterolobosean BB2 carried about 500 mononucleotide insertions, mostly guanosines matching an adjacent nucleotide, apparently co-transcriptional and independently evolved. [Link](https://doi.org/10.1093/gbe/evx086)
2. Bundschuh et al. 2011, Nucleic Acids Research. “Complete characterization of the edited transcriptome of the mitochondrion of *Physarum polycephalum* using deep sequencing of RNA.” Deep sequencing of *Physarum* mitochondrial RNA revealed mainly C insertions plus U, dinucleotide, A, and G insertions, with no antisense RNAs, arguing against guide RNA–directed editing. [Link](https://doi.org/10.1093/nar/gkr180)
3. Kaur et al. 2020, Nucleic Acids Research. “Gene fragmentation and RNA editing without borders: eccentric mitochondrial genomes of diplonemids.” Reported A-appendage and G-to-A editing in Hemistasiidae, plus more than 1,000 C-to-U and A-to-I sites in *Namystynia karyoxenos* mitochondrial transcripts, 12% of coding positions. [Link](https://doi.org/10.1093/nar/gkz1215)
4. Aphasizheva et al. 2020, Trends in Parasitology. “Lexis and Grammar of Mitochondrial RNA Processing in Trypanosomes.” Reviewed *Trypanosoma brucei* mitochondrial RNA processing, in which most pre-mRNAs undergo guide RNA–directed uridine insertion/deletion editing plus 3′ adenylation and A/U-tailing. [Link](https://doi.org/10.1016/j.pt.2020.01.006)
5. Zimmer et al. 2018, Wiley Interdisciplinary Reviews: RNA. “High throughput sequencing revolution reveals conserved fundamentals of U‐indel editing.” Reviewed high-throughput sequencing showing kinetoplastid U-indel editing, guided uridylate insertion/deletion, has conserved fundamentals yet variable editing extent, junction regions, and interspecies differences. [Link](https://doi.org/10.1002/wrna.1487)
6. David et al. 2015, mBio. “Gene Loss and Error-Prone RNA Editing in the Mitochondrion of *Perkinsela*, an Endosymbiotic Kinetoplastid.” In endosymbiotic *Perkinsela*, all six mitochondrial transcripts underwent U-insertion/deletion editing only, with up to about half of reads misedited. [Link](https://doi.org/10.1128/mbio.01498-15)
7. Tikhonenkov et al. 2021, Scientific Reports. “First finding of free-living representatives of Prokinetoplastina and their nuclear and mitochondrial genomes.” *Papus ankaliazontas* 12S rRNA carried a 30-nt cluster of 12 presumed deaminative edits (8 C-to-U, 4 A-to-I); all other mitochondrial editing was U insertion/deletion. [Link](https://doi.org/10.1038/s41598-021-82369-z)
8. Neuenfeldt et al. 2008, Proceedings of the National Academy of Sciences. “Evolution of tRNA nucleotidyltransferases: A small deletion generated CC-adding enzymes.” Bacterial tRNA nucleotidyltransferases that add only CC lacked a small region of CCA-adding enzymes, and phylogenetic analysis indicated that this type arose several times. [Link](https://doi.org/10.1073/pnas.0801971105)
9. Kamba et al. 2018, Scientific Reports. “The 27 kDa Trypanosoma brucei Pentatricopeptide Repeat Protein is a G-tract Specific RNA Binding Protein.” In *Trypanosoma brucei*, runs of four or more G were strongly enriched in mitochondrial transcripts destined for extensive U editing but were absent after editing. [Link](https://doi.org/10.1038/s41598-018-34377-9)
10. Seiwert and Stuart 1994, Science. “RNA Editing: Transfer of Genetic Information from gRNA to Precursor mRNA in Vitro.” In *Trypanosoma brucei*, editing of one mRNA added 447 uridines and removed 28, and a guide RNA directed accurate uridine removal at one site in vitro. [Link](https://doi.org/10.1126/science.7524149)
11. Simpson et al. 2016, RNA. “High-throughput sequencing of partially edited trypanosome mRNAs reveals barriers to editing progression and evidence for alternative editing.” For two *Trypanosoma brucei* mitochondrial transcripts, most partially edited sequences contained junctions, misedited regions whose role was unclear. [Link](https://doi.org/10.1261/rna.055160.115)

## Related conjectures

- [24. A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes](../../04-central-dogma/024-mrnas-templated-by-guide-rnas/conjecture.md)
- [97. Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria](../../03-splicing/097-dna-breaks-and-rna-editing/conjecture.md)
- [93. Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA](../../03-splicing/093-insertional-rna-editing-in-amoebae/conjecture.md)
- [84. Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA](../../02-gene-editors/084-repeat-proteins-and-rnadna-differences/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/57

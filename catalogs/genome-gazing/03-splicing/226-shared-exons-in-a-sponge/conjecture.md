---
id: 226
title: "Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Invertebrates", "RNA processing", "Marine", "Splicing and RNA processing", "Trans-splicing", "RNA splicing", "Shared 3′ exons", "Calcareous sponges", "Exon shuffling", "Leucetta chagosensis; DNA of Pericharax orientalis and other calcareous sponges", "Animals", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Genomes"]
related: [297, 17, 46, 104]
version: 1
released_at: "2026-12-17T16:21:13Z"
source: "https://conjectures.claude.com/genome-gazing/226"
---

# 226. Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing

## Teaser

Dozens of different exons are joined to each of two shared 3′ regions, one with a predicted membrane anchor and one without.

## Significance if true

Animals diversify some surface proteins, such as protocadherins, by splicing one of many variable exons onto a shared constant region. These exons normally lie in one gene cluster. If the conjecture is correct, two constant regions in a calcareous sponge would receive some exons from unlinked genes by trans-splicing, which joins separate RNAs. One region would give the resulting proteins a membrane anchor, and the other would not. A single coding segment could thus serve many genes without being copied into each.

## Summary

Trans-splicing of coding exons is considered rare, although it occurs between separate loci in insects [1][2] and has been inferred in mice [3][4]. In *mod(mdg4)*, one 5′ exon joins many separately transcribed 3′ exons [2], and in a spider mite, trans-splicing joins many variable exons to constant regions [5], but both processes act within one locus. In the demosponge *Clathria prolifera*, many proteins that copurify with the aggregation factor share a conserved C-terminus [6]. A reanalysis of bulk RNA-seq data [7] shows that the sponge *Leucetta chagosensis* joins an unusual variety of exons to two constant regions (Fig. 1a). One region forms 79 distinct junctions that recur in at least two of three individuals, and the other forms 60 (Fig. 1b). Many of the joined exons encode surface-protein modules, and some are also spliced to other 3′ exons, hinting at an origin in separate genes. Although several frequently joined exons show signs of close genetic linkage to their constant region, rarely joined exons do not. Together, these observations suggest that some exons may be transcribed from unlinked surface-protein genes and then trans-spliced onto the two regions (Fig. 1a).

![Mouse protocadherin exons in one gene cluster are mainly cis-spliced to a constant region, whereas some sponge exons may come from unlinked genes and be trans-spliced to two shared regions, giving observed mRNAs and predicted proteins without or with a membrane anchor, above bars showing that both regions join far more exons than control splice sites and that rarely joined exons lack signs of linkage.](figures/figure.svg)

**Fig. 1.** The sponge *Leucetta chagosensis* may trans-splice exons from unlinked genes onto two constant 3′ regions, although cis-splicing remains possible. (a) Mouse protocadherins mainly join variable exons (letters) to a constant region (light blue) within one RNA, whereas the sponge would join separate RNAs. Dashes mark proposed features. (b) In sponge RNA-seq reads, regions 1 and 2 join 79 and 60 recurring exons, those found in at least two of three sponges. A separate count including nonrecurring exons gives 164 and 190, compared with 6 or fewer for 99% of controls (gray bar; other splice sites at similar read depth). (c) In a weak test of linkage across three sponges, 9 of 32 frequently joined exons share their region’s genotype, compared with 3–5 expected by chance, although this excess was unclear in two smaller analyses. Rarely joined exons show no excess (5 of 80).

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq of three *L. chagosensis* animals shows that two constant regions, or tails, are each joined reproducibly to dozens of different donor exons.

RNA-seq reads from one project [7] were searched for upstream exons, or donors, that are joined precisely to either three-exon tail. In the absence of a reference genome, donors were distinguished by their end sequences. By this criterion, tail 1 had 79 donors that recurred in at least two animals, and tail 2 had 60 (Fig. 2). A separate count, which included nonrecurring donors, showed that such variety is exceptional among the sponge’s exons. At similar read depth, 99% of splice acceptors had 6 or fewer donors, whereas tail 1 had 164 and tail 2 had 190 (Figs. 1b, 2). Many of the tails’ donors encode modules typical of surface proteins, and the junctions nearly always kept the reading frame open. Each tail was also transcribed with a 5′ leader of its own (7% and 40% of fragments). Some donors were joined to both tails, and some were also spliced to other exons. Donors that were spliced to other exons at least half the time supplied 17% of the junction reads at tail 1 and 43% at tail 2. By comparison, such donors supplied 2–6% of junction reads in nine chelicerate *sDscam* clusters (tandem arrays of exons beside a constant region [8]). In the sponge, this splicing to other exons hints that some donors belong to separate genes with downstream exons of their own.

![Beside three sponges and numbered donor exons that converge on two tails, columns for tails 1 and 2 show 79 and 60 donors that recur in at least two of three sponges, and 164 and 190 donors in a separate count against six or fewer for 99% of 3,337 control splice acceptors.](figures/ev-rna-chart.svg)

**Fig. 2.** Two constant regions (tails) of the sponge *Leucetta chagosensis* are each joined to dozens of upstream exons (donors) in RNA-seq reads. On the left, recurring donors (those found in at least two of three sponges) converge on each tail. The middle bars count 79 recurring donors for tail 1 and 60 for tail 2. On the right, a separate count that includes nonrecurring donors gives 164 for tail 1 and 190 for tail 2. The control bar marks six donors, a number that 99% of 3,337 other coding splice acceptors at similar read depth do not exceed.

**Limitations.** The junctions could form by conventional cis-splicing from clustered donors or neighboring genes. Tail 1 resembles *sDscam* clusters, with a similar donor number and about half its junction reads from five nearly exclusive donors.

- **Data:** Leucetta RNA reads (D1); Pericharax RNA reads (D2)
- **Inputs:** Thirteen *L. chagosensis* RNA-seq runs (PRJNA689294), ten of them from warming or acidification treatments. The source study collected six sponges [7], and genotypes assign these runs to three animals. Homologs of the tails were sought in RNA reads of *Pericharax orientalis* (three runs, PRJEB41034), *Clathrina* sensu lato (one run, ERR5279461), and *L. giribeti* (SRR33975192).
- **Method:** A custom program searched reads for a 24-nucleotide word near the start of each tail and took the 12 nucleotides before the junction as the donor’s end. Duplicate fragments were removed, and an end within two mismatches of one at least eight times as common was merged into it. In one analysis, donor numbers of the tails (2,527 and 1,308 reads) were compared, without subsampling, with those of 3,337 coding splice acceptors covered by 1,000–6,000 reads. This separate count used contigs assembled from the same reads, with 14-nucleotide ends merged at up to three mismatches. The tails’ donor numbers were also compared with those of ordinary exons (100–1,600 reads in two runs). Reading frame was assessed in junction reads with 40 or more donor nucleotides. For splicing to other exons, the controls were the nine *sDscam* clusters (in one analysis) and the minor donors of ordinary sponge exons. Counts of such splicing were partly exploratory, whereas the two-run comparison, the *Clathrina* test, and the *Pericharax* scan were specified in advance.
- **Outputs:** Number of donors per tail and per control, their recurrence across animals, and the share of junction reads from donors spliced to other exons at least half the time.

### E2. Shotgun DNA reads from the related sponge *Pericharax* fit one or a few copies of each tail, rather than one copy for every donor.

The junctions seen in RNA could already exist in inherited DNA, with every donor exon fused to a separate copy of its tail. DNA from *L. chagosensis* was not available, so this possibility was tested in *Pericharax orientalis*, which also joins donors to both tails. In this species, one fusion per donor would require about 27 tail copies, but the depth of *Pericharax* reads in public metagenomes indicated only 1.1–1.4 copies of each tail (Fig. 3). Estimates from a subset of these data were higher but still ruled out 27 copies (Fig. 3). Fusions would also produce DNA reads that run straight from a donor into a tail, but no such reads were found. Instead, at least 26 donor exons were followed by introns beginning with GT, and the few molecules that crossed the start of a tail (three and six) carried that tail’s own leader. Together, these results argue against inherited fusions for the rarely joined *Pericharax* donors that could be tested.

![Donor exons each fused to their own tail stand beside a long dashed bar of about 27 expected copies, while donors apart from a single tail stand beside short bars for the sponge Pericharax orientalis: 1.1 to 1.4 copies of each tail in all runs, 1.84 (tail 1) and 2.4 (tail 2) in a subset, and 1.0 for single-copy controls.](figures/ev-pericharax-chart.svg)

**Fig. 3.** DNA reads from the sponge *Pericharax orientalis* fit one or a few copies of each tail, a constant 3′ region joined to donor exons in RNA. The top panel shows the roughly 27 copies expected if each donor were fused to its own tail in DNA. Below, read depth indicates 1.1–1.4 copies across all 26 sequencing runs, and 1.84 (tail 1) and 2.4 (tail 2) in an eight-run subset. Bars reach the higher values. The 3′ ends of 26 other genes (subset) and 353 other genes (all runs) serve as single-copy controls (1.0). No fusion was found for the rarely joined donors tested.

**Limitations.** Results from another genus might not apply to *L. chagosensis*. Read depth at one tail’s end reached 3.5–4.2 times the single-copy level, an unexplained excess that counts against the conjecture if this segment is tail sequence.

- **Data:** Pericharax DNA reads (D3)
- **Inputs:** Twenty-six pooled shotgun runs of sponge metagenomes that contain *P. orientalis* DNA (PRJEB42019), including the subset of eight runs (six samples, 32.7 million reads). The queries were the two tails and the donor ends seen in *P. orientalis* RNA (27 candidates for the subset and about 32 for all runs). The single-copy controls were 26 long 3′ ends of other genes.
- **Method:** In the subset, read pairs with a 20-nucleotide match to a query were aligned by blastn (E-value 10⁻⁸) and deduplicated; depth in all runs was counted from exact 21-nucleotide matches in deduplicated fragments. Copy number was estimated from read depth in all runs and, separately, in the subset, where depth was normalized to the single-copy controls. In the search for fusions, the 136–300 molecules that covered a donor end were scored for continuation into an intron or a tail. RNA reads retrieved by the tail sequence served as the positive control. Cutoffs for depth, coverage, and fusions were specified in advance, whereas the choice of single-copy controls was exploratory.
- **Outputs:** Read depth of each tail relative to single-copy genes, and the sequence (intron or tail) that follows each donor end in DNA.

### E3. Genomic data from other sponges reveal a few loci related to tail 2 but do not show whether the *L. chagosensis* donors form a cluster.

Two genomic arrangements could give a tail many donors without trans-splicing. First, the tail could occur at several loci, with each copy spliced to nearby donors. DNA from another *Leucetta* contained about three or four loci related to the predicted membrane anchor of tail 2, and DNA from the sponge *Nicola* contained about eight. In *L. chagosensis*, however, allele fractions in the RNA fit expression of each tail from one locus or from identical copies. Second, the donors could form a cluster beside the tail. A cluster that arose by tandem duplication would contain related exons, and 97 of 141 long *L. chagosensis* donor exons did belong to one family. Yet unlinked exons can also be related, because the shuffling of gene segments, though rare in conserved genes [9], has given many animal surface proteins the same modules [10]. Random genes that encode such modules were therefore compared with a separate set of 60 frequently joined donors. These donors and the random genes each included a similarly large family, but 20 of the 60 donors had a close paralog, compared with only 0–6 of the random genes. This excess of close paralogs fits a cluster.

**Limitations.** A donor cluster spliced in cis remains the main alternative to trans-splicing. Attempts to locate the donors failed or were uninformative, and most of the conjecture’s RNA-based predictions tested alongside them were not fully met.

- **Data:** Calcareous sponge genomes (D5); Antarctic leucettid DNA (D4); Leucetta RNA reads (D1)
- **Inputs:** Calcareous sponge genome assemblies GCA_028565695.1, GCA_028571005.1, and GCF_964019385.1 (*Sycon* chromosome 6, NC_088648.1), and DNA reads of *Nicola tetela* (SRR11651077) and *Clathrina lutea* (SRR11454623). Further DNA reads, from an Antarctic leucettid metagenome (SRR25758462), are filed under the host *Hymeniacidon torquata* but match RNA of another *Leucetta*, *L. giribeti*, at about 99% identity. The tails and donor exons came from *L. chagosensis* RNA.
- **Method:** Loci related to the anchor of tail 2 were counted in DNA of other sponges, and tail allele fractions were measured in RNA of each *L. chagosensis* animal. A custom program grouped the long donor exons into families by sequence similarity. The frequently joined donors were compared with EGF, sushi, lectin, and SRCR genes drawn at random from another sponge. In attempts to locate the donors, *Clathrina* and *Nicola* DNA was searched, and five donor homologs were assigned to *Sycon* chromosomes. The chromosome test was specified in advance, whereas the other attempts were partly exploratory.
- **Outputs:** Number of loci related to tail 2, tail allele fractions per animal, family sizes and close paralogs among donors and random genes, and the *Sycon* chromosome of each homolog.

### E4. RNA-derived genotypes of three animals suggest linkage to the tail for some frequently joined donors but not for rarely joined ones.

To test for clustering, the genotypes of donor genes and their tails were compared across the three *L. chagosensis* animals. Because neighboring exons are inherited together, clustered donors should match their tail’s pattern of genotypes more often than unlinked genes do. Among frequently joined donors, 9 of 32 matched their tail, compared with 3–5 expected by chance (Fig. 1c). This excess favors a cluster for some of these donors (*P* = 0.001–0.06, depending on the assumed rate of chance matches). However, tail 1’s second commonest donor did not match at any usable site, and the alleles of tail 2’s commonest donor occurred with tail 2’s alleles in all four gametic combinations, implying recombination between them (one count). Rarely joined donors showed no excess, with only 5 of 80 matching their tail (Fig. 1c). These mixed results do not settle how the junctions form: some donors may be trans-spliced, whereas others, including the five joined most often to tail 1 (a genotype mismatch argues only against close linkage), could be spliced in cis.

**Limitations.** Genotype mismatches do not establish trans-splicing, because distantly linked donors could still be spliced in cis. Donors remain unmapped in the genome, so a tandem cluster spliced in cis remains the main rival explanation.

- **Data:** Leucetta RNA reads (D1)
- **Inputs:** The 13 RNA-seq runs from three *L. chagosensis* animals (PRJNA689294), genotyped at both tails, 34 frequently joined donor genes and 80 rarely joined donors.
- **Method:** A custom program compared each donor’s genotype with that of its tail, animal by animal. Removal of two miscalled paralogs left 32 frequently joined donors. Their matches were tested against the number expected by chance, and the test was repeated with an alternative chance rate of 12–16%. In a test specified in advance, RNA fragments that identified both a donor allele and a tail allele were scored for a switch of haplotype.
- **Outputs:** Observed and expected numbers of donors that match their tail’s genotype, and the alleles joined in each informative fragment.

## Validation

_None._

## Follow-ups

*If some unlinked surface-protein genes in a sponge share two constant 3′ regions by trans-splicing…*

### Q1. Do partial gene duplicates become working surface-protein genes by borrowing a constant region?

New genes would arise more easily if copying half of an old one were enough. In *Caenorhabditis elegans*, partial gene duplications appear to be frequent [11], and in *Drosophila*, trans-splicing of *mod(mdg4)* uses a short intronic motif [12] and can work from distant chromosomal positions [13]. A sponge gene’s 5′ half, copied with its promoter and a comparable motif, might therefore borrow a constant region wherever it landed. Scattered half-genes preserved by selection could show that trans-splicing expands protein families by rescuing incomplete duplicates.

### Q2. Can a sponge switch many proteins from membrane-anchored to secreted by regulating one constant region?

A shared protein ending could put many unlinked genes under common control. In humans, alternative 3′ ends can yield secreted forms of receptor tyrosine kinases [14], and some *Leucetta* exons face a similar choice between constant regions with and without a predicted membrane anchor. Bacterial molecules, which can alter immune-receptor expression [15] in the sponges *Aplysina* and *Dysidea*, could tip that choice by inducing the separately transcribed anchorless region. A concerted switch might show that the same genes supply both sensors and soluble defenses.

## Data sources

### D1. Leucetta RNA reads

RNA sequencing of *Leucetta chagosensis*, 13 runs from three animals

- [PRJNA689294](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA689294)
- [SRR13528346](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528346)
- [SRR13528347](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528347)
- [SRR13528350](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528350)
- [SRR13528351](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528351)
- [SRR13528352](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528352)
- [SRR13528355](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528355)
- [SRR13528345](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528345)
- [SRR13528348](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528348)
- [SRR13528349](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528349)
- [SRR13528354](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528354)
- [SRR13528356](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528356)
- [SRR13528357](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528357)
- [SRR13528358](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13528358)

### D2. Pericharax RNA reads

RNA sequencing of *Pericharax orientalis*, 3 runs

- [PRJEB41034](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB41034)

### D3. Pericharax DNA reads

Shotgun runs of nine samples from four sponges labeled *P. heteroraphis*, the former name of Indo-Pacific *Pericharax orientalis* (13114.thomas.18.s021–025 and s050–053), 26 runs

- [PRJEB42019](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB42019)

### D4. Antarctic leucettid DNA

Shotgun DNA of an Antarctic sponge metagenome with a leucettid host

- [SRR25758462](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25758462)
- [PRJNA874040](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA874040)

### D5. Calcareous sponge genomes

Genome assemblies and DNA of *Sycon*, *Nicola tetela*, *Clathrina lutea*, and other sponges

- [GCA_028565695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028565695.1/)
- [GCA_028571005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028571005.1/)
- [GCF_964019385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964019385.1/)
- [NC_088648.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_088648.1)
- [SRR11651077](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11651077)
- [SRR11454623](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11454623)

## References

1. Roy 2016, bioRxiv. “On the origins and evolution of trans-splicing of bursicon in mosquitos.” Trans versus cis encoding of bursicon across Culicomorpha was traced, with intronic trans-splicing within coding regions described as rare, bursicon trans-splicing originating in ancestral mosquitos and concluded to be retained across *Anopheles* (exons on different DNA molecules in 15 of 19 species). [Link](https://doi.org/10.1101/050625)
2. Kong et al. 2015, Nature Communications. “The evolutionary landscape of intergenic trans-splicing events in insects.” Across eight insect species, 1,627 intergenic trans-splicing events involved only about 1.58% of genes; most chimeric proteins joined donor and acceptor in frame, and *mod(mdg4)*, sharing 5′ donor exons, was uniquely conserved. [Link](https://doi.org/10.1038/ncomms9734)
3. Shimizu et al. 1991, The Journal of Experimental Medicine. “Trans-splicing as a possible molecular mechanism for the multiple isotype expression of the immunoglobulin gene.” Mouse B cells made mRNA joining a transgenic human VDJ exon to endogenous Cγ exons without apparent DNA rearrangement, which the authors attributed to trans-splicing onto germline transcripts. [Link](https://doi.org/10.1084/jem.173.6.1385)
4. Wang et al. 2002, Genes & Development. “Molecular mechanisms governing Pcdh-γ gene expression: Evidence for a multiple promoter and cis-alternative splicing model.” Mouse protocadherin-γ transcripts came mainly from cis-splicing; rare transcripts joining variable exons to another cluster’s constant exons were attributed to trans-splicing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC186422/)
5. Hou et al. 2022, Science Advances. “Trans-splicing facilitated by RNA pairing greatly expands sDscam isoform diversity but not homophilic binding specificity.” In the spider mite *Tetranychus urticae*, every *sDscamβ* variable exon cassette trans-spliced with constant exons from another cluster, aided by RNA pairing, greatly expanding isoforms from one locus. [Link](https://doi.org/10.1126/sciadv.abn9458)
6. Ruperti et al. 2024, Proceedings of the National Academy of Sciences. “Proteomic analysis of the sponge Aggregation Factor implicates an ancient toolkit for allorecognition and adhesion in animals.” Proteomics of the aggregation factor of the demosponge *Clathria prolifera* found many copurified proteins sharing a conserved C-terminus with divergent immunoglobulin and fibronectin type III domains, predicted to bind the factor. [Link](https://doi.org/10.1073/pnas.2409125121)
7. Posadas & Conaco 2024, Ecology and Evolution (reads first reported by Posadas et al. 2022, ISME Journal, 10.1038/s41396-021-01050-5). “Gene networks governing the response of a calcareous sponge to future ocean conditions reveal lineage‐specific XBP1 regulation of the unfolded protein response.” Source of the *L. chagosensis* RNA-seq: six specimens, cut into fragments and held under five temperature and pH conditions. [Link](https://doi.org/10.1002/ece3.11652)
8. Yue et al. 2016, Nature Communications. “A large family of Dscam genes with tandemly arrayed 5′ cassettes in Chelicerata.” Chelicerate shortened *Dscam* genes carried tandem 5′ cassettes, each with its own promoter, alternatively spliced onto constant downstream exons, resembling clustered protocadherin organization. [Link](https://doi.org/10.1038/ncomms11252)
9. Conant & Wagner 2005, Genome Biology. “The rarity of gene shuffling in conserved genes.” Surveying conserved genes in ten genomes across three domains of life, the study found successfully preserved gene shuffling very rare, especially relative to gene duplication in eukaryotes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1175970/)
10. Patthy 2021, Genes. “Exon Shuffling Played a Decisive Role in the Evolution of the Genetic Toolkit for the Multicellular Body Plan of Metazoa.” This review argued that multidomain extracellular and transmembrane proteins built by exon shuffling of class 1–1 modules occur across Metazoa from sponges to chordates but scarcely elsewhere. [Link](https://doi.org/10.3390/genes12030382)
11. Katju and Lynch 2003, Genetics. “The Structure and Early Evolution of Recently Arisen Gene Duplicates in the Caenorhabditis elegans Genome.” Recent duplications in *Caenorhabditis elegans* had a median span of 1.4 kb, below the average gene length of 2.5 kb, suggesting that partial gene duplications are frequent. [Link](https://doi.org/10.1093/genetics/165.4.1793)
12. Gao et al. 2015, Genes & Development. “A conserved intronic U1 snRNP-binding sequence promotes trans-splicing in Drosophila.” In *Drosophila*, a conserved 13-nucleotide intronic motif bound the spliceosome component U1 snRNP and promoted trans-splicing of the gene *mod(mdg4)*. [Link](https://doi.org/10.1101/gad.258863.115)
13. Dorn et al. 2001, Proceedings of the National Academy of Sciences. “Transgene analysis proves mRNA trans-splicing at the complex mod(mdg4) locus in Drosophila.” *Drosophila* produced *mod(mdg4)* mRNAs by trans-splicing precursor RNAs made from transgenes inserted at distant chromosomal positions. [Link](https://doi.org/10.1073/pnas.151268698)
14. Vorlová et al. 2011, Molecular Cell. “Induction of Antagonistic Soluble Decoy Receptor Tyrosine Kinases by Intronic PolyA Activation.” Activation of polyadenylation sites within introns produced 31 secreted, dominant-negative isoforms of receptor tyrosine kinases. [Link](https://doi.org/10.1016/j.molcel.2011.08.009)
15. Pita et al. 2018, Scientific Reports. “Differential expression of immune receptors in two marine sponges upon exposure to microbial-associated molecular patterns.” A mixture of lipopolysaccharide and peptidoglycan changed immune-receptor gene expression in the sponges *Aplysina aerophoba* and *Dysidea avara*, with different receptor families responding in each. [Link](https://doi.org/10.1038/s41598-018-34330-w)

## Related conjectures

- [297. Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes](../../03-splicing/297-trans-splicing-between-chromosomes/conjecture.md)
- [17. Paddle worms may trans-splice signal-peptide-like exons onto RNAs from genes on other chromosomes](../../03-splicing/017-shared-signal-peptide-like-exons-in-paddle-worms/conjecture.md)
- [46. Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts](../../03-splicing/046-signal-peptides-from-shared-leaders/conjecture.md)
- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/226

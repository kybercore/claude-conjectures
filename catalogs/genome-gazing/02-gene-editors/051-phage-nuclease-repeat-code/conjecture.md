---
id: 51
title: "Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Phages", "DNA/RNA binding", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Repeat proteins", "DNA-binding proteins", "Nucleases", "Phage biology", "Protein–DNA recognition", "Homing endonucleases", "Tandem repeats", "Recognition codes", "Microbes", "Proteins", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [59, 56, 234, 133]
version: 3
released_at: "2026-12-17T16:19:20Z"
source: "https://conjectures.claude.com/genome-gazing/51"
---

# 51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat

## Teaser

Bacterial viruses could aim DNA-cutting enzymes at particular sequences using protein repeats instead of a guide RNA.

## Significance if true

Bacterial TAL effectors recognize DNA through a simple code, in which each protein repeat specifies one base. No such code is known in phage GIY-YIG nucleases. Some phage nucleases, however, contain repeats. If the conjecture is correct, these repeats would each match two adjacent bases, so the order of repeats would specify a site in phage DNA. A virus could thus aim a nuclease with a protein code instead of a guide RNA.

## Summary

Repeat arrays can specify DNA targets, at one base per repeat in TAL effectors [1] and two in certain guide RNAs [2]. Some phage GIY-YIG nucleases [3][4] end in a different array, made of 15-residue repeats, and two of these nucleases appear to have been listed already as such repeat proteins [5]. Public metagenomes and sequencing runs now show that some of these arrays partly predict DNA sequences in related phages. The predictions come from a table that converts two residues of each repeat into bases (Asn–A, Ser/Thr–T, His–G and Asp–C); three of these pairings are also standard base contacts of C2H2 zinc fingers (Fig. 1a). New arrays, mostly from the phage lineages used to derive this table, predicted 39% of bases correctly, compared with 29% when their repeats were shuffled (*P* = 0.06 across lineages). At sites that a minority of arrays clearly matched, accuracy reached 66%, whereas shuffled arrays again gave 29% (Fig. 1b). In the lineages sampled, two residues of each repeat may thus match two adjacent DNA bases through one fixed code (Fig. 1a).

![A TAL effector repeat fits one DNA base, whereas each phage nuclease repeat may match two (Asn–A, Ser/Thr–T, His–G, Asp–C), above bars in which real arrays outdo controls in predicting bases and in matching sites.](figures/figure.svg)

**Fig. 1.** Repeats in some phage GIY-YIG nucleases may each match two DNA bases. (a) Whereas each TAL effector repeat specifies one base, residues 2 and 6 of each 15-residue nuclease repeat would specify adjacent bases through a fixed code. Letters illustrate this code, and dashed lines mark proposals. Binding and cutting are untested. (b) Held-out repeat arrays, which were not used to derive the code but mostly come from the same lineages, are compared with shuffled arrays, whose repeats are randomly ordered. At clear matches (candidate sites), where an array clearly outscores its shuffled versions, 41 real arrays predicted 66% of bases correctly, compared with 29% for 11 shuffled arrays. With weak matches included, accuracy was 39% compared with 29% (*P* = 0.06 across lineages). (c) In a second held-out set, 9 of 110 arrays (9.8% with lineages weighted equally) had a candidate site within 4 kb of the nuclease locus in related phages, compared with 0.2% of shuffled arrays.

## Outcome

_None._

## Evidence

### E1. In metagenomes, a minority of held-out repeat arrays from sampled phage lineages yield candidate sites, where they predict bases better than shuffled arrays do.

A table that pairs residues with bases was derived from a discovery set of GIY-YIG nuclease loci and tested on held-out repeat arrays, mostly from the same phage lineages. The table converted each array, at two bases per repeat, into a predicted sequence that was then sought in the DNA of related phages. One repeat at a time was omitted from this search, so that its two bases could be checked at a site that it had not helped to locate (Fig. 2a). In the first of two held-out sets, candidate sites were located outside the discovery loci for 41 of 187 arrays. At these sites, which spanned seven lineages, the omitted repeats predicted 66% of bases correctly, compared with 29% for shuffled arrays. When lineages were weighted equally instead of pooled, accuracy fell to 47% for real arrays (5th–95th percentile, 38–60%) and to 20% for shuffled arrays (2–44%; Fig. 2b). In the second set, whose search included the discovery loci, sites were located for 20 of 110 arrays. Pooled accuracy at these sites was 77% with the omitted repeat, but only 29% when another repeat was substituted for it (Fig. 2b). Within the sampled lineages, these results support a statistical match between residues and bases.

![Real nuclease arrays get 66% and 77% of bases right at candidate sites, against 29% for each control (columns), but only 41 of 187 first-set arrays and 20 of 110 second-set arrays have such a site in phage DNA (bars).](figures/ev-heldout-chart.svg)

**Fig. 2.** In sampled phage lineages, a minority of held-out nuclease repeat arrays yield candidate sites (matches in related phage DNA), where they predict bases better than controls. (a) Sites were sought with each repeat omitted in turn. Second-set searches included loci used to derive the residue-to-base prediction table. (b) Pooled across lineages, omitted repeats predicted 66% of first-set bases correctly, compared with 29% for shuffled arrays, whose repeats are randomly ordered (47% compared with 20% with lineages weighted equally). Second-set accuracy was 77%, compared with 29% when a substituted repeat (X) replaced the omitted one. Each n counts arrays with sites.

**Limitations.** Repeats and sites may match merely because related phages inherited them together. Masking DNA shared with discovery loci left real arrays no significant advantage over shuffled ones across lineages (30% versus 28% accuracy, including weak matches).

- **Data:** Public metagenome assemblies; INPHARED phage genomes (D2); GTDB release 232 (D3)
- **Inputs:** A first set of 187 held-out arrays from 13 lineages, with target DNA mostly from newly assembled public sequencing runs. A second set of 110 metagenomic arrays, each with at least seven repeats and without any four-repeat stretch found in a discovery array. Target DNA for the second set flanked homologous loci (within 4 kb) in two or more related phages from metagenome assemblies, discovery loci and INPHARED. In both sets, these phages all carry a nuclease with a different array; phages without one entered only the exploratory comparisons with isolates.
- **Method:** Custom programs aligned residues 2 and 6 of each repeat to adjacent bases in ungapped three-base steps and scored both strands by log-likelihood ratio. Arrays ran 3′ to 5′ along the strand carrying the table’s bases. Locating a site required the remaining repeats to outscore nine shuffled arrays by more than 3 bits. For the first set, 60 random draws of shuffles gave mean counts and 5th–95th percentile intervals. For the second, lineages were clustered by nuclease amino acid identity (≥80%) or shared flanking 14-mers (≥30%) and bootstrapped for each of seven draws. The table and the accuracy target (50%, with a lower 95% bound above 35%) were specified in advance.
- **Outputs:** Percentage of bases correctly predicted, pooled and by lineage, for real arrays, shuffled arrays and the residues of another repeat.

### E2. In sequence alignments that include weak matches, held-out arrays remain modestly more accurate than shuffled arrays.

Because counting located sites alone inflates pooled accuracy, weakly matching arrays were also tested, with each repeat omitted in turn and scored where the rest of its array matched best. Across all 187 arrays of the first held-out set, the residue–base table predicted 39% of bases correctly, compared with 29% for shuffled arrays. Real arrays had the advantage in 10 of 13 lineages (*P* = 0.06; Fig. 3). This advantage recurred in 231 separately collected arrays (*P* = 0.002). About half of these share repeats with the arrays used to derive the table, but the advantage persisted when those sharing four or more repeats were filtered out (*P* = 0.026). As a second control, the table was ranked among the 24 tables that pair the same residues with bases one to one. With lineages weighted equally, it was the runner-up in the first held-out set and the best in the second. Finally, all 256 possible tables were ranked within each lineage, because pairings that merely reflect shared descent would differ between lineages. In this comparison, which largely reused the 187 arrays, the proposed table came first in 3 of 14 lineages. These three have almost no arrays or flanking DNA in common, so their agreement argues against shared descent.

![Accuracy reaches 39% for 187 real arrays and 29% once their repeats are shuffled, a lead seen in 10 of 13 lineages, in two horizontal bars under a strip that contrasts a clear with a weak DNA match.](figures/ev-unthresholded-chart.svg)

**Fig. 3.** With weak matches included, held-out nuclease repeat arrays, which were not used to derive the residue–base table, predict phage DNA modestly better than shuffled arrays, whose repeats are randomly ordered. At top, check marks indicate correctly predicted bases in two illustrative alignments. Below, bars show accuracy when each repeat was omitted in turn and scored where the remaining repeats matched best. The 187 real arrays predicted 39% of bases correctly (1,279 of 3,267), compared with 29% for shuffled arrays. The *P* value comes from a one-sided permutation test across phage lineages.

**Limitations.** The signal rests on few lineages, so the code may not be general. The advantage of real over shuffled arrays lost significance after stricter removal of arrays sharing repeats with those used to derive the code.

- **Data:** Contigs of public sequencing runs (D1); Public metagenome assemblies
- **Inputs:** The first held-out set (187 arrays), the second (110 arrays), 231 separately collected arrays, 236 arrays that did not share four repeats with known arrays, and smaller sets from distantly related nucleases. The second set and the filtered subset of the 231 came from one contig collection and may overlap. Rankings within 14 lineages used 178 held-out arrays from the same loci as the first set.
- **Method:** Custom programs scored every omitted repeat and ranked the table among the 24 one-to-one tables and all 256 tables. For the first set and the 231 arrays, the advantage over shuffled arrays was tested across lineages or nuclease-domain groups by one-sided sign-flip permutation. A nuclease was counted as distantly related if its domain was less than 80% identical to those of the discovery arrays. Significance thresholds for held-out arrays and distantly related nucleases were specified in advance.
- **Outputs:** Percentage of bases correctly predicted by real and shuffled arrays, for each array and lineage, and the table’s rank among its alternatives.

### E3. DNA sequences from related phages contain a candidate site near the nuclease locus for about one array in ten.

Candidate sites were sought within 4 kb of the nuclease locus in related phages, because a known nuclease, SegF of phage T4, cuts the counterpart of its neighboring gene in the related phage T2 [6]. This search used complete arrays, without omitting a repeat, and counted a site only if the array clearly outscored its shuffled versions. Of the 110 arrays in the second held-out set, 9 had such a site (9.8% with lineages weighted equally; Fig. 1c). Sites rarely arose by chance, as this rate fell to 0.2% when either the repeats or the flanking codons were shuffled (Fig. 4). Flanking DNA from other lineages also yielded few sites (4 in 880 searches). Match scores showed the same contrasts, favoring real over shuffled arrays (*P* = 0.004 across 31 lineages) and related phages over other lineages (paired *P* = 0.003). However, eight of the nine sites came from lineages used to derive the residue–base table. Within these lineages, the results are consistent with sites in genes near the nuclease locus.

![Real arrays have a candidate site in related phage DNA at a lineage-weighted rate of 9.8%, far above shuffled arrays (0.2%), shuffled codons (0.2% lineage-weighted) and other lineages' DNA (4 in 880 searches), and a callout draws one site beside the nuclease locus.](figures/ev-nearby-chart.svg)

**Fig. 4.** For about one held-out array in ten, related phages contain a candidate site, where a repeat array clearly outscores its shuffled versions. Bars compare site frequencies for real arrays (9 of 110, or 9.8% with lineages weighted equally) with those for shuffled arrays (repeats reordered, 0.2%), shuffled codons (flanking codons permuted, 0.2% lineage-weighted), and other lineages’ flanking DNA (4 in 880 searches). The inset shows the 4 kb searched on each side of the nuclease locus, with proposed recognition dashed. Eight of the nine sites came from lineages used to derive the table that predicts bases from repeat residues.

**Limitations.** Any preference for nearby sites could reflect ordinary homing or marker exclusion [6] rather than a repeat code. Match scores were not significantly higher near the nuclease locus than 8–40 kb away, though power was low.

- **Data:** INPHARED phage genomes (D2); Public metagenome assemblies
- **Inputs:** The second held-out set of 110 arrays, 66 of which had DNA available 8–40 kb away in related phages, and 212 discovery arrays for estimating power. Genomes of phage isolates, such as NC_048752, NC_048754 and NC_006565, came from INPHARED.
- **Method:** Custom programs compared the score of each array with those of 99 shuffled arrays and with its score on codon-shuffled DNA. A candidate site required the complete array to outscore the best of 19 shuffled arrays by more than 3 bits. Distant DNA was sampled from the same phages as 4-kb windows at eight distances, pooled without equalizing length, and p values compare match scores. Sites with 78% matching bases were planted to estimate power. These tests were specified in advance, whereas the comparisons with other lineages and phage isolates were exploratory.
- **Outputs:** Frequency of candidate sites, by array and by lineage, for real arrays and each control, and recovery of planted sites.

### E4. In phage coding sequences, most candidate sites share one orientation and one codon phase, which leaves the wobble position unmatched.

Candidate sites in clearly identified genes were biased toward one strand, with 79% sharing one orientation, compared with 59% for shuffled arrays (*P* = 0.0015; Fig. 5). Sites within genes were also classified by codon phase, because each repeat spans three bases but matches only two. About three-quarters of the sites (51 of 66) lay on the coding strand in a single phase, compared with one-third for shuffled arrays (Fig. 5). In this favored phase, each repeat lines up with the first two bases of a codon. Most of the 66 sites came from the discovery arrays, which were used to derive the residue–base table, but the few from held-out arrays likewise tended to share a phase (4 of 7 sites in this analysis and 7 of 7 in another). Because codons could themselves generate matches with a three-base period, the search was repeated with the favored phase excluded. Even then, 42 of 316 arrays, including discovery arrays, outscored their shuffled versions, whereas 15.8 were expected to do so by chance. Codon structure therefore does not account for all matches.

![Real repeat arrays place 79% of candidate sites in one orientation and 77% in one codon phase, more than shuffled arrays do, and sketches show the favored direction within a gene and repeats that face codon bases 1 and 2 only.](figures/ev-phase-chart.svg)

**Fig. 5.** Most candidate sites, the sequences matched by nuclease repeat arrays, share one orientation and codon phase within phage genes. Shuffled arrays, the control, have randomly ordered repeats. At top, 79% of sites lie in the favored orientation, compared with 59% for shuffled arrays. At bottom, 77% lie on the coding strand in the favored phase, compared with one-third for shuffled arrays. In this phase, each repeat is proposed to recognize a codon’s first two bases (dashed arrows), leaving the wobble position unmatched. Counts include sites from arrays used to derive the table that predicts bases from repeat residues.

**Limitations.** Codon or base composition could still partly explain the matches between repeats and DNA. Held-out arrays outscored shuffled arrays within the favored phase in only 10 of 17 lineages, although the search had low power.

- **Data:** Contigs of public sequencing runs (D1); Public metagenome assemblies; Predicted open reading frames
- **Inputs:** For orientation, 56 candidate sites within clearly identified genes. For codon phase, 66 sites within genes (59 from discovery arrays) and, separately, seven sites from the second held-out set that lay in a single open reading frame. The favored phase was excluded for 316 arrays and required for held-out arrays from 17 lineages.
- **Method:** Real and shuffled arrays were compared for the orientation and codon phase of their sites, and were also scored with the favored phase either required or excluded. Power was estimated from the recovery of sites planted in the target DNA.
- **Outputs:** Fraction of sites in each orientation and phase, and numbers of arrays or lineages outscoring shuffled arrays with the favored phase required or excluded.

## Validation

_None._

## Follow-ups

*If repeats in some phage nucleases each match two DNA bases through a fixed code…*

### Q1. Do some of these nucleases defend phages against satellites, the mobile elements that parasitize them?

Viruses have parasites too, and a nuclease aimed by interchangeable repeats might keep pace with those parasites. Satellites occur in several bacterial phyla [7], and the *Vibrio cholerae* phage ICP1 attacks one satellite with its own CRISPR system [8] or, in isolates lacking CRISPR, with a sequence-specific nuclease [9]. Most repeat arrays still lack a candidate site, and some may target satellites, tracking escape variants by changing single repeats. Such targets could reveal an adaptable viral defense guided by protein repeats rather than RNA.

### Q2. Do these nucleases drive amino acid changes in phage genes that carry candidate sites?

Competition between viruses may shape their proteins for reasons unrelated to what those proteins do. A phage ΦPA3 nuclease suppresses a coinfecting rival [10], and a phage T4 nuclease spreads T4’s version of a gene [6] by cutting a relative’s copy. For the arrays used to derive the code, most candidate sites within genes leave each codon’s third base unmatched, so silent mutations would rarely disrupt these matches, and gene versions that escape and spread may encode altered proteins. Recurrent substitutions at these sites could reveal nuclease avoidance as a source of phage protein diversity.

## Data sources

### D1. Contigs of public sequencing runs

New assemblies of public sequencing runs searched for GIY-YIG repeat arrays; of the five listed, only SRR30309635 and SRR36166229 gave loci used in the counts.

- [SRR30309635](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30309635)
- [SRR36166229](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36166229)
- [SRR41205495](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41205495)
- [SRR37972368](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37972368)
- [SRR37972341](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37972341)

### D2. INPHARED phage genomes

Isolated phage genomes used as relatives and target DNA

- [NC_048752](https://www.ncbi.nlm.nih.gov/nuccore/NC_048752)
- [NC_048754](https://www.ncbi.nlm.nih.gov/nuccore/NC_048754)
- [NC_006565](https://www.ncbi.nlm.nih.gov/nuccore/NC_006565)

### D3. GTDB release 232

*Lactobacillales* representative genomes; one Bacteroidota bin carries similar 16-residue repeats

- [GCA_943369355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943369355.1/)

### D4. JGI IMG/M metagenomes and IMG/VR v4.1

JGI metagenome and virus contigs containing repeat arrays (IMGVR_UViG_3300044557_000353)

- [3300021971](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300021971)
- [3300023291](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023291)

### D5. Pfam

Protein family models used to test repeat proteins for NUMOD modules

## References

1. Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Work on *Xanthomonas* TAL effectors showed that two hypervariable residues in each tandem repeat recognize one target base pair, enabling predicted targets and designed artificial specificities. [Link](https://doi.org/10.1126/science.1178811)
2. Yoon et al. 2026, Science. “A noncontiguous code for RNA-guided DNA recognition at the origin of CRISPR-Cas.” Described VIPR systems whose RNAs, with alternating GGY/NN motifs, recognized DNA through variable dinucleotides; natural targets suggested action against competing phages, and redirected complexes defended against phage. [Link](https://doi.org/10.1126/science.aei0498)
3. Edgell et al. 2010, Virology Journal. “Mobile DNA elements in T4 and related phages.” This review of T4 homing endonucleases described GIY-YIG and HNH DNA-binding domains as beads-on-a-string arrays of small modules, with I-TevI tolerating homing-site nucleotide changes. [Link](https://doi.org/10.1186/1743-422x-7-290)
4. Dunin-Horkawicz et al. 2006, BMC Genomics. “Phylogenomic analysis of the GIY-YIG nuclease superfamily.” Phylogenomic analysis classified the GIY-YIG nuclease superfamily, extending it to COG3680 and other proteins predicted as nucleases, with structural annotation of all subfamilies. [Link](https://doi.org/10.1186/1471-2164-7-98)
5. Hu et al. 2024, Nucleic Acids Research. “Systematic discovery of DNA-binding tandem repeat proteins.” A systematic screen identified *Toxocara canis* NORD1, a protein with 15-residue repeats binding specific DNA motifs, with 55 nematode homologs including *C. elegans* *nlp-14*; its Table S2 also lists YP_009843906.1 and YP_009843924.1 as 15-residue repeat proteins. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11417379/)
6. Belle et al. 2002, Genes & Development. “Intronless homing: site-specific endonuclease SegF of bacteriophage T4 mediates localized marker exclusion analogous to homing endonucleases of group I introns.” Phage T4 endonuclease SegF preferentially cleaved T2 gene 56, and repair of the break excluded T2 sequences from mixed-infection progeny, resembling group I intron homing. [Link](https://doi.org/10.1101/gad.960302)
7. Sousa et al. 2023, Nucleic Acids Research. “Identification and characterization of thousands of bacteriophage satellites across bacteria.” A survey of four phage satellite families, including PLE, raised the number of described satellites to about 5,000, mostly in Proteobacteria and Firmicutes but also in Actinobacteria. [Link](https://doi.org/10.1093/nar/gkad123)
8. McKitterick et al. 2019, Philosophical Transactions of the Royal Society B. “Competition between mobile genetic elements drives optimization of a phage-encoded CRISPR-Cas system: insights from a natural arms race.” Phage ICP1 used its own CRISPR-Cas system against the *Vibrio cholerae* mobile element PLE, and natural isolates carried multiple spacers directed at it. [Link](https://doi.org/10.1098/rstb.2018.0089)
9. Barth et al. 2021, eLife. “A chimeric nuclease substitutes a phage CRISPR-Cas system to provide sequence-specific immunity against subviral parasites.” ICP1 isolates lacking CRISPR-Cas encoded, at the same locus, an endonuclease that cleaved PLE replication origins and gave immunity against a subset of these parasites. [Link](https://doi.org/10.7554/elife.68339)
10. Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” The homing endonuclease gp210 of phage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ, preventing the assembly of progeny viruses. [Link](https://doi.org/10.1126/science.adl1356)

## Related conjectures

- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)
- [56. Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons](../../02-gene-editors/056-protein-repeats-that-match-phage-genes/conjecture.md)
- [234. Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes](../../02-gene-editors/234-two-armed-zinc-finger-nucleases/conjecture.md)
- [133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats](../../02-gene-editors/133-tal-like-repeats-in-plankton-mobile-genes/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/51

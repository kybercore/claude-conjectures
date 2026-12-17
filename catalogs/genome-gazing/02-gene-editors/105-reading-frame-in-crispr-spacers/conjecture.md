---
id: 105
title: "A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Code and translation", "RNA-guided systems", "Immunity and defense", "Freshwater", "CRISPR", "Genetic code and translation", "Retroelements", "Ribosomes", "CRISPR biology", "Microbial genomics", "RT-Cas1", "Spacer acquisition", "Reading frame", "Microcystis and related cyanobacteria; uncultured alphaproteobacterial targets", "Microbes", "Genes and RNA", "Proteins", "Genomes", "DNA reads", "RNA reads", "Structures"]
related: [140, 243, 110, 189]
version: 2
released_at: "2026-12-17T16:19:57Z"
source: "https://conjectures.claude.com/genome-gazing/105"
---

# 105. A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes

## Teaser

In one *Microcystis* CRISPR array, spacers that match predicted genes of other bacteria often start five nucleotides after an in-frame codon ending in adenine.

## Significance if true

CRISPR arrays store fragments of foreign genetic material, called spacers. Some bacteria acquire spacers by reverse-transcribing RNA, a process not known to involve the ribosome. If the conjecture is correct, spacers in one cyanobacterial CRISPR lineage would come from mRNA that was cleaved while being translated. Such spacers would mark where ribosomes once stood on a small set of transcripts from other bacteria. The translation of one species’ genes could leave a lasting record in another’s genome.

## Summary

Reverse transcriptase–Cas1 fusions (RT-Cas1) acquire spacers from largely unknown natural sources [1] and are proposed to capture RNA cut or trimmed by ribonucleases [2][3]. The ribonuclease RelE cuts mRNA on ribosomes, leaving ends that follow the reading frame [4], and a related enzyme strongly prefers codons ending in adenine [5]. Public genomes and metagenomes show that spacer ends from one *Microcystis* RT-Cas1 array also tend to follow the frame (Fig. 1a). Of 2,850 spacers matching predicted genes of other bacteria, 801 started five nucleotides after an in-frame codon ending in adenine, compared with 452 expected from local sequence alone (Fig. 1b). Two laboratory RT-Cas1 systems lacked this signature, but some relatives of the *Microcystis* system shared its frame preference. Many loci of this cyanobacterial RT-Cas1 lineage also encode a protein predicted to fold like RelE. These findings suggest that the lineage may store fragments of foreign mRNA cleaved on translating ribosomes (Fig. 1a).

![Unlike Marinomonas spacers, Microcystis spacers tend to start five nucleotides after a codon ending in adenine, where a nuclease may cut foreign mRNA on a ribosome, and bar charts show this start in 28% of spacers against 16% expected and a predicted RelE-like gene near cas genes in 51% of the lineage's genomes against 1% of controls.](figures/figure.svg)

**Fig. 1.** *Microcystis* may acquire CRISPR spacers from foreign mRNA cleaved on translating ribosomes. (a) Spacers of its reverse transcriptase–Cas1 fusion (RT-Cas1) preferentially start five nucleotides (nt) after an in-frame codon ending in adenine, a signature that spacers of the *Marinomonas* lab system lack. Cleavage by a relative of the ribonuclease RelE would leave this gap only after trimming or incomplete reverse transcription. Dashes mark proposed steps, and N denotes any base. (b) Of 2,850 *Microcystis* spacers matching predicted genes of other bacteria, 801 (28%) show the signature, compared with 452 (16%) expected from local sequence. (c) The gene for DUF11026, a predicted RelE relative untested for nuclease activity, lies near *cas1* or *cas2* in 179 of 351 cyanobacterial genomes (51%) with *Microcystis*-type RT-Cas1, compared with 5 of 463 control genomes (1%) with other reverse transcriptase systems. Within clades, however, this gene was not significantly associated with a preferred reading frame in spacers.

## Outcome

_None._

## Evidence

### E1. Sequence matches to foreign genes show that spacers of one *Microcystis* RT-Cas1 array preferentially start five nucleotides after an in-frame codon ending in adenine.

Public sequences were searched for the sources of spacers in *Microcystis* array A, which lies beside an RT-Cas1 gene. In a narrower search, nearly all spacers matching a gene were antisense to its mRNA, and most of these traced to one uncultured alphaproteobacterial order (JAJTHO01) or to contigs sharing its sequences. The source genes were few (39 of the 9,783 genes in six JAJTHO01 genomes), and across all sources the spacers of a wider search (below) fell in 347 gene families, 40 of which contained half of these spacers. Of the 549 antisense spacers in the narrower search, 255 (46%) started at codon position 2, compared with one-third expected by chance. In a wider search, 801 of 2,850 spacers matching predicted genes of other bacteria started five nucleotides after an in-frame codon ending in adenine (the codon signature), compared with 452 expected from local sequence (Fig. 2a). If RT-Cas1 simply favored certain bases, as a *Vibrio* homolog does [6], adenine five nucleotides upstream of the start (position −5) would be equally enriched in every frame. Instead, enrichment was stronger when this position ended a codon, with an odds ratio of 3.1 after correction for local sequence (interval 2.7–3.5; unadjusted, 2.7, or 2.1 with one spacer per gene family; Fig. 2b). This odds ratio (the codon ratio) was only 1.0 for *Microcystis* array B, which targets many of the same genes but has a separate reverse transcriptase and Cas1. The link to the reading frame in array A could arise if RT-Cas1 captures downstream fragments of mRNAs cleaved on translating ribosomes (Fig. 1a).

![Under drawings of a spacer starting five nucleotides after a codon ending in adenine and of that adenine in each frame, bars show that 28% of Microcystis array A spacers start this way against 16% expected, and that the odds ratio for adenine at a codon end is 3.1 in array A against 1.0 in control array B.](figures/ev-mark-chart.svg)

**Fig. 2.** Spacers of *Microcystis* CRISPR array A, which adjoins a reverse transcriptase–Cas1 fusion (RT-Cas1) gene, preferentially start five nucleotides (nt) after an in-frame codon ending in adenine. (a) Of 2,850 spacers matching predicted foreign genes, 801 (28%) start there, compared with 452 (16%) expected from local sequence. N denotes any base. (b) The odds ratio, corrected for local sequence, compares adenine enrichment five nucleotides upstream of spacer starts (−5) between codon ends and other frames. The odds ratio is 3.1 in array A (whiskers, interval 2.7–3.5) and 1.0 in the control, *Microcystis* array B, which has separate RT and Cas1 proteins.

**Limitations.** The reading-frame link could arise without mRNA cleavage if reverse transcriptase halts at paused ribosomes. Foreign spacers may have come from DNA and been selected for antisense orientation; they almost never showed reverse-transcriptase fold-back ends [2].

- **Data:** Public genome assemblies (D1); SRA raw reads (D2); Pfam 39.0 families (D4)
- **Inputs:** 10,003 array A spacers (4,570 from assemblies and 5,433 from raw reads) for the narrower search. GTDB, JGI IMG, and other assemblies, including JAJTHO01 genomes GCA_046313015.1 and GCA_044372405.1. Raw reads from PRJNA662092 and 60 lake sequencing runs, contigs of 101 bloom metatranscriptomes, and Pfam 39.0. For the wider search, about 1,100 further sequencing runs, 41,201 spacer ends of array A (11,267 spacers recovered at both ends), and lake metagenome assemblies.
- **Method:** A custom program matched spacers with up to two mismatches, once per site. The wider search matched spacer ends (31 nucleotides with up to two mismatches, or 25 exactly). Genes were predicted with Prodigal, and local sequence comprised bases −7 to −3. The five-nucleotide gap, an exploratory choice, ranked first among 492 combinations of frame, base, and distance. Base preference was modeled without frame in 994 matches pooled from the narrower search and an overlapping one, using cross-validated, ridge-penalized conditional logistic regression against starts shifted by up to 24 nucleotides. Fold-back ends, which resemble those of self-primed cDNA [2], were scored as a sign of copying by the reverse transcriptase.
- **Outputs:** The codon position and flanking bases of each matched spacer. The 549 antisense spacers of the narrower search cover 547 sites, 216 genes, and 123 protein families.

### E2. Reanalyzed laboratory data show that two other RT-Cas1 enzymes, one in *Marinomonas* and one expressed in *Escherichia coli*, acquire spacers without this codon signature.

Public amplicon data from *Marinomonas mediterranea* were reanalyzed to test whether acquisition from RNA is enough to produce the codon signature, a start five nucleotides after an in-frame codon ending in adenine. This bacterium is known to acquire spacers from RNA in vivo [7], using a Cas6-RT-Cas1 fusion from outside the lineage of *Microcystis* array A. However, across 9,959 spacer ends from the wild-type enzyme, adenine five nucleotides upstream (position −5) was not linked to the reading frame. The codon ratio, which exceeds 1 when there is such a link, was 0.96, whereas array A gave 3.4 in the same analysis (3.1 in the wider search; Fig. 3a). The signature was also absent from 2,128 gene-matched spacers acquired in *E. coli* by a second laboratory RT-Cas1 system, Record-seq [8]. Among the 798 that start at codon position 2, where the signature would lie, adenine occupied −5 in 19% and 21% (442 and 356 starts in the two orientations), compared with a background of 22% (Fig. 3b). Acquisition by RT-Cas1 and its partner Cas2, which both laboratory systems include, is therefore not sufficient to produce the signature in these hosts. A role for the ribosome is accordingly proposed only for the lineage of array A.

![Below an mRNA on which a spacer starts five nucleotides after a codon ending in adenine, columns show that the codon ratio is 0.96 in Marinomonas against 3.4 in Microcystis array A, and that 19% and 21% (two orientations) of spacers acquired in E. coli that start at codon position 2 have adenine at −5 against a background of 22%.](figures/ev-control-chart.svg)

**Fig. 3.** Two laboratory reverse transcriptase–Cas1 (RT-Cas1) enzymes acquire spacers without the codon signature, a start five nucleotides after an in-frame codon ending in adenine (top, where N is any base). (a) The codon ratio exceeds 1 when adenine at this position (−5) favors codon ends. The ratio is 3.4 (2.5–4.7) for the reference, *Microcystis* CRISPR array A, but 0.96 (0.88–1.04) for *Marinomonas*. Parentheses and whiskers give intervals. (b) Of the gene-matched spacers that the second enzyme acquired in *Escherichia coli* and that start at codon position 2, 19% and 21% (two orientations) have adenine at −5, compared with a background of 22%, the frequency expected without enrichment.

**Limitations.** The signature could reflect ordinary mRNA decay, which in some bacteria leaves ends at the same codon position [9]. The reading-frame link remained unresolved even for array A spacers that, like the *Marinomonas* spacers, are host-derived.

- **Data:** Marinomonas amplicon runs (D3); SRA raw reads (D2); Public genome assemblies (D1)
- **Inputs:** Amplicon runs of *M. mediterranea* MMB-1 arrays (SRP066108, SRP142733), comprising 301 with the wild-type enzyme, 36 with an altered Cas6 domain, and 20 controls with no active reverse transcriptase added. Contigs of this strain (SRR2914031, 4.63 Mb). 2,128 Record-seq spacers in genes, and exact matches to *E. coli* BL21(DE3). Matched antisense spacers of arrays A and B.
- **Method:** The odds that −5 is the last base of a codon were calculated separately for starts with adenine and with other bases at this position. Each value was normalized to the expectation from the five bases centered on −5 in the same genes, and the quotient of the two gave the codon ratio. One custom program scored *Marinomonas* and both *Microcystis* arrays. Record-seq spacers were scored by the frequency of adenine at −5 among starts at codon position 2, against its frequency at the other third codon bases from −14 to −1.
- **Outputs:** A codon ratio and interval for each system, and the frequency of adenine at −5 in Record-seq spacers.

### E3. Stop codon counts in the spacers themselves reveal a preferred reading frame in the *Microcystis* array and in some of its cyanobacterial relatives.

To detect a reading frame without knowing the source genes, stop codon triplets were counted in all three frames of each spacer. Because coding sequence lacks in-frame stop codons, spacers that start at a preferred codon position should contain few stop triplets in one frame. The stop ratio, which divides the count in that frame by the mean of all three, then falls below 1. In public assemblies, the spacers of *Microcystis* array A showed this frame signal, with ratios of 0.73–0.80, compared with 0.95–0.97 expected from base composition (Fig. 4). The signal persisted in spacers without a known source and, more weakly, in spacers from raw reads (ratio 0.88), but it was absent from array B (0.99–1.03). Other cyanobacterial loci of the same RT-Cas1 lineage were then grouped by the gene downstream of *cas2*. Loci with ParE_like or DUF11026, two predicted relatives of the ribonuclease RelE, showed the signal, whereas loci with the flavodoxin-like DUF2325 did not (Fig. 4). However, the signal also appeared at loci without any of these genes downstream, nearly all in genomes that encode ParE_like elsewhere. The preference for one reading frame thus extends beyond array A to part of its lineage.

![Under drawings of a spacer read in three frames, with and without a frame poor in stop codons, a dot and range plot shows stop ratios of 0.73–0.80 for Microcystis array A against 0.95–0.97 expected and 0.99–1.03 for control array B, 0.86–0.91 for three classes of cyanobacterial relatives and 1.00 for DUF2325 loci.](figures/ev-stops-chart.svg)

**Fig. 4.** CRISPR spacers of *Microcystis* array A and some cyanobacterial relatives show a preferred reading frame. The stop ratio divides stop codon counts in one frame by the three-frame mean, falling below 1 when that frame has fewer stops (top, positions illustrative). Boxes (middle) span ratios for array A in public assemblies (0.73–0.80), its expectation from base composition (0.95–0.97), and control array B, another *Microcystis* array (0.99–1.03). Dots (bottom) give pooled ratios for related reverse transcriptase–Cas1 loci, grouped by whether the gene downstream of *cas2* encodes ParE_like (0.86), DUF11026 (0.90), DUF2325 (1.00), or none of these (0.91).

**Limitations.** A reading frame signal does not establish ribosome involvement or an RNA source. The signal was not detected in reverse transcriptase systems overall, or in two array families within the *Microcystis* array’s own lineage.

- **Data:** Public genome assemblies (D1); SRA raw reads (D2); Pfam 39.0 families (D4)
- **Inputs:** 4.5 million spacers (3,100 repeat families) from GTDB, JGI IMG, and other public assemblies, including 9,053 spacers from relatives of array A. Further spacers from public SRA runs and their contigs, including 5,433 of array A, and 325 from *Arthrospira* amplicons (SRP107814). Sequences of 254 RT-Cas1 proteins, and Pfam 39.0 profiles including ParE_like (PF24732) and DUF2325 (PF10087).
- **Method:** A custom program extracted spacers, merged near-duplicates and counted stop triplets in each frame from the spacer start. The lineage was defined as RT-Cas1 proteins more than 50% identical to that of array A, and its phylogeny was built with FastTree. Loci were classified with HMMER, and the ratio for each class pooled spacers from public assemblies with those from SRA runs and their contigs. Intervals came from resampling repeats or genomes.
- **Outputs:** A stop ratio for each repeat family and each class of loci, with the ratio expected from base composition.

### E4. Structure models and gene neighborhoods show that many loci of this RT-Cas1 lineage encode a protein predicted to fold like RelE toxins, which cleave mRNA on ribosomes.

Structure models of two small proteins encoded in the *Microcystis* RT-Cas1 lineage, DUF11026 and ParE_like, matched the RelE-family toxin YoeB (TM-scores 0.64–0.75, where 0.5 marks a shared fold; Fig. 5). Several members of this family cleave mRNA in the ribosomal A site, including RelE [4], the CRISPR effector Cami1 [10], and *Mycobacterium tuberculosis* HigB, which strongly prefers codons ending in adenine [5]. Such a nuclease could supply RT-Cas1 with fragments whose ends follow the reading frame. Gene neighborhoods fit this role for DUF11026, which one survey linked to CRISPR systems [11]. Its gene lay near *cas1* or *cas2* in 179 of 351 cyanobacterial genomes with this lineage, against 5 of 463 with other reverse transcriptase systems (Fig. 1c). In *Microcystis*, it occupied this position in 8 of 17 assemblies with array A but was absent from the array B locus. Within the lineage, most genomes without DUF11026 encoded ParE_like (111 of 172). This gene, too, often lay near *cas2* in cyanobacteria outside the order Cyanobacteriales (30 of 47 copies), but none of the 352 copies within that order, which includes *Microcystis*, did so. Judged by predicted fold, gene position, and lineage alone, both proteins are candidates for the unknown enzyme that produces the spacer ends.

![A predicted DUF11026 protein and the solved structure of E. coli YoeB are shown separately and superposed, revealing similar folds.](figures/ev-fold-structure.svg)

**Fig. 5.** The predicted fold of a DUF11026 protein resembles the RelE-family protein YoeB. The ESMFold2 model (orange, from GCA_000316575, mean pLDDT 75), one example of three, is superposed on solved *E. coli* YoeB (gray, PDB 2A6R chain A). The structures align over 80 residues at a root-mean-square deviation of 2.3 Å. The TM-score is 0.70 by the model’s 89 residues and 0.73 by the reference’s 84. Unaligned parts are pale. ParE-like proteins are modeled separately.

**Limitations.** An ordinary HigB-type toxin, rather than either untested candidate, could make the cuts. Spacer starts lack the stop-codon clustering seen with overexpressed RelE and show a five-nucleotide offset that known ribosomal A-site cuts alone would not produce.

- **Data:** Public genome assemblies (D1); Pfam 39.0 families (D4); PDB toxin structures (D5)
- **Inputs:** 351 cyanobacterial GTDB genomes with this RT-Cas1 lineage, scored for both genes, and 463 with other reverse transcriptase systems, searched for DUF11026. 967 cyanobacterial genomes searched separately for ParE_like. Pfam 39.0 profiles PF35095 (DUF11026), PF24732, PF10087, and PF05635. PDB structures 2A6R, 9LEW, 4Q2U, 8PHB, 4MCT, 4ZSN, 3KXE, 5CW7, 5CZF, and 6XRW. Reads of *Microcystis* cultures (PRJNA351875, PRJNA507251).
- **Method:** DUF11026 was sought only in the 1.5 kb around *cas1* and *cas2*, using jackhmmer on six-frame translations and starting from the Pfam model. A ParE_like gene was counted as near *cas2* if it lay within 3 kb. ESMFold2 models of three DUF11026 proteins (pLDDT 75–79) and seven ParE_like proteins (pLDDT 81–95) were compared with known structures using Foldseek and TM-align.
- **Outputs:** TM-scores for each model, and the presence and position of each gene in each genome.

## Validation

_None._

## Follow-ups

*If some cyanobacteria acquire CRISPR spacers from foreign mRNA cleaved on translating ribosomes…*

### Q1. Do neighboring bacteria send selected mRNAs into *Microcystis* to be made into working proteins?

Exporting mRNA would let one bacterium direct protein synthesis in another without transferring genes. *Vibrio cholerae* releases vesicles enriched for certain mRNAs [12], and *Arabidopsis* vesicles deliver mRNAs that a fungal pathogen translates, reducing infection [13]. *Microcystis* may likewise translate imported messages: it carries spacers antisense to a small set of alphaproteobacterial mRNAs, and some strains encode a predicted RelE-like protein that might cut the mRNAs on ribosomes. An answer could show whether CRISPR, besides fighting viruses, guards against manipulation by other cells.

### Q2. Does recognizing a previously recorded mRNA switch on the cleavage that supplies new spacers?

Immune systems that learn from mRNA could limit autoimmunity by sampling mainly when invaders are present. In *Pectobacterium atrosepticum*, spacers matching plasmids stimulate further acquisition [14], and antisense spacers in *Microcystis* might do likewise on meeting an mRNA. Type III CRISPR systems signal such matches using cyclic oligoadenylate, which activates a ribonuclease [15] from the cyanobacterium *Synechocystis* and might also trigger the cleavage proposed to supply spacers in *Microcystis*. An answer could show whether one cut both stops a foreign message and updates immune memory.

## Data sources

### D1. Public genome assemblies

GTDB, JGI IMG, and GenBank genomes of *Microcystis*, related cyanobacteria, and JAJTHO01 targets

- [GCA_009995725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009995725.1/)
- [GCA_007095925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_007095925.1/)
- [GCA_046313015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046313015.1/)
- [GCA_044372405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044372405.1/)
- [GCA_046318675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046318675.1/)
- [GCA_046318555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046318555.1/)
- [GCA_046342155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046342155.1/)
- [GCA_046302895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046302895.1/)
- [GCA_046338525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046338525.1/)
- [GCA_947458235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947458235.1/)
- [GCF_032813545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032813545.1/)

### D2. SRA raw reads

*Microcystis* culture, colony, and lake reads, bloom metatranscriptomes, and *Arthrospira* amplicons

- [PRJNA662092](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA662092)
- [PRJNA351875](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA351875)
- [PRJNA507251](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA507251)
- [SRR1601410](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1601410)
- [SRR1601408](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1601408)
- [SRR28956723](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28956723)
- [SRP107814](https://www.ncbi.nlm.nih.gov/sra/?term=SRP107814)
- [SRR8256175](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8256175)
- [GSE153497](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE153497)

### D3. Marinomonas amplicon runs

Spacer amplicons of *Marinomonas mediterranea* MMB-1 arrays and contigs of the strain

- [SRP066108](https://www.ncbi.nlm.nih.gov/sra/?term=SRP066108)
- [SRP142733](https://www.ncbi.nlm.nih.gov/sra/?term=SRP142733)
- [SRR2914031](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2914031)

### D4. Pfam 39.0 families

Protein families DUF11026, ParE_like, DUF2325, and a four-helix bundle used to type loci

- [PF35095](https://www.ebi.ac.uk/interpro/entry/pfam/PF35095/)
- [PF24732](https://www.ebi.ac.uk/interpro/entry/pfam/PF24732/)
- [PF10087](https://www.ebi.ac.uk/interpro/entry/pfam/PF10087/)
- [PF05635](https://www.ebi.ac.uk/interpro/entry/pfam/PF05635/)

### D5. PDB toxin structures

Known RelE-superfamily toxin structures used for fold comparison

- [2A6R](https://www.rcsb.org/structure/2A6R)
- [9LEW](https://www.rcsb.org/structure/9LEW)
- [4Q2U](https://www.rcsb.org/structure/4Q2U)
- [8PHB](https://www.rcsb.org/structure/8PHB)
- [4MCT](https://www.rcsb.org/structure/4MCT)
- [4ZSN](https://www.rcsb.org/structure/4ZSN)
- [3KXE](https://www.rcsb.org/structure/3KXE)
- [5CW7](https://www.rcsb.org/structure/5CW7)
- [5CZF](https://www.rcsb.org/structure/5CZF)
- [6XRW](https://www.rcsb.org/structure/6XRW)

## References

1. Silas et al. 2017, mBio. “On the Origin of Reverse Transcriptase-Using CRISPR-Cas Systems and Their Hyperdiverse, Enigmatic Spacer Repertoires.” Deep sequencing of *Arthrospira platensis* RT-linked type III-B spacers found very few traceable matches, and few matches among RT-associated spacers genome-wide, mostly DNA phages. [Link](https://doi.org/10.1128/mbio.00897-17)
2. Mohr et al. 2024, Science Advances. “Mechanisms used for cDNA synthesis and site-specific integration of RNA into DNA genomes by a reverse transcriptase–Cas1 fusion protein.” *Marinomonas mediterranea* RT-Cas1/Cas2 added short untemplated, mainly A, DNA tails to RNA 3′ ends, enabling integration; acquired spacers were uniformly distributed across source genes, with RNase-generated fragments proposed. [Link](https://doi.org/10.1126/sciadv.adk8791)
3. Chi & White 2024, Biochemical Journal. “RNA processing by the CRISPR-associated NYN ribonuclease.” The *Bacteroides fragilis* type III-B NYN was a manganese-dependent nonspecific endoribonuclease proposed to trim crRNAs, with a speculative, untested role trimming RNA protospacers for adaptation. [Link](https://doi.org/10.1042/bcj20240151)
4. Hwang & Buskirk 2016, Nucleic Acids Research. “A ribosome profiling study of mRNA cleavage by the endonuclease RelE.” Ribosome profiling in *Escherichia coli* showed RelE cleaved mainly after the second A-site nucleotide, revealing reading frame, preferring C upstream and G downstream of cuts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5224514/)
5. Mansour et al. 2022, Nature Communications. “Substrate recognition and cryo-EM structure of the ribosome-bound TAC toxin of *Mycobacterium tuberculosis*.” *Mycobacterium tuberculosis* HigB-TAC cleaved only translated mRNA, in frame after the second nucleotide of A-site codons, preferring CCA, with the third-position adenosine essential in vitro and strongly preferred in vivo. [Link](https://doi.org/10.1038/s41467-022-30373-w)
6. González-Delgado et al. 2019, Nucleic Acids Research. “Spacer acquisition from RNA mediated by a natural reverse transcriptase-Cas1 fusion protein associated with a type III-D CRISPR–Cas system in *Vibrio vulnificus*.” An RT-Cas1 fusion from a *Vibrio vulnificus* type III-D system acquired spacers from RNA, requiring two Cas2 proteins and several sequence-specific features for acquisition and integration. [Link](https://doi.org/10.1093/nar/gkz746)
7. Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a reverse transcriptase–Cas1 fusion acquired RNA-derived spacers in vivo, RT-dependently, and with Cas2 ligated RNA into CRISPR arrays in vitro. [Link](https://doi.org/10.1126/science.aad4234)
8. Schmidt et al. 2018, Nature. “Transcriptional recording by CRISPR spacer acquisition from RNA.” The first description of Record-seq. [Link](https://doi.org/10.1038/s41586-018-0569-1)
9. Huch et al. 2023, Nature Microbiology. “Atlas of mRNA translation and decay for bacteria.” Degradome sequencing across 96 bacteria found 3-nt-periodic 5′P decay ends, and *Synechocystis* and *Caulobacter* (RNase J plus E) showed a −1U/+1A cleavage preference. [Link](https://doi.org/10.1038/s41564-023-01393-z)
10. Mogila et al. 2023, Science. “Ribosomal stalk-captured CARF-RelE ribonuclease inhibits translation following CRISPR signaling.” The type III CRISPR effector Cami1, a RelE fusion activated by cyclic tetra-adenylate, cleaved mRNA exposed at the ribosomal A site. [Link](https://doi.org/10.1126/science.adj2107)
11. Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” A survey of CRISPR systems and CRISPR-linked gene modules, which lists a DUF11026 protein as UAS-171. [Link](https://doi.org/10.1126/science.adi1910)
12. Langlete et al. 2019, Frontiers in Microbiology. “Vesicles From Vibrio cholerae Contain AT-Rich DNA and Shorter mRNAs That Do Not Correlate With Their Protein Products.” Some mRNAs were highly enriched in extracellular vesicles of *Vibrio cholerae* compared with whole cells, and shorter transcripts tended to be more enriched. [Link](https://doi.org/10.3389/fmicb.2019.02708)
13. Wang et al. 2023, Cell Host & Microbe. “Plant mRNAs move into a fungal pathogen via extracellular vesicles to reduce infection.” *Arabidopsis thaliana* delivered mRNAs in extracellular vesicles into the fungal pathogen *Botrytis cinerea*, where they were translated; the proteins from two of them were detrimental to infection. [Link](https://doi.org/10.1016/j.chom.2023.11.020)
14. Richter et al. 2014, Nucleic Acids Research. “Priming in the Type I-F CRISPR-Cas system triggers strand-independent spacer acquisition, bi-directionally from the primed protospacer.” In the type I-F CRISPR system of *Pectobacterium atrosepticum*, existing spacers that matched plasmids stimulated the acquisition of up to nine new spacers, a process called priming. [Link](https://doi.org/10.1093/nar/gku527)
15. Ding et al. 2022, Frontiers in Microbiology. “Enzymatic properties of CARF-domain proteins in Synechocystis sp. PCC 6803.” Purified Csx1 from *Synechocystis* was a ribonuclease dependent on cyclic tetraadenylate, one of the second messengers that type III CRISPR systems make on recognizing target RNA. [Link](https://doi.org/10.3389/fmicb.2022.1046388)

## Related conjectures

- [140. Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites](../../02-gene-editors/140-rare-reverse-transcriptasecas1-module/conjecture.md)
- [243. Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2](../../02-gene-editors/243-crispr-capture-of-reverse-transcribed-dna/conjecture.md)
- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)
- [189. CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/189-crispr-like-arrays-inside-phage-genes/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/105

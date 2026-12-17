---
id: 110
title: "Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Mobile elements", "Horizontal transfer", "Gene evolution", "Gut", "Mobile genetic elements", "Horizontal gene transfer", "Gene gain and loss", "Retroelements", "Gene transfer", "Noncoding RNA", "Microbiology", "Molecular evolution", "retroposition", "reverse transcriptase", "horizontal gene transfer", "Gut and rumen Clostridia; Saccharibacteria and TANB77 donors", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads"]
related: [140, 7, 105, 243]
version: 3
released_at: "2026-12-17T16:19:58Z"
source: "https://conjectures.claude.com/genome-gazing/110"
---

# 110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs

## Teaser

Of ten gene copies fully traced to their source in ruminant gut metagenomes, three span a whole predicted mRNA, from transcription start to terminator.

## Significance if true

Animals and plants have gained new genes by retroposition, in which an mRNA is reverse transcribed and its DNA copy is inserted into the genome. Bacteria are not known to copy genes in this way and are thought to acquire foreign genes as DNA. If the conjecture is correct, some gut Clostridia would be an exception, turning whole mRNAs, including those of distantly related bacteria, into heritable gene copies. Genes could thus pass between bacterial species as RNA.

## Summary

A bacterial reverse transcriptase (RT) fused to Cas1 can convert RNA fragments into CRISPR spacers [1], and reverse transcription of mRNA has been proposed to generate integron gene cassettes [2][3][4], whose 59-base elements could derive from terminators in the transcript [5]. From an in vitro test, Shimamoto and colleagues (1998) suggested that retron RTs might turn some cellular mRNAs into cDNA and contribute to gene duplication [6]. Genomes of some Clostridia now reveal an RT encoded without a nearby *cas1*, together with a noncoding RNA (ncRNA) whose sequence flanks inserted genes (Fig. 1a). Inserts derived from mRNA would end in a transcription terminator. In metagenomes mostly from mouse, pig, and ruminant guts, 265 of 457 sequences just upstream of the ncRNA end this way, compared with 21–102 in three control sets. Moreover, of ten copies from ruminant guts that were traced to their source genes at both ends, three span a whole predicted transcript (Fig. 1c), and two of these match genes from another phylum. In gut Clostridia, the RT may therefore convert whole bacterial mRNAs, even foreign ones, into DNA and insert the new gene copies beside its ncRNA sequence (Fig. 1a).

![A foreign gene passes to typical bacteria as DNA, whereas in some gut Clostridia a reverse transcriptase is proposed to copy its whole mRNA into a new gene between ncRNA repeats, and bars show that 265 of 457 putative copies end in terminators and three of ten traced copies span a predicted transcript, both above controls.](figures/figure.svg)

**Fig. 1.** A reverse transcriptase (RT) of gut Clostridia may convert whole mRNAs into gene copies. (a) Bacteria are thought to acquire foreign genes as DNA (left), whereas the RT may copy a donor bacterium’s mRNA (even from another phylum) into DNA that is inserted between noncoding RNA (ncRNA) repeats (right). The promoter is not copied. Solid outlines mark observed features, and dashed outlines mark proposed ones. (b) Of 457 putative copies (sequences just upstream of the ncRNA), 265 end in a transcription terminator, compared with 102 in the reverse complement, the highest of three controls (the same sequences dinucleotide-shuffled, reversed, or reverse-complemented). (c) Of ten copies from ruminant gut metagenomes traced to their source genes at both ends, three match both the predicted transcription start and the terminator (edges of shading), although fewer match the start than expected for whole mRNAs. In the genomic background (positions just outside genes in the three donor genomes), each kind of transcript end occurs at no more than 7.9% of positions.

## Outcome

_None._

## Evidence

### E1. Genome assemblies show that some Clostridia encode an RT without a nearby *cas1* and that, in several genomes, repeats of an associated ncRNA sequence flank genes.

A survey of 22,004 genomes from the Clostridia and Saccharimonadia (Saccharibacteria) found 21 with an operon that encodes an RT, a single-stranded DNA-binding protein (SSB), a helicase, and an accessory protein. Unlike the RT that makes CRISPR spacers [1], this RT did not have *cas1* within 10 genes. Four families of DNA recombinases and integrases were not found in this window either, although 17% of all 15,724 RT genes examined had a member of these families nearby. Some of the operons were, however, accompanied by an ncRNA sequence. In ten of the surveyed genomes, repeats of this sequence flanked a total of 12 inserts, all but one of which contained genes. At one site in the clostridial genus *Catonella*, genes and ncRNA sequence appear to have arrived together, because both were present in two genomes from a single saliva metagenome [7] but absent from this site in *C. massiliensis*. The RT itself suggests how the junctions between genes and ncRNA could form. It most resembles group II intron RTs, which can switch directly from one template to another in vitro [8], and such a switch could join an mRNA and the ncRNA in a single cDNA.

**Limitations.** The inserts could move as DNA rather than being copied from mRNA. The RT operon was not found in 54 of 65 genomes containing the ncRNA sequence, although draft assemblies could miss it.

- **Data:** GTDB genomes; Mouse gut metagenomes (D5); Human-associated metagenomes (D6); Rumen RNA-seq (D7)
- **Inputs:** The surveyed genomes were species representatives from release 232 of the Genome Taxonomy Database (GTDB). Operon proteins came from GCA_000687695.1, GCA_017634975.1 and GCA_017538995.1, and metagenome assemblies supplied 97 operon loci, some from the strain of GCA_017554745.1. The *Catonella* genomes were GCF_016651435.1 and, from the saliva metagenome [7], GCA_916438995.1 and GCA_916439065.1 (reads in PRJDB9452 and DRP005925). Rumen RNA-seq was used to examine the strand (PRJNA1208957), 3′ end (PRJEB83989), and 5′ end (PRJNA666417, PRJNA673210) of the ncRNA.
- **Method:** RT genes (RVT_1) and their neighbors were annotated with Pfam-A 39.0, and RTs were classified by profile score. A locus was counted as the operon if an SSB gene and a VapE-like gene lay upstream of the RT, the latter within four genes. Two genomes (GCA_963540885.1, GCA_900769175.1) were added manually. Repeats of the ncRNA were located by sequence similarity with a custom program.
- **Outputs:** The survey gave the gene order of each operon, the recombinase genes near each RT, the ncRNA repeats in each genome, and the length and gene content of each insert.

### E2. Gut metagenome assemblies show that sequences joined to this ncRNA often end in a transcription terminator but seldom begin just after a full promoter.

To test whether the inserts derive from mRNAs, junctions with the ncRNA sequence were collected from the contigs of 2,900 runs, mostly of mouse, pig, and ruminant gut metagenomes. A copy of an mRNA should have a terminator at its 3′ junction, just upstream of the ncRNA. Indeed, 265 of the 457 distinct upstream sequences ended in an intrinsic terminator (181 of 344 when variants with small indels were merged), compared with 21–102 in three control sets (Figs. 1b, 2a). A complete copy should also begin just after the promoter of its source (donor) gene. Of 50 copies whose 5′ end was traced to a donor, however, only 9 began just after a full promoter (−35 and −10 elements), although this was more than at shifted control positions (0–3 copies; Fig. 2b). Finally, 3′ junctions from a separate, partly overlapping set of contigs and long reads were aligned with reference genomes to identify the donor bacteria, and about one in ten could be assigned. Of these 59 junctions, some of which share a donor site, 46 matched the two families that carry the RT operon (Lachnospiraceae and Saccharofermentanaceae), three matched other Clostridia, and ten matched Saccharibacteria. Most apparent donors are thus relatives of the operon’s carriers, but some belong to another phylum.

![Two column charts on one scale, each under a small map of the end that was tested, show that 265 of 457 sequences end in a terminator, against 102 in the reverse-complemented control, and 9 of 50 copies begin just after a full promoter, against at most 3 at shifted positions.](figures/ev-ends-chart.svg)

**Fig. 2.** Putative mRNA copies joined to the noncoding RNA (ncRNA) often end, but seldom begin, as complete copies should. (a) Of 457 distinct sequences upstream of the ncRNA, mostly from gut metagenomes, 265 (58%) end in an intrinsic terminator, compared with 22, 21, and 102 when the same sequences are shuffled, reversed, or reverse-complemented, respectively. (b) Of 50 copies traced to their source genes, 9 (18%) begin just after a full promoter (−35 and −10 elements), compared with 0–3 when their start positions are shifted. Control bars show the highest control values (22% in a, 6% in b).

**Limitations.** The ncRNA could belong to an element that inserts after existing terminators [9] rather than joining mRNA copies. Only 16 of 50 copies began just after a −10 promoter motif, although at least half were expected to.

- **Data:** Ruminant gut metagenomes (D3); Pig gut metagenomes (D4); GTDB genomes
- **Inputs:** Contigs from 2,900 public SRA runs were used if they contained nucleotides 1–24 of any of 16 ncRNA variants. Donors were sought among the 199,776 species representatives of GTDB release 232.
- **Method:** A custom program used Hamming distance to cluster the sequences beside each ncRNA end. A terminator was counted if a hairpin and U tract lay within 14 nucleotides (nt) of the junction. The two elements of a full promoter had to have σ70 spacing, and a −10 motif (TANNNT) had to lie 4–10 nt before the copy. Counts were repeated at 14 shifted control positions for full promoters and at 8 or 9 for −10 motifs. The expectation for the −10 motif was specified in advance, and all counts were compared with their controls without a statistical test. A donor was assigned if a match ending at the ncRNA spanned at least 70 nt at 93% identity or more.
- **Outputs:** The analysis gave the distinct sequences at each junction, the fraction of observed and control sequences with each feature, and the taxonomic family of each best donor match.

### E3. Ruminant gut metagenomes nevertheless show that three of ten copies traced at both ends span the whole predicted transcript of their donor gene.

The first full-length copy, found in water deer stomachs, lies between two ncRNA repeats, with 142 DNA reads supporting its 5′ junction and 112 supporting its 3′ junction, and read pairs place it beside the RT operon in Lachnospiraceae. However, its 810 nucleotides (nt) are identical to a lipoprotein gene from UMGS1663, an uncultured clostridium of a different order (TANB77). The copy begins at this gene’s predicted transcription start, 6 or 7 nt downstream of the −10 box, and ends at the last T of its terminator (Fig. 3a). Both kinds of boundary are uncommon in the genomic background, where each is found at about 0.5% of random positions and no more than 7.9% of positions just outside genes in the donors (Fig. 3b). The other two full-length copies match genes from a different phylum, in two species of *Nanosyncoccus* (Saccharibacteria; Fig. 3a). One copy is identical to a donor contig and the other is about 96% identical to a donor allele, although the versions in the donors’ reference genomes are incomplete or more divergent. At its 5′ end, the identical *Nanosyncoccus* copy joins an operon fragment rather than the ncRNA; among the 50 inserts with the ncRNA on both sides, two of nine traced copies are full-length. If the three genes had left their donors as DNA cassettes already joined to the ncRNA, the donors should contain the ncRNA sequence. Yet this sequence was not found in their genomes or in 10,945 genomes of Saccharibacteria and other Patescibacteria. Its absence argues against such cassettes, and reads from the donor locus exclude them for the 810-nt copy.

![Three gene copies, identical or about 96% identical to their donor genes, run from the predicted start to the terminator and seven do not, and a column for these 3 of 10 copies is taller than two control columns of at most 7.9% and 0.5% per end.](figures/ev-copies-chart.svg)

**Fig. 3.** Three of ten gene copies traced at both ends in ruminant gut metagenomes span their donor gene’s whole predicted transcript. (a) These copies align with genes of their apparent donors, the clostridium UMGS1663 and two *Nanosyncoccus* species, from the predicted start downstream of the promoter’s −10 box through the terminator. (b) Bars compare the percentage of copies matching both predicted transcript ends (30%) with the maximum match rate per end in two controls: positions just outside genes in the three donor genomes (7.9%) and random positions in ten Clostridia genomes (0.5%).

**Limitations.** DNA cassettes, rather than reverse-transcribed mRNAs, could explain most of the ten copies. Only 11 of 36 copies in a wider set began at the donor RNA’s start, while at least 14 began inside transcripts.

- **Data:** Ruminant gut metagenomes (D3); Mouse gut metagenomes (D5); Human-associated metagenomes (D6); GTDB genomes; Rumen RNA-seq (D7)
- **Inputs:** Fifty ncRNA-flanked inserts and one further copy were compared with raw reads of 75 runs and with GTDB release 232 genomes, including donors GCA_017934475.1, GCA_017561835.1, and GCA_947307355.1 and recipient GCA_017634975.1. The 810-nt copy was sought in 181 samples from seven ruminant species (PRJNA657455), including water deer runs SRR12529156, SRR12529173, SRR12529154, and SRR12529159. The ncRNA sequence was sought in Patescibacteria genomes from GTDB and in 5,607 newer assemblies, including GCA_057305055.1. Donor RNA was examined in 1,172 gut RNA-seq runs and in rumen metatranscriptomes (PRJNA1208957, PRJNA666417), and newly captured inserts were also sought in mouse gut reads (PRJNA649861, PRJNA1054518).
- **Method:** The ends of each copy were located by alignment with genomes and contigs, and a custom program counted junction reads. Transcription starts were predicted 4–9 nt after a −10 box, which required at least five matches to TATAAT and either an extended TG or a −35 box. Terminators were recognized by their hairpin and T tract. Background rates came from 20,000 random positions in ten Clostridia genomes and from positions 40–80 nt before start codons and 5–60 nt after stop codons in the three donor genomes. A step in RNA-seq read starts 7–11 nt inside a copy was taken to mark a donor RNA 5′ end within about 2 nt of its first base. The expected fractions of copies beginning after a −10 box and at an RNA 5′ end were specified in advance, as were the searches for RNA processing and newly captured inserts.
- **Outputs:** Each copy was described by its donor, sequence identity, junction sequences, type of 3′ end, and distance from the nearest −10 box and start codon. Junction reads were counted for each run.

### E4. Metagenome DNA reads also hint at an RNA template: three tRNA copies upstream of the ncRNA have a 3′ CCA, which exactly matching genes in the same samples lack.

Mature tRNAs end in CCA, which is added after transcription if the gene lacks it. A DNA copy with this added CCA would therefore point to an RNA template. The first of the three copies, a whole tRNA-Thr(UGU), occurred in six metagenomes from separate BioProjects. Forty reads showed it ending in CCA, whereas all 256 reads of the exactly matching gene lacked these bases. The second copy, a tRNA-Val(UAC) from one gut metagenome, likewise ended in CCA in 11 reads, compared with none of 73 reads of the exactly matching gene. The third, a partial tRNA-Val(UAC) from one pig gut sample, adjoined an ncRNA variant that itself begins with CCA, so a mature tRNA end should double this triplet. CCA was indeed doubled in all eight reads across this junction, but not at any of 115 other ncRNA junctions. The exactly matching gene again lacked CCA, both in 543 reads from the pig sample and wherever it occurred in 4,743 Lachnospirales genomes. All three copies thus have the 3′ end of a mature tRNA and could have arisen through an RNA intermediate, as tRNA insertions in *Neurospora* mitochondrial plasmids apparently did [10].

**Limitations.** The copies could instead derive from DNA, because CCA-encoding genes identical to two of them occur in other samples. Expected signs of RNA processing beyond CCA, such as splicing or editing, were not detected.

- **Data:** Pig gut metagenomes (D4); Mouse gut metagenomes (D5); Human-associated metagenomes (D6); GTDB genomes
- **Inputs:** Shotgun reads came from pig fecal run SRR26629434, 31 other runs of that study (PRJNA1034169), three further pig runs (SRR8198133, SRR27829854, SRR27829840), and seven gut, oral, and airway metagenome runs (BioProjects including PRJNA908301). The tRNA genes came from 4,743 representative Lachnospirales genomes, 25,434 Bacillota genomes, and two assemblies of amphibian gut Lachnospiraceae (GCA_062033496.1, GCA_062033558.1).
- **Method:** A custom program collected the reads containing each junction and merged duplicate fragments. Reads that extended at least 3 nt (partial copy) or 5–6 nt (other copies) past tRNA position 73 were sorted by those bases, with each sample’s other reads of the same tRNA as controls. Contigs and genomes were searched for junction sequences of 28–31 nt, and each matching tRNA gene was scored for an encoded CCA.
- **Outputs:** The analysis gave the reads and distinct fragments at each junction, the bases after position 73 in each read, and the numbers of matching tRNA genes that do or do not encode CCA.

## Validation

_None._

## Follow-ups

*If some gut Clostridia reverse transcribe whole mRNAs, even foreign ones, into new gene copies…*

### Q1. Do some gut Saccharibacteria live attached to Clostridia and pass intact mRNA to them?

Because mRNA is short-lived, genes copied from it may record which gut bacteria live in direct contact. So far, the only apparent mRNA donors outside the Clostridia are Saccharibacteria, whose few cultured members grow attached to Actinobacteria [11]. If gut Saccharibacteria also attach to Clostridia, mRNA might cross between the cells, much as two cocultured *Clostridium* species fuse and share RNA [12]. An answer could reveal new hosts for Saccharibacteria and show that attached cells can supply their hosts with genes.

### Q2. Does the noncoding RNA sequence that flanks new gene copies give them a ready-made promoter?

A new gene is useful only once expressed, yet a copied mRNA leaves its promoter behind. In *Symbiodinium* algae, mRNA-derived genes retain a putative promoter motif [13] from a short RNA spliced onto the start of mRNAs. The clostridial noncoding sequence likewise precedes some gene copies, and an antiphage reverse transcriptase of bacteria builds a promoter by copying noncoding RNA [14]. A promoter in the clostridial sequence could show that genes acquired as RNA arrive ready for transcription, however distant their donor.

## Data sources

### D1. Operon genomes

Species-representative Clostridia genomes of GTDB release 232 that encode the RT operon

- [GCA_947644195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947644195.1/)
- [GCA_900318375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900318375.1/)
- [GCA_916439065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_916439065.1/)
- [GCA_000687695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000687695.1/)
- [GCA_002435545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002435545.1/)
- [GCA_034101395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034101395.1/)
- [GCA_910584645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910584645.1/)
- [GCA_934316845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_934316845.1/)
- [GCA_937902905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937902905.1/)
- [GCA_045617725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045617725.1/)
- [GCA_934394985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_934394985.1/)
- [GCA_963540885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963540885.1/)
- [GCA_017634975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017634975.1/)
- [GCA_947169935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947169935.1/)
- [GCA_045629005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045629005.1/)
- [GCA_017427415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017427415.1/)
- [GCA_017554745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017554745.1/)
- [GCA_946537885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_946537885.1/)
- [GCA_017519205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017519205.1/)
- [GCA_017538995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017538995.1/)
- [GCA_900769175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900769175.1/)

### D2. Donor and ncRNA genomes

Donor genomes, genomes with ncRNA repeats, tRNA gene references, and *Catonella* genomes of the insertion site

- [GCA_017934475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017934475.1/)
- [GCA_017542245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017542245.1/)
- [GCA_017551665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017551665.1/)
- [GCA_024696945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024696945.1/)
- [GCA_024698705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024698705.1/)
- [GCA_045598705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045598705.1/)
- [GCA_017561835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017561835.1/)
- [GCA_947307355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947307355.1/)
- [GCA_017527205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017527205.1/)
- [GCA_016290905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016290905.1/)
- [GCA_900318545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900318545.1/)
- [GCA_017430465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017430465.1/)
- [GCA_022510615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022510615.1/)
- [GCA_937989765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937989765.1/)
- [GCA_031546905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031546905.1/)
- [GCA_062035195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062035195.1/)
- [GCA_045594565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045594565.1/)
- [GCF_016651435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016651435.1/)
- [GCA_916438995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_916438995.1/)
- [PRJDB9452](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB9452)

### D3. Ruminant gut metagenomes

Shotgun DNA reads of water deer and other ruminant gut compartments holding the traced copies or their donor genes

- [PRJNA657455](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA657455)
- [SRR12529156](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529156)
- [SRR12529173](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529173)
- [SRR12529154](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529154)
- [SRR12529159](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529159)
- [SRR12529226](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529226)
- [SRR12529210](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529210)
- [SRR12529215](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529215)
- [SRR12529282](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529282)
- [SRR12529033](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529033)
- [SRR12529214](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529214)
- [SRR12529271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529271)
- [SRR32285418](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32285418)
- [ERR14218449](https://www.ebi.ac.uk/ena/browser/view/ERR14218449)
- [SRR37179019](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37179019)

### D4. Pig gut metagenomes

Pig gut and fecal shotgun DNA reads holding the tRNA-Val copy and tRNA-Lys trailers

- [PRJNA1034169](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1034169)
- [SRR26629434](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26629434)
- [SRR8198133](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8198133)
- [SRR27829854](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27829854)
- [SRR27829840](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27829840)

### D5. Mouse gut metagenomes

Shotgun DNA reads used for capture tests

- [PRJNA649861](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA649861)
- [PRJNA1054518](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1054518)

### D6. Human-associated metagenomes

Bacterial reads from seven gut, oral, and airway metagenomes holding tRNA-Thr and tRNA-Val copies

- [PRJNA908301](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA908301)
- [SRR22952337](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22952337)
- [PRJNA1023304](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1023304)
- [SRR33795220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33795220)
- [PRJEB96268](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB96268)
- [ERR15492736](https://www.ebi.ac.uk/ena/browser/view/ERR15492736)
- [PRJNA1332069](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1332069)
- [SRR35529446](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35529446)
- [PRJNA1276709](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1276709)
- [SRR34006646](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34006646)
- [PRJEB45799](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB45799)
- [ERR8056715](https://www.ebi.ac.uk/ena/browser/view/ERR8056715)
- [PRJNA1148759](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1148759)
- [SRR30268101](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30268101)

### D7. Rumen RNA-seq

Rumen metatranscriptome runs used for ncRNA strand and end counts and donor RNA reads

- [PRJNA666417](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA666417)
- [PRJNA1208957](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1208957)

## References

1. Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a reverse transcriptase–Cas1 fusion acquired RNA spacers in vivo, and in vitro, with Cas2, ligated RNA into the CRISPR array before reverse transcription. [Link](https://doi.org/10.1126/science.aad4234)
2. Recchia & Hall 1997, Trends in Microbiology. “Origins of the mobile gene cassettes found in integrons.” This review considered the unknown origins of integron gene cassettes and their recombination sites, suggesting cassettes may be ancient and that formation hypotheses, including reverse transcription of mRNA, could now be tested. [Link](https://doi.org/10.1016/s0966-842x%2897%2901123-2)
3. Léon & Roy 2009, Journal of Bacteriology. “Potential Role of Group IIC-attC Introns in Integron Cassette Formation.” Showed group IIC-*attC* introns target *attC* sites and terminators and encode reverse transcriptases, proposing cassettes form by reverse transcription of a gene-*attC* RNA template. [Link](https://doi.org/10.1128/jb.00674-09)
4. Centron and Roy 2002, Antimicrobial Agents and Chemotherapy. “Presence of a Group II Intron in a Multiresistant *Serratia marcescens* Strain That Harbors Three Integrons and a Novel Gene Fusion.” Finding a group II intron in an integron of *Serratia marcescens*, it proposed that such introns help form gene cassettes, with reverse transcription as the last step. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC127176/)
5. Hall & Collis 1995, Molecular Microbiology. “Mobile gene cassettes and integrons: capture and spread of genes by site‐specific recombination.” Reviewed integrons and their mobile gene cassettes, whose recombination sites form the family of 59-base elements, and favored reverse transcription of an mRNA as a hypothetical route to cassettes, with the 59-base element possibly coming from a terminator in the transcript or from another structure added later. [Link](https://doi.org/10.1111/j.1365-2958.1995.tb02368.x)
6. Shimamoto et al. 1998, Journal of Bacteriology. “In Vitro Synthesis of Multicopy Single-Stranded DNA, Using Separate Primer and Template RNAs, by *Escherichia coli* Reverse Transcriptase.” *Escherichia coli* retron reverse transcriptase made msDNA in vitro from separate primer and template RNAs, and the authors suggested that such enzymes might copy cellular mRNAs. [Link](https://doi.org/10.1128/jb.180.11.2999-3002.1998)
7. Yahara et al. 2021, Nature Communications. “Long-read metagenomics using PromethION uncovers oral bacteriophages and their interaction with host bacteria.” Sequenced saliva from four healthy volunteers using PromethION and HiSeq, assembling long contigs deposited under BioProject PRJDB9452, and characterized oral phages and prophages. [Link](https://doi.org/10.1038/s41467-020-20199-9)
8. Enyeart et al. 2014, Mobile DNA. “Biotechnological applications of mobile group II introns and their reverse transcriptases: gene targeting, RNA-seq, and non-coding RNA analysis.” This review described purified thermostable group II intron RTs switching end-to-end from one template directly to a second RNA’s 3′ end, seamlessly attaching RNA-seq adaptors without ligation. [Link](https://doi.org/10.1186/1759-8753-5-2)
9. Sonbol & Siam 2021, Mobile DNA. “The association of group IIB intron with integrons in hypersaline environments.” Mining hypersaline metagenomes and 104 halophile genomes found group IIC-*attC* and IIB introns in cassette arrays, restating that IIC-*attC* introns may build cassettes at gene terminators. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7923331/)
10. Akins et al. 1989, Molecular and Cellular Biology. “Characterization of Mutant Mitochondrial Plasmids of *Neurospora* spp. That Have Incorporated tRNAs by Reverse Transcription.” Nine suppressive mutants of *Neurospora* mitochondrial plasmids carried mitochondrial tRNA or tRNA-like insertions apparently acquired via an RNA intermediate, which likely raised plasmid transcript levels 25- to 100-fold. [Link](https://doi.org/10.1128/mcb.9.2.678)
11. Wang et al. 2023, Cell. “Genetic manipulation of Patescibacteria provides mechanistic insights into microbial dark matter and the epibiotic lifestyle.” The few cultivated Patescibacteria, mostly Saccharibacteria, grew on the surface of host Actinobacteria. [Link](https://doi.org/10.1016/j.cell.2023.08.017)
12. Charubin et al. 2024, mBio. “DNA transfer between two different species mediated by heterologous cell fusion in Clostridium coculture.” In coculture, *Clostridium acetobutylicum* and *C. ljungdahlii* underwent cell fusion, which facilitated the exchange of cytoplasmic protein and RNA and could also transfer DNA. [Link](https://doi.org/10.1128/mbio.03133-23)
13. Song et al. 2017, Genome Biology and Evolution. “Comparative Genomics Reveals Two Major Bouts of Gene Retroposition Coinciding with Crucial Periods of Symbiodinium Evolution.” In two *Symbiodinium* species, mRNA-derived genes consistently retained a putative promoter motif from the leader sequence spliced onto mRNAs, offering an explanation for the genes’ high survival. [Link](https://doi.org/10.1093/gbe/evx144)
14. Wilkinson et al. 2024, Science. “Phage-triggered reverse transcription assembles a toxic repetitive gene from a non-coding RNA.” Upon phage infection, the bacterial DRT2 defense system reverse transcribed part of a noncoding RNA into tandem repeats that reconstituted a promoter and an open reading frame. [Link](https://doi.org/10.1126/science.adq3977)

## Related conjectures

- [140. Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites](../../02-gene-editors/140-rare-reverse-transcriptasecas1-module/conjecture.md)
- [7. CRISPR-like arrays in diverse microbes may capture whole foreign genes](../../02-gene-editors/007-kilobases-of-dna-between-crispr-like-repeats/conjecture.md)
- [105. A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes](../../02-gene-editors/105-reading-frame-in-crispr-spacers/conjecture.md)
- [243. Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2](../../02-gene-editors/243-crispr-capture-of-reverse-transcribed-dna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/110

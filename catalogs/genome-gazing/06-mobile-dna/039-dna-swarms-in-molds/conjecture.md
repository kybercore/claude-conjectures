---
id: 39
title: "Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Eukaryotic viruses", "Fungi", "Chromosome biology", "Mobile elements", "Horizontal transfer", "Mobile genetic elements", "Horizontal gene transfer", "Plasmids", "DNA viruses", "Virology", "Mycology", "Giant viruses", "Extrachromosomal DNA", "Mucorales", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Genomes"]
related: [277, 146, 312, 247]
version: 4
released_at: "2026-12-17T16:19:10Z"
source: "https://conjectures.claude.com/genome-gazing/39"
---

# 39. Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs

## Teaser

Swarms of small DNAs in about a fifth of surveyed strains collectively carry giant-virus genes for replication and transcription but lack a recognizable capsid gene.

## Significance if true

A giant virus typically carries its genome as one long DNA molecule, which it packages in a capsid and transcribes with its own RNA polymerase. If the conjecture is correct, such a genome would persist in some molds without its capsid, split into many small DNAs that are inherited through spores. Even in pieces, this genome would still encode the polymerase that transcribes it. A virus could thus give its host a third genome, alongside those of the nucleus and mitochondria.

## Summary

Although some fungi harbor giant viruses [1] or related linear plasmids [2][3], giant-virus sequences in eukaryotic assemblies are mostly interpreted as chromosomal insertions [4][5]. In Mucorales molds, such sequences [6] and small extrachromosomal DNAs [7] have been reported, as have linear-plasmid RNA polymerase genes [3]. A survey of public short-read assemblies now finds a different form: 235 of 1,101 Mucorales strains carried a large set of small, mostly single-gene DNAs, termed a swarm. Collectively, the swarms contained 15 of 19 giant-virus hallmark genes for replication and transcription, including those for RNA polymerase. Moreover, in one RNA-seq study, the number of RNA 5′ ends on small DNAs that carry a giant-virus promoter motif rose about fourfold just downstream of the motif. Junctions with chromosomes or between small DNAs were far rarer than insertion predicts (Fig. 1a, b), yet one *Rhizopus* clone transmitted its whole swarm of several hundred DNAs through spores. Despite its fragmentation, a swarm may be one inherited genome of giant-virus descent, transcribed by the polymerase that it encodes (Fig. 1a).

![A diagram shows that a giant-virus genome may have split into hundreds of apparent DNA circles in Mucorales molds (235 of 1,101 strains), which spores can pass on, while bar charts show that these DNAs appear free (1–193 molecules joined to chromosomal DNA per library versus 599–6,073 expected if inserted) and a viral promoter motif precedes 56% of their genes (control 1.6%). Of 216 RNA reads that start at a run of A residues after the motif, 78% start 15–17 nucleotides downstream of it.](figures/figure.svg)

**Fig. 1.** Some Mucorales molds (235 of 1,101 strains) carry a swarm, a large set of small DNAs that may form one inherited genome of giant-virus descent. Dashed elements are proposed or expected. (a) A giant virus’s own RNA polymerase transcribes one long DNA, whereas a swarm-encoded polymerase may transcribe hundreds of mostly single-gene, apparently circular DNAs, many of which occur as circles in air samples. Pooled swarms carried 15 of 19 giant-virus hallmark genes for replication and transcription, and one *Rhizopus* clone transmitted all 521 swarm contigs through spores. (b) In long reads, molecules that join swarm DNAs to chromosomes (host-joined, 1–193 per library) or to one another (swarm-joined) were far rarer than single or arrayed chromosomal insertions predict (599–6,073 and 369–4,326, respectively). Bars show ranges across seven mold libraries (chromosomal joins for 20 small DNAs per nanopore library and for all small DNAs in *M. plumbeus*). (c) A giant-virus early promoter motif, AAAATTGA, preceded most swarm genes (56%). In one study, of 216 RNA reads that began at a run of A residues after the motif, 78% began 15–17 nucleotides downstream of the motif. The control counts genes with this motif on the opposite strand (1.6%).

## Outcome

**Being tested** *by* Anthropic

## Evidence

### E1. Short reads from about a fifth of surveyed Mucorales strains reveal swarms of small DNAs that include some giant-virus genes and, in one clone, persist through spores.

Public genome assemblies were searched for small, A+T-rich contigs with the matching ends expected of circular DNA. Large sets of these small DNAs, termed swarms, occurred in 235 of 1,101 Mucorales strains but in none of 22 strains of allied fungi (Fig. 2a). Pooled across strains, the swarms contained 15 of 19 hallmark genes that giant viruses use for replication and transcription. Individually, most of the swarm-bearing strains tested (39 or 40 of 59) had all seven genes for a giant-virus-type RNA polymerase. In a phylogeny of eight viral core genes, the swarms grouped with yeast killer plasmids and other virus-derived DNAs, close to pithovirus-like giant viruses. Unlike giant viruses, however, the swarms lacked a recognizable capsid gene and consisted mostly of single-gene DNAs. With swarm lineages weighted equally, 68.7% of small DNAs had exactly one open reading frame (ORF) of at least 80 codons (58–67% without weighting or in two other datasets). Even the RNA polymerase genes nearly always lay on separate DNAs. Despite this fragmentation, the one clone examined transmitted its swarm whole: in published reads of this *Rhizopus microsporus* clone [8], all 521 swarm contigs known from a separate library persisted through a single spore and up to ten rounds of sporulation (Fig. 2b). These results suggest that a swarm descends, at least in part, from a giant virus and can be inherited.

![Under drawings of a mold, its swarm of small DNAs with a giant-virus gene and a spore, bars show swarms in 21% of 1,101 Mucorales strains and none of 22 allied strains, and all 521 known swarm contigs of one Rhizopus clone still detected after up to ten rounds of sporulation.](figures/ev-census-chart.svg)

**Fig. 2.** Mucorales molds can carry swarms, large sets of small, apparently circular DNAs. (a) Swarms pooled across strains contained 15 of 19 hallmark genes that giant viruses use for replication and transcription. Swarms occurred in 235 of 1,101 Mucorales strains (21%) but in none of 22 strains of allied fungi (control). Prevalence is uncertain, as 27 held-out strains tested afterward lacked swarms. (b) In one *Rhizopus microsporus* clone, all 521 swarm contigs known from a separate sequencing library of that clone were detected after passage through a single spore and up to ten rounds of sporulation.

**Limitations.** Swarm DNAs could be host-replicated passengers rather than one genome, because few carry recognizable giant-virus core genes. Stable inheritance is unproven, as 2 of 13 host genotypes sequenced twice lacked the swarm in one library.

- **Data:** Illumina genome libraries (D1); Logan assemblies; Rolling-circle and GenBank (D7)
- **Inputs:** Logan assemblies of 1,351 public Illumina genome libraries (for example, SRR8437488) from 1,101 Mucorales strains and 22 allied strains. Three carrier libraries filed outside Mucorales were reassigned by host *RPB1*. Contigs and raw reads of 59 swarm-bearing strains. For inheritance, 21 *R. microsporus* samples taken after the founding spore (PRJEB76713) and one library matched to the same clone by sequence (SRR9720653, filed as *R. chinensis* NRRL 3671). Runs from one rolling-circle amplification study (PRJEB49942) [9].
- **Method:** A contig of 600–6,000 nucleotides was counted as a small DNA if it had identical 30-nucleotide ends and at most 27% G+C. A swarm required at least 20 such contigs and, where annotated, four core gene families. The 27 held-out strains were tested after the swarm-bearing strains had been identified. Of the hallmark genes (a set adapted from [10]), 14 were identified with sequence profiles and one was identified from ESMFold2 structure models. Capsid genes were sought with sequence profiles and with Foldseek searches of ESMFold2 models. Each of the 521 contigs (316 with matching ends) was counted as persisting if 75% of its 31-mers were detected. The exclusions in the test for polymerase-encoding small DNAs without detectable mold DNA were post hoc.
- **Outputs:** Swarm presence per strain, and hallmark genes per library. ORF count and persistence per small DNA. A phylogeny of eight concatenated core genes.

### E2. Long reads argue against a chromosomal source for the small DNAs in seven libraries and place three RNA polymerase genes on separate molecules in *Mucor plumbeus*.

Two possible chromosomal sources of the small DNAs were tested with long reads from Mucorales. First, if each small DNA had one copy integrated in a chromosome, these copies would give 599–6,073 molecules per library that join a small DNA to chromosomal DNA, but only 1–193 were found (for 20 different small DNAs per nanopore library and all those in *M. plumbeus*). Second, if the DNAs were shed from a master copy, a chromosomal array in which they lie side by side, 369–4,326 molecules per library would join different small DNAs, but only 1–35 were found (Fig. 3a). Instead, nearly half of the swarm molecules measured in four nanopore libraries (2,188 of 4,883) consisted of one complete small DNA, and most others were shorter. In air samples, many small DNAs occur as circles. In nanopore libraries made with a transposase and PCR, a circle cut once yields a read of one full length that begins and ends with the same five bases, which linear DNA, read only after two cuts, would not yield. In such libraries of US air samples, about half of the molecules matching swarm small DNAs carried this repeat (860 of 1,543 in 40 samples, 503 of 997 in 54 other samples in a second count, and 270 of 609 in a third count of five of these samples), compared with 0.4% and 0.3% of molecules from organelle genomes and mold chromosomes in the first two counts (2 of 521 and 9 of 3,370; Fig. 4a). In the third count, 1.5% of sampled molecules of 1–3 kb with 32–46% G+C (3 of 203) and none of 281 molecules from organelle genomes or chromosomes carried the repeat. Of the molecules spanning one small DNA, most exceeded it by exactly five bases (566 of 603 in the second count and 238 of 288 in the third; Fig. 4b), and they started at varied positions. In *M. plumbeus*, the three genes for the large RNA polymerase subunits lay on separate, gene-sized DNAs, an arrangement also known in a ciliate [11]. None of 142 molecules with one of these genes carried a second, compared with at least 34 expected if the genes were adjacent (Fig. 3b). Together, these results suggest that the swarms examined consist of separate, extrachromosomal molecules.

![With a drawing of each arrangement tested, columns show 1–193 joined molecules per library against 599–6,073 expected from integrated copies, 1–35 against 369–4,326 expected from a master copy, and 0 of 142 Mucor plumbeus molecules with two RNA polymerase genes against at least 34 expected if the genes were adjacent.](figures/ev-longreads-chart.svg)

**Fig. 3.** Long reads suggest that the small DNAs examined are separate, extrachromosomal molecules. (a) Bars span seven Mucorales libraries. Per library, 1–193 molecules joined a small DNA to chromosomal DNA, compared with 599–6,073 expected if each small DNA had one integrated copy. Likewise, 1–35 molecules joined different small DNAs, compared with 369–4,326 expected from a master copy, a chromosomal array of these DNAs. (b) Of 142 *Mucor plumbeus* molecules carrying one of three genes for large RNA polymerase subunits, none carried a second, compared with at least 34 expected if the genes were adjacent.

![Bars show a five-base repeat in 860 of 1,543, 503 of 997 and 270 of 609 swarm molecules from air samples, against at most 1.5% of control molecules, while 566 of 603 and 238 of 288 molecules of one full length exceed that length by exactly five bases.](figures/ev-circles-chart.svg)

**Fig. 4.** Many small DNAs occur as circles in air samples. In nanopore libraries made with a transposase and PCR, a circle cut once yields a full-length read with the same five bases at both ends, whereas linear DNA yields a shorter read that lacks this repeat. (a) Bars show the share of molecules with the repeat among those matching swarm small DNAs (860/1,543, 503/997, and 270/609) and among controls, in three counts of US air samples (40 samples in the first, 54 other samples in the second, and 5 of these samples in the third). Controls are molecules matching long mold contigs (first count, 2/521), organellar molecules (second count, 9/3,370), and, in the third count, molecules from organelle genomes or mold chromosomes (0/281) and a sample of other molecules of 1–3 kb with 32–46% G+C (3/203). (b) Of the molecules spanning one small DNA, the share that exceeds it by exactly five bases is shown for the second (566/603) and third (238/288) counts. These libraries barely detect linear units, so the share of circles in a swarm is unknown.

**Limitations.** A chromosomal source is not excluded, because rare integration and rare or diverged master copies could have escaped detection. One of 84 *Cunninghamella* small DNAs had at least part of its sequence at a chromosomal site.

- **Data:** Nanopore long reads; PacBio long reads; Air samples (D4)
- **Inputs:** Six nanopore libraries of *Rhizopus*, *Cunninghamella*, and *Mucor* (SRR32011462, SRR36829119, SRR36829118, SRR38428939, SRR35123626, SRR32276707), PacBio reads of *M. plumbeus* (SRR12875463, aligned to 369 small DNAs) and PacBio HiFi reads of *Rhizopus microsporus* CBS 631.82 (ERR13388846). Seven of these eight libraries were tested for chromosomal copies. One short-read library (SRR29669065) supplied fragment lengths. Nanopore libraries of 94 US air samples, and one library of the same project filed as RNA (PRJNA1298337), were read for circles.
- **Method:** Small DNAs were reconstructed from seed reads, and lengths were measured in the remaining adapter-bounded molecules. Junctions with chromosomes were counted in aligned *M. plumbeus* molecules of any length and in nanopore reads of at least 3 kb without A+T-rich flanks. An *M. plumbeus* molecule was assigned to a polymerase-encoding DNA if at least 300 nucleotides aligned. In the separate count, raw nanopore reads that share sequence with the reconstructed polymerase-encoding DNAs were aligned to all small DNAs of their library with minimap2, and a molecule counted as carrying two genes if at least 300 nucleotides of each aligned. Expected counts for a master copy and for adjacent polymerase genes came from simulations. In the air libraries, reads were assigned to small DNAs by k-mers shared with contigs with matching ends from carrier libraries, PCR duplicates were counted once, and an exact five-base repeat was scored next to the trimmed read ends (sham comparisons with bases further inward gave under 1%). Span was measured on small DNAs nearly identical to the read. The libraries’ SRA records name Oxford Nanopore Rapid PCR Barcoding Kits, and transposon ends in the reads agree. Organelle and chromosomal DNA was recognized by k-mers shared with organelle genomes and mold chromosomes (in the third count, sequences of at least 15 kb), and in the second and third counts nearly all of it was organellar. Criteria were specified in advance for the first and third counts, and the second and third counts were not blind to the first. In the third count, the control from organelle and chromosomal DNA was chosen after the one by G+C had been counted, and the library filed as RNA was set apart after counting. With that library, the control by G+C carried the repeat in 7.3% of molecules, above the 3% specified in advance. Criteria for circularity and integration in the culture libraries were specified in advance, whereas some comparisons with chromosomal controls were post hoc.
- **Outputs:** Observed and expected counts of joined molecules per library. Length and polymerase gene content per molecule. Share of air-sample molecules with the five-base repeat, and their span.

### E3. In Hi-C libraries from five samples, the small DNAs were ligated mostly to one another, as expected if they lie close together in the cell.

Public Hi-C libraries of a lacewing, fly pupae, oat rust, stripe rust, and compost incidentally contained swarm-bearing molds. In each library, the ligation partners of the small DNAs were mapped to mold chromosomes, mitochondrial DNA, or other small DNAs. Other small DNAs made up between 76% (fly pupae) and 96% (compost) of the mapped partners, and this pattern occurred in three mold species. However, particular pairs of small DNAs did not recur more often than expected by chance, which argues against fixed partners. In these samples, the results thus fit a swarm whose DNAs lie near one another but mix at random.

**Limitations.** Frequent ligation does not establish that the small DNAs are densely packed or share a compartment. In one sample, they were ligated to chromosomes 9–15 times as often as mitochondrial DNA was, leaving their location unresolved.

- **Data:** Hi-C libraries (D6); Yeast meta3C library
- **Inputs:** Hi-C libraries of a lacewing (SRR22425531), fly pupae (SRR12620697), oat rust (SRR27496492), stripe rust (SRR18246447), and compost (SRR30863581). One yeast meta3C library (SRR2190408) served as a reference.
- **Method:** Each read of a pair was assigned to a small DNA, a chromosome, or mitochondrial DNA by exact k-mer matches, and duplicate pairs were removed. The recurrence of each pair of small DNAs was compared with chance. Reference rates of ligation to chromosomes came from killer plasmids, mitochondrial DNA, and rDNA in the yeast meta3C library.
- **Outputs:** Share of mapped ligation partners in each class of DNA, and recurrence of partner pairs, per library.

### E4. RNA-seq reads from one study show that small DNAs with a giant-virus early promoter motif are transcribed from just downstream of it.

An early promoter motif of giant viruses, AAAATTGA, preceded 56% of swarm open reading frames, whereas only 1.6% had it on the opposite strand (Fig. 1c). In *Rhizopus* RNA from ferments of Xiaoqu Baijiu, a Chinese grain spirit, transcript starts were mapped on 192 small DNAs that have this motif upstream of their gene and a run of A residues 12–21 nucleotides downstream of the motif. Read 5′ ends rose from about 20 per position before the run to 216 at its first A and stayed about three times as frequent beyond the run as before it (Fig. 5). In total, the 12 positions from the start of the run had 955 read 5′ ends, compared with 232 in the 12 positions before it. For 78% of the 216 reads, the run began 15–17 nucleotides downstream of the motif. This promoter appeared active on small DNAs but barely active on chromosomes, as judged from two transposons that carry it at both locations in one *Rhizopus delemar* strain. Three chromosomal copies each made up 13–18% of the DNA reads from these transposons but together yielded only 20 of the 10,325 sense RNA reads. Swarm transcripts also appeared to differ from those made by host RNA polymerase II, which are normally polyadenylated and spliced. Poly(A) tails were not detected on swarm RNA from one cheese-rind sample. Likewise, although the intronless swarm genes contain splice sites by chance, none of 425 reads that spanned these sites in one strain was spliced there, whereas 99.5% of reads at host introns were spliced. Both the promoter and this apparent lack of host processing are consistent with transcription by the swarm-encoded RNA polymerase.

![A chart aligned with a map of a small DNA (AAAATTGA motif, a run of A residues 12–21 nucleotides downstream, then the gene) shows RNA read 5′ ends rising from about 20 per position before the run to 216 at its first A and staying about three times as frequent afterward as before.](figures/ev-rna-chart.svg)

**Fig. 5.** In one RNA-seq study, transcript starts on 192 *Rhizopus* small DNAs peaked just downstream of a giant-virus early promoter motif. The map shows this motif, a run of A residues beginning 12–21 nucleotides downstream, and the gene. Bars below show the mean number of RNA read 5′ ends per position, which mark transcript starts. The 12 positions before the run, which served as the control, had 232 read ends (19.3 per position), whereas the run’s first A alone had 216 and the next 11 positions had 739 (67.2 per position).

**Limitations.** Host RNA polymerase II, rather than the untested swarm-encoded polymerase, could transcribe the small DNAs. Although rare overall, splicing affected up to 74% of transcripts from a few swarm genes in one *R. delemar* study.

- **Data:** RNA reads (D5); Reference genome assemblies; Illumina genome libraries (D1)
- **Inputs:** *Rhizopus* RNA from Xiaoqu Baijiu ferments, sequenced without poly(A) selection (SRR11207090, SRR11207097, SRR11207098). DNA reads (SRR32011461), public RNA runs and the reference genome (GCF_000149305.1) of *R. delemar* 99-880. Cheese-rind RNA after rRNA depletion (ERR6897690) or oligo(dT) selection (ERR6897488). Poly(A)-selected RNA (SRR6965963, SRR6965964, SRR6965965) and an assembly (GCA_025094155.1) of *L. hyalospora*.
- **Method:** Each RNA read was scored for strand, splice junctions, and a tail of untemplated adenosines. Transcript starts were mapped with the first reads of pairs, without the three leading nucleotides that the library kit adds, on small DNAs with matching ends from the ferments’ own DNA libraries. Mapping used the 192 such DNAs that have a gene ending in a stop codon, the motif upstream of that gene and a run of at least three A residues beginning 12–21 nucleotides downstream of the motif. Reads with more A residues than the DNA (125 of the 216) were counted at the run’s first A. Reads of one library that agree in small DNA, position, number of leading A residues and kit nucleotides were counted once; the 216 stand for 285 sequenced reads. The expected number of poly(A) tails was calculated from their frequency in host transcripts. In a test specified in advance, a gene of at least 150 codons was counted as well covered if RNA reads spanned 80% of its length.
- **Outputs:** For each read, its start position and any poly(A) tail or splice junction. Each gene’s coverage by RNA reads. Each transposon copy’s share of the DNA reads and of the RNA reads.

### E5. Metagenomes from a dairy suggest that a swarm may also cross between *Mucor* species as a set.

In two surface metagenomes from one Spanish dairy, the cheese-ripening mold *Mucor lanceolatus* was by far the commonest *Mucor*. Yet about 300 of roughly 545 small DNAs, including those encoding RNA polymerase subunits, had identical counterparts in one culture of *M. racemosus*, a distant species (median protein identity 71%). This species was too rare to explain these small DNAs: its chromosomes had under 0.5-fold read depth, compared with 11–15-fold for *M. lanceolatus* and about 57-fold for the small DNAs (Fig. 6a). In these metagenomes, a separate count found 277 and 278 of 464 small DNAs from that culture complete and unchanged (Fig. 6b), at over 20 times the depth that *M. racemosus* could supply. Moreover, a pure *M. lanceolatus* culture carried part of the set. Small DNAs of the *M. racemosus* type may thus have crossed into *M. lanceolatus* as a set.

![Two bar charts of dairy metagenomes show read depths of about 57-fold for small DNAs, 11 to 15 for Mucor lanceolatus chromosomes and under 0.5 for Mucor racemosus chromosomes, yet 293 of 543 and 296 of 546 small DNAs match one Mucor racemosus culture, and 277 and 278 of that culture’s 464 small DNAs occur complete and unchanged.](figures/ev-dairy-chart.svg)

**Fig. 6.** Small DNAs of the *Mucor racemosus* type may have crossed into *M. lanceolatus* as a set. (a) In two surface metagenomes from one Spanish dairy (sample 1, SRR25399875, and sample 2, SRR25400219), *M. racemosus* chromosomes are too scarce (0.08- to 0.12-fold and 0.14- to 0.42-fold, respectively) to explain the small DNAs’ read depth (about 57-fold, log scale). Floating bars span the two samples (*M. lanceolatus*, 11- to 15-fold) or the estimates within one sample (*M. racemosus*). (b) Upper bars show the share of each metagenome’s small DNAs identical to those of one *M. racemosus* culture (293/543 and 296/546). Lower bars separately count that culture’s small DNAs found complete and unchanged (intact) in the metagenomes’ raw reads (277/464 and 278/464).

**Limitations.** Read depth and one pure culture do not prove that *M. lanceolatus* cells carry the set. A single entry and several separate entries fit the data equally well, so crossing “as a set” is unproven.

- **Data:** Dairy metagenomes; Logan assemblies; Public genome assemblies
- **Inputs:** Logan assemblies and raw reads of two Spanish dairy metagenomes (PRJNA997821; SRR25400219, SRR25399875), an *M. lanceolatus* culture (SRR5039727; strain SN1, filed as *Mucor*), and an *M. racemosus* culture (SRR13201153, filed as *Linnemannia nantahalensis* NRRL 5842). Public genome assemblies of the two molds (GCA_054123175.1, GCA_027405735.1).
- **Method:** Small DNAs of two samples were counted as identical if they matched at every position in some rotation. The two dairy metagenomes were compared with the *M. racemosus* culture in separate analyses (296 of 546 small DNAs identical in SRR25400219 and 293 of 543 in SRR25399875), and this culture was identified from its chromosomal sequence. Depths of the small DNAs and of each mold’s chromosomes were estimated with custom programs from diagnostic 31-mers in raw reads. *M. racemosus* chromosomal depth was 0.08–0.12-fold in SRR25399875 and, depending on the measure, 0.14–0.42-fold in SRR25400219. A separate count of 464 small DNAs with matching ends of the *M. racemosus* culture used different programs and diagnostic sequences, under criteria specified in advance but not blind to the first count. A small DNA counted as complete and unchanged if each of its 31-mers was found in the raw reads at a fifth or more of the small DNAs’ median depth and no variant 31-mer exceeded 10% at its site (277 small DNAs in SRR25399875 and 278 in SRR25400219). The depth that *M. racemosus* could supply was its chromosomal depth, at the upper 95% bound, times the ratio of small DNAs to chromosomes in its culture. The more than 20-fold excess over this depth was obtained with and without matching for base composition, and with all reads or distinct read starts. Protein identity between the two molds was the median over reciprocal best matches of open reading frames in their genome assemblies.
- **Outputs:** Counts of identical small DNAs shared between samples. Read depths of the small DNAs and of each mold’s chromosomes, and counts of complete and unchanged small DNAs, per dairy metagenome. Median protein identity between the two molds.

### E6. Metagenomic reads from the Tyrolean Iceman reveal a *Mucor* swarm whose small DNAs carry ancient-DNA damage yet are mostly identical to present-day ones.

One library of colon content from the Iceman, a roughly 5,300-year-old mummy with previously reported *Mucor* DNA [12], yielded 229 complete *M. racemosus*-type small DNAs, those of four RNA polymerase genes among them, and its reads covered 97–98% of a present-day culture’s small DNAs for the other three polymerase genes. Ancient-DNA damage, measured as C-to-T change at the first read position, affected 117 of 1,022 cytosines (11.4%) in the small DNAs (Fig. 7a). Damage was similar in *Mucor* chromosomes (10.9%) and the cereal of the last meal (11.3%), and was 7–8% in two gut bacteria (8.0% in *Romboutsia* and 6.8% in *Clostridium*, genera reported as ancient in the mummy [13]). It was lower in *Pseudomonas* (5.9%) and a yeast (3.4%), which represent microbes that have colonized the mummy [13] (Fig. 7a), and was only 0.4% in the same small DNAs from a control sample, a moose sampled in 1980. Despite their apparent age, 212 of the Iceman’s small DNAs (93%) had identical counterparts in at least one of 28 present-day libraries, and a single *M. racemosus* culture carried 178 unchanged (Fig. 7b). The closest present-day swarm, from a metagenome of a zoo elephant’s dung rather than a culture, differed by 0–2 substitutions at 249,471 sites of the 193 small DNAs that the two share (Fig. 7c). By contrast, the Iceman’s mold and its living relatives had recombined chromosomes, about 490 changes per Mb apart. If this mold is ancient, a swarm may stay nearly unchanged for millennia and outlast the host genotypes that carry it.

![Three panels show that Iceman small DNAs have 11.4% first-position damage versus 11.3% in last-meal cereal, 8.0% in a gut bacterium, 5.9% in Pseudomonas and 3.4% in control yeast, that 212 of 229 are identical in at least one of 28 present-day libraries, and that 0 to 2 changes separate them from an elephant-dung swarm, versus 13 to 160 expected over 5,300 years.](figures/ev-iceman-chart.svg)

**Fig. 7.** The Iceman’s *Mucor* small DNAs appear ancient yet mostly match present-day ones. Their age rests on damage alone. (a) C-to-T change is plotted by read position in one library, with first-position values listed. Cereal of the last meal is the ancient reference. *Pseudomonas* and the control yeast represent microbes that have colonized the mummy. *Romboutsia* is the more damaged of two gut bacteria (7–8%). (b) Bars show shares of the Iceman’s 229 small DNAs with identical present-day counterparts in at least one of 28 libraries (212) or in a single culture (178). (c) Across 249,471 sites, changes from the closest present-day swarm (small-DNA set), from elephant dung, fall below expectation (13–160) for 5,300 years, so either culture-stock mutation rates are too high for wild molds or this mold is recent.

**Limitations.** Purifying selection in slowly evolving hosts could explain the unchanged DNAs. The Iceman’s and closest present-day swarms differ by 0–2 changes versus 13–160 predicted, so either culture-based mutation rates are too high or the mold is recent.

- **Data:** Ancient DNA reads; Present-day cultures and metagenomes; Logan assemblies
- **Inputs:** The Logan assembly and raw reads of one library of Iceman colon content (ERR4670283), 39 runs of a second Iceman project (PRJEB11511), and one control sample (a moose sampled in 1980, ERR12087817). Reference contigs for the comparison of damage came from the Logan assemblies of another library of Iceman gut content (ERR1094788, PRJEB11511; gut bacteria) [14] and of two metagenomes from the mummy’s conservation survey of 2019 (tissue, ERR15682278; water, ERR15682279; PRJEB94382; a yeast and *Pseudomonas*) [13]. The Logan assemblies of 28 present-day libraries: four mold cultures (SRR13201153, SRR26359823, SRR5039727, ERR3094525); cheese rinds and dairy samples (ERR12057340, ERR12057358, ERR12057395, ERR12057396, ERR12057397, SRR25395126, SRR25395451, SRR25399840, SRR25399875, SRR25400108, SRR25400199); fermented foods (SRR24676580, SRR25700605, SRR26796469, SRR32827031, SRR32827042, SRR35086822, SRR35086824); and animal and farm samples (SRR22576105, SRR20950833, ERR2241984, ERR13865861, SRR31646596, SRR30715010). Chromosomal sequences of the Iceman’s mold, NRRL 5842 (SRR13201153), NRRL 1622 (SRR9711287), and two outgroup strains.
- **Method:** Only read counts and fungal contigs were taken from the colon library. A small DNA was counted as complete if its contig closed by a 30-nucleotide terminal overlap. Reads were aligned without gaps from exact 18-nucleotide seeds, with at most one mismatch plus one per 20 nucleotides. Damage was the share of reference cytosines read as T at the first read position (the first three positions in the second project). Profiles over the first 15 positions used the same alignments, in which exact seeds lower the values beyond position 2. A second program gave 10.5% for the small DNAs at the first position. Criteria specified in advance required small-DNA damage of at least 5%, at least 0.75 times that of the cereal, and at least 1.5 times that of *Pseudomonas*. The Iceman’s small DNAs were aligned to present-day ones with edlib and counted as identical if they matched at every position in some rotation (178 of the 212 matched in SRR13201153). In comparisons of swarms, including that from elephant dung (SRR22576105), clustered substitutions on one small DNA counted as one change, insertions and deletions were masked, and an alignment with more than two mismatches that made up over 0.6% of its length was set aside as another version of that small DNA. Ancestral states at variable chromosomal sites were inferred from the two outgroups, and changes were counted on each host branch. Culture-stock rates (1 × 10⁻⁸ to 1.2 × 10⁻⁷ per site per year) came from substitutions among stocks with known dates.
- **Outputs:** Number of complete small DNAs. Ancient-DNA damage per source and library. Identical small DNAs per present-day library. Sequence differences per pair of swarms, and changes per host branch.

## Validation

_None._

## Follow-ups

*If some molds inherit a giant-virus-derived genome split into a swarm of small DNAs…*

### Q1. Does a swarm adapt to new environments through heritable shifts in gene copy number?

Keeping genes on separate DNAs could let a genome adapt without any change in sequence. Faba bean necrotic stunt virus can transiently adjust its gene expression [15] by shifting the proportions of its eight single-gene DNAs, and in models of varied environments, this tuning can favor split viral genomes [16]. Over half of swarm genes share one promoter motif, so copy number may likewise set their relative expression. Adaptive shifts that persist through spores could explain why the swarm stays in pieces.

### Q2. Do swarm mRNAs recruit host ribosomes with a poly(A) leader instead of a poly(A) tail?

A virus-derived genome that encodes its own RNA polymerase must still use host ribosomes, so translation may limit its independence. In the yeast *Kluyveromyces lactis*, plasmids related to swarms can begin their mRNAs with a poly(A) leader [2], and these tailless mRNAs, when their leaders are longer, can be translated independently of eIF4E [17], the cap-binding factor. Similar leaders might let swarm RNA be translated despite its lack of detectable tails in one sample. An answer could show whether swarms keep making proteins when molds curb cap-dependent translation.

## Data sources

### D1. Illumina genome libraries

Public Illumina genome libraries of cultured Mucorales and allied fungi, assembled by Logan

- [SRR8437488](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8437488)
- [SRR9720653](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9720653)
- [SRR26360096](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26360096)

### D2. Spore lineage samples

*Rhizopus microsporus* clone passaged through up to ten spore rounds

- [PRJEB76713](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB76713)

### D3. Long reads

Nanopore and PacBio reads of carrier strains of *Rhizopus*, *Mucor*, and *Cunninghamella*

- [SRR12875463](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12875463)
- [SRR32011462](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32011462)
- [SRR36829119](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36829119)
- [SRR36829118](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36829118)
- [SRR35123626](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35123626)
- [SRR32276707](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32276707)
- [SRR38428939](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38428939)
- [ERR13388846](https://www.ebi.ac.uk/ena/browser/view/ERR13388846)

### D4. Air samples

Nanopore libraries of US air samples, with one library filed as RNA (SRR40194195)

- [PRJNA1298337](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1298337)
- [SRR40194041](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40194041)
- [SRR40197037](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40197037)
- [SRR40199584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40199584)
- [SRR40199677](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40199677)
- [SRR40199594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40199594)
- [SRR40194195](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40194195)

### D5. RNA reads

RNA from *Lichtheimia hyalospora*, *Rhizopus* in Xiaoqu Baijiu ferments, and a cheese rind

- [SRR6965963](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6965963)
- [SRR11207090](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11207090)
- [SRR11207097](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11207097)
- [SRR11207098](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11207098)
- [ERR6897690](https://www.ebi.ac.uk/ena/browser/view/ERR6897690)
- [ERR6897488](https://www.ebi.ac.uk/ena/browser/view/ERR6897488)

### D6. Hi-C libraries

Hi-C libraries of insects, rusts, and compost carrying molds, and a yeast comparison library

- [SRR22425531](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22425531)
- [SRR27496492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27496492)
- [SRR30863581](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30863581)
- [SRR12620697](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12620697)
- [SRR18246447](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18246447)
- [SRR2190408](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2190408)

### D7. Rolling-circle and GenBank

Published rolling-circle (61 runs) and total nucleic acid (14 runs) libraries of fungal isolates, the 1992 *Absidia glauca* circle, and a reference assembly

- [PRJEB49942](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB49942)
- [M94861.1](https://www.ncbi.nlm.nih.gov/nuccore/M94861.1)
- [GCA_025094155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025094155.1/)

### D8. Dairy and Iceman libraries

Dairy surface metagenomes, libraries of the Iceman’s gut content, tissue and conservation water, one animal control sample, *Mucor* cultures and genome assemblies, and present-day food, animal and farm libraries

- [PRJNA997821](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA997821)
- [SRR25400219](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25400219)
- [SRR25399875](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25399875)
- [SRR5039727](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5039727)
- [SRR13201153](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13201153)
- [GCA_054123175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054123175.1/)
- [GCA_027405735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027405735.1/)
- [ERR4670283](https://www.ebi.ac.uk/ena/browser/view/ERR4670283)
- [SRR26359823](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26359823)
- [ERR3094525](https://www.ebi.ac.uk/ena/browser/view/ERR3094525)
- [ERR12057340](https://www.ebi.ac.uk/ena/browser/view/ERR12057340)
- [ERR12057358](https://www.ebi.ac.uk/ena/browser/view/ERR12057358)
- [ERR12057395](https://www.ebi.ac.uk/ena/browser/view/ERR12057395)
- [ERR12057396](https://www.ebi.ac.uk/ena/browser/view/ERR12057396)
- [ERR12057397](https://www.ebi.ac.uk/ena/browser/view/ERR12057397)
- [SRR25395126](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25395126)
- [SRR25395451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25395451)
- [SRR25399840](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25399840)
- [SRR25400108](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25400108)
- [SRR25400199](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25400199)
- [SRR24676580](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24676580)
- [SRR25700605](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25700605)
- [SRR26796469](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26796469)
- [SRR32827031](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32827031)
- [SRR32827042](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32827042)
- [SRR35086822](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35086822)
- [SRR35086824](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35086824)
- [SRR22576105](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22576105)
- [SRR20950833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20950833)
- [ERR2241984](https://www.ebi.ac.uk/ena/browser/view/ERR2241984)
- [ERR13865861](https://www.ebi.ac.uk/ena/browser/view/ERR13865861)
- [SRR31646596](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31646596)
- [SRR30715010](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30715010)
- [ERR1094788](https://www.ebi.ac.uk/ena/browser/view/ERR1094788)
- [PRJEB11511](https://www.ebi.ac.uk/ena/browser/view/PRJEB11511)
- [ERR12087817](https://www.ebi.ac.uk/ena/browser/view/ERR12087817)
- [SRR9711287](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9711287)
- [ERR15682278](https://www.ebi.ac.uk/ena/browser/view/ERR15682278)
- [ERR15682279](https://www.ebi.ac.uk/ena/browser/view/ERR15682279)
- [PRJEB94382](https://www.ebi.ac.uk/ena/browser/view/PRJEB94382)

## References

1. Myers et al. 2026, PLoS Biology. “Mycodnaviridae is a clade of giant viruses that persistently infect zoosporic fungi.” Genomic and experimental work found endogenous remnants and active infections by a new giant-virus family, Mycodnaviridae, in zoosporic Blastocladiomycota and Chytridiomycota fungi. [Link](https://doi.org/10.1371/journal.pbio.3003937)
2. Sýkora et al. 2018, PLoS Pathogens. “Transcription apparatus of the yeast virus-like elements: Architecture, function, and evolutionary origin.” The *Kluyveromyces lactis* linear plasmid-encoded two-subunit RNA polymerase grouped phylogenetically with poxviral RNAP, and its promoters resembled poxviral early promoters. [Link](https://doi.org/10.1371/journal.ppat.1007377)
3. Heneghan et al. 2026, Genome Biology and Evolution. “Evidence that Zymocin-Like Killer Plasmids Were Present in the Common Ancestor of Terrestrial Fungi.” Found zymocin-like linear dsDNA plasmids in Zoopagomycota and Mucoromycota, with some *Coemansia* isolates harboring over 20 plasmids, many encoding their own DNA polymerases. One such plasmid, attributed to the Mucorales mold *Cunninghamella blakesleeana* in a mixed sample, carried all nine plasmid housekeeping genes, which include RNA polymerase genes. [Link](https://doi.org/10.1093/gbe/evag157)
4. Zhao et al. 2023, Virus Evolution. “A 1.5-Mb continuous endogenous viral region in the arbuscular mycorrhizal fungus *Rhizophagus irregularis*.” A continuous 1.5-Mb *Asfarviridae*-related region on chromosome 8 of *Rhizophagus irregularis* strain 4401 carried RNA polymerase subunit genes and was joined to host DNA by 259 long reads. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10640383/)
5. Gallot-Lavallée & Blanc 2017, Viruses. “A Glimpse of Nucleo-Cytoplasmic Large DNA Virus Biodiversity through the Eukaryotic Genomics Window.” NCLDV core genes occurred in 66 eukaryotic datasets, and genomic context indicated that most represented integrated viral DNA rather than contaminating free viruses. [Link](https://doi.org/10.3390/v9010017)
6. Gong et al. 2020, Virus Evolution. “Molecular fossils reveal ancient associations of dsDNA viruses with several phyla of fungi.” Identified two groups of endogenous nucleocytoplasmic large DNA virus sequences in at least seven fungal phyla, one lineage related to *Pithovirus*, interpreted as past infections. [Link](https://doi.org/10.1093/ve/veaa008)
7. Hänfler et al. 1992, Current Genetics. “Circular extrachromosomal DNA codes for a surface protein in the (+) mating type of the zygomycete *Absidia glauca*.” Circular extrachromosomal DNA in the (+) mating type of the zygomycete *Absidia glauca* was reported to encode a surface protein. [Link](https://doi.org/10.1007/BF00317929)
8. Giger et al. 2024, Nature. “Inducing novel endosymbioses by implanting bacteria in fungi.” Spores from one *Mycetohabitans rhizoxinica*-injected *Rhizopus microsporus* germling were split into ten lines, passaged through sorted spores, and sequenced, revealing fungal but not bacterial mutations. [Link](https://doi.org/10.1038/s41586-024-08010-x)
9. Kinsella et al. 2022, Microbiology Spectrum. “Human Clinical Isolates of Pathogenic Fungi Are Host to Diverse Mycoviruses.” Surveyed viruses in clinical fungal isolates by rolling-circle amplification. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9603141/)
10. Yutin & Koonin 2012, Virology Journal. “Hidden evolutionary complexity of Nucleo-Cytoplasmic Large DNA viruses of eukaryotes.” Phylogenies of about 50 inferred ancestral NCLDV core genes showed frequent xenologous displacement, supporting common ancestry but suggesting a smaller ancestral gene set. [Link](https://doi.org/10.1186/1743-422x-9-161)
11. Kaufmann & Klein 1992, Nucleic Acids Research. “Gene dosage as a possible major determinant for equal expression levels of genes encoding RNA polymerase subunits in the hypotrichous ciliate *Euplotes octocarinatus*.” Studied RNA polymerase genes on the gene-sized chromosomes of a ciliate. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC334170/)
12. Reynoso-García et al. 2022, Microorganisms. “Mycobiome-Host Coevolution? The Mycobiome of Ancestral Human Populations Seems to Be Different and Less Diverse Than Those of Extant Native and Urban-Industrialized Populations.” Compared the gut fungi of ancient and present-day human samples and reported more *Mucor* in the Iceman’s large-intestine content than in ancient coprolites. [Link](https://doi.org/10.3390/microorganisms10020459)
13. Sarhan et al. 2026, Microbiome. “The Iceman’s microbiome: unveiling millennia of microbial diversity and continuity.” Surveyed the microbiome of the Iceman and its conservation environment. [Link](https://doi.org/10.1186/s40168-026-02417-6)
14. Maixner et al. 2016, Science. “The 5300-year-old *Helicobacter pylori* genome of the Iceman.” Reconstructed the 5,300-year-old *Helicobacter pylori* genome from the Iceman’s gut content. [Link](https://doi.org/10.1126/science.aad2545)
15. Gallet et al. 2022, Virus Evolution. “Gene copy number variations at the within-host population level modulate gene expression in a multipartite virus.” In faba bean necrotic stunt virus, each DNA’s abundance correlated with that of its mRNA, and DNA proportions shifted in a new host, compensating for altered transcription rates. [Link](https://doi.org/10.1093/ve/veac058)
16. Zwart and Elena 2020, Virus Evolution. “Modeling multipartite virus evolution: the genome formula facilitates rapid adaptation to heterogeneous environments.” In models, a two-segment virus was more likely to outcompete an unsegmented one as environments became more varied and their gene-expression requirements became more specific. [Link](https://doi.org/10.1093/ve/veaa022)
17. Vopálenský et al. 2019, Frontiers in Microbiology. “Messenger RNAs of Yeast Virus-Like Elements Contain Non-templated 5′ Poly(A) Leaders, and Their Expression Is Independent of eIF4E and Pab1.” mRNAs of *Kluyveromyces lactis* linear plasmids lacked 3′ poly(A) tails and carried mostly uncapped 5′ poly(A) leaders; those with longer leaders were probably translated independently of eIF4E and Pab1. [Link](https://doi.org/10.3389/fmicb.2019.02366)

## Related conjectures

- [277. Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments](../../06-mobile-dna/277-sets-of-single-gene-dna-circles/conjecture.md)
- [146. The sole DNA polymerase δ gene of *Conidiobolus coronatus* may reside on extrachromosomal DNA](../../06-mobile-dna/146-fungal-dna-polymerase/conjecture.md)
- [312. Hundreds of single-gene RNAs in plankton may form an RNA genome tenfold larger than any known](../../03-splicing/312-candidate-rna-genomes-in-plankton/conjecture.md)
- [247. Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase](../../06-mobile-dna/247-small-linear-dnas-in-cyanobacteria/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/39

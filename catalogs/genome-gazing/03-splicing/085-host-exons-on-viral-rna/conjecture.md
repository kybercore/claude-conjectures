---
id: 85
title: "RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Eukaryotic viruses", "Invertebrates", "RNA processing", "Horizontal transfer", "Splicing and RNA processing", "Horizontal gene transfer", "Trans-splicing", "Introns and inteins", "RNA viruses", "Insects", "Virology", "RNA biology", "Double-stranded RNA viruses", "Splice acceptor", "Toti-like viruses of bark beetles, flower bugs, and a sea snail", "Microbes", "Genes and RNA", "Animals", "RNA reads", "DNA reads", "Genomes"]
related: [100, 169, 138, 144]
version: 3
released_at: "2026-12-17T16:19:42Z"
source: "https://conjectures.claude.com/genome-gazing/85"
---

# 85. RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing

## Teaser

Double-stranded RNA viruses are thought to transcribe in the cytoplasm, yet RNA-seq of eight such viruses shows host exons joined to a viral splice acceptor.

## Significance if true

Double-stranded RNA viruses, including totiviruses and their toti-like relatives, are generally thought to make mRNA only inside viral particles in the cytoplasm. Their RNA is therefore not expected to meet the spliceosome, which joins exons in the host nucleus. If the conjecture is correct, certain toti-like viruses of insects and a sea snail would be an exception, because the spliceosome would attach many different host exons to their RNA. Some viruses regarded as cytoplasmic would thus have a nuclear phase.

## Summary

Some viral RNAs carry host sequence, as in influenza virus [1] and, reportedly, a dinoflagellate virus [2]. RNA from adenovirus [3] and HIV [4] can acquire such sequence by trans-splicing, which joins a splice donor in one RNA to a splice acceptor in another. Such splicing occurs in the nucleus, where RNA of a toti-like virus of planarians has been seen [5]. Bulk RNA-seq reads from bark beetles, flower bugs, and a sea snail now show host exons joined to the RNA of eight toti-like viruses, in place of the viral 5′ leader (Fig. 1a). These junctions, seen in 811 read pairs, involve about 500 different host exon ends in total but just one splice acceptor in each virus. Nearly all exon ends traced in host DNA (269 of 270, for four of the viruses) precede a splice donor, as trans-splicing requires. This pattern favors splicing over random fusion, although artifacts remain possible. Moreover, one flower bug virus itself contains two introns, and its first gene is intact only after splicing. The RNA of these toti-like viruses may therefore enter the nucleus and acquire host exons by spliceosomal trans-splicing.

![A typical double-stranded RNA virus keeps its RNA in the cytoplasm, whereas RNA of eight toti-like viruses may enter the nucleus, where a spliceosome would swap its 5′ leader for one of many host exons, above bars showing that nearly all joined exon ends precede a splice donor, against 6–9% by chance, and that one virus’s first gene runs 909 codons spliced but 4 unspliced.](figures/figure.svg)

**Fig. 1.** Some toti-like viruses may receive host exons by nuclear trans-splicing, which joins one RNA’s splice donor to another’s splice acceptor. (a) Double-stranded RNA (dsRNA) viruses are thought to transcribe in the cytoplasm (top). In eight toti-like viruses of insects and a sea snail (bottom), however, host exons replace the 5′ leader (dark blue), the sequence preceding the viral genes (light blue), on some RNAs, forming chimeras (about 500 exon ends in total; one acceptor per virus). Dashes mark proposed steps. (b) Bars show the percentage of joined exon ends that precede a splice donor in host DNA for four viruses (269 of 270) and for a recount in the flower bug *Orius laevigatus* (93 of 94), compared with the 6–9% expected by chance in that host. (c) One *O. laevigatus* virus itself contains two spliceosome-type introns. Its first gene ends after 4 codons in unspliced RNA but runs for 909 codons once both introns are removed.

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq of eight toti-like viruses reveals chimeras in which host exons are joined to one splice acceptor in each virus.

The eight viruses occur in *Ips* bark beetles, *Orius* flower bugs, and the sea snail *Enteroxenos oestergreni*, and in each virus the acceptor separates a 5′ leader from the first gene. Host exons replaced this leader in 811 read pairs, which together contained about 500 different exon ends (Fig. 2a). These chimeras varied widely in abundance. In the beetle *I. typographus*, they made up over 90% of reads at the acceptor in three libraries but only 5% of plus-strand reads in gut total RNA (Fig. 2b). No chimeras were found in 15 related viruses whose leaders had been assembled. Host exons were also almost never joined to other abundant nonhost RNAs: per read, this happened over 4,000-fold less often than at the viral acceptor in oligo(dT) libraries of the flower bug *O. laevigatus* and over 300-fold less often in beetle guts. If splicing creates the chimeras, each junction should join two splice sites. On the host side, 269 of 270 exon ends traced in DNA for four viruses directly preceded a splice donor (Fig. 1b). A second count in *O. laevigatus* agreed (93 of 94 ends, compared with 6–9% expected by chance), as did a raw-read count of the four viruses (347 of 354). On the viral side, a separate analysis found host exons joined only at the acceptor. This confinement to splice sites favors splicing over random fusion.

![Many host exons converge on one viral splice acceptor in place of the leader, beside columns in which chimeras make up over 90% of reads at the acceptor in three bark beetle libraries and 5% in gut total RNA, with none found in 15 related viruses.](figures/ev-junctions-chart.svg)

**Fig. 2.** RNA-seq reveals chimeras, in which host exons are joined to toti-like virus RNA. (a) Host exons replace the 5′ leader, which precedes the first viral gene, at one splice acceptor per virus. Counts are totals for eight viruses. (b) In the bark beetle *Ips typographus*, chimeras made up over 90% of reads at the acceptor in each of three libraries (the bar shows this lower bound) but only 5% of plus-strand reads at the acceptor in gut total RNA. No chimeras were found in the controls, 15 related viruses whose leaders had been assembled.

**Limitations.** The chimeras could be minor by-products of viruses that make their mRNA in the cytoplasm. Nonspecific host-exon fusions to rRNA were only 3–5-fold rarer per read than chimeras in beetle guts, suggesting possible artifacts.

- **Data:** Beetle and bug RNA (D1); RNA sequencing projects (D3); Host DNA runs (D5)
- **Inputs:** Twelve RNA-seq libraries covering seven viruses, from *I. subelongatus* (SRR16938487, SRR16938492, SRR16938496), *I. typographus* (SRR23455194, SRR13742311, SRR13131890), *I. duplicatus* (SRR16970624), *I. nitidus* (SRR16962689), *O. insidiosus* (SRR1821945), *O. laevigatus* (SRR29192163, SRR28092771), and *E. oestergreni* (ERR14379155). A separately counted set of 19 libraries that adds an eighth virus, from *I. calligraphus* (SRR23374304). The eight viruses belong to three lineages, one in each host genus. The *I. typographus* virus probably belongs to the species described as Ips spici-like virus 1 [6]. Comparisons used total RNA of *I. typographus* (SRR25709897) and of its guts (18 stranded libraries, including PRJNA1216986: SRR32169113, SRR32169115–SRR32169118, SRR32169127, SRR32169128), 19 related viruses (15 with an assembled leader), and contigs of host RNA and DNA.
- **Method:** In the set of 12 libraries, a custom program found viral reads with 16-nt probes and placed a junction where the reads diverged from the viral sequence. A junction needed reads that began at two or more positions on the virus and either two distinct upstream sequences or at least 10 reads (25 in a wider screen), with no minimum in the per-library counts, and an acceptor needed at least 7 pyrimidines in the 11 nt that lie 3–13 nt before its AG. Exon ends from the set of 19 libraries were located in host DNA for the viruses of *O. laevigatus*, *E. oestergreni*, *I. typographus*, and *I. subelongatus*, using *I. typographus* DNA (SRR30159621, PRJNA1013983) for the last. The second count in *O. laevigatus* scored GT donors from raw reads. In the separate analysis, joining rates at the acceptor and elsewhere were compared per covering read. First-exon enrichment was measured against donors of similar expression and intron length, and position relative to the start codon was assessed where a host reading frame was identified.
- **Outputs:** Numbers of chimeric and leader-bearing reads in each library, the distinct exon ends, and the host sequence that follows each end.

### E2. Genomic DNA from four hosts argues against the alternative that the chimeras are transcribed from viral copies integrated in host introns.

If a DNA copy of the virus lay within a host intron, ordinary cis-splicing would produce the same host-virus chimeras. Short probe sequences from each viral genome were therefore sought in DNA sequenced from the beetles *Ips typographus* and *I. nitidus*, the flower bug *Orius laevigatus*, and the snail *Enteroxenos oestergreni*. Exon ends from the chimeras served as positive controls, and most of them were found in each host (Fig. 3). By contrast, only two viral probes had a match, both in *O. laevigatus*, in a decayed viral fragment without the splice acceptor (Fig. 3). Exact matches to the viral acceptor were likewise not found in low-coverage DNA reads from 464 *I. typographus* beetles or in one *O. laevigatus* sequencing run. Three of the four hosts do carry acceptors within endogenous copies of related viruses. However, at bases where these copies differ from the present-day virus, 327 chimeric reads in *I. typographus* matched the virus and none matched a copy. Together, these results argue against old endogenous copies as the source of the chimeras.

![Under a host gene with a dashed viral copy in its intron, two columns of bars show that DNA of a sea snail, a flower bug and two bark beetles matches most host exon ends but only two viral probes, both in the flower bug.](figures/ev-dna-chart.svg)

**Fig. 3.** Host DNA argues against integrated viral copies as the source of chimeras, RNAs joining host exons to viral genes. A copy within a host intron (top) should match viral probes, short sequences from the viral genome. Bars show the percentages of exon ends from chimeras (positive control, left) and viral probes (right) found in host DNA. The search found 17 of 19 exon ends in *Enteroxenos oestergreni*, 46 of 56 in *Orius laevigatus*, 54 of 66 in *Ips typographus*, and most in *I. nitidus*. Only two probes matched, both in a decayed viral fragment in *O. laevigatus*.

**Limitations.** The chimeras could come from viral DNA made during infection, since mosquitoes reverse-transcribe viral RNA [7]. Endogenous copies are not entirely excluded, because 3 *I. nitidus* chimeric reads matched a copy, whereas 166 matched the virus.

- **Data:** Host DNA runs (D5)
- **Inputs:** *I. typographus*: 312 Illumina whole-genome runs (PRJNA1013983), PacBio run SRR12887908, and 152 further runs for the acceptor search (PRJNA1313600). *I. nitidus*: SRR14269884, SRR14269886, and PacBio run SRR14269885 (PRJNA722788). *O. laevigatus*: ERR6994870 and ERR6941611 (PRJEB38143), with RNA (ERR7012629) from the same colony as ERR6994870. *E. oestergreni*: ERR14048095, ERR14048096, and ERR14056195 (PRJEB83151). *O. insidiosus*: seven PacBio continuous long-read runs (PRJNA633727). *I. calligraphus*: SRR37899464 and SRR37899461 (PRJNA1446991) and SRR15093617 (PRJNA743429).
- **Method:** Each viral genome was tiled with probes of 24–26 nt, and a custom program sought exact matches to these probes and to the exon ends in contigs of host DNA. The acceptor of the present-day virus was also sought in 787 Gb of public *I. typographus* DNA (about one-sixth of that available) and in one *O. laevigatus* run. DNA of *I. calligraphus* was searched separately, in raw reads. Viral sequence in *O. laevigatus* DNA was measured as the share of short viral regions that exceeded a tenth of host read depth. Chimeric reads were assigned to the virus or to a DNA copy by their distinguishing bases.
- **Outputs:** Numbers of viral probes and exon ends detected in each host, and numbers of chimeric reads that match the virus or a DNA copy.

### E3. RNA-seq also shows that one flower bug virus itself contains two introns and needs splicing to encode its full-length first protein.

This virus of *Orius laevigatus* appears to be OlaeTLV1, for which an earlier study of some of the same data reported a single open reading frame [8]. However, the reads reveal a short and a long intron, both with the GT-AG boundaries that the spliceosome recognizes, and 39–69% of the plus-strand reads at these splice sites were spliced. The short intron (173 nt) interrupts the first gene, which ends after only 4 codons if this intron is retained but runs for 909 codons once both introns are removed (Fig. 1c). The long intron (3,862 nt) contains nearly all of the polymerase gene. RNA that loses this intron therefore encodes the first protein alone, whereas RNA that retains it encodes that protein fused in frame to the polymerase. Alternative splicing may thus take the place of the −1 ribosomal frameshift predicted for related viruses [9]. Splicing of the short intron occurred whether or not the RNA carried a host exon. In total-RNA libraries, all 54 fragments that began with a host exon had lost this intron, as had 67 of 102 plus-strand fragments that began with the viral leader. The full-length reading frame therefore requires splicing but not a host exon.

**Limitations.** A viral DNA copy could produce the spliced RNA, because the host DNA searched came from a different colony. Splicing might not be essential, since translation could reinitiate at codon 53 of the unspliced gene.

- **Data:** Stranded flower bug RNA (D2); RNA sequencing projects (D3)
- **Inputs:** Two kinds of *O. laevigatus* RNA-seq library, five of them stranded and random-primed (SRR29192159–SRR29192163, PRJNA1116979) and eight unstranded and oligo(dT)-selected (SRR28092765–SRR28092772, PRJNA1046017). Contigs of the virus with and without its introns.
- **Method:** The introns were defined by spliced reads with GT-AG boundaries, and their effect on the reading frame was determined from the contigs. Each fragment was classified by splice state and 5′ sequence (host exon or viral leader) and, in the stranded libraries, by strand. Read pairs linked the 5′ sequence to the short, upstream intron, and most such pairs came from two libraries of each kind.
- **Outputs:** Positions of the two introns, the reading frame of each splice form, and numbers of spliced and unspliced fragments for each 5′ sequence, strand, and kind of library.

### E4. Stranded RNA-seq shows that minus strands of this flower bug virus almost always retain the introns, suggesting that spliced RNA is rarely replicated.

The viral polymerase copies plus (coding) strands into minus strands, so any form of the RNA that is replicated should appear among minus-strand reads. In one *Orius laevigatus* library, minus strands made up 26 of 277 reads that retained an intron but none of 292 reads that had lost one (*P* ≈ 10⁻⁵ for distinct fragments; Fig. 4). The contrast persisted in a pool of this library and three others, with minus strands in 47 of 733 unspliced read pairs but only 1 of 591 spliced pairs (Fig. 4). Among chimeric reads, which carry a host exon, minus strands were also rare (1 of 75 reads in the first library). The same bias appeared in a second virus, from the guts of the bark beetle *Ips typographus*. None of this virus’s 457 chimeric reads was minus-strand, whereas reads at the start of its first gene often were (35% across four libraries and 11% in a single library). Together, these counts suggest that, at least in the flower bug virus, the genome is replicated mainly in its unspliced form.

![Beside drawings of unspliced and spliced RNA of a flower bug virus and the minus strand that replication of each would give, bars show minus strands in 26 of 277 unspliced reads and 47 of 733 unspliced read pairs, but in 0 of 292 spliced reads and 1 of 591 spliced read pairs.](figures/ev-strands-chart.svg)

**Fig. 4.** Minus strands of an *Orius laevigatus* virus almost always retain the introns, suggesting that spliced RNA is rarely replicated. Diagrams show plus strands copied into minus strands, with dashes marking the product expected if spliced RNA is replicated. Bars show the minus-strand share of unspliced reads, which cross intron borders (top), and spliced reads, which span exon junctions (bottom). Minus strands made up 26 of 277 unspliced and 0 of 292 spliced reads in one stranded RNA-seq library, and 47 of 733 unspliced and 1 of 591 spliced read pairs in this library pooled with three others.

**Limitations.** Minus strands could reflect antisense transcription of an endogenous viral copy rather than replication. Strand counts cannot tell trans-splicing from artifacts; in *O. laevigatus*, minus strands were not significantly rarer among chimeric reads than overall.

- **Data:** Stranded flower bug RNA (D2); Beetle and bug RNA (D1)
- **Inputs:** Stranded total RNA-seq of *O. laevigatus* (SRR29192163 alone and, for the pooled count, SRR29192160–SRR29192163) and of *I. typographus* guts (18 libraries, including PRJNA1216986), stranded poly(A) RNA-seq of the snail *Enteroxenos oestergreni* (ERR14379155), and contigs of the flower bug and snail viruses.
- **Method:** Library orientation gave the strand of each read. The error in this assignment was estimated from host mRNAs and from a small panel of exon ends, which gave the higher values. In *O. laevigatus*, a read was scored as unspliced if it crossed the short intron’s acceptor or either border of the long intron, and as spliced if it spanned either viral junction. Chimeric reads were counted before adapter filtering. A local peak of minus strands at the leader’s acceptor (about 200 nt) was excluded. Reads from the first gene of the *I. typographus* virus were likewise counted outside its acceptor peak, in four pooled libraries and in one library alone, whereas its chimeric reads were counted in all 18. Shares were compared by two-sided Fisher’s exact test, with 95% Wilson intervals.
- **Outputs:** For each of the three viruses, the share of minus strands in each class of read and along the genome.

## Validation

_None._

## Follow-ups

*If some toti-like viruses receive host exons by trans-splicing in the nucleus…*

### Q1. Do host exons supply 5′ caps that set some viral RNAs aside for translation?

Many RNA viruses must divide transcripts between translation and replication, and in some of these viruses the host may determine the division. Efficient translation usually needs a cap, which trypanosome mRNAs gain by trans-splicing [10] and which the yeast totivirus L-A steals from host mRNA with its coat protein [11]. Trans-spliced viral RNA should be capped but should no longer be a complete genome, recalling the plant retrotransposon *BARE*, whose capped RNAs are translated and whose uncapped ones are packaged for replication [12]. An answer might reveal cap snatching that requires a splice site but no viral enzyme.

### Q2. Have viral splice acceptors turned integrated copies of toti-like viruses into ready-made exons for host genes?

Hosts can gain new genes from viruses, but only if the integrated copy is expressed. Double-stranded RNA viruses appear to have left genes in arthropods [13], and three hosts of toti-like viruses carry integrated toti-like sequences with acceptors. Because one viral acceptor works with many exons, a copy inside an intron could yield a fusion protein, as does a transposon that became an exon of the primate *CSB* gene [14]. Such fusions could show that sites for capturing host exons also let hosts capture viral genes.

## Data sources

### D1. Beetle and bug RNA

RNA reads of *Ips* beetles and *Orius* bugs carrying toti-like viruses, with further libraries of the same studies, and of the stink bug *Coridius* (SRR12675202), whose related virus shows no host exon

- [SRR16938487](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938487)
- [SRR16938492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938492)
- [SRR16938496](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16938496)
- [SRR23455194](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23455194)
- [SRR13742311](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742311)
- [SRR13131890](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13131890)
- [SRR16970624](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16970624)
- [SRR16962689](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16962689)
- [SRR1821945](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1821945)
- [SRR29192163](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192163)
- [SRR28092765](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092765)
- [SRR28092766](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092766)
- [SRR28092767](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092767)
- [SRR28092768](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092768)
- [SRR28092769](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092769)
- [SRR28092770](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092770)
- [SRR28092771](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092771)
- [SRR28092772](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28092772)
- [ERR7012629](https://www.ebi.ac.uk/ena/browser/view/ERR7012629)
- [SRR23374304](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23374304)
- [SRR25709897](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25709897)
- [SRR32169113](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169113)
- [SRR32169115](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169115)
- [SRR32169116](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169116)
- [SRR32169117](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169117)
- [SRR32169118](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169118)
- [SRR32169127](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169127)
- [SRR32169128](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32169128)
- [SRR12675202](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12675202)

### D2. Stranded flower bug RNA

Stranded total RNA of *Orius laevigatus* used for strand and intron counts

- [SRR29192159](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192159)
- [SRR29192160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192160)
- [SRR29192161](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192161)
- [SRR29192162](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192162)
- [SRR29192163](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29192163)

### D3. RNA sequencing projects

Projects holding the beetle and flower bug RNA libraries

- [PRJNA779691](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA779691)
- [PRJNA702426](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA702426)
- [PRJNA679450](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA679450)
- [PRJNA781068](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA781068)
- [PRJNA780600](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA780600)
- [PRJNA272271](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA272271)
- [PRJNA1116979](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1116979)
- [PRJNA1046017](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1046017)
- [PRJNA932788](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA932788)
- [PRJNA1216986](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1216986)

### D4. Sea snail reads

RNA and DNA reads of the parasitic snail *Enteroxenos oestergreni*

- [ERR14379155](https://www.ebi.ac.uk/ena/browser/view/ERR14379155)
- [ERR14048095](https://www.ebi.ac.uk/ena/browser/view/ERR14048095)
- [ERR14048096](https://www.ebi.ac.uk/ena/browser/view/ERR14048096)
- [ERR14056195](https://www.ebi.ac.uk/ena/browser/view/ERR14056195)
- [PRJEB83151](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83151)

### D5. Host DNA runs

Genomic DNA reads of *Ips typographus*, *I. nitidus*, *I. calligraphus*, *Orius laevigatus*, and *O. insidiosus*

- [PRJNA1013983](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1013983)
- [SRR30159621](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30159621)
- [PRJNA1313600](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1313600)
- [SRR12887908](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12887908)
- [SRR14269884](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269884)
- [SRR14269885](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269885)
- [SRR14269886](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14269886)
- [PRJNA722788](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA722788)
- [ERR6994870](https://www.ebi.ac.uk/ena/browser/view/ERR6994870)
- [ERR6941611](https://www.ebi.ac.uk/ena/browser/view/ERR6941611)
- [PRJEB38143](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38143)
- [PRJNA633727](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA633727)
- [SRR37899464](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37899464)
- [SRR37899461](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37899461)
- [PRJNA1446991](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1446991)
- [SRR15093617](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15093617)
- [PRJNA743429](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA743429)

## References

1. Ho et al. 2020, Cell. “Hybrid Gene Origination Creates Human-Virus Chimeric Proteins during Infection.” In influenza A and Lassa viruses, viral polymerases cleaved short capped host mRNA 5′ ends to prime viral transcription, yielding host-virus chimeric mRNAs, some translated from host AUGs. [Link](https://doi.org/10.1016/j.cell.2020.05.035)
2. Levin et al. 2017, The ISME Journal. “Evidence for a role of viruses in the thermal sensitivity of coral photosymbionts.” Transcriptomes of type C1 *Symbiodinium* revealed a novel +ssRNA virus and NCLDV transcripts whose expression shifted with heat stress, implicating viruses in thermal sensitivity. [Link](https://doi.org/10.1038/ismej.2016.154)
3. Kikumori et al. 2002, FEBS Letters. “Naturally occurring heterologous trans‐splicing of adenovirus RNA with host cellular transcripts during infection.” During infection with the E1B-55K-deleted adenovirus dl1520, viral RNA was trans-spliced to host pre-mRNAs including beta-actin and GAPDH, possibly disrupting cell function. [Link](https://doi.org/10.1016/s0014-5793%2802%2902878-8)
4. Caudevilla et al. 2001, FEBS Letters. “Heterologous HIV‐nef mRNA trans‐splicing: a new principle how mammalian cells generate hybrid mRNA and protein molecules.” HIV-*nef* RNA was trans-spliced via cryptic 5′ splice sites to SV40 T-antigen and cellular transcripts, yielding hybrid mRNAs and proteins, including eight cellular hybrids. [Link](https://doi.org/10.1016/s0014-5793%2801%2902957-x)
5. Burrows et al. 2020, Journal of Virology. “A Novel Taxon of Monosegmented Double-Stranded RNA Viruses Endemic to Triclad Flatworms.” Described a novel dsRNA virus, SmedTV, in *Schmidtea mediterranea* by in situ hybridization and single-cell sequencing, showing persistent, neurally enriched infection curable by RNAi, with both strands of viral RNA in nuclei. [Link](https://doi.org/10.1128/jvi.00623-20)
6. Sutela et al. 2024, Crop Protection. “Viral diversity in the European spruce bark beetle *Ips typographus* as revealed through high-throughput sequencing.” Described the RNA viruses of Finnish *Ips typographus* by high-throughput sequencing, including a virus affiliated with the proposed family *Spiciviridae*. [Link](https://doi.org/10.1016/j.cropro.2024.106706)
7. Goic et al. 2016, Nature Communications. “Virus-derived DNA drives mosquito vector tolerance to arboviral infection.” *Aedes* mosquitoes infected with chikungunya or dengue viruses reverse-transcribed viral RNA into virus-derived DNA via endogenous reverse transcriptase, which was required for tolerance and survival. [Link](https://doi.org/10.1038/ncomms12410)
8. Hernández-Pelegrín et al. 2024, Journal of Invertebrate Pathology. “Rich diversity of RNA viruses in the biological control agent, *Orius laevigatus*.” Described 27 RNA viruses in transcriptomes of five *Orius laevigatus* populations, including the single-ORF toti-like virus OlaeTLV1, and 24 endogenous viral elements in the host genome. [Link](https://doi.org/10.1016/j.jip.2024.108175)
9. Ottati et al. 2020, Viruses. “New Viral Sequences Identified in the Flavescence Dorée Phytoplasma Vector Scaphoideus titanus.” Described Scaphoideus titanus toti-like virus 1 and predicted, from a slippery site and a pseudoknot, that its polymerase is made by −1 ribosomal frameshifting, as proposed for two related insect viruses. [Link](https://doi.org/10.3390/v12030287)
10. Douris et al. 2009, Molecular Biology and Evolution. “Evidence for Multiple Independent Origins of trans-Splicing in Metazoa.” Spliced leader trans-splicing was described as providing the mRNAs of trypanosomes, nematodes, and flatworms with a leader and cap that allowed efficient translation. [Link](https://doi.org/10.1093/molbev/msp286)
11. Fujimura and Esteban 2011, Proceedings of the National Academy of Sciences. “Cap-snatching mechanism in yeast L-A double-stranded RNA virus.” The yeast totivirus L-A transferred caps from mRNA to its own transcripts in vitro, and a coat protein mutation greatly impaired their capping and expression in cells. [Link](https://doi.org/10.1073/pnas.1111900108)
12. Chang et al. 2013, PLoS ONE. “BARE Retrotransposons Are Translated and Replicated via Distinct RNA Pools.” The plant retrotransposon *BARE* made capped transcripts that were translated but could not be copied into DNA, and uncapped transcripts destined for packaging and reverse transcription. [Link](https://doi.org/10.1371/journal.pone.0072270)
13. Liu et al. 2010, Journal of Virology. “Widespread Horizontal Gene Transfer from Double-Stranded RNA Viruses to Eukaryotic Nuclear Genomes.” Genes of totiviruses and partitiviruses had homologs in the nuclear genomes of plants, arthropods, fungi, nematodes, and protozoa, likely through horizontal transfer, and some of the homologs were conserved and expressed. [Link](https://doi.org/10.1128/jvi.00955-10)
14. Pavelitz et al. 2013, Mobile DNA. “PGBD5: a neural-specific intron-containing piggyBac transposase domesticated over 500 million years ago and conserved from cephalochordates to humans.” A *PGBD3* transposon inserted in the primate *CSB* gene was described as an alternative last exon, letting the gene produce a conserved fusion protein as well as full-length CSB. [Link](https://doi.org/10.1186/1759-8753-4-23)

## Related conjectures

- [100. Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes](../../03-splicing/100-introns-in-plant-dsrna-viruses/conjecture.md)
- [169. A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing](../../03-splicing/169-possible-virus-to-host-trans-splicing/conjecture.md)
- [138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome](../../06-mobile-dna/138-candidate-intron-in-viral-rna/conjecture.md)
- [144. Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes](../../03-splicing/144-chimeric-hsp70-rnas/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/85

---
id: 172
title: "A permuted group II ribozyme and its partner protein may nick plasmid DNA to initiate conjugation"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "RNA processing", "Mobile elements", "RNA-guided systems", "CRISPR", "Splicing and RNA processing", "Mobile genetic elements", "Ribozymes", "Plasmids", "Gene transfer", "RNA biology", "Microbial genomics", "group II introns", "Nanopore read ends", "plasmid conjugation", "Plasmids of Escherichia coli, Thermus, Acinetobacter, Ralstonia, and relatives", "Microbes", "Genes and RNA", "Proteins", "DNA reads", "RNA reads", "Genomes"]
related: [316, 97, 307, 303]
version: 3
released_at: "2026-12-17T16:20:42Z"
source: "https://conjectures.claude.com/genome-gazing/172"
---

# 172. A permuted group II ribozyme and its partner protein may nick plasmid DNA to initiate conjugation

## Teaser

Some plasmids encode a ribozyme where relatives encode the usual nickase, yet their extracted DNA sometimes appears nicked at a site complementary to this RNA.

## Significance if true

Many plasmids spread between bacteria by conjugation through type IV secretion systems. Transfer starts when an enzyme called a relaxase nicks one DNA strand, and every enzyme known to make this nick is a protein. Instead of the usual relaxase, however, some plasmids encode a ribozyme and a partner protein. If the conjecture is correct, these two would together make the nick at a site that the RNA selects by base pairing. Catalytic RNA could thus help to move genes between cells.

## Summary

Group II introns are self-splicing ribozymes that can also cut DNA [1][2]. Some bacteria encode permuted forms, whose domains are reordered [3][4][5]. The biological role of these forms is unknown, although they have been proposed to cut RNA or DNA, an activity that associated mobile elements might exploit [6]. Genome sequences now show that, in most of its lineages, the permuted ribozyme can base-pair with a short site upstream of its gene. Public sequencing reads further indicate that extracted DNA is sometimes broken within this pairing site, at the bond that the ribozyme is predicted to cut (Fig. 1a). In four cultures chosen for this signal, 69–96% of the Illumina reads covering the bond on one strand started exactly there, as expected at a DNA end (Fig. 1b). RNA-seq reads from one *Thermus* study also link a relative of these plasmids’ ribozyme to hundreds of host RNA sites, most of which follow a motif complementary to its target-binding loop. Within one plasmid family, the DNA break also appears in some members that encode the ribozyme and its partner protein, AcpG, where their relatives encode a relaxase. In these plasmids, the ribozyme and AcpG may nick one DNA strand at the pairing site and thereby initiate conjugation (Fig. 1a, c).

![A usual plasmid encodes a relaxase protein that nicks one DNA strand for transfer to another cell, whereas a ribozyme plasmid encodes an RNA that is proposed to pair with a site and, with AcpG, nick it to start transfer, above bars showing that many reads start at or stop near the site and that the relaxase gene common in relatives is not found near acpG.](figures/figure.svg)

**Fig. 1.** A group II ribozyme RNA and its partner protein AcpG may nick some plasmids to initiate conjugation. (a) In one plasmid family, the genes for the ribozyme and AcpG lie where relatives encode a relaxase, the usual nickase. In the proposed steps (dashed), the ribozyme and AcpG would nick one strand at the pairing site, an upstream sequence complementary to the ribozyme. A break is seen there in some extracted DNA. (b) In four cultures chosen for this signal, 69–96% of Illumina reads covering the predicted nick on the site-bearing strand start there. In *E. coli*, 33% of Nanopore reads on that strand stop nearby, compared with 6% on the other strand (control), although this difference depends strongly on library kit or study (ligation-kit medians, 12% compared with 9%). (c) Plasmid loci span 10 kb on either side of the gene for the coupling protein, which delivers DNA for transfer. A MOBC-type relaxase gene occurs at 0 of 17 loci with *acpG*, compared with 13 of 38 in their nearest relatives and 165 of 203 in the wider plasmid family (controls).

## Outcome

_None._

## Evidence

### E1. Genome sequences show that most ribozyme lineages have an upstream pairing site, and cDNA assemblies contain the ribozyme joined to this site.

Group II introns recognize their targets by base pairing through an exon-binding loop, so the complement of this loop was sought around each permuted ribozyme gene. An exact eight-nucleotide complement, the pairing site, lay upstream in 271 of 341 ribozyme lineages. By contrast, the best-matching control stretch from elsewhere in the RNA had such a complement in only 8 of 186 lineages. Four site sequences account for 233 of the 271 matches. Because related lineages could simply have inherited the same match, evolutionary changes in the loop provide a more informative test. After 33 of 46 such changes, the site matched the new loop, compared with only 0.7 matches expected by chance, and this covariation indicates selection for pairing. By analogy with splicing, the paired ribozyme is predicted to cut after the sixth nucleotide of the site and could become joined to the cut end [2]. Public cDNA assemblies contained the expected junction between the ribozyme and the site at 41 of 117 loci (34 from *Acinetobacter*, one from a plasmid with a secretion system) but at none of 749 decoy sites used as controls. Together, the covariation and the junctions suggest that the loop recognizes the site, probably after the site is transcribed into RNA.

**Limitations.** RNA splicing alone would explain these results, so they neither show nor exclude DNA cleavage. Covariation between the ribozyme’s loop and its pairing site was also weaker than predicted in two tests.

- **Data:** OpenGenome2 metagenome set; IMG/PR plasmid database; PLSDB 2025; SRA cDNA assemblies; Hot-spring DNA runs; E. coli RNA-seq (D6)
- **Inputs:** Pairing sites were sought in 341 ribozyme lineages and in 19 complete PLSDB 2025 plasmids. Covariation was examined in 269 lineages from the OpenGenome2 metagenome set and in eight IMG/PR plasmid backbones. The junction count drew on cDNA assemblies of 20 SRA runs from at least 10 studies. Hot-spring DNA runs (SRR32675017 and SRR32625312) and *E. coli* RNA-seq runs (including ERR14088132 and SRR12779466) were also examined.
- **Method:** Ribozymes were identified with a custom profile, and the exact reverse complement of each loop was sought upstream on the same strand (within 800 nucleotides for covariation). Loop changes were counted on a neighbor-joining tree, excluding branches with under 70% bootstrap support, and chance matches were estimated by assigning sites at random. The thresholds for two covariation tests were specified in advance. The cDNA assemblies were searched for the junction (nucleotide 6 of the site joined to nucleotide 1 of the ribozyme body), with decoy sites as controls.
- **Outputs:** Each lineage was scored for an exact upstream site, each loop change was scored for a matching site, and each locus was scored for a junction.

### E2. Public Illumina and Nanopore reads point to a break at or near the pairing site in the extracted DNA of some ribozyme plasmids.

In some Illumina libraries, many reads from one DNA strand start at the bond where the ribozyme is predicted to cut its pairing site, the complementary sequence upstream of its gene. Such a pileup is expected if the strand was already broken at this bond before shearing and adapter ligation. In four bacterial cultures chosen for this signal, 69–96% of reads covering the bond on the site-bearing strand started exactly there (Fig. 1b). The same break occurred in 31 of 177 sequencing runs from the plasmid family proposed to use the ribozyme for transfer, mostly in *Ralstonia* plasmids (these runs did not include *E. coli*). Two wider surveys found the break in 7 of 14 and 8 of 51 ribozyme lineages. A third survey covered 573 lineages: 47 had the break, 10–23 lacked it, and most could not be called. Of 51 lineages with a read-start peak near the site, 46 had the peak at this bond, across 15 site sequences, and one had it one nucleotide away (Fig. 2b). In at least five lineages, some reads at the break began with 2–4 extra nucleotides matching the ribozyme’s 3′ end (2.1% of starts in seven libraries chosen for them), a possible trace of attached RNA. Nanopore reads, which can stop at a break, pointed to the same region. In *E. coli* carrying the ribozyme and its partner gene *acpG*, 33% of reads from the site-bearing strand stopped near the bond, compared with 6% of those from the other strand (Fig. 2a). Both methods thus suggest that extracted DNA is sometimes nicked at or near the pairing site.

![Nanopore reads stop just before a break in the pairing site and Illumina reads start just after it, above bars showing 33% of Nanopore reads stopping on the site-bearing strand against 6% on the other strand, and the Illumina peak at the predicted cut in 46 of 51 lineages and elsewhere in five (one 1 nt away, four 108 to 257 nt away).](figures/ev-starts-chart.svg)

**Fig. 2.** Sequencing reads (arrows) suggest that extracted plasmid DNA is sometimes broken at or near the pairing site, the ribozyme’s complementary upstream sequence. (a) In 47 *E. coli* runs, 33% of Nanopore reads from the site-bearing strand stopped within 40 nucleotides before the predicted ribozyme cut, compared with 6% from the other strand (control). This difference depended on the library kit or study and seldom recurred in other datasets. (b) Of 573 ribozyme lineages surveyed, 51 had a peak of Illumina read starts within 300 nt of the site. The peak lay at the predicted cut in 46 and elsewhere in 5 (one at 1 nt, four 108–257 nt off).

**Limitations.** A protein nickase or DNA extraction, rather than the ribozyme, could cause the break. Nanopore results in *E. coli* depended on kit or study: typically 54% of reads stopped with rapid kits, versus 12% with ligation kits.

- **Data:** SRA Illumina sequencing runs; ENA Illumina sequencing runs; SRA Nanopore sequencing runs; ENA Nanopore sequencing runs; DDBJ sequencing runs
- **Inputs:** The four cultures (SRR6994166, SRR8902871, SRR1798194, and SRR3659420) were of *Agitococcus*, *Photobacterium*, *Synechococcus* (with a locus from a *Thermus*-like species), and *Acinetobacter*. Further Illumina data included a 238-run survey, a set of 177 runs from the plasmid family (outside *E. coli*), and 11 runs with 12 control nicks made by three classes of relaxase. Nanopore data included 47 *E. coli* runs from 19 studies (among them ERR14041809 and DRR932742), as well as SRR37292761, SRR37292886, and SRR37292690.
- **Method:** Illumina read starts were counted by strand and mate around the bond after nucleotide 6 of the pairing site and compared with those at the control nicks. The survey of 14 lineages used ligation libraries. A custom program counted Nanopore 3′ ends and stalls by strand in the 40 nucleotides before the bond, with the IncI1 plasmid nick site mapped in plasmid R64 [7] as the positive control. The 40-nucleotide window, the thresholds for the four cultures, and the tests that did not confirm the break in the plasmid family were specified in advance. The 238-run survey and the comparisons of control nicks and kits were exploratory.
- **Outputs:** The fraction of covering Illumina reads that started at the bond was recorded for each run and locus. The fraction of Nanopore reads that ended or stalled was recorded for each strand and run.

### E3. Illumina reads show that a short motif alone does not position the break, which can occur on plasmids that encode neither the ribozyme nor a recognizable nickase.

A protein alone could make the break in the pairing site by recognizing TTCC, the motif that usually ends this site. However, in two ribozyme lineages where a natural extra T shifts this motif by one base, the break did not shift with it. In a *Thermus igniterrae* culture, for example, 1,249 reads started at the bond predicted for the ribozyme, compared with 24 at the shifted motif. Moreover, nine complete plasmids with the break all lacked a known relaxase, and six of them also lacked a recognizable rolling-circle initiator, another type of nickase. Some small plasmids carry the site and its upstream sequence without the ribozyme, *acpG*, or any recognizable nickase gene. Even these plasmids showed the break in five mixed microbial samples, although all five samples contained *acpG* elsewhere. Whether the break depends on a ribozyme locus was examined in *Deinococcus radiodurans*, which has a related ribozyme with a different partner gene. Public reads showed the break in 39 laboratory lines but hardly at all (5% of reads or less) in three others with an insertion in this locus. One mutant line and one stock with an intact locus, sequenced in other libraries, also lacked the break. In this species, the break nevertheless appears to require the locus. Natural lesions point the same way for ribozymes with *acpG*. In pooled fly samples (PRJNA1518903), some plasmid copies had a transposon inside ribozyme domain V, with *acpG* and the site unchanged. These copies gave fragments crossing the bond far more often than intact copies did (119 fragments starting before the bond per 271 after it, compared with 7 per 97). Five natural *acpG* disruptions showed no break, and neither did sites that keep *acpG* without the ribozyme.

**Limitations.** A protein alone could make the break by recognizing the upstream sequence. Where the ribozyme’s exon-binding loop and target changed together, the expected break went undetected in 16 of 17 datasets (mostly of unproven sensitivity).

- **Data:** SRA Illumina sequencing runs; ENA Illumina sequencing runs; SRA RNA-seq runs
- **Inputs:** Public runs included SRR3951453, SRR960191, ERR12115582, SRR15221277, and SRR32892802, as well as runs from laboratory lines of *Deinococcus radiodurans* and pooled fly samples (PRJNA1518903). The nine complete plasmids span five lineages, and the small ribozyme-free plasmids measure about 1.9 kb where complete.
- **Method:** Illumina read starts were counted by strand at the predicted bond, after nucleotide 6 of the pairing site. Most comparisons were exploratory.
- **Outputs:** The fraction of covering reads that started at the bond was recorded for each run and locus.

### E4. Genome comparisons in one plasmid family show that some members carry the ribozyme and *acpG* where others have a relaxase gene, hinting at a role in transfer.

The plasmid family is defined by a VirD4/TraG-type coupling protein, which delivers DNA to a type IV secretion system (T4SS). In a ribozyme-enriched sample of 121 lineages of this family, 72 had a relaxase gene of the MOBC type beside the coupling gene. Another 48 instead had the ribozyme and *acpG*, which encodes a predicted inactive reverse transcriptase. The two arrangements rarely coincided, either in this sample or in two further genome sets. In a count of individual coupling genes, none of the 34 near *acpG* had a MOBC-type gene within 10 kb. By contrast, such a gene accompanied 26 of 53 coupling genes in the nearest relatives and 336 of 400 in the wider family (184 of 247, compared with 0 of 17 near *acpG*, where 10 kb was readable on both sides). A relaxase could be encoded farther along the plasmid, but none was recognized on any of the family’s 19 ribozyme plasmids (four lineages) in the database PLSDB. Nevertheless, 16 of these plasmids encoded a complete T4SS. An earlier *Ralstonia* survey likewise noted T4SS clusters without an identifiable relaxase but did not describe an associated RNA [8]. Together, these observations raise the speculative possibility that, in this family, the ribozyme and AcpG start the transfer of the plasmids that encode them (Fig. 1a).

**Limitations.** Gene arrangement alone does not establish a role in transfer and could reflect shared ancestry. Of 95 isolates carrying this family’s ribozyme plasmids, 85 encode a relaxase elsewhere in the genome that could act instead [9].

- **Data:** NCBI, ENA, JGI sequences; PLSDB 2025; GTDB R232 representatives
- **Inputs:** The 121 lineages came from 837 loci in public NCBI, ENA, JGI, and Logan sequences, with large coupling-protein clusters subsampled. The two genome sets were 199,923 GTDB R232 representatives and 13,645 newer genomes. Other inputs included 1,380 plasmids of the family in PLSDB 2025, 21,054 T4SS plasmids, and 257 draft host genomes.
- **Method:** Genes within 10 kb of each coupling gene were searched with profile hidden Markov models, and intact *mobC* was counted within 5 kb in PLSDB. Relaxases were also sought with Pfam, MOB-suite, a custom program, and fold searches of predicted structures. AcpG was classified from AlphaFold models and related sequences. Lineages were grouped at 70% identity, and switches between relaxase and ribozyme were counted on a maximum-likelihood tree. The test of how many lineages with a T4SS lack a relaxase was specified in advance.
- **Outputs:** Each lineage was scored for the gene beside the coupling gene, each plasmid and host was scored for a recognizable relaxase gene, and switches were counted per tree.

### E5. RNA-seq reads from *Thermus* link a related permuted ribozyme to hundreds of host RNA sites, most of which match its exon-binding loop.

*Thermus tengchongensis* encodes a ribozyme of the same class, a group II ribozyme with reordered (permuted) domains, near *acpG*. In one bulk RNA-seq study, chimeric reads linked both of the ribozyme’s splice sites to host RNAs, usually two nucleotides downstream of GAGG (Fig. 3). This motif is complementary to the ribozyme’s exon-binding loop, the part that group II introns use to base-pair with their targets. In 15 libraries, GAGG preceded 942 of the 1,065 host sites joined to the 3′ splice site, but only 1.3% of all genomic positions. A related ribozyme in *Pseudoalteromonas* TAC125 has a loop complementary to AAGA instead. In cultures grown at 25–30 °C, 19 of its 22 junction sites followed AAGA (0.66% expected by chance), and none followed GAGG. The junctions fit reverse splicing, by which other group II introns insert themselves into RNA in vitro [10] and into *Lactococcus* mRNAs [11]. For permuted ribozymes, such targeting of separate RNAs had only been proposed [6]. The junctions support one part of the conjecture, target selection by the loop, but they involve RNA and do not show DNA nicking.

![A drawing shows the guide loop paired with host RNA and two kinds of chimeric read, whose sites mostly follow GAGG (942 of 1,065 and 1,269 of 1,589), and bars show that 84% of host fragments joined to ribozyme domain VI start right after a guide-loop match, against 1.6% of control fragments from other chimeric reads.](figures/ev-thermus-chart.svg)

**Fig. 3.** Most *Thermus tengchongensis* RNA sites joined to the ribozyme lie two nucleotides downstream of GAGG, a motif complementary to its guide loop. The top panel shows proposed base pairing and reverse splicing (dashes) and counts host sites joined to ribozyme domain VI (15 RNA-seq libraries) or domain I (all 18). Below, bars show the share of host fragments starting immediately after a match (at least five of the six GAGGUU nucleotides) in the three libraries outside those 15. Matches precede 883 of 1,054 fragments joined to domain VI (84%), versus 22 of 1,340 control fragments from other chimeric reads (1.6%).

**Limitations.** Template switching during reverse transcription or joining after cell lysis could produce these rare junctions (about 1 per 1,000 uncut reads at matching sites). They also fit a rival reading in which the ribozyme acts on RNA and the DNA break is a side effect.

- **Data:** Thermus RNA-seq study (D7); Ribozyme locus reference (D8); TAC125 RNA-seq (D9)
- **Inputs:** Eighteen *T. tengchongensis* bulk RNA-seq libraries (PRJNA744652), including the subset of 15. The type-strain genome (GCF_021462405.1), with its ribozyme locus on NZ_JAKEDU010000022.1. For *Pseudoalteromonas* TAC125, 54 RNA-seq runs from cultures grown at 25–30 °C, among 87 runs in one study (PRJEB105227).
- **Method:** The ribozyme’s domains and neighboring genes were mapped in the type-strain sequence. Custom programs, with counting rules that differed among ribozymes, identified reads joining a ribozyme to host RNA and scored the upstream host sequence against each exon-binding loop. Chance levels came from all genomic positions in *T. tengchongensis* and from control positions in TAC125. The motif test on the pooled TAC125 runs was specified in advance.
- **Outputs:** Number of host junction sites for each ribozyme, and the share that followed the motif complementary to its loop, compared with the share expected by chance.

## Validation

_None._

## Follow-ups

*If a ribozyme and the protein AcpG nick some plasmids to start conjugation…*

### Q1. Does the ribozyme enter the recipient cell and splice the transferred DNA back into a circle?

Conjugation moves DNA and proteins between cells, but it may also deliver working RNA enzymes. Most bacterial relaxases stay joined to the transferred strand [12], and in *Escherichia coli* one relaxase acts inside the recipient [13], where that strand must be resealed. Nucleotides at some breaks match the ribozyme, hinting that it stays attached too, and because such permuted bacterial ribozymes can make RNA circles [6], this ribozyme might also circularize DNA. An answer could explain the ribozyme’s reordered domains as an adaptation for opening and closing plasmids.

### Q2. Can the ribozyme act as a DNA recombinase, fusing plasmids that share a pairing site?

An RNA that both guides and catalyzes DNA recombination could reshape genomes in ways now credited to proteins. The relaxase of bacterial plasmid R388 can recombine two copies of its target site [14], and in vitro a yeast group II intron recombines RNAs that it pairs with [15]. The ribozyme may also nick plasmids carrying its pairing site but not its gene, so two cut plasmids could swap ends. An answer might reveal pairing sites as hotspots where plasmids merge and trade genes.

## Data sources

### D1. *E. coli* Nanopore runs

Public Nanopore runs of *E. coli* isolates carrying the ribozyme plasmid

- [ERR14041809](https://www.ebi.ac.uk/ena/browser/view/ERR14041809)
- [SRR37292761](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292761)
- [SRR37292886](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292886)
- [SRR37292690](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37292690)
- [DRR932742](https://www.ncbi.nlm.nih.gov/sra/?term=DRR932742)
- [DRR275266](https://www.ncbi.nlm.nih.gov/sra/?term=DRR275266)
- [PRJEB83217](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83217)
- [PRJNA658369](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA658369)
- [PRJDB40793](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB40793)
- [PRJDB10561](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB10561)

### D2. Illumina read starts

Sheared Illumina libraries of four cultures carrying the ribozyme and *acpG*, fly testis Hi-C (PRJNA658352), and pooled fly samples (PRJNA1518903)

- [SRR6994166](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6994166)
- [SRR8902871](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8902871)
- [SRR1798194](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1798194)
- [SRR3659420](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3659420)
- [PRJNA658352](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA658352)
- [PRJNA1518903](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1518903)

### D3. IncI1 nick positive control

Nanopore reads of an IncI1 plasmid in *Salmonella*, ending at its mapped nick

- [SRP413090](https://www.ncbi.nlm.nih.gov/sra/?term=SRP413090)
- [SRR23803329](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23803329)
- [SRR23803330](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23803330)
- [SRR23803331](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23803331)

### D4. Complete ribozyme plasmids

Nineteen complete plasmids with ribozyme, *acpG*, and a T4SS coupling gene

- [CP061000.1](https://www.ncbi.nlm.nih.gov/nuccore/CP061000.1)
- [CP088440.1](https://www.ncbi.nlm.nih.gov/nuccore/CP088440.1)
- [CP088743.1](https://www.ncbi.nlm.nih.gov/nuccore/CP088743.1)
- [CP088859.1](https://www.ncbi.nlm.nih.gov/nuccore/CP088859.1)
- [NC_010124.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_010124.1)
- [NZ_AP024960.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP024960.1)
- [NZ_AP025261.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP025261.1)
- [NZ_CP011521.2](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP011521.2)
- [NZ_CP012607.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP012607.1)
- [NZ_CP016025.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP016025.1)
- [NZ_CP022995.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP022995.1)
- [NZ_CP040266.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP040266.1)
- [NZ_CP045281.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP045281.1)
- [NZ_CP045715.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP045715.1)
- [NZ_CP054365.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP054365.1)
- [NZ_CP066773.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP066773.1)
- [NZ_CP093537.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP093537.1)
- [NZ_CP124463.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP124463.1)
- [NZ_LR890201.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_LR890201.1)

### D5. Hot-spring DNA junction

Hot-spring DNA libraries containing the junction between the pairing site and the ribozyme in double-stranded DNA

- [SRR32675017](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32675017)
- [SRR32625312](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32625312)

### D6. E. coli RNA-seq

Public RNA-seq runs of *E. coli* carriers read for the ribozyme transcript

- [ERR14088132](https://www.ebi.ac.uk/ena/browser/view/ERR14088132)
- [SRR12779466](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12779466)

### D7. Thermus RNA-seq study

RNA-seq libraries of *Thermus tengchongensis* cultures grown at 60 °C, one study

- [PRJNA744652](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA744652)
- [SRR15068233](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068233)
- [SRR15068220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068220)
- [SRR15068235](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068235)
- [SRR15068230](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068230)

### D8. Ribozyme locus reference

Type-strain genome containing the permuted ribozyme and neighboring AcpG gene

- [GCF_021462405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021462405.1/)
- [NZ_JAKEDU010000022.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAKEDU010000022.1)
- [WP_234559287.1](https://www.ncbi.nlm.nih.gov/protein/WP_234559287.1)

### D9. TAC125 RNA-seq

*Pseudoalteromonas* TAC125 culture RNA-seq, two studies, relative joined behind AAGA

- [PRJEB105227](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB105227)

## References

1. Liu et al. 2024, Science. “Hydrolytic endonucleolytic ribozyme (HYER) is programmable for sequence-specific DNA cleavage.” Bacterial group II-C introns lacking intron-encoded proteins hydrolytically cleaved RNA, single-stranded DNA, bubbled dsDNA, and plasmids in vitro via a Mg2+-dependent pocket. [Link](https://doi.org/10.1126/science.adh4859)
2. Mastroianni et al. 2008, PLoS ONE. “Group II Intron-Based Gene Targeting Reactions in Eukaryotes.” Ribonucleoproteins carrying linear Ll.LtrB intron RNA attached its 3′ end to the 3′ exon, leaving a DNA strand break, and with protein cleavage made recombinogenic double-strand breaks. [Link](https://doi.org/10.1371/journal.pone.0003121)
3. Ling et al. 2025, bioRxiv. “Structural basis for hydrolytic splicing of a circularly permuted group II intron.” Cryo-EM and biochemistry of a circularly permuted group II intron from *Comamonas testosteroni* showed it back-splices by branching but switches to hydrolytic splicing when branch point or splice sites are mutated. [Link](https://doi.org/10.64898/2025.12.30.696962)
4. Zhang et al. 2026, Nucleic Acids Research. “Metal-ion coordination drives active-site remodeling for backsplicing in circularly permuted group II introns.” Cryo-EM and in vitro splicing of the permuted ribozyme on *Gluconacetobacter diazotrophicus* sequence NC_010124.1 traced branching and back-splicing of RNA under different metal ions, with no protein or DNA target reported. [Link](https://doi.org/10.1093/nar/gkag1053)
5. Wang et al. 2025, Nature Structural & Molecular Biology. “Structural basis of circularly permuted group II intron self-splicing.” Cryo-EM of a natural circularly permuted group II intron (Cte 1) self-splicing in vitro likened contacts at its 3′ splice site to those of group II lariats poised for transposition. [Link](https://doi.org/10.1038/s41594-025-01484-x)
6. Roth et al. 2021, iScience. “Natural circularly permuted group II introns in bacteria produce RNA circles.” Circularly permuted group II ribozymes from five bacterial species back-spliced in vitro into RNA circles and branched products, but no in-cell processing or biological role was demonstrated. [Link](https://doi.org/10.1016/j.isci.2021.103431)
7. Furuya and Komano 1991, Journal of Bacteriology. “Determination of the nick site at oriT of IncI1 plasmid R64: global similarity of oriT structures of IncI1 and IncP plasmids.” Determined the nick site at the transfer origin (oriT) of IncI1 plasmid R64 and found oriT structures broadly similar to those of IncP plasmids. [Link](https://doi.org/10.1128/jb.173.20.6612-6617.1991)
8. Cowell et al. 2026, Microbial Genomics. “Lifestyle-associated variation in type IV secretion systems between phytopathogenic and environmental *Ralstonia*.” Surveying 16 *Ralstonia* T4SS clusters, MOBscan detected no relaxase near clusters e (7/7), m (2/2), and one d member, mostly on accessory plasmids. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13046425/)
9. Ares-Arroyo et al. 2023, Nucleic Acids Research. “Origins of transfer establish networks of functional dependencies for plasmid transfer by conjugation.” Examined plasmid transfer networks and proposed that relaxase-lacking plasmids may be mobilized via an *oriT* using relaxases encoded in trans by conjugative or mobilizable plasmids, or via rolling-circle replication proteins. [Link](https://doi.org/10.1093/nar/gkac1079)
10. Mörl & Schmelzer 1990, Cell. “Integration of group II intron bl1 into a foreign RNA by reversal of the self-splicing reaction in vitro.” The self-splicing *S. cerevisiae* bI1 intron lariat fully reversed splicing in vitro and integrated into a foreign RNA directly downstream of an EBS1-complementary motif. [Link](https://pubmed.ncbi.nlm.nih.gov/2406027/)
11. LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” In *Lactococcus lactis*, Ll.LtrB lariats reverse spliced into many host mRNAs at IBS1/2-like motifs, with both 5′ and 3′ intron-mRNA junctions detected. [Link](https://doi.org/10.1371/journal.pgen.1007792)
12. Trokter and Waksman 2018, Journal of Bacteriology. “Translocation through the Conjugative Type IV Secretion System Requires Unfolding of Its Protein Substrate.” In bacterial conjugation, the relaxase, which travels covalently attached to single-stranded plasmid DNA, had to unfold to pass efficiently through the type IV secretion system. [Link](https://doi.org/10.1128/jb.00615-17)
13. Garcillán‐Barcia et al. 2006, Molecular Microbiology. “Conjugative transfer can be inhibited by blocking relaxase activity within recipient cells with intrabodies.” Several antibody fragments against the relaxase of plasmid R388 inhibited conjugation when expressed in recipient *Escherichia coli*, and one bound a region involved in terminating DNA processing. [Link](https://doi.org/10.1111/j.1365-2958.2006.05523.x)
14. Draper et al. 2005, Proceedings of the National Academy of Sciences. “Site-specific recombinase and integrase activities of a conjugative relaxase in recipient cells.” The relaxase TrwC of bacterial plasmid R388 catalyzed site-specific recombination between two copies of its transfer origin and integrated transferred DNA into a copy resident in the recipient. [Link](https://doi.org/10.1073/pnas.0506081102)
15. Mörl and Schmelzer 1990, Nucleic Acids Research. “Group II intron RNA-catalyzed recombination of RNA in vitro.” In vitro, a yeast mitochondrial group II intron exchanged segments between two RNAs, joining them just after a short sequence complementary to its exon-binding site. [Link](https://doi.org/10.1093/nar/18.22.6545)

## Related conjectures

- [316. A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host](../../03-splicing/316-permuted-thermus-ribozyme/conjecture.md)
- [97. Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria](../../03-splicing/097-dna-breaks-and-rna-editing/conjecture.md)
- [307. Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements](../../06-mobile-dna/307-predicted-reppolymerase-fusion/conjecture.md)
- [303. Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site](../../02-gene-editors/303-is117-target-binding-loops/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A permuted group II ribozyme and its partner protein may nick plasmid DNA to initiate conjugation (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/172

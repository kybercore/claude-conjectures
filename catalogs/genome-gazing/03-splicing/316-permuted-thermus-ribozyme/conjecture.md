---
id: 316
title: "A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Bacteria", "RNA processing", "Mobile elements", "RNA-guided systems", "CRISPR", "Splicing and RNA processing", "Mobile genetic elements", "Ribozymes", "Trans-splicing", "Introns and inteins", "RNA biology", "Microbiology", "group II introns", "reverse splicing", "ribozymes", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "Genomes"]
related: [150, 138, 172, 83]
version: 1
released_at: "2026-12-17T16:22:10Z"
source: "https://conjectures.claude.com/genome-gazing/316"
---

# 316. A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host

## Teaser

Chimeric RNA-seq reads link the ribozyme to host RNAs at hundreds of sites, mostly just after GAGG, a motif complementary to its guide loop.

## Significance if true

Group II introns are self-splicing RNAs (ribozymes) that often encode a helper protein and, by splicing in reverse, can insert themselves into the DNA or RNA of their host cell. Certain *Thermus* bacteria, however, contain a rearranged group II ribozyme that does not encode a protein. If the conjecture is correct, this ribozyme would, rather than inserting whole, cut host RNAs in two and splice parts of itself onto one or both pieces. Some bacterial transcripts would thus gain new ends that their genes do not specify.

## Summary

Group II introns select targets by base pairing through a guide loop [1], and one protein-encoding intron reverse-splices into many *Lactococcus* mRNAs in this way, at sites that move when its guide is changed [2]. Similar targeting has been proposed, but not shown, for circularly permuted group II ribozymes, which have reordered domains and do not encode a protein [3]. Chimeric RNA-seq reads from one *Thermus tengchongensis* study now link both splice sites of such a ribozyme to hundreds of positions in host RNAs. Most of these positions lie two nucleotides downstream of GAGG, a motif complementary to the ribozyme’s guide loop. In 15 libraries, this motif precedes 942 of the 1,065 positions joined to the 3′ splice site, but only 1.3% of all genomic positions. Reads from other bacteria likewise link related ribozymes that have different guide loops to a few host sequences that match those loops. The *Thermus* ribozyme may thus use its guide loop to select host RNAs and trans-splice itself onto them by reverse splicing (Fig. 1a).

![A typical group II intron inserts whole into a host RNA, while the permuted Thermus ribozyme is proposed to pair with GAGG and join one part of itself to each of two host pieces, with chimeric reads at both junctions, above bars showing that 80% and 88% of joined positions follow GAGG against 1.3% of genomic positions and that three related ribozymes favor motifs matching their own loops.](figures/figure.svg)

**Fig. 1.** A circularly permuted *Thermus* group II ribozyme may trans-splice itself onto host RNAs. (a) A typical group II intron selects a host motif with its base-pairing guide loop and inserts whole by reverse splicing. The permuted ribozyme, whose domains are reordered (curved arrow), would pair its loop (shown 3′ to 5′) with GAGG, cut two nucleotides (nt) downstream, and join its parts to two separate host pieces (gray). Chimeric reads span these ribozyme–host junctions at hundreds of host sites but could also reflect template switching by reverse transcriptase. (b) In *T. tengchongensis*, GAGG precedes 1,269 of 1,589 host positions joined to the 5′ splice site and 942 of 1,065 joined to the 3′ splice site, versus 1.3% of all genomic positions (control). (c) Related ribozymes favor motifs complementary to their own loops in *Pseudoalteromonas* (19 of 22 sites) and, at the 3′ splice site only, in a coral bacterium (5 of 7 sites) and *Acinetobacter* (5 of 6 junctions). Chance is each motif’s background frequency.

## Outcome

_None._

## Evidence

### E1. The genome sequence of the *T. tengchongensis* type strain contains a circularly permuted group II ribozyme that does not encode a protein.

The ribozyme spans about 940 nucleotides (nt) of a plasmid, and its domains V–VI, which normally come last, precede a short exon and domains I–IV. Besides being permuted in this way, the ribozyme lacks a gene for the reverse transcriptase that stabilizes the active structure of many group II introns [4]. Related ribozymes that share both features can nonetheless fold [5] and self-splice [3][6] in vitro without protein. Although these relatives were not tested on host RNAs, other group II [7][8][9] and group I ribozymes [10][11][12] are known to act on a separate RNA or DNA. When a typical group II intron reverse-splices into a separate RNA, it cuts that RNA and bridges the two pieces, joining the 5′ piece to domain I and the 3′ piece to domain VI. Because domain IV of the permuted ribozyme does not continue into domain V, complete reverse splicing would not form this bridge and would instead leave the host RNA split in two (Fig. 1a). According to the locus map, the 5′ piece would gain domains I–IV (about 700 nt), and the 3′ piece would gain at least domains V–VI (84 nt).

**Limitations.** The ribozyme is untested in vitro and could still require a host protein encoded elsewhere. Related ribozymes in *Polaromonas* [3] and two other *Thermus* species showed little or no detectable self-splicing in vivo.

- **Data:** Ribozyme locus reference (D2); Thermus RNA-seq study (D1); Ribozyme class flanking sequences
- **Inputs:** *T. tengchongensis* type-strain genome GCF_021462405.1 (ribozyme locus at NZ_JAKEDU010000022.1, positions 11,501–12,520, plus strand), with its AcpG protein WP_234559287.1 and its CRISPR-associated reverse transcriptase WP_234559025.1. Contigs assembled from the RNA-seq reads attributed to strain 15Y. Deposited draft genomes of 15Y and its sister strain 15W. Sequences flanking the permuted ribozymes of 231 lineages.
- **Method:** The domains of the ribozyme and the genes around it were mapped in the type-strain sequence, and the RNA-seq contigs attributed to strain 15Y were joined into a circular plasmid of 9,942 nt. Seventeen 30-nt segments of the ribozyme locus served as queries against the draft genomes. Lineages with enough flanking sequence were examined for AcpG genes.
- **Outputs:** Order and lengths of the ribozyme’s segments, position of the guide loop (GGAACCTC, at nucleotide 328 of domains I–IV), and presence of the AcpG gene in each lineage.

### E2. Chimeric RNA-seq reads from one *T. tengchongensis* study link the ribozyme to hundreds of host RNA sites, most of which match its guide loop.

Eighteen bulk RNA-seq libraries were searched for the two junctions that reverse splicing would form as it splits a host RNA. One joins domain VI of the ribozyme to the 3′ piece, and the other joins domain I to the 5′ piece. Both junctions were found, usually two nucleotides downstream of GAGG, a motif complementary to the ribozyme’s guide loop. In a subset of 15 libraries, GAGG preceded 942 of the 1,065 host sites joined to domain VI, but only 1.3% of all genomic positions (Fig. 1b). The motif also preceded most sites joined to domain I (1,269 of 1,589 sites in all 18 libraries). In the three libraries outside the subset, 883 of 1,054 host fragments joined to domain VI started immediately after a match to the guide loop (at least five of the six nucleotides of GAGGUU), versus only 22 of 1,340 control fragments from other chimeric reads (Fig. 2). A second species, *T. filiformis*, showed the same preference in one run from another study (88 of 93 sites joined to domain VI). A complete reaction would form both junctions at the same site, and in *T. tengchongensis* about a quarter of the GAGG sites with either junction had both (495 of 2,046). This share rose to two-thirds among frequently detected sites (84 of 126), although the remaining third had almost exclusively one junction type. Together, the position and co-occurrence of the junctions fit reverse splicing directed by the guide loop.

![A drawing shows the guide loop paired with host RNA and two kinds of chimeric read, whose sites mostly follow GAGG (942 of 1,065 and 1,269 of 1,589), and bars show that 84% of host fragments joined to ribozyme domain VI start right after a guide-loop match, against 1.6% of control fragments from other chimeric reads.](figures/ev-junctions-chart.svg)

**Fig. 2.** Most *Thermus tengchongensis* RNA sites joined to the ribozyme lie two nucleotides downstream of GAGG, a motif complementary to its guide loop. The top panel shows proposed base pairing and reverse splicing (dashes) and counts host sites joined to ribozyme domain VI (15 RNA-seq libraries) or domain I (all 18). Below, bars show the share of host fragments starting immediately after a match (at least five of the six GAGGUU nucleotides) in the three libraries outside those 15. Matches precede 883 of 1,054 fragments joined to domain VI (84%), versus 22 of 1,340 control fragments from other chimeric reads (1.6%).

**Limitations.** The junctions could have formed after cell lysis, because a group II intron can reverse-splice in vitro [1]. Junctions formed inside cells should favor the predominant *Thermus* species’ RNA, but those in two mixed cultures did not.

- **Data:** Thermus RNA-seq study (D1); Ribozyme locus reference (D2)
- **Inputs:** Eighteen *T. tengchongensis* RNA-seq libraries (PRJNA744652) from cultures grown at 60 °C, nine of them with arsenic. The three-library analysis used SRR15068233, SRR15068220, and SRR15068235, attributed to strain 15Y. One run from sister strain 15W (SRR15068230) and one from *T. filiformis* (SRR5025492). RNA reads from five hot-spring and compost communities, one of them an enrichment culture (SRR30197381; SRR20745295 to SRR20745297; SRR35977014; SRR35977025 and SRR35899472 to SRR35899474; SRR13717004, SRR13717121, SRR13717128, SRR13724283, and SRR13755575), and from a second enrichment culture (SRR30197382). Type-strain genome GCF_021462405.1.
- **Method:** A custom program counted unique chimeric fragments in the three libraries outside the subset of 15, requiring the host part to map uniquely over at least 18 nt (20 nt in the blinded reanalysis, which used separate code). Two analyses of all 18 libraries counted reads rather than unique molecules, one on the type-strain genome and one on the 15Y draft genome. Frequently detected sites had one junction in at least ten libraries, and were counted as having both if the other appeared in at least two. For the communities, chance was estimated from the share of GAGG-containing reads not assigned to the *Thermus* family (Thermaceae). The most conservative count placed all low-coverage sites outside this family. The blinded test, the mixed-community test of a related ribozyme, and two tests of enrichment over controls in the three libraries were specified in advance.
- **Outputs:** Sites and fragments for each junction type, the share after GAGG or GAGGUU, sites with both junctions, junctions per uncut read, and observed and expected sites by family and by *Thermus* species.

### E3. RNA-seq reads from three libraries show that nearly all junctions are exact and lie on the sense strand, which argues against ordinary library artifacts.

Junctions in three *T. tengchongensis* libraries were checked for added nucleotides, which are common in chimeras made during library preparation but are not introduced by splicing. Depending on the library, 99.4–99.7% of junctions between the ribozyme and a host RNA lacked added nucleotides (Fig. 3a). Even when mismatches were counted as errors, 95–97% of these junctions were exact. The junctions were also precisely placed on the ribozyme, lying almost exclusively at the two splice sites that reverse splicing would use. At host sites that match the guide loop, 94–97% of junctions lay on the sense strand, as expected if they derive from transcripts (Fig. 3b). Consistent with this origin, copies of the junctions were not found in 15 DNA sequencing runs that contain the ribozyme, although none of these runs came from the RNA-seq culture. Overall, the junctions have the precision, position, and orientation expected of splicing onto host transcripts.

![Below drawings of an exact junction, a junction with added nucleotides, and sense and antisense reads, bars show that 99.0–99.6% of ribozyme-host junctions in three libraries and 55.4% of host-host control chimeras in one library lack added nucleotides, and that 94–97% of junctions at sites matching the guide loop are sense and 3–6% antisense.](figures/ev-artifacts-chart.svg)

**Fig. 3.** Nearly all ribozyme–host junctions in three *Thermus tengchongensis* RNA-seq libraries are exact and sense-oriented, which argues against ordinary library artifacts but does not exclude template switching by reverse transcriptase. (a) In a blinded reanalysis, 99.0–99.6% of these junctions were exact, meaning free of added nucleotides (N), compared with 55.4% of junctions in one library’s control chimeras, which join two host sequences. This was the lowest control value, and 76–85% of distinct control junctions were exact across the three libraries. (b) At host sites matching the guide loop (the ribozyme’s proposed targeting sequence), 94–97% of junctions lay on the sense strand, as expected for transcripts, and 3–6% on the antisense strand. Pale bar ends mark ranges across libraries.

**Limitations.** Template switching by reverse transcriptase could produce exact, sense-strand junctions without splicing. Domain I was joined to a GAGG site in the ribozyme’s own 5′ flank 0.6–13 times as often as to host RNAs, depending on the flank length required.

- **Data:** Thermus RNA-seq study (D1)
- **Inputs:** Three mostly strand-specific *T. tengchongensis* RNA-seq libraries (SRR15068233, SRR15068220, and SRR15068235, from PRJNA744652) and two further RNA-seq runs (SRR15068236 and SRR15068219). Fifteen DNA runs that contain the ribozyme, and *T. filiformis* DNA runs SRR1501133 and SRR1752118. Compost bioreactor RNA runs (SRR5251624, SRR5251626, SRR5251627, and SRR5251646) and matched DNA runs (SRR5251418, SRR5251524, and SRR5251623).
- **Method:** Junctions and other chimeras from the same libraries were scored for added nucleotides with a custom program, against a threshold of 90% exact junctions specified in advance. The blinded reanalysis used separate code. Strand was inferred from read orientation, and short host pieces tethered between domains VI and I were not counted.
- **Outputs:** Shares of exact and sense-strand junctions in each library, and junction counts in DNA runs.

### E4. RNA-seq reads from three other bacterial families link related ribozymes that have different guide loops to a few host sites that match those loops.

Relatives of the *Thermus* ribozyme were examined because a different guide loop should select a different host motif. In *Pseudoalteromonas* TAC125, the loop is complementary to AAGA rather than GAGG, and the junctions shifted accordingly. Runs pooled from cultures grown at 25–30 °C yielded 22 junction sites, none of which followed GAGG. Instead, 19 of them followed AAGA, a motif expected at only 0.66% of sites by chance (Fig. 1c). Most sites also followed AAGA in a blinded reanalysis of all growth temperatures, as did all four junctions (each to domain VI) in a second study of this strain. Relatives in two more bacterial families likewise favored the motifs complementary to their loops, although only at domain VI. These motifs were GAGA in a coral bacterium (5 of 7 sites) and GUAG in *Acinetobacter baumannii* S1 (5 of 6 junctions), each expected at no more than 1% of sites by chance (Fig. 1c). A further relative, from a compost bioreactor, favored AAUC, the motif complementary to its own loop, at domain I (9 of 10 sites). The host motif thus changed with the guide loop, which suggests that the loop selects the junction sites.

**Limitations.** These site preferences could reflect template switching or cleavage followed by ligation, rather than reverse splicing. Blinded reanalyses were inconclusive except for one junction type in the coral bacterium; the *Pseudoalteromonas* reanalysis was only tentative.

- **Data:** TAC125 RNA-seq (D3); A. baumannii RNA-seq (D4); T. aquaticus RNA-seq (D5); Coral bacterium RNA-seq (D7)
- **Inputs:** Two RNA-seq studies of *Pseudoalteromonas* TAC125, one with 87 runs at 5–30 °C, of which 54 were at 25–30 °C (PRJEB105227), and one with 20 runs at 21 °C (PRJNA552464). Six runs each from the coral bacterium *Sororendozoicomonas aggregata* SCSIO 12664 (PRJNA1223153) and *A. baumannii* S1 (PRJEB12105). One run from a compost bioreactor enrichment culture (SRR5251646). Six fragmented libraries and three unfragmented Term-seq runs from *T. aquaticus* YT-1 (PRJNA1291081).
- **Method:** Custom programs, with counting rules that differed among relatives, identified junctions and scored the upstream host sequence against each guide loop. Chance levels came from control positions. Blinded reanalyses with separate code covered TAC125, *A. baumannii* and the coral bacterium. The alternative TAC125 control of the blinded reanalysis was exploratory, and the other tests were specified in advance.
- **Outputs:** For each relative and junction type, sites after the motif complementary to its guide loop, compared with sites after GAGG and with control positions.

## Validation

_None._

## Follow-ups

*If a circularly permuted group II ribozyme splices itself onto RNAs of its Thermus host…*

### Q1. Does the ribozyme silence some *Thermus* mRNAs by splicing into their ribosome-binding sites?

A ribozyme that reads the same signal as the ribosome could regulate many genes. The ribozyme’s target motif, GAGG, also occurs in the ribosome-binding Shine–Dalgarno sequence, where splicing would separate this signal from the start codon. Silencing is plausible, as a *Lactococcus lactis* intron depletes its target mRNA [7] and a nuclease in T4-infected *Escherichia coli* cuts the ribosome-binding sites of some phage mRNAs [13]. Because bound ribosomes should hide the motif, an answer could show whether the ribozyme singles out poorly translated mRNAs.

### Q2. Can the ribozyme act repeatedly, rejoining cut host transcripts into chimeric or circular RNAs?

Cutting transcripts may be only the first step toward RNAs that no gene encodes. A complete reaction would leave the ribozyme’s parts on separate pieces, and a similarly divided yeast intron still splices in vitro [14]. These parts could therefore fuse different transcripts, as a *Lactococcus* intron does by another route [2], or circularize the piece between two cuts, much as related bacterial ribozymes generate circles [3]. Either reaction would free the ribozyme, so an answer might reveal a reusable, spliceosome-like enzyme in bacteria.

## Data sources

### D1. Thermus RNA-seq study

RNA-seq libraries of *Thermus tengchongensis* cultures grown at 60 °C, one study

- [PRJNA744652](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA744652)
- [SRR15068233](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068233)
- [SRR15068220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068220)
- [SRR15068235](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068235)
- [SRR15068230](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15068230)

### D2. Ribozyme locus reference

Type-strain genome containing the permuted ribozyme and neighboring AcpG gene

- [GCF_021462405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021462405.1/)
- [NZ_JAKEDU010000022.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JAKEDU010000022.1)
- [WP_234559287.1](https://www.ncbi.nlm.nih.gov/protein/WP_234559287.1)

### D3. TAC125 RNA-seq

*Pseudoalteromonas* TAC125 culture RNA-seq, two studies, relative joined behind AAGA

- [PRJEB105227](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB105227)
- [PRJNA552464](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA552464)

### D4. A. baumannii RNA-seq

*Acinetobacter baumannii* S1 cultures at 37 °C, relative joined behind GUAG

- [PRJEB12105](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB12105)

### D5. T. aquaticus RNA-seq

*Thermus aquaticus* YT-1 libraries at 55 and 65 °C, relative joined behind GAGG

- [PRJNA1291081](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1291081)

### D6. Bioreactor metatranscriptome

Compost bioreactor RNA with a relative joined behind AAUC

- [SRR5251646](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5251646)

### D7. Coral bacterium RNA-seq

*Sororendozoicomonas aggregata* SCSIO 12664 RNA-seq at 25 and 32 °C, relative joined behind GAGA

- [PRJNA1223153](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1223153)

## References

1. Mörl & Schmelzer 1990, Cell 60(4):629–36. “Integration of group II intron bl1 into a foreign RNA by reversal of the self-splicing reaction in vitro.” The self-splicing *S. cerevisiae* bI1 intron lariat fully reversed splicing in vitro and integrated into a foreign RNA directly downstream of an EBS1-complementary motif. [Link](https://pubmed.ncbi.nlm.nih.gov/2406027/)
2. LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” In *Lactococcus lactis*, Ll.LtrB lariats reverse spliced into many host mRNAs at IBS1/2-like motifs, with both 5′ and 3′ intron-mRNA junctions detected. [Link](https://doi.org/10.1371/journal.pgen.1007792)
3. Roth et al. 2021, iScience. “Natural circularly permuted group II introns in bacteria produce RNA circles.” Bacterial circularly permuted group II ribozymes lacking intron-encoded ORFs self-processed in vitro into branched products and small circles; trans targeting of RNAs or DNAs was only speculated. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8637638/)
4. Lambowitz & Zimmerly 2010, Cold Spring Harbor Perspectives in Biology. “Group II Introns: Mobile Ribozymes that Invade DNA.” Group II intron lariats invaded DNA by reverse splicing, with the intron-encoded reverse transcriptase stabilizing the catalytically active RNA structure for forward and reverse splicing. [Link](https://doi.org/10.1101/cshperspect.a003616)
5. Wang et al. 2025, Nature Structural & Molecular Biology. “Structural basis of circularly permuted group II intron self-splicing.” In a structure of a protein-free circularly permuted group II intron, the 3′ splice site makes contacts like those of canonical group II lariats poised for transposition. [Link](https://doi.org/10.1038/s41594-025-01484-x)
6. Zhang et al. 2026, Nucleic Acids Research. “Metal-ion coordination drives active-site remodeling for backsplicing in circularly permuted group II introns.” Structures of a circularly permuted *Gluconacetobacter* ribozyme that self-splices in vitro without protein; reversal was suggested only for its own spliced exon, and other RNAs were not tested. [Link](https://doi.org/10.1093/nar/gkag1053)
7. Qu et al. 2018, eLife. “Group II intron inhibits conjugative relaxase expression in bacteria by mRNA targeting.” Strong *ltrB* relaxase mRNA reduction by the Ll.LtrB intron persisted in LtrA reverse transcriptase and endonuclease mutants, implicating RNA-RNA interaction rather than retrohoming. [Link](https://doi.org/10.7554/elife.34268)
8. Liu et al. 2024, Science. “Hydrolytic endonucleolytic ribozyme (HYER) is programmable for sequence-specific DNA cleavage.” [Link](https://doi.org/10.1126/science.adh4859)
9. Mikheeva & Jarrell 1996, Proceedings of the National Academy of Sciences. “Use of engineered ribozymes to catalyze chimeric gene assembly.” Engineered group II intron ribozymes inserted into selected human t-PA mRNA sites in vitro, then trans-spliced to shuffle exon cassettes, and were expected to be adaptable to any 13-nucleotide target. [Link](https://doi.org/10.1073/pnas.93.15.7486)
10. Jones et al. 1996, Nature Medicine. “Tagging ribozyme reaction sites to follow trans–splicing in mammalian cells.” Tagged ribozyme reaction sites to follow trans-splicing in mammalian cells. [Link](https://doi.org/10.1038/nm0696-643)
11. Roman & Woodson 1998, Proceedings of the National Academy of Sciences. “Integration of the *Tetrahymena* group I intron into bacterial rRNA by reverse splicing in vivo.” The *Tetrahymena* group I intron integrated by reverse self-splicing into *Escherichia coli* 23S rRNA in vivo, precisely at the homologous junction, with partial reaction at 11 additional sites. [Link](https://doi.org/10.1073/pnas.95.5.2134)
12. Thompson & Herrin 1994, Journal of Molecular Biology. “A Chloroplast Group I Intron Undergoes the First Step of Reverse Splicing into Host Cytoplasmic 5·8 S rRNA.” A chloroplast group I intron underwent the first step of reverse splicing into host cytoplasmic 5.8S rRNA. [Link](https://doi.org/10.1006/jmbi.1994.1157)
13. Uzan et al. 1988, Proceedings of the National Academy of Sciences. “A nuclease that cuts specifically in the ribosome binding site of some T4 mRNAs.” A nuclease in *Escherichia coli* infected by phage T4 cut at least two phage mRNAs specifically within the GGAG of their Shine–Dalgarno sequences. [Link](https://doi.org/10.1073/pnas.85.23.8895)
14. Jarrell et al. 1988, Molecular and Cellular Biology. “Group II Intron Domain 5 Facilitates a trans-Splicing Reaction.” A yeast mitochondrial group II intron divided within domain IV yielded two RNAs that trans-spliced in vitro, with no need to re-form that domain. [Link](https://doi.org/10.1128/mcb.8.6.2361)

## Related conjectures

- [150. Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons](../../03-splicing/150-group-i-intron-like-elements-outside-ribosomal/conjecture.md)
- [138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome](../../06-mobile-dna/138-candidate-intron-in-viral-rna/conjecture.md)
- [172. A permuted group II ribozyme and its partner protein may nick plasmid DNA to initiate conjugation](../../02-gene-editors/172-ribozymes-and-plasmid-transfer/conjecture.md)
- [83. A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA](../../03-splicing/083-prophage-ribozyme-may-circularize-rna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/316

---
id: 114
title: "A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA processing", "RNA-guided systems", "Marine", "CRISPR", "Splicing and RNA processing", "Trans-splicing", "Noncoding RNA", "Ciliates", "RNA biology", "Protist genomics", "spliced-leader trans-splicing", "long non-coding RNA", "ciliates", "the ciliate Philaster sp. FWC2 (one culture)", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Genomes"]
related: [88, 150, 213, 46]
version: 3
released_at: "2026-12-17T16:20:02Z"
source: "https://conjectures.claude.com/genome-gazing/114"
---

# 114. A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing

## Teaser

In one culture, about half of the target genes have an upstream sequence complementary to the noncoding RNA, suggesting that base-pairing helps guide the leader.

## Significance if true

In spliced-leader trans-splicing, a short RNA donates its 5′ end, the leader, to the mRNAs of many genes. This process occurs in diverse eukaryotes but has not been established in ciliates. If the conjecture is correct, a long noncoding RNA in the ciliate *Philaster* would donate a leader and recognize some of its targets by base pairing. Cells could thus use a single RNA to pick out unrelated mRNAs and replace their 5′ ends.

## Summary

Spliced-leader RNAs have been proposed to base-pair with their targets in nematode operons [1] and the tunicate *Ciona* [2]. Beyond animals, spliced leaders occur in relatives of ciliates [3][4], but candidates in ciliates themselves remain unverified [5]. RNA-seq reads from one *Philaster* culture now show the 5′ end of a long noncoding RNA (lncRNA) joined as a leader to mRNAs of 42–75 target genes. Consistent with trans-splicing, the leader–target junctions are absent from DNA reads and mostly fall at splice acceptors. The genomic sequence upstream of these acceptors is often complementary to other segments of the lncRNA, termed antisense arms. Such matches (at least 11 nucleotides, two or more of them G or C) precede about half of the targets but only 1.3% of control genes. Both the leader and the matches recur outside the culture, in coral samples containing unidentified ciliates. The lncRNA may thus donate its leader by trans-splicing and use its antisense arms to select some targets by base pairing (Fig. 1a).

![A short RNA donates the usual spliced leader, whereas in Philaster a long noncoding RNA may pair with a target and donate its leader, above bars showing leader junctions in RNA but not DNA reads and arm matches far more often at targets than at controls in both the culture and coral samples.](figures/figure.svg)

**Fig. 1.** The ciliate *Philaster* may trans-splice the 5′ end (leader) of a 3.9-kb long noncoding RNA (lncRNA) onto dozens of target mRNAs. (a) Whereas a short RNA usually donates the leader in nematodes and others, the lncRNA may donate the *Philaster* leader. Segments of the lncRNA (antisense arms) may base-pair with complementary sequences (arm matches, mostly unconfirmed in pre-mRNA) upstream of some target splice acceptors (AG). Dashes mark proposed steps. (b) At 66 acceptors in one culture, leader–target junctions appear in 818 RNA reads but in none of 8,794 DNA reads. (c) In the culture, genomic arm matches precede 40 of 76 target acceptors versus 74 of 5,626 single-copy control genes. Choosing the arms to fit these targets could inflate this enrichment. However, the enrichment recurs in unidentified ciliates from coral samples, where matches precede 9 of 38 targets versus 11 of 929 control genes, which did not receive the leader.

## Outcome

_None._

## Evidence

### E1. In RNA-seq reads from one *Philaster* culture, a leader from a long noncoding RNA is joined to mRNAs of 42–75 target genes, apparently by trans-splicing.

Transcripts from a xenic culture of the sea urchin pathogen *Philaster* sp. FWC2 [6] were screened for 5′ ends encoded far from the rest of the gene. One such end, termed the leader, comprises the first 50–67 nucleotides (nt) of a 3.9-kb long noncoding RNA (lncRNA; Fig. 1a). In a single short-read RNA-seq library, the leader was joined to other sequences in 951 reads (about 300 cDNA fragments once rereads were pooled). These reads identified 75 mostly unrelated target genes with at least two reads each, including about 38 with at least two distinct cDNA fragments (about 42 when reads containing only 8–16 nt of the leader are added). The junctions could have formed by chance during library preparation or by trans-splicing, which is known to join a human noncoding RNA to one mRNA [7]. As expected for splicing, most junctions (888 of the 951 reads) lay at an AG splice acceptor far from the lncRNA locus. The rate of chance joining was estimated from control RNA sequences that, like the leader, end in AG. At this rate, a sequence with the leader’s read depth would be joined to about 3 distinct sites, whereas the leader was joined to 79. Joining thus appears specific to the leader, which weighs against a library artifact.

**Limitations.** Template switching during reverse transcription could mimic splicing [8]. Counts not scaled for read depth challenge the leader’s specificity: 28 of the 140 most deeply sequenced control RNAs also joined 20 or more sites.

- **Data:** Philaster culture RNA (D1); Philaster culture DNA (D2)
- **Inputs:** One short-read RNA-seq run (SRR36149240) and one long-read RNA run (SRR36149241) from *Philaster* sp. FWC2 (PRJNA1345750). A nanopore assembly of DNA from the same culture, in which 345 of the 4,501 contigs are low-GC ciliate contigs (176.0 Mb).
- **Method:** The 5′ ends of assembled transcripts were located by alignment to the DNA contigs. A custom program then collected the 26,110 reads that contained the last 17 nt of the leader and at least 20 nt beyond it, counting each read pair once. A read was classed as unspliced if it continued into the adjacent lncRNA sequence, and as joined if it did not. The control RNA sequences came from the lncRNA and from 286 abundant RNAs in the same library. The predictions of target number and shared function were preset.
- **Outputs:** Joined reads and distinct cDNA fragments for each gene, the acceptor sequence at each junction, and the unspliced fraction of the lncRNA.

### E2. Genomic DNA reads from the same culture lack these junctions, which argues against a DNA rearrangement as their source.

To test whether the leader is already joined to its targets in the genome, DNA reads from the *Philaster* culture [6] were reanalyzed at 66 target splice acceptors. The leader preceded these acceptors in 818 RNA reads but not in any of 8,794 DNA reads (Fig. 1b). Junctions were also sought from the leader’s side, in about 210 DNA reads that extended far enough past the leader to show what follows it. If junctions were as frequent in DNA as in RNA, about 7.6 of these reads would contain one, but none did (*P* = 0.0004). In the genome assembly, the leader is followed instead by a splice donor and the lncRNA’s antisense arms, a combination that occurs only once. These results indicate that a single locus supplies the leader and that the genome does not encode the junctions.

**Limitations.** DNA reads cannot distinguish trans-splicing in the cell from a cDNA synthesis artifact. Trans-splicing should produce a peak of RNA read starts at the lncRNA’s splice donor, but three ciliate-containing coral datasets showed none.

- **Data:** Philaster culture DNA (D2); Philaster culture RNA (D1)
- **Inputs:** Three genomic DNA runs from *Philaster* sp. FWC2: SRR36149238 (nanopore, used for the assembly), SRR36149239 (Illumina), and SRR36149242 (nanopore). RNA-seq run SRR36149240 for comparison.
- **Method:** Reads that spanned the 66 acceptors were searched for the leader. Separately, a custom program collected DNA reads containing the last 17 nt of the leader and set aside those whose preceding sequence came from another site. The remaining reads were classed as unjoined if they continued into the lncRNA locus or a sequencing adapter. The number of joined reads was tested against a binomial expectation from the joined fraction in RNA (3.6%).
- **Outputs:** Counts of joined and unjoined DNA reads at the target acceptors and at the end of the leader. Copies of the lncRNA locus in the assembly.

### E3. Genomic sequences upstream of about half of the targets are complementary to the long noncoding RNA, suggesting that base-pairing helps guide the leader.

In the *Philaster* genome, the sequences upstream of the target splice acceptors were searched for shared motifs. The 15 most enriched 8-nt motifs all proved complementary to a cluster of three lncRNA segments, termed antisense arms. Longer matches to these arms were then counted if they spanned at least 11 nt without a mismatch and included two or more G or C bases. Such matches preceded about half of the target acceptors (40 of 76) but only 1.3% of control genes (Fig. 1c). Because the arms were chosen from these targets, 76 control genes were drawn at random 10,000 times, and the best-matching 205-nt window of the lncRNA was chosen anew for each draw. These windows matched a median of 7 genes and at most 16, compared with 40 for the targets (*P* = 0.0001; Fig. 2a). At targets, the matches ended 37–171 nt before the acceptor and mostly involved one 32-nt stretch, the main arm. The arms could thus guide the leader by base pairing, which occurs in other natural [9] and engineered [10] forms of trans-splicing. Alternatively, an unguided leader could join any potential acceptor that has no splice donor in its own gene. However, among such acceptors with sufficient read depth, 5% of those with a match received the leader, compared with only 0.06% of those without one (Fig. 2b). The leader also remained enriched at matching acceptors in a wider set that omitted the 76 targets. These results weaken the case for unguided splicing but do not exclude it.

![The antisense arms of the long noncoding RNA lie over a match 37–171 nt before a target's splice acceptor, a histogram shows that the best 205-nt lncRNA window matched 3 to 16 genes in 10,000 random sets of 76 control genes against 40 of the 76 targets, and bars show the leader at 5% of tested acceptors with a match against 0.06% without.](figures/ev-arms-chart.svg)

**Fig. 2.** Base-pairing may help guide the leader (5′ end) of a *Philaster* long noncoding RNA (lncRNA) to target splice acceptors. (a) Matches are upstream sequences complementary to the lncRNA (≥11 nucleotides, at least two G or C). The histogram shows how many genes the best-fitting 205-nt lncRNA window matched in each of 10,000 random sets of 76 single-copy control genes, with the window chosen anew for each set. The marker shows the best window for the 76 targets, which holds the antisense arms. (b) Among sufficiently sequenced acceptors whose genes lack a splice donor, 5% of those with a match received the leader, compared with 0.06% of those without one.

**Limitations.** Complementarity alone does not show RNA pairing, because the matches could be promoter elements. Resampling corrects for the choice of window but not of the match rule: without the G or C requirement, random sets matched a median of 47 genes, compared with 56 targets (*P* = 0.02).

- **Data:** Philaster culture DNA (D2); Philaster culture RNA (D1)
- **Inputs:** Sequences upstream of the 76 targets and 5,626 control genes in the *Philaster* sp. FWC2 assembly. Potential acceptors that have no splice donor in their own gene and lie within 100 nt of a start codon, and RNA-seq run SRR36149240.
- **Method:** Enriched motifs were identified without reference to the arms, which lie 95–300 nt past the leader’s splice donor. Custom programs searched the sequence 12–200 nt upstream of each acceptor for matches. The targets and 10,000 random sets of 76 control genes, drawn without replacement, were each scored by the number of genes matched by the best of all 3,721 overlapping 205-nt windows of the lncRNA. *P* is (1 + sets reaching the targets’ score)/10,001, so 0.0001 is its lowest possible value. Read depth at acceptors without a donor included leader reads, and the wider set comprised 854 such acceptors with a match and 47,910 without one. Matches and acceptor strength were evaluated as predictors of leader addition by logistic regression and area under the curve. The choice of arm boundaries was exploratory, whereas the predictions of leader addition were preset.
- **Outputs:** Enriched upstream motifs. The length and position of each match, leader addition at each acceptor, and the number of genes matched in each random set.

### E4. RNA-seq of coral samples that contain unidentified ciliates detects the same leader, often on homologs of the *Philaster* targets.

The leader was sought outside the *Philaster* culture, in five coral (*Acropora*) RNA-seq runs that also contain ciliate transcripts. In three of these runs, each from a different project, the leader was joined to other sequences in 154–441 reads per run (Fig. 3a). To test whether the leader joins the same genes as in the culture, proteins were predicted from the leader-bearing transcripts of all five runs. More than half of these proteins were homologs of a *Philaster* target, compared with less than 1% of random ciliate proteins (Fig. 3b). Upstream matches to the *Philaster* antisense arms also recurred, even though the arms had not been chosen to fit the coral ciliates. A match preceded 9 of 38 genes that received the leader but only 11 of 929 genes that did not (Fig. 1c). With shuffled arms as a control, at most 3 of the 38 genes had a match. Both the leader and its association with arm matches thus appear to extend beyond one culture.

![A Philaster target mRNA and a transcript from coral samples carry the same leader, and two columns show that 54% of proteins predicted from leader-bearing transcripts in coral samples are homologs of a Philaster target, against 0.8% of random ciliate proteins.](figures/ev-homologues-chart.svg)

**Fig. 3.** The *Philaster* leader, the 5′ end of a long noncoding RNA, recurs in coral samples containing unidentified ciliates. (a) The leader joins mRNAs, termed targets, in the *Philaster* culture and often joins their homologs in coral samples. Leader-joined reads contain the leader attached to another sequence. (b) Homologs of *Philaster* targets make up 55 of 101 proteins (54%) predicted from leader-bearing transcripts in five coral RNA-seq runs, compared with 27 of 3,480 random ciliate proteins (0.8%) drawn from three of these runs as a control.

**Limitations.** Contamination or species misassignment remains possible, because the coral ciliates were not identified to species. One wider search did not find the *Philaster* leader in 3 related genera or 16 other ciliates.

- **Data:** Other ciliate RNA runs (D3); Wild lineage contigs (D4); Philaster culture DNA (D2)
- **Inputs:** Five coral RNA-seq runs from four projects (SRR35032363, SRR31837519, SRR27024485, SRR27024478, and DRR515529) and RNA contigs of wild ciliate lineages (PRJNA1047741, PRJNA1202945, PRJNA1307646, and PRJNA544778). The proteins of the *Philaster* targets, and 3,480 random proteins translated with the ciliate genetic code.
- **Method:** A custom program searched each run for leader-bearing contigs, and 101 of their 122 predicted proteins met a minimum length of 120 amino acids. Homology to a *Philaster* target was assigned by best hit (E < 10⁻⁵), both for these proteins and for the random ones. Genes with and without the leader were searched for upstream matches to the *Philaster* arms and to 300 sets of shuffled arms.
- **Outputs:** Joined reads in each run, the best hit of each protein, and arm matches in each upstream region.

## Validation

_None._

## Follow-ups

*If the ciliate Philaster trans-splices a long noncoding RNA’s leader onto dozens of mRNAs…*

### Q1. Does the long noncoding RNA switch on its targets by replacing 5′ ends that block translation?

RNAs that pair with mRNAs often silence them, but this one may activate dozens together. About half the targets have proposed pairing sites that end 37–171 nucleotides before the splice acceptor, so any transcripts carrying these sites have long original 5′ ends where stray start codons could divert ribosomes. Meiotic budding yeast regulates hundreds of genes through poorly translated 5′-extended transcripts [11], and trans-splicing in *Caenorhabditis elegans* enhances translation, likely by shortening 5′ ends [12]. An answer could show that base pairing turns trans-splicing from routine processing into a selective switch.

### Q2. Did the leader begin as the first exon of a gene that broke in two?

How spliced leaders originate is unresolved, and one with few targets may preserve an early stage. Trans-splicing can serve fragmented genes, joining separately transcribed parts [13] in *Giardia* and linking shared exons to many partners [14] at one *Drosophila* locus. Although animal leader RNAs may derive from small nuclear RNAs [15], the long *Philaster* RNA could be a gene fragment whose antisense arms captured new partners by chance. An unbroken version of this gene in close relatives might reveal a second route to spliced leaders.

## Data sources

### D1. Philaster culture RNA

Short-read and long-read RNA sequencing of one *Philaster* sp. FWC2 culture

- [PRJNA1345750](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1345750)
- [SRR36149240](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149240)
- [SRR36149241](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149241)

### D2. Philaster culture DNA

Nanopore and Illumina genomic DNA reads of the same *Philaster* culture

- [SRR36149238](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149238)
- [SRR36149239](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149239)
- [SRR36149242](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36149242)

### D3. Other ciliate RNA runs

RNA runs, including coral samples, holding unnamed ciliates with the leader

- [SRR35032363](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35032363)
- [SRR31837519](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31837519)
- [SRR27024485](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27024485)
- [SRR27024478](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27024478)
- [DRR515529](https://www.ncbi.nlm.nih.gov/sra/?term=DRR515529)

### D4. Wild lineage contigs

Contigs of wild ciliate lineages carrying leader acceptors

- [PRJNA1047741](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1047741)
- [PRJNA1202945](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945)
- [PRJNA1307646](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1307646)
- [PRJNA544778](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA544778)

## References

1. Lasda et al. 2010, Genes & Development. “Polycistronic pre-mRNA processing in vitro: snRNP and pre-mRNA role reversal in trans-splicing.” An in vitro *Caenorhabditis elegans* splicing system defined a UAYYUU-containing U-rich element upstream of SL2 trans-splice sites, proposed to base-pair with the SL2 RNA 5′ splice site. [Link](https://doi.org/10.1101/gad.1940010)
2. Yokomori et al. 2024, NAR Genomics and Bioinformatics. “Characterization of trans-spliced chimeric RNAs: insights into the mechanism of trans-splicing.” Genome-wide analysis of *Ciona* trans-spliced genes found GU/AU-rich outrons and speculated that the SL RNA’s AU/CA-rich 3′ region might hybridize with them, untested experimentally. [Link](https://doi.org/10.1093/nargab/lqae067)
3. Alacid et al. 2022, Open Biology. “A diversified and segregated mRNA spliced-leader system in the parasitic Perkinsozoa.” Spliced leaders in parasitic Perkinsozoa varied in length and sequence, with two segregated types in *Parvilucifera sinerae*; spliced-leader trans-splicing appeared absent in sampled ciliates and apicomplexans. [Link](https://doi.org/10.1098/rsob.220126)
4. Zhang et al. 2007, Proceedings of the National Academy of Sciences. “Spliced leader RNA trans-splicing in dinoflagellates.” Full-length cDNAs from fifteen dinoflagellate species showed nuclear mRNAs universally trans-spliced with a conserved 22-nt spliced leader carrying an Sm binding motif. [Link](https://doi.org/10.1073/pnas.0700258104)
5. Bitar et al. 2013, Frontiers in Genetics. “The spliced leader trans-splicing mechanism in different organisms: molecular details and possible biological roles.” A database survey of 157 spliced leader exons from seven phyla flagged putative leaders in ciliates and other phyla but, undecided on their authenticity, excluded them. [Link](https://doi.org/10.3389/fgene.2013.00199)
6. Lim & Breitbart 2026, Journal of Eukaryotic Microbiology. “Genetic Features of the Scuticociliate Pathogen *Philaster* sp. Isolate FWC2 That Causes Sea Urchin Mass Mortality.” Hybrid Illumina and nanopore sequencing of cultured *Philaster* sp. FWC2 yielded a 41,396 bp mitogenome, ribosomal operon, and a 122–136 Mbp genome-size estimate. The study does not mention splicing or leaders. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12865139/)
7. Jehan et al. 2007, Genome Research. “Novel noncoding RNA from human Y distal heterochromatic block (Yq12) generates testis-specific chimeric CDC2L2.” Found that a testis-specific noncoding RNA from human Yq12 trans-spliced with autosomal *CDC2L2* mRNA, supplying a 67-nt 5′ UTR to a chimeric beta sv13 isoform. [Link](https://doi.org/10.1101/gr.5155706)
8. Houseley & Tollervey 2010, PLoS ONE. “Apparent Non-Canonical Trans-Splicing Is Generated by Reverse Transcriptase In Vitro.” Reverse transcriptase template switching reproducibly generated apparent trans-splicing between purified yeast RNAs in vitro, mostly between short direct repeats and not at canonical splice sites. [Link](https://doi.org/10.1371/journal.pone.0012271)
9. Roy 2017, PeerJ. “Transcriptomic analysis of diplomonad parasites reveals a trans-spliced intron in a helicase gene in *Giardia*.” Transcriptome searches of *Giardia lamblia* found a fifth trans-spliced intron, in p68 helicase, whose separately transcribed halves base-pair through intronic sequence; *Spironucleus salmonicida* had none. [Link](https://doi.org/10.7717/peerj.2861)
10. Puttaraju et al. 1999, Nature Biotechnology. “Spliceosome-mediated RNA trans-splicing as a tool for gene therapy.” Engineered RNA molecules were developed that carried out spliceosome-mediated trans-splicing reactions with a target pre-mRNA, proposed as a gene therapy tool. [Link](https://doi.org/10.1038/6986)
11. Cheng et al. 2018, Cell. “Pervasive, Coordinated Protein-Level Changes Driven by Transcript Isoform Switching during Meiosis.” During budding yeast meiosis, at least 380 genes were regulated by switching between production of a translatable transcript and a 5′-extended isoform that was not efficiently translated. [Link](https://doi.org/10.1016/j.cell.2018.01.035)
12. Yang et al. 2017, Genome Research. “Trans-splicing enhances translational efficiency in C. elegans.” In *Caenorhabditis elegans*, SL1 trans-splicing raised translational efficiency, likely by shortening native 5′ untranslated regions, thereby reducing upstream start codons and weakening secondary structures. [Link](https://doi.org/10.1101/gr.202150.115)
13. Iyer et al. 2021, PLoS Neglected Tropical Diseases. “The role of nuclear organization in trans-splicing based expression of heat shock protein 90 in Giardia lamblia.” In *Giardia lamblia*, two parts of the *Hsp90* gene, 777 kb apart, produced independent pre-mRNAs that were joined by trans-splicing. [Link](https://doi.org/10.1371/journal.pntd.0009810)
14. Beginyazova et al. 2025, International Journal of Molecular Sciences. “Promoter Specificity and Transcription Levels Modulate Trans-Splicing Efficiency at the mod(mdg4) Locus in Drosophila.” At the *mod(mdg4)* locus of *Drosophila*, trans-splicing generated over 30 mRNA isoforms by joining shared exons to alternative 3′ exons transcribed from independent promoters. [Link](https://doi.org/10.3390/ijms262311609)
15. Douris et al. 2009, Molecular Biology and Evolution. “Evidence for Multiple Independent Origins of trans-Splicing in Metazoa.” A survey of more than 70 animal species suggested that spliced-leader trans-splicing evolved repeatedly and discussed evidence that leader RNAs can readily evolve from small nuclear RNAs. [Link](https://doi.org/10.1093/molbev/msp286)

## Related conjectures

- [88. A caddisfly may trans-splice noncoding RNAs onto mRNAs from many Z-linked genes, almost exclusively in males](../../03-splicing/088-caddisfly-trans-splicing/conjecture.md)
- [150. Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons](../../03-splicing/150-group-i-intron-like-elements-outside-ribosomal/conjecture.md)
- [213. Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs](../../03-splicing/213-viral-ribozymes-and-host-rna/conjecture.md)
- [46. Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts](../../03-splicing/046-signal-peptides-from-shared-leaders/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/114

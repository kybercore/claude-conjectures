---
id: 284
title: "Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Archaea", "Code and translation", "RNA-guided systems", "Immunity and defense", "RNA processing", "CRISPR", "Genetic code and translation", "Splicing and RNA processing", "TnpB and Fanzor", "Guide RNAs", "tRNA", "Noncoding RNA", "RNA biology", "Archaeal genomics", "TnpB", "antisense RNA", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "RNA reads", "Structures"]
related: [201, 58, 165, 288]
version: 1
released_at: "2026-12-17T16:21:53Z"
source: "https://conjectures.claude.com/genome-gazing/284"
---

# 284. Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs

## Teaser

These proteins lack TnpB’s DNA-recognition lobe and may act as toxins, held in check by an antisense RNA that blocks their guide RNA.

## Significance if true

TnpB, the transposon-encoded ancestor of the CRISPR nuclease Cas12, uses a guide RNA to cut DNA. If the conjecture is correct, some of its relatives in hot-spring archaea would instead be toxins that cut the host’s tRNAs, and their antidote would be an antisense RNA that blocks the guide. Because guide and antidote would come from opposite strands of the same DNA, they would stay complementary as the guide evolved. A toxin could thus switch targets without losing its antidote.

## Summary

TnpB cuts DNA with a RuvC nuclease domain [1] and uses a separate lobe to recognize a DNA motif beside the target [2]. Related proteins can have other roles: some appear to have been recruited as toxins [3], and the CRISPR nuclease Cas12a3 cuts tRNAs, although its guide does not pair with them [4]. Genome sequences and structure models now indicate that four groups of hot-spring archaea encode compact TnpB relatives that retain RuvC but lack the DNA-recognition lobe. Most of the relatives’ predicted guides (26 of 38) are complementary to an RNA encoded nearby, usually a tRNA. In three of the groups, the DNA strand opposite the guide commonly carries a promoter motif, and existing RNA-seq data from two *Pyrobaculum* species show antisense RNA from this strand. The compact TnpB relatives may thus cleave host tRNAs that pair with the guide, unless the antisense RNA blocks this pairing (Fig. 1a).

![Two-lobed TnpB cuts DNA, whereas its lobe-less archaeal relative is proposed to cut a tRNA paired with its guide unless antisense RNA covers the guide, and bars show that most predicted guides match a nearby RNA, usually a tRNA, though few pass a stricter search, and that promoter motifs commonly lie opposite the guide in three of four archaeal groups.](figures/figure.svg)

**Fig. 1.** Compact hot-spring archaeal relatives of the RNA-guided nuclease TnpB may cleave host tRNAs. (a) Typical TnpB cuts DNA with its RuvC nuclease domain. The relatives lack TnpB’s DNA-recognition lobe and may instead cut tRNA unless antisense RNA from the opposite strand blocks their guide (yellow). Solid outlines mark observed features, and dashed outlines mark proposed or missing ones. Cleavage of tRNA has not been detected, and its position is illustrative. (b) Of 38 predicted guides, 26 are complementary to an RNA encoded nearby, and 13 of their 16 distinct targets are tRNAs. In a stricter, genome-wide search, 6 of 28 guides match a tRNA better than shuffled control sequences do. (c) Promoter motifs lie on the strand opposite the guide at 18 of 25 loci from three archaeal groups (*Vulcanisaeta*, Thermofilales, and the *Pyrobaculum* family), compared with 2 of 25 for the same scan of the guide strand (control). In the fourth group, Caldarchaeales, 1 of 12 loci has an opposite-strand motif. Loci are not independent.

## Outcome

_None._

## Evidence

### E1. Protein sequences and structure models indicate that hot-spring archaea encode TnpB relatives with a RuvC nuclease domain but without the DNA-recognition lobe.

The relatives were compared with ISDra2 TnpB, a bacterial enzyme whose solved structure consists of an N-terminal lobe and a RuvC half. Structure models of two relatives resembled the RuvC half, with TM-scores of 0.71 for a protein from the order Caldarchaeales and 0.62 for PAE3203 of *Pyrobaculum aerophilum* (Fig. 2a, b). Their three acidic catalytic residues also had nearly the same three-dimensional spacing as in ISDra2 TnpB, which suggests an intact active site. By contrast, the 182-residue lobe with which TnpB recognizes a DNA motif beside the target [2] is missing from the relatives (Fig. 2b). The Caldarchaeales genes do not have room for the lobe, because the 14 reading frames examined hold only 27–63 residues (99 at one locus) before the first catalytic residue. Without the lobe, the relatives would lack nearly half of the residues through which TnpB contacts its guide and most of those through which it contacts DNA. A similar loss has been engineered in the DNA nucleases IscB and Cas9: deleting their motif-recognition domain converted both into RNA editors [5], which provides a precedent for RNA targeting.

![(a) A predicted Caldarchaeales structure is superposed on the solved RuvC half of ISDra2 TnpB, showing a similar fold. (b) Protein maps show the 182-residue DNA-recognition lobe of ISDra2 TnpB missing from archaeal relatives, with only a short segment, drawn at 63 residues (99 at one locus), before the first catalytic residue in Caldarchaeales, and bars show that two predicted structures resemble its RuvC half, with TM-scores of 0.71 and 0.62.](figures/ev-proteins-chart.svg)

**Fig. 2.** Sequences and structure models indicate that archaeal TnpB relatives retain the RuvC nuclease domain but lack the DNA-recognition lobe. (a) As one example, a Caldarchaeales ESMFold2 model (orange, mean pLDDT 90) is superposed on ISDra2 RuvC (gray, PDB 8H1J chain A, residues 183–378). With 165 residues aligned, the TM-score is 0.55 by the model’s 242 residues and 0.71 by the reference’s 180. Unaligned parts are pale, and dots mark catalytic sites. (b) Left, the relatives’ domains are compared with those of bacterial ISDra2 TnpB. Circles mark catalytic residues, and dashed outlines mark predicted or missing domains. The Caldarchaeales N-terminal segment, drawn at 63 residues, precedes the first catalytic residue. RuvC, catalytic positions, and *Pyrobaculum aerophilum* PAE3203 are not to scale. Right, TM-scores, which measure fold similarity between each model and the solved ISDra2 RuvC structure, are 0.71 for one Caldarchaeales protein and 0.62 for PAE3203.

**Limitations.** The relatives could still target DNA, because cutting does not always require the motif the missing lobe recognizes [1][6]. Modeling supported guide binding for the ISDra2 TnpB control but not for the one relative tested.

- **Data:** NCBI RefSeq genome; Protein Data Bank; AlphaFold DB
- **Inputs:** PAE3203 of *P. aerophilum* IM2 (NC_003364.1), the TnpB relatives of Caldarchaeales, two structures of ISDra2 TnpB (PDB 8H1J and 8EXA), and AlphaFold DB v6 models.
- **Method:** Structures were predicted from single sequences with ESMFold2 and superposed on the RuvC half of ISDra2 TnpB with TM-align. Complexes with RNA were modeled from up to three random seeds and given an ipSAE interface score, with 0.6 chosen as the threshold and ISDra2 TnpB as the positive control. The test of the catalytic residues was specified in advance.
- **Outputs:** The superposition, TM-score and pLDDT of each model, the positions of its catalytic residues, and an interface score for each predicted complex.

### E2. Genome sequences show that most predicted guides of these relatives are complementary to an RNA encoded nearby, usually a tRNA.

Guides were predicted at the 3′ end of the nuclease gene, where the known TnpB guide [1] and other *tnpB*-associated RNAs [7] are encoded. A search of 854 archaeal genomes for the conserved sequences flanking the variable region found 38 guides (35 distinct sequences) in four groups (Caldarchaeales, Thermofilales, *Vulcanisaeta*, and the *Pyrobaculum* family). In 26 guides, the variable region, which is the likely targeting sequence, matched a nearby RNA gene and was always complementary to the transcript (Fig. 1b). The search did not require a nuclease gene, but at the one locus examined per guide, 32 guides adjoined an uninterrupted nuclease reading frame. Among the 26 guides with matches, three adjoined a truncated or frameshifted gene, two (*Calditenuis*, 5S rRNA) had no nuclease gene, and one lay at a contig edge. Most of these matches (21 of 26) were stronger than expected by chance (*P* ≤ 0.005 against shuffled sequences). Together, the 26 matches represented 16 independent targets (13 tRNAs, two 5S rRNAs, and one CRISPR repeat). If the variable region were a functionless copy of the target gene, it would be free to diverge. Instead, two pairs of orthologous guides differed at only 4 of 41 positions that base-pair with the target, whereas their nuclease genes differed at 40–63% of fourfold-degenerate sites. In a separate comparison, eight guide bases had changed while the opposite target base had not, yet all eight could still pair through a G·U wobble. Although the *Pyrobaculum* variable region was no more conserved than the rest of its guide and can be rearranged or replaced between close strains, both comparisons argue against a functionless copy.

**Limitations.** The guides could target tRNA genes rather than transcripts, directing a mobile element to insert nearby [8]. A stricter, genome-wide search supported tRNA matches for only 6 of 28 guides, although this exceeded control levels.

- **Data:** GTDB r232 genomes; NCBI genome assemblies; SRA metagenomic runs
- **Inputs:** 854 GTDB r232 genomes of Caldarchaeales, Thermofilales and Thermoproteales, containing 38 predicted guides, each distinct sequence counted once per genus (16 Caldarchaeales, 12 *Pyrobaculum* family, 6 *Vulcanisaeta*, 4 Thermofilales). Targets were sought in 33 host genomes, including *P. aerophilum* (NC_003364.1) and *Vulcanisaeta thermophila* (GCF_001748385.1). Metagenomic data comprised contigs from 5,363 public hot-spring and vent runs and, for the fifth group, the six hot-spring metagenomes listed in the next section.
- **Method:** tRNA genes were called with ARAGORN. A custom program paired each variable region with RNA genes within 3.2 kb (11 kb in one species, 21 kb in the *Pyrobaculum* family) and compared the pairing score with those of 300 shuffled sequences. The genome-wide search counted contiguous pairs with any host tRNA and used 1,000 shuffles. The independent search, which was not given the variable regions, scored unbroken helices (Watson-Crick pairs +2, G·U pairs −1) at loci with a nearby tRNA. The genome-wide search and the tests of target strand and insertion distance were specified in advance, whereas the ortholog and allele comparisons were exploratory.
- **Outputs:** The target gene, strand, distance, and shuffle *P* value for each guide, and a list of 16 independent targets.

### E3. Guide–tRNA alignments suggest that five guides each match two separate stretches of a tRNA and that some guides leave one tRNA nucleotide unpaired, a possible cleavage site.

A TnpB guide normally forms one continuous helix with its DNA target [2], although two separate target fragments can jointly trigger SfaTnpB with an engineered guide RNA [9]. Here, each of the five guides was predicted to form two helices with its tRNA, whose stems would have to open. The two paired stretches lie 8–18 nucleotides apart in the mature tRNA. An ordinary DNA target in which they are joined could explain this split match, but none was found in the host genomes searched. The shorter helix was stronger than expected by chance at Caldarchaeales tRNA-Glu and tRNA-Leu (uncorrected *P* = 0.002–0.025) but not at Thermofilales tRNA-Cys. At *Pyrobaculum* tRNA-Gly and *Vulcanisaeta* tRNA-Phe, support for this helix depended on relaxed pairing rules, such as allowing one unpaired target nucleotide. This nucleotide had a similar position at all seven targets examined in these genera, interrupting the pairing 4–7 nucleotides into the guide’s variable region (*P* about 0.008). The pattern recurred in 51 of 55 well-matched guides of a fifth group, from Costa Rica. These related guides, which have only three or four independent origins, also match two tRNA stretches. Some guides may thus hold a tRNA through two helices and present the unpaired nucleotide to RuvC for cleavage.

**Limitations.** Sequence matches need not reflect tRNA binding, because the guides could be tRNA gene copies with internal deletions. Two-helix matches exceeded chance frequency only under relaxed pairing rules, not when unbroken helices were required.

- **Data:** NCBI genome assemblies; tRNA genes; SRA metagenomic runs
- **Inputs:** Guides for eight tRNA targets (Gly, Phe, Leu, Glu, Cys, Gln, Ala, and Tyr), from genomes including NC_003364.1, GCF_001748385.1, GCA_038844785.1, GCA_038831915.1, GCA_964555135.1, and GCA_027017165.1. DNA joining the two stretches was sought in the GTDB r232 host genomes of 17 guides. The stricter test used 28 distinct guides, and the relaxed analysis used 15 nearby RNA genes. The fifth group came from two populations of one uncultured *Vulcanisaeta*-like host in six metagenomes (SRR12999146, SRR11582141, SRR11582155, SRR11582166, ERR16138949, ERR16138962).
- **Method:** Two helices were counted if each had at least seven base pairs and they lay at least eight nucleotides apart. The shorter helix was compared with shuffles of the variable-region nucleotides outside the longer helix. The position of the unpaired nucleotide was compared with that obtained for shuffled variable regions. The relaxed analysis counted helices of six or more pairs at known targets and allowed one unpaired nucleotide, the pre-tRNA leader, and spliced forms. The stricter test, specified in advance, required six contiguous pairs, excluded the leader and used 1,000 shuffles. The tests for eight two-helix guides, for compensatory changes and for DNA joining the two stretches were also specified in advance, but after three pairings had been proposed. The relaxed analysis and the position test of the unpaired nucleotide were exploratory.
- **Outputs:** The paired tRNA stretches, their separation, the shuffle *P* value, and a pairing diagram for each target.

### E4. Promoter motifs in three of four archaeal groups and RNA-seq of two *Pyrobaculum* species point to an antisense RNA that could block the guide.

Both DNA strands were scanned for promoter motifs beside the guide’s variable region. In *Vulcanisaeta*, Thermofilales, and the *Pyrobaculum* family, most of the 25 loci had a motif pointing toward this region from the strand opposite the guide, whereas only two had one on the guide strand (Figs. 1c, 3a). Public stranded RNA-seq data showed that the opposite strand is indeed transcribed in *P. aerophilum*. Antisense coverage began at the motif, reached about half the guide-strand level over the variable region (about 200 fragments compared with about 400; Fig. 3b), and then declined gradually within the nuclease gene. Reanalyzed small RNA-seq data [10] also contained short antisense RNAs from the variable region. In *P. aerophilum*, where distinct sequences rather than molecules were counted, antisense sequences outnumbered guide-strand sequences by 53 to 6 (Fig. 3b). Most of the antisense sequences (42 of 53) ended within one nucleotide of the region’s first base instead of continuing into the gene. In *P. oguniense*, the ends were less uniform, but antisense reads likewise outnumbered guide-strand reads (183 to 64). The short antisense RNA may act as an antidote, occupying the variable region so that the guide cannot pair with its target (Fig. 1a).

![Under small drawings of the motif and the RNA, bars show opposite-strand promoter motifs recurring in three of four archaeal groups, unlike the guide-strand control, and antisense RNA in two Pyrobaculum species.](figures/ev-transcripts-chart.svg)

**Fig. 3.** Antisense RNA could block the predicted guide RNA of compact TnpB relatives. (a) From top, 6/6, 7/9, 5/10, and 1/12 loci carry opposite-strand promoter motifs facing the guide’s variable (target-pairing) region. The control, which scans the first three groups’ guide strand, finds motifs at 2/25 loci. (b) Antisense and guide-strand counts from this region are, respectively, 53 and 6 distinct sequences (*Pyrobaculum aerophilum*) and 183 and 64 reads (*P. oguniense*) in small RNA-seq, and about 200 and 400 fragments in stranded RNA-seq (*P. aerophilum*). Small RNA-seq misses whole guides, inflating the antisense share.

**Limitations.** The antisense RNA could simply limit transposon expression [11] rather than restrain a toxin. Two limited RNA-seq tests did not detect the expected cleavage of *P. aerophilum* tRNA-Gly, and neither toxicity nor rescue was measured.

- **Data:** SRA small RNA-seq; SRA stranded RNA-seq; Hot-spring metatranscriptomes
- **Inputs:** 37 loci (9 *Pyrobaculum* family, 6 *Vulcanisaeta*, 10 Thermofilales, 12 Caldarchaeales). Small RNA-seq runs (16–70 nucleotides, PRJNA415954) came from *P. aerophilum* IM2 (SRR6223659, SRR6223660; each sequence deposited once) and *P. oguniense* TE7 (SRR6223667, SRR6223668). Ten stranded runs came from *P. aerophilum* (SRR4136269 to SRR4136278, PRJNA263074), and one came from *P. islandicum* (SRR4136279, PRJNA263070), which lacks the locus. Fragmented *P. aerophilum* RNA libraries and six stranded hot-spring metatranscriptomes (strand and level counts: SRR40870574, SRR40870578, SRR40870596, SRR35977014, SRR35977025, SRR35977026) were also used.
- **Method:** A 16-position matrix of the BRE and TATA promoter elements was learned by expectation maximization from positions −60 to −15 of host tRNA genes and used to scan the 75 nucleotides downstream of each variable region. Reads were assigned to a strand (by their linker in *P. oguniense*), with box C/D RNAs and tRNA-Gly as controls. One cleavage test sought a threefold pile-up of tRNA-Gly read ends at one position in the fragmented libraries. The other used the stranded libraries and counted the 5′ ends of fragments that lay within mature tRNA-Gly(GCC) and covered anticodon position 34. It required 300 ends (100 in the control) to compare the share at positions 28–32 with that in other tRNAs and in *P. islandicum*. The tests for discrete guide ends and tRNA cleavage were specified in advance.
- **Outputs:** The best promoter score for each strand and locus, counts of sequences, reads or fragments by strand, 3′ ends at the variable region, and coverage profiles of the *P. aerophilum* locus.

## Validation

_None._

## Follow-ups

*If compact archaeal TnpB relatives cleave host tRNAs unless an antisense RNA blocks their guide…*

### Q1. Does the nuclease gain new targets by capturing pieces of neighboring tRNA genes as guides?

A toxin’s position in the genome might determine what it attacks. Bacterial TnpB takes its guide from its transposon’s insertion site [12], and most predicted guides of its archaeal relatives match a nearby gene, as if derived from that gene. Stray pieces of tRNA genes could supply new guides, and in the archaeon *Caldiarchaeum*, one such piece lay beside a possible transposon, near a complete gene [13]. An answer might show whether one captured piece, transcribed in both directions, creates guide and antidote together.

### Q2. Does a perfect match to the guide protect the antisense antidote from being cut?

RNA-guided nucleases usually cut their best match, but this family may reverse that rule. Encoded opposite the guide, the antidote would match it exactly, whereas several predicted tRNA matches leave one nucleotide unpaired, a possible cut site. An unbroken helix might resist cutting, since the related bacterial nuclease Cas12a can cut loosely paired DNA just beyond its guide [14] but does so more slowly when a longer guide pairs with that DNA [15]. The answer could reveal guides that evolve to fit their targets imperfectly.

## Data sources

### D1. P. aerophilum genome

Complete genome of *Pyrobaculum aerophilum* IM2 carrying PAE3203 and tRNA-Gly(GCC)

- [NC_003364.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_003364.1)
- [GCF_000007225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000007225.1/)

### D2. Host genomes with targets

Genomes of *Vulcanisaeta thermophila*, *Pyrobaculum oguniense*, Caldarchaeales and Thermofilales bearing two-helix guide targets

- [GCF_001748385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001748385.1/)
- [CP003316.1](https://www.ncbi.nlm.nih.gov/nuccore/CP003316.1)
- [GCA_038844785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038844785.1/)
- [GCA_038831915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038831915.1/)
- [GCA_964555135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964555135.1/)
- [GCA_027017165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027017165.1/)

### D3. Pyrobaculum small RNA

Size-selected small RNA sequencing of *P. aerophilum* and *P. oguniense* in exponential and stationary phases

- [SRR6223659](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223659)
- [SRR6223660](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223660)
- [SRR6223667](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223667)
- [SRR6223668](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6223668)
- [PRJNA415954](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA415954)

### D4. Pyrobaculum stranded RNA

Ten stranded RNA sequencing runs of the *P. aerophilum* IM2 transcriptome and one of *P. islandicum*

- [SRR4136269](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136269)
- [SRR4136270](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136270)
- [SRR4136271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136271)
- [SRR4136272](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136272)
- [SRR4136273](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136273)
- [SRR4136274](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136274)
- [SRR4136275](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136275)
- [SRR4136276](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136276)
- [SRR4136277](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136277)
- [SRR4136278](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136278)
- [PRJNA263074](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA263074)
- [SRR4136279](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136279)
- [PRJNA263070](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA263070)

### D5. ISDra2 TnpB structures

Cryo-EM structures of ISDra2 TnpB with guide RNA and target DNA

- [8H1J](https://www.rcsb.org/structure/8H1J)
- [8EXA](https://www.rcsb.org/structure/8EXA)

## References

1. Karvelis et al. 2021, Nature. “Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease.” *Deinococcus radiodurans* ISDra2 TnpB used transposon-derived reRNA to cleave DNA beside a TTGAT motif, edited human cells, and was presented as a functional Cas12 progenitor. [Link](https://doi.org/10.1038/s41586-021-04058-1)
2. Nakagawa et al. 2023, Nature. “Cryo-EM structure of the transposon-associated TnpB enzyme.” The cryo-EM structure of *Deinococcus radiodurans* ISDra2 TnpB with ωRNA and target DNA showed the TAM duplex bound by sequence-specific REC and WED domain contacts, confirmed by mutagenesis. [Link](https://doi.org/10.1038/s41586-023-05933-9)
3. Altae-Tran et al. 2023, Proceedings of the National Academy of Sciences. “Diversity, evolution, and classification of the RNA-guided nucleases TnpB and Cas12.” A census and phylogeny of TnpB found rearranged catalytic sites and repeated exaptation, with some recruited TnpBs apparently retaining nuclease activity, for example as toxins. [Link](https://doi.org/10.1073/pnas.2308224120)
4. Dmytrenko et al. 2026, Nature. “RNA-triggered Cas12a3 cleaves tRNA tails to execute bacterial immunity.” Recognition of a complementary target RNA by its CRISPR RNA triggered Cas12a3 to cleave the conserved CCA tail of diverse tRNAs, driving growth arrest and anti-phage defense. [Link](https://doi.org/10.1038/s41586-025-09852-9)
5. Xu et al. 2026, Nucleic Acids Research. “Structure basis for single-strand nucleic acid targeting by IscB and variants.” Cryo-EM structures of *IscB*, the Cas9 ancestor, and its motif-domain-deleted RNA-targeting variant revealed seed-duplex checkpoint gating; structure-guided mutations sped single-strand RNA binding up to 40-fold. [Link](https://doi.org/10.1093/nar/gkag607)
6. Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” TIGR-Tas systems use tandem-spacer guide RNAs with box C/D-like motifs; the archaeal RuvC nuclease TasR cut DNA without a PAM and had no activity on RNA. [Link](https://doi.org/10.1126/science.adv9789)
7. Gomes-Filho et al. 2015, RNA Biology. “Sense overlapping transcripts in IS1341-type transposase genes are functional non-coding RNAs in archaea.” In *Halobacterium salinarum* NRC-1, sense overlapping ncRNAs were found at the 3′ ends of all IS1341-type *tnpB* genes, and overexpressing one improved growth. [Link](https://doi.org/10.1080/15476286.2015.1019998)
8. Saito et al. 2021, Cell. “Dual modes of CRISPR-associated transposon homing.” Type V-K CRISPR-associated transposons mostly lie beside tRNA genes; a short crRNA outside the array (51 of 53 systems) matched the neighboring insertion site in 46. [Link](https://doi.org/10.1016/j.cell.2021.03.006)
9. Xu et al. 2026, Nucleic Acids Research. “Enhanced SfaTnpB enables single-base-specific, one-pot nucleic acid detection for high-sensitivity diagnostics.” Target binding activated *trans*-cleavage of reporter DNA by SfaTnpB, and two sub-threshold 10-nt target fragments jointly triggered it, enabling TAM-independent single-base genotyping rivaling Cas12a. [Link](https://doi.org/10.1093/nar/gkaf1433)
10. Lui et al. 2018, Nucleic Acids Research. “Methylation guide RNA evolution in archaea: structure, function and genomic organization of 110 C/D box sRNA families across six *Pyrobaculum* species.” Small RNA sequencing and comparative genomics organized 526 C/D box sRNAs from six *Pyrobaculum* species into 110 families guiding rRNA and tRNA 2'-O-methylation. [Link](https://doi.org/10.1093/nar/gky284)
11. de Almeida et al. 2019, Genes. “The Primary Antisense Transcriptome of Halobacterium salinarum NRC-1.” Mapping primary antisense transcripts in *Halobacterium salinarum* found 58 asRNAs on transposase genes, ten overlapping 5′ ends, proposed as candidate translation inhibitors. [Link](https://doi.org/10.3390/genes10040280)
12. Mears et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “RNA-guided nucleases enable a gene drive of insertion sequences in plasmids.” TnpB recorded the insertion site of its bacterial transposon in its guide RNA and cleaved plasmids that lacked the insertion. [Link](https://doi.org/10.1101/2025.02.20.638934)
13. Sugahara et al. 2012, PLoS ONE. “Genomic Heterogeneity in a Natural Archaeal Population Suggests a Model of tRNA Gene Disruption.” In one *Caldiarchaeum* genomic clone, a possible transposable element of 1.8 kb lay between a threonine tRNA gene and a 5′ fragment of another version of that gene. [Link](https://doi.org/10.1371/journal.pone.0032504)
14. Cofsky et al. 2020, eLife. “CRISPR-Cas12a exploits R-loop asymmetry to form double-strand breaks.” DNA just beyond the guide-paired stretch was intrinsically unstable, which Cas12a could exploit to expose the second strand for cutting by its single RuvC active site. [Link](https://doi.org/10.7554/elife.55143)
15. Naqvi et al. 2022, Nature Chemical Biology. “CRISPR–Cas12a-mediated DNA clamping triggers target-strand cleavage.” Pairing of four extra guide nucleotides with the unwound target DNA strand slowed cleavage of that strand by Cas12a about 16-fold. [Link](https://doi.org/10.1038/s41589-022-01082-8)

## Related conjectures

- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [58. Some archaea may splice Cas12f tracrRNA to crRNA much as they join tRNA exons](../../02-gene-editors/058-joined-crispr-rnas-in-archaea/conjecture.md)
- [165. Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs](../../01-genetic-codes/165-antisense-partners-of-trna-like-genes/conjecture.md)
- [288. The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor](../../03-splicing/288-a-candidate-guide-rna-in-a-trna-intron/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/284

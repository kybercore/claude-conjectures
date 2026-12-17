---
id: 313
title: "Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Phages", "Protein structure", "Phages and archaeal viruses", "Protein targeting", "Virology", "bacteriophage capsid", "protein sorting signals", "metagenomics", "Large and huge T4-like phages from metagenomes", "Microbes", "Proteins", "Evolution", "Genomes", "Mass spectra"]
related: [311, 46, 65, 68]
version: 1
released_at: "2026-12-17T16:22:08Z"
source: "https://conjectures.claude.com/genome-gazing/313"
---

# 313. Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals

## Teaser

In metagenomes, otherwise unrelated phage proteins share short leaders, the best-defined of which end in the motif cleaved by the head protease of T4.

## Significance if true

A bacteriophage can carry proteins in its head and inject them into the host along with its DNA. In phage T4, a few such proteins are directed into the head by a short N-terminal sequence, called a leader. If the conjecture is correct, some large relatives of T4 would use leaders on a far greater scale, as sorting signals for many unrelated proteins. A virus could thus begin an infection with a broad set of ready-made proteins.

## Summary

Short N-terminal sequences, or leaders, can direct even foreign proteins to the heads of phages T4 [1] and P1 [2]. In T4, the leader is then removed by the head protease, which also cleaves the capsid protein. Similar leaders occur in related phages [3][4] and have been proposed to load varied cargo [5]. Metagenomic contigs from large T4-like phages now reveal multiple types of candidate leader, shared among about 2,000–2,700 otherwise unrelated protein families, depending on the search method (Fig. 1a). The best-defined types end in the cleavage motif of the capsid protein, hydrophobic-x-Glu (x, any residue). At the last position of one such type, Glu occurs 546 times and the chemically similar Asp only twice, whereas the two residues are about equally common just downstream (Fig. 1b). Across several clades of large T4-like phages, short leaders may thus collectively mark thousands of unrelated protein families for loading into the head (Fig. 1a).

![Phage T4 loads a few leader-bearing proteins into its head, whereas some large T4-like phages carry candidate leaders on about 2,000–2,700 unrelated protein families that may be loaded likewise, above bar charts showing that one leader type ends in Glu rather than Asp and that Glu-ending leaders occur with T4-like heads.](figures/figure.svg)

**Fig. 1.** Short N-terminal sequences, or leaders, may collectively direct thousands of protein families into the heads of some large T4-like phages. (a) In T4, the head protease (notched circle) removes leaders after loading (arrow). In large relatives, unrelated families (shapes; about 2,000–2,700 in total across several clades, up to 29 on one contig) share candidate leaders, whose role in loading and whose cleavage by the protease are proposed but untested (dashed). (b) One leader type ends in hydrophobic-x-Glu (x, any residue), the cleavage motif of the T4 capsid protein. Across 604 families, the last position of this leader type contains Glu 546 times and the chemically similar Asp twice, whereas pooled control positions just downstream contain 724 Glu and 741 Asp. Other residues are omitted. (c) Two or more Glu-ending leaders occur on 530 of 10,227 metagenomic contigs with T4-like head genes (5.2%), but on none of 25,871 control contigs encoding either of two other head types.

## Outcome

_None._

## Evidence

### E1. Metagenomic contigs reveal short N-terminal leaders shared by thousands of unrelated protein families across several clades of large T4-like phages.

Candidate leaders, defined as N termini shared by otherwise unrelated proteins, were sought in two ways. A search based on sequence patterns revealed ten leader types (A–J), anchored at the start codon. Across 5,878 contigs chosen for having at least two leaders, types A–I occurred in 2,068 protein families, some of which appear to have exchanged one type for another. Type J, added later, occurred in 25 families on 117 separate contigs. A separate, pattern-free search, with hits selected by eye, found 2,718 families whose leaders were judged to end in Glu, as the T4 leader does. These leaders formed 36 sequence groups, and an automated check confirmed the Glu ending for 21 of the 34 groups that could be tested. Leaders were sometimes abundant, occurring in up to 29 families on one contig, but they were distributed selectively among both phages and genes. Among phages, two or more Glu-ending leaders occurred on 530 of 10,227 contigs with T4-like head genes, but on none of 25,871 contigs encoding either of two other kinds of head (Fig. 1c). A pattern-free count on a separate set of 2,036 phage genomes and long contigs gave the same contrast. In this set, N termini shared by five or more unrelated proteins ended in hydrophobic-x-Glu in 52 of 122 cases in genomes with a T4-like capsid gene, compared with 5 of 77 in genomes with neither that gene nor the T4-like protease gene. Among genes, those for the tail, portal, replication, and several other core functions rarely encoded a leader (4 of 2,291 genes). Because a leader can be sufficient for loading in T4 [1], these findings identify the leader-bearing proteins as candidate head cargo.

**Limitations.** Shared N termini could reflect DNA copying or serve functions other than head loading. Leader-bearing genes were not enriched beside the head protease gene and were rare or absent near head genes in four clades.

- **Data:** Metagenomic phage contigs (D1); Other phage contigs (D2); Control genomes (D3)
- **Inputs:** The pattern-based search covered 14,977 metagenomic contigs (5,878 with two or more leaders) and, for type J, 786 more, with 8,689 contigs from other phage groups and 46 genomes as controls. The pattern-free search covered 39,641 leader-bearing genes, 10,227 contigs with T4-like head genes, 25,871 contigs with S78- or SU10-type heads and 82,174 control contigs. A further search for the leader type used by T4 matched 6,571 proteins on 5,050 contigs, 306 of which had a T4-like gene; 5,140 proteins in 1,446 families passed a filter set afterward.
- **Method:** In the pattern-based search, custom programs matched leader patterns to gene starts, with internal positions as the control for nine types. The matching proteins were clustered into families at 30% identity downstream of the leader. Gene-start DNA was counted as copied if two genes on one contig were 80% identical from nucleotide −20 to +45 but unrelated downstream. The pattern-free search, which did not use any known phage gene, protease or cleavage site, detected 126 groups of shared N termini. Of these, 42 were selected as leaders and classed by their last conserved residue (36 Glu, 3 Ala, and 3 Lys). The automated check located the end of conservation without regard to amino acid identity.
- **Outputs:** The searches gave a leader type and a family for each protein, and leader counts for each contig and each functional class of gene.

### E2. Sequence comparisons indicate that the best-defined leaders end in the cleavage motif of T4-like capsid proteins.

For the three best-defined leader types (C, H, and J), the last residue could be determined independently of the search pattern. All three types ended in hydrophobic-x-Glu, the motif at which the head protease of T4 cleaves both the capsid protein and the leader. Across 604 protein families, the last position of type C was occupied 546 times by Glu and only twice by Asp, which in T4 allows loading but inhibits cleavage [5]. Just downstream, where conservation stopped, these chemically similar residues were about equally common (Figs. 1b, 2). The preference for Glu extended to type H (71 Glu and no Asp) and to all 81 type J proteins. In the pattern-free search, shared N termini likewise tended to end in Glu in sequence groups with a T4-like gene on at least one contig (16 of 28), but seldom did so in the other groups (7 of 81), which include pilins and signal peptides. Moreover, the final Glu of type C had changed less than other Glu residues in the same proteins (nonsynonymous divergence, 0.018 compared with 0.061). At synonymous sites, by contrast, the leader had diverged about as much as the rest of the gene, which argues against a conserved DNA element. Together, these results suggest that the final Glu marks a cleavage site, which would link these leaders to the head.

![Leader types C, H and J align with the hydrophobic-x-Glu motif at which the T4 head protease cuts the capsid protein, and bars show 546, 71 and 81 Glu against 2, 0 and 0 Asp at their last position, but 724 Glu and 741 Asp just downstream in type C.](figures/ev-motif-chart.svg)

**Fig. 2.** Three types of leader (a short N-terminal sequence) end in hydrophobic-x-Glu (x, any residue), the motif at which phage T4’s head protease cleaves the capsid protein. Above, the dashed line marks the leaders’ proposed but untested cleavage. Below, bars compare Glu with the chemically similar Asp, omitting other residues. At the last leader position, Glu accounts for 99.6% of Glu and Asp residues in type C (546 of 548) and 100% in types H (71 of 71) and J (81 of 81). In the control, which pools positions just downstream of type C leaders, Glu accounts for 49.4% (724 of 1,465).

**Limitations.** A cleavage motif alone does not establish cleavage or loading into the head. Three other leader types ended in Glu in under half of their families when the search pattern did not constrain the ending.

- **Data:** Metagenomic phage contigs (D1); Other phage contigs (D2)
- **Inputs:** Leaders of type C (604 families) and type H (83 families) came from the 5,878 contigs of the pattern-based search, and those of type J (81 proteins) from 117 separate contigs. The groups of shared N termini came from the pattern-free search.
- **Method:** A custom program counted the residues at and just downstream of the last leader position and measured conservation as the entropy of each position. In the pattern-free search, a rule that was blind to amino acid identity located the end of conservation. Nonsynonymous and synonymous divergence in leader codons were compared with those in the rest of the same genes.
- **Outputs:** The analysis gave residue counts and entropy for each position, divergence for each class of codon and the last conserved residue of each group of shared N termini.

### E3. Metagenomic sequences from one gut-phage clade suggest that its leader ending may have changed together with its head protease and capsid cleavage site.

One clade of gut phages encoded an altered head protease, with hydrophobic residues in place of Arg55 and Tyr57 of the T4 enzyme (22 sequences). The predicted cleavage site of the capsid protein differed too, as a small residue (Ala or Gly) replaced the Glu of hydrophobic-x-Glu in all 23 capsid propeptides. The two changes occurred together in each of the 19 genomic regions that contained both genes. If the altered protease also cleaves the leaders, as proposed, they should likewise end in a small residue (Fig. 3a). A targeted search for such a leader, ending in Ala, Ser, or Cys, matched 181 protein families. Of these families, 124 were in the 111 of 143 regions that were assigned to the clade by sequence similarity (head genes were visible in 5 regions, all of the clade’s type). In sequences set aside for testing, this leader occurred on 9.2% of genes in the clade but on only 0.04% in Glu-type phages, which retain both Arg55 and a capsid site ending in Glu (Fig. 3b). A smaller enrichment was also seen in 13 whole genomes of the clade (2.9% of genes, compared with 0.20% in Glu-type phages). The leaders of this clade may thus have switched from Glu to a small residue along with its capsid site.

![In a gut-phage clade, hydrophobic residues replace Arg55 and Tyr57 of the T4 head protease and small residues replace Glu at the capsid site and, as proposed, at the leader ending, and columns show a leader ending in Ala, Ser or Cys on 9.2% of the clade’s set-aside genes against 0.04% in Glu-type phages (2.9% against 0.20% in whole genomes).](figures/ev-clade-chart.svg)

**Fig. 3.** In one gut-phage clade, the leader (a short N-terminal sequence) may have changed with the head protease and predicted capsid cleavage site. (a) Hydrophobic residues replace T4 protease Arg55 and Tyr57, and small residues replace Glu before untested cuts (dashed). (b) In set-aside test sequences, 9.2% of clade genes (13/141) encode leaders ending in Ala, Ser, or Cys, compared with 0.04% (2/5,284) in Glu-type phages, which retain Arg55 and a Glu-ending capsid site. In whole genomes, the respective values are 2.9% and 0.20%. The contrast is partly circular because the search required these endings.

**Limitations.** The leader’s enrichment is partly circular because the search pattern required small-residue endings. A pattern-free search of the clade’s 13 genomes found no Ala- or Ser-ending N terminus shared by four or more unrelated proteins.

- **Data:** Metagenomic phage contigs (D1)
- **Inputs:** The gut-phage clade was represented by 13 whole genomes, 22 head proteases, 23 capsid propeptides and 19 genomic regions with both genes. The test of a second clade, whose proteases have Tyr in place of Arg55, used IMG/VR contigs, with Logan contigs set aside for testing.
- **Method:** Proteases were classified by the residues corresponding to Arg55 and Tyr57 of the T4 head (prohead) protease, gp21. Gene starts in the gut-phage clade and in Glu-type phages were scored with the same leader pattern, which ends in Ala, Ser, or Cys, and thresholds for the tests on this clade’s set-aside sequences were specified in advance. For the second clade, an exploratory pattern located the first hydrophobic-x-Asp/Glu in 72 unrelated families beginning M-N-[LIFY]-K.
- **Outputs:** The analysis gave the protease type and capsid propeptide ending for each genomic region, and the percentage of genes with the leader ending in Ala, Ser, or Cys in each group of phages.

### E4. Virion proteomes of two cultured relatives contain some leader-bearing proteins, which is at best weak evidence for loading into the head.

Candidate cargo was sought in published mass spectrometry data on mature virions, which should contain the proteins that are loaded into the head. Because most leader types come from uncultured phages, the virions of two cultured relatives (both Vi01-like phages) were examined instead. In the first phage, four of the five proteins whose N termini best matched a leader were detected in virions. In the second phage, counterparts of these four proteins were identified by sequence, and three of them were detected in virions.

**Limitations.** Detection in virions could reflect contamination rather than loading into the head. Proteins loosely matching the T4 leader were detected hardly more often than controls in five further proteomes (7 of 26, versus 5.3 expected).

- **Data:** Cultured phage virion proteomes (D4)
- **Inputs:** The analysis used the virion proteomes of two cultured Vi01-like phages, with five candidate proteins from the first and counterparts of four of them from the second. The other phages were Atu_ph07 (490 kb) and four more, and the five further proteomes came from three close relatives of T4 and two large phages.
- **Method:** For each phage, the candidates were sought among the proteins that mass spectrometry had identified in virions. The detection threshold for the second phage was specified in advance, whereas the sequence matching of counterparts and the leader criteria for the other phages (a tailored rule for Atu_ph07 and a cutoff for the rest) were exploratory. In the five further proteomes, control proteins were matched for size and a predicted late promoter.
- **Outputs:** Each candidate protein was scored as detected or undetected in the virions of each phage.

## Validation

_None._

## Follow-ups

*If N-terminal leaders direct thousands of protein families into the heads of some large T4-like phages…*

### Q1. Do bacteria mimic these leader sequences to smuggle antiviral enzymes into assembling phage heads?

Relying on short tags to load many proteins could expose a virus to sabotage by its host. A leader-bearing host nuclease might enter new heads, be activated by the head protease, and then destroy the packaged DNA. Loading and activation have parallels: mammalian antiviral APOBEC enzymes can be packaged into HIV-1 particles [6], and a bacterial defense nuclease cuts DNA only after its partner protease activates it [7]. Finding leader mimics could reveal immunity that acts inside virions to protect neighboring bacteria.

### Q2. Do these phages inject anti-CRISPR proteins, letting a single particle overcome an immune bacterium?

The proteins a virus carries could decide an infection before any viral gene is expressed. In CRISPR-immune *Pseudomonas aeruginosa*, phages that make anti-CRISPR proteins after entry can fail unless several cooperate in one cell [8]. Adding glucose to DNA, as T4 does, hinders only some CRISPR systems [9], so leader-bearing cargo might include ready-made anti-CRISPR proteins, much as T4 injects inhibitors of certain restriction enzymes [10] into *Escherichia coli*. An answer could show whether these phages spread among immune bacteria while too rare to find partners.

## Data sources

### D1. Metagenomic phage contigs

Contigs of large and huge T4-like phages assembled from metagenomes, including gut phages

### D2. Other phage contigs

8,689 contigs of other phage groups used as a comparison set

### D3. Control genomes

46 control genomes used as a comparison set

### D4. Cultured phage virion proteomes

Published virion protein lists of phages Sajous1 (PMC10892097) and LIMEstone1 (PMC3296691)

## References

1. Mullaney & Black 1996, Journal of Molecular Biology. “Capsid Targeting Sequence Targets Foreign Proteins into Bacteriophage T4 and Permits Proteolytic Processing.” Showed that a capsid targeting sequence directed foreign proteins into bacteriophage T4 heads and allowed their proteolytic processing there. [Link](https://doi.org/10.1006/jmbi.1996.0470)
2. Gonzales et al. 2022, Viruses. “New Insights into the Structure and Assembly of Bacteriophage P1.” The N-terminal 30 residues of P1 DarB directed a reporter protein to the capsid. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9024508/)
3. Repoila et al. 1994, The EMBO Journal. “Genomic polymorphism in the T‐even bacteriophages.” The study examined genomic polymorphism among the T-even bacteriophages. [Link](https://pubmed.ncbi.nlm.nih.gov/8076614/)
4. Comeau et al. 2007, Virology. “Modular architecture of the T4 phage superfamily: A conserved core genome and a plastic periphery.” Sequenced and compared seven T4-like phages, described a series of novel internal proteins, and reported a T4-like leader, with the protease site, at the start of one gene (ORF081). [Link](https://doi.org/10.1016/j.virol.2006.12.031)
5. Kuhn & Thomas 2022, Viruses. “The Beauty of Bacteriophage T4 Research: Lindsay W. Black and the T4 Head Assembly.” Suggested that the capsid targeting sequence may let T4-like phages incorporate various proteins. [Link](https://doi.org/10.3390/v14040700)
6. Xu et al. 2020, Microorganisms. “The Role of APOBECs in Viral Replication.” Packaging of antiviral APOBEC deaminases into virions was first noted with HIV-1, although packaging was not a prerequisite for viral inhibition. [Link](https://doi.org/10.3390/microorganisms8121899)
7. Tuck et al. 2025, Science. “Recurrent acquisition of nuclease-protease pairs in antiviral immunity.” A nuclease acquired by multiple, otherwise unrelated bacterial antiviral systems was a proenzyme that cleaved DNA only after activation by its partner protease. [Link](https://doi.org/10.1126/science.aea8769)
8. Borges et al. 2018, Cell. “Bacteriophage Cooperation Suppresses CRISPR-Cas3 and Cas9 Immunity.” Against CRISPR immunity in *Pseudomonas aeruginosa*, anti-CRISPR phages failed below a critical population size, succeeding only when multiple genomes contributed a sufficient inhibitor dose to one cell. [Link](https://doi.org/10.1016/j.cell.2018.06.013)
9. Vlot et al. 2017, Nucleic Acids Research. “Bacteriophage DNA glucosylation impairs target DNA binding by type I and II but not by type V CRISPR–Cas effector complexes.” Glucosylation of phage T4 DNA interfered with type I-E and type II-A CRISPR systems, whereas the type V-A nuclease Cas12a still bound and cleaved glucosylated DNA. [Link](https://doi.org/10.1093/nar/gkx1264)
10. Silas et al. 2025, Nature Communications. “Anti-restriction functions of injected phage proteins revealed by peeling back layers of bacterial immunity.” The injected T4 proteins Ip2 and Ip3 inhibited distinct subtypes of type IV restriction endonucleases found in wild *Escherichia coli* strains. [Link](https://doi.org/10.1038/s41467-025-63056-3)

## Related conjectures

- [311. Contractile injection systems of some bacteria may carry an RNA polymerase as cargo](../../07-cellular-complexity/311-an-rna-polymerase-as-candidate-cargo/conjecture.md)
- [46. Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts](../../03-splicing/046-signal-peptides-from-shared-leaders/conjecture.md)
- [65. Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of *Omnitrophales* bacteria](../../07-cellular-complexity/065-motif-in-large-bacterial-proteins/conjecture.md)
- [68. Some freshwater T4-like phages may supply their own 16S ribosomal RNA to host ribosomes](../../06-mobile-dna/068-a-ribosomal-rna-gene-in-phages/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/313

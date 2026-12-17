---
id: 238
title: "Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "RNA-guided systems", "Immunity and defense", "Organelles and symbiosis", "CRISPR", "Guide RNAs", "Ribosomes", "Microbial genomics", "CRISPR biology", "Cas13a", "CRISPR spacers", "Patescibacteria", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [272, 131, 216, 218]
version: 1
released_at: "2026-12-17T16:21:21Z"
source: "https://conjectures.claude.com/genome-gazing/238"
---

# 238. Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA

## Teaser

CRISPR spacers usually differ between loci, but six recur nearly unchanged in one Cas13a family, and all six are antisense to Phycocordibacterales rRNA.

## Significance if true

CRISPR systems give bacteria adaptive immunity by acquiring guide sequences, called spacers, from invaders such as phages and plasmids, so spacers usually differ between systems. If the conjecture is correct, an exception would be a spacer that some diverged systems inherited from their common ancestor. This guide would let their RNA-targeting nuclease, Cas13a, detect another bacterium by its ribosomal RNA (rRNA), the most abundant RNA in that cell. An adaptive immune system could thus also have an innate arm.

## Summary

Phycocordibacterales is an order of Patescibacteria [1], a phylum that includes symbionts attached to other cells [2]. Microbes can carry spacers that match genes of their attached symbionts [2][3]. Spacers that match rRNA have also been reported, but as isolated cases [4][5] or as sequences that a cell acquired from itself [6]. By contrast, a new analysis of published Cas13 sequences [7] identified six rRNA-matching spacers that recur nearly unchanged in otherwise diverged loci of one Cas13a family (Fig. 1a). These spacers pair only partly with the rRNA of the alphaproteobacterial hosts examined, but fully or almost fully with that of some Phycocordibacterales. Of 172,014 bacterial genomes searched, about 67,000 have both 16S and 23S rRNA genes annotated, at least in part. In the whole set, only members of Phycocordibacterales match all six spacers (pooled from different loci) within one mismatch each (Fig. 1b). Moreover, one spacer is confined to a single Cas13a clade, as expected if it arose once (Fig. 1c). At least one of the six may thus be an inherited guide that lets Cas13a detect Phycocordibacterales cells (Fig. 1a).

![Usual CRISPR loci acquire different spacers that guide Cas13a to phage RNA, whereas diverged loci of one Cas13a family share a possibly inherited spacer that may guide it to Phycocordibacterales ribosomal RNA, above bars that show only Phycocordibacterales genomes matching all six recurring spacers and spacer 1 confined to one Cas13a clade.](figures/figure.svg)

**Fig. 1.** An inherited guide may let the RNA-targeting nuclease Cas13a detect Phycocordibacterales bacteria by their ribosomal RNA (rRNA). (a) CRISPR spacers, the guide-encoding sequences beside repeats (diamonds), usually are acquired from phages, guide detection of those phages, and differ between loci, but six, including spacer 1, recur nearly unchanged in diverged loci of one Cas13a family (white and gray genes). Their match to rRNA is observed (solid), whereas inheritance from an ancestral locus and detection are proposed (dashed). (b) Among genomes with annotated 16S and 23S rRNA, 15 of 830 Phycocordibacterales (all from one genus) have rRNA matching all six spacers, pooled across loci, within one mismatch each. No control genome does, either among 3,149 other Patescibacteria (the rest of the same phylum) or among 63,307 from other bacterial phyla. (c) In a collapsed, unrooted Cas13a tree, spacer 1 occurs in 13 of the 14 lineages (loci clustered at 70% protein identity) of one clade but in none of the 571 scored in the rest of the tree (control).

## Outcome

_None._

## Evidence

### E1. DNA sequences show that six spacers recur nearly unchanged in otherwise diverged loci of one Cas13a family and that one of the six is confined to a single clade.

In a reanalysis of published sequences [7], spacers were compared among the 65 loci of one Cas13a family. About 300 spacers did not recur in this set, but six (numbered 1–6) were each shared by two to four loci. The loci that share the six spacers are not closely related, as their Cas13a proteins are only about 32–64% identical (Fig. 2a). Because all six spacers match rRNA, they might have been acquired from it repeatedly rather than inherited. If acquisition were random along the rRNA, at most 2% of new spacers would start at the same nucleotide as a known spacer. However, all 11 rRNA-matching spacers recovered with new flanking sequences from metagenome reads started at known positions, which argues against uniformly random acquisition. For spacer 1, two other observations support inheritance. First, only this spacer kept both its start position and its place in the locus (after a single repeat rather than within an array) in every copy examined. Second, in a Cas13a tree of 677 lineages (585 with enough flanking sequence to be scored), it was confined to one clade (local support 0.999). This clade comprised only the 13 lineages with spacer 1 and one with a three-mismatch variant (Fig. 2b). The simplest explanation is that spacer 1 arose once and was inherited with its locus.

![A bar chart above two loci that share a spacer shows 97% identity for the six recurring spacers, 77% for repeats, 57% for flanks and about 32–64% for Cas13a proteins, against 50% for unrelated DNA, and a collapsed Cas13a tree places all 13 lineages with spacer 1 and one with a variant in one clade, apart from 571 other scored lineages without it.](figures/ev-recurrence-chart.svg)

**Fig. 2.** Six spacers recur nearly unchanged in diverged Cas13a loci, and spacer 1 is confined to one clade. (a) Between loci sharing a spacer (gene order arbitrary), Cas13a proteins are about 32–64% identical. Nucleotide identity is 77% for repeats, 97% for spacers, and 57% for downstream flanks, compared with 50% for unrelated DNA. Spacer identity is high partly because copies were found by similarity. (b) In a collapsed, unrooted Cas13a tree, lineages (loci clustered at 70% protein identity) with enough flanking sequence were scored for spacer 1. Its variant has three mismatches.

**Limitations.** Recurrence does not establish inheritance, because spacers could be acquired repeatedly at favored positions. Inheritance predicted that under one-third of genomes with these spacers would encode the acquisition enzyme Cas1, but 5 of 9 did.

- **Data:** Cas13 loci deposit (D1); Cultured host genomes (D3); JGI metagenome assemblies (D5); public SRA runs and Logan contigs; GTDB release 232 (D2); GenBank and RefSeq genomes
- **Inputs:** The Cas13a family accounts for 65 of 34,060 deposited loci [7] (Zenodo 14600232) and forms three clusters at 30% identity. It apparently overlaps a clade that was described earlier without identified targets [8]. The 11 loci with recurring spacers are from *Antarcticimicrobium luteum* 318-1 (GCF_004358185.1), *Bradyrhizobium nitroreducens* TSA1 (GCF_002776695.1), and nine JGI metagenome contigs. Further spacers came from public metagenome reads (202 runs in two sets) and contigs (677 partly overlapping runs). Further loci were found by protein sequence in GTDB R232, newer genomes, Logan contigs, and new assemblies of public SRA runs. Spacer RNA was sought in 48 RNA-seq runs and in about 20,700 small-RNA or end-preserving runs.
- **Method:** An exploratory search selected this family for the resemblance of spacers 1–3 to rRNA. A custom program then listed the 16-mers that different loci share downstream of repeats. Spacers 3 and 4, which overlap on the rRNA, were counted separately. Identity between loci was calculated from gapped alignments of spacers, the last 30 nucleotides of repeats, 30-nucleotide flanks, and proteins. Further spacers were found through their repeats and aligned first to Phycocordibacterales rRNA. Further loci were clustered into lineages at 70% protein identity and placed on a maximum-likelihood tree. Thresholds for the frequency of Cas1 and for shared start positions in further loci were specified in advance. The single start position of spacer 1 was an exploratory observation, and its three-mismatch variant was seen before the test for a single clade was specified.
- **Outputs:** Loci that carry each recurring spacer, start position and strand of each rRNA match, and identity between loci for spacers, repeats, flanks, and proteins.

### E2. Genome searches show that the six recurring spacers are antisense to Phycocordibacterales rRNA, each with at most one mismatch.

To identify the target, 172,014 bacterial genomes in the Genome Taxonomy Database (GTDB) were searched for Watson–Crick matches to 21–26 nucleotides of each spacer. Five spacers exactly matched the 16S or 23S rRNA of the order Phycocordibacterales (at most four in any one genome), and the remaining spacer had one mismatch (Fig. 3a). Because rRNA is highly conserved, the spacers might have matched related bacteria just as well. However, with one mismatch allowed, each matched a larger share of genomes in this order than in other Patescibacteria, although the shares varied widely. Among genomes with near-complete 16S genes, spacer 1 matched 94% of Phycocordibacterales but only 6% of other Patescibacteria. Pooled from their different loci, the spacers were more specific still, as only members of Phycocordibacterales matched all six within one mismatch each (Fig. 3b). These members came from a single genus, GWA1-54-10 (15 of its 35 genomes with both 16S and 23S rRNA), and newer genomes showed a similar pattern. All 35 newer genomes that matched the six spacers were placed in Phycocordibacterales by their ribosomal proteins (34 nearest this genus by the most frequent best hit), but 34 came from one lake survey. The same order emerged from a wider search, which compared 2,877 spacers of the Cas13a family with rRNA from all phyla. Of the 15 distinct matches that were each specific to one order, 14 were specific to Phycocordibacterales. Its rRNA is therefore the candidate target.

![Two spacer and rRNA duplexes show that five spacers match Phycocordibacterales rRNA exactly and one has one mismatch, beside bars in which 15 of 2,065 Phycocordibacterales genomes match all six, against none of 7,187 other Patescibacteria and none of 162,762 genomes from other phyla.](figures/ev-order-chart.svg)

**Fig. 3.** Six spacers that recur in CRISPR-Cas13a loci are antisense to Phycocordibacterales 16S or 23S rRNA. (a) In their best matches over 21–26 nucleotides, five spacers pair exactly and one has a single mismatch (cross, placed arbitrarily). No genome matches more than four exactly. (b) Of 2,065 Phycocordibacterales genomes, 15 (all in genus GWA1-54-10) match all six spacers, pooled from different loci, within one mismatch each. No genome does so in the two controls: other Patescibacteria (the rest of the same phylum) and other bacterial phyla. Only 39–44% of genomes per group have both rRNA genes at least partly annotated.

**Limitations.** Pooling the spacers may overstate their specificity, because no locus carries all six. Within one mismatch, spacer 1 also matched 32–44% of examined genomes in three other patescibacterial orders and all those in several small orders.

- **Data:** GTDB release 232 (D2); GenBank and RefSeq genomes; RefSeq organelle genomes; public SRA runs and Logan contigs
- **Inputs:** The main search used 172,014 of the 189,801 bacterial species representatives in GTDB R232, including 2,065 Phycocordibacterales and 7,187 other Patescibacteria. It also used 8,316 archaeal and 31,732 organelle genomes. The newer genomes comprised 519,439 from GenBank and RefSeq and a set of 7,832 patescibacterial and other small genomes. The ordinary spacers tested were 296 from the published loci, 407 from further loci, and 66 from Logan contigs. The wider search used the rRNA of 143,701 genomes.
- **Method:** Custom programs searched both strands without gaps, allowing up to two mismatches and ignoring copies within Cas13a loci. Of the two variants of spacer 5, one gave the exact matches and the other was used in the pooled set. The analysis with G·U pairs allowed one unpaired nucleotide and four differences per spacer. Control segments were drawn from equally conserved parts of the rRNA in a second analysis (10,944 of 10,945 Patescibacteria representatives, including 1,692 excluded from the main search), with thresholds specified in advance. The newer genomes were not reduced to species representatives, and those that matched were classified by their ribosomal proteins. Matches in the wider search were counted once per start position. Thresholds for both tests of ordinary spacers were specified in advance, the first after the matches in the published loci had been seen. The inclusion of spacers flanked by one repeat in the first test was exploratory, as was the choice of clade (that with spacers 4–6) for the second. The first test dropped matches that were equaled outside Patescibacteria, and its sixth match came from an array without *cas13a* on its contig.
- **Outputs:** Number and taxonomy of the genomes that match each spacer and the full set, matched nucleotides per genome, and numbers of matching control segments and ordinary spacers.

### E3. Sequence alignments show that the recurring spacers pair only partly with the rRNA of their hosts, the bacteria that carry them.

CRISPR spacers sometimes match genes of their own host [9][10], and the recurring spacers could likewise target host rRNA. However, none of the six came within two mismatches (Watson–Crick pairs) of the rRNA of two cultured hosts, the alphaproteobacteria *Antarcticimicrobium luteum* and *Bradyrhizobium nitroreducens*, which together carry three of these spacers (Fig. 4a). Watson–Crick pairing with the rRNA of hosts in metagenome bins was also partial, and only 2 of 9,088 alphaproteobacterial genomes matched any spacer within one mismatch. Spacer 1 did form 16 consecutive pairs (one of them G·U) with the 16S rRNA of its host, *A. luteum* (Fig. 4b). Although the total number of pairs was at chance level, only 0.5–0.8% of shuffled spacers formed so long a stretch. However, 14 nucleotides of this stretch also pair with the 16S rRNA of most bacteria, so conservation of the site can explain the match to the host. Finally, Phycocordibacterales, whose rRNA the spacers do match, did not appear to carry them. None of the 18 host lineages that could be classified belonged to any order of Patescibacteria, and the Cas13a family was not found in 10,945 genomes from this phylum.

![Bars show that none of six spacers comes within two mismatches of the rRNA of two hosts, against all six for some Phycocordibacterales, beside alignments in which spacer 1 forms 16 consecutive pairs with host rRNA, 14 of them also with the rRNA of most bacteria, but matches Phycocordibacterales rRNA within one mismatch.](figures/ev-host-chart.svg)

**Fig. 4.** Six CRISPR spacers that recur across Cas13a loci pair only partly with the rRNA of their hosts, the bacteria carrying them. (a) None comes within two mismatches of rRNA from the cultured hosts *Antarcticimicrobium luteum* and *Bradyrhizobium nitroreducens*, whereas all six match rRNA from some Phycocordibacterales bacteria, the positive control. (b) Spacer 1 matches Phycocordibacterales rRNA within one mismatch. With *A. luteum* 16S rRNA, its positions 4–19 form 16 consecutive pairs, including one G·U (other pairs omitted). Because 14 of these positions also pair with rRNA of most bacteria, site conservation can explain this partial match.

**Limitations.** Partial pairing does not exclude Cas13a activation by host rRNA, because consecutive pairs cover most of one spacer. Accessibility data for *Escherichia coli* rRNA [11] did not support the expectation that host ribosomes bury matching sites.

- **Data:** Cultured host genomes (D3); GTDB release 232 (D2); Cas13 loci deposit (D1)
- **Inputs:** Host sequences were the annotated 16S, 23S, and 5S rRNA of *A. luteum* 318-1 (GCF_004358185.1) and *B. nitroreducens* TSA1 (GCF_002776695.1), and the rRNA of *Vitreimonas* and Xanthobacteraceae bins. Further rRNA sets came from other *Vitreimonas* genomes, *Phaeobacter porticola* P97 (GCF_001888185.1), operons in the Cas13 deposit [7], and a panel of 2,694 genomes without Phycocordibacterales. The 9,088 alphaproteobacterial genomes were GTDB R232 representatives with near-complete rRNAs.
- **Method:** A custom program aligned spacers to rRNA without gaps, often allowing G·U pairs. Alignments were scored by total pairs, longest stretch of consecutive pairs, Watson-Crick pairs alone, and a combination of these measures. Each spacer was compared with 300–3,000 shuffled versions of itself. Host lineages were classified taxonomically, with segments from Phycocordibacterales as a positive control, and Patescibacteria genomes were searched for the family’s *cas13a* gene. The prediction of buried sites was specified in advance.
- **Outputs:** Total pairs, longest stretch of consecutive pairs, and fraction of shuffled spacers that scored as well, for each spacer and rRNA set.

### E4. Metagenomes that contain the recurring spacers do not show a clear excess of Phycocordibacterales or of its best-matching genus, GWA1-54-10.

Two members of Phycocordibacterales are presumed symbionts of other bacteria, but their partners have not been identified [1]. Finding this order alongside the Cas13a hosts would support such a partnership between them. Metagenome sequencing runs that contain a recurring spacer were therefore compared in three ways with control runs from the same studies. In the largest comparison, 748 spacer-containing runs were not clearly more likely than their controls to contain the matching site of Phycocordibacterales rRNA. The adjusted odds ratio was 1.29, but its 95% interval included 1 (0.92–1.76, with runs grouped by study). The other two comparisons ranked each run among its controls by the abundance of a taxon, so that an excess would raise the mean rank above 0.5. The mean rank of Phycocordibacterales was only 0.39 across 11 runs. For the genus GWA1-54-10, the mean rank was 0.52 across 282 runs with spacer 2, 4, or 6, about the same as for a typical common genus. By contrast, the positive control Xanthobacteraceae, a bacterial family that includes known hosts, reached 0.62. None of these estimates for the order or the genus met its threshold for an association, so these metagenomes do not identify a partner.

**Limitations.** An effective defense could hide an association by making its target less abundant. For one recurring spacer, the odds ratio was only 0.98, showing no excess of the Phycocordibacterales rRNA site over controls.

- **Data:** Public SRA runs and Logan contigs; Sandpiper 2.0.0 taxonomic profiles
- **Inputs:** The odds ratio was based on 748 runs with spacer 1, 2, 3, 4, or 6, from about 320 studies, and on 10,372 control runs. The ranking for the order used 11 runs from 10 sampling sites. The ranking for the genus used 282 runs from 144 sampling sites, with 1,697 control runs.
- **Method:** Spacer-containing runs were identified by exact 31-nucleotide matches across the junction of a repeat and a spacer, without realignment. Odds ratios came from conditional logistic regression, adjusted for sequencing depth and for other Patescibacteria detected, after exclusion of target sequences that can occur in the spacer’s own locus. Taxon abundance, taken from Sandpiper profiles, was ranked among four to eight runs of similar size from the same study. Thresholds were specified in advance, but the exclusion of target sequences was not.
- **Outputs:** Odds ratios overall and for each spacer, and mean abundance ranks for the order, the genus, and control taxa.

## Validation

_None._

## Follow-ups

*If an inherited guide lets some CRISPR-Cas13a systems detect Phycocordibacterales bacteria by their ribosomal RNA…*

### Q1. Does Cas13a arrest its own cell, or cross into Phycocordibacterales and arrest them from within?

CRISPR immunity might reach inside another species, since detection requires either Cas13a or its target to move between cells. Activated *Leptotrichia shahii* Cas13a cuts tRNAs and inhibits translation [12] in *Escherichia coli*, so growth may stop wherever enzyme and target meet. Two *Clostridium* species exchange proteins by fusing [13], and Phycocordibacterales might take in Cas13a if they feed like their distant relative *Vampirococcus lugosii*, which absorbs its prey’s cytoplasm [14]. An answer could show whether a bacterium can arrest a potential parasite and keep growing.

### Q2. Is the ribosomal RNA of some Phycocordibacterales evolving to escape detection by Cas13a?

Ribosomal RNA is the standard record of microbial ancestry, yet conflict between bacteria may also shape its sequence. In vitro, mismatches at particular guide positions can keep Cas13a inactive [15], so exposed Phycocordibacterales lineages might show excess substitutions opposite those positions. The mouse innate receptor TLR13 detects bacterial RNA near the ribosome’s active site [16], yet ribosomal RNA from erythromycin-resistant *Staphylococcus aureus* isolates escapes this receptor [17]. Differences among target sites could reveal whether escape determines which guides become innate.

## Data sources

### D1. Cas13 loci deposit

34,060 loci deposited with Zilberzwige-Tal et al. 2025, including the 65-locus family

- [10.5281/zenodo.14600232](https://doi.org/10.5281/zenodo.14600232)

### D2. GTDB release 232

172,014 bacterial and 8,316 archaeal species representatives searched for the six spacers

### D3. Cultured host genomes

Assemblies of *Antarcticimicrobium luteum* 318-1 and *Bradyrhizobium nitroreducens* TSA1 with rRNA genes

- [GCF_004358185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004358185.1/)
- [GCF_002776695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002776695.1/)

### D4. Nearest rRNA reference

*Phaeobacter porticola* P97 chromosome, one rRNA operon used as Rhodobacteraceae rRNA

- [GCF_001888185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001888185.1/)
- [NZ_CP016364](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP016364)

### D5. JGI metagenome assemblies

Nine metagenome assemblies carrying Cas13a loci that bear the shared spacers

- [3300044840](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044840)
- [3300018062](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018062)
- [3300035698](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300035698)
- [3300032892](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300032892)
- [3300018920](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018920)
- [3300001401](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300001401)
- [3300047388](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047388)
- [3300020579](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300020579)
- [3300044830](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044830)

## References

1. Jonas et al. 2025, mBio. “Two novel Patescibacteria: Phycocordibacter aenigmaticus gen. nov. sp. nov. and Minusculum obligatum gen. nov. sp. nov., both associated with microalgae optimized for carbon dioxide sequestration from flue gas.” Metagenomes from flue-gas-grown *Nannochloropsis* and *Tetradesmus* cultures yielded two reduced-genome Patescibacteria, named within the new order Phycocordibacterales, presumed symbionts of unidentified bacteria. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12239599/)
2. Hu et al. 2026, bioRxiv. “A Saccharimonadia epibiont interacts with the polyphosphate-accumulating bacterium *Candidatus Phosphoribacter* in wastewater treatment plants.” The study linked the Saccharimonadia epibiont *Candidatus* Lutisaccharimonas to *Candidatus* Phosphoribacter using FISH, correlated population dynamics, horizontal gene transfer evidence, and type III-E CRISPR spacers matching epibiont open reading frames. It reported 44 spacer links between seven phyla and Patescibacteria, some to genomes of Phycocordibacterales (there UBA9983_A). In the present analysis, none matched rRNA. [Link](https://doi.org/10.64898/2026.09.16.751625)
3. Esser et al. 2023, Nature Microbiology. “A predicted CRISPR-mediated symbiosis between uncultivated archaea.” CRISPR spacers of *Candidatus* Altiarchaeum hosts matched putative essential genes of their DPANN episymbionts, and some were expressed in situ. [Link](https://doi.org/10.1038/s41564-023-01439-2)
4. Lopatina et al. 2016, Frontiers in Microbiology. “Metagenomic Analysis of Bacterial Communities of Antarctic Surface Snow.” Metagenomic CRISPR analysis of Antarctic snow found that, among 570 unique spacers, one matched exactly a 16S rDNA fragment of *Flavobacterium* sp. 136G, though lacking a putative PAM. [Link](https://doi.org/10.3389/fmicb.2016.00398)
5. Burstein et al. 2016, Nature Communications. “Major bacterial lineages are essentially devoid of CRISPR-Cas viral defence systems.” Among groundwater metagenome genomes, CRISPR-Cas was absent from almost all genomes of four bacterial phyla and two superphyla, most of them in the Candidate Phyla Radiation, and one candidate-phyla array carried a spacer 100% identical to the host 16S rRNA gene. [Link](https://doi.org/10.1038/ncomms10613)
6. González-Delgado et al. 2019, Nucleic Acids Research. “Spacer acquisition from RNA mediated by a natural reverse transcriptase-Cas1 fusion protein associated with a type III-D CRISPR–Cas system in *Vibrio vulnificus*.” A reverse transcriptase-Cas1 fusion from a *Vibrio vulnificus* type III-D system, expressed in *E. coli*, acquired spacers most often from rRNA genes. [Link](https://doi.org/10.1093/nar/gkz746)
7. Zilberzwige-Tal et al. 2025, Cell. “Reprogrammable RNA-targeting CRISPR systems evolved from RNA toxin-antitoxins.” Sequence and structure tracing suggested Cas13 evolved from the AbiF toxin-antitoxin, with the miniature RNA-guided Cas13e as an evolutionary intermediate. [Link](https://doi.org/10.1016/j.cell.2025.01.034)
8. Toro et al. 2019, Frontiers in Microbiology. “Recruitment of Reverse Transcriptase-Cas1 Fusion Proteins by Type VI-A CRISPR-Cas Systems.” Described a mostly alphaproteobacterial Cas13a clade, in which spacers of the arrays associated with reverse transcriptase-Cas1 fusions did not yield significant database matches. [Link](https://doi.org/10.3389/fmicb.2019.02160)
9. Watanabe et al. 2019, Frontiers in Microbiology. “Composition and Diversity of CRISPR-Cas13a Systems in the Genus *Leptotrichia*.” Across 29 *Leptotrichia* genomes, Cas13a spacers in *L. wadei* JMUB3933 matched its own *rpmG* and *dnaK* genes, and only 4.4% of spacers were shared between strains. [Link](https://doi.org/10.3389/fmicb.2019.02838)
10. Stern et al. 2010, Trends in Genetics. “Self-targeting by CRISPR: gene regulation or autoimmunity?” Asked whether CRISPR spacers matching the host’s own genome reflect gene regulation or autoimmunity, and noted a *Lactobacillus acidophilus* spacer matching its own 16S rRNA gene. [Link](https://doi.org/10.1016/j.tig.2010.05.008)
11. Fuchs et al. 1998, Applied and Environmental Microbiology. “Flow Cytometric Analysis of the In Situ Accessibility of *Escherichia coli* 16S rRNA for Fluorescently Labeled Oligonucleotide Probes.” Measured the in situ accessibility of *E. coli* 16S rRNA to fluorescent oligonucleotide probes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC90951/)
12. Jain et al. 2024, Science Advances. “tRNA anticodon cleavage by target-activated CRISPR-Cas13a effector.” Activated *Leptotrichia shahii* Cas13a expressed in *Escherichia coli* cleaved the anticodons of a subset of tRNAs, and this cleavage was accompanied by inhibition of protein synthesis. [Link](https://doi.org/10.1126/sciadv.adl0164)
13. Charubin et al. 2020, mBio. “Interspecies Microbial Fusion and Large-Scale Exchange of Cytoplasmic Proteins and RNA in a Syntrophic Clostridium Coculture.” Two species in a syntrophic *Clostridium* coculture underwent cell fusion and exchanged large amounts of cellular material, including proteins and RNA. [Link](https://doi.org/10.1128/mbio.02030-20)
14. Moreira et al. 2021, Nature Communications. “Reductive evolution and unique predatory mode in the CPR bacterium Vampirococcus lugosii.” *Vampirococcus lugosii*, a member of the Candidate Phyla Radiation (Patescibacteria), lived attached to photosynthetic gammaproteobacteria and fully absorbed their cytoplasmic content. [Link](https://doi.org/10.1038/s41467-021-22762-4)
15. Tambe et al. 2018, Cell Reports. “RNA Binding and HEPN-Nuclease Activation Are Decoupled in CRISPR-Cas13a.” In vitro, Cas13a needed perfect pairing in a central seed to bind its target, and mismatches in a separate region allowed tight binding without nuclease activation. [Link](https://doi.org/10.1016/j.celrep.2018.06.105)
16. Li and Chen 2012, eLife. “Sequence specific detection of bacterial 23S ribosomal RNA by TLR13.” The mouse receptor TLR13 detected bacterial 23S ribosomal RNA through a 13-nucleotide sequence near the active site for peptide bond synthesis. [Link](https://doi.org/10.7554/elife.00102)
17. Oldenburg et al. 2012, Science. “TLR13 Recognizes Bacterial 23 S rRNA Devoid of Erythromycin Resistance–Forming Modification.” Mouse TLR13 recognized a conserved antibiotic-binding sequence in 23S ribosomal RNA, but this RNA from erythromycin-resistant *Staphylococcus aureus* clinical isolates failed to stimulate the receptor. [Link](https://doi.org/10.1126/science.1220363)

## Related conjectures

- [272. Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids](../../02-gene-editors/272-a-candidate-crispr-guide/conjecture.md)
- [131. Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts](../../02-gene-editors/131-animal-dna-in-crispr-arrays/conjecture.md)
- [216. Two lineages of sediment RNA viruses may infect Asgard archaea, previously linked only to DNA viruses](../../06-mobile-dna/216-candidate-rna-viruses-of-lokiarchaeia/conjecture.md)
- [218. Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages](../../02-gene-editors/218-type-iii-crispr-arrays-in-prophages/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/238

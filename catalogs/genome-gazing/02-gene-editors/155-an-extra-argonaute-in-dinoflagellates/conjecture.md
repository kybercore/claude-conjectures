---
id: 155
title: "The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Protists and algae", "RNA-guided systems", "Horizontal transfer", "Gene evolution", "Marine", "CRISPR", "Horizontal gene transfer", "Gene gain and loss", "Nucleases", "Gene transfer", "Algae", "Molecular evolution", "Protist genomics", "Argonaute", "horizontal gene transfer", "dinoflagellates", "Dinoflagellate algae (Polarella, Prorocentrum, Symbiodinium, and kin)", "Plants and algae", "Evolution", "Proteins", "Genes and RNA", "Genomes", "Protein databases", "RNA reads", "Structures"]
related: [223, 279, 283, 261]
version: 1
released_at: "2026-12-17T16:20:31Z"
source: "https://conjectures.claude.com/genome-gazing/155"
---

# 155. The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes

## Teaser

Most phylogenetic tests place the family beside cyanobacterial and other prokaryotic Argonautes, yet 11 of 13 gene models examined contain introns, which argues against bacterial contamination.

## Significance if true

Argonaute proteins bind a short guide strand that directs them to complementary sequences. The eukaryotic type uses RNA guides to carry out RNA interference, whereas the prokaryotic type uses DNA or RNA guides and often cleaves invading DNA. A typical eukaryote has only the eukaryotic type. If the conjecture is correct, some dinoflagellates, including algal symbionts of corals, would have both. A prokaryotic system for targeting nucleic acids could thus operate alongside RNA interference in eukaryotic cells.

## Summary

Although eukaryotic Argonautes are thought to derive from an archaeal ancestor [1][2], one recent phylogeny separated them strictly from their prokaryotic counterparts [3]. In dinoflagellates, earlier studies either found only the eukaryotic type [4] or recorded Argonaute homologs without establishing their origin [2][5][6]. Genomes, transcriptomes, and protein databases now show that some of these homologs belong to a distinct family. Its members occur in many dinoflagellate genera, and most retain the four catalytic residues required for target cleavage. Protein trees place the family beside the Argonautes of cyanobacteria and other prokaryotes, and three of four overlapping datasets reject a position among eukaryotic Argonautes. Unlike bacterial genes, however, 11 of the 13 gene models examined in genomic DNA contain introns, with splice sites like those of nearby dinoflagellate genes (Fig. 1a, c). The nuclear genomes of dinoflagellates may thus encode a native family of prokaryotic-type Argonautes (Fig. 1a).

![A typical eukaryote has a eukaryotic-type Argonaute and a cyanobacterium a prokaryotic-type one, while a dinoflagellate nucleus holds genes for both, above a tree that groups the family with prokaryotic Argonautes and bars showing splice sites like those of nearby genes.](figures/figure.svg)

**Fig. 1.** Dinoflagellate nuclear genomes may encode a family of prokaryotic-type Argonautes alongside the eukaryotic type (gray). (a) Argonaute-coding regions appear above their proteins, which bind guide strands that pair with complementary targets. Solid lines mark observed features, and dashed lines mark proposed ones. Like the *Symbiodinium* gene, most of the family’s gene models examined (11 of 13) contain introns, whereas the cyanobacterial gene has none. (b) Protein trees place the family (one clade in all 20 trees) beside prokaryotic Argonautes. Placement among eukaryotic Argonautes (cross) is rejected in three of four overlapping datasets, but not under three recodings that merge amino acids into classes to reduce tree artifacts. (c) Noncanonical GC-AG splice sites bound 53% of the 479 introns in the family’s gene models and 55% of introns in nearby dinoflagellate genes on the same contigs (control). Genes from a bacterial contaminant would lack introns.

## Outcome

_None._

## Evidence

### E1. Protein trees place a dinoflagellate Argonaute family beside prokaryotic Argonautes, and three of four overlapping datasets reject a eukaryotic placement.

The ancestry of the family was traced in trees of prokaryotic and eukaryotic Argonautes, built from four overlapping sets of sequences. Members of the family formed a single clade in all 20 trees examined, and this clade grouped with prokaryotic proteins (Fig. 1b). In the most densely sampled set, the family’s closest relatives were the main clade of cyanobacterial Argonautes and a mixed clade from Chloroflexota, cyanobacteria and Asgard archaea, although the branching order was unresolved and a position outside both clades was not rejected. When the family was instead forced to join the main group of eukaryotic Argonautes, approximately unbiased (AU) topology tests rejected the resulting tree in three sets but not in the fourth (Fig. 1b). As a control for tree artifacts, the eukaryotic placement was retested in two further sets under a site-heterogeneous model, after removal of the fastest-evolving sites, and was rejected in both (*P* ≤ 0.007). Insertions and deletions (indels) provided evidence independent of the trees. All 12 members examined lacked two insertions that each occur in at least 90% of eukaryotic Argonautes. The family also shared a seven-residue deletion with the bacterial Argonautes that branch beside it, so these three indels support the prokaryotic placement.

**Limitations.** The family could instead be a fast-evolving eukaryotic paralog misplaced by tree-building artifacts. When amino acids were recoded into a few classes to reduce such artifacts, a eukaryotic placement was not rejected (*P* = 0.17–0.40).

- **Data:** UniProt Argonaute entries (D1); GTDB; Published Asgard sequences
- **Inputs:** The four overlapping sets each contained 12–35 family members, and prokaryotic Argonautes came from UniProt and GTDB. One of these sets (182 sequences) followed a published sampling and included 38 Asgard archaeal sequences [2], 12 of which fell among the family’s 23 closest relatives (11 in a clade of their own and one among the cyanobacterial sequences). The site-heterogeneous test used two further sets, one that overlaps the four (161 sequences) and one drawn separately (165 sequences). The three recodings used a set of 307 sequences.
- **Method:** Maximum-likelihood trees were built with IQ-TREE 3.1.4 under the substitution models Q.pfam+F+R7, Q.pfam+F+R6, or LG+C20+F+G4 (the last with stored site frequencies). The monophyly of the family was assessed in 20 unconstrained trees from three of the four sets. AU tests compared the best unconstrained tree with the best constrained tree. The site-heterogeneous test used the 60-class model LG+C60+F+G4 with posterior mean site frequencies, after removal of the fastest 10, 20, or 30% of sites. Recoding merged the amino acids into four or six classes. A custom program identified indels in an untrimmed alignment of 163 sequences, and insertions were also scored in a second alignment.
- **Outputs:** Each set yielded trees with branch support, and each tested placement yielded an AU *P* value. The frequency of each indel was recorded for each Argonaute group.

### E2. Genome sequences and gene models show that several dinoflagellate genera carry this Argonaute family as native nuclear genes.

If the family came from contaminating bacteria, its genes should lack introns and lie among bacterial genes on short scaffolds. Instead, introns interrupted 11 of the 13 gene models examined in genomic DNA. The 13 models represent about ten distinct genes (eight with introns) in four genera, because five *Polarella* models correspond to two genes. In a reanalysis of the *Symbiodinium microadriaticum* genome [7][8], the gene mapped to an assembled chromosome and had 25 annotated introns in its Argonaute-coding region. The Argonaute genes also resembled the dinoflagellate genes around them: noncanonical GC-AG splice sites bounded 53% of the 479 introns in the Argonaute gene models, close to the 55% in other genes on the same contigs (Fig. 1c). Several models run on into neighboring genes, but such sites also bounded 56% of the 290 introns within the Argonaute-coding regions. Likewise, the Argonaute genes lay on the same strand as 65 of their 67 neighbors, in keeping with the unidirectional gene arrays typical of dinoflagellates. Transcripts provided further evidence of a dinoflagellate source. In reanalyzed bulk RNA-seq data from axenic (bacteria-free) *Prorocentrum cordatum* [9], all four gene copies were transcribed in each of the 18 samples. At least one transcript carried the spliced leader, a 22-nucleotide sequence that dinoflagellates add to their mRNAs by trans-splicing. Even the two intronless genes, both from *Prorocentrum*, had an upstream relic of this leader (degenerate in one), which indicates that they are retrocopies of dinoflagellate mRNAs.

**Limitations.** Contamination and chimeric assembly are not excluded, although both are weak explanations. Not every dinoflagellate carries the family: it was lost from *Durusdinium trenchii* and was not found in two genomes of the parasite *Amoebophrya*.

- **Data:** Nucleotide records (D2); Dinoflagellate genome assemblies; Expression tables
- **Inputs:** EMBL/GenBank nucleotide records covered *Polarella*, *Prorocentrum*, *Symbiodinium*, *Effrenium*, and *Zooxanthella*. The *S. microadriaticum* data included record LSRX01000040 (protein OLQ12659.1), mapped gene model Smic3458 [8], HiFi long reads (ERR14231564), and short DNA reads. Other inputs were six further genomes from five genera, another 17 dinoflagellate assemblies from GenBank and RefSeq, and expression tables for 18 *P. cordatum* samples [9].
- **Method:** Gene models were translated and checked against their UniProt entries. The two *Prorocentrum* genes counted as intronless have eight and one annotated introns in their GenBank models, but mRNA contigs supported none of these, and the gene with one annotated intron has an uninterrupted reading frame. In the gene with eight, the genomic record also holds a 17,525-nucleotide insert within the coding sequence that the mRNA lacks. The insert is not bounded by intron-type ends and belongs to a repeat family with several hundred transcribed copies. Whether it is removed from the RNA, or the mRNA comes from cells without it, is unresolved. The nine annotated introns, and those of a second isolate’s copy of one *Polarella* model, are included in the 479 (without them, GC-AG sites bounded 52% of 443 introns). A custom program scored introns, splice-site types, and strand orientation, with other genes on the same contigs as comparators. Because the Argonaute gene of *Symbiodinium*, *Effrenium* and *Breviolum* lies within an intron of another gene, this intron was compared across genera to tell gene loss from assembly gaps. The criteria for contamination were defined after the intron counts were known.
- **Outputs:** Each gene was described by its intron count, its splice-site types, and the orientation of its neighbors. Each genome was scored for the presence of the locus.

### E3. Searches of protein databases and transcriptomes extend the gene family to at least 20 dinoflagellate genera, but not to related protists.

To map the distribution of this Argonaute family, databases of eukaryotic proteins were searched with sequence profiles. In EukProt, the family occurred in 22 of 68 predicted proteomes from dinoflagellates (23 if one shorter match is counted); 48 of the 68 contained any Argonaute. By contrast, the family was not found in any of 101 proteomes from other alveolates, the closest relatives of dinoflagellates, although 77 of these contained eukaryotic-type Argonautes. Among 824 other eukaryotic proteomes, the only match was a 122-residue fragment from a foraminifer (*Sorites*), 90% identical to a dinoflagellate copy and attributed to its algal symbiont. A search of UniProt likewise found members in dinoflagellates but not in other eukaryotes, including plastid-bearing groups such as red algae, diatoms, and haptophytes. Across these and other datasets, the genera in which the family was found belong to at least six dinoflagellate orders. The family comprises two branches that coexist in both *Polarella* and *Prorocentrum*, which suggests that the gene was duplicated before these genera diverged, at least 200 million years ago. Dinoflagellates could have acquired the ancestral gene by a single horizontal transfer, or inherited it from either the cyanobacterial ancestor of plastids or the archaeal ancestor of eukaryotes. Compared with transfer, however, plastid inheritance would require at least four more gene losses to explain the distribution, and archaeal inheritance would require at least eight more. An ancient transfer is thus the most parsimonious of these three possible origins.

**Limitations.** Without an identified donor, the case for horizontal transfer rests on parsimony. In most genera, the family is known only from transcriptome or profile matches, which could be contamination and do not establish nuclear encoding.

- **Data:** UniProt TrEMBL; EukProt v3 (D3); Metagenome cluster representatives
- **Inputs:** The main databases were EukProt v3 and UniProt TrEMBL 2026_01 (eukaryotic proteins above a minimum length). Other data included part of TrEMBL 2026_04, NCBI genome assemblies, and sequences from early-branching lineages (27 public RNA-seq libraries, and SRR25604416 for *Psammosa*). Donors were sought in GTDB, IMG/VR, and 1.94 billion metagenome cluster representatives.
- **Method:** Each protein was scored with profile hidden Markov models of the family, of its prokaryotic sister group, and of eukaryotic Argonautes. A match in TrEMBL or in a first EukProt search had to reach a minimum bit score and to exceed its score with the eukaryotic profile by a margin. In the count across 993 EukProt proteomes, a match had to score at least 100 bits and more than with either other profile, with no margin, and the 22 proteomes each had such a match of at least 400 residues. Candidate donors were judged on sequence identity and coverage, and one donor search was limited to the top hits for two query sequences. The minimum number of losses under each origin was counted on a species tree.
- **Outputs:** The searches yielded bit scores for each protein and a detection call for each genus. The nearest prokaryotic, viral and metagenomic matches were listed with their identity and coverage.

### E4. Protein alignments show that most family members retain both the guide-binding pocket and the catalytic tetrad.

The residues that Argonautes use to bind a guide and cleave a target were compared across the family. The pocket for the guide’s 5′ end retained its glutamine and two lysines in all 15 UniProt entries. Of these entries, all 12 that cover the active site had an intact catalytic tetrad, Asp-Glu-Asp-Asp (DEDD). The same tetrad occurred in 21 of 29 further sequences from EukProt, and most of the rest were truncated or disrupted. Across a tree of 36 gene copies, the tetrad underwent only two substitutions, compared with about 48 expected from the rate at other buried acidic positions. However, only 13–14 were expected from the rate at positions that prokaryotic homologs conserve as strongly as the tetrad (*P* = 0.04–0.08), and with stricter matching, 8–9 were expected and the deficit was not significant (*P* = 0.21–0.42). The tetrad is thus conserved about as strongly as the protein’s most conserved positions, which suggests that selection has preserved the active site. Indirect evidence of what this site might cleave comes from eight close prokaryotic homologs with previously demonstrated nuclease activity. Seven use DNA guides to cleave DNA [10][11][12][13][14], and at least two of them also cleave RNA [10][12]. The eighth, cyanobacterial LsAgo, reportedly uses a DNA guide to target RNA [15]. Both DNA and RNA are therefore possible targets of the dinoflagellate proteins.

**Limitations.** Conserved residues alone do not show that the proteins actually load guides or cleave targets. Three species of the dinoflagellate *Apocalathium* carry a tetrad variant (DEED) that inactivates a bacterial Argonaute.

- **Data:** EukProt v3 (D3); Argonaute structures (D4); Studied homologs (D5)
- **Inputs:** The family was represented by 15 UniProt entries, of which 12 (about 11 genes) cover the tetrad, and by 29 EukProt v3 proteins. The solved structures were those of human AGO2 (PDB 4W5N) and bacterial CtAgo (9IAD) and CbAgo (6QZK). The eight homologs with published activities, two of which are 99% identical, included CtAgo, MaAgo, LrAgo (WP_075892274.1), and LsAgo (WP_058998822.1).
- **Method:** Pocket residues were compared with those of the solved structures, and the tetrad was located by alignment to D478, E512, D546, and D660 of bacterial TtAgo. Substitutions were counted by parsimony on a tree of 36 copies from at least 18 genera, and the comparison positions supplied the expected counts. Equally conserved positions were those that changed no more often than the most variable tetrad position (with stricter matching, than the tetrad’s average) across the 104 prokaryotic homologs in the same alignment or the 82 with an intact tetrad. The p values give the fraction of random sets of four such positions with at most two substitutions.
- **Outputs:** The alignments yielded the pocket and tetrad residues of each sequence, along with observed and expected substitution counts.

## Validation

_None._

## Follow-ups

*If dinoflagellate nuclear genomes encode a family of prokaryotic-type Argonautes…*

### Q1. Does the modified base hydroxymethyluracil mark dinoflagellate DNA as self, shielding it from these Argonautes?

Many defenses that cut DNA, as these Argonautes may, must tell the cell’s genome from an invader’s. The Argonaute of the archaeon *Methanocaldococcus jannaschii* can cut even without a guide, but histones protect DNA from this Argonaute in vitro [16]. Dinoflagellate chromosomes appear to have few histones [17], so hydroxymethyluracil, which commonly replaces some of their thymine [18], might hinder cleavage instead, directly or through bound proteins. Such protection could reveal a eukaryotic counterpart of the methylation that guards bacteria against their own restriction enzymes.

### Q2. Do these Argonautes back up topoisomerases as dinoflagellates replicate their permanently condensed chromosomes?

Chromosome maintenance, rather than defense alone, could explain why these algae retain proteins that typical eukaryotes lack. Dinoflagellate chromosomes do not decondense globally for replication [19], so their copies may be hard for topoisomerases to untangle. When the bacterial topoisomerase gyrase is inhibited, one Argonaute lets *Thermus thermophilus* finish replication [20], and cyanobacterial LrAgo, a close homolog of the dinoflagellate proteins, helps *Escherichia coli* divide [21]. A similar role in dinoflagellates could show that Argonautes help replicate linear as well as circular chromosomes.

## Data sources

### D1. UniProt Argonaute entries

Dinoflagellate Argonaute proteins of *Polarella*, *Prorocentrum*, *Symbiodinium*, *Effrenium*, and *Zooxanthella*

- [A0A813J4X6](https://www.uniprot.org/uniprotkb/A0A813J4X6)
- [A0A813FEG5](https://www.uniprot.org/uniprotkb/A0A813FEG5)
- [A0A813LP05](https://www.uniprot.org/uniprotkb/A0A813LP05)
- [A0A813GP61](https://www.uniprot.org/uniprotkb/A0A813GP61)
- [A0A813D5W4](https://www.uniprot.org/uniprotkb/A0A813D5W4)
- [A0ABN9W1L7](https://www.uniprot.org/uniprotkb/A0ABN9W1L7)
- [A0ABN9WQ04](https://www.uniprot.org/uniprotkb/A0ABN9WQ04)
- [A0ABN9QY64](https://www.uniprot.org/uniprotkb/A0ABN9QY64)
- [A0ABN9XGZ4](https://www.uniprot.org/uniprotkb/A0ABN9XGZ4)
- [A0A1Q9EZ15](https://www.uniprot.org/uniprotkb/A0A1Q9EZ15)
- [A0A812IYE5](https://www.uniprot.org/uniprotkb/A0A812IYE5)
- [A0A812U1W8](https://www.uniprot.org/uniprotkb/A0A812U1W8)
- [A0A812M425](https://www.uniprot.org/uniprotkb/A0A812M425)
- [A0AA36JF39](https://www.uniprot.org/uniprotkb/A0AA36JF39)
- [A0A7S2H735](https://www.uniprot.org/uniprotkb/A0A7S2H735)

### D2. Nucleotide records

Genome contigs and transcript behind the dinoflagellate Argonaute gene models

- [CAJNNV010007325](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010007325)
- [CAJNNW010018431](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNW010018431)
- [CAJNNV010024855](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010024855)
- [CAJNNW010035504](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNW010035504)
- [CAJNNV010029492](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010029492)
- [CAJNNV010000001](https://www.ncbi.nlm.nih.gov/nuccore/CAJNNV010000001)
- [CAUYUJ010018015](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010018015)
- [CAUYUJ010019123](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010019123)
- [CAUYUJ010004581](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010004581)
- [CAUYUJ010020530](https://www.ncbi.nlm.nih.gov/nuccore/CAUYUJ010020530)
- [LSRX01000040](https://www.ncbi.nlm.nih.gov/nuccore/LSRX01000040)
- [OLQ12659.1](https://www.ncbi.nlm.nih.gov/protein/OLQ12659.1)
- [CAJNJA010005364](https://www.ncbi.nlm.nih.gov/nuccore/CAJNJA010005364)
- [CAJNDS010002634](https://www.ncbi.nlm.nih.gov/nuccore/CAJNDS010002634)
- [CAUJNA010003515](https://www.ncbi.nlm.nih.gov/nuccore/CAUJNA010003515)
- [HBGW01000953](https://www.ncbi.nlm.nih.gov/nuccore/HBGW01000953)

### D3. EukProt v3

Protist transcriptomes and gene sets adding 13 dinoflagellate genera to the family

- [10.6084/m9.figshare.12417881](https://doi.org/10.6084/m9.figshare.12417881)

### D4. Argonaute structures

Solved Argonaute structures and a predicted *Polarella* model used for structure comparison

- [4W5N](https://www.rcsb.org/structure/4W5N)
- [9IAD](https://www.rcsb.org/structure/9IAD)
- [6QZK](https://www.rcsb.org/structure/6QZK)
- [AF-A0A813J4X6](https://alphafold.ebi.ac.uk/entry/A0A813J4X6)

### D5. Studied homologs

Biochemically studied cyanobacterial Argonautes close to the family, and LsAgo’s closest sequence

- [WP_058998822.1](https://www.ncbi.nlm.nih.gov/protein/WP_058998822.1)
- [WP_075892274.1](https://www.ncbi.nlm.nih.gov/protein/WP_075892274.1)
- [A8YDH3](https://www.uniprot.org/uniprotkb/A8YDH3)
- [A0A832M3A1](https://www.uniprot.org/uniprotkb/A0A832M3A1)

## References

1. Koonin 2017, Biology Direct. “Evolution of RNA- and DNA-guided antivirus defense systems in prokaryotes and eukaryotes: common ancestry vs convergence.” Eukaryotic Argonautes nested within the euryarchaeal pAgo branch and were inherited from the archaeal ancestor, then reprogrammed to use RNA guides and target RNA. [Link](https://doi.org/10.1186/s13062-017-0177-2)
2. Leão et al. 2024, Nature Communications. “Asgard archaea defense systems and their roles in the origin of eukaryotic immunity.” A 543-sequence argonaute phylogeny placed Asgard archaeal argonautes as the likely precursors of eukaryotic argonautes, with occasional horizontal transfer. [Link](https://doi.org/10.1038/s41467-024-50195-2)
3. Wallmann & Van de Pette 2025, Nucleic Acids Research. “Structural and evolutionary determinants of Argonaute function.” A structure-guided tree of 366 long Argonautes showed strict separation of prokaryotic and eukaryotic sequences, with archaeal *Methanotorris formicicus* MfAgo closest to eukaryotic Argonautes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12477606/)
4. Baumgarten et al. 2013, BMC Genomics. “Integrating microRNA and mRNA expression profiling in *Symbiodinium microadriaticum*, a dinoflagellate symbiont of reef-building corals.” In *Symbiodinium microadriaticum*, one Dicer and three Argonaute homologs were identified, all Argonautes bearing PAZ and Piwi domains and strongly conserved with model-organism proteins. [Link](https://doi.org/10.1186/1471-2164-14-704)
5. Cury et al. 2022, bioRxiv. “Conservation of antiviral systems across domains of life reveals novel immune mechanisms in humans.” Homologs of prokaryotic antiphage systems were widespread in eukaryotes, linking piRNA proteins to Mokosh and revealing human antiviral genes related to Eleos and Lamassu. [Link](https://doi.org/10.1101/2022.12.12.520048)
6. Roy et al. 2018, Microorganisms. “Translation and Translational Control in Dinoflagellates.” Transcriptome searches found four piwi domain-containing proteins in *Lingulodinium polyedra* and two in *Symbiodinium*, alongside Dicer-like proteins and an RdRp-domain protein. [Link](https://doi.org/10.3390/microorganisms6020030)
7. Aranda et al. 2016, Scientific Reports. “Genomes of coral dinoflagellate symbionts highlight evolutionary adaptations conducive to a symbiotic lifestyle.” Sequenced the *Symbiodinium microadriaticum* genome (808 Mbp assembled, 49,109 genes) and compared it with *S. minutum* and *S. kawagutii* genomes. [Link](https://doi.org/10.1038/srep39734)
8. Nand et al. 2021, Nature Genetics. “Genetic and spatial organization of the unusual chromosomes of the dinoflagellate *Symbiodinium microadriaticum*.” A 94-chromosome assembly of *Symbiodinium microadriaticum* was built with Hi-C, and 99% of 49,109 existing gene models were mapped onto it, with GFF3 annotations released. [Link](https://doi.org/10.1038/s41588-021-00841-y)
9. Dougan et al. 2023, Genome Biology. “Multi-omics analysis reveals the molecular response to heat stress in a “red tide” dinoflagellate.” An axenic *Prorocentrum cordatum* genome (85,849 genes) and RNA-seq from 18 samples across three temperatures and two growth phases were generated and publicly deposited. [Link](https://doi.org/10.1186/s13059-023-03107-4)
10. Bobadilla Ugarte et al. 2025, Molecular Cell. “Cyanobacterial Argonautes and Cas4 family nucleases cooperate to interfere with invading DNA.” Cyanobacterial Argonautes, among them CtAgo and MaAgo, cleaved DNA with DNA guides and cooperated with a Cas4-family nuclease against invading DNA. [Link](https://doi.org/10.1016/j.molcel.2025.03.025)
11. Lisitskaya et al. 2023, Nucleic Acids Research. “Bacterial Argonaute nucleases reveal different modes of DNA targeting in vitro and in vivo.” Bacterial Argonaute nucleases, three of them cyanobacterial, cleaved DNA with DNA guides in vitro. [Link](https://doi.org/10.1093/nar/gkad290)
12. Peng et al. 2025, International Journal of Molecular Sciences. “Characterization of Argonaute Nuclease from Mesophilic Bacterium *Chroococcidiopsis*.” The Argonaute of a mesophilic *Chroococcidiopsis* used DNA guides to cleave DNA and RNA targets at 37 °C. [Link](https://doi.org/10.3390/ijms26031085)
13. Zaitseva et al. 2025, Biochemistry (Moscow). “Programmable DNA Cleavage by Cyanobacterial Argonaute Proteins.” An Argonaute of the cyanobacterium *Calothrix* cleaved DNA with DNA guides. [Link](https://doi.org/10.1134/S0006297925602680)
14. Kuzmenko et al. 2019, Nucleic Acids Research. “Programmable DNA cleavage by Ago nucleases from mesophilic bacteria Clostridium butyricum and Limnothrix rosea.” Argonautes of *Clostridium butyricum* and *Limnothrix rosea* cleaved DNA programmably with DNA guides. [Link](https://doi.org/10.1093/nar/gkz379)
15. Peng et al. 2026, Acta Pharmaceutica Sinica B. “SIM: Discovery of novel RNA-targeting argonautes by self-iterative learning from scarce data.” A learning model picked candidate RNA-targeting Argonautes, among them LsAgo of *Leptolyngbya*, which were tested with 21-nucleotide DNA guides. [Link](https://doi.org/10.1016/j.apsb.2026.01.009)
16. Zander et al. 2017, Nature Microbiology. “Guide-independent DNA cleavage by archaeal Argonaute from Methanocaldococcus jannaschii.” The Argonaute of *Methanocaldococcus jannaschii* cleaved long double-stranded DNA without a guide, but chromatinized genomic DNA resisted this Argonaute, and recombinant histones protected DNA in vitro. [Link](https://doi.org/10.1038/nmicrobiol.2017.34)
17. Gornik et al. 2012, Current Biology. “Loss of Nucleosomal DNA Condensation Coincides with Appearance of a Novel Nuclear Protein in Dinoflagellates.” Histones were scarcely detectable in the early-branching dinoflagellate *Hematodinium*, and the DNA-binding proteins found in their place occurred throughout dinoflagellates and in a family of algal viruses. [Link](https://doi.org/10.1016/j.cub.2012.10.036)
18. Rae 1976, Science. “Hydroxymethyluracil in Eukaryote DNA: A Natural Feature of the Pyrrophyta (Dinoflagellates).” Hydroxymethyluracil was common in the DNA of diverse dinoflagellates, where the ratio of hydroxymethyluracil to thymine base pairs ranged from 0.14 to 2.13 among those examined. [Link](https://doi.org/10.1126/science.988637)
19. Yan et al. 2020, Microorganisms. “Knockdown of Dinoflagellate Condensin CcSMC4 Subunit Leads to S-Phase Impediment and Decompaction of Liquid Crystalline Chromosomes.” The liquid crystalline chromosomes of dinoflagellates were noted not to decondense globally for replication, and knocking down a condensin subunit impeded S phase. [Link](https://doi.org/10.3390/microorganisms8040565)
20. Jolly et al. 2020, Cell. “Thermus thermophilus Argonaute Functions in the Completion of DNA Replication.” *Thermus thermophilus* Argonaute let the bacterium finish replication when gyrase, its sole type II topoisomerase, was inhibited, and was proposed to help disentangle replicated circular chromosomes. [Link](https://doi.org/10.1016/j.cell.2020.07.036)
21. Olina et al. 2023, Microbiology Spectrum. “Bacterial Argonaute Proteins Aid Cell Division in the Presence of Topoisomerase Inhibitors in Escherichia coli.” In *Escherichia coli*, the cyanobacterial Argonautes SeAgo and LrAgo loaded DNA guides from the replication termination region and aided cell division under topoisomerase inhibition, suggesting a backup role. [Link](https://doi.org/10.1128/spectrum.04146-22)

## Related conjectures

- [223. A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF](../../07-cellular-complexity/223-a-possible-carf-relative-in-eukaryotes/conjecture.md)
- [279. The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria](../../07-cellular-complexity/279-origin-of-immunity-related-gtpases/conjecture.md)
- [283. Nature has fused some Fanzors to nucleic acid-modifying enzymes, as labs do with Cas9](../../02-gene-editors/283-enzymes-fused-to-fanzors/conjecture.md)
- [261. Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae](../../02-gene-editors/261-algal-snorna-like-guide-libraries/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/155

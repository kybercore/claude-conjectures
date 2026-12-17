---
id: 230
title: "Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Mobile elements", "RNA-guided systems", "CRISPR", "Mobile genetic elements", "Transposons", "Guide RNAs", "tRNA", "Microbiology", "insertion sequences", "RNA-guided transposition", "tRNA genes", "An IS1380-family insertion-sequence clade, mostly in Bdellovibrionota", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads"]
related: [303, 201, 183, 323]
version: 1
released_at: "2026-12-17T16:21:14Z"
source: "https://conjectures.claude.com/genome-gazing/230"
---

# 230. Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes

## Teaser

These transposons often lie within 1 kb downstream of a tRNA gene, and RNA from their tRNA-complementary tail may guide them there without Cas proteins.

## Significance if true

Some mobile genetic elements choose where to insert by pairing a guide RNA with their target. So far, transposases of the DDE class have been found to follow guide RNAs only with the help of partner proteins, such as CRISPR–Cas effectors. If the conjecture is correct, the element’s own RNA in one clade of bacterial transposons would steer a DDE transposase to tRNA genes without these partners. A transposon could thus evolve new target preferences by changing a short RNA sequence.

## Summary

The transposon IS608 base-pairs with its target through a guide in its own DNA [1], and IS110 does so through a self-encoded bridge RNA [2], also described as a seekRNA [3], but neither uses a DDE transposase. Type V-K CRISPR-associated transposons reach tRNA genes with a crRNA and a Cas effector (Fig. 1a). Long reads and assemblies now show that DDE transposons of one IS1380 clade, found mostly in Bdellovibrionota, often lie within 1 kb downstream of a tRNA gene and point toward it. The newest insertions already had this arrangement in 48% of 80 transposon lineages, compared with 2.6% of other nearby transposase genes and 0.24% of nearby random target sites (Fig. 1b). The transposons also carry a tRNA-complementary stretch in their tail, the region beyond the transposase gene. In pairs of related elements beside dissimilar tRNA genes, this stretch was usually a better match to an element’s own neighboring tRNA than to its relative’s (187 pairs compared with 50). RNA from the tail, detected in one branch of the clade, may therefore guide the transposase to tRNA genes by base pairing, without Cas proteins (Fig. 1a).

![A CRISPR-associated transposon reaches a tRNA gene with a crRNA and a Cas protein, whereas an IS1380 clade may do so by base pairing of its own tail RNA, without Cas, above bars showing that nearly half of its insertions face a tRNA gene and that its tail stretch usually matches its own neighboring tRNA better than a relative’s.](figures/figure.svg)

**Fig. 1.** An IS1380 transposon clade, mostly in Bdellovibrionota, may target tRNA genes using RNA from its tail, the region beyond the transposase gene. (a) Type V-K transposons use CRISPR RNA (crRNA) and Cas, whereas tail RNA, detected in one branch, may guide the transposase without Cas by base pairing with tRNA genes (yellow). Dashes mark proposed steps. (b) Insertions face a tRNA gene (point toward it from within 1 kb downstream) in 48% of lineages (n; groups of related copies) for the clade’s newest copies and 43% for older copies. Newest copies have a near-identical twin or occupy a site also found empty. Controls are nearby transposase genes outside the clade (2.6%) and nearby random target-site motifs (0.24%). (c) Among nonindependent pairs (n) of related transposons beside dissimilar tRNA genes, the tail’s loosely tRNA-complementary stretch better matches its own neighboring tRNA in 187 pairs and the relative’s tRNA in 50. The adjacent region, a control window beside the stretch, splits 124 to 114.

## Outcome

_None._

## Evidence

### E1. Long DNA reads and assemblies place nearly half of one IS1380 clade’s copies, newer and older alike, within 1 kb downstream of a tRNA gene.

Copies of the clade, which occurs mostly in the phylum Bdellovibrionota (198 of 265 assemblies with a taxonomic name), were located from their junctions with host DNA. A copy was counted as facing a tRNA gene if it lay within 1 kb downstream with its transposase gene pointing toward the tRNA gene. In long reads, 56% of the clade’s junctions faced a tRNA gene (41–45% of lineages in a separate count that set one large study apart), whereas those of other IS1380 elements rarely did (Fig. 2). The newest copies already faced a tRNA gene in 48% of 80 lineages (groups of related copies), about as often as other copies did (43% of 595 lineages). By contrast, only 2.6% of nearby transposase genes outside the clade and 0.24% of nearby random occurrences of the clade’s target-site motif had this arrangement (Fig. 2). The enrichment also extended to 113 copies with marks of transposition, namely a target-site duplication and the same site observed without the insertion. Of these copies, 67 lay within 3 kb downstream of a tRNA gene, compared with 2 expected by chance. Orientation alone does not indicate targeting, because other insertion sequences near tRNA genes mostly point toward them too, but the position of the copies suggests a loose preference for targets downstream of tRNA genes.

![A gene map shows an IS1380 copy within 1 kb downstream of a tRNA gene, with its transposase gene pointing toward it, and columns show this arrangement in 48% and 43% of lineages for the clade’s newest and older copies and at 56% of its long-read junctions, against 1.9% of junctions of other IS1380 elements, 2.6% of other nearby transposase genes and 0.24% of nearby random target sites.](figures/ev-junctions-chart.svg)

**Fig. 2.** Nearly half of one IS1380 clade’s copies face a tRNA gene, lying within 1 kb downstream with their transposase gene pointing toward it. Bars show this share among lineages (groups of related copies) for newest (48%) and older copies (43%), and among long-read junctions with host DNA (56%, 1,667 of 2,951). Newest copies have a near-identical twin or occupy a site also found empty. Controls are junctions of other IS1380 elements (4 of 209), nearby transposase genes outside the clade and nearby random occurrences of the clade's target-site motif.

**Limitations.** Selection after insertion, rather than targeting, could explain why copies lie near tRNA genes. Some IS110 and ISL3 transposons also favor tRNA genes despite lacking a tRNA-complementary sequence, so the locus itself may matter.

- **Data:** Long sequencing reads; Genome assemblies; Metagenome assemblies (D5)
- **Inputs:** The clade’s junctions came from raw long reads and excluded groups that have complementarity to transfer-messenger RNA (tmRNA) or lack the tRNA-complementary stretch. The 113 copies with marks of transposition were rare copies from 15 lineages, and 68 of them came from one study.
- **Method:** A custom program identified the junctions. A copy was counted as newest if its site was also found empty, in public assemblies or in the same sequencing run, or if it had a 99.5% identical twin in one sample. The predicted share of 45% was specified in advance.
- **Outputs:** Position and orientation relative to tRNA genes were tallied separately for the clade, for the 113 copies with marks of transposition, and for other IS1380 elements.

### E2. Sequence comparisons of related elements indicate that a tRNA-complementary stretch in the transposon’s tail covaries loosely with the neighboring tRNA.

The stretch is complementary to the D arm and acceptor strand of tRNAs. To test whether it varies with the insertion site, pairs of related elements downstream of dissimilar tRNA genes were compared (Fig. 3a). In 187 pairs, the stretch was a better match to an element’s own neighboring tRNA than to its relative’s, whereas the reverse was true in 50 (Figs. 1c, 3b). This bias was nearly absent in an adjacent control window (124 pairs compared with 114). In a second set of assemblies, the bias recurred for the whole tail (68 pairs compared with 19) but not for another control, the transposase gene (45 compared with 44; Fig. 3b). The match was loose, however. Among 17 tRNA types, defined by amino acid, the neighboring type matched best in only 13% and 29% of cases in the clade’s two main branches, compared with 6% by chance. Yet even when the same tail occurred beside multiple types, it usually matched them better than related tails did (56 of 76 tails in long reads). A matching stretch could reflect capture of flanking DNA, but exact tracts of tRNA sequence were scarce, which argues against capture as a general source. On balance, these comparisons support a role for base pairing in site choice.

![Beside a drawing of two related transposons and their dissimilar neighboring tRNAs, four bars show that the tail stretch matches its own neighboring tRNA better than its relative’s in 187 pairs against 50 and the whole tail does so in 68 against 19, whereas an adjacent window splits 124 to 114 and the transposase gene 45 to 44.](figures/ev-tracking-chart.svg)

**Fig. 3.** A tRNA-complementary stretch in the transposon’s tail, the region beyond the transposase gene, covaries loosely with the neighboring tRNA. (a) In pairs of related transposons beside dissimilar tRNA genes, the stretch is compared with both tRNAs’ D arms and acceptor strands and, in the larger branch and in set 2, their T arms. (b) In assembly set 1, the stretch matched its own neighboring tRNA better than its relative’s in 187 pairs compared with 50, and in set 2, the whole tail did so in 68 compared with 19. The respective controls, a window adjacent to the stretch and the transposase gene, split 124 to 114 and 45 to 44. Pairs are not independent.

**Limitations.** Host base composition or tRNA symmetry could partly explain why transposon tails match their neighboring tRNAs. In one assembly subset, with other hosts’ tRNAs as controls, the transposase gene showed as large a residual bias as the tail stretch.

- **Data:** Metagenome assemblies (D5); Species representative genomes (D4); Long sequencing reads; tRNA gene sets
- **Inputs:** Elements from about 520 lineages, mostly on metagenome contigs, were analyzed with the tRNA sets of their own and other hosts. The second set comprised 185 lineages from other assemblies, with tails under 90% identical.
- **Method:** A custom program scored each stretch against each tRNA. Paired elements had transposases over 40% identical, or over 80% for close relatives. The 76 tails and related tails from the same transposase group (70% identity) were scored against tRNAs from other hosts, leaving out the best-matching type. Statistical thresholds were specified in advance for the two further tests, one on separate sequencing runs and one by amino acid in the second set.
- **Outputs:** The better-matching tRNA was recorded for each pair, and the frequency with which the neighboring type matched best was recorded for each branch.

### E3. Comparisons between branches of the clade link one gain and one loss of complementarity in the tail to corresponding shifts in insertion site.

Two natural changes in the transposon’s tail were used to test whether elements with altered complementarity favor different genes, as targeting by base pairing predicts. In the first, a subbranch gained about 20 nucleotides complementary to transfer-messenger RNA (tmRNA). Among junctions that faced an RNA gene, 8 of 20 in this subbranch lay downstream of a tmRNA gene, compared with none of 52 in related elements (Fig. 4a). In the second, a branch lost the tRNA-complementary stretch, and none of its 34 loci lay near a tRNA gene, whereas 21 of 37 loci in its sister branches did (Fig. 4b). Both shifts support a link between the sequence of an element’s tail and its place in the genome.

![Columns beneath four drawings of the transposon show that 8 of 20 junctions lie downstream of a tmRNA gene in a sub-branch whose tail gained about 20 nucleotides complementary to tmRNA, against 0 of 52 in related elements, and 0 of 34 loci lie near a tRNA gene in a branch that lost the tRNA-complementary stretch, against 21 of 37 in its sister branches.](figures/ev-events-chart.svg)

**Fig. 4.** Two single evolutionary changes in the transposon’s tail, the region beyond the transposase gene, accompany shifts in insertion site. (a) In a subbranch that gained about 20 nucleotides complementary to transfer-messenger RNA (tmRNA), 8 of 20 transposon–host junctions facing an RNA gene lie downstream of a tmRNA gene, compared with 0 of 52 in related elements lacking this sequence. (b) In a branch that lost the tRNA-complementary stretch, 0 of 34 loci lie near a tRNA gene, compared with 21 of 37 in sister branches retaining the stretch. Tail drawings mark only changed sequences.

**Limitations.** The gain and loss are single evolutionary events, so the insertion patterns may reflect shared descent. The least complementary copies faced tRNA genes nearly as often as their better-pairing relatives (45% versus 48%).

- **Data:** Long sequencing reads; Genome assemblies; Metagenome assemblies (D5)
- **Inputs:** The gain was assessed at 20 junctions of the sub-branch and 52 of related elements, and the loss was assessed at 34 loci of the branch and 37 of its sister branches. Six pairs of tail variants were also compared.
- **Method:** A custom program scored positions relative to tmRNA and tRNA genes in each altered branch and its closest relatives. The criterion for the least complementary copies was specified in advance.
- **Outputs:** Junctions downstream of a tmRNA gene, or loci near a tRNA gene, were counted for each branch.

### E4. Sequence alignments suggest that the tail forms a conserved RNA structure, and RNA reads indicate that the tail is transcribed in one branch.

Like known guide RNAs, the aligned tails combine a variable sequence, here the tRNA-complementary stretch, with conserved features. These include a boxA motif like that of rRNA operons and two interlocked helices that are predicted to form a pseudoknot. Both helices were found in 50 of 57 distinct tails, and their predicted pairing was largely conserved. In an alignment of 32 tails, 90.6% of helix positions were paired, compared with 32–60% when the pairing partners were shifted as a control. Moreover, six of the ten base pairs in the helices had undergone compensatory substitutions, and none of 500 shuffled controls showed as much pairing or covariation. Wobble pairs were then used to identify which strand folds, because a G·U pair becomes an A·C mismatch on the opposite strand. On the transposase-sense strand (the one whose RNA could pair with tRNA), G·U pairs outnumbered A·C mismatches in both main branches (63 pairs compared with 24 mismatches, and 31 compared with 6), and this skew was stronger than in controls. Together with RNA sequencing reads that cover the tail in one branch, these results suggest a structured RNA transcribed from the same strand as the transposase mRNA.

**Limitations.** Structure and transcription alone do not show that the tail RNA binds the transposase or tRNA. A test for expected G·U pairing between the stretch and tRNA failed, along with at least 11 other tests across the study.

- **Data:** Rfam; RNA sequencing reads; Focal genome assembly (D1)
- **Inputs:** The analysis used 57 distinct tails from related elements, an alignment of 32 tails, and RNA reads from one branch. Single-sequence folding used the 2,018-bp element on contig CAVRCF010000001.1 of genome GCA_963719505.1.
- **Method:** A custom program counted base pairing and covariation in the alignment, in 500 shuffles, and with shifted pairing partners. The alignment was also folded with RNAalifold, and one tail was folded alone and compared with shuffled sequence. The analysis of the helix chosen by inspection was exploratory. The test for G·U pairs with tRNA was specified in advance, as were the 11 or more other tests.
- **Outputs:** The layout of motifs, stretch, and helices was recorded for each tail, along with counts of paired positions, compensatory substitutions, and G·U pairs.

## Validation

_None._

## Follow-ups

*If an IS1380 transposon clade uses its own guide RNA to target tRNA genes…*

### Q1. Does the guide catch a nascent tRNA and ride RNA polymerase to the insertion site?

A guide that reads RNA instead of DNA would let a transposon choose genes by their activity. In this clade’s main branches, the proposed guide sequence loosely complements tRNA’s 5′ region and carries boxA, a motif that helps link ribosomal RNA to polymerase [4] in *Escherichia coli*. The guide might catch tRNAs before they fold, much as a *Thermus thermophilus* CRISPR complex tethers to polymerase through nascent RNA [5]. A transposase carried by polymerase could explain insertions downstream of tRNA genes, with no Cas protein needed to unwind DNA.

### Q2. Do the guides evolve to follow genomic islands that could carry the transposon between hosts?

Simple transposons cannot leave cells unaided, so target choice may decide how far they spread. Genomic islands, mobile blocks of prokaryotic DNA, usually integrate at tRNA or transfer-messenger RNA genes [6], the apparent targets of this clade and one subbranch, respectively. Islands in *Sinorhizobium meliloti* favor particular tRNA genes [7], and guides tuned to such genes could place copies of the transposon just downstream, inside an island. An answer might show that one guide finds both a chromosomal home and a vehicle, jobs that bacterial CRISPR-associated transposons split between two pathways [8].

## Data sources

### D1. Focal genome assembly

*CAKZJW01* sp963719505 genome; element at 42,790–44,807 on the contig

- [GCA_963719505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963719505.1/)
- [CAVRCF010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/CAVRCF010000001.1)

### D2. Transposase family models

NCBIfam IS1380 equivalog and Pfam DDE transposase profiles

- [NF033539](https://www.ncbi.nlm.nih.gov/genome/annotation_prok/evidence/NF033539/)
- [PF13701](https://www.ebi.ac.uk/interpro/entry/pfam/PF13701/)
- [PF01609](https://www.ebi.ac.uk/interpro/entry/pfam/PF01609/)

### D3. tRNA family model

Rfam tRNA covariance model used to confirm tRNA genes

- [RF00005](https://rfam.org/family/RF00005)

### D4. Species representative genomes

One genome per species for 185,579 species, searched for related elements

### D5. Metagenome assemblies

Metagenomes yielding 69 related loci in the survey of assembled loci

## References

1. Morero et al. 2018, Nucleic Acids Research. “Targeting IS608 transposon integration to highly specific sequences by structure-based transposon engineering.” Crystal structure and in vitro assays showed IS608 selects its TTAC target by base pairing with a transposon-encoded guide, and extended engineered pairing retargeted integration to 12- and 17-nt sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5934647/)
2. Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” IS110 insertion sequences expressed a structured noncoding RNA that bound their recombinase and base-paired with both the target DNA and the element itself, and its two loops could be reprogrammed to direct insertion, excision and inversion. [Link](https://doi.org/10.1038/s41586-024-07552-4)
3. Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” In four IS1111 and one IS110 family elements, a short RNA from the noncoding region, the seekRNA, copurified with the transposase, was essential for transposition, and could be reprogrammed to a new target. [Link](https://doi.org/10.1038/s41467-024-49474-9)
4. Singh et al. 2016, mBio. “SuhB Associates with Nus Factors To Facilitate 30S Ribosome Biogenesis in Escherichia coli.” Experiments in *Escherichia coli* indicated that Nus factors and SuhB promoted ribosomal RNA maturation by forming a loop between the RNA’s boxA sequence and RNA polymerase. [Link](https://doi.org/10.1128/mbio.00114-16)
5. Liu et al. 2019, Nature Communications. “Target preference of Type III-A CRISPR-Cas complexes at the transcription bubble.” Binding to a nascent transcript tethered a type III CRISPR complex of *Thermus thermophilus* to the transcription elongation complex, without direct contact with RNA polymerase. [Link](https://doi.org/10.1038/s41467-019-10780-2)
6. Hudson et al. 2014, Nucleic Acids Research. “Islander: a database of precisely mapped genomic islands in tRNA and tmRNA genes.” A search of 2,168 prokaryotic genomes mapped 3,919 candidate genomic islands in tRNA and transfer-messenger RNA genes, which were described as the usual integration sites. [Link](https://doi.org/10.1093/nar/gku1072)
7. Vladimirova et al. 2024, International Journal of Molecular Sciences. “Hot Spots of Site-Specific Integration into the Sinorhizobium meliloti Chromosome.” In 27 *Sinorhizobium meliloti* strains, only some tRNA genes served as integration sites, and certain of these were hot spots for prophages or genomic islands. [Link](https://doi.org/10.3390/ijms251910421)
8. Hsieh and Peters 2024, Annual Review of Biochemistry. “Natural and Engineered Guide RNA–Directed Transposition with CRISPR-Associated Tn7-Like Transposons.” Bacterial Tn7 and its CRISPR-associated relatives were described as having two targeting pathways, one for a conserved chromosomal site and one for plasmids that move between cells. [Link](https://doi.org/10.1146/annurev-biochem-030122-041908)

## Related conjectures

- [303. Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site](../../02-gene-editors/303-is117-target-binding-loops/conjecture.md)
- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [183. CRISPR-associated transposons in *Azospirillum*, *Endozoicomonas* and a cyanobacterium may replace host DNA between two guide targets](../../02-gene-editors/183-two-guide-crispr-transposons/conjecture.md)
- [323. Some mobile elements of Desulfobulbales bacteria may be inserted by CRISPR-guided tyrosine recombinases](../../02-gene-editors/323-possible-crispr-guided-recombinases/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/230

---
id: 175
title: "Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "Fungi", "RNA processing", "Splicing and RNA processing", "Introns and inteins", "Ribozymes", "Noncoding RNA", "Protists", "RNA splicing", "Molecular evolution", "Spliceosomal introns", "Small nuclear RNA", "Early-branching eukaryotes", "Early-branching fungi, amoebae, and other protists", "Microbes", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [122, 113, 150, 138]
version: 2
released_at: "2026-12-17T16:20:44Z"
source: "https://conjectures.claude.com/genome-gazing/175"
---

# 175. Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing

## Teaser

An element in some fungal and protist introns weakly resembles U6, the spliceosome’s catalytic RNA, and coevolves with the splice site that U6 normally binds.

## Significance if true

Nuclear pre-mRNA introns are removed by the spliceosome, an enzyme built around RNAs encoded elsewhere in the genome. One of these RNAs, U6, pairs with the intron’s 5′ splice site and binds the metal ions that catalyze splicing. If the conjecture is correct, some fungal and protist introns would instead perform both tasks themselves and so be part of the enzyme as well as its substrate. A third kind of spliceosome could thus exist alongside the known major and minor forms.

## Summary

Nuclear pre-mRNA introns and the spliceosome’s catalytic core are both thought to derive from group II introns [1], which catalyze their own removal with a similar core [2]. Some nuclear introns contain conserved structures, but these have been proposed to serve noncatalytic roles, such as regulating splicing [3][4] or encoding a small nucleolar RNA [5], and self-splicing has been reported in vitro for one *Giardia* gene [6]. Genome assemblies of certain protists and early-branching fungi now reveal an intronic element that weakly resembles U6 and shares two of its active-site motifs (Fig. 1a). A short stretch of this element is usually complementary to the intron’s 5′ splice site, where U6 normally pairs. The stretch and splice site also evolve together: on species trees, 81 changes in one were compensated in the other, compared with 11–14 in shuffled controls. In one *Dictyostelium discoideum* intron, RNA-seq further maps the branch point to its predicted position within the element. The element may thus replace U6 in catalyzing the removal of its own intron.

![A usual intron paired with a separate U6 RNA is compared with an intron whose own U6-like element may pair with the 5′ splice site and catalyze splicing, above bar charts of 39 of 50 complementary combinations against about 8 after shuffling and of 81 compensatory changes against 11–14 after shuffling branches or positions. In 280 of the introns, the element showed 70 compensatory changes and U6 none.](figures/figure.svg)

**Fig. 1.** Some fungal and protist introns contain an element that weakly resembles U6, the spliceosome’s catalytic RNA, and may replace it in catalysis. (a) Usual introns pair their 5′ splice site with U6, a separate molecule encoded elsewhere, whereas element-bearing introns would pair this site with their element, which has the same two motifs. White boxes are exons, rungs mark possible base pairs, dots mark branch points, and dashed parts are proposed or predicted. (b) Of 50 distinct combinations of element and splice site, 39 are complementary at 4–5 consecutive nucleotides where U6 normally pairs, compared with about 8 in shuffled controls, which reassign elements among introns of the same gene. (c) Across 445 introns, species trees show 81 compensatory changes (stars), in which element and splice site change on the same branch and remain complementary, compared with 11–14 in controls that shuffle branches or positions. In 280 of these introns, the element showed 70 compensatory changes and U6 showed none.

## Outcome

**Being tested** *by* Anthropic

## Evidence

### E1. Comparisons with known RNA families show that an element in some fungal and protist introns weakly resembles U6 and shares conserved nucleotides with the U6 active site.

The element was found in some protists and early-branching fungi, within introns of six genes: *RPS9*, *RPL7*, *RPL34*, *CstF-64*, *RPF1*, and a cyclin-dependent kinase gene. Like U6, it contains the active-site motifs GAGA and AGC, followed by a stem-loop. Three nucleotides of these motifs (A51, G52, and G60 in yeast U6) were invariant among 124 distinct elements, whereas the nucleotides between the motifs varied. The stem-loop, however, resembled that of U6 only in part. Elements aligned to U6 matched the upper portion of its internal stem-loop more often than did other sites with the same motifs, but they did not match its lower stem, and over half lacked its bulged uridine. To assess the overall resemblance, the elements were compared with every RNA family in the Rfam database. U6 or its minor-spliceosome counterpart, U6atac, matched 29 of 90 elements at E ≤ 10 and was the best match for 23, but matched only 6 of 270 shuffled sequences that retained both motifs. Thus, although the resemblance was mostly weak, the two motifs alone do not account for it.

**Limitations.** Resemblance to U6 could reflect protein binding rather than catalysis. Gut fungi splice an intron whose element has an altered active-site motif, which argues against a strict need for this motif.

- **Data:** Rfam seed alignments; Rfam snRNA models (D6); NCBI genome assemblies
- **Inputs:** 124 distinct elements (39 from *RPS9*, 34 from the kinase gene, 26 from *CstF-64*, and 25 from *RPL7*). Rfam 15.1 seed alignments of U6 and U6atac, and Rfam models of U11 (RF00548), U12 (RF00007), and U6atac (RF00619). Genome assemblies, including those of *Dictyostelium discoideum* (GCF_000004695.1), *Coemansia reversa* (GCA_002705745.1), *Mycoemilia scoparia* (GCA_027575805.1), *Spiromyces aspiralis* (GCA_027478575.1), and nine gut fungi (Neocallimastigomycota).
- **Method:** Infernal 1.1.5 was used to align the elements of 165 introns to the Rfam U6 model, and other sites with the two motifs were aligned as controls. Different sets of elements were used to rank the Rfam families and to score similarity to U6atac, for which an 80-nt window and a threshold of 12 bits were specified in advance. Substitutions were counted along a minimum spanning tree of each gene’s stem-loop sequences. Because many introns with the element have AT-AC ends, genomes were searched for minor-spliceosome RNAs, counting hits at E ≤ 0.001, a looser cutoff than the score threshold of each Rfam family. Genera with and without the element were compared within taxonomic orders.
- **Outputs:** The number and type of substitutions at each position, the motif variant and model scores of each element, and the score of each spliceosomal RNA in each genome.

### E2. Genome assemblies show that a short stretch of the U6-like element is usually complementary to its intron’s 5′ splice site, and that the two evolve together.

Because U6 pairs with the 5′ splice site within intron nucleotides +4 to +8, an element that acts like U6 should pair there too, through the corresponding five-nucleotide stretch just upstream of its GAGA motif. Indeed, across four genes, 39 of 50 distinct combinations of stretch and splice site were complementary at four or five consecutive nucleotides, compared with about 8 for shuffled stretches (Fig. 1b). In the larger set used for the species trees, 110 of 158 were complementary (including only 22 of 42 in the kinase gene), compared with about 18 for shuffled stretches (Fig. 2a). This complementarity could reflect shared descent alone, but if selection maintains it, a change in one sequence should be compensated in the other. Species trees showed 81 such compensatory changes, compared with 11–14 after shuffling, which indicates that shared descent is not the explanation. By contrast, in 280 of these introns the element showed about 70 compensatory changes and U6, whose pairing nucleotides hardly vary, showed none (Fig. 1c). Compensatory changes could still arise without selection, because the stretch and splice site form an inverted repeat, in which one arm can be copied from the other. In ordinary introns, however, only 9.2% of all changes in inverted repeats of similar length were compensated, no more than expected by chance. In the stretch and splice site, this share was 59%, which argues against copying (Fig. 2b). Selection thus appears to keep the element complementary to its splice site.

![Under drawings of the folded intron and of a compensatory base change (81 on species trees, 11–14 after shuffling), bars show that 110 of 158 combinations of stretch and splice site are complementary, against about 18 after shuffling, and that 59% of splice-site changes that broke a pair with the stretch were compensated, against 9.2% in inverted repeats of ordinary introns.](figures/ev-pairing-chart.svg)

**Fig. 2.** A five-nucleotide stretch of the U6-like element usually matches its intron’s 5′ splice site and evolves with it. (a) Dashes mark inferred base pairs. Of 158 distinct stretch–site combinations, 110 were complementary at 4–5 consecutive nucleotides, compared with about 18 for stretches shuffled among introns of the same gene. (b) Species trees showed 81 compensatory changes, in which both nucleotides change and can still pair (bases are illustrative), compared with 11–14 after shuffling. Of splice-site changes that broke a pair with the stretch, 59% were compensated, compared with 9.2% in similar-length inverted repeats in ordinary introns, which control for copying between repeat arms.

**Limitations.** The element could merely regulate splicing, because stems hiding splice sites would also show compensatory changes [7]. Variant splice sites more often matched U6 or related RNAs from their own genome than another’s, suggesting separate RNAs could remove the intron.

- **Data:** NCBI GenBank; NCBI RefSeq; NCBI SRA
- **Inputs:** For complementarity, 101 introns from GenBank and RefSeq assemblies, giving 50 distinct combinations of stretch and splice site (20 in *RPS9*, 14 in *CstF-64*, 13 in *RPL7*, and 3 in a cyclin-dependent kinase gene). The species include *Basidiobolus meristosporus* B9252 (GCA_000697375.1), *Rhizophagus irregularis*, *Vermamoeba vermiformis*, and *Paratrimastix pyriformis*. For the species trees, 445 introns of five genes from assemblies and SRA runs. For inverted repeats, ordinary introns from 24 pairs of sister genomes.
- **Method:** Custom models, some trained on known elements, were used to search NCBI assemblies available to February 2026. Of the 101 introns, 93 were found by a model that ignores the stretch and splice site, and three were included for their complementarity. Splice sites were located from flanking protein motifs or reading frames, and in the blind test they were read only after the stretches had been recorded. Changes were reconstructed by parsimony on species trees built from conserved proteins, and counted as compensatory if both nucleotides changed on one branch and could still pair. Changes in inverted repeats were scored between sister genomes. Among a genome’s U6 and related RNAs, the best match was chosen anew for each intron. The prediction that stretches in new combinations would match 60% of changed splice-site nucleotides was specified in advance. The test of short repeats in the most closely related genomes was exploratory.
- **Outputs:** The coordinates, first eight nucleotides, stretch, and complementary positions of each intron, and the numbers of complementary combinations (observed and shuffled) and compensatory changes in each gene.

### E3. RNA-seq reads further show that one intron of the amoeba *Dictyostelium discoideum* uses the branch point predicted from its element.

In ordinary introns, U2 RNA selects the branch point, an adenosine within a consensus sequence. The element, however, ends in a predicted hairpin with a bulged adenosine, so it was expected to supply the branch point itself (Fig. 3a). Because splicing joins the intron’s 5′ end to the branch point to form a lariat, sequenced fragments that cross this junction reveal which nucleotide was used. In the element-bearing *CstF-64* intron of *D. discoideum*, 78 of 97 junctions lay on the predicted adenosine (Fig. 3b). A wider search found 153 more junctions on this adenosine, in 26 other sequencing projects. In principle, reverse transcriptase could create false junctions by switching templates on RNA that retains the intron, but some of that RNA is marked by an internal splice, which removes only part of the intron. Had the junctions come from template switching, about 21 of the 87 junction fragments scored for this splice should have carried it, but none did. A second intron of this species, in *RPL7*, has both the element and a consensus branch sequence, yet 32 of its 36 junctions lay on the predicted adenosine, and none lay at the consensus (Fig. 3b). The predicted branch point is thus firmly supported in *CstF-64* and likely in *RPL7*.

![Beside a drawing of an intron whose U6-like element ends in a predicted hairpin with a bulged adenosine, and of its lariat with a read across the junction, bars show that 78 of 97 CstF-64 junctions and 32 of 36 RPL7 junctions lie on that adenosine, and none at the RPL7 consensus branch sequence.](figures/ev-branch-chart.svg)

**Fig. 3.** In two *Dictyostelium discoideum* introns, most lariat junctions, which join the intron’s 5′ end to its branch point, lie on the predicted adenosine (A). (a) This adenosine bulges from a predicted hairpin in an intronic element weakly resembling U6 RNA. RNA-seq reads crossing the junction reveal the branch point. (b) The adenosine carries 78 of 97 junctions in *CstF-64* and 32 of 36 in *RPL7*, whereas other positions carry 19 and 4, respectively. The control, the *RPL7* intron’s consensus branch sequence, carries none. False junctions from template switching are not excluded.

**Limitations.** Branch point location does not show which RNA catalyzes splicing, because U2 could select the same adenosine. In two lineages, *RPL34* introns were spliced efficiently despite lacking the element and pairing poorly with U6.

- **Data:** NCBI RefSeq genome assembly; NCBI SRA RNA-seq runs
- **Inputs:** The *CstF-64* intron (628 nt, adenosine predicted at −87) and *RPL7* intron (412 nt, −51) of *D. discoideum* AX4 (GCF_000004695.1). For lariats, raw reads of 387 runs (PRJNA1175590, PRJNA1474725, PRJNA659065, PRJNA1137275), 3,756 runs in the wider search, 450 runs from 13 other organisms with the element, and assembled runs for further introns. For splicing efficiency, 310 *D. discoideum* runs, public data from 10 genera, and runs for 22 introns of a cyclin-dependent kinase gene.
- **Method:** The predicted branch points were specified in advance. A custom program retrieved reads containing the first 14–16 nt of the intron and mapped the preceding sequence within the intron, counting duplicates within a run once. Retention was compared with that of 20 control introns (*CstF-64*) or of another intron in the same gene (*RPS9* and *RPL7*). In the kinase gene, spliced fractions were estimated from reads or contig depth, mostly in one run per intron, and the 14 complementary and 8 noncomplementary introns were compared by a two-sided Mann-Whitney test.
- **Outputs:** The project, run, junction position, and junction nucleotide of each fragment and whether it carries the internal splice, and the spliced and unspliced fractions of each intron relative to controls.

### E4. Genome assemblies and DNA reads show that in some lineages the element has a possible partner, a U4-like gene that was repeatedly lost with it.

U4 RNA pairs with U6 and delivers it to the spliceosome, so the element could pair with a similar partner in some species. Genomes were therefore scanned for U4-like genes complementary to the element. Such a gene was found in 16 of 47 genomes that have the element (carriers), but not in any of 26 noncarriers (Fig. 4a). In the fungus *Diversispora*, where the gene was identified without regard to complementarity, the gene and the element also show a compensatory change. If the gene serves the element, the two should be lost together, and both were indeed lost in five lineages, including three clades of the fungus *Coemansia* (Fig. 4b). This pattern of loss was unusual, as none of 5,358 conserved protein families was missing from all three clades. Both complementarity and shared loss thus link the gene to the element in some lineages.

![Under a drawing of U4-like RNA that may pair with the U6-like element as U4 pairs with U6, bars show the U4-like gene in 16 of 47 genomes with the element and none of 26 without it, and a grid shows both lost in three Coemansia clades and two other lineages, whereas none of 5,358 conserved protein families was missing from all three clades.](figures/ev-partner-chart.svg)

**Fig. 4.** A U6-like intronic element and its possible partner, a U4-like gene, were repeatedly lost together. (a) The gene’s RNA may pair with the element as U4 pairs with U6, but binding is unmeasured. A complementary U4-like gene was found in 16 of 47 genomes with the element (34%) and in none of 26 control genomes without the element. Tests in further genera were inconclusive. (b) Each row of crosses marks one of five lineages that lost both the element and the gene, including three *Coemansia* clades. None of 5,358 conserved protein families, a control for general gene loss, was missing from all three clades.

**Limitations.** With binding unmeasured, the gene could be a divergent U4 copy rather than the element’s partner. The complementarity scan was partly circular and separated carriers from controls only narrowly, at one of four thresholds.

- **Data:** NCBI genome assemblies; Protein Data Bank; Rfam snRNA models (D6)
- **Inputs:** For the scan, 73 NCBI assemblies and pairing positions from PDB 6QW6 and 8Y6O. For the tests in further genera, 175 genomes from 147 genera, a covariance model built from 34 U4-like genes, and Rfam models of U4 (RF00015) and U4atac (RF00618). For the losses, 31 dictyostelid, 143 kickxellomycotan, and 20 glomeromycotan assemblies and 160 *Coemansia* DNA runs.
- **Method:** A custom program searched genomes for a kink-turn upstream of an Sm site and scored each locus for complementarity to the element (Watson-Crick 1, G-U 0.5, mismatch −1; threshold 18), with reversed sequences as controls. A loss was counted as shared if a lineage had lost its last element and also lacked the gene. A sequence was counted as detected in a *Coemansia* run if its short sequence patterns reached 10% of the U6 count. Protein families were sought with DIAMOND, and trees were built with IQ-TREE. Covariance-model hits (Infernal) had to reach E ≤ 0.01 and outscore the U4 and U4atac models, and each control search used a model that omitted one clade. The further genera (23 carriers and 31 noncarriers) were held out from training and compared by a clade-stratified exact test. The three other scan thresholds and the 60% and 40% criteria were specified in advance. The threshold of 18 and the inconclusive reading of the further-genera test were exploratory.
- **Outputs:** The best locus, pairing scores, control score and E-value for each genome, the presence of the element and the U4-like gene in each assembly or run, and the scores of protein families in each clade.

## Validation

_None._

## Follow-ups

*If some nuclear introns carry part of the catalytic RNA that removes them…*

### Q1. Do these introns use a stripped-down spliceosome that keeps U5 but bypasses U1 and U11?

These introns could be living models of how self-splicing RNAs came to need a spliceosome. The introns’ U6-like element may supply the branch point and select the 5′ splice site without the minor spliceosome’s U11 or its counterpart U1, which the red alga *Cyanidioschyzon merolae* apparently lacks [8]. The U5 particle, essential even in the human minor spliceosome [9], might still use its protein Prp8 to brace the element, much as a protein stabilizes a group II intron’s fold [10]. An answer could show how much of the spliceosome exists only to find introns.

### Q2. Do ribosomal proteins L7 and S9 limit their own production by inhibiting their introns’ active sites?

End-product inhibition, familiar from metabolism, could extend to a splicing enzyme dedicated to one gene. The element occurs in *RPL7*, whose yeast counterpart represses its own splicing [11], and in *RPS9*, whose counterpart in fly cells alters its own splicing when overexpressed [3]. Surplus L7 or S9 might bind and refold the element, much as a signaling molecule regulates a self-splicing RNA [12] in *Clostridium difficile*. Finding that the element is also a sensor could explain why these introns keep it.

## Data sources

### D1. Dictyostelium RNA-seq projects

Raw *Dictyostelium discoideum* RNA-seq reads searched for lariat junctions of *CstF-64* and *RPL7* introns

- [PRJNA1175590](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175590)
- [PRJNA1474725](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1474725)
- [PRJNA659065](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA659065)
- [PRJNA1137275](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1137275)

### D2. Carrier genome assemblies

Genomes of *D. discoideum* AX4, *Basidiobolus meristosporus*, *Coemansia reversa*, *Mycoemilia scoparia*, and *Spiromyces aspiralis*

- [GCF_000004695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004695.1/)
- [GCA_000697375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000697375.1/)
- [GCA_002705745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002705745.1/)
- [GCA_027575805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027575805.1/)
- [GCA_027478575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027478575.1/)

### D3. Intron-bearing contigs

Contigs with element-bearing introns of *Rhizophagus*, *Phlyctochytrium*, *Vermamoeba*, *Paratrimastix*, *Basidiobolus*, and *Capsaspora*

- [NW_011887295.1](https://www.ncbi.nlm.nih.gov/nuccore/NW_011887295.1)
- [QZCD01000784.1](https://www.ncbi.nlm.nih.gov/nuccore/QZCD01000784.1)
- [JADGJI010000053.1](https://www.ncbi.nlm.nih.gov/nuccore/JADGJI010000053.1)
- [JAGUQM010000047.1](https://www.ncbi.nlm.nih.gov/nuccore/JAGUQM010000047.1)
- [JAPMOS010000060.1](https://www.ncbi.nlm.nih.gov/nuccore/JAPMOS010000060.1)
- [JNEO01002434.1](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01002434.1)
- [JNEO01018407.1](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01018407.1)
- [JNEO01000217.1](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01000217.1)
- [JNEO01002425.1](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01002425.1)
- [JNEO01017205.1](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01017205.1)
- [JNEO01004172.1](https://www.ncbi.nlm.nih.gov/nuccore/JNEO01004172.1)

### D4. Gut fungal assemblies

Nine Neocallimastigomycota genomes whose *CstF-64* intron element reads AGT in place of AGC

- [GCA_002104895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104895.1/)
- [GCA_027248405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248405.1/)
- [GCA_027248925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248925.1/)
- [GCA_016946835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016946835.1/)
- [GCA_050613775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050613775.1/)
- [GCA_000412615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000412615.1/)
- [GCA_002104945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104945.1/)
- [GCA_027248965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027248965.1/)
- [GCA_002157105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002157105.1/)

### D5. Lineages without the element

Assemblies of dictyostelid, glomeromycotan, and *Coemansia* lineages that lack the element, and of *Speleostelium*, which has it

- [GCA_013375695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013375695.1/)
- [GCA_015252635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015252635.1/)
- [GCA_900092235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900092235.1/)
- [GCA_003667305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003667305.1/)
- [GCA_910591765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591765.1/)
- [GCA_910591945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910591945.1/)
- [GCA_016748015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016748015.1/)
- [GCA_958449815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958449815.1/)
- [GCA_027579605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027579605.1/)
- [GCA_027575445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027575445.1/)
- [GCA_027577175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027577175.1/)

### D6. Rfam snRNA models

Covariance models of U4, U4atac, U6, U6atac, U11, and U12 small nuclear RNAs

- [RF00015](https://rfam.org/family/RF00015)
- [RF00618](https://rfam.org/family/RF00618)
- [RF00026](https://rfam.org/family/RF00026)
- [RF00619](https://rfam.org/family/RF00619)
- [RF00548](https://rfam.org/family/RF00548)
- [RF00007](https://rfam.org/family/RF00007)

## References

1. Vosseberg et al. 2023, Molecular Biology and Evolution. “Integrating Phylogenetics With Intron Positions Illuminates the Origin of the Complex Spliceosome.” Reconstructed a 145-protein LECA spliceosome whose core U2, U5, and U6 snRNAs, PRPF8, and introns derived from group II introns, with 13 minor-specific proteins. [Link](https://doi.org/10.1093/molbev/msad011)
2. Fica et al. 2014, Nature Structural & Molecular Biology. “Evidence for a group II intron–like catalytic triplex in the spliceosome.” Reported evidence that the spliceosome contains a catalytic triplex resembling that of group II self-splicing introns. [Link](https://doi.org/10.1038/nsmb.2815)
3. Plocik & Guthrie 2012, PLoS Genetics. “Diverse Forms of RPS9 Splicing Are Part of an Evolving Autoregulatory Circuit.” Intron deletions showed *RPS9A*/*RPS9B* cross-regulation, and conserved predicted intronic RNA structures, including a possible pseudoknot, were proposed, speculatively, as S9-binding autoregulatory elements. [Link](https://doi.org/10.1371/journal.pgen.1002620)
4. Li & Breaker 2017, BMC Genomics. “Identification of 15 candidate structured noncoding RNA motifs in fungi by comparative genomics.” The intronic *rpl7* motif (22 examples, 17 fungal species) sat in a spliced L7 pre-mRNA, making L7-binding splicing regulation only a hypothesis. [Link](https://doi.org/10.1186/s12864-017-4171-y)
5. Whelan et al. 2019, Genome Biology and Evolution. “Microsporidian Introns Retained against a Background of Genome Reduction: Characterization of an Unusual Set of Introns.” Long microsporidian introns share an internal region with a stem-loop and C/D-box-like motifs, possibly a divergent snoRNA. [Link](https://doi.org/10.1093/gbe/evy260)
6. Iyer et al. 2019, FEBS Letters. “*Giardia lamblia* Hsp90 pre‐mRNAs undergo self‐splicing to generate mature RNA in an in vitro trans‐splicing reaction.” Reported that two *Giardia lamblia* Hsp90 pre-mRNAs made in vitro were joined by trans-splicing without nuclear proteins. [Link](https://doi.org/10.1002/1873-3468.13324)
7. Gabunilas & Chanfreau 2016, PLoS Genetics. “Splicing-Mediated Autoregulation Modulates Rpl22p Expression in *Saccharomyces cerevisiae*.” Discussed regulatory stems in budding yeast that sequester the 5′ splice site, described for *RPL30* and predicted for *RPS14B*. [Link](https://doi.org/10.1371/journal.pgen.1005999)
8. Stark et al. 2015, Proceedings of the National Academy of Sciences. “Dramatically reduced spliceosome in Cyanidioschyzon merolae.” A search of the red alga *Cyanidioschyzon merolae* found no U1 snRNA or U1-associated proteins, suggesting that the alga may splice its few introns without the U1 particle. [Link](https://doi.org/10.1073/pnas.1416879112)
9. Tarn and Steitz 1996, Cell. “A Novel Spliceosome Containing U11, U12, and U5 snRNPs Excises a Minor Class (AT–AC) Intron In Vitro.” In a human (HeLa) in vitro system, U11, U12, and U5 particles assembled on a pre-mRNA with a minor-class intron, and blocking U12 or U5 inhibited its splicing. [Link](https://doi.org/10.1016/s0092-8674%2800%2981057-0)
10. Lambowitz and Zimmerly 2010, Cold Spring Harbor Perspectives in Biology. “Group II Introns: Mobile Ribozymes that Invade DNA.” A review described how self-splicing group II introns encode a reverse transcriptase that stabilizes their catalytically active RNA structure. [Link](https://doi.org/10.1101/cshperspect.a003616)
11. Granas et al. 2025, Nucleic Acids Research. “Autoregulation of RPL7B by inhibition of a structural splicing enhancer.” In yeast, excess Rpl7 protein bound a conserved structure in the first *RPL7B* intron, eliminating an alternative enhancer structure and repressing splicing. [Link](https://doi.org/10.1093/nar/gkaf739)
12. Lee et al. 2010, Science. “An Allosteric Self-Splicing Ribozyme Triggered by a Bacterial Second Messenger.” In *Clostridium difficile*, binding of cyclic di-GMP to a riboswitch favored a conformation of a group I ribozyme that promoted self-splicing in the presence of GTP. [Link](https://doi.org/10.1126/science.1190713)

## Related conjectures

- [122. Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns](../../03-splicing/122-a-candidate-third-spliceosome/conjecture.md)
- [113. The parasitic worm *Neoechinorhynchus agilis* may remove hairpin-forming introns from its mRNAs without the spliceosome](../../03-splicing/113-hairpin-introns-in-a-parasitic-worm/conjecture.md)
- [150. Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons](../../03-splicing/150-group-i-intron-like-elements-outside-ribosomal/conjecture.md)
- [138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome](../../06-mobile-dna/138-candidate-intron-in-viral-rna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/175

---
id: 93
title: "Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "DNA/RNA binding", "Organelles and symbiosis", "RNA editing and modification", "DNA-binding and RNA-binding proteins", "Repeat proteins", "Mitochondria", "Nucleases", "Protists", "Protein–nucleic acid recognition", "insertion editing", "helical repeat proteins", "testate amoebae", "Arcella intermedia and uncultured arcellinid relatives", "Microbes", "Genes and RNA", "Proteins", "Genomes", "RNA reads", "DNA reads"]
related: [84, 142, 51, 174]
version: 1
released_at: "2026-12-17T16:19:47Z"
source: "https://conjectures.claude.com/genome-gazing/93"
---

# 93. Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA

## Teaser

A minority of these proteins are predicted to target the sequence 16–18 nucleotides upstream of sites where mitochondrial RNA gains an extra adenosine.

## Significance if true

Slime molds and some amoebae edit mitochondrial RNA by inserting nucleotides, but how they find the right sites without guide RNAs is unknown. Plants solve this problem for C-to-U editing with pentatricopeptide repeat (PPR) proteins, whose helical repeats mark each site by binding at a fixed distance upstream. If the conjecture is correct, a different, nuclease-linked family of helical-repeat proteins would likewise mark some insertion sites in the amoeba *Arcella intermedia*. Distinct kinds of RNA editing would thus share a strategy for finding some of their sites.

## Summary

PPR proteins have been suggested as editing factors in the slime mold *Physarum* [1]. Testate (shelled) amoebae also show signs of mitochondrial editing [2][3], as inferred for *A. intermedia* itself [4], but in these amoebae the proteins involved are unknown. RNA-seq data from *A. intermedia* now reveal candidate proteins that contain arrays of 15-residue helices, often linked to a nuclease-like domain (Fig. 1a). A recognition code trained on phage nucleases predicts the nucleotide sequence that each array would bind. For 8 of 90 arrays, the best match to this sequence lies 16–18 nucleotides upstream of a site where editing doubles an adenosine, whereas scrambled arrays give only about one such match (Fig. 1b). In pooled data from five uncultured relatives, the unchanged code likewise matches arrays to sequences upstream of editing sites. Some of the nuclease-linked proteins may thus mark a small subset of editing sites in *A. intermedia* (since identified as *A. uspiensis*) by recognizing sequences 16–18 nucleotides upstream, much as PPR proteins mark sites in plants [5] (Fig. 1a).

![A plant PPR protein binds RNA upstream of a C that becomes U, and an amoeba helical-repeat array with a nuclease-like domain may bind 16–18 nucleotides upstream of an A that editing doubles, above bars showing 8 of 90 arrays matching there against about one in each of two controls, and a match above the support threshold in five pooled relatives but not in Cyclopyxis.](figures/figure.svg)

**Fig. 1.** Helical-repeat proteins, often nuclease-linked, may mark some mitochondrial RNA editing sites in the shelled amoeba *Arcella intermedia*. (a) Plant pentatricopeptide repeat (PPR) proteins mark C-to-U sites by binding upstream. *Arcella* repeat arrays may likewise bind mitochondrial DNA or RNA 16–18 nucleotides (nt) upstream of adenosine insertions. Dashes indicate untested proposals, and repeat numbers and spacing are illustrative. (b) A recognition code predicts each array’s target sequence. For 8 of 90 arrays, the target matches best in this window, which was fitted to this species. Controls that substitute unedited sites or scramble the arrays each give about one match. A second-scorer test pooling all four inserted nucleotides was significant at this window (*P* < 0.001). (c) Bars show how well targets predicted by the unchanged code match upstream of editing sites, compared with control sites shifted in position. The match exceeds the support threshold (z = 3) at inferred sites in five pooled relatives (z = 7.7) but, against expectation, not in the amoeba *Cyclopyxis* (z = 1.4).

## Outcome

_None._

## Evidence

### E1. DNA and RNA reads from *A. intermedia* reveal hundreds of mitochondrial editing sites and a family of helix-array proteins, many with a nuclease motif.

A comparison of RNA-seq reads from *A. intermedia* cultures with DNA reads from environmental samples confirmed 408 mitochondrial editing sites, at which a nucleotide that is single in the genome is doubled in the transcript. Nearly all RNA reads had the doubled form (144,127 occurrences, compared with 325 of the single form), whereas nearly all reads in one DNA run had the single form (Fig. 2a). The DNA reads also suggested a break in the template strand at most sites (367 of 408), because reads from this strand repeatedly started on the nucleotide that is doubled. The same rule suggested no breaks four and five nucleotides away, but it did suggest a break at 11 of 40 listed sites that RNA showed to be unedited. The RNA data, in turn, yielded candidate proteins for marking the sites: transcriptome assemblies from three sequencing projects contained about 120 genes, presumed to be nuclear, that encode arrays of 15-residue helices. Although most of these genes were only partly assembled, at least 70 of the 116 proteins examined had a nuclease motif, and at least 20 had a ligase motif (Fig. 2b). Many of the arrays are thus linked to a nuclease-like domain, an arrangement already known from another helical-repeat family, the RAP proteins [6].

![A strand with one A in DNA and two in RNA stands above bars of 325 single and 144,127 doubled occurrences in RNA, beside a protein drawing above bars counting at least 70 of 116 helix-array proteins with a nuclease motif and at least 20 with a ligase motif.](figures/ev-family-chart.svg)

**Fig. 2.** Reads from the amoeba *Arcella intermedia* reveal 408 mitochondrial RNA editing sites and a family of helix-array proteins. (a) Editing doubles a nucleotide (adenosine in this example). Bars count single (325) and doubled (144,127) forms in RNA reads across sites. In the control (one DNA sequencing run), nearly all reads had the single form. (b) Helix-array proteins contain repeated 15-residue helices, often linked to a nuclease-like domain. Bars count proteins with a nuclease motif (70) or ligase motif (20) among 116 examined. These counts are minimums because most of the genes were only partly assembled.

**Limitations.** Polymerase pausing or template-associated factors [7], rather than the helix-array proteins, could select editing sites. Inferred DNA breaks occur even at G and C sites, where the proteins’ predicted targets match only at chance levels.

- **Data:** SRA environmental DNA; SRA culture RNA-seq; Metagenome-assembled genomes
- **Inputs:** *A. intermedia* culture RNA (SRR8447379, SRR8447378, SRR5396453, SRR8447778) and environmental DNA (SRR30507790, SRR14932599), the 408 confirmed sites (147 A, 185 U, 40 C, and 36 G), 116 proteins from this species, and 1,025 proteins from the uncultured relatives. The amoeba sequenced as *A. intermedia* has since been identified as *A. uspiensis*, the label given to run SRR5396453 [8].
- **Method:** A site was counted as confirmed if at least two RNA reads covered it and the doubled form outnumbered the single form. In one DNA run, both forms were counted at 587 listed sites, confirmed or not. A break was inferred where at least four DNA reads started at positions −1 and −2. Proteins were searched for the nuclease motif E[LMIVF]D[IVL] or [ALIV][FILVM]E[YF][QNHD]G. The three cleavage tests were specified in advance.
- **Outputs:** Counts of doubled forms, single forms, and template-strand read starts at each site, and presence of the nuclease motif in each protein.

### E2. In scans of mitochondrial sequence, a recognition code matches a minority of these arrays to positions 16–18 nt upstream of sites where editing doubles an A.

The target sequence of each helix array was predicted with a recognition code, a network model that was trained on phage nucleases and assigns three nucleotides to each helix. Matches to each target were then sought around *A. intermedia* editing sites. For 8 of 90 arrays, the best match lay in a window 16–18 nt upstream of a confirmed doubled-A site, whereas scrambled arrays gave only about one such placement, as did matched unedited sites (1.0). When each array’s top four matches were counted, there were 15 placements, compared with 4.3 at unedited sites with a similar sequence context (Fig. 3a). This excess persisted at known doubled-A sites that were confirmed in further sequencing runs, and it extended to 129 additional doubled-A sites. A separate analysis of 106 arrays scored how well the targets as a whole fit the sequences upstream of editing sites. By this measure of fit, the real code outperformed 240 scrambled codes, and *A. intermedia* arrays outperformed seven sets of foreign arrays. However, another count, which covered doubled U, G, and C as well as doubled A, found placements at only 30 of 534 editing sites (Fig. 3b). The code thus points to a small subset of sites and leaves most unexplained.

![Below a drawing of a helix array’s predicted target 16–18 nt upstream of a doubled A, columns show 8 best and 15 top-four matches against 1.0 and 4.3 at unedited sites, and a second panel shows that only 8 of 90 arrays and 30 of 534 editing sites are matched.](figures/ev-placement-chart.svg)

**Fig. 3.** A recognition code predicts targets of *Arcella intermedia* helix arrays, a minority of which match 16–18 nt upstream of mitochondrial sites where editing doubles an A. This window was fitted to this species. (a) Best matches in this window number 8 at doubled-A sites, compared with 1.0 at unedited control sites, which have similar sequence context. Counting each array’s top four matches gives 15, compared with 4.3. (b) Only 8 of 90 arrays match best in this window, and 30 of 534 editing sites (doubled A, U, G or C) have a top-four match.

**Limitations.** The excess matches could reflect overfitting, because the window and doubled-A focus were tuned to *A. intermedia*. Predicted targets did not significantly fit editing sites across all four nucleotides in a blinded analysis (*P* = 0.13).

- **Data:** SRA culture RNA-seq; IMG/VR phage loci; Environmental metagenome assemblies
- **Inputs:** 90–91 helix arrays (106 in the measure of fit, 167 in one pooled analysis) from *A. intermedia* culture RNA (SRR8447379, SRR8447378, SRR5396453, SRR8447778). Editing sites, including the 408 confirmed sites and 129 additional doubled-A sites (median of 5 reads per site). For one analysis, a 62.7-kb mitochondrial genome from SRR38145046. Training data drawn from 38,012 phage nuclease loci (24,458 from IMG/VR and 13,554 from environmental assemblies).
- **Method:** A custom program averaged four networks that were fixed before testing. Ninety arrays, each with at least five helices and a 20–33-residue linker, were scored at 48,307 same-strand positions within 200 nt of listed sites. For the top-four comparison, unedited sites were matched for upstream nucleotide and codon frame. Known sites that were confirmed in 386 further public runs were scored with the unchanged code. A separate program scored 91 arrays at the 129 additional sites, with the code and window specified in advance. The count across 534 sites used top-four placements. The window, doubled-A class, array-to-site alignment, and top-four rule were exploratory, as was the scoring in one pooled analysis.
- **Outputs:** The best and top-four positions of each array, observed and expected placements in the window for each doubled nucleotide, and z scores against the controls.

### E3. In pooled metagenome assemblies of five uncultured relatives from one clade, the unchanged code again matches arrays to sequences upstream of editing sites.

For a test outside *A. intermedia*, the recognition code and the 16–18-nt window were applied unchanged to 421 helix-array proteins from five uncultured relatives. In an approximate *cox1* tree, these amoebae form a clade beside the described Arcellinida, the testate amoebae that include *Arcella*. All five were selected for having an unambiguous mitochondrial genome with apparent breaks on one strand, from which editing sites were inferred. In the pooled data, the fit between predicted targets and the sequences upstream of these sites was better than for any of 198 control lists of shifted sites (z = 7.7; Figs. 1c, 4). If the fit reflected only a motif common to all sites, it would survive the swapping of helices between proteins. Instead, the real proteins outscored helix-swapped controls (z = 8.5; Fig. 4), so the fit depends on the combination of helices in each protein. Moreover, the result did not rest on the strongest genome, because the other four together still gave a z score of about 5.8. When the upstream distance was free to vary, the best fit (z = 11.2) lay 2 nt closer to the sites than in *A. intermedia*. The pooled results thus support a similar upstream placement of helix arrays in this clade.

![Beside drawings of the two controls, bars show five pooled relatives scoring z = 7.7 against shifted sites (about 5.8 without the strongest genome) and 8.5 against swapped helices, all above the support threshold of 3.](figures/ev-relatives-chart.svg)

**Fig. 4.** Targets predicted for helix arrays by the unchanged recognition code match sequences 16–18 nucleotides upstream of inferred RNA editing sites in five pooled, uncultured relatives of *Arcella intermedia*. Bars give this fit as z scores against each control. At top, real sites outscore the shifted control, 198 lists of displaced sites (z = 7.7, or about 5.8 without the highest-scoring genome). Below, real arrays outscore the swapped control, in which helices are exchanged between proteins (z = 8.5). All three scores exceed the threshold for support (z = 3).

**Limitations.** The pooled fit could be pseudoreplicated, because the five relatives share sites and arrays by descent. Two tests found no fit in *A. vulgaris*, which shares at least half its editing sites with *A. intermedia*.

- **Data:** SRA metagenome runs; SRA arcellinid RNA-seq
- **Inputs:** 421 proteins and 815 sites, inferred from template-strand DNA read starts, from the five relatives (lead runs SRR26590653, SRR35066829, SRR22746140, SRR37794294, SRR11830844), some with genes pooled from two to six runs. *Cyclopyxis impressa* (SRR8447779; 96 arrays and 338 sites on 29 kb), *A. vulgaris* (46 arrays and 598 sites, or 602 DNA-confirmed sites in the second test) and a third *Arcella* (SRR33745826; 29 arrays and 98 sites).
- **Method:** A custom program scored the five relatives and *Cyclopyxis* with the code, window and array-to-site alignment used for *A. intermedia*, against 198 shifted site lists and swaps of helices at the same array position. Under thresholds specified in advance, support required z ≥ 3 against both controls and a score above every shifted list, and rejection required z below 2 with at least 80% power (estimated from 200 draws). The test of whether different genes match different sites was also specified in advance. The four weaker genomes were combined by Stouffer’s method. The other species and the partial site lists were scored in separate analyses.
- **Outputs:** The z score against each control, for each genome and for the pooled relatives, and the distance from the editing site that gave the best fit.

### E4. In nine environmental genomes from this clade, a retrained code pinpoints an observed or inferred editing site for about one helix-array protein in seven.

The recognition code was also assessed protein by protein in nine genomes of the uncultured clade, including those of four of the five relatives. The code was first retrained on the 1,025 helix-array proteins assigned to these genomes together with those of the fifth relative, *A. intermedia*, *A. vulgaris*, and *Netzelia*, with the lineage to be tested always left out. For 149 of the proteins, the best match then pointed exactly to a doubled-A site (137 distinct sites in all; Fig. 5). Such exact predictions were far rarer when helices were swapped between proteins (16.2 predictions on average) or when the sites were replaced by positions with a similar sequence context (12–16 predictions; Fig. 5). These controls argue against base composition or a shared motif as the explanation in this clade. Alternatively, the retrained code could have memorized protein–site pairs that related lineages inherited. However, most of the exact predictions (136 of 149) came from the 990 proteins without an identical helix in another lineage. Moreover, the total did not fall when whole gene families were left out of training (166 predictions). Even without retraining, the phage-trained code made 79 exact predictions, compared with 10.8 with helix swaps. Together, these three results argue against memorization.

![In a bar chart with each case drawn beside its row, real helix arrays give a long bar of 149 exact predictions, split into observed and inferred editing sites, while swapped helices (16.2) and similar-context positions (12 to 16) give short ones.](figures/ev-refit-chart.svg)

**Fig. 5.** In an exploratory test, a retrained recognition code, which predicts the sequence each helix array would bind, pinpoints an editing site for 149 of 1,025 helix-array proteins from uncultured amoebae. Bars count proteins whose best-matching sequence points exactly to a site where editing doubles an adenosine, or to a control position. Among real arrays (top), 89 point to sites observed in reads and 60 to sites inferred from alignments. In the controls, helices were swapped between proteins (middle, 16.2 proteins averaged over ten draws) or sites were replaced by positions with similar sequence context (bottom, 12–16 proteins).

**Limitations.** Retraining can itself create matches, although this cannot explain the phage-trained code’s excess. Helix-array genes were tied to mitochondrial genomes only by co-occurrence in samples, and just 174 of 1,025 were assembled far enough to include nuclease motifs.

- **Data:** Metagenome-assembled genomes; SRA/ENA metagenome runs
- **Inputs:** 1,025 helix-array proteins and lists of doubled-A sites from nine metagenome-assembled genomes of one clade. Lead runs are among ERR15371723, SRR22388220, SRR31947664, SRR28154514, SRR22372508 and those of the five relatives.
- **Method:** A custom program retrained the code, leaving out one lineage at a time. Controls were ten draws in which helices of the same length and array position were swapped among each genome’s proteins, positions matched for sequence context, and the chance expectation. To leave out whole gene families, reciprocal best hits with at least 62% identity were kept in the same cross-validation fold. A threshold for success was not specified in advance.
- **Outputs:** Each protein’s best-matching position, whether it pointed to an editing site, and the number of exact predictions for each code and control.

## Validation

_None._

## Follow-ups

*If nuclease-linked helical-repeat proteins mark some sites of insertional RNA editing in Arcella intermedia…*

### Q1. Do the repeat proteins nick mitochondrial DNA so that RNA polymerase copies one nucleotide twice?

Editing factors typically bind the transcript, but some might change an RNA by cutting its DNA template. Most *A. intermedia* editing sites show apparent template-strand breaks, some perhaps made by these nuclease-linked proteins, much as engineered nucleases can nick human mitochondrial DNA [9]. Mitochondria of some slime molds add extra nucleotides during transcription [10], and in *Arcella* a nick might make the polymerase slip back one position. DNA breaks, usually counted as damage, could then prove necessary for reading some genes correctly.

### Q2. Do the proteins lock in editing by marking a site even after mutation corrects the gene?

The persistence of RNA editing is puzzling, because simple mutations could make it unnecessary. Mustard-family plants have repeatedly lost chloroplast editing sites [11] through mutations that correct the gene, leaving nothing to edit. But a corrected *Arcella* gene would retain the target adenosine, which a protein might keep marking by position, much as a phage T4 nuclease can cut at a fixed distance [12]. Doubling that adenosine would now cause a frameshift, so the proteins could preserve the defects that make them necessary.

## Data sources

### D1. *A. intermedia* RNA

Culture RNA-seq runs filed as *Arcella intermedia*, a culture since identified as *A. uspiensis* [8], used to call editing sites and assemble helix-array genes

- [SRR8447379](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447379)
- [SRR8447378](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447378)
- [SRR5396453](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5396453)
- [SRR8447778](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447778)

### D2. *A. intermedia* DNA

Metagenome runs used for read starts and nuclear coverage of the genes

- [SRR30507790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30507790)
- [SRR14932599](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14932599)

### D3. Mitochondrial genome source

Activated-sludge metagenome yielding the 62.7-kb *A. intermedia* mitochondrial genome

- [SRR38145046](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38145046)

### D4. Uncultured relatives

Metagenome runs behind genomes of uncultured arcellinid relatives in one clade

- [SRR26590653](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26590653)
- [SRR35066829](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35066829)
- [SRR22746140](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22746140)
- [SRR37794294](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37794294)
- [SRR11830844](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11830844)
- [ERR15371723](https://www.ebi.ac.uk/ena/browser/view/ERR15371723)
- [SRR22388220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388220)
- [SRR31947664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31947664)
- [SRR28154514](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28154514)
- [SRR22372508](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22372508)
- [SRR22388035](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388035)
- [SRR22387785](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22387785)

### D5. Comparison arcellinids

Runs of *Cyclopyxis impressa* and a third *Arcella* scored with the unchanged code

- [SRR8447779](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8447779)
- [SRR33745826](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33745826)

### D6. Phage nuclease loci

Phage nuclease sequences from IMG/VR and environmental assemblies used to train the code

## References

1. Schaap et al. 2015, Genome Biology and Evolution. “The *Physarum polycephalum* Genome Reveals Extensive Use of Prokaryotic Two-Component and Metazoan-Type Tyrosine Kinase Signaling.” The *Physarum polycephalum* genome encoded about 100 PPR proteins, 16 with plant-like DYW deaminase domains, which were speculated to participate in its extensive mitochondrial RNA editing. [Link](https://doi.org/10.1093/gbe/evv237)
2. Oliverio et al. 2015, Royal Society Open Science. “Are microbes fundamentally different than macroorganisms? Convergence and a possible case for neutral phenotypic evolution in testate amoeba (Amoebozoa: Arcellinida).” COI sequences from hyalosphenid testate amoebae showed clade-consistent single-nucleotide gaps at seven sites, mostly C or T, suggesting possible mitochondrial RNA editing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4807447/)
3. González-Miguéns et al. 2022, Molecular Phylogenetics and Evolution. “Deconstructing *Difflugia*: The tangled evolution of lobose testate amoebae shells (Amoebozoa: Arcellinida) illustrates the importance of convergent evolution in protist phylogeny.” Compared DNA with cDNA of testate amoeba *cox1* and reported removal of single nucleotides. [Link](https://www.sciencedirect.com/science/article/pii/S1055790322001701)
4. Blandenier et al. 2017, European Journal of Protistology. “NAD9/NAD7 (mitochondrial nicotinamide adenine dinucleotide dehydrogenase gene)—A new “Holy Grail” phylogenetic and DNA-barcoding marker for Arcellinida (Amoebozoa)?” Sequenced the mitochondrial *nad9*/*nad7* region of testate amoebae and proposed RNA editing by nucleotide addition. [Link](https://doi.org/10.1016/j.ejop.2016.12.002)
5. Barkan et al. 2012, PLoS Genetics. “A Combinatorial Amino Acid Code for RNA Recognition by Pentatricopeptide Repeat Proteins.” Inferred a two-amino-acid PPR recognition code and showed editing factors align upstream of edited cytidines with their C-terminal motif at a fixed distance (−4). [Link](https://doi.org/10.1371/journal.pgen.1002910)
6. Hollin et al. 2021, Microbial Genomics. “Identification and phylogenetic analysis of RNA binding domain abundant in apicomplexans or RAP proteins.” A screen of 83 proteomes found RAP proteins pairing variable N-terminal helical repeats with a C-terminal endonuclease-like RAP domain, mostly predicted organelle-targeted in apicomplexans. [Link](https://doi.org/10.1099/mgen.0.000541)
7. Byrne & Gott 2002, RNA. “Cotranscriptional editing of *Physarum* mitochondrial RNA requires local features of the native template.” Chimeric templates from rearranged mitochondrial transcription complexes were edited at natural sites while deproteinized exogenous DNA was not, implicating template-associated factors in *Physarum* editing. [Link](https://doi.org/10.1017/s1355838202024081)
8. Porfirio-Sousa et al. 2026, BMC Genomics. “CSI-SSU: phylogenetic contamination screening of genomic datasets, demonstrated on The Protist 10,000 Genomes (P10K) Project.” Presented a tool that screens eukaryotic genomic assemblies for contamination by phylogenetic placement, and labeled the RNA run SRR5396453 as *Arcella uspiensis*. [Link](https://doi.org/10.1186/s12864-026-12977-4)
9. Yi et al. 2023, Nature Biotechnology. “Strand-selective base editing of human mitochondrial DNA using mitoBEs.” Programmable TALE proteins fused to a nicking enzyme, together with a deaminase, changed bases in human mitochondrial DNA, with changes more often retained on the unnicked strand. [Link](https://doi.org/10.1038/s41587-023-01791-y)
10. Sarcar and Miller 2018, Scientific Reports. “A specific, promoter-independent activity of T7 RNA polymerase suggests a general model for DNA/RNA editing in single subunit RNA Polymerases.” Myxomycete mitochondrial RNA polymerase was described as adding untemplated nucleotides during transcription, and the related phage T7 polymerase added specific nucleotides to recessed 3′ ends in vitro. [Link](https://doi.org/10.1038/s41598-018-32231-6)
11. Hayes et al. 2012, BMC Evolutionary Biology. “Molecular evolution of pentatricopeptide repeat genes reveals truncation in species lacking an editing target and structural domains under distinct selective pressures.” In a study of six chloroplast editing sites in Brassicaceae, some were lost several times independently, frequently because a genomic T replaced the edited C. [Link](https://doi.org/10.1186/1471-2148-12-66)
12. Dean et al. 2002, Proceedings of the National Academy of Sciences. “Zinc finger as distance determinant in the flexible linker of intron endonuclease I-TevI.” Phage T4 endonuclease I-TevI used both sequence and distance to place its cut, and defaulted to a fixed distance when its cleavage site was shifted out of range. [Link](https://doi.org/10.1073/pnas.082253699)

## Related conjectures

- [84. Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA](../../02-gene-editors/084-repeat-proteins-and-rnadna-differences/conjecture.md)
- [142. A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing](../../02-gene-editors/142-candidate-mitochondrial-rna-editors/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [174. Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae](../../02-gene-editors/174-g-to-c-rna-editing-in-coral-algae/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/93

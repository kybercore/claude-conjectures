---
id: 6
title: "Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Phages", "DNA modification", "DNA/RNA binding", "Freshwater", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Modified bases", "Repeat proteins", "DNA-binding proteins", "Microbiology", "Epigenetics", "DNA methylation", "bacteriophages", "nanopore sequencing", "Tailed phages and prophages in metagenomes", "Microbes", "Proteins", "Genes and RNA", "DNA reads", "Genomes", "Protein databases"]
related: [98, 126, 56, 51]
version: 7
released_at: "2026-12-17T16:18:43Z"
source: "https://conjectures.claude.com/genome-gazing/6"
---

# 6. Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages

## Teaser

Four residues of one repeat predict a four-base motif that shows signs of modification in native phage DNA but not in PCR-amplified DNA.

## Significance if true

DNA methyltransferases add methyl groups to specific target sequences, which they usually recognize through one folded domain. If the conjecture is correct, a short protein repeat in some phage enzymes related to the bacterial methyltransferase Dam would instead specify the target, with one amino acid for each base. This code would make an enzyme’s methylation sites partly predictable from the sequence of its gene. Phages could also evolve a new methylation target by changing a single amino acid.

## Summary

Some phage methyltransferases recognize several DNA sequences, using a whole domain for each [1][2]. Yet specificity can depend on just one or two residues, as in MmeI-like endonucleases [3], TAL effector repeats [4], and phage T4 Dam [5]. Metagenome sequences now reveal phages whose Dam-related methyltransferases contain an array of 14-residue repeats, and four variable residues in each repeat predict a four-base DNA motif (Fig. 1a). In nanopore reads of these phages, the predicted motifs had an excess of uncertain (low-quality) base calls, a possible sign of methylation that was clearest for the second-last repeat. At matched read quality, this repeat’s motifs had 2.42 times the expected number of uncertain calls in native DNA, compared with 0.91 times in PCR-amplified river DNA, which lacks methylation (Fig. 1b). Comparisons of related phages in one sludge reactor also linked individual residues to individual bases. The variable residues, chiefly those of the second-last repeat, may thus specify which motifs these enzymes methylate.

![Bacterial Dam recognizes its DNA target with one folded domain, whereas four residues of a phage enzyme’s repeat each point to one base, so that one changed residue would give a new motif, above bars showing excess uncertain nanopore calls at predicted motifs in native but not PCR-amplified DNA and more uncertain calls in phages with a matching repeat than in relatives without one.](figures/figure.svg)

**Fig. 1.** Short repeats may specify which DNA motifs some phage methyltransferases methylate. (a) Whereas the bacterial methyltransferase Dam recognizes its motif through one folded domain, four variable residues of a phage repeat each predict one base, so one substitution could change the motif. Dashes mark proposed features. (b) Uncertain nanopore base calls, an indirect sign of possible methylation, are counted at motifs predicted by the second-last repeat. Native phage DNA has 2.42 times the expected number, compared with 0.91 in unmethylated, PCR-amplified DNA from separate samples matched for read quality. Error bars show 95% intervals, and n counts molecules. (c) In one sludge reactor, phages whose repeat predicts a motif are compared at shared sites with control relatives lacking such a repeat. For three of seven residue–base pairings, observed-to-expected ratios of uncertain calls are 1.32 compared with 0.49 (Asp with C), 1.32 compared with 0.53 (Leu with A), and 1.58 compared with 0.55 (Arg with G), although the Arg pairing was inconsistent across datasets.

## Outcome

_None._

## Evidence

### E1. Metagenome and genome sequences reveal a family of Dam-related methyltransferases, mainly in tailed phages and prophages, whose 14-residue repeats predict four-base DNA motifs.

Genes of this family were found on 558 contigs in nanopore data from about 150 metagenomes. Of the family’s 928 best matches in the GTDB and IMG/VR genome databases, 839 came from tailed phages. These searches also found the family in prophages of many bacterial phyla, but not in giant viruses or eukaryotes. Most of these enzymes have an array of two to eight repeats (about a third of related genes have only one), predicted to lie where Dam has its DNA-recognition loop. The repeats are nearly identical, apart from a few variable residues (x in the consensus x-x-x-P-H-L-G-x-A-G-x-G-V-N). In 156 phages, these residues were compared with the four-base DNA motifs that showed possible signs of methylation in nanopore reads. The comparison yielded a repeat code, in which residues 8, 11, 3, and 2 of a repeat correspond, in order, to motif positions 1–4 (Fig. 1a). One repeat thus predicts a whole motif, and an enzyme can have several predicted motifs, such as GGAC and CCAC for the enzyme in the bacterium *Rhodanobacter caeni*. Earlier studies linked other Dam-related enzymes to four-base motifs in lactococcal phages [6] and surveyed methylation in gut phages [7], but neither described such a code.

**Limitations.** Sequence alone does not establish DNA recognition, because other phage methyltransferases reportedly contain silent recognition domains [8]. The repeat code matched fewer motif bases than expected in further phages, and five other predictions failed.

- **Data:** Repeat-bearing methylase proteins (D5); GTDB; IMG/VR
- **Inputs:** Contigs from nanopore sequencing of native DNA in about 150 metagenomes, 496 genes of the family from a separate search, the 928 best matches in GTDB and IMG/VR, and 51,332 INPHARED phage genomes. Example proteins come from the cultured bacteria *Rhodanobacter caeni* (GAA0260457), *Corynebacterium urealyticum* (WOH94956), and *M. abscessus* (EIU48433), and from a fosmid clone (AGC72750).
- **Method:** Nanopore reads were screened, independently of any gene, for motifs with excess uncertain (low-quality) base calls, and these motifs were then linked to the methyltransferase. Homology searches collected further Dam-related genes, whose repeats and variable residues were counted with custom programs. The best database matches defined the taxonomic range.
- **Outputs:** The size and taxonomic range of the family, and the number and residue composition of the repeats in each gene.

### E2. Nanopore metagenome reads of these phages have an excess of uncertain base calls at the predicted motifs, particularly those of the second-last repeat.

Because methylation disturbs nanopore base calling, uncertain (low-quality) base calls were counted at the motifs predicted for each phage (Fig. 2a). In one sludge reactor, predicted adenine motifs (those with A at position 3, the proposed site of methylation) had more uncertain calls than expected from background reads. The excess was largest for the second-last repeat, whose motifs had 1.59 times the expected number, compared with 0.93 times for unpredicted control motifs (Fig. 2b). More than one repeat may nevertheless be active, because the motifs of both the second-last and third-last repeats had an excess in 80 of 268 DNA molecules encoding at least three repeats. The repeat code was also tested on held-out data, which had not been used to derive it. In held-out phages, an excess appeared at 31 of 63 adenine motifs predicted by the second-last repeat, but at only 17 of 351 unpredicted motifs. Similarly, across 47 held-out sequencing runs, predicted motifs had 1.47 times the expected number of uncertain calls, compared with 1.03 times for unpredicted motifs (Fig. 2b). Shuffling the motif assignments 2,000 times never reproduced this result. The link between repeats and motifs thus extends beyond the data in which it was discovered.

![A drawing links an enzyme repeat to a possibly methylated DNA motif and an uncertain nanopore call, and horizontal bars show more uncertain calls than expected at predicted motifs, most for the second-last repeat, while unpredicted motifs stay near the expected number in one reactor and in 47 held-out runs.](figures/ev-positions-chart.svg)

**Fig. 2.** Phage nanopore reads have excess uncertain base calls at motifs predicted from methyltransferase repeats. (a) Adenine methylation within a motif may cause uncertain calls. N marks other predicted bases. (b) In one sludge reactor, adenine motifs of the third-last, second-last, and last repeats had 1.32, 1.59, and 1.20 times the uncertain calls expected from background reads, which lack the methyltransferase gene. Unpredicted control motifs, which differ from predicted motifs by one base, gave 0.93. In 47 held-out runs, which were not used to derive the prediction rules, predicted motifs gave 1.47, compared with 1.03 for unpredicted control motifs.

**Limitations.** Uncertain calls could reflect sequence-dependent basecaller error rather than methylation. Unpredicted motifs with A replacing the first or second predicted base also had an excess (1.23–1.47 times expected), though less when compared with relatives at shared sites.

- **Data:** Sludge reactor nanopore runs (D1); Other nanopore metagenome runs (D2); PacBio HiFi runs (D4)
- **Inputs:** The main dataset of 38 runs comprised three nanopore runs from the reactor (SRR38976556, SRR38976579, SRR38976599), two further reactor runs (SRR38976589, SRR38976561), two HiFi runs (ERR14064713, SRR40028261), and 31 nanopore runs from at least ten other projects, which sampled environments such as lakes, rivers, and compost. The code was tested separately in 63 held-out phages, 47 held-out runs (73 phage groups, 45 of them from one project), 201 phages from newer HiFi runs, and 38 HiFi runs in which known methylated motifs had an excess.
- **Method:** Motif discovery was exploratory, and each motif was predicted from four residues of a repeat. In the main dataset, the repeats were masked together with 120–150 nucleotides of flanking DNA. Custom programs then identified uncertain calls by their SRA quality values and counted them in five-nucleotide windows. Expected numbers were estimated from 7-mers in reads that lack the gene and were scaled to each molecule. The ratios given for an unpredicted A at position 1 or 2 omit repeats whose corresponding residue is Arg or Met. Molecules formed a phage group if they had the same repeat residues and clustered by sequence outside the repeats (at least 45% of sampled 15-mers shared). Different scoring rules applied to the held-out phages, held-out runs, and newer HiFi runs.
- **Outputs:** Ratios of observed to expected uncertain calls for each repeat position and motif, and counts of the motifs and molecules with an excess.

### E3. Nanopore reads show this excess of uncertain calls in native phage DNA but not in unmethylated, PCR-amplified phage DNA from rivers.

Native phage DNA was compared with DNA amplified by PCR, which copies a sequence but not its methylation. An excess of uncertain base calls should therefore disappear on amplification if it reflects methylation, but persist if it reflects sequence-dependent basecaller error. In a first comparison, predicted motifs had an excess in native DNA from lake, river, and compost samples, but not in amplified DNA from one river (observed-to-expected ratios of 1.44 compared with 1.01 for all repeats together, and 1.52 compared with 0.93 for the second-last repeat alone). A second comparison matched read quality between native DNA (63 phage lineages) and amplified river DNA (92 lineages). In the native DNA, motifs of the second-last repeat had 2.42 times the expected number of uncertain calls (95% interval 2.11–2.81; Fig. 3). In the amplified DNA, by contrast, they had only 0.91 times the expected number (0.81–1.02). This difference did not extend to unpredicted motifs, which stayed at the expected level in both native and amplified DNA (observed-to-expected ratios of 1.00 and 0.98). Without quality matching, the difference at predicted motifs narrowed but persisted (ratios of 1.82 and 0.98). Together, these comparisons support a base modification as the cause of the excess.

![Bars show 2.42 times the expected uncertain calls at predicted motifs in native phage DNA against 0.91 in PCR-amplified DNA, while unpredicted control motifs are at 1.00 (set by the normalization) and 0.98, respectively.](figures/ev-amplified-chart.svg)

**Fig. 3.** Excess uncertain nanopore calls in native phage DNA support a base modification. Native DNA, whose methylation is proposed but not directly measured, is compared with PCR-amplified river DNA, an unmethylated control from separate samples. Bars show uncertain calls relative to the expected number, at matched read quality. At motifs predicted from the phage methyltransferase’s second-last repeat, this ratio is 2.42 in native DNA (95% interval 2.11–2.81) but 0.91 in PCR-amplified DNA (0.81–1.02). At unpredicted control motifs, the ratios are 1.00 in native DNA (set by the normalization) and 0.98 in PCR-amplified DNA, and only the latter has background reads in its baseline.

**Limitations.** Sample differences could explain the result, because no phage was tested both with and without amplification. The excess was weak or undetectable in PacBio sequencing and did not scale with signal at known methylated motifs.

- **Data:** Other nanopore metagenome runs (D2); PCR-amplified nanopore runs (D3)
- **Inputs:** The first comparison used 144 native molecules from nine lake, river, and compost runs, including SRR25230088, and 161 amplified molecules from Medina River project PRJNA1454989 (SRR38169739, SRR38169738 and two further runs). The second used 480 native molecules (22 runs from 15 projects) and 165 amplified molecules (14 runs from PRJNA1454989 and Lavaca River project PRJNA1126728). Quality matching retained the 183 native and 101 amplified molecules in which 4–16% of calls were uncertain.
- **Method:** A custom program scored a call as uncertain if its Phred quality was 15 or less. The rate of uncertain calls at each motif was divided by the overall rate in the molecule and then normalized to 400–600 background reads from each run, a different scaling from that used for the reactor. In the first comparison, the region masked around the repeats was 150 nucleotides (an exploratory choice), or 600 nucleotides for the values of the second-last repeat. Intervals for the second comparison were obtained by resampling phage lineages. Amplification was confirmed from transposase target patterns at both read ends and from pairs of reads that shared both ends. Thresholds for the first comparison (a ratio of at least 1.3 in native DNA and 0.9–1.1 in amplified DNA) were specified in advance but assumed a Phred cutoff of 10.
- **Outputs:** For native and amplified DNA, the ratio of observed to expected uncertain calls at the motifs of all repeats and at those of the second-last repeat.

### E4. Nanopore reads of related phages in one sludge reactor associate individual residues of a repeat with individual bases of its motif.

To control for sequence context, related phages from the reactor were compared at DNA sites that they share. Phages with a repeat that predicted the motif at such a site had more uncertain base calls there than relatives without such a repeat (Fig. 1c). This contrast was found for six pairings of a residue with a base, such as Asp with C or Asn with G at motif position 1. Across these pairings, the ratio of observed to expected uncertain calls was 1.08–1.58 when a repeat predicted the motif, compared with a baseline of 0.46–0.56 when none did (Fig. 4). The contrast recurred between relatives whose repeats differed by a single residue (21 of 29 comparisons in one count, but only 11 of 19, close to chance, in another). The contrast appeared even between the closest relatives (23 of 30 comparisons), which host enzymes should methylate alike, arguing against methylation by the host. At the proposed methylation site itself (position 3), Leu was associated with A in the reactor, whereas Arg favored C both there and in held-out runs. Given that Dam and several other adenine methyltransferases can also methylate cytosine [9], a single residue could select which of the two bases is methylated.

![Beside each repeat residue and its base in a four-base DNA motif, paired bars show 1.32, 1.58 and 1.32 times the expected uncertain calls for Asp with C, Arg with G and Leu with A in phages whose repeat predicts the motif, against 0.49, 0.55 and 0.53 in relatives, with ranges of 1.08–1.58 against 0.46–0.56 across seven pairings.](figures/ev-residues-chart.svg)

**Fig. 4.** Repeat residues of phage methyltransferases are associated with DNA motif bases in one sludge reactor. Dashed arrows mark proposed pairings. Bars show observed over expected uncertain nanopore calls, a possible sign of methylation, at shared DNA sites. For Asp–C, Arg–G and Leu–A, respectively, ratios were 1.32, 1.58 and 1.32 in phages with a repeat predicting the motif, against 0.49, 0.55 and 0.53 in relatives without one (control). The bottom row shows ranges across seven pairings (1.08–1.58 compared with 0.46–0.56). Position 2 is ambiguous because Arg was not consistently associated with one base.

**Limitations.** The associations could reflect shared ancestry, host methylation [10] or a linked methyltransferase, because no enzymes were assayed. Arg’s pairing with C at the proposed methylation site failed two tests outside the reactor, despite exploratory support.

- **Data:** Sludge reactor nanopore runs (D1); Other nanopore metagenome runs (D2)
- **Inputs:** Molecules of related phages from reactor runs SRR38976556, SRR38976579 and SRR38976599, and smaller sets from other projects (6–17 molecules per residue). Held-out runs supplied 22 phage groups for Arg at position 2 and eight groups, scored under a different rule, for Arg at position 3.
- **Method:** Custom programs grouped motifs by residue and counted uncertain calls at shared sites, with the same masking and expected rates as in the reactor analysis of repeat positions. The groups followed the code, which also pairs Gln with C at position 2, and Lys with C and Gln with G at position 4. Each reactor comparison required at least ten expected calls on each side. Phages were classed as closest relatives if they shared at least 70% of their 15-mers. The counts for relatives that differed by one residue cover the larger comparisons. The analysis of position 3, for which CGCG was masked in reactor reads, and the count at CGCG were exploratory.
- **Outputs:** Ratios of observed to expected uncertain calls for each residue, in phages whose repeat predicts the motif and in their relatives, and a table of supported and unsupported pairings.

## Validation

_None._

## Follow-ups

*If short protein repeats specify the DNA targets of some phage methyltransferases…*

### Q1. Do the repeats let phages mimic the “self” marks of bacterial defenses such as BREX?

Host range depends partly on whether a phage’s DNA can pass as the bacterium’s own. *Escherichia coli* BREX spares phage λ carrying that system’s methyl mark [11], and *Bacillus cereus* BREX appears to read methylated TAGGAG as self [12]. Like this site, predicted motifs such as GGAC are asymmetric, with adenine next to last, so a repeat specifying the site’s ending could reproduce the mark. An answer might show whether one four-base motif counters many defenses whose longer sites end in that motif.

### Q2. Do phages switch methylation targets by moving a different repeat into the second-last position?

Keeping ready-made alternatives in one gene could let a virus adapt without waiting for point mutations. The second-last repeat appears to set the main target, and recombination between the nearly identical repeats could replace it, changing several target bases together. Similarly, repeat turnover can remodel the DNA-binding domain [13] of human PRDM9, and gene rearrangements in *Streptococcus pneumoniae* generate six alternative methylation patterns [14]. Finding such switches could show that one phage yields differently methylated descendants, some already suited to new hosts.

## Data sources

### D1. Sludge reactor nanopore runs

Native nanopore metagenome reads from one sludge reactor, five runs

- [SRR38976556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976556)
- [SRR38976579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976579)
- [SRR38976599](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976599)
- [SRR38976589](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976589)
- [SRR38976561](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38976561)

### D2. Other nanopore metagenome runs

Native nanopore metagenome reads from lake, river, compost, and other projects

- [SRR39960067](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39960067)
- [SRR32608975](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32608975)
- [SRR27730980](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27730980)
- [SRR23924734](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23924734)
- [DRR909095](https://www.ncbi.nlm.nih.gov/sra/?term=DRR909095)
- [SRR25822716](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25822716)
- [SRR39916593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39916593)
- [SRR36876273](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36876273)
- [ERR12160882](https://www.ebi.ac.uk/ena/browser/view/ERR12160882)
- [SRR28161541](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28161541)
- [ERR14672793](https://www.ebi.ac.uk/ena/browser/view/ERR14672793)
- [SRR41178440](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41178440)
- [SRR24770528](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24770528)
- [ERR14822404](https://www.ebi.ac.uk/ena/browser/view/ERR14822404)
- [SRR26387399](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26387399)
- [ERR14822423](https://www.ebi.ac.uk/ena/browser/view/ERR14822423)
- [SRR25230088](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25230088)
- [SRR32609001](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32609001)
- [ERR14822396](https://www.ebi.ac.uk/ena/browser/view/ERR14822396)
- [SRR32608987](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32608987)
- [ERR14822420](https://www.ebi.ac.uk/ena/browser/view/ERR14822420)
- [SRR40571892](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40571892)
- [ERR14822421](https://www.ebi.ac.uk/ena/browser/view/ERR14822421)
- [ERR14822387](https://www.ebi.ac.uk/ena/browser/view/ERR14822387)
- [SRR39465748](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39465748)
- [ERR10125026](https://www.ebi.ac.uk/ena/browser/view/ERR10125026)
- [ERR14822393](https://www.ebi.ac.uk/ena/browser/view/ERR14822393)
- [ERR9362713](https://www.ebi.ac.uk/ena/browser/view/ERR9362713)
- [ERR12982444](https://www.ebi.ac.uk/ena/browser/view/ERR12982444)
- [SRR40571887](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40571887)
- [DRR845831](https://www.ncbi.nlm.nih.gov/sra/?term=DRR845831)

### D3. PCR-amplified nanopore runs

Nanopore reads of PCR-amplified river metagenome DNA

- [PRJNA1454989](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1454989)
- [PRJNA1126728](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1126728)
- [SRR38169739](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38169739)
- [SRR38169738](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38169738)

### D4. PacBio HiFi runs

PacBio HiFi metagenome reads searched for repeat-bearing phages

- [ERR14064714](https://www.ebi.ac.uk/ena/browser/view/ERR14064714)
- [ERR14064715](https://www.ebi.ac.uk/ena/browser/view/ERR14064715)
- [SRR40028261](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028261)
- [ERR14064713](https://www.ebi.ac.uk/ena/browser/view/ERR14064713)
- [SRR40028251](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028251)
- [SRR40028253](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028253)
- [SRR41435743](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435743)
- [SRR41435737](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435737)
- [SRR26425195](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425195)
- [SRR35571890](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571890)
- [SRR40028249](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028249)
- [SRR33145182](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33145182)
- [SRR35493841](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35493841)
- [SRR26425191](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425191)
- [SRR35571891](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571891)
- [SRR40028255](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40028255)
- [SRR26425196](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425196)
- [SRR40532679](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40532679)
- [SRR40722378](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40722378)
- [SRR40722384](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40722384)
- [SRR41435739](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435739)
- [SRR26871262](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26871262)
- [SRR26424693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424693)
- [SRR26425193](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425193)
- [SRR26424561](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424561)
- [SRR26424594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424594)
- [SRR26425194](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425194)
- [SRR26424859](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424859)
- [SRR26425183](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425183)
- [ERR14064712](https://www.ebi.ac.uk/ena/browser/view/ERR14064712)
- [SRR26424591](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424591)
- [SRR41435741](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41435741)
- [SRR26424682](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424682)
- [SRR26425188](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425188)
- [SRR26424809](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424809)
- [SRR35984728](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984728)
- [SRR35571892](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571892)
- [SRR26424712](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424712)
- [SRR35571893](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571893)
- [SRR26424709](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424709)
- [SRR26425187](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425187)
- [ERR9769279](https://www.ebi.ac.uk/ena/browser/view/ERR9769279)

### D5. Repeat-bearing methylase proteins

Repeat-bearing Dam-related methylases of cultured *Rhodanobacter caeni*, *Corynebacterium urealyticum*, *Mycobacteroides abscessus*, and a fosmid

- [GAA0260457](https://www.ncbi.nlm.nih.gov/protein/GAA0260457)
- [WOH94956](https://www.ncbi.nlm.nih.gov/protein/WOH94956)
- [EIU48433](https://www.ncbi.nlm.nih.gov/protein/EIU48433)
- [AGC72750](https://www.ncbi.nlm.nih.gov/protein/AGC72750)

## References

1. Balganesh et al. 1987, The EMBO Journal. “Construction and use of chimeric SPR/phi 3T DNA methyltransferases in the definition of sequence recognizing enzyme regions.” Chimeric methyltransferases were built from phages SPR and phi3T to define the enzyme regions that recognize DNA sequences. [Link](https://doi.org/10.1002/j.1460-2075.1987.tb02681.x)
2. Wilke et al. 1988, The EMBO Journal. “Sequential order of target‐recognizing domains in multispecific DNA‐methyltransferases.” Examined the sequential order of target-recognizing domains within multispecific DNA methyltransferases. [Link](https://doi.org/10.1002/j.1460-2075.1988.tb03110.x)
3. Morgan & Luyten 2009, Nucleic Acids Research. “Rational engineering of type II restriction endonuclease DNA binding and cleavage specificity.” In MmeI-like endonucleases, correlated amino-acid positions set base recognition at three sites; swapping them produced enzymes cutting predictable new sequences with wild-type-like activity. [Link](https://doi.org/10.1093/nar/gkp535)
4. Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Two hypervariable residues in each *Xanthomonas* TAL effector repeat specified one target base pair, enabling prediction of targets and design of artificial effectors. [Link](https://doi.org/10.1126/science.1178811)
5. Miner et al. 1989, Nucleic Acids Research. “Single amino acid changes that alter the DNA sequence specificity of the DNA-[N6-adenine] methyltransferase (Dam) of bacteriophage T4.” Single substitutions in T4 Dam region III, Pro126Ser (damh) and Phe127Val (damc), relaxed GATC specificity or blocked methylation of hydroxymethylcytosine DNA. [Link](https://doi.org/10.1093/nar/17.20.8149)
6. Murphy et al. 2014, BMC Genomics. “Methyltransferases acquired by lactococcal 936-type phage provide protection against restriction endonuclease activity.” Replication-module MTases of lactococcal 936-type phages aligned with T4 Dam as group alpha N6-adenine MTases, with removed stretches, and SMRT detected 6mA at CYAG motifs. [Link](https://doi.org/10.1186/1471-2164-15-831)
7. Sun et al. 2023, Advanced Science. “Long‐Read Sequencing Reveals Extensive DNA Methylations in Human Gut Phagenome Contributed by Prevalently Phage‐Encoded Methyltransferases.” In 8848 gut phages, 155 of 157 methylation motifs matched REBASE, and most phage methyltransferases clustered with bacterial homologs, 59% above 90% identity. [Link](https://doi.org/10.1002/advs.202302159)
8. Lange et al. 1991, Nature. “'Pseudo' domains in phage-encoded DNA methyltransferases.” Reported "pseudo" domains in phage-encoded DNA methyltransferases. [Link](https://doi.org/10.1038/352645a0)
9. Jeltsch et al. 1999, Journal of Biological Chemistry. “On the Substrate Specificity of DNA Methyltransferases.” Several adenine-N6 methyltransferases, including M.EcoRV, M.EcoRI, *E. coli* Dam, and M.FokI domains, also methylated cytosine-N4, with M.EcoRV and M.FokI only 10–100-fold slower than adenine. [Link](https://doi.org/10.1074/jbc.274.28.19538)
10. Seong et al. 2022, Microbiome. “Marine DNA methylation patterns are associated with microbial community composition and inform virus-host dynamics.” Marine viral genome methylation rarely matched predicted viral MTase motifs and varied between stations, suggesting it was mostly left by previous hosts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9516812/)
11. Gordeeva et al. 2018, Nucleic Acids Research. “BREX system of Escherichia coli distinguishes self from non-self by methylation of a specific DNA site.” Phage λ induced from *Escherichia coli* carrying BREX shared its host’s adenine methylation at a specific motif and overcame the defense. [Link](https://doi.org/10.1093/nar/gky1125)
12. Goldfarb et al. 2014, The EMBO Journal. “BREX is a novel phage resistance system widespread in microbial genomes.” A *Bacillus cereus* BREX (bacteriophage exclusion) system protected *Bacillus subtilis* from a broad range of phages, and methylation of nonpalindromic TAGGAG motifs appeared to distinguish self from nonself. [Link](https://doi.org/10.15252/embj.201489455)
13. Jeffreys et al. 2012, Proceedings of the National Academy of Sciences. “Recombination regulator PRDM9 influences the instability of its own coding sequence in humans.” In the human germ line, the tandem zinc-finger repeats through which PRDM9 recognizes recombination hotspots turned over, and meiotic mutations often remodeled them substantially. [Link](https://doi.org/10.1073/pnas.1220813110)
14. Manso et al. 2014, Nature Communications. “A random six-phase switch regulates pneumococcal virulence via global epigenetic changes.” Rearrangements in a type I restriction–modification system of *Streptococcus pneumoniae* generated six alternative specificities with distinct methylation patterns. [Link](https://doi.org/10.1038/ncomms6055)

## Related conjectures

- [98. Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA](../../02-gene-editors/098-possible-crispr-guided-dna-marks/conjecture.md)
- [126. Some tailed phages may modify specific DNA motifs using a radical SAM enzyme](../../01-genetic-codes/126-phage-dna-modification/conjecture.md)
- [56. Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons](../../02-gene-editors/056-protein-repeats-that-match-phage-genes/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/6

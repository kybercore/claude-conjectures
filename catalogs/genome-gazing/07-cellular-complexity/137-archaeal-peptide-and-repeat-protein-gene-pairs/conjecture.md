---
id: 137
title: "Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Archaea", "DNA/RNA binding", "Signaling and physiology", "Protein structure", "DNA-binding and RNA-binding proteins", "Microproteins", "Repeat proteins", "Signaling", "Eukaryote origins", "Evolutionary genomics", "Microbiology", "Asgard archaea", "coevolution", "peptide recognition", "Family Heimdallarchaeaceae (Asgard archaea), mostly one genus", "Microbes", "Proteins", "Evolution", "Genes and RNA", "Genomes", "Protein databases"]
related: [76, 59, 301, 178]
version: 3
released_at: "2026-12-17T16:20:19Z"
source: "https://conjectures.claude.com/genome-gazing/137"
---

# 137. Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes

## Teaser

Across 89 gene pairs, mostly from one genus, particular positions in the peptide and the protein change together, as expected of binding partners.

## Significance if true

Many organisms use specific receptors to recognize short peptides. In some bacteria, the peptide is encoded next to its receptor, a repeat protein built from many similar structural modules. Such matched pairs have not been described in Asgard archaea. If the conjecture is correct, one Asgard family, the *Heimdallarchaeaceae*, would provide the first example, with repeat proteins that recognize the peptides encoded beside them. This form of peptide recognition would thus span two domains of life. Studying many such natural pairs could also reveal rules that govern how repeat proteins bind peptides.

## Summary

In the RRNPP systems of *Firmicutes* bacteria, one gene encodes a small secreted propeptide, and its neighbor encodes the receptor, a repeat protein that binds the mature peptide [1]. *Heimdallarchaeaceae* genomes, mostly from one genus, now reveal similarly arranged units, each encoding a repeat protein and a predicted peptide of about 22 residues. The peptide varies between units, and the protein varies with it at particular positions, as expected of binding partners (Fig. 1a). Across 89 units, 8 of 9 variable positions in the peptide’s core segment covaried with the protein more than shared descent could explain under the main model of sequence evolution. The same was true of only 1 of 10 control sites, most of them synonymous (Fig. 1b). Moreover, a protein’s sequence was usually enough to distinguish its peptide from that of a related unit (Fig. 1c). Each repeat protein may thus recognize the peptide encoded beside it.

![Adjacent Firmicutes genes encode a peptide bound by its receptor, covarying Heimdallarchaeaceae genes lead to dashed repeat proteins that may each hold their own peptide, and bars show that peptide core positions covary with the protein more often than control sites and that a score summed over both proteins of a pair usually favors the paired peptides over the swapped ones.](figures/figure.svg)

**Fig. 1.** Repeat proteins of the Asgard archaeal family *Heimdallarchaeaceae* may recognize peptides encoded beside them. (a) Pairs of peptide and repeat-protein genes (units), mostly from one genus, resemble bacterial RRNPP peptide–receptor systems in layout. Triangles and squares represent sequence variants, and dashed outlines mark proposed, unmeasured binding. (b) Across 89 units, 8 of 9 variable sites in the peptide’s core segment covary with the protein beyond shared descent under the main evolutionary model, compared with 1 of 10 control sites (seven synonymous sites and three residues before the core). Under a second model, all nine core sites and four control sites covary. (c) A score based on selected protein positions, summed over both proteins of a pair of related units, favors the paired peptides over the swapped ones in 55 of 60 comparisons in the main test, 44 of 53 in a separate test, and 23 of 24 in metagenomes (n, pairs). A control score based on neighboring protein positions does so in 130 of 222 (59%, separate test, four draws of 57, 51, 57, and 57) and 21 of 24 (metagenomes).

## Outcome

_None._

## Evidence

### E1. Most of the representative *Heimdallarchaeaceae* genomes surveyed, chiefly those of one genus, contain the repeat-protein gene, often in several copies beside short peptide genes.

A search of 31 representative *Heimdallarchaeaceae* genomes found the repeat-protein gene in 25. This gene forms a unit with adjacent short genes, which are predicted to encode peptides of about 22 residues (range, 18–25). The basic unit has one peptide gene, but 173 of 421 units in a wider, redundant set of genomes had two or three, giving many repeat proteins more than one candidate partner. However, covariation was stronger for the nearest peptide (3 of 7 positions compared with none for a second peptide in 21 units; 8 of 9 compared with 4 of 9 in 102 units of a separate count). In gene layout, the basic unit resembles bacterial RRNPP systems, which encode a secreted peptide beside the intracellular repeat protein that binds it [1] (Fig. 1a).

**Limitations.** DNA sequence alone does not show that the predicted peptide and repeat protein are made or work together. The repeat-protein gene is absent from the family’s only two closed genomes, both from *Heimdallarchaeum*.

- **Data:** Heimdallarchaeaceae representative genomes (D1); Closed Heimdallarchaeum genomes (D2); Draft Heimdallarchaeaceae genome (D3)
- **Inputs:** The survey used 31 representative *Heimdallarchaeaceae* genomes, two closed *Heimdallarchaeum* genomes, one newer draft genome from the family, and 421 units from a wider, redundant set of genomes.
- **Method:** Genomes were searched for repeat-protein genes and adjacent short peptide genes. The predicted peptides were then examined for signal or export sequences, and the repeat proteins were examined for output domains.
- **Outputs:** The survey recorded whether each representative genome contains the repeat-protein gene and how many peptide genes each unit has.

### E2. Sequences from 34 *Heimdallarchaeaceae* genomes show that the repeat proteins covary at particular positions with the peptides encoded beside them.

Peptide and repeat-protein sequences from 89 distinct units were tested for covariation, the coordinated substitutions expected of binding partners. These units, mostly from one genus, each comprise a repeat-protein gene and the nearest upstream peptide gene. Because adjacent genes are copied together, they would change together through shared descent alone, an effect for which the test corrected. Under the main model of sequence evolution, 8 of 9 variable positions in the peptide’s core segment still covaried with particular positions in the protein, whereas only 1 of 10 control sites did (Fig. 2a). Four of the units have distant repeat proteins; without them, 7 of 9 core positions passed the test in a separate count. Moreover, the most strongly covarying positions ran in reverse order along the two chains (Fig. 2b), with earlier positions in the peptide linked to later positions in the protein (Spearman correlation −0.92, *P* = 0.003). These results indicate that the two genes coevolve, most clearly at a few positions, in a pattern consistent with each repeat protein recognizing its peptide.

![Under aligned gene pairs in which the variant at a peptide core position tracks the variant at a repeat-protein position, two bars show covariation at 8 of 9 peptide core positions against 1 of 10 control sites, and crossing arrows link earlier peptide positions to later repeat-protein positions (Spearman correlation −0.92, p = 0.003).](figures/ev-covariation-chart.svg)

**Fig. 2.** Repeat proteins covary with peptides encoded beside them. (a) Each unit comprises a repeat-protein gene and the nearest upstream peptide gene. Shapes mark illustrative variants. Under the main evolutionary model, 89% of variable peptide core positions and 10% of control sites (seven synonymous sites, three residues before the core) covary with the protein beyond shared descent. A second model gave 100% and 40%, respectively. (b) The most strongly covarying positions run in reverse order along the two chains, although this order was not significant in one of three analyses. Arrows show order rather than exact positions.

**Limitations.** Covariation does not show that the peptide is a ligand, because a fixed subunit would coevolve similarly. Control sites also covaried under a second evolutionary model (4 of 10, versus all nine peptide core positions).

- **Data:** Heimdallarchaeaceae genomes; Peptide gene sequences; Repeat-protein gene sequences
- **Inputs:** The test used 89 distinct units from 34 *Heimdallarchaeaceae* genomes and covered nine variable core positions and ten control sites.
- **Method:** Core positions and control sites underwent the same test for covariation with repeat-protein positions, corrected for shared descent, under two models of sequence evolution. The expected threefold difference was specified in advance. The permutation test shuffled peptides among related repeat proteins at three clade cutoffs. The order of positions along the two chains was assessed by Spearman correlation in three separate analyses. Covarying pairs of positions were also compared with matched pairs for frequency of joint change, and core positions were compared with matched repeat-protein positions. The latter comparison was exploratory, because its preset rule failed a control and was amended after inspection.
- **Outputs:** The test recorded which repeat-protein positions covary with each core position or control site, and each analysis of position order gave one correlation.

### E3. Repeat-protein sequences usually distinguish the peptides encoded beside them from those of related proteins, and they predict two of four peptide residues in a second genus.

To test whether a repeat protein can be matched to its peptide by sequence alone, related peptide–protein units were compared two at a time. Selected positions in each protein were scored against the peptide encoded beside it (paired) and the peptide from the other unit (swapped). The score, which had been trained on other groups of units, favored the paired peptide in 55 of 60 comparisons (Fig. 3a). It did so again in 23 of 24 comparisons among additional sequences from metagenomes. In a separate analysis, the score’s success rate was lower (44 of 53 comparisons) but still exceeded that of a control score based on neighboring positions in the protein (59%; Fig. 3a). To extend the test across genera, rules that predict four peptide residues from the protein sequence were derived in one genus and applied to a second. For the best-predicted residue, these rules were correct in 8 of 9 test cases, whereas copying the residue from the nearest relative’s peptide was correct in 5 (Fig. 3b). Among related units, the sequence of a repeat protein thus carries information about its paired peptide, which further supports coevolution of the two genes.

![Under drawings of a repeat protein scored against its paired and a swapped peptide and of a peptide with two of four residues predicted, bars show that the paired peptide was favored in 55 of 60, 23 of 24 (control 21 of 24) and 44 of 53 comparisons (control 130 of 222 over four draws), and that rules gave the best-predicted peptide residue in 8 of 9 second-genus cases, against 5 of 9 for the nearest relative.](figures/ev-prediction-chart.svg)

**Fig. 3.** Repeat-protein sequences carry information about their peptides. (a) Scores from selected protein positions favored the adjacently encoded (paired) peptide over a related protein’s (swapped) peptide in 55 of 60 initial, 23 of 24 metagenome, and 44 of 53 separately analyzed comparisons. Control scores from neighboring positions did so in 21 of 24 (metagenomes) and 130 of 222 over four draws (separate analysis). (b) Rules predicting peptide residues from protein sequence in one genus were applied to another. The best-predicted residue was correct in 8 of 9 cases, vs. 5 when copied from the nearest relative’s peptide. The rules missed all five diverged cases (not shown).

**Limitations.** Successful matching need not reflect peptide recognition by the scored protein positions, because neighboring positions were also informative. The rules for predicting peptide residues failed in all five test cases with diverged sequences.

- **Data:** Heimdallarchaeaceae genomes; Second genus genomes; Peptide–repeat-protein pairs
- **Inputs:** The score was tested on 60 pairs of related *Heimdallarchaeaceae* units, on at least 57 pairs in a separate analysis (53 untied), and on 24 pairs from 49 additional metagenome groups. The test cases for the rules were nine pairs from a second genus and five pairs with diverged sequences.
- **Method:** The score was trained without the groups being tested and was then used to compare paired with swapped peptides. The control score used neighboring repeat-protein positions, and the separate analyses were not pooled. Rules for four peptide residues were derived in one genus and applied to the second genus and to the diverged sequences, with the nearest relative’s peptide (two residues) or the commonest residue as the baseline.
- **Outputs:** The tests counted how often the paired peptide scored best and how often the best-predicted residue was correct.

### E4. Gene neighborhoods show that short peptides are also encoded beside a second, distant class of repeat proteins.

The search for adjacent peptide genes was extended to repeat proteins that are distant in sequence from the covarying *Heimdallarchaeaceae* proteins (the main class). In a second class, a short peptide gene lay beside the repeat-protein gene in all 21 groups of similar proteins examined and in 5 of 6 groups in a separate analysis (Fig. 4). By contrast, only 3 of 125 unrelated genes had an adjacent peptide gene (counted, as for the second class, as a reading frame of 12–32 codons that lies within 900 nt and ends in the family’s proline–aromatic motif). The peptide gene of the second class usually lies tail to tail with the repeat-protein gene, and the predicted peptide has 18–27 residues, compared with 18–25 in the main class. The association between the two kinds of gene therefore extends beyond the main class to one distant class.

![Gene maps beside bars show an adjacent peptide gene in 21 of 21 second-class groups and 5 of 6 in a separate analysis, against 3 of 125 unrelated genes, with the two genes usually tail to tail and a predicted peptide of 18–27 residues (18–25 in the main class).](figures/ev-outgroups-chart.svg)

**Fig. 4.** Short peptides are also encoded beside a second repeat-protein class, distant from the main *Heimdallarchaeaceae* class. Maps show usual gene arrangements. Bars (right) show that a peptide gene lies within 900 nucleotides in 21 of 21 second-class groups (proteins grouped at 70% identity) and 5 of 6 in a separate analysis, compared with 3 of 125 unrelated genes (the control). The groups are not independent examples because this class nearly always has one copy per genome. In another distant class (not shown), the same motif search found no adjacent peptide gene.

**Limitations.** Gene adjacency alone does not show that the repeat proteins recognize the peptides. Second-class proteins showed no detectable covariation with their peptides, and main-class prediction rules were uninformative for all four peptide residues tested.

- **Data:** Distant repeat-protein sequences; Unrelated gene sequences; Flanking genomic sequence
- **Inputs:** The search covered 21 groups of the second class, five groups of another distant class and 125 unrelated genes. The sequence score was tested on five proteins of the second class, which are about 20% identical to those of the main class.
- **Method:** Repeat proteins were grouped at 70% identity. For the second class, the flanking regions were searched for short peptide genes, with unrelated genes as the baseline. For the other distant class, the flanking regions were searched by the same motif rule. The prediction rules from the main class and a sequence score like that used for related units were then applied to the second class.
- **Outputs:** The analysis recorded whether each group or unrelated gene has an adjacent peptide gene and how the predictions performed in the second class.

## Validation

_None._

## Follow-ups

*If repeat proteins of the Asgard archaeal family Heimdallarchaeaceae recognize short peptides encoded beside them…*

### Q1. Do extra peptide genes let a repeat protein switch partners without losing recognition?

How new receptor–ligand pairs evolve is puzzling, because changing either partner alone can break the match. In *Bacillus*, the analogous Rap receptors appear to change specificity as their peptide genes duplicate and diverge [2], and in one phage-encoded version, duplicated peptides differ in affinity yet trigger identical responses [3]. Many *Heimdallarchaeaceae* repeat proteins are encoded beside two or three peptides but covary most with the nearest, which could preserve recognition while other peptides diverge. Tracing past switches might show whether peptides change first and receptors follow.

### Q2. Do interchangeable repeats each read part of the peptide, forming a modular recognition code?

Reading peptides piece by piece would let a few reusable parts recognize many sequences. In *Heimdallarchaeaceae*, the most strongly covarying positions tend to run in opposite order along peptide and protein, as if the peptide lay across successive repeats. Eukaryotic armadillo-repeat proteins bind short peptide stretches, about two residues per repeat [4], and some nonself-recognition genes of the fungus *Podospora anserina* appear to exchange repeats [5]. Mosaic proteins with matching mosaic peptides could show that these archaea build new receptors by similar exchanges.

## Data sources

### D1. Heimdallarchaeaceae representative genomes

31 representative genomes of the family *Heimdallarchaeaceae*, mostly of one genus

### D2. Closed Heimdallarchaeum genomes

The two closed genomes of the family, both *Heimdallarchaeum*

### D3. Draft Heimdallarchaeaceae genome

A newer draft genome from a separate lineage of the family, carrying diverged peptide–repeat-protein pairs

## References

1. Bernard et al. 2023, Molecular Biology and Evolution. “Large-Scale Identification of Known and Novel RRNPP Quorum-Sensing Systems by RRNPP_Detector Captures Novel Features of Bacterial, Plasmidic, and Viral Coevolution.” Genome mining of *Firmicutes*, plasmids, and phages found RRNPP systems pairing a small secreted propeptide gene with an adjacent TPR receptor that binds the mature peptide. [Link](https://doi.org/10.1093/molbev/msad062)
2. Even-Tov et al. 2016, PLoS Biology. “Transient Duplication-Dependent Divergence and Horizontal Transfer Underlie the Evolutionary Dynamics of Bacterial Cell–Cell Signaling.” Genome comparisons and experiments in *Bacillus* suggested that intralocus duplication and divergence of the *phr* peptide gene created the promiscuous intermediate needed for Rap–Phr specificity to diverge. [Link](https://doi.org/10.1371/journal.pbio.2000330)
3. Felipe-Ruiz et al. 2024, PLoS Biology. “Extracellular proteolysis of tandemly duplicated pheromone propeptides affords additional complexity to bacterial quorum sensing.” In two Rap systems of *Bacillus subtilis* phages, precursors with duplicated signals yielded multiple peptides that bound their receptors with varying affinities but produced identical responses. [Link](https://doi.org/10.1371/journal.pbio.3002744)
4. Hansen et al. 2016, Journal of the American Chemical Society. “Structure and Energetic Contributions of a Designed Modular Peptide-Binding Protein with Picomolar Affinity.” Natural armadillo-repeat proteins were described as binding one dipeptide per repeat, imperfectly and over short stretches, and an engineered version proved truly modular. [Link](https://doi.org/10.1021/jacs.6b00099)
5. Chevanne et al. 2010, BMC Evolutionary Biology. “WD-repeat instability and diversification of the Podospora anserina hnwd non-self recognition gene family.” In *Podospora anserina*, repeats controlling nonself recognition showed signs of recombination between related genes, and most spontaneous mutants with altered specificity had rearranged repeat arrays. [Link](https://doi.org/10.1186/1471-2148-10-134)

## Related conjectures

- [76. Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them](../../07-cellular-complexity/076-residue-by-residue-peptide-recognition/conjecture.md)
- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)
- [301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes](../../02-gene-editors/301-candidate-repeat-binding-proteins-in-bacteria/conjecture.md)
- [178. Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences](../../02-gene-editors/178-palindromes-in-coding-dna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/137

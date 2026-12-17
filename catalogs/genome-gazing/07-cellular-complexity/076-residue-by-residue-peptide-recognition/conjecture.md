---
id: 76
title: "Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "DNA/RNA binding", "Signaling and physiology", "Protein structure", "Soil", "DNA-binding and RNA-binding proteins", "Repeat proteins", "Microproteins", "Signaling", "Microbial genomics", "Structural biology", "Tetratricopeptide repeats", "Peptide recognition", "Receptor-peptide coevolution", "Soil Acidobacteriota (Pyrinomonadales); Bacteroidota repeats", "Microbes", "Proteins", "Evolution", "Genomes", "Structures", "Protein databases"]
related: [137, 21, 301, 145]
version: 3
released_at: "2026-12-17T16:19:37Z"
source: "https://conjectures.claude.com/genome-gazing/76"
---

# 76. Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them

## Teaser

Across 5,055 pairs of adjacent receptor and peptide genes, small sets of receptor residues predict much of the peptide’s five-residue core.

## Significance if true

Some bacteria sense short peptides through receptors built from tetratricopeptide repeats. How these receptors tell one peptide from another has so far been learned mainly from their structures and mutants. If the conjecture is correct, one receptor family of soil bacteria would divide this task among small pockets, each recognizing a single peptide residue and evolving in step with it. Gene sequences alone could then predict much of what such a receptor recognizes.

## Summary

Repeat proteins can be designed for modular peptide recognition [1][2][3], and tetratricopeptide repeats (TPRs) have been engineered to bind chosen peptides [4][5][6][7]. In some natural TPR receptors, too, particular residues contact individual peptide positions [8][9][10]. A search of genome assemblies yielded 5,055 receptors of one soil-bacterial TPR family, each encoded beside its inferred peptide ligand. Each of the five positions in the peptide’s variable core covaried with a small set of receptor residues, termed a pocket (Fig. 1a). Four of these pockets consistently predicted their core residue better than the receptor’s nearest relative did. With each receptor’s close relatives withheld, 70% of core residues were correctly predicted from other receptors with similar pockets, compared with 50% from the nearest remaining relative (Fig. 1b). Accuracy was as high for 142 related receptors not used to define the pockets. Moreover, structure predictions of selected receptors usually placed the peptide in these pockets. This receptor family may thus recognize four of the five core residues individually, each through a pocket that coevolves with that residue.

![In adjacent receptor and peptide genes of soil bacteria one pocket and one residue change together, and two receptors in a dashed frame are predicted to hold four of five peptide residues in matching pockets, above bars in which pockets predict core residues better than the nearest relative and most predicted structures fit the covarying pockets, none in shifted or mirrored order.](figures/figure.svg)

**Fig. 1.** A family of soil-bacterial tetratricopeptide-repeat (TPR) receptors may recognize four of five core peptide residues individually. (a) Across 5,055 gene pairs, each core position of the adjacently encoded peptide covaries with a few receptor residues, termed a pocket (light orange or orange). Shapes and the position-3 change are illustrative, and dashes mark proposals or predictions. (b) Held-out core residues were predicted from receptors with similar pockets or, as a control, copied from the nearest remaining relative’s peptide (n, gene pairs). Pockets correctly predicted 70% of these residues (control 50%) in the main set, 71% (54%) in related gene pairs not used to define pockets, and 44% (34%) in a separate dataset with whole genera withheld. (c) Among 62 selected receptors whose pockets already predicted their peptide, the structure predictors ESMFold2 and OpenDDE placed at least four core residues in the matching pockets in 56 and 62, respectively. No structure fit the controls, which assign residues to pockets in shifted or mirrored order. Binding has not been measured.

## Outcome

_None._

## Evidence

### E1. Gene pairs from one receptor family show that the peptide’s five core residues covary with receptor pockets, four of which consistently predict their residue better than the nearest relative does.

Covariation between receptors and their inferred peptide ligands was measured across a main set of 5,055 pairs of adjacent genes (852 from genomes classified in the soil-bacterial order *Pyrinomonadales*). All five positions in the peptide’s core covaried with up to five receptor residues each, and these overlapping sets are termed pockets. If a pocket recognizes one core residue, even distantly related receptors that share the pocket should be paired with the same residue. To test this, each receptor’s close relatives were withheld, and its peptide core was predicted from the other pairs (Fig. 2a). A vote among these pairs, weighted toward receptors with the most similar pocket, predicted 70% of residues correctly, whereas copying the core of the nearest remaining relative predicted 50% (Fig. 2b). The vote led at all five positions, but least at the fifth (74% versus 63%). The vote remained informative even when restricted to receptors less than 40% identical to the one tested. Under this restriction, its accuracy fell to 42–48%, compared with 30–36% for guessing the commonest residue (Fig. 2b). Although chosen on the main set, the pockets and weighting also outperformed the nearest relative on 142 unseen, related pairs (71% versus 54% of residues) and on a smaller set from metagenomes. Together, these results show that covariation in this family extends beyond close ancestry.

![A drawing of two ways to predict a peptide residue stands beside paired bars, in which similar pockets predict 70% of core residues against 50% for the nearest relative in 5,055 gene pairs, 74% against 63% at the fifth position, and 42–48% against 30–36% for the commonest residue when only receptors under 40% identical vote.](figures/ev-covariation-chart.svg)

**Fig. 2.** Pockets, the receptor residues that covary with a peptide core position, often predict that position’s residue. (a) With close relatives withheld, receptors vote for their own peptide’s residue (small shapes), with votes weighted by pocket similarity, whereas a control copies the nearest remaining relative’s peptide residue. (b) Pockets outperform this control overall (70% vs. 50%) and, less consistently, at the fifth position (74% vs. 63%). Using only distant relatives, pockets score 42–48% vs. 30–36% for guessing the commonest residue. On 344 new, distant receptor–peptide gene pairs (not shown), pockets did no better than a vote by chemical similarity.

**Limitations.** Shared ancestry or coinheritance could still inflate the receptor–peptide covariation. Pockets predicted peptide residues no better than a chemical-similarity vote on 344 distant pairs, so recognition may be limited to broad chemistry.

- **Data:** Genome assemblies (D1)
- **Inputs:** A main set of 5,055 gene pairs (1,344 distinct cores) from GTDB release 232, Logan, ENA, NCBI, and JGI IMG assemblies (example receptor, *Pyrinomonas methylaliphatogenes* A0A0B6X159). New pairs, including 142 from assemblies released in 2026, 344 distant pairs from older assemblies, about 220 that the main peptide annotation had missed, and 41 from soil, rhizosphere, and rock metagenomes. A separately annotated GTDB dataset for withholding genera (1,069 pairs, 1,016 after realignment). For expression, 131 public RNA libraries, 20 of them strand-specific (16 from one project).
- **Method:** A custom program multiplied each receptor’s vote by 30 for every pocket residue that it shared with the receptor being tested (main weighting). A weaker weighting was used for the set of about 220 pairs. Close relatives had the same peptide or at least 70% identity, whereas distant pairs had new cores and at most 70% identity to any main-set receptor. Accuracy was averaged over all five positions, with distinct cores weighted equally. On the distant pairs, pockets were compared with a vote by chemical similarity (charge, volume, and hydropathy), a random forest, and the receptor whose pockets were most similar overall. With genera withheld, pockets were chosen anew within training folds, and cores were realigned post hoc on the conserved residue that precedes them. RNA reads were matched to loci by 31-nucleotide k-mers and counted by strand. Thresholds for the genus-withheld, new-pair, and RNA tests were specified in advance, although the thresholds and weighting for the 142 pairs were chosen when one score from the same genomes was already known.
- **Outputs:** A map of covarying receptor and peptide positions, and the percentage of core residues predicted by pockets and by each control.

### E2. Structure predictions for selected receptors of this family usually place the peptide in the pockets that covariation identified.

Because residues can covary without touching, 62 *Pyrinomonadales* receptors were modeled with their paired peptides in two structure predictors. One of them, ESMFold2, placed the peptide in the covarying pockets of 56 receptors, and the other, OpenDDE, did so in all 62 (Figs. 1c, 3a). By contrast, none of the models fit a shifted or mirrored assignment of pockets to core residues. Covarying residues also accounted for 84% of the closest predicted contacts with the peptide. To test whether the predictors favor each receptor’s own peptide, 12 receptors and their peptides were modeled in all combinations. Model confidence ranked the paired peptides above the others, with an area under the ROC curve (AUROC) of 0.96 in ESMFold2 and 0.88 in OpenDDE (chance 0.50; Fig. 3b). The contribution of individual pockets was then examined by replacing them, one at a time, with the pocket that the family uses for a different amino acid. Of 44 such replacements, 30 raised the ESMFold2 score of the peptide carrying that amino acid. Control pockets (shuffled, displaced, or mismatched) did so in at most 20 cases, and OpenDDE showed the same pattern. The models thus largely agree with the covariation and can tell one peptide from another.

![Below drawings that assign five peptide residues to receptor pockets in three ways, bars from structure predictions show the peptide in the covarying pockets of 56 of 62 receptors in ESMFold2 and all 62 in OpenDDE, against none for shifted or mirrored assignments, and each receptor’s own peptide ranked above others with an AUROC of 0.96 in ESMFold2 and 0.88 in OpenDDE, against 0.50 by chance.](figures/ev-natural-chart.svg)

**Fig. 3.** Structure predictions for selected *Pyrinomonadales* receptors usually place the peptide in covarying pockets, receptor residues that covary with individual peptide positions. (a) At least four of five core peptide residues occupy their assigned pockets (arrows) in 56 of 62 ESMFold2 and all 62 OpenDDE models. Controls assign pockets in shifted or mirrored order. (b) For 12 receptors, model confidence (for OpenDDE, peptide pLDDT) favors each receptor’s own (adjacently encoded) peptide over the others, with an area under the ROC curve (AUROC) of 0.96 in ESMFold2 and 0.88 in OpenDDE (chance 0.50). This ranking fell short on eight other receptors, and binding remains unmeasured.

**Limitations.** Structure predictions do not establish that the peptides contact these pockets without binding measurements. Shuffled or mismatched control pockets switched a receptor’s predicted peptide preference outright nearly as often as the intended replacement pockets did.

- **Data:** Genome assemblies (D1); Proteins and families (D2); Solved TPR complexes (D3)
- **Inputs:** Receptor domains and paired peptides of 62 *Pyrinomonadales* receptors, with Rap receptors of *Bacillus subtilis* for comparison (GTDB release 232, UniProt, and PDB). Forty-four replacements of a single pocket, with control pockets that were shuffled, displaced by one repeat, or mismatched (the pocket for a third residue).
- **Method:** ESMFold2 used sequence alone, whereas OpenDDE used receptor alignments, with pocket columns masked after a replacement. A residue counted as placed if its side-chain center was within 7 Å of its assigned pocket and nearer to that pocket than to any other. AUROC was computed after removing row and column means. The tests of placement, of ranking by interface confidence (ipTM), and of pocket replacement (the shift in score from the old to the new peptide, compared with each control) were specified in advance. The reported OpenDDE score (peptide pLDDT, used because ipTM saturated) and the ESMFold2 measure for replacements were chosen post hoc.
- **Outputs:** Peptide placement in each predicted complex, a score for every receptor–peptide combination, and the rise or fall in score after each replacement.

### E3. Structure predictions suggest that 16 selected pockets, nearly all from other TPR families, can be combined to favor designated peptides on a minority of the scaffolds tested.

To test whether pockets can act as modules, 16 natural pockets from bacterial TPRs were arranged computationally on tandem copies of one Bacteroidota consensus repeat. In each of the resulting arrays, the order of the pockets matched the sequence of one random peptide, termed the designated peptide (Fig. 4a). Each array was then modeled with its designated peptide and with other random peptides, and the confidence of two structure predictors, ESMFold2 and OpenDDE, was taken as a proxy for preference. Designated peptides ranked above the others, with an area under the ROC curve (AUROC) of 0.91–1.00 (Fig. 4a). By contrast, the AUROC was only 0.56–0.70 for control arrays, whose pockets were internally shuffled or chosen by chemistry (charge, size, and hydrophobicity). The order of residues also mattered, as a designated peptide usually outscored reordered versions of itself. The ranking test was then extended to 49 scaffolds (repeats and repeat hybrids), with an AUROC of 0.85 in both predictors as the chosen cutoff. Only 15 scaffolds reached this cutoff, and seven of these were the consensus repeat or its variants (Fig. 4b). The predicted preference therefore depends not only on the pockets but also on the repeat that carries them.

![Below a drawing of a modeled repeat array whose pockets match one of two peptides, bars show that natural pockets rank their designated peptide above others with an AUROC of 0.91–1.00, against 0.56–0.70 for control pockets, and two columns show that only 15 of 49 scaffolds reach the 0.85 cutoff, seven of them the consensus repeat or its variants.](figures/ev-arrays-chart.svg)

**Fig. 4.** Structure predictions suggest that combined pockets (residue-binding sites) favor designated peptides on a minority of scaffolds. (a) Pockets on a consensus tetratricopeptide-repeat (TPR) scaffold are ordered to match the residues (shapes) of one random, designated peptide. This peptide outranks others with an area under the ROC curve (AUROC) of 0.91–1.00 for natural pockets, compared with 0.56–0.70 for control pockets (internally shuffled or chosen by chemistry). (b) Of 49 scaffolds, 15 (including 7 consensus or variant repeats) reach the cutoff in both ESMFold2 and OpenDDE, whereas 34 do not. Rankings could simply reflect complementary charge and size.

**Limitations.** The predicted preferences could simply reflect complementary charge and size. Pocket preferences transferred poorly between peptide positions in natural gene pairs, including those of Bacteroidota, where chemistry outperformed the selected pockets.

- **Data:** Genome assemblies (D1); Proteins and families (D2)
- **Inputs:** A 40-residue consensus derived from 3,894 asparagine-ladder repeats of Bacteroidota. The 16 natural pockets, further sets of natural and fitted pockets, and random peptides 6–14 residues long. Forty-nine scaffolds (repeats and hybrids), among them a repeat from *Fulvivirga kasyanovii* (GCF_039523515.1). Bacteroidota gene pairs for testing the 16 pockets and their near copies at other positions.
- **Method:** The 16 pockets were selected by a neural network trained on gene pairs. A custom program placed them on n + 2 repeats for a peptide of 2n residues, which was capped with glycines and ran antiparallel to the array. Complexes were modeled from sequence alone and scored by interface confidence (ipTM) in ESMFold2 or peptide confidence (pLDDT) in OpenDDE, with row and column means removed before computing AUROC. Thresholds, including the cutoff of 0.85, were specified in advance.
- **Outputs:** A score for every array–peptide combination, AUROC for each scaffold, and the winner of each pairwise peptide comparison.

### E4. Solved complexes of other TPR proteins share part of the predicted geometry, but a table of natural pockets identifies the bound residues barely better than chance.

Because the repeat arrays exist only as models, their pockets were compared with solved peptide complexes of other TPR proteins (Fig. 5a). In the ESMFold2 and OpenDDE models, the peptide runs antiparallel to the repeats, and each repeat supplies two pockets, *a* and *b*, that face alternate peptide residues. In the solved complexes, short peptides likewise ran antiparallel in 26 of 35 sequence clusters and parallel in only 2 (Fig. 5b). Peptide side chains also lay closer to pocket *a* in these complexes (3.6 Å) than in displaced decoys used as controls (4.5 Å). To test whether residue preferences are shared as well, each pocket in the solved complexes was matched to a table of 40 natural pockets. The amino acids were then ranked by the closeness of this match, on a scale where chance is 0.50. The residue that was actually bound ranked at only 0.54 (95% interval 0.50–0.59; Fig. 5c), no better than when the amino acids were ranked by charge alone. The table also fell short of expectation when tested on measured receptor specificities and mutation effects. A second table, fitted to other gene pairs from several phyla, likewise fell short on the solved complexes (rank 0.58 versus 0.70 expected). These results do not support the transfer of pocket preferences from one TPR family to another.

![A predicted receptor–peptide complex and solved RapJ–PhrC are shown separately and superposed, with a TM-score of 0.69. Bars with small drawings of peptide orientation and pocket matching show that short peptides in solved TPR complexes run antiparallel to the repeats, as predicted, in 26 of 35 sequence clusters and parallel in 2, whereas a table of 40 natural pockets ranks the bound residue at only 0.54 (95% interval 0.50–0.59) against 0.50 by chance.](figures/ev-measured-chart.svg)

**Fig. 5.** Solved peptide complexes of other tetratricopeptide-repeat (TPR) proteins share part of the geometry predicted for soil-bacterial TPR receptors. (a) In one example, an OpenDDE model of a natural *Pyrinomonas methylaliphatogenes* receptor (orange, UniProt A0A0B6X159, residues 15–409, mean pLDDT 96) with its inferred peptide (yellow) is superposed on solved RapJ–PhrC (gray, PDB 4GYO). Unaligned parts are pale. The TM-score is 0.69 normalized by the predicted receptor’s length and 0.75 by RapJ’s. Such repeat arrays superpose readily, and a reversed chain scores 0.63. (b) Short peptides run antiparallel to the repeats in 26 of 35 sequence clusters and parallel in 2 (7 are not shown). (c) In a different set of 36 clusters, each pocket (the site holding one peptide residue) was compared with a table of 40 natural pockets, and amino acids (shapes) were ranked from worst (0) to best (1) pocket match. Across 266 residue–pocket pairs, the bound residue ranks at 0.54 (95% interval 0.50–0.59), barely above chance (0.50).

**Limitations.** The full two-pocket pattern rests on structure predictions, which are uncertain guides to binding. Two known substitutions, in the receptors RapF [8] and AimR [11], broaden specificity rather than switching it, arguing against strictly selective pockets.

- **Data:** Solved TPR complexes (D3); Published binding data (D4)
- **Inputs:** TPR–peptide complexes from the PDB, clustered at 40% identity (for example, 3RO2, 3ZFW, 7T7T, 4I9C, 4GYO, and 5Y24), with 35 clusters scored for orientation and a different set of 36 (266 residue–pocket pairs) scored for rank. Four published binding matrices for designed repeat proteins, and binding or activation matrices for natural receptors, including Rap, ComR, and Rgg. Thirteen peptide-variant scans and two further sets of 762 and 56 experimentally tested designs.
- **Method:** A custom program measured the similarity (BLOSUM62, summed over five positions) between each pocket of a solved complex and the tabulated pocket for every amino acid. Intervals for the scaled rank came from a cluster bootstrap. Agreement between predictor scores (ESMFold2 and OpenDDE) and published data was measured by area under the ROC curve (AUROC) for the matrices and by Spearman correlation for the peptide-variant scans. Thresholds were specified in advance.
- **Outputs:** Peptide orientation in each cluster, the scaled rank for each pocket, AUROC for each matrix, and the correlation with measured binding in each scan.

## Validation

_None._

## Follow-ups

*If one receptor family in soil bacteria recognizes individual peptide residues through coevolving pockets…*

### Q1. When a new signal evolves, which changes first, the receptor pocket or its peptide residue?

A signal and its receptor must evolve together, yet changing one alone risks breaking communication. Either could move first: receptor mutants gain by cheating [12] in a mathematical model of bacterial cooperation, whereas *Bacillus* signal genes can duplicate and diverge [13], bridging old and new specificities. In the soil receptor family, gene pairs caught halfway might combine a new pocket with the old peptide, or the old pocket with two peptide variants. Such intermediates could show whether new signals arise through cheating or without communication ever lapsing.

### Q2. Do some soil bacteria eavesdrop through receptors whose pockets match another species’ peptide?

Detecting other species’ signals could let a bacterium anticipate what its neighbors will do. In Firmicutes bacteria, many peptide-sensing systems lack a signal gene and may be eavesdroppers [14]. If the soil receptor family has such unpaired members, their pockets could suggest which peptides they detect, much as an amino acid code predicts the RNA targets [15] of some plant repeat proteins. An excess of matches to peptides from the same soil might show whether these bacteria monitor relatives, competitors, or phages.

## Data sources

### D1. Genome assemblies

GTDB release 232, Logan, ENA, NCBI, and JGI IMG assemblies; listed *Fulvivirga kasyanovii* and *Flavobacterium johnsoniae* UW101

- [GCF_039523515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039523515.1/)
- [GCF_000016645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000016645.1/)
- [NC_009441.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_009441.1)

### D2. Proteins and families

*Pyrinomonas methylaliphatogenes* K22 receptor, UW101 TPR sensor kinase, and a Pfam TPR family

- [A0A0B6X159](https://www.uniprot.org/uniprotkb/A0A0B6X159)
- [A5FI60](https://www.uniprot.org/uniprotkb/A5FI60)
- [PF13424](https://www.ebi.ac.uk/interpro/entry/pfam/PF13424/)

### D3. Solved TPR complexes

Examples of PDB TPR-peptide complexes used to score the pocket table

- [3RO2](https://www.rcsb.org/structure/3RO2)
- [3ZFW](https://www.rcsb.org/structure/3ZFW)
- [7T7T](https://www.rcsb.org/structure/7T7T)
- [4I9C](https://www.rcsb.org/structure/4I9C)
- [4GYO](https://www.rcsb.org/structure/4GYO)
- [5Y24](https://www.rcsb.org/structure/5Y24)

### D4. Published binding data

Measured matrices, peptide-variant scans, and design outcomes from published articles

- [PMC12949689](https://pmc.ncbi.nlm.nih.gov/articles/PMC12949689/)
- [PMC10115654](https://pmc.ncbi.nlm.nih.gov/articles/PMC10115654/)
- [PMC5199041](https://pmc.ncbi.nlm.nih.gov/articles/PMC5199041/)
- [PMC5131902](https://pmc.ncbi.nlm.nih.gov/articles/PMC5131902/)
- [PMC3679016](https://pmc.ncbi.nlm.nih.gov/articles/PMC3679016/)
- [PMC13654480](https://pmc.ncbi.nlm.nih.gov/articles/PMC13654480/)
- [PMC8913300](https://pmc.ncbi.nlm.nih.gov/articles/PMC8913300/)
- [PMC11053023](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053023/)
- [PMC5476825](https://pmc.ncbi.nlm.nih.gov/articles/PMC5476825/)
- [PMC3877065](https://pmc.ncbi.nlm.nih.gov/articles/PMC3877065/)
- [PMC9741652](https://pmc.ncbi.nlm.nih.gov/articles/PMC9741652/)
- [PMC8605241](https://pmc.ncbi.nlm.nih.gov/articles/PMC8605241/)
- [PMC11267282](https://pmc.ncbi.nlm.nih.gov/articles/PMC11267282/)
- [PMC6565748](https://pmc.ncbi.nlm.nih.gov/articles/PMC6565748/)
- [PMC12432402](https://pmc.ncbi.nlm.nih.gov/articles/PMC12432402/)

### D5. Structure predictors and databases

ESMFold2 and OpenDDE with public weights; Pfam, UniRef90, and Swiss-Prot 2026_03

## References

1. Reichen et al. 2016, Journal of Molecular Biology. “Computationally Designed Armadillo Repeat Proteins for Modular Peptide Recognition.” Armadillo repeat proteins were computationally designed for modular peptide recognition. [Link](https://doi.org/10.1016/j.jmb.2016.09.012)
2. Wu et al. 2025, Science. “Design of intrinsically disordered region binding proteins.” Repeat binders with one pocket per dipeptide unit bound LK, RT, and GA repeats at picomolar–nanomolar affinity, and 18×18 and 20×20 all-by-all matrices showed largely orthogonal binding. [Link](https://doi.org/10.1126/science.adr8063)
3. Wu et al. 2023, Nature. “De novo design of modular peptide-binding proteins by superhelical matching.” Designed repeat proteins bound tripeptide-repeat peptides in polyproline II conformation with nanomolar to picomolar affinity, and crystal structures showed the designed hydrogen-bond ladders. [Link](https://doi.org/10.1038/s41586-023-05909-9)
4. Speltz et al. 2015, ACS Chemical Biology. “Design of Protein–Peptide Interaction Modules for Assembling Supramolecular Structures in Vivo and in Vitro.” Three designed tetratricopeptide-repeat affinity proteins each bound a cognate peptide with low cross-reactivity, worked in many cellular contexts, and had systematically tunable affinity. [Link](https://doi.org/10.1021/acschembio.5b00415)
5. Cortajarena & Regan 2006, Protein Science. “Ligand binding by TPR domains.” This comparison of natural and designed TPR domains reports that binding activity, introduced by Cortajarena et al. (2004) onto a designed consensus TPR protein, yielded a series whose affinities for the peptide run from 200 µM to below 1 µM. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2242500/)
6. Jackrel et al. 2009, Protein Science. “Redesign of a protein–peptide interaction: Characterization and applications.” In the TPR2A domain of HOP, three positions of the pocket for the last residue of the peptide MEEVD were varied among hydrophobic residues, on a scaffold that also carries D110K; one variant binds MEEVF at 1.2 µM (about 3 µM as a free peptide) and a hydrophobic variant binds MEEVD at 240 µM, whereas TPR2A binds MEEVD at about 17 µM and MEEVF at 110 µM (peptides fused to GST unless noted). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2762588/)
7. Grove et al. 2010, Journal of the American Chemical Society. “Stimuli-Responsive Smart Gels Realized via Modular Protein Design.” TPR arrays that incorporate peptide-binding and spacer three-repeat modules were cross-linked by multivalent peptide ligands into hydrogels. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3282109/)
8. Gallego del Sol & Marina 2013, PLoS Biology. “Structural Basis of Rap Phosphatase Inhibition by Phr Peptides.” The RapF–PhrF structure separated conserved anchor residues from less conserved specificity residues, which contact every peptide side chain (Gly3 has none); E303K let RapF bind PhrC as well as PhrF, relaxing selectivity. [Link](https://doi.org/10.1371/journal.pbio.1001511)
9. Gallego del Sol et al. 2019, Molecular Cell. “Deciphering the Molecular Mechanism Underpinning Phage Arbitrium Communication Systems.” In the structure of SPbeta AimR with its peptide AimP, the AimR residues that contact the peptide are aligned, for one representative of each of six major AimR families, with the peptide residues that they face (Figure 5B). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6458997/)
10. Gallego-del-Sol et al. 2026, Cell (doi 10.1016/j.cell.2026.03.004; preprint bioRxiv 10.1101/2025.10.13.681337). “Phages communicate across species to shape microbial ecosystems.” Some arbitrium phages sense other phages’ peptides; in clade 2, conservation suggests that peptide positions 2 and 3 mainly set specificity, structures show AimR residue 363 beside position 2, and small changes in recognition residues give different degrees of promiscuity. [Link](https://doi.org/10.1016/j.cell.2026.03.004)
11. Gallego del Sol et al. 2022, Nature Communications. “Insights into the mechanism of action of the arbitrium communication system in SPbeta phages.” A single N273A substitution let Katmira AimR bind and respond to the SPβ peptide while still responding to its own (bound more weakly than by the wild type) but not phi3T’s. [Link](https://doi.org/10.1038/s41467-022-31144-3)
12. Eldar 2011, Proceedings of the National Academy of Sciences. “Social conflict drives the evolutionary divergence of quorum sensing.” In a mathematical model of quorum sensing that controlled public goods, signal and receptor coevolved through alternating cheating receptor mutations and signal mutations that gave immunity to cheating. [Link](https://doi.org/10.1073/pnas.1102923108)
13. Even-Tov et al. 2016, PLoS Biology. “Transient Duplication-Dependent Divergence and Horizontal Transfer Underlie the Evolutionary Dynamics of Bacterial Cell–Cell Signaling.” In *Bacillus* Rap-Phr systems, duplication and divergence of the signal gene within a locus created the promiscuous intermediate required for specificity to diverge. [Link](https://doi.org/10.1371/journal.pbio.2000330)
14. Felipe-Ruiz et al. 2022, mBio. “Structural and Genomic Evolution of RRNPPA Systems and Their Pheromone Signaling.” In the RRNPPA family of peptide quorum-sensing systems in Firmicutes, many systems lacked pheromone genes and were proposed as possible eavesdroppers, some on phage activity. [Link](https://doi.org/10.1128/mbio.02514-22)
15. Takenaka et al. 2013, PLoS ONE. “Improved Computational Target Site Prediction for Pentatricopeptide Repeat RNA Editing Factors.” RNA editing target sites in plant organelles were predicted from the repeat motifs of pentatricopeptide-repeat proteins and then verified experimentally. [Link](https://doi.org/10.1371/journal.pone.0065343)

## Related conjectures

- [137. Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes](../../07-cellular-complexity/137-archaeal-peptide-and-repeat-protein-gene-pairs/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes](../../02-gene-editors/301-candidate-repeat-binding-proteins-in-bacteria/conjecture.md)
- [145. Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea](../../07-cellular-complexity/145-ppr-like-repeats-on-a-predicted-cyclase/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/76

---
id: 23
title: "Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Invertebrates", "DNA/RNA binding", "Horizontal transfer", "Organelles and symbiosis", "Horizontal gene transfer", "DNA-binding and RNA-binding proteins", "Repeat proteins", "DNA-binding proteins", "Symbiosis", "Insects", "Evolutionary genetics", "Wolbachia", "Tandem repeat proteins", "TALE-like code", "Insects, Wolbachia", "Microbes", "Animals", "Proteins", "Genes and RNA", "Genomes"]
related: [37, 133, 51, 6]
version: 4
released_at: "2026-12-17T16:18:55Z"
source: "https://conjectures.claude.com/genome-gazing/23"
---

# 23. Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat

## Teaser

Some insects would have modular DNA-reading proteins of a kind known mainly from bacteria.

## Significance if true

Bacterial proteins called TAL effectors recognize DNA through an array of repeats, each of which reads one base. Another family of repeat proteins occurs in the symbiotic bacterium *Wolbachia* and is also encoded in insect chromosomes. If the conjecture is correct, long arrays from this *Wolbachia* family would likewise read DNA base by base, with the order of their repeats specifying sites in insect rRNA genes. Some animals would thus encode modular DNA readers of a kind known mainly from bacteria.

## Summary

In TAL effectors [1][2][3] and their relatives [4][5][6], each repeat is already known to specify its base through one or two variable loop residues. *Wolbachia*-family repeats also have a variable loop residue, and the family appears to include genes reported earlier [7]. The new findings, from a comparison of 935 insect genome assemblies, are candidate targets for these repeats and a possible code for reading those targets. Insects that encode certain arrays of these repeats tend to have T instead of C in some rRNA gene copies, at a site characteristic of each array. The bases beside this C-to-T site covary with the array’s loop residues, one base per repeat (Fig. 1a). A residue-to-base code fitted to some arrays predicted 67% of these bases for the other arrays (58% under the primary test’s grouping), whereas always choosing the commonest base predicted about a third (Fig. 1b). For some long arrays, the code also singled out the site from thousands of rRNA gene positions (Fig. 1c). In arrays of nine or more repeats, each loop residue may therefore read one DNA base beside the site, with His reading C, Asn reading T, and Ser reading A (Fig. 1a).

![A bacterial TAL effector reads one DNA base per repeat, and a Wolbachia-family protein, also encoded by insects, is proposed to read the bases beside a C-to-T site in insect rRNA genes likewise, His reading C, Asn reading T and Ser reading A, above two plots in which this code outperforms its controls.](figures/figure.svg)

**Fig. 1.** Long *Wolbachia*-family repeat proteins, encoded by insects and *Wolbachia*, may read insect rRNA genes. (a) As in bacterial TAL effectors, each repeat’s variable loop residue would read one base (order illustrative). Candidate targets lie beside C-to-T sites, where T replaces C in some gene copies. (b) In repeat arrays held out from fitting this residue-to-base code, His, Asn, Ser (including Ala, Cys, and Thr), and Gly (unreliable) matched the indicated bases in 93%, 70%, 63%, and 41% of cases, weighted by groups sharing a site. The whole code (n = 173 residues) predicted 67% of bases, versus 31% for always choosing the commonest base (58% versus 33% under the primary test’s grouping), but predicted fewer bases under stricter holdouts. (c) An unfitted array’s top-ranked position hit a host C-to-T site in 13 of 79 predictions for long arrays (≥10 repeats) and 0 of 32 for shorter arrays (<10 repeats). Long-array controls averaged 4.6 hits with host genera exchanged within insect orders and 0.1 with repeat order shuffled.

## Outcome

_None._

## Evidence

### E1. Alignments of *Wolbachia*-family arrays to insect rRNA genes show that the loop residues His, Asn, and Ser mostly match the bases C, T, and A, respectively.

Arrays of protein repeats from 935 insect genome assemblies were sorted into types by their loop residues (one per repeat). More than a dozen types each co-occurred across genera with a C-to-T change in some rRNA gene copies, at a particular position (a C-to-T site). Whatever its cause, the change was taken to mark the type’s candidate target. Each array was therefore aligned with the DNA beside its site, so that successive loop residues corresponded to successive bases, and a residue-to-base code was fitted to some arrays and tested on the others. In these held-out arrays, 93% of His residues matched C. The preferences of Asn for T (70%, weighted by site group; 25 of 39 residues) and of Ser for A (63%; 43 of 66) were weaker, and Gly did not reliably match G (Fig. 2). For short and long arrays together (173 aligned residues at 111 rRNA gene positions), the code predicted 67% of held-out bases, whereas always choosing the commonest base predicted 31% (Fig. 2). With the grouping of the primary test below, these values were 58% and 33%. In a second analysis, on another table of 19 array types, accuracy (26–27% of bases) was near the commonest-base baseline in a control that assigned arrays to one another’s sites. The repeats, which at 46 residues were too long for an earlier screen for TAL-like proteins [8], thus resemble those of TAL effectors and their relatives [9] in matching one base each.

![Bars beside a repeat array aligned with an insect rRNA gene show that His matches C in 93% of held-out residues, Asn matches T in 70%, Ser matches A in 63% and Gly matches G in only 41%, while the whole code predicts 67% of bases, against 31% for the commonest base and 26–27% for arrays assigned to one another's sites.](figures/ev-letters-chart.svg)

**Fig. 2.** Loop residues of *Wolbachia*-family repeats, one per repeat, are compared with aligned insect rRNA gene bases. Upper bars show matches in arrays held out from fitting the residue-to-base code, weighted by groups of candidate target sites. His matches C (93%), Asn matches T (70%), and Ser (including Ala, Cys, and Thr) matches A (63%), whereas Gly matches G unreliably (41%). The drawn order of repeats is illustrative. Lower bars compare the whole code (67%) with controls that always choose the commonest base (31%) or, in a second analysis, assign arrays to one another’s sites (26–27%).

**Limitations.** The matches are only associations, so something other than the loop residues could select the site. Holding out whole chains of related array types gave accuracy no better than the commonest-base baseline.

- **Data:** GenBank insect genome assemblies; 18S/28S rRNA gene sequences
- **Inputs:** The 935 public insect assemblies supplied 18S and 28S rRNA gene sequences and arrays of the repeat family, which appears to include genes reported earlier in *Wolbachia* [7]. Array types with a known C-to-T site formed 6–11 site groups, which were held out in turn. For base prediction, 11 groups were defined by site alone, an exploratory choice that kept types with shared runs of loop residues in fitting (66% without those sharing a run of six).
- **Method:** A position was called a C-to-T site when T replaced C in at least two gene copies and in 3–97% of the copies examined (at least eight). Sites were assigned to array types without the code, using one-sided Fisher tests on genera from the same insect orders (*P* ≤ 10⁻⁵). The code had four residue classes: His, Asn, Gly, and Ser (including Ala, Cys, and Thr). Of 248 alignments, the best-fitting one was used, and in it each array ends three nucleotides from its site. A custom program counted the bases aligned with each class and refitted the code without each class in turn. The test of natural substitutions was specified in advance.
- **Outputs:** Base frequencies for each residue class, accuracy on held-out bases, and the number of sites ranked first when each class was left out.

### E2. Across 935 insect genome assemblies, the resulting code located the known C-to-T sites of held-out arrays far better than shuffled controls did.

To test whether the code could locate C-to-T sites that had been identified without it, about 3,100 rRNA gene positions were ranked as possible targets of each array type. Types were grouped by site and loop-residue sequence, and each group was held out in turn while the code was fitted to the others. In this primary test, known sites had a geometric mean rank of about 10, compared with about 1,000 for shuffled sites, that is, sites moved to random C or G positions (*P* = 0.001; Fig. 3). The known site came first in 2 of 6 groups, compared with an average of 0 groups after shuffling. When types were grouped in other ways, the known site came first in a quarter to just over half of the groups. Even when fitted only to array types with at least half of their carriers among moths and butterflies, the code ranked the site first in 4 of 6 groups found mainly in other insect orders. Similarly, for arrays from symbiont genomes, a C-to-T site of the host came first in 13 of 28 predictions (four array types), compared with 0 or 1 in each of 20 shuffles. In a separate search of 1,984 *Wolbachia* assemblies, however, such a site came first in 3 of 30 predictions (an average of 0.05 after shuffling). Finally, the code located sites on both DNA strands, only one of which is copied into rRNA, so the gene is a more likely target than its rRNA.

![Beside drawings of a repeat array next to its known site and next to a site moved at random, two dots on a log scale show that known C-to-T sites of held-out arrays rank about 10 among about 3,100 rRNA gene positions, against about 1,000 for shuffled sites (p = 0.001).](figures/ev-heldout-chart.svg)

**Fig. 3.** A code matching protein repeat loop residues to DNA bases ranked known C-to-T sites, where some insect rRNA gene copies carry T instead of C, better than shuffled sites. Left, a repeat array held out from code fitting is paired with its known site or a shuffled site, one moved to a random C or G (control). Right, dots show geometric mean ranks among about 3,100 gene positions, about 10 for known sites and 1,000 for shuffled sites. The test is inconclusive because it required eight array groups (arrays sharing a gene region or loop-residue run) and had six.

**Limitations.** The primary test is inconclusive because too few array groups were independent. The code beat controls in a blind test but ranked a C-to-T site first for just 2 of 21 clades with unseen loop-residue runs.

- **Data:** GenBank insect genome assemblies; RefSeq genome assemblies; 18S/28S rRNA gene sequences
- **Inputs:** The 935 public insect assemblies (530 genera), including GCA_944319705.1, GCA_958431115.1, and GCA_910592295.1, supplied 13–16 array types with six or more repeats. Most of these lay in insect chromosomes, and up to 73 of their arrays came from 55 symbiont genome assemblies. Separately, symbiont arrays for the 28 predictions came from 96 symbiont genome assemblies, counting GenBank and RefSeq copies separately. The separate search covered 1,984 *Wolbachia* assemblies, taking arrays of eight or more repeats and one host assembly per genus. The blind test used 1,916 arthropod assemblies of species not used before, released since Sep 3, 2025.
- **Method:** The primary test grouped types that share a gene region or a run of loop residues. Custom programs fitted the code and ranked the Cs and Gs in the consensus 18S and 28S rRNA genes of each insect order by log-likelihood ratio. Symbiont arrays gave one prediction per array and genus, and the code was frozen for the blind test. The primary test was specified in advance, including its threshold (site first in at least 30% of groups) and a step that was omitted (merging types at least 75% alike over eight or more loop residues). The other groupings and the subset of clades with unseen runs were exploratory.
- **Outputs:** The rank of the known site in each group and, per grouping, the number of first ranks, the mean log10 rank (expressed as a geometric mean), and the *P* value against the shuffled control.

### E3. Repeat order may specify an array’s target, because the code predicted C-to-T sites for a minority of long arrays with unknown targets but almost never after their repeats were shuffled.

The code was fitted only to array types whose C-to-T site was known from co-occurrence, so the remaining, unfitted arrays provide a test of whether loop residues alone can find a site. For each unfitted array in each genus, the rRNA gene position that the code ranked first served as a prediction, which counted as a hit if that position was a C-to-T site in the assembly encoding the array. Arrays of ten or more repeats scored 13 hits in 79 predictions, and six of these hits lay outside the gene regions used for fitting. The hits depended on the order of the repeats: shuffling this order left a mean of 0.1 hits, and reversing it left none in 70 predictions. Because related hosts share C-to-T sites, a stricter control exchanged genera among the predictions within each host order, which left a mean of 4.6 hits (at most 12 in 20,000 exchanges; Fig. 4). The longest arrays, with 13 or more repeats, scored hits most often (9 of 29 predictions), whereas arrays of fewer than ten repeats missed in all 32 predictions. Support for the code therefore extends only to long arrays.

![Bars beside numbered repeats and two moths show that arrays of ten or more repeats hit a C-to-T site in 13 of 79 predictions, against a mean of 0.1 hits when shuffled, none when reversed and a mean of 4.6 (at most 12) with host genera exchanged, while shorter arrays scored no hits in 32 predictions.](figures/ev-forecasts-chart.svg)

**Fig. 4.** A code matching repeat loop residues to DNA bases found C-to-T sites, where some rRNA gene copies carry T instead of C, for a minority of long arrays excluded from fitting. Each prediction, an array’s top-ranked position in one insect genus, hits if it is such a site in the assembly encoding that array. Long arrays scored 13 hits in 79 predictions. Shuffling their repeats (numbered boxes) averaged 0.1 hits, and reversing them left none. Exchanging genera within host orders 20,000 times, which controls for sites shared among relatives, averaged 4.6 hits (maximum 12). Short arrays scored none.

**Limitations.** The hits could reflect C-to-T sites shared among hosts or some unfitted arrays resembling fitted ones. The code placed fewer than half of arrays at known sites in two further tests, though most were expected there.

- **Data:** GenBank insect genome assemblies; 18S/28S rRNA gene sequences
- **Inputs:** Unfitted arrays came from the 935 insect assemblies, and C-to-T sites came from the 18S and 28S rRNA genes of one assembly per array and genus. Raw reads of 107 species (264 SRA runs) were used in a separate check of site calls.
- **Method:** An array was excluded if it shared a run of seven loop residues with a fitted type. A custom program applied the code at every C and G of both genes, and repeat order was shuffled 40 times. Of the two tests on known sites, one used a stricter form of the code and required 70% of arrays to be placed beside a known site. The other fitted the code to half of the genera and, for arrays from species with a change in the other half, accepted any of the three best positions (at least 60% of arrays required, specified in advance). The length cutoff and the less strict form of the code were exploratory.
- **Outputs:** A hit or miss for each prediction, with totals by number of repeats and for each control.

### E4. The code lacks a reliable rule for G, but a repeat may favor this base when the following repeat in the protein has Lys or Arg just after the loop residue.

Loop residues alone did not reliably predict G, but a scan of all 46 positions of the repeat revealed a second association with the bases beside C-to-T sites (*P* = 8 × 10⁻⁸). The base aligned with one repeat covaried with the residue directly after the loop residue of the next repeat (the neighboring residue; Fig. 5a). Across 22 array types, 37 of 61 aligned bases were G when the neighboring residue was Lys or Arg, compared with 38 of 210 otherwise (Fig. 5b). In an overlapping count on 16 types at 15 of the same sites, a loop Gly likewise matched G more often with a neighboring Lys or Arg than without one (67% vs. 32% of Gly residues; Fig. 5b). Conversely, the loop residues His, Asn, and Ser matched their usual bases markedly less often with such a neighbor. When individual arrays were counted instead of types, the shift toward G was uneven: a loop Asn matched G more often with a neighboring Lys than with Arg, whereas the reverse was true of a loop Gly. The base that a repeat prefers could therefore depend partly on the next repeat.

![A drawing of two successive repeats links Lys or Arg in the next repeat to the rRNA gene base aligned with the preceding repeat, and columns show that this base is G in 37 of 61 cases with Lys or Arg against 38 of 210 with other residues, and in 67% against 32% for loop Gly in the 16 main arrays.](figures/ev-lysarg-chart.svg)

**Fig. 5.** An exploratory count over *Wolbachia*-family repeat arrays links the base G to Lys or Arg in the next repeat. (a) Each repeat’s variable loop residue aligns with one insect rRNA gene base. Lys or Arg directly after the next repeat’s loop residue (the neighboring residue) may favor G at that base. (b) Across 22 array types, 37 of 61 aligned bases with a neighboring Lys or Arg were G, versus 38 of 210 with other residues (control). For loop Gly in the 16 main arrays (not held out), the corresponding values were 67% and 32%, a result that rests on only six repeats.

**Limitations.** The association could be coincidental because it emerged from hundreds of tests and rests on few gene positions. DNA sequences matching several array types under the Lys/Arg rule lacked the expected genome-wide excess of C-to-T changes.

- **Data:** GenBank insect genome assemblies; 18S/28S rRNA gene sequences
- **Inputs:** The scan used 16 arrays (150 repeats) and the first count 22 array types, aligned to their C-to-T sites in insect 18S and 28S rRNA genes, with individual arrays for the counts by residue pair. The overlapping count used the main array of each of the 16 types used for base prediction (935 assemblies).
- **Method:** An exploratory scan tested each repeat position against the aligned base and the bases beside it. Bases were then counted by loop residue and neighboring residue (Lys, Arg, or other), a distinction that was also added to the held-out test as a secondary model. Shuffling within arrays used 16 main arrays, each counted once and none held out. The genome-wide test was specified in advance and applied to the array types at G530, G2251, C2573, and C2498 (*E. coli* numbering). The exclusion of first repeats was exploratory.
- **Outputs:** The percentage of aligned bases that are G for each residue pair, and matches for each loop residue with and without a neighboring Lys or Arg.

## Validation

_None._

## Follow-ups

*If long Wolbachia-family repeat proteins read insect rRNA genes with one residue per base…*

### Q1. Are these proteins natural base editors that make the C-to-T changes beside their targets?

Programmable editing of DNA bases may have evolved long before laboratories invented it. The insect changes appear to lie three nucleotides from the targets, hinting at an attached or recruited deaminase, as in engineered TAL proteins that convert C to T in human mitochondria [10]. One change, on the template strand, corresponds to the rRNA mutation G530A, which severely impairs *Escherichia coli* ribosomes [11]. An answer could reveal a genetic conflict in which symbionts or selfish genes disable ribosomes through targeted mutation.

### Q2. Do these proteins, unlike TAL effectors, read bases on both DNA strands?

An unfamiliar recognition code could signal a new way of gripping DNA. A bacterial TAL effector tracks one strand [12], but the rules of mammalian zinc fingers, where His, Lys, or Arg recognizes G and Asn recognizes A [13], suggest another arrangement. In the *Wolbachia*-family repeats, His and Asn would specify C and T by touching the complementary strand, whereas the Lys or Arg tentatively linked to G would touch G itself. An answer might reveal a modular, two-strand reader built from familiar contacts.

## Data sources

### D1. INSDC insect assemblies

935 public insect genome assemblies, 530 genera, for repeat arrays and 18S and 28S rRNA base counts

### D2. Re-extraction sample

39 of the insect assemblies, drawn at random, whose sequence was searched again with separate programs to check changed-base calls and array sequences (a check apart from the raw reads of 107 species)

- [GCA_944319705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944319705.1/)
- [GCA_958431115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_958431115.1/)
- [GCA_910592295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910592295.1/)

### D3. Newer arthropod assemblies

1,916 arthropod assemblies released since Sep 3, 2025, of species not used before, for the blind test

## References

1. Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Two hypervariable residues in each tandem repeat of *Xanthomonas* TAL effectors recognized one target base pair, which enabled the design of artificial effectors with new specificities. [Link](https://doi.org/10.1126/science.1178811)
2. Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” In *Xanthomonas* TAL effectors, a repeat-variable pair of residues specified each target nucleotide, one pair per nucleotide, with no apparent context dependence. [Link](https://doi.org/10.1126/science.1178817)
3. Wicky et al. 2013, PLoS ONE. “TAL Effectors Specificity Stems from Negative Discrimination.” Simulations of TAL–DNA crystal structures showed the first RVD residue made no direct DNA contact, stabilizing the loop, whereas residue 13 contacted nucleobases. [Link](https://doi.org/10.1371/journal.pone.0080261)
4. de Lange et al. 2014, Nucleic Acids Research. “Programmable DNA-binding proteins from *Burkholderia* provide a fresh perspective on the TALE-like repeat domain.” *Burkholderia rhizoxinica* Bat1 and Bat2 repeats, under 40% identical to TALE repeats, bound DNA using the same RVD code as TALEs, and Bat1 was reprogrammable. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4066763/)
5. Juillerat et al. 2014, Scientific Reports. “BurrH: a new modular DNA binding protein for genome engineering.” Characterized BurrH, a modular DNA-binding protein from *Burkholderia rhizoxinica* with highly polymorphic targeting modules, and engineered it into designer nucleases for targeted mutagenesis. [Link](https://doi.org/10.1038/srep03831)
6. Stella et al. 2014, Acta Crystallographica Section D. “BuD, a helix–loop–helix DNA-binding domain for genome modification.” Crystal structures showed BurrH repeat specificity governed by a single position-13 residue, and arrays redesigned with this one-residue code bound targets specifically. [Link](https://doi.org/10.1107/S1399004714011183)
7. Duplouy et al. 2013, BMC Genomics. “Draft genome sequence of the male-killing *Wolbachia* strain wBol1 reveals recent horizontal gene transfers from diverse sources.” Contiguous wBol1-b-specific genes matched a fire ant gene whose highly repetitive central region resembled *Rickettsia massiliae dnaE2*, leaving their transfer history unresolved. [Link](https://doi.org/10.1186/1471-2164-14-20)
8. Perycz et al. 2017, PLoS ONE. “A TALE-inspired computational screen for proteins that contain approximate tandem repeats.” A screen of about 47 million protein sequences searched only for approximate tandem repeats 30–43 residues long, recovering 82% of TALEs and three novel repeat types. [Link](https://doi.org/10.1371/journal.pone.0179173)
9. Hu et al. 2024, Nucleic Acids Research. “Systematic discovery of DNA-binding tandem repeat proteins.” TALE-like STAR proteins from a bacterium and a fungus recognized DNA following the TALE RVD code and were reprogrammable, whereas prokaryotic mTERF-like tandem-repeat pTERF proteins bound specific DNA motifs. [Link](https://doi.org/10.1093/nar/gkae710)
10. Mok et al. 2020, Nature. “A bacterial cytidine deaminase toxin enables CRISPR-free mitochondrial base editing.” Fusions of TAL effector arrays, halves of the bacterial deaminase DddA, and a uracil glycosylase inhibitor converted C•G to T•A at targets in human mitochondrial DNA. [Link](https://doi.org/10.1038/s41586-020-2477-4)
11. Powers and Noller 1990, Proceedings of the National Academy of Sciences. “Dominant lethal mutations in a conserved loop in 16S rRNA.” In *Escherichia coli*, expressing 16S rRNA genes mutated at G530 was dominant lethal, and ribosomes with A at this position were severely impaired in forming or maintaining polysomes. [Link](https://doi.org/10.1073/pnas.87.3.1042)
12. Deng et al. 2012, Science. “Structural Basis for Sequence-Specific Recognition of DNA by TAL Effectors.” In a crystal structure, the repeats of a bacterial TAL effector formed a superhelix that tracked the sense strand, with residue 13 making the base-specific contact. [Link](https://doi.org/10.1126/science.1215670)
13. Zhang et al. 2024, Current Opinion in Structural Biology. “Updated understanding of the protein – DNA recognition code used by C2H2 zinc finger proteins.” A review of C2H2 zinc fingers, the largest mammalian family of DNA-binding transcription factors, reported that arginine, lysine, or histidine recognized guanine, and asparagine or glutamine recognized adenine. [Link](https://doi.org/10.1016/j.sbi.2024.102836)

## Related conjectures

- [37. *Wolbachia* TALE-like proteins may cause targeted, heritable mutations in insect rRNA genes](../../02-gene-editors/037-tale-like-repeat-proteins-of-wolbachia/conjecture.md)
- [133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats](../../02-gene-editors/133-tal-like-repeats-in-plankton-mobile-genes/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [6. Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages](../../02-gene-editors/006-a-repeat-code-in-phages/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/23

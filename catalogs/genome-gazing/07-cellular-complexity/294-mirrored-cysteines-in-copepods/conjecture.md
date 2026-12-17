---
id: 294
title: "Copepod proteins with mirrored cysteine spacing may fold into exceptionally long β-hairpins held by disulfide ladders"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Invertebrates", "Protein structure", "Marine", "Protein folds", "Repeat proteins", "Structural biology", "Comparative genomics", "Disulfide bonds", "Protein folding", "Secreted proteins", "Copepod crustaceans", "Animals", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures", "Mass spectra", "Single-cell data", "RNA reads"]
related: [188, 45, 164, 20]
version: 3
released_at: "2026-12-17T16:21:57Z"
source: "https://conjectures.claude.com/genome-gazing/294"
---

# 294. Copepod proteins with mirrored cysteine spacing may fold into exceptionally long β-hairpins held by disulfide ladders

## Teaser

A simple symmetry in a protein's sequence could specify its overall fold.

## Significance if true

Most proteins adopt a compact shape around a hydrophobic core. If the conjecture is correct, a protein from tiny crustaceans called copepods would instead fold in half to form one long hairpin. Because the cysteines in the two halves are spaced as mirror images, every cysteine would face a partner. A ladder of disulfide bonds between these partners, rather than a hydrophobic core, would hold the halves together. A protein’s fold could thus be specified by a simple symmetry in its sequence.

## Summary

Ladders of disulfides are known from small antimicrobial β-hairpins [1], and symmetrically spaced cysteines occur in some short helical peptides [2]. Nine copepod genomes, together with mass spectra from two species, now reveal long proteins with such symmetry. Each genome yielded 11–32 genes for predicted secreted proteins in which the cysteine spacing along one half, or arm, recurs in reverse along the other (Fig. 1a). Across dozens of copepod species, the two arms also carry complementary charges where they would touch if paired. In a 250-residue protein of the copepod *Tigriopus californicus*, each of the 18 cysteines has a mirror partner on the other arm, and structure models bring the partners face to face. This protein may therefore fold as one long β-hairpin, in which the partners bond to form a ladder of nine disulfides (Fig. 1a).

![Beside a typical compact protein and a small antimicrobial β-hairpin, a copepod protein with 18 cysteines spaced as mirror images about a central bend folds into a proposed long hairpin with nine dashed disulfide rungs, also shown as a ribbon drawing of its predicted structure, above bars showing opposite charges in 96% of charged pairs that would touch against 57% of control pairs, and the copepod pattern in all nine copepod genomes against 4 of 271 other invertebrate genomes.](figures/figure.svg)

**Fig. 1.** A copepod protein with mirrored cysteine spacing may form one long β-hairpin held by nine disulfides. (a) In this 250-residue *Tigriopus californicus* protein, the intervals (in residues) between cysteines (C) along one half, or arm, recur in reverse along the other. Arcs join equal intervals, and chain ends are shortened. Folding the observed sequence (solid) in half into the proposed hairpin (dashed) would pair all 18 cysteines, as in its AlphaFold model (bottom, residues 40–250). Known folds appear at left. (b) Across 37 copepod species, charges are opposite in 503 of 522 charged residue pairs (96%) predicted to touch between the arms, compared with 223 of 394 control pairs (57%), whose side chains would lie apart. (c) A search for the copepod pattern of mirrored cysteines found matches in all nine copepod genomes (11–32 genes each) but in only 4 of 271 control genomes from other invertebrates.

## Outcome

**Being tested** *by* Johns Hopkins University

## Evidence

### E1. Nine copepod genomes each yielded 11–32 genes for long, predicted secreted proteins with mirrored cysteine spacing.

The predicted proteins typically have a secretion signal and two arms that meet at a central bend. Their cysteines lie mostly 8–20 residues apart, and the intervals along one arm recur in reverse along the other. In a 250-residue protein of *Tigriopus californicus*, for example, all 18 cysteines are mirrored about a single point (Fig. 1a). These cysteines could pair in 34 million ways, but the symmetry picks out just one. Even in the longest protein, a *Tigriopus* chain of 1,334 residues, the arms match at all 72 intervals, defining 73 cysteine pairs. The spacing is also conserved, as nine species from four copepod orders have all or part of the same series of 12 intervals. Likewise, a search trained on copepod sequences still found 10–33 genes per genome when that genome’s taxonomic order was excluded from training. By contrast, the search gave matches in only 4 of 271 genomes from other invertebrates, and the two examined were DNA repeats (Fig. 1c). However, the search misses a different mirrored-cysteine family in springtails. Copepods of different orders thus share a protein architecture that offers each cysteine a specific partner on the other arm.

**Limitations.** The mirrored spacing could arise from repetitive sequence without any pairing of the arms. Paired arms should evolve together, yet only 3 of 39 length changes in one arm were matched in the other.

- **Data:** Genome assemblies (D1); UniProt (D2); RefSeq (D3)
- **Inputs:** Nine genome assemblies from copepods and 271 from other animals, most retrieved in October 2026. Among the copepods were *T. californicus* (GCF_007210705.1), the salmon louse *Lepeophtheirus salmonis* (GCF_016086655.4), and *Apocyclops royi* (GCA_900607525.1). The 250-residue protein (A0A553NCY7), its relatives A0A553PNG6 and A0A553P8R4, and the longest protein (XP_059082307.1) were examined individually.
- **Method:** Cysteine intervals were read outward from the central bend and compared between the arms. A custom program was trained on five of the copepod genomes and used to search translated assemblies for loci that encode both arms in order. DNA repeats were removed with a post hoc filter, and the search was run again with each genome’s taxonomic order excluded from training. In preset tests, related proteins were compared for matched length changes.
- **Outputs:** Number of matching loci in each genome, cysteine intervals and predicted partners in each protein, and numbers of changes that were or were not matched between the arms.

### E2. Copepod protein sequences show that mirrored arms from the same gene also carry complementary charges where they would touch.

In sequences from 37 copepod species, the two arms were aligned by their cysteines as antiparallel β-strands. In this alignment, each residue has two diagonal neighbors on the other arm, but the twist of such strands would bring the residue into contact with only one of them [3]. On this contact diagonal, 96% of charged residue pairs were complementary (503 pairs of opposite charge and 19 of like charge). On the control diagonal, where side chains would lie apart, the fraction was only 57% (223 pairs of opposite charge and 171 of like charge; Fig. 1b). In the 250-residue *Tigriopus* protein, charges alone selected nearly the same alignment, or register, as the cysteines did. Among related proteins, residues predicted to touch had swapped charges with each other 14 times, compared with only 4 swaps expected by chance. Finally, where paralogs differed on both arms, the complementarity was gene-specific. Arms from the same gene had opposite charges in most pairs (193 of 215), whereas arms from different paralogs had them in fewer than half (77 of 187; Fig. 2). Together, these results favor antiparallel pairing of the two arms that a gene encodes.

![Two bars, each beside a drawing of two antiparallel copepod protein arms, show that 90% of 215 charged residue pairs predicted to touch have opposite charges when both arms come from the same gene, against 41% of 187 when they come from different paralogs.](figures/ev-charges-chart.svg)

**Fig. 2.** In copepod proteins, arms (segments with mirrored cysteine spacing) from the same gene carry complementary charges. On the left, an arm (arrow) is aligned antiparallel with the other arm from the same gene or from a different paralog (the control), and dashed lines mark predicted contacts between illustrative charges. On the right, bars give the percentage of charged residue pairs predicted to touch that have opposite charges, counted where paralogs differ on both arms. Charges are opposite in 90% of same-gene pairs (193 of 215), compared with 41% of control pairs (77 of 187). Two protein families dominate these counts.

**Limitations.** Protein copies paired head to tail, as in the refolded rat peptide rattusin [4], would give the same charge pattern as a single-chain hairpin. Noncysteine residues identified the arms’ alignment in only 48% of cases, failing a blind test.

- **Data:** Sequence Read Archive (D9); Genome assemblies (D1); EukProt (D4); UniProt (D2)
- **Inputs:** A set of 199 mirrored segments (three cysteine intervals per arm) translated from assembled public RNA-seq runs of 37 copepod species; paralogs that differ on both arms; and the 250-residue *T. californicus* protein (A0A553NCY7) and its relatives.
- **Method:** Using only cysteine positions, a custom program aligned the arms in antiparallel orientation. Contacts were predicted from the published pairing preferences of antiparallel β-strands [3][5], with the contact diagonal preset before the 37 species were examined. Pairs of opposite and like charge were then counted on each diagonal. Separately, each arm was scored against its partner arm from the same gene and from a paralog.
- **Outputs:** Numbers of residue pairs with opposite and like charges for each diagonal and each source of the partner arm, the register selected without cysteines, and the number of charge swaps between related proteins.

### E3. Structure models bring the mirrored cysteines of the two arms face to face, as required for a ladder of disulfides.

Published AlphaFold models of 13 *Tigriopus californicus* proteins paired the cysteines as their mirrored spacing predicts. In all 111 confidently assigned pairs, the partners lay face to face in a hairpin, closer together than other facing residues (4.0 Å compared with 4.5 Å). The predicted shape, a long, free-standing ribbon linked by disulfides, proved rare in a search of 2.3 million published AlphaFold models [6]. Copepods accounted for 13 of the 23 models with this shape. By contrast, the shape was not found among 381,078 models assigned to other animals. In new models built without homologs, a second predictor, Chai-1, likewise paired the mirrored cysteines, forming 91 of the 93 disulfides expected in segments of ten *Tigriopus* proteins. It also formed all 73 disulfides expected in a 1,334-residue *Tigriopus* protein when the inner and outer halves of its hairpin were modeled separately, but only 40 in a single whole-chain model. For the 250-residue *Tigriopus* protein, both Chai-1 and a third predictor, Boltz-2, placed all nine disulfides between the arms, as in its AlphaFold model (Fig. 3). A 44-residue repeat in this protein might allow the arms to slip, but shifting one arm by that length left only five possible bonds. The uneven spacing of the cysteines may therefore help to keep the arms in one alignment, or register.

![A predicted copepod protein forms one long, twisted hairpin with nine disulfides along its length, many times longer than the two-disulfide hairpin of protegrin-1 drawn below it at the same scale.](figures/ev-fold-structure.svg)

**Fig. 3.** A *Tigriopus californicus* protein is predicted to fold into one long hairpin closed by nine disulfides. The AlphaFold DB model (orange; A0A553NCY7, residues 40–250, mean pLDDT 84) is shown with bars at the predicted disulfides. Solved protegrin-1 (gray; PDB 1PG1), a pig defense peptide with two disulfides, is drawn at the same scale.

**Limitations.** The disulfides are predicted, not measured, and predictors can mispair repetitive sequences. Chai-1 wrongly paired two copies of the same arm in three of four controls, so its models cannot show whether the arms pair.

- **Data:** AlphaFold Database (D5); UniProt (D2); RefSeq (D3)
- **Inputs:** Models of 13 copepod proteins from the AlphaFold Database, and the 2.3 million cluster representatives in the published clustering of version 3 of that database [6]. New predictions used the 1,334-residue protein (XP_059082307.1) and segments of ten *Tigriopus* proteins.
- **Method:** The partner of each cysteine was preset from the mirrored spacing and compared with its partner in each model. Chai-1 [7] and Boltz-2 [8] were run without alignments of homologs. The published models were searched with a custom program for long, free-standing ribbons linked by disulfides. To assess other registers, one arm was shifted and the cysteines that still faced each other were counted.
- **Outputs:** Distances between facing residues, and counts of expected disulfides formed per model, ribbon models per taxon, and bonds retained after each shift.

### E4. Mass spectra show that two copepod species make mirrored-cysteine proteins and suggest that some are cleaved between their arms.

A published peptide library from *Tigriopus californicus* [9] contains 16 partly overlapping peptides unique to the 250-residue protein, from both arms. Relatives of this protein were sought in a reanalysis of spectra from one whole, ripe (yolk-bearing) *Pleuromamma xiphias* female. Of 37 candidate sequences, 8 were each matched by two or more peptides, compared with about 0.1 sequences expected by chance. In three of the eight, the peptides came from both arms. In a broader search that added a second, yolk-free female, peptide ends indicated that 13 proteins had been cleaved at a dibasic site in the loop between the arms. The mature forms of these proteins may therefore consist of two chains. The spectra also point to the ovary as one source. The best-detected proteins, whose genes are probably expressed there, gave 107 spectra in the ripe female but none in the other, where 67 spectra were expected. Other mirrored-cysteine proteins, however, occurred in both females, and data from the salmon louse, a parasitic copepod, point to the epidermis as a second source. In reanalyzed single-nucleus RNA-seq data from infested salmon skin [10], louse epidermal nuclei expressed mirrored-cysteine genes at 48 to 61 times the level in muscle, neuron, and gut nuclei. Together, these results suggest the egg coat and the cuticle as candidate locations for the proteins.

**Limitations.** The spectra cannot distinguish ordered ribbons from a cross-linked matrix because sample preparation broke any disulfides. Evidence for an epidermal source was mixed: louse epidermal nuclei supplied 40% of mirrored-cysteine transcripts, below the predicted 50% minimum.

- **Data:** Panorama Public (D6); PRIDE (D7); Transcriptome assemblies (D8); Sequence Read Archive (D9)
- **Inputs:** The depositors’ peptide library from *T. californicus* (PXD072693) [9]; tandem mass spectra from two whole *P. xiphias* females (PXD021156 and PXD005778) [11][12][13]; proteins predicted from 104 RNA-seq runs and the transcriptome assemblies GFCI01 and GJVP01; and 767 louse nuclei recovered from single-nucleus RNA-seq reads of salmon skin with young lice attached (SRP511961) [10].
- **Method:** Peptides from the ripe female were identified with a custom program at a 1% false discovery rate and matched against a preset list of 37 candidate sequences. Larger lists were then used to search the spectra of both females, and peptide ends within the loops were used to infer cleavage sites. After the single-nucleus reads had been mapped to the louse genome, cell types were assigned from marker genes, with the mirrored-cysteine genes masked. The preset thresholds for epidermal nuclei were fourfold enrichment and half of all mirrored-cysteine transcripts.
- **Outputs:** Peptides matched to each sequence and arm, spectral counts for each female, cleavage sites in the loops, and levels of mirrored-cysteine transcripts in each louse cell type.

## Validation

_None._

## Follow-ups

*If copepod proteins with mirrored cysteines fold as long hairpins closed by disulfide ladders…*

### Q1. Can separated hairpin arms find their own partners in a mixture, as DNA strands do?

A simple pairing rule would make some protein interactions as predictable as those of DNA. The copepod sequences hint at one, since charges tend to be more complementary between partner arms than between arms of related genes. Mixed and reannealed in vitro, 32 designed protein chains paired almost exclusively as intended [14], and synthetic oligomers sorted into matched ladders [15] whose rungs, like disulfides, could rearrange. Similar sorting could reveal a natural code in which cysteine spacing aligns β-strands and charge picks the partner.

### Q2. Do the long hairpins assemble into a protective mesh in the coats of copepod eggs?

Many copepods survive harsh seasons as eggs, so whole populations depend on the material enclosing the embryo. Chicken eggshell membranes contain a disulfide-rich protein with repetitive cysteine spacing [16], and in cuttlefish egg cases, cysteine-rich proteins help form a protective mesh [17]. Long, disulfide-braced hairpins would suit a similar mesh, and some of the copepod proteins probably come from the ovary. Such a role could give the fold a mechanical function and help explain how dormant *Diaptomus* copepod eggs can survive centuries in lake sediment [18].

## Data sources

### D1. Genome assemblies

Genomes of nine copepods and 271 other animals

- [GCF_007210705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_007210705.1/)
- [GCF_016086655.4](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016086655.4/)
- [GCA_900607525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900607525.1/)

### D2. UniProt

Sequences of copepod mirrored-cysteine proteins and relatives

- [A0A553NCY7](https://www.uniprot.org/uniprotkb/A0A553NCY7)
- [A0A553PNG6](https://www.uniprot.org/uniprotkb/A0A553PNG6)
- [A0A553P8R4](https://www.uniprot.org/uniprotkb/A0A553P8R4)
- [Q9BLZ1](https://www.uniprot.org/uniprotkb/Q9BLZ1)

### D3. RefSeq

Sequence of the longest mirrored-cysteine protein

- [XP_059082307.1](https://www.ncbi.nlm.nih.gov/protein/XP_059082307.1)

### D4. EukProt

Predicted protein sets of eukaryotes

### D5. AlphaFold Database

Predicted structures of copepod proteins and 2.3 million clustered models

### D6. Panorama Public

Peptide library of Tigriopus californicus

- [PXD072693](https://panoramaweb.org/Tical2026.url)

### D7. PRIDE

Mass spectra of two whole Pleuromamma xiphias females

- [PXD021156](https://www.ebi.ac.uk/pride/archive/projects/PXD021156)
- [PXD005778](https://www.ebi.ac.uk/pride/archive/projects/PXD005778)

### D8. Transcriptome assemblies

Pleuromamma transcripts used to identify peptides

- [GFCI01](https://www.ncbi.nlm.nih.gov/Traces/wgs/GFCI01)
- [GJVP01](https://www.ncbi.nlm.nih.gov/Traces/wgs/GJVP01)

### D9. Sequence Read Archive

Single-nucleus RNA-seq of salmon skin bearing young salmon lice

- [SRP511961](https://www.ncbi.nlm.nih.gov/sra/?term=SRP511961)

### D10. Structures shown

Experimental structures and predicted models drawn in the figures

- [A0A553NCY7](https://alphafold.ebi.ac.uk/entry/A0A553NCY7)
- [1PG1](https://www.rcsb.org/structure/1PG1)

## References

1. Panteleev et al. 2015, Acta Naturae. “Structure and Biological Functions of β-Hairpin Antimicrobial Peptides.” The review classified animal β-hairpin antimicrobial peptides by one to four stabilizing disulfide bonds. [Link](https://doi.org/10.32607/20758251-2015-7-1-37-47)
2. Zhu et al. 2026, Frontiers in Microbiology. “New potential antimicrobial peptides with mirror-symmetrical structure in fungi and insects.” Genome searches identified hairpin loop peptides with three nested disulfides between mirror-symmetric cysteines linking two helices in fungi, aphids, *Daphnia* and other invertebrates, probably acquired by horizontal transfer. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13357843/)
3. Syud et al. 2001, Journal of the American Chemical Society. “Interstrand Side Chain−Side Chain Interactions in a Designed β-Hairpin: Significance of Both Lateral and Diagonal Pairings.” Mutating side chains in a designed beta-hairpin showed that a diagonal Tyr-Lys interstrand contact, arising from right-handed strand twist, stabilized the folded conformation. [Link](https://doi.org/10.1021/ja0109803)
4. Min et al. 2017, Scientific Reports. “Rattusin structure reveals a novel defensin scaffold formed by intermolecular disulfide exchanges.” Solution NMR of refolded synthetic rat rattusin showed a C2-symmetric homodimer in which ten cysteines formed five intermolecular disulfides (I-V′, II-IV′, III-III′, IV-II′, V-I′). [Link](https://doi.org/10.1038/srep45282)
5. Hutchinson et al. 1998, Protein Science. “Determinants of strand register in antiparallel β‐sheets of proteins.” Statistical analysis of inter-strand residue pairs found Cys-Cys, aromatic-Pro, Thr-Thr and Val-Val preferred non-hydrogen-bonded sites, while glycine and aromatic pairs favored hydrogen-bonded sites. [Link](https://doi.org/10.1002/pro.5560071106)
6. Barrio-Hernandez et al. 2023, Nature. “Clustering predicted structures at the scale of the known protein universe.” Clustered all 214 million AlphaFold database structures by sequence then Foldseek structural alignment, yielding 2.30 million non-singleton clusters released publicly, 31% lacking annotation. [Link](https://doi.org/10.1038/s41586-023-06510-w)
7. Chai Discovery et al. 2024, bioRxiv. “Chai-1: Decoding the molecular interactions of life.” Introduced Chai-1, a model that predicts the structures of proteins and their complexes, with or without alignments of homologs. [Link](https://doi.org/10.1101/2024.10.10.615955)
8. Passaro et al. 2025, bioRxiv. “Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction.” Introduced Boltz-2, an open model that predicts biomolecular structures and binding affinity. [Link](https://doi.org/10.1101/2025.06.14.659707)
9. Terry et al. 2026, Physiological Genomics. “Antagonistic effects of hypersalinity on heat tolerance in a copepod emerge from nonadditive protein abundance changes.” Measured protein abundance in *Tigriopus californicus* under salt and heat stress and deposited the peptide library as PXD072693. [Link](https://doi.org/10.1152/physiolgenomics.00005.2026)
10. Salisbury et al. 2024, BMC Biology. “Keratinocytes drive the epithelial hyperplasia key to sea lice resistance in coho salmon.” Single-nucleus RNA sequencing of louse-attached skin and fin from *Lepeophtheirus salmonis*-exposed Atlantic and coho salmon showed keratinocytes driving coho epithelial hyperplasia; raw reads were deposited in GEO. [Link](https://doi.org/10.1186/s12915-024-01952-8)
11. Maas et al. 2018, Biological Bulletin. “Variations in Copepod Proteome and Respiration Rate in Association with Diel Vertical Migration and Circadian Cycle.” Compared the proteomes of *Pleuromamma xiphias* just after arrival at the surface at night and six hours later and deposited the spectra as PXD005778. [Link](https://doi.org/10.1086/699219)
12. Maas et al. 2024, Molecular Ecology. “Diel metabolic patterns revealed by in situ transcriptome and proteome in a vertically migratory copepod.” Profiled the transcriptomes and proteomes of *Pleuromamma xiphias* collected at sea across its daily migration and deposited the spectra as PXD021156. [Link](https://doi.org/10.1111/mec.17284)
13. Timmins-Schiffman et al. 2024, Journal of Proteome Research. “Removal of Exogenous Stimuli Reveals a Canalization of Circadian Physiology in a Vertically Migrating Copepod.” Compared the proteomes of ocean-caught and dark-incubated *Pleuromamma xiphias*. [Link](https://doi.org/10.1021/acs.jproteome.4c00086)
14. Chen et al. 2018, Nature. “Programmable design of orthogonal protein heterodimers.” After 32 chains from 16 designed helical protein heterodimers were mixed, denatured, and reannealed in vitro, almost all observed interactions were between the intended partners. [Link](https://doi.org/10.1038/s41586-018-0802-y)
15. Leguizamon and Scott 2020, Nature Communications. “Sequence-selective dynamic covalent assembly of information-bearing oligomers.” Several synthetic oligomers simultaneously paired with their complementary strands, forming in-register ladders with covalent rungs, when a reagent first separated the strands and then catalyzed bond rearrangement. [Link](https://doi.org/10.1038/s41467-020-14607-3)
16. Kodali et al. 2011, PLoS ONE. “A Novel Disulfide-Rich Protein Motif from Avian Eggshell Membranes.” Chicken eggshell membranes contained a protein with repetitive cysteine patterns, and a recombinant fragment adopted a highly anisotropic fold that was lost when its eight disulfides were reduced. [Link](https://doi.org/10.1371/journal.pone.0018187)
17. Cornet et al. 2015, PLoS ONE. “How Egg Case Proteins Can Protect Cuttlefish Offspring?” Cysteine-rich egg case proteins of the cuttlefish *Sepia officinalis* formed a network resembling the protective mesh of the egg capsule and inhibited the growth of Gram-negative bacteria. [Link](https://doi.org/10.1371/journal.pone.0132836)
18. Hairston et al. 1995, Ecology. “Age and Survivorship of Diapausing Eggs in a Sediment Egg Bank.” Diapausing *Diaptomus* copepod eggs from dated sediments of two Rhode Island lakes hatched at ages of up to 332 years, with estimated annual mortality of 1.1% and 1.5%. [Link](https://doi.org/10.2307/1940704)

## Related conjectures

- [188. Peptide repeats in a *Bifidobacterium* protein family may pair by a one-to-one code, like DNA bases](../../07-cellular-complexity/188-complementary-repeats-in-protein-hairpins/conjecture.md)
- [45. Two proteins of some aquatic phages may pair residue by residue as long antiparallel strands](../../06-mobile-dna/045-phage-proteins-that-may-pair-like-dna-strands/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [20. Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs](../../01-genetic-codes/020-glutamine-at-stop-codons/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Copepod proteins with mirrored cysteine spacing may fold into exceptionally long β-hairpins held by disulfide ladders (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/294

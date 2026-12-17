---
id: 271
title: "Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Invertebrates", "Gene evolution", "Signaling and physiology", "Protein structure", "Marine", "Gene gain and loss", "Membrane proteins", "Neuroscience", "Molecular evolution", "Ion-channel biology", "ionotropic glutamate receptors", "potassium selectivity filter", "Cnidaria", "Cnidarians: corals, sea anemones, hydroids", "Animals", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures", "Single-cell data"]
related: [208, 22, 35, 286]
version: 3
released_at: "2026-12-17T16:21:42Z"
source: "https://conjectures.claude.com/genome-gazing/271"
---

# 271. Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels

## Teaser

Ten cnidarian genomes each contain dozens of glutamate-receptor-like genes, most of which encode the complete filter motif that potassium channels use to exclude sodium.

## Significance if true

Ionotropic glutamate receptors excite animal neurons by opening a nonselective pore when glutamate binds, letting sodium in. By contrast, potassium channels typically silence cells, because a pore motif called the selectivity filter lets potassium out while excluding sodium. If the conjecture is correct, some relatives of glutamate receptors in cnidarians such as corals and sea anemones would combine the two mechanisms by opening a potassium-selective pore when a ligand binds. Animals would thus use the glutamate-receptor architecture for both excitation and inhibition.

## Summary

Animal ionotropic glutamate receptors (iGluRs) are thought to have lost the potassium selectivity filter [1] that their bacterial relative GluR0 retains [2]. Even a rotifer iGluR that has part of the filter motif is only weakly selective for potassium [3]. However, searches of ten cnidarian genomes now reveal a distinct family of iGluR-like genes, 34–81 per genome, most of which encode the complete motif (Fig. 1a). AlphaFold models of five members show the pore joined to a putative ligand-binding domain as in iGluRs, and the family does not conserve the arginine that normally binds glutamate. In addition, single-cell RNA-seq data link the family to neurons in four cnidarians (Fig. 1c) and to mature stinging cells in one of them. Some of these cnidarian proteins may thus be potassium-selective channels that open in response to a small extracellular ligand and silence cells by letting potassium out (Fig. 1a).

![A typical glutamate receptor without a potassium filter lets sodium in and excites a cell, whereas a cnidarian relative with the filter motif TTVGYGD may bind an unknown ligand, let potassium out and silence the cell, above bars showing all six potassium channel hallmarks in most family pores and enrichment of family genes in neurons of four cnidarians.](figures/figure.svg)

**Fig. 1.** Some cnidarian relatives of ionotropic glutamate receptors (iGluRs) may be ligand-gated K⁺ channels. (a) Typical iGluRs excite cells by admitting Na⁺, whereas these relatives (34–81 per genome) mostly carry the complete K⁺ selectivity filter motif (448 of 478 pores, consensus shown) and are proposed (dashed) to silence cells by releasing K⁺. (b) Bars count hallmarks per pore; the hallmarks are six residues characteristic of K⁺ channels but neither necessary nor sufficient for selectivity. Most scored pores of iGluR relatives have all six, versus five in bacterial GluR0 and two each in hERG and AvGluR1. Pore counts in both panels include acorn worm sequences. (c) In single-cell RNA-seq data, iGluR relatives are overrepresented in neuronal co-expression modules in *Hydractinia* (odds ratio 4.6) and, depending on cluster annotation, enriched in neuron clusters in *Hydra*, *Nematostella*, and *Stylophora* (6.4–11). Control genes (odds ratio 1, no enrichment) are all genes assigned to modules in *Hydractinia* and expression-matched genes in the other species. n, genes per species.

## Outcome

_None._

## Evidence

### E1. Genomes of ten cnidarians share a large family of iGluR-like genes, most of which encode the complete filter motif of potassium channels.

A search with full-length sequence profiles of the family found 34–81 genes in each of the ten genomes (Fig. 2a). A stricter search with a single profile built from *Nematostella* genes found 27–75 genes in nine of these genomes and 15–41 in six further cnidarian genomes, the fewest in the soft coral *Xenia*. When 1,130 eukaryotic genomes were searched with a profile of the putative ligand-binding domain alone, all the genes found came from cnidarians except for three in two acorn worms (Fig. 2a). In most of the proteins found with this profile, a pore divided the binding domain into two segments, as in iGluRs (Fig. 2b). The sequence of this pore, however, resembled that of a potassium channel: across nine of the cnidarians and both acorn worms, 448 of 478 pores had the complete filter motif ending in GYGD (consensus TTVGYGD). By comparison, the rotifer receptor AvGluR1 has GYG within an incomplete motif (TIVGYGA) and lets sodium through [3]. Because GYG alone does not ensure selectivity, the pores were also checked for six residues in and near the filter that are hallmarks of potassium channels. AvGluR1 has two of these hallmarks, whereas the potassium-selective bacterial receptor GluR0 has five. Most pores in the family had all six (386 of the 452 that match a looser filter pattern ending in GYG or its variant GFG; Figs. 1b, 2b). A typical member thus combines the domain order of an iGluR with the filter sequence of a potassium channel.

![Bars show 34 to 81 iGluR-like genes in each of ten cnidarians against three in two acorn worms and none found in the other eukaryotes searched, beside a protein map whose pore holds the filter motif (consensus TTVGYGD, complete in 448 of 478 pores) and bars of potassium channel hallmarks: all six in 386 of 452 family pores, five in potassium-selective GluR0 and two in sodium-permeable AvGluR1.](figures/ev-census-chart.svg)

**Fig. 2.** Ten cnidarians share many ionotropic glutamate receptor (iGluR)-like genes, most encoding the complete K⁺ channel filter motif. (a) Full-length searches found 34–81 genes per cnidarian. Among 1,130 eukaryotic genomes, a binding-domain search found only three genes outside cnidarians, in acorn worms. (b) The diagram shows typical domain order and the consensus motif in nine cnidarians and two acorn worms. Bars count hallmarks, six residues characteristic of K⁺ channels. Of 452 iGluR-like pores matching a looser filter pattern, 386 have all six, whereas the control receptors GluR0 (K⁺-selective) and AvGluR1 (Na⁺-permeable) have five and two, respectively. The family’s selectivity is untested.

**Limitations.** Sequence alone does not establish potassium selectivity, so these untested pores could still conduct sodium. Transplanting the core of the filter motif (TVGYG) did not make AMPA- or NMDA-type iGluRs selective for potassium [4].

- **Data:** RefSeq genomes; Cnidarian RefSeq genomes (D1)
- **Inputs:** Longest isoforms of 22.5 million genes from 1,130 chromosome-level RefSeq genomes, 540 of them from chordates and none from annelids, brachiopods, or calcareous sponges. (A separate search found family genes in two calcareous sponges, *Sycon ciliatum* and *Leucosolenia botryoides*.) Pores were examined in two acorn worm assemblies and nine cnidarian assemblies (GCF_036669905.1, GCF_964030605.1, GCF_038396675.1, GCF_029227915.1, GCF_036669925.1, GCF_036669935.1, GCF_932526225.1, GCF_036669915.1, GCF_958299795.1), and genes were also counted in one further *Acropora* assembly. The stricter search covered the nine cnidarian assemblies and six further ones (GCF_009602425.1, GCF_001417965.1, GCF_002571385.2, GCF_002042975.1, GCF_004324835.1, GCF_021976095.1).
- **Method:** The full-length search used three profile hidden Markov models in pyhmmer and required 55% coverage and a G[YF]G pore motif, after which eight conventional iGluRs were removed manually. The stricter search used one profile (463 states), built by iterated search of *Nematostella* proteins from one family member. It counted a gene if its longest isoform scored at least 200 bits, aligned in one stretch that spanned states 115–400, and scored higher than on a profile of conventional iGluRs; no filter motif was required. The search with the binding domain profile used one pass (E < 10⁻⁵). A filter was counted as complete if it matched [TSA][TS][VIL]GYGD. Hallmarks were scored without gaps at the positions of Trp67, Trp68, Thr75, Val76, Tyr78, and Asp80 in the potassium channel KcsA, with Ile or Leu also accepted at Val76 and Phe at Tyr78. Intron positions were compared with those of voltage-gated potassium (Kv) channel genes.
- **Outputs:** Number of family genes per genome, domain order per gene, filter sequence and number of hallmarks per pore, and shared intron positions.

### E2. AlphaFold models of five family members show the pore joined to the putative ligand-binding domain as it is in iGluRs.

All five models, four of them from cnidarians, shared two features with experimental structures of animal iGluRs and a plant relative: the pore was inserted into the same loop of the binding domain, and it was inverted relative to the pore of a potassium channel (Fig. 3a). In the model from the sea anemone *Actinia*, the pore and binding domain also formed a fold resembling that of the rat iGluR GluA2 (best fit, root-mean-square deviation of 4.8 Å over 318 residues). Depending on the conformation of GluA2, the similarity score (TM-score) was 0.46–0.58, compared with 0.22–0.25 for a control with the residue order reversed, but 0.49 for a bacterial binding protein without a pore (*Escherichia coli* GlnH, PDB 1WDN; Fig. 3b). In all five models, however, the pore helix and filter had the shape seen in the potassium channel KcsA (Fig. 3a). These two elements deviated from KcsA by only 0.20–0.33 Å, compared with 1.09 Å for the nonselective channel NaK. The models thus place a KcsA-like filter within an iGluR-like architecture.

![Three plain protein shapes in a membrane show that animal iGluRs and all five iGluR-like models carry the pore in the same loop of the binding domain, inverted relative to the potassium channel KcsA, beside bars of TM-scores: 0.46–0.58 for the Actinia model against rat GluA2, 0.22–0.25 for a reversed control and 0.49 for poreless GlnH.](figures/ev-structures-chart.svg)

**Fig. 3.** AlphaFold models of five proteins related to ionotropic glutamate receptors (iGluRs) show an iGluR-like architecture, although three used iGluR templates. (a) The models’ pores insert into the same binding-domain loop as in animal iGluRs and are inverted relative to the pore of the potassium channel KcsA, but have KcsA-like selectivity filters. Dashed outlines mark predictions. (b) Fold similarity (TM-score) to the rat iGluR GluA2 is 0.46–0.58 for the sea anemone *Actinia* model across GluA2 conformations, compared with 0.22–0.25 for a control with the residue order reversed, but 0.49 for GlnH, a bacterial binding protein without a pore.

**Limitations.** The predicted architecture could reflect bias from iGluR templates, although the channel fold also appeared without them. The KcsA-like filter shape says nothing about potassium selectivity, because AlphaFold gives that shape to any TVGYG sequence.

- **Data:** AlphaFold models; GluA2 cryo-EM structure (D4); Protein Data Bank
- **Inputs:** AlphaFold models from the cnidarians *Clytia* (A0A7M5WU49), *Actinia* (A0A6P8IQF3) and *Pocillopora* (A0A3M6UNU5, A0A3M6U2E0) and from the annelid *Dimorphilus* (A0A7I8VUK0). Experimental structures of GluA2 (rat, cryo-EM, PDB 5WEO), GluK2, GluN1, GluN2B, and plant GLR3.4 and, for the filter comparison, of KcsA, Kv1.2-2.1, MthK, KirBac, and NaK.
- **Method:** Models were superposed on the experimental structures as rigid bodies, region by region, and the overall fits used *Actinia* residues 806–1222 and GluA2 chains A and B. Pore orientation was determined from the position of the binding domain after KcsA Gly77 had been paired with the first glycine of GYGD. Searches for similar structures used Foldseek.
- **Outputs:** RMSD and TM-score for each superposition, and the insertion loop, pore orientation and filter RMSD for each model.

### E3. Phylogenetic trees nevertheless place the family outside conventional animal iGluRs, and alignments indicate that the glutamate-binding arginine is not conserved.

A search of UniProt for the family recovered 508 animal sequences with the filter. Of these, 498 came from 13 cnidarians and the rest from a few bilaterians (annelids, a brachiopod, and an acorn worm). In phylogenetic trees, the family fell in a clade that excluded even the conventional iGluRs of cnidarians but included two filterless sequences from the rotifer *Brachionus*. For the larger set of sequences, this clade had 100% ultrafast bootstrap support in the three full IQ-TREE analyses that converged, and 97.7–99.9% support in the FastTree and reduced trees. An alternative placement within animal iGluRs was rejected with each of two alignments (approximately unbiased test, *P* = 0.003 and 0.033). The divergence extends to the binding pocket. In the iGluR GluA2, an acidic residue (Glu705) holds the amine of glutamate, and an arginine (Arg485) holds its carboxylate [5]. The Glu705 position was still acidic (aspartate) in 80% of family members, but the Arg485 position was the most variable in the pocket. The proteins therefore probably do not bind glutamate in the usual way.

**Limitations.** The family could be a fast-evolving lineage of animal iGluRs misplaced by long-branch attraction. No ligand has been identified, so the proteins may be regulated leak channels or adhesion sensors, not ligand-gated channels.

- **Data:** UniProt TrEMBL; Ligand-gated channel Pfam model (D6); Pfam-A
- **Inputs:** All of TrEMBL, queried with residues 95–560 of *Clytia* A0A7M5WU49. Trees used sets of 139 and 240 sequences, the larger of which included 18 conventional cnidarian iGluRs. A filterless member (XP_020899710) of a previously reported class of cnidarian-specific iGluRs [6] was also examined.
- **Method:** The profile search used two passes of HMMER and required 60% coverage. Trees were built from four alignments of the larger set (two aligners, each on the whole core and on the binding domain alone; FastTree and IQ-TREE), and from the smaller set with IQ-TREE (LG+G4, or LG+C20+F+G for 72 of the sequences). The approximately unbiased tests used reduced sets of 106 and 107 sequences drawn from the larger set, one for the whole core and one for the binding domain.
- **Outputs:** Number of family sequences per taxon, clade support and topology tests per tree, and amino acid frequencies at each pocket position.

### E4. Single-cell RNA-seq links the family to neurons in four cnidarians and to mature stinging cells in one of them, *Hydractinia*.

In a reanalysis of a single-cell atlas of the hydroid *Hydractinia* [7], genes were assigned to cell types through their coexpression modules. Of the 50 family genes that could be assigned, 47 mapped to neurons or to mature stinging cells (nematocytes), and none mapped to developing stinging cells (Fig. 4a). Relative to all assigned genes, the family was overrepresented in the modules of both neurons (odds ratio 4.6, *P* = 9 × 10⁻⁷) and mature stinging cells (odds ratio 15, *P* = 2 × 10⁻¹⁷; Fig. 4b). The link to neurons recurred in public single-cell data from three other cnidarians. In *Hydra*, 19 of 27 detected family genes were enriched at least twofold in neuron clusters, as were 15 of 35 in the coral *Stylophora* and 22 of 36 in the sea anemone *Nematostella* (Fig. 4a). Each proportion exceeded that of expression-matched control genes (odds ratios 6.4 to 11; Fig. 4b).

![Stacked bars show iGluR-like genes linked to neurons in Hydractinia (21 of 50), Hydra (19 of 27), Stylophora (15 of 35) and Nematostella (22 of 36) and to mature but not developing stinging cells in Hydractinia (26 and 0 of 50), beside odds ratios of 4.6 and 15 in Hydractinia and 6.4 to 11 in the other three species, against control genes at 1.](figures/ev-atlases-chart.svg)

**Fig. 4.** Single-cell RNA-seq links ionotropic glutamate receptor (iGluR)-like genes to cnidarian neurons and, in *Hydractinia*, mature stinging cells. (a) Of 50 iGluR-like genes assigned to co-expression modules in one *Hydractinia* atlas, 21 map to neurons and 26 to mature stinging cells. For other species, filled bars count detected iGluR-like genes enriched at least twofold in neuron clusters, a result sensitive to cluster annotation. (b) Odds ratios compare iGluR-like genes with all assigned genes in *Hydractinia* (mature stinging cells, 15, and neurons, 4.6) or with expression-matched genes, which have similar total RNA counts, in the other species (6.4–11).

**Limitations.** The link to neurons outside *Hydractinia* may reflect how cell clusters were labeled, because it weakened or disappeared under other labeling rules. In excitable cells pooled from a *Nematostella* atlas [8], family genes were less enriched than expected.

- **Data:** Hydractinia cell atlas (D5); Single-cell atlases; PubMed Central supplements
- **Inputs:** Co-expression (WGCNA) modules for 7,003 of 20,492 *Hydractinia symbiolongicarpus* genes, from the supplementary table of an atlas that reports 7,547 (PMC11876637) [7]. Single-cell count matrices from GEO for *Hydra vulgaris* (GSE300723), *Stylophora pistillata* (GSE166901) and *Nematostella* (adult oral-disc cells sorted on a neuronal reporter, GSE316975; gastrula-stage embryos, GSE284212). Further tests used a *Nematostella* atlas [8], sorted-cell transcriptomes [9] and raw reads from *Nematostella* Pou4 mutants (PRJEB36185) and single *Hydra* cells (PRJNA614614). The promoter tests used ATAC-seq reads from Elav-positive and Elav-negative *Nematostella* cells (SRR6502906–SRR6502909; two samples each), with promoters taken as 500 bp either side of the annotated gene start.
- **Method:** *Hydractinia* genes were matched to modules by name, and overrepresentation was assessed with one-sided Fisher’s exact tests. In the count matrices, clusters were annotated from marker genes, and the controls for each family gene were the three genes nearest to it in total molecules. The tests of excitable cells pooled neurons, stinging cells and muscle in the count matrices (criterion, odds ratio ≥ 3 and *P* < 0.01 in two species), and neurons and stinging cells in the *Nematostella* atlas. These tests and the main rule for annotating clusters were specified in advance. The comparison with coverage-matched random genes was exploratory.
- **Outputs:** Co-expression module or cell type for each gene, and enrichment over background, with its *P* value, for each cell class and dataset.

## Validation

_None._

## Follow-ups

*If some cnidarian relatives of glutamate receptors are ligand-gated potassium channels…*

### Q1. Do these channels prime *Hydractinia* stinging cells to fire instead of silencing them?

Stinging cells fire only once, making them a model of how cells weigh signals before acting irreversibly. In the sea anemone *Nematostella*, prey-derived chemical cues relieve a calcium channel’s unusually sensitive voltage-dependent inactivation [10], letting touch trigger firing, whereas inactivation is weak [11] in some stinging cells of the anemone *Exaiptasia*. If *Hydractinia* stinging cells have strong inactivation, their ligand-gated potassium channels could remove it by making the voltage more negative, a mechanism proposed for sea urchin sperm [12] and for *Nematostella* itself. An answer might show that a glutamate receptor relative directly readies a cell to attack.

### Q2. Do cnidarian nerve nets use these channels to turn short neuropeptides into fast inhibitory transmitters?

Neuropeptides usually act slowly, but early nervous systems may have used them for fast excitation and inhibition. In *Hydra*, some neuropeptides relax muscle [13], and some that end in Arg-Phe-amide directly open a sodium channel [14]. That positively charged, carboxylate-free ending might fit the potassium channels’ ligand pocket, which usually keeps an acidic residue but not the arginine that binds glutamate’s carboxylate. Finding channels tuned to different peptides could explain the gene family’s large size and how nerve nets silence selected cells.

## Data sources

### D1. Cnidarian RefSeq genomes

Chromosome-level assemblies of corals, *Nematostella*, *Hydra*, and *Hydractinia* searched for the family

- [GCF_036669905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669905.1/)
- [GCF_964030605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/)
- [GCF_038396675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038396675.1/)
- [GCF_029227915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029227915.1/)
- [GCF_036669925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669925.1/)
- [GCF_036669935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669935.1/)
- [GCF_932526225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_932526225.1/)
- [GCF_036669915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/)
- [GCF_958299795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_958299795.1/)

### D2. Acorn worm genomes

Hemichordate assemblies of *Ptychodera flava* and *Glandiceps talaboti* carrying three loci

- [GCF_041260155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041260155.1/)
- [GCF_964340395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964340395.1/)

### D3. Modeled family members

UniProt entries of *Clytia*, *Actinia*, *Pocillopora*, and *Dimorphilus* family members used for structure models

- [A0A7M5WU49](https://www.uniprot.org/uniprotkb/A0A7M5WU49)
- [A0A6P8IQF3](https://www.uniprot.org/uniprotkb/A0A6P8IQF3)
- [A0A3M6UNU5](https://www.uniprot.org/uniprotkb/A0A3M6UNU5)
- [A0A3M6U2E0](https://www.uniprot.org/uniprotkb/A0A3M6U2E0)
- [A0A7I8VUK0](https://www.uniprot.org/uniprotkb/A0A7I8VUK0)

### D4. GluA2 cryo-EM structure

Experimental rat GluA2 receptor structure used for superposition

- [5WEO](https://www.rcsb.org/structure/5WEO)

### D5. Hydractinia cell atlas

Co-expression modules of *Hydractinia* genes from a whole-animal single-cell atlas

- [PMC11876637](https://pmc.ncbi.nlm.nih.gov/articles/PMC11876637/)

### D6. Ligand-gated channel Pfam model

Pfam profile of ionotropic glutamate receptor channel domains used in the census

- [PF00060](https://www.ebi.ac.uk/interpro/entry/pfam/PF00060/)

## References

1. Wudick et al. 2018, Journal of Experimental Botany. “Comparing plant and animal glutamate receptors: common traits but different fates?” This review compared the predicted structure and physiological roles of plant glutamate receptor-like channels with animal ionotropic glutamate receptors and urged caution in inferring GLR function. [Link](https://doi.org/10.1093/jxb/ery153)
2. Chen et al. 1999, Nature. “Functional characterization of a potassium-selective prokaryotic glutamate receptor.” Functionally characterized a prokaryotic glutamate receptor described as potassium-selective. [Link](https://doi.org/10.1038/45568)
3. Janovjak et al. 2011, Nature Communications. “A modern ionotropic glutamate receptor with a K+ selectivity signature sequence.” Reported a modern ionotropic glutamate receptor carrying a potassium-channel selectivity signature sequence in its pore. [Link](https://doi.org/10.1038/ncomms1231)
4. Hoffmann et al. 2006, Molecular and Cellular Neuroscience. “Ion pore properties of ionotropic glutamate receptors are modulated by a transplanted potassium channel selectivity filter.” The study transplanted a potassium channel selectivity filter into ionotropic glutamate receptors and reported that this modulated their ion pore properties. [Link](https://doi.org/10.1016/j.mcn.2006.08.006)
5. Ramos-Vicente et al. 2018, eLife. “Metazoan evolution of glutamate receptors reveals unreported phylogenetic groups and divergent lineage-specific events.” Metazoan-wide phylogeny split iGluRs into four subfamilies and ten classes, found Arg485 and an acidic residue at position 705 conserved in 94 of 122 novel receptors, and counted over 20 amphioxus versus 18 mammalian iGluRs. [Link](https://doi.org/10.7554/elife.35774)
6. Dow 2019, Florida International University (dissertation). “Evolutionary Expansions and Neofunctionalization of Ionotropic Glutamate Receptors in Cnidaria.” Reported expansions of iGluRs in cnidarians, including a cnidarian-specific class, and their expression in the sea anemone *Exaiptasia pallida*. [Link](https://digitalcommons.fiu.edu/etd/4270/)
7. Salamanca-Díaz et al. 2025, Nature Communications. “The *Hydractinia* cell atlas reveals cellular and molecular principles of cnidarian coloniality.” Single-cell profiling of about 200,000 *Hydractinia* cells identified 7,547 genes in 38 WGCNA co-expression modules corresponding to cell types, with GO enrichments and central transcription factors. [Link](https://doi.org/10.1038/s41467-025-57168-z)
8. Cole et al. 2024, Frontiers in Zoology. “Updated single cell reference atlas for the starlet anemone *Nematostella vectensis*.” This resource remapped and expanded *Nematostella vectensis* single-cell data across development and adult tissues, defining 127 cell states (47 neuroglandular), and releasing them publicly. [Link](https://doi.org/10.1186/s12983-024-00529-z)
9. Sunagar et al. 2018, BMC Biology. “Cell type-specific expression profiling unravels the development and evolution of stinging cells in sea anemone.” FACS-sorted *Nematostella* cnidocyte transcriptomes showed thousands of differentially expressed genes, with ion-channel terms depleted and structural/toxin genes falling in mature cnidocytes. [Link](https://doi.org/10.1186/s12915-018-0578-4)
10. Weir et al. 2020, eLife. “A molecular filter for the cnidarian stinging response.” In *Nematostella* stinging cells, synaptically transmitted prey signals relieved the voltage-dependent inactivation of a calcium channel, enabling touch to trigger attack. [Link](https://doi.org/10.7554/elife.57578)
11. He et al. 2023, eLife. “Molecular tuning of sea anemone stinging.” *Nematostella* used uniquely strong calcium channel inactivation to control predatory stinging, whereas the related anemone *Exaiptasia* stung indiscriminately for defense and expressed a splice variant conferring weak inactivation. [Link](https://doi.org/10.7554/elife.88900)
12. Strünker et al. 2006, Nature Cell Biology. “A K+-selective cGMP-gated ion channel controls chemosensation of sperm.” In sperm of the sea urchin *Arbacia*, a chemoattractant caused brief hyperpolarization through potassium channels, supporting a model in which calcium channels then open by recovering from inactivation. [Link](https://doi.org/10.1038/ncb1473)
13. Takahashi and Takeda 2015, International Journal of Molecular Sciences. “Insight into the Molecular and Functional Diversity of Cnidarian Neuropeptides.” A review described a wide variety of neuropeptides identified in *Hydra*, most of which acted directly on muscle cells and induced contraction and relaxation. [Link](https://doi.org/10.3390/ijms16022610)
14. Assmann et al. 2014, BMC Biology. “The comprehensive analysis of DEG/ENaC subunits in Hydra reveals a large variety of peptide-gated channels, potentially involved in neuromuscular transmission.” In *Hydra*, where neuropeptides were suggested to be the principal transmitters, RFamide (Arg-Phe-amide) peptides had been found to directly gate the sodium channel HyNaC. [Link](https://doi.org/10.1186/s12915-014-0084-2)

## Related conjectures

- [208. Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells](../../07-cellular-complexity/208-candidate-bacterial-homologs-of-orai/conjecture.md)
- [22. Most olfactory receptors in sharks may belong to a largely overlooked GPR139-like family](../../08-animals-and-humans/022-shark-olfactory-receptors/conjecture.md)
- [35. The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway](../../08-animals-and-humans/035-histidine-synthesis-genes-in-animals/conjecture.md)
- [286. Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones](../../06-mobile-dna/286-dna-transfer-among-corals-and-anemones/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/271

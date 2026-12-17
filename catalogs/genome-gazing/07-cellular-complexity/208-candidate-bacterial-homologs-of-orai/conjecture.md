---
id: 208
title: "Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Gene evolution", "Signaling and physiology", "Protein structure", "Gene gain and loss", "Membrane proteins", "Eukaryote origins", "Protein folds", "Evolutionary biology", "Membrane protein biology", "Orai", "remote homology", "calcium channel evolution", "Bacteria of 17 phyla; eukaryotic Orai", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures"]
related: [279, 271, 217, 278]
version: 3
released_at: "2026-12-17T16:21:03Z"
source: "https://conjectures.claude.com/genome-gazing/208"
---

# 208. Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells

## Teaser

In profile–profile searches against Pfam, Orai and an uncharacterized bacterial membrane protein family are reciprocal best matches, with partial support from residue covariation.

## Significance if true

The Orai channel admits the calcium that activates T cells. It has almost no sequence similarity to other ion channels, and its evolutionary origin is unsettled. If the conjecture is correct, Orai would share its ancestry with a family of bacterial membrane proteins. Most of these proteins lack Orai’s calcium-selecting glutamate. If these proteins form pores, they could reveal which parts of Orai are ancestral and which make it selective. More broadly, a protein lineage essential to human immunity would extend into bacteria.

## Summary

Orai occurs in animals [1] and other eukaryotes, including some plants [2], but searches for its prokaryotic relatives have given conflicting answers. One study proposed homologs in archaea [3], whereas another rejected them and traced Orai to metal carriers called cation diffusion facilitators [4]. A genome survey now identifies a different candidate, an uncharacterized membrane protein family encoded in 775 bacterial genomes (Fig. 1a). The family’s sequence profile, which summarizes the amino acids at each position, matches Orai with 96% probability, compared with 47% for the next-best protein family in the Pfam database (Fig. 1b). This match is reciprocal and includes the glycine–phenylalanine pair at Orai’s gate (Fig. 1a). The candidate family also matches a second, rarer clade of bacterial proteins, which in turn matches Orai. In addition, contacts predicted from residues that vary together partly support Orai-like packing of three of the family’s helices. Given these similarities, the family may be a distant bacterial homolog of Orai.

![Orai and a bacterial protein family, joined by a dashed ancestral protein, share a Gly–Phe pair but mostly not the calcium-selecting glutamate, and lead to a calcium channel that activates T cells and to a dashed, inverted possible pore, above bar charts showing that Orai is the family’s best Pfam match and that predicted contacts partly fit fly Orai.](figures/figure.svg)

**Fig. 1.** A bacterial membrane protein family may be a distant homolog of the calcium channel Orai. (a) Their sequence profiles, which summarize the amino acids at each position, match reciprocally. Most family members have a glycine–phenylalanine pair that aligns with Orai’s gating pair, but they lack Orai’s calcium-selecting glutamate and appear inverted in the membrane. Solid lines mark observations, and dashed lines mark proposals. (b) The bacterial profile matches Orai with 96% probability, compared with 47% for the next best of 53,275 families in the Pfam database. The control, the bacterial profile with its positions reversed, reaches 50% with its best hit. (c) Contacts are predicted from pairs of positions that vary together in the bacterial family, and they fit if the aligned residues lie within 8 Å in fly (*Drosophila*) Orai. Of 68 contacts, 36 fit under the actual alignment, compared with a median of 4 (bar) and a maximum of 32 (line) under control alignments with randomly shifted registers.

## Outcome

_None._

## Evidence

### E1. Sequence profile comparisons identify Orai and a family of bacterial membrane proteins as each other’s best match among Pfam families.

A search of the Genome Taxonomy Database (GTDB) found this candidate family in 775 bacterial genomes, which span 17 phyla but are concentrated in three. When the family’s profile was compared with 53,275 Pfam families, Orai ranked first, with a match probability of 96%, compared with 47% for the next family (Fig. 2). The reciprocal search likewise ranked the candidate family first (97% probability; Fig. 2). Among 400 comparable membrane families, only 2 matched a family outside their known relatives this strongly in a search of 2,161 membrane families. In a separate comparison, Orai had a higher profile score with the candidate family (57.1) than with Jiraiya (50.0), a proposed Orai paralog in animals [5]. By contrast, Orai’s score with prokaryotic cation diffusion facilitators, members of its proposed ancestral family [4], was only at noise level, arguing against a link to Orai through these carriers. The region of Orai matched by the candidate family includes the gating Gly–Phe pair (Gly98 and Phe99 in human ORAI1 [6]). In a weighted alignment of 3,411 family sequences, 96% had the glycine and 87% had the phenylalanine. However, only 4.2% had an acidic residue at the position of the calcium-selecting glutamate (Glu106; Fig. 1a), and the tail that binds Orai’s activator, STIM [1], was absent from all 791 members examined. Despite these differences, the reciprocal match suggests distant homology.

![Bars show that the bacterial family finds Orai first (96%) and Orai finds the bacterial family first (97%), whereas a reversed control reaches only 50%, with another family.](figures/ev-profiles-chart.svg)

**Fig. 2.** The calcium channel Orai and a bacterial membrane protein family are each other’s best match among Pfam families. Bars show match probabilities between sequence profiles, which summarize the amino acids at each position. The bacterial profile (top) matches Orai at 96%, compared with 47% for the next-best family. Orai’s profile (middle) matches the bacterial family at 97%, compared with 72% for the next-best family. The control (bottom) is the bacterial profile with its positions reversed, and its best hit (50%) is not Orai. An unannotated family outside Pfam (not plotted) also matches Orai (83%) and the bacterial family (95%).

**Limitations.** The match could reflect convergent evolution of packing residues in two key helices. With the key helices masked, over 100 of 257 control membrane families matched Orai better than the candidate family did.

- **Data:** GTDB genome database; Pfam protein families; GenBank prokaryotic genomes
- **Inputs:** GTDB release R232 (199,203 proteomes, with 794 family genes) and 3,411 family sequences, of which 3,255 came from metagenomes. Libraries of 53,275 and 30,134 Pfam profiles, including that of Orai (PF07856). Control sets of 400 and 257 membrane families. For further searches, UniRef50, 37,503 prokaryotic genomes, and 519,439 recent prokaryotic genomes from GenBank.
- **Method:** Profiles were compared in both directions, using reversed and scrambled profiles as controls, and Orai was scored against the candidate family and Jiraiya by the same procedure. Comparisons were repeated with single helices (against 37 families), with positions masked, and, in an exploratory analysis, with whole helices masked. The profiles of Orai and the candidate family were also used to search for individual proteins, and 86 family members were compared with Pfam both singly and as one profile. Residue frequencies were weighted to discount near-identical sequences.
- **Outputs:** For each comparison, the rank, score or probability, and aligned length. Weighted residue frequencies at each ORAI1 position, presence of a tail in each member with a measured C terminus, and number of genomes in each phylum.

### E2. Metagenome sequences reveal a second, rarer clade of bacterial proteins that matches both the candidate family and Orai.

Pfam’s Orai profile recognized about half (28–30) of the second clade’s 55 distinct proteins, whereas it did not recognize any individual member of the candidate family in the Genome Taxonomy Database. The two bacterial groups nevertheless resembled each other. In profile–profile comparisons with helix 1 masked, the second clade matched both the candidate family and Orai better than it matched any of 257 control membrane families. The same connections appeared in pairwise sequence comparisons, in which one second-clade protein (MDP3030322.1) matched members of the candidate family (E = 1 × 10⁻⁵). This protein also matched one member of an Orai branch found in algae and apicomplexans (E = 4 × 10⁻⁷) and, more weakly, canonical Orai (E = 1 × 10⁻³). By contrast, none of 320 control membrane families matched either bacterial group in these comparisons. The second clade thus links the candidate family to algal–apicomplexan Orai through a chain of sequence matches.

**Limitations.** The bacterial groups’ resemblance could reflect convergence, because it rests on about 12 positions in two helices. With both helices masked, 16–77 of 257 control families matched the second clade better than the candidate family did.

- **Data:** Metagenome-assembled genomes; Eukaryotic Orai sequences; Membrane protein families
- **Inputs:** The 55 second-clade proteins from metagenome-assembled genomes and contigs, including MDP3030322.1 (19-kb contig), and a protein on a 1-Mb contig (GCA_963730985.1). Sets of 677, 300, and 86 sequences of the candidate family. Eukaryotic Orai sequences, including the algal–apicomplexan branch. Control sets of 257 and 320 membrane families.
- **Method:** Second-clade proteins were scored with Pfam’s Orai profile at its 25-bit gathering cutoff. Second-clade profiles were compared with other profiles and with individual sequences, with and without masking in helices 1 and 3. Sequences were compared pairwise at E-value thresholds of 10⁻³ and 10⁻⁵, and the linking proteins and 320 control families were assessed at 10⁻³. Contigs of at least 4 kb were counted as long. Five of the tests of the direct link were specified in advance, as was the main set of public sequences in the repeat analysis.
- **Outputs:** Pfam score for each protein, score or rank for each profile comparison, and E-value for each pair of sequences.

### E3. Residue covariation extends the comparison to structure, predicting contacts in the candidate family that partly fit those of fly Orai.

To test whether the candidate family’s helices pack like those of Orai, residue contacts were predicted from pairs of positions that vary together across 8,528 family sequences. These covarying pairs were then mapped onto the solved structure of fly (*Drosophila*) Orai by sequence alignment alone. In 36 of the 68 pairs, the two positions lay within 8 Å of each other (Fig. 3). By contrast, random shifts in the register of the alignment gave a median of only 4 such pairs and a maximum of 32 (Fig. 1c). Shifting one helix at a time traced the signal to helices 2, 3, and 4, each of which fit best without a shift in all 60 resamplings of the data. When all four helices were fitted jointly, however, 5–8 of the resamplings favored a shift of these three helices. Because Orai is a hexamer [7], a separate set of sequences was also examined for contacts between subunits. This set gave 11 covarying pairs between helices 2 and 4 that could be mapped onto Orai. Ten of these pairs lay within 12 Å across neighboring subunits, compared with one-quarter of background pairs (163 of 651; Fig. 3). Together, these results partly support Orai-like packing of helices 2–4.

![Beside a drawing of a covarying pair mapped onto Orai’s helices, bars show that covarying bacterial residues lie close on fly Orai more often than control pairs, although the best random shift comes near.](figures/ev-covariation-chart.svg)

**Fig. 3.** Contacts predicted from covarying pairs, positions that vary together in the bacterial family, partly fit fly Orai. Left, pairs are mapped onto Orai, with symbols marking example residues. Middle, 36 of 68 pairs (53%) from 8,528 sequences lie within 8 Å under the actual alignment, compared with a median of 4 (6%) and a maximum of 32 (47%) under 2,000 randomly shifted alignments. Right, 10 of 11 pairs (91%) between helices 2 and 4, from separate sequences, lie within 12 Å across neighboring subunits, compared with 163 of 651 background pairs (25%), which were not selected for covariation.

**Limitations.** The fit could reflect shared architecture rather than common descent. In a reproduction analysis, the best random register shift fit Orai at least as well as the actual alignment, although typical shifts did not.

- **Data:** Protein family alignments; GTDB genome database; PDB Orai structures
- **Inputs:** Alignments of 8,528 family members and of a separate sequence set for contacts between helices 2 and 4, with GTDB R232 members for replication and public sequences for the further analysis. Solved *Drosophila* Orai structures (PDB 4HKR, 4HKS, 6AKI, 6BBF to 6BBI, and 7KR5). The control family DUF6328.
- **Method:** The 14 most conserved or best-matching positions were excluded from the 8,528-member analysis. Covarying pairs within 8 Å on Orai were counted at the aligned register and after random shifts, and helices were shifted separately and jointly in 60 resamplings. The register of DUF6328 was either allowed to shift freely or taken from a forced sequence alignment. Contacts between subunits were counted at distances under 12 Å, and distances within one bacterial subunit were inferred from an AlphaFold model.
- **Outputs:** Distance for each covarying pair, number of contacts at each register, and best-fitting register for each helix in each resampling.

### E4. Predicted structures, however, add no independent evidence of homology, and charge distribution suggests that most family members are inverted in the membrane relative to Orai.

Structures of 86 members of the candidate family were predicted with ESMFold2 and superimposed on fly Orai. All but one had four helices arranged in the same order as Orai’s, and the models’ median structural similarity to Orai (TM-score) was 0.63, compared with 0.43 for unrelated small membrane proteins (Fig. 4a, b). However, this resemblance was not specific, because the control family DUF6328 scored 0.61, and the members’ models still scored 0.55 when read in reverse chain order (Fig. 4b). The models were also used to locate the family’s Gly–Phe pair relative to the pair at Orai’s gate [8]. The two pairs were expected to superimpose, to within one residue, in at least 80% of the models. In fact, they superimposed in only 19 of the 86, compared with 11 of 13 scorable control models of Orai. In 65 of the family’s models, the pairs were instead one helical turn apart (Fig. 4a). The family also appeared to differ from Orai in membrane orientation, which was inferred from the tendency of positive charges to face the cytoplasm (the positive-inside rule). By this rule, 683 of 794 members were inverted, whereas 32 of 33 proteins of the second bacterial clade were oriented like Orai (Fig. 4c). The family’s apparent inversion counts against homology.

![A predicted bacterial protein is superposed on solved fly Orai. Columns show the bacterial family and a control family about equally similar to fly Orai, and a membrane drawing with bars shows most family members apparently inverted, unlike a second bacterial clade.](figures/ev-shape-chart.svg)

**Fig. 4.** A candidate bacterial family resembles Orai nonspecifically in predicted structure and appears mostly inverted. (a) One example from *Moritella marina* (orange, AlphaFold DB A0A5J6WLR6, mean pLDDT 85) is superposed on fly Orai (gray, PDB 4HKR chain A). With 122 residues aligned, the TM-score is 0.66 by the model’s 146 residues and 0.60 by the reference’s 165. Unaligned parts are pale, and dots mark Gly–Phe pairs one turn apart. This model is not among the 86 in (b). (b) The family’s median structural similarity to fly Orai (TM-score) is 0.63. Controls score 0.61 (DUF6328, a family with a similar predicted fold), 0.55 (the candidate family’s structures in reverse chain order), and 0.43 (unrelated membrane proteins). (c) Membrane orientation is inferred from the tendency of positive charges (positions illustrative) to face the cytoplasm. Relative to Orai, 683 of 794 family members (86%) appear inverted, compared with at most 1 of 33 proteins from a second bacterial clade that also resembles Orai in sequence.

**Limitations.** The family’s apparent membrane inversion has not been measured and need not exclude homology, because related proteins can have opposite orientations [9]. The inversion could instead mark an unrelated family, not a homolog.

- **Data:** Protein family sequences; PDB Orai structures; GTDB genome database
- **Inputs:** Sequences of 86 family members and solved *Drosophila* Orai structures (PDB 4HKR, 4HKS, 6BBG, 6BBI, and 7KR5). As controls for the Gly–Phe position, 23 Orai models (13 scorable) and 20 distant Orai proteins. As controls for the fold, DUF6328 and 12 unrelated small membrane proteins. For orientation, the 794 family members in GTDB R232 and 33 second-clade proteins.
- **Method:** ESMFold2 predicted each member’s structure from a single sequence, whereas models of DUF6328, the unrelated proteins, and the distant Orai proteins came from AlphaFold DB. Models were superimposed on 4HKR and compared by TM-score. The test of the Gly–Phe position against fly Gly170–Phe171, with its 80% threshold, was specified in advance. The position was also assessed in models of 82 members, under different rules, with US-align (shape alone) and Foldseek (shape and amino acid identity). Orientation was assigned by the positive-inside rule.
- **Outputs:** For each predicted structure, the TM-score, helix order, and Gly–Phe offset. Inferred membrane orientation for each protein.

## Validation

_None._

## Follow-ups

*If some bacteria encode distant homologs of the calcium channel Orai…*

### Q1. Is one glutamate enough to turn a bacterial homolog into a calcium channel?

Selecting calcium over more abundant ions is demanding, yet the ability might evolve in one step. A few acidic substitutions made a *Bacillus* sodium channel calcium-selective [10], and one glutamate per subunit might suffice in a pore like fly Orai’s, whose filter is a ring of glutamates [7]. Most bacterial homologs lack the corresponding glutamate, but about 4% of the main family have an acidic residue there. If glutamate at that position confers selectivity, Orai’s fold could have become a calcium channel repeatedly, including in bacteria.

### Q2. Are the bacterial homologs held shut by an internal brake like that proposed for Orai?

A channel’s gate may be far older than the signal that now controls it. Single substitutions can open human Orai1 without its activator, STIM1 [11], or hold fly Orai open [8], and one Orai1 residue appears to act as a steric brake [12]. Most bacterial homologs share two of Orai’s gate residues and may pack their helices similarly. Because these proteins lack the STIM-binding tail, a conserved brake could mark them as sensors of another cue, perhaps membrane tension.

## Data sources

### D1. GTDB release R232

Genome Taxonomy Database proteomes (199,203) searched for family members

### D2. Pfam Orai family

Pfam’s Orai model, used as reference and cutoff

- [PF07856](https://www.ebi.ac.uk/interpro/entry/pfam/PF07856/)

### D3. Solved fly Orai structures

Crystal and cryo-EM structures of fly (*Drosophila*) Orai used to place covarying pairs

- [4HKR](https://www.rcsb.org/structure/4HKR)
- [4HKS](https://www.rcsb.org/structure/4HKS)
- [6AKI](https://www.rcsb.org/structure/6AKI)
- [6BBF](https://www.rcsb.org/structure/6BBF)
- [6BBG](https://www.rcsb.org/structure/6BBG)
- [6BBH](https://www.rcsb.org/structure/6BBH)
- [6BBI](https://www.rcsb.org/structure/6BBI)
- [7KR5](https://www.rcsb.org/structure/7KR5)

### D4. Members in cultured bacteria

Family genes of *Moritella marina* ATCC 15381 (its protein is named phosphoadenosine phosphosulfate reductase in GenBank and UniProt, apparently in error) and *Christiangramia forsetii* KT0803

- [A0A5J6WLR6](https://www.uniprot.org/uniprotkb/A0A5J6WLR6)
- [GCF_008931805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008931805.1/)
- [WP_041250095.1](https://www.ncbi.nlm.nih.gov/protein/WP_041250095.1)
- [GCF_000060345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000060345.1/)

### D5. Second-clade protein

Protein of a rarer bacterial clade that links the family with algal-branch Orai

- [MDP3030322.1](https://www.ncbi.nlm.nih.gov/protein/MDP3030322.1)

## References

1. Prakriya & Lewis 2015, Physiological Reviews. “Store-Operated Calcium Channels.” This review described how ER Ca2+ depletion drives STIM to ER–plasma membrane junctions to activate Orai channels, covering their mechanisms, modulation, inhibitors, and physiological roles. [Link](https://doi.org/10.1152/physrev.00020.2014)
2. Edel et al. 2017, Current Biology. “The Evolution of Calcium-Based Signalling in Plants.” Reviewed how plant calcium-signaling toolkits evolved, finding reduced diversity of plasma-membrane calcium-influx mechanisms relative to animals, alongside plant-specific decoder proteins. [Link](https://doi.org/10.1016/j.cub.2017.05.020)
3. Cai 2007, Journal of Molecular Biology. “Molecular Evolution and Structural Analysis of the Ca2+ Release-Activated Ca2+ Channel Subunit, Orai.” Examined the molecular evolution and structural features of Orai, the pore-forming subunit of the Ca2+ release-activated Ca2+ channel. [Link](https://doi.org/10.1016/j.jmb.2007.03.022)
4. Matias et al. 2010, BMC Research Notes. “Animal Ca2+ release-activated Ca2+ (CRAC) channels appear to be homologous to and derived from the ubiquitous cation diffusion facilitators.” Statistical sequence comparisons indicated that Orai channels arose from CDF carriers by losing the first two TMSs, that CRAC channels were undetected in prokaryotes, and that reported archaeal Orai homologs were mistaken. [Link](https://doi.org/10.1186/1756-0500-3-158)
5. Schäffer et al. 2020, Frontiers in Genetics. “Functional Innovation in the Evolution of the Calcium-Dependent System of the Eukaryotic Endoplasmic Reticulum.” Comparative genomics of the eukaryotic ER calcium-stores system traced animal Jiraiya/TMEM221 channels to an early metazoan duplication of ORAI, with Jiraiya lacking ORAI calcium-binding residues. [Link](https://doi.org/10.3389/fgene.2020.00034)
6. Yamashita et al. 2017, Nature Communications. “STIM1 activates CRAC channels through rotation of the pore helix to open a hydrophobic gate.” Cysteine accessibility and mutagenesis of human Orai1, with simulations of *Drosophila* Orai, showed V102 and F99 form a hydrophobic gate opened by STIM1-driven pore-helix rotation; G98 was proposed to provide space rather than act as a hinge. [Link](https://doi.org/10.1038/ncomms14512)
7. Hou et al. 2012, Science. “Crystal Structure of the Calcium Release–Activated Calcium Channel Orai.” The 3.35 Å crystal structure of *Drosophila melanogaster* Orai revealed a hexameric channel around a central pore whose architecture differed markedly from other ion channels. [Link](https://doi.org/10.1126/science.1228757)
8. Hou et al. 2020, eLife. “Cryo-EM structure of the calcium release-activated calcium channel Orai in an open conformation.” A 3.3 Å cryo-EM structure of open H206A *Drosophila* Orai showed Phe171 sliding outward to expose shielded Gly170, with hydrophobic residues forming the gate. [Link](https://doi.org/10.7554/elife.62772)
9. Fluman et al. 2017, Proceedings of the National Academy of Sciences. “Stable membrane orientations of small dual-topology membrane proteins.” Perturbing dimerization of antiparallel small multidrug resistance protein monomers left each monomer’s membrane orientation unchanged, indicating orientations were fixed independently of the partner. [Link](https://doi.org/10.1073/pnas.1706905114)
10. Yue et al. 2002, The Journal of General Physiology. “The Cation Selectivity Filter of the Bacterial Sodium Channel, NaChBac.” An aspartate substitution in the selectivity filter let the *Bacillus halodurans* sodium channel NaChBac also pass calcium, and additional aspartates made it calcium-selective. [Link](https://doi.org/10.1085/jgp.20028699)
11. Yeung et al. 2023, eLife. “A pathogenic human Orai1 mutation unmasks STIM1-independent rapid inactivation of Orai1 channels.” Large amino acid substitutions at L138 or the nearby pore-helix residue T92 of human Orai1 evoked highly calcium-selective currents in the absence of STIM1. [Link](https://doi.org/10.7554/elife.82281)
12. Yeung et al. 2018, Proceedings of the National Academy of Sciences. “Mapping the functional anatomy of Orai1 transmembrane domains for CRAC channel gating.” Mutations at 15 transmembrane positions activated Orai1 without STIM1, and further mutations suggested that one residue, H134, acted as a steric brake stabilizing the closed channel. [Link](https://doi.org/10.1073/pnas.1718373115)

## Related conjectures

- [279. The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria](../../07-cellular-complexity/279-origin-of-immunity-related-gtpases/conjecture.md)
- [271. Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels](../../08-animals-and-humans/271-cnidarian-glutamate-receptor-homologs-with-a/conjecture.md)
- [217. Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins](../../07-cellular-complexity/217-candidate-slatt-relatives-in-plants/conjecture.md)
- [278. Bacterial defense proteins may use ADAR1-like domains to sense viral Z-DNA](../../07-cellular-complexity/278-bacterial-z-like-domains/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/208

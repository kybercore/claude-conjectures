---
id: 279
title: "The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Horizontal transfer", "Gene evolution", "Immunity and defense", "Horizontal gene transfer", "Gene gain and loss", "Immunity", "Eukaryote origins", "Gene transfer", "Molecular evolution", "Innate immunity", "immunity-related GTPases", "horizontal gene transfer", "protein structure prediction", "Bacteria of 15 phyla; mouse and other animals", "Microbes", "Evolution", "Proteins", "Animals", "Genomes", "Protein databases", "Structures"]
related: [223, 208, 155, 139]
version: 3
released_at: "2026-12-17T16:21:48Z"
source: "https://conjectures.claude.com/genome-gazing/279"
---

# 279. The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria

## Teaser

Genomes from 15 bacterial phyla encode at least 317 proteins whose sequences match a GTPase family that mice use against intracellular pathogens.

## Significance if true

Mouse cells respond to interferon by making immunity-related GTPases (IRGs), which rupture the vacuoles that enclose pathogens such as *Toxoplasma*. The IRG family has been described mainly in chordates, yet diverse bacteria encode similar proteins. If the conjecture is correct, IRGs would have descended from such proteins and would join cGAS and STING as components of animal immunity that came from bacteria. Present-day bacteria could then reveal what these GTPases did before they defended animals.

## Summary

Several components of eukaryotic immunity have bacterial counterparts [1][2][3][4], and some originated in bacteria [5][6]. A bacterial origin has also been proposed [7][8][9] for the immunity-related GTPases (IRGs) of chordates [10], but their relationship to bacterial proteins described or annotated as IRG-like [11][12] has remained unclear. A search of bacterial genomes now identifies at least 317 proteins, from 15 phyla, whose sequences match full-length IRGs. The predicted structures of a sample of these proteins likewise match the crystal structure of a mouse IRG. Most phylogenetic trees of whole-protein sequences nest the IRGs of chordates and other eukaryotes among the bacterial proteins, as expected after gene transfer from bacteria. Moreover, nearly all the bacterial proteins lack a five-residue insertion shared by most eukaryotic IRGs, an absence that argues against transfer to bacteria from living animal lineages with this insertion. IRGs may thus form a family that occurs in diverse bacteria, predates chordates, and passed from bacteria to eukaryotes (Fig. 1a).

![A dashed gene-transfer arrow runs from the two-domain IRG of diverse bacteria to the matching animal IRG, which has a five-residue insertion and in mice ruptures a Toxoplasma vacuole, above bar charts showing that most bacterial IRGs match the animal helical domain and nearly all lack the insertion.](figures/figure.svg)

**Fig. 1.** Animal immunity-related GTPases (IRGs) may descend from bacterial proteins. (a) Bacterial IRGs (at least 317 found in 15 phyla) share the GTPase and helical domains of animal IRGs, which in mice rupture vacuoles enclosing *Toxoplasma*. Solid lines mark observations, and the dashed arrow marks proposed gene transfer to eukaryotes. Most whole-protein phylogenies fit this transfer, but its direction remains unresolved. (b) A sequence profile of the animal helical domain detects 265 of 317 bacterial IRGs but none of 298 related bacterial GTPases, which are two-domain non-IRG controls. (c) A five-residue insertion in the GTPase domain occurs in 158–160 of 184 animal IRGs across two alignments (158 plotted) but is absent from 332 of 333 bacterial IRGs (those in b plus 16 more). The remaining bacterial IRG has three extra residues (plotted as 0.3%). The insertion is absent from all 37 outgroup GTPases, which are controls from the nearest other bacterial GTPase family. The insertion’s rarity in bacterial IRGs argues against transfer to bacteria from living animal lineages with the insertion.

## Outcome

_None._

## Evidence

### E1. Genomes from 15 bacterial phyla encode at least 317 proteins whose sequences match full-length IRGs.

A search of the Genome Taxonomy Database (GTDB) identified 279 genomes, from 129 genera, that encode proteins with both the GTPase domain and the helical domain of an IRG. These 317 proteins, termed bacterial IRGs, formed two sequence groups, each named for a characteristic residue: the Glu type (121 proteins), which is closer to animal IRGs, and the more distant Asp type (196 proteins). Because many protein families share the GTPase domain, homology was tested more specifically with sequence profiles of the animal and bacterial helical domains. The animal profile detected 265 of the 317 bacterial IRGs but none of 298 related two-domain GTPases from bacteria (Figs. 1b, 2). The match was reciprocal, as the bacterial profile detected 1,799 of 2,556 animal IRGs (Fig. 2). In a search of Swiss-Prot, the bacterial profile also ranked IRGs first and did not detect six control GTPases from other families. Together, these comparisons support placing the bacterial proteins in the IRG family. UniProt (release 2026_01) already lists 67 bacterial entries with the Pfam IRG domain, and InterPro notes that the family includes some uncharacterized proteins from bacteria, fungi, and invertebrates.

![Bars beside drawings of an animal and a bacterial two-domain IRG show that the animal helical-domain profile detects 265 of 317 bacterial IRGs and none of 298 control GTPases, while the bacterial profile detects 1,799 of 2,556 animal IRGs and 112 of the controls.](figures/ev-census-chart.svg)

**Fig. 2.** Proteins from 15 bacterial phyla, termed bacterial IRGs, reciprocally match animal immunity-related GTPases (IRGs). Bars show the percentage of proteins detected by sequence profiles of the IRG helical domain, and related two-domain bacterial GTPases serve as controls. The animal IRG profile (top) detects 265 of 317 bacterial IRGs and none of the 298 controls. The bacterial IRG profile (bottom) detects 1,799 of 2,556 animal IRGs but is less selective, also detecting 112 of the 298 controls, all of which score below the 60-bit cutoff for bacterial IRGs.

**Limitations.** A helical-domain match alone does not identify an IRG, because some bacterial proteins lacking a GTPase domain scored similarly. The bacterial profile was less selective than the animal profile, detecting 112 of 298 related GTPases.

- **Data:** GTDB bacterial genomes (D1); UniProt Swiss-Prot (D6)
- **Inputs:** Species genomes of GTDB release r232 and a set of 19,991 prokaryotic genomes. The reference IRGs were 2,556 full-length animal proteins, reviewed Swiss-Prot entries, and UniProt entries labeled as IRGs. The 298 related GTPases were bacterial UniRef50 sequences that match the outgroup of the phylogenetic trees better than they match IRGs. The proteins resembling DUF697 were among the 410 bacterial members of an AlphaFold DB cluster that contains a DUF697 GTPase. Gene neighborhoods were examined at 184 IRG loci from 89 genera.
- **Method:** A custom program filtered the lists of GTDB hits, which were capped at 160 and 500 hits. Structural matches required a coverage of at least 70% for the GTPase domain and 50% for the helical domain. The helical-domain profiles were applied at an E-value threshold of 0.001, and the control GTPases in Swiss-Prot were Era, Der, EngB, GBP1, EHD2, and dynamin. The short proteins (UniRef50 sequences under 260 residues) were scored with the animal profile, and the proteins without a GTPase domain were found with a eukaryotic profile. A custom reimplementation of PADLOC rules identified phage defense systems within ten genes of each IRG locus or control gene, and all genera had equal weight in this comparison.
- **Outputs:** Profile scores and sequence group for each protein, protein and genus counts for each phylum, and whether each locus lies near a phage defense system.

### E2. Predicted structures of sampled bacterial IRGs match both domains of the mouse IRG Irga6, extending the similarity from sequence to fold.

The IRG of *Vibrio parahaemolyticus* aligned with hundreds of animal proteins over 90% of its length but was only 23–31% identical to them. Nevertheless, its predicted structure matched the crystal structure of Irga6 with a DALI-type Z-score of 28, compared with 13 for a non-IRG control GTPase (Fig. 3b). The match also held for a template-free model of a *Caldimonas* IRG from the more distant Asp-type sequence group (whole-protein TM-score 0.68 or 0.77, depending on the length used for normalization; Fig. 3a). When this protein and a close relative were compared with the isolated GTPase domains of several families, they fit Irga6 best (TM-score 0.775, compared with 0.64 for EngB, the next best; Fig. 3c). Beyond the fold, bacterial IRGs conserve the P-loop and G3 motif, which bind and hydrolyze GTP. The Glu type, the sequence group closer to animal IRGs, also retains the catalytic Glu106 and dimer-interface Arg159 of Irga6, whereas the Asp type has the similar residues Asp and Lys at or next to these positions. Although bacterial IRGs lack the lipid anchor and two N-terminal helices of Irga6, their conserved residues support membership in the IRG family. Of these, the acidic residue at position 106 is the most specific: none of the 37 bacterial outgroup GTPases in the phylogenetic trees has Glu or Asp there (five have one at an adjacent position). By contrast, the P-loop, G3 motif, and Arg159 occur in 37, 36, and 30 of these GTPases, respectively.

![A predicted Caldimonas IRG is superposed on solved mouse Irga6 (TM-score 0.68). The predicted bacterial IRG lines up with the GTPase and helical domains of mouse Irga6, and the Vibrio IRG has a Z-score of 28 against 13 for a non-IRG control, while the Caldimonas and Azohydromonas IRGs fit the Irga6 GTPase domain best (TM-score 0.775, against 0.42 to 0.64 for six other families).](figures/ev-structure-chart.svg)

**Fig. 3.** Predicted structures of sampled bacterial immunity-related GTPases (IRGs) match the mouse Irga6 crystal structure. (a) One example, *Caldimonas tepidiphila* IRG (orange, ESMFold2 model, 347 residues, mean pLDDT 77), is superposed on mouse Irga6 (gray, PDB 5FPH chain A). With 319 residues aligned, the TM-score is 0.68 normalized by Irga6’s length and 0.77 by the model’s. Unaligned parts are pale. Yellow marks a bound GTP analog. The helical domain fits more loosely than the GTPase domain. (b) The match spans both the GTPase and helical domains. Structural similarity to Irga6 (DALI-type Z-score) is 28 for *Vibrio parahaemolyticus* IRG and 13 for the control, the nearest non-IRG *Enterobacter* GTPase. (c) Similarity of *Caldimonas* and *Azohydromonas* IRGs to isolated GTPase domains (TM-score, normalized by domain length) is higher for Irga6 (0.775) than for the non-IRG controls EngB (0.64), Ypt1 (0.60), Toc34 (0.56), bacterial dynamin-like protein (BDLP, 0.53), GBP1 (0.45), and atlastin (0.42). Normalizing by the bacterial GTPase domain (residues 1–195) narrows Irga6’s lead (0.72 compared with 0.69 for Toc34).

**Limitations.** A similar predicted fold does not establish IRG family membership, because related GTPases fold alike. With structural similarity normalized by bacterial domain length, mouse Irga6 barely beat the next best match (0.72 versus 0.69).

- **Data:** Mouse Irga6 crystal structure (D2); AlphaFold DB models (D5); Pfam GTPase profiles
- **Inputs:** Predicted structures of the IRGs from *V. parahaemolyticus*, *Caldimonas tepidiphila*, *Flavobacterium saccharophilum* (WP_072976126.1), *Azohydromonas* sp. (GCF_937926365.1), *Flavobacterium* sp. 83 (GCF_000744835.1), and *Lignipirellula cremea* (GCF_007751035.1), and the AlphaFold DB v4 model of A0A1M7MKD6 (*F. saccharophilum*). The references were two crystal structures of mouse Irga6 (PDB 5FPH and 1TPZ) and the GTPase domains of EngB, Ypt1, Toc34, BDLP, GBP1, and atlastin. The non-IRG control was the nearest *Enterobacter* GTPase. The Pfam profiles were IIGP for the IRG family and MMR_HSR1 for the general GTPase family.
- **Method:** Predicted structures came from ESMFold2 or AlphaFold DB. ESMFold2, which also modeled the EngB and Ypt1 references, was run without alignments or templates, in some cases on two-protein inputs. The AlphaFold DB model of A0A1M7MKD6 used Irga6 crystals as templates. Foldseek gave approximate TM-scores, tmtools gave exact ones, and a custom program calculated DALI-type Z-scores from TM-align alignments. TM-scores of whole models were normalized by the length of either the crystal chain or the model. Pfam scores were computed with pyhmmer for whole proteins and for their GTPase domains alone. The GTPase-domain tree included 18 other families in all. Residue conservation was examined at the positions that align with the catalytic site and dimer interface of Irga6.
- **Outputs:** TM-scores, Z-scores, and aligned lengths for each structural comparison, Pfam bit scores for each protein, and the residues at the catalytic and dimer-interface positions.

### E3. Most whole-protein phylogenetic trees nest eukaryotic IRGs within bacterial IRGs, as a bacterial origin predicts, although an outgroup-free method favors a different root.

To infer the direction of gene transfer, trees were rooted on an outgroup, the nearest other bacterial GTPase family. In six such trees, eukaryotic IRGs branched from within the bacterial IRGs, beside one of the two bacterial sequence groups, the Glu type. This nesting reached 99–100% ultrafast bootstrap support in separate analyses with a site-heterogeneous substitution model, two alternative aligners, or the GTPase domain alone. Under the C60 model, nesting recurred in seven of eight tree searches (76–91% ultrafast bootstrap support), but the eighth placed the root on the branch leading to animal IRGs, outside the bacterial IRGs. An outgroup-free method, minimal ancestor deviation, chose this animal-branch root in all 1,000 bootstrap trees. This could be the true root, but the method could also choose it if animal IRGs were nested and evolved more than 1.35 times as fast as bacterial IRGs. Because the rate estimated for animal IRGs under nesting was 1.55 times that of bacterial IRGs, the method does not distinguish the two histories. All six likelihood comparisons of these histories favored nesting, although not significantly (*P* = 0.09–0.37). Finally, fixed-tree tests rejected both the *Vibrio* lineage and the Glu-type IRGs of cyanobacteria as the source. The GTPases behind earlier proposals of a cyanobacterial donor [7][9] are different proteins that do not match full-length IRGs. Most outgroup-rooted trees thus fit a bacterial origin, but a living donor group was not identified.

**Limitations.** The direction of transfer is unresolved, because nesting could be an artifact of long branches or the bacterial outgroup. The nesting signal was strongest in 2–6 of 362 alignment columns; removing them erased its likelihood advantage.

- **Data:** IRG protein sequences; Bacterial outgroup GTPase sequences
- **Inputs:** The main trees used 566 full-length proteins or a subset pruned of long branches and of the fastest-evolving quarter of alignment columns (515 proteins, 272 columns). The full set comprised 333 bacterial IRGs, 184 animal IRGs, three IRGs of dictyochophyte algae, 37 outgroup GTPases, seven weaker eukaryotic matches (one from a dinoflagellate), and two probable bacterial contaminants of eukaryotic genomes. The smaller trees used 264 proteins, namely 118 animal and 95 bacterial proteins retained after clustering at 60% identity, 27 outgroup GTPases, and 24 protist IRGs. These protist IRGs spanned 16 genera, included the dictyochophyte and dinoflagellate proteins, and came from EukProt v3 [13], marine protist transcriptomes, and five gene models predicted from genome assemblies. GTPase-domain trees used 625 sequences. The five other outgroups included housekeeping, dynamin-like, septin, and AIG1/Toc GTPases, and their alignments covered only the GTPase domain (167–196 columns).
- **Method:** The three aligners were MAFFT L-INS-i (with trimming at a gap threshold of 0.5), FAMSA, and hmmalign. IQ-TREE was run under LG+G4 (the simpler model), LG+C20+G4 (the site-heterogeneous model), and LG+C60+G4 (the C60 model), the last two in the posterior mean site frequency (PMSF) approximation, with site profiles from guide trees. The smaller trees used MAFFT and FAMSA alignments, each under LG+G4 and LG+C60+G4. Branch support came from SH-aLRT and from standard and ultrafast bootstraps, and only two LG+C20+G4 runs corrected the ultrafast values for model violation. Approximately unbiased tests compared topologies, fixed-tree Shimodaira–Hasegawa tests compared candidate donors, and a custom program computed minimal ancestor deviation. The outgroup tests and ultrafast bootstrap thresholds were specified in advance, whereas the comparisons of alignment columns were exploratory.
- **Outputs:** The root, the position of eukaryotic IRGs, and branch support for each tree, and the log-likelihood difference and *P* value for each alternative topology.

### E4. In sequence alignments, nearly all bacterial IRGs lack an insertion shared by most eukaryotic IRGs, arguing against transfer to bacteria from living animal lineages with this insertion.

Most animal IRGs in the phylogenetic trees (158–160 of 184, across two alignments) had five extra residues after the P-loop helix (Fig. 1c), and this insertion occurred in every animal group represented. If bacteria had acquired one of these IRGs, they would have received the insertion with it. However, 332 of the 333 bacterial IRGs in the trees lacked the insertion, as did all 37 GTPases of the bacterial outgroup (Fig. 1c). Outside animals, all 24 protist IRGs of the smaller trees had five or more extra residues at this site (exactly five in the 18 from dictyochophyte algae, dinoflagellates, and euglenids). So did 39 of 40 related GTPases with no detectable IRG helical domain, from fungi, a moss, a fern, dinoflagellates, and other algae and protists. Three of the dictyochophyte IRGs were in the main trees. The three dictyochophyte IRGs and one dinoflagellate IRG grouped with animal IRGs in nearly all of the main outgroup-rooted trees, a pattern that fits a single entry of the family into eukaryotes. Among animals, full-length IRGs were found not only in chordates but also in mollusks, cnidarians, brachiopods, and rotifers, extending earlier reports of homologs in clams [14], a coral [15], and a nematode [16][17]. This range suggests that the family predates chordates.

**Limitations.** The insertion cannot establish the direction of transfer, because it does not reveal events before the common ancestor of animal IRGs. Nor is its absence in bacteria decisive, since two bivalve lineages have lost it.

- **Data:** Eukaryotic and bacterial IRGs; Mouse Irga6 reference sequence
- **Inputs:** Sequences from the trees, including 184 animal IRGs, three dictyochophyte IRGs, 333 bacterial IRGs (the 317 from the genome search and 16 more from Gammaproteobacteria), and 37 bacterial outgroup GTPases. Mouse Irga6 was the reference for residue positions. The 24 protist IRGs came from the smaller trees, and the 40 related GTPases were sampled across eukaryotic phyla other than animals from UniRef50 matches to the Pfam IRG profile. Both sets were measured from residue 82 to residue 103 of Irga6 (22 residues, compared with 17 in nearly all bacterial IRGs).
- **Method:** The sequences were aligned once with MAFFT and once with FAMSA. Insertion length was measured in each sequence of the main trees as the number of residues between the positions that align with residues 91 and 97 of Irga6, and it was compared across animal, algal, bacterial, and outgroup proteins. The analysis of the three other sites (switch I, a hairpin, and the loop after the G4 motif) was exploratory.
- **Outputs:** Insertion length for each sequence in each alignment, and the number of sequences in each group that have the insertion.

## Validation

_None._

## Follow-ups

*If the immunity-related GTPases (IRGs) of animals descend from a bacterial protein family…*

### Q1. Do bacterial IRGs rupture the vesicles in which some jumbo phages hide their genomes?

Breaking open a pathogen’s hiding place may be an immune strategy older than animals. Mouse IRGs help disrupt the vacuole that shelters *Toxoplasma* [18], and bacterial IRGs share their GTPase and helical domains. Inside bacteria, some jumbo (large-genome) phages form a membrane-bound vesicle [19] that similarly shelters their DNA, and the defense protein Avs5 detects infection there [20]. Finding that IRGs rupture this vesicle could mean that their original job was to expose phage DNA to CRISPR nucleases and restriction enzymes.

### Q2. Is the IRG helical domain an older membrane-disrupting module that a GTPase came to control?

The smallest working part of an immune protein can reveal its mechanism and origin. In some nucleotide-binding immune receptors from pepper plants, one domain alone can reach the plasma membrane and trigger cell death [21]. The mouse IRG Irgb6 may have a comparable part, because the protein binds membranes through helical regions [22] and deforms artificial membranes without GTP [23], and some bacterial proteins resemble the IRG helical domain but lack a GTPase. If these bacterial proteins damage membranes, the GTPase might have been added to control an older rupture mechanism.

## Data sources

### D1. GTDB bacterial genomes

Species genomes searched for whole-length bacterial IRG-family GTPases

### D2. Mouse Irga6 crystal structure

Reference structure of mouse Irga6 used to score predicted bacterial structures

- [5FPH](https://www.rcsb.org/structure/5FPH)
- [1TPZ](https://www.rcsb.org/structure/1TPZ)

### D3. Flavobacterium IRG protein

*Flavobacterium saccharophilum* IRG-family GTPase of 371 residues

- [WP_072976126.1](https://www.ncbi.nlm.nih.gov/protein/WP_072976126.1)
- [A0A1M7MKD6](https://www.uniprot.org/uniprotkb/A0A1M7MKD6)

### D4. Caldimonas tepidiphila genome

Type-strain genome of *Caldimonas tepidiphila* carrying a whole-length IRG

- [GCF_003569765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003569765.1/)

### D5. AlphaFold DB models

Predicted protein structures, version 4, for bacterial IRG-family proteins

### D6. UniProt Swiss-Prot

Reviewed IRG entries used to test search profiles

## References

1. Cury et al. 2024, Cell Host & Microbe. “Conservation of antiviral systems across domains of life reveals immune genes in humans.” The study examined conservation of antiviral defense systems across domains of life, and the title reports that this conservation revealed immune genes in humans. [Link](https://doi.org/10.1016/j.chom.2024.08.002)
2. Kranzusch 2026, Nature. “Shared principles of human and bacterial antiviral immunity.” This review described principles of antiviral immunity shared by humans and bacteria. [Link](https://doi.org/10.1038/s41586-026-10756-5)
3. Bernheim et al. 2024, PLoS Biology. “The immune modules conserved across the tree of life: Towards a definition of ancestral immunity.” This article proposed a definition of ancestral immunity from immune modules conserved across the tree of life. [Link](https://doi.org/10.1371/journal.pbio.3002717)
4. Ledvina & Whiteley 2024, Nature Reviews Microbiology. “Conservation and similarity of bacterial and eukaryotic innate immunity.” This review compared bacterial and eukaryotic innate immunity. [Link](https://doi.org/10.1038/s41579-024-01017-1)
5. Wein & Sorek 2022, Nature Reviews Immunology. “Bacterial origins of human cell-autonomous innate immune mechanisms.” This review addressed the bacterial origins of human cell-autonomous innate immune mechanisms. [Link](https://doi.org/10.1038/s41577-022-00705-4)
6. Aravind et al. 2024, Annual Review of Genetics. “The Prokaryotic Roots of Eukaryotic Immune Systems.” This review traced eukaryotic innate immune components, including STAND and GTPase-clade P-loop NTPase domains, to prokaryotic immune and conflict systems acquired by lateral transfer. [Link](https://doi.org/10.1146/annurev-genet-111523-102448)
7. Hunn et al. 2011, Mammalian Genome. “The immunity-related GTPases in mammals: a fast-evolving cell-autonomous resistance system against intracellular pathogens.” This review characterized the mammalian immunity-related GTPases as a fast-evolving, cell-autonomous resistance system against intracellular pathogens and suggested that they may have been acquired from cyanobacteria. [Link](https://doi.org/10.1007/s00335-010-9293-3)
8. Hunn 2007, doctoral thesis, University of Cologne. “Evolution and Cellular Resistance Mechanisms of the Immunity-Related GTPases.” Noted bacterial GTPases with IRG-like sequence and predicted secondary structure, and raised the possibility that chordate IRG genes came from bacteria by horizontal transfer. [Link](https://kups.ub.uni-koeln.de/3334/1/HunnJ_PhD_thesis.pdf)
9. Bekpen 2006, doctoral thesis, University of Cologne. “Evolutionary and functional studies of p47 GTPases involved in cell autonomous immunity.” Proposed that the IRG family might have come from cyanobacteria by horizontal transfer, noting GTPases with homology in the GTPase domain only but similar predicted secondary structure. [Link](https://kups.ub.uni-koeln.de/1748/1/Bekpen_Cemalettin_Phd_thesis.pdf)
10. Pilla-Moffett et al. 2016, Journal of Molecular Biology. “Interferon-Inducible GTPases in Host Resistance, Inflammation and Disease.” This review covered interferon-inducible GTPases and their roles in host resistance, inflammation, and disease. [Link](https://doi.org/10.1016/j.jmb.2016.04.032)
11. Bekpen et al. 2005, Genome Biology. “The interferon-inducible p47 (IRG) GTPases in vertebrates: loss of the cell autonomous resistance mechanism in the human lineage.” Surveying vertebrate genomes, the study found IRG GTPases in mammals and bony fish but not invertebrates, noting cyanobacterial putative GTPases with IRG-reminiscent features of unestablished relationship. [Link](https://doi.org/10.1186/gb-2005-6-11-r92)
12. Rakesh & Krishnan 2025, bioRxiv. “Expanding the Landscape of BREX Diversity: Uncovering Multi-Layered Functional Frameworks and Identification of Novel BREX-Related Defense Systems.” This preprint, since published in Nucleic Acids Research (2026), surveyed BREX and BREX-related defense systems. [Link](https://doi.org/10.1101/2025.10.09.681413)
13. Richter et al. 2022, Peer Community Journal. “EukProt: A database of genome-scale predicted proteins across the diversity of eukaryotes.” Described EukProt, a database of predicted proteins across the diversity of eukaryotes. [Link](https://doi.org/10.24072/pcjournal.173)
14. Wei et al. 2020, iScience. “Chromosome-Level Clam Genome Helps Elucidate the Molecular Basis of Adaptation to a Buried Lifestyle.” This clam genome study reported an expansion of interferon-inducible GTPase genes in two buried bivalves. [Link](https://doi.org/10.1016/j.isci.2020.101148)
15. Dunlap et al. 2013, BMC Genomics. “KEGG orthology-based annotation of the predicted proteome of *Acropora digitifera*: ZoophyteBase - an open access and searchable database of a coral genome.” Annotation of the *Acropora digitifera* proteome listed a coral gene as interferon gamma-induced GTPase (IGTP), the name of a mouse IRG. [Link](https://doi.org/10.1186/1471-2164-14-509)
16. Yang et al. 2020, The Journal of Cell Biology. “Terminal web and vesicle trafficking proteins mediate nematode single-cell tubulogenesis.” Described EXC-1, with two RAS-like GTPase domains, as the sole nematode homolog of mammalian IRG proteins. [Link](https://doi.org/10.1083/jcb.202003152)
17. Grussendorf et al. 2016, Genetics. “Facilitation of Endosomal Recycling by an IRG Protein Homolog Maintains Apical Tubule Structure in *Caenorhabditis elegans*.” Cloning of the *Caenorhabditis elegans* gene *exc-1* showed that it encodes a homolog of mammalian IRG proteins. [Link](https://doi.org/10.1534/genetics.116.192559)
18. Martens et al. 2005, PLoS Pathogens. “Disruption of Toxoplasma gondii Parasitophorous Vacuoles by the Mouse p47-Resistance GTPases.” Mouse IRGs accumulated in a GTP-dependent manner at vacuoles containing *Toxoplasma gondii*, and the vacuole membrane vesiculated and was finally disrupted. [Link](https://doi.org/10.1371/journal.ppat.0010024)
19. Birkholz et al. 2025, Annual Review of Genetics. “The Biology of Nucleus-Forming Jumbo Phages.” This review described how infection by nucleus-forming jumbo phages begins with the formation of a transcriptionally active, membrane-bound vesicle. [Link](https://doi.org/10.1146/annurev-genet-111523-102019)
20. Muralidharan et al. 2026, Molecular Cell. “Molecular basis for anti-jumbo phage immunity by AVAST type 5.” The bacterial defense protein Avs5 localized to the early vesicles that help protect jumbo phage genomes, sensed a phage protein there, and arrested infection. [Link](https://doi.org/10.1016/j.molcel.2026.01.004)
21. Lee et al. 2020, New Phytologist. “Genome‐wide functional analysis of hot pepper immune receptors reveals an autonomous NLR clade in seed plants.” Autoactive coiled-coil domains from a group of pepper nucleotide-binding immune receptors localized to the plasma membrane and induced cell death. [Link](https://doi.org/10.1111/nph.16878)
22. Saijo-Hamano et al. 2021, Life Science Alliance. “Structural basis of membrane recognition of Toxoplasma gondii vacuole by Irgb6.” In crystal structures of the mouse IRG Irgb6, N- and C-terminal helical regions formed the membrane-binding interface, which changed conformation when GTP bound. [Link](https://doi.org/10.26508/lsa.202101149)
23. Yamada et al. 2022, Frontiers in Cellular and Infection Microbiology. “Recruitment of Irgb6 to the membrane is a direct trigger for membrane deformation.” Recombinant Irgb6 deformed liposomes into tubules without guanine nucleotide, and most tubules disappeared when added GTP or GDP detached the protein from the membrane. [Link](https://doi.org/10.3389/fcimb.2022.992198)

## Related conjectures

- [223. A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF](../../07-cellular-complexity/223-a-possible-carf-relative-in-eukaryotes/conjecture.md)
- [208. Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells](../../07-cellular-complexity/208-candidate-bacterial-homologs-of-orai/conjecture.md)
- [155. The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes](../../02-gene-editors/155-an-extra-argonaute-in-dinoflagellates/conjecture.md)
- [139. Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria](../../07-cellular-complexity/139-bacterial-xxylt1-homolog/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/279

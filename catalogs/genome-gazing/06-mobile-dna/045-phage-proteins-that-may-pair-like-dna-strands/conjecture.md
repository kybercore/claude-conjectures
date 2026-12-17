---
id: 45
title: "Two proteins of some aquatic phages may pair residue by residue as long antiparallel strands"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Phages", "DNA/RNA binding", "Protein structure", "Marine", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Repeat proteins", "Protein folds", "Protein evolution", "Virology", "Bacteriophages", "Cross-strand residue pairs", "Tandem-repeat proteins", "Uncultured, mostly marine phages", "Microbes", "Proteins", "Evolution", "Genomes", "DNA reads"]
related: [188, 137, 59, 51]
version: 3
released_at: "2026-12-17T16:19:15Z"
source: "https://conjectures.claude.com/genome-gazing/45"
---

# 45. Two proteins of some aquatic phages may pair residue by residue as long antiparallel strands

## Teaser

Aligning the two proteins in opposite directions typically brings most of their aromatic residues face to face with lysine, arginine, histidine or glutamine.

## Significance if true

DNA strands pair base by base, whereas proteins are known to bind one another through folded surfaces, short repeats or long coiled coils. If the conjecture is correct, two proteins of aquatic phages would instead pair residue by residue over hundreds of positions as antiparallel strands. As in DNA, the sequence of one strand could constrain its partner and determine how the two line up. Life would thus have evolved strand-pairing codes in both nucleic acids and proteins.

## Summary

Two different proteins can form one filament, as in spectrin [1] and some phage tail fibers [2][3]. The choice of partner can depend on specific residue pairs, for example in coiled coils [4][5] and collagen-mimetic peptides [6], and theorists have long proposed amino acid pairing codes [7][8]. Aquatic metagenome assemblies now reveal a family of phage gene pairs encoding two repetitive, threonine-rich proteins. When these proteins are aligned in opposite directions, a median 61% of their aromatic residues face lysine, arginine, histidine, or glutamine, compared with 24% when the partner comes from a distant lineage (Fig. 1a, b). This match usually exceeds what the repeats alone would produce, and it favors particular residue pairs, such as tyrosine–histidine. Among related phages, facing regions of the two sequences also tend to change together. The proteins may thus zip into an antiparallel β-ribbon in which a residue-pairing code narrows the choice of partner and sets the register of their alignment (Fig. 1a).

![Below a DNA zipper of the same form, two phage protein chains run in opposite directions, with Trp facing Arg or Gln and Tyr facing His, and close into a dashed ribbon, above bar charts of 61% against 24% of aromatics matched and of favored and avoided residue pairs.](figures/figure.svg)

**Fig. 1.** Two threonine-rich phage proteins, chains A and B, may zip into a β-ribbon through a residue-pairing code, rather than through the usual folded surfaces. The code would narrow partner choice. (a) Like DNA strands, the chains match in antiparallel alignment, with aromatic residues often facing Lys, Arg, His, or Gln (matched aromatics), although contact has not been shown. Residue pairs are illustrative, and intervening residues are omitted. Solid features have been observed, whereas dashed features are proposed or expected. (b) Across 73 sequence clusters (groups of related gene pairs), chain A matches its natural partner better (median 61% versus 24%) than it matches B chains from distant lineages (380 control pairings). However, the natural partner rarely outscores B chains from the closest relatives (not plotted). (c) In aligned chains from 25 sequence clusters, Tyr–His pairs are more frequent (307 versus 120) than expected by chance (estimated by permuting residues), whereas Trp–His, Phe–His, and Tyr–Gln pairs, counted together, are less frequent (32 versus 303).

## Outcome

_None._

## Evidence

### E1. Contigs of two diverged phages encode protein pairs that match in antiparallel orientation, with over 80% of aligned aromatic residues facing Lys, Arg, His, or Gln.

In phage 1, recovered from salt-marsh metatranscriptomes, neighboring genes encode chains A and B, two long, repetitive, threonine-rich proteins of unknown function. When chain B was reversed and slid along chain A without gaps, one register (offset) stood out, in which 195 of the 235 aligned aromatic residues of both chains faced Lys, Arg, His, or Gln (Fig. 2). In the next-best register, 128 were matched in this way. The most frequent matched pairs in the best register were Trp–Arg (a known cation–π pair [9][10]), Tyr–His, and Trp–Gln. In principle, such a match could arise from the repeats alone or from base complementarity between the two genes. However, when chain B was shuffled with neighboring repeats kept together, at most 167 aromatic residues were matched (Fig. 2). As for complementarity, only 25 of 957 pairs of facing codons were reverse complements. A second phage, from coastal seawater (phage 2), encodes chains that share about 50% identity with those of phage 1 at aligned positions where neither residue is Thr or Ser. Nevertheless, its two chains matched each other just as well, at 187 of 215 aligned aromatic residues (Fig. 2). When chain B instead came from phage 1 or another lineage, at most 95 were matched. The match has therefore persisted while the two phages diverged.

![Beside a drawing of an aromatic residue facing Lys, Arg, His or Gln across antiparallel chains, bars show 195 of 235 aligned aromatic residues matched in phage 1, against at most 167 with chain B shuffled, 128 in the next-best register and 68 with parallel chains, and 187 of 215 in phage 2, against at most 95 with a foreign chain B.](figures/ev-founders-chart.svg)

**Fig. 2.** Protein chains A and B match in antiparallel orientation in two phages. A match (left) is an aromatic residue of either chain facing Lys, Arg, His, or Gln. In phage 1 (top), the best register matches 195 of 235 aligned aromatics, versus at most 167 with chain B shuffled in a way that keeps neighboring repeats together, 128 in the next-best register, and 68 with parallel chains. Stricter shuffles leaving 78% of chain B in place also reached 195 (not plotted). In phage 2 (bottom), 187 of 215 aligned aromatics match, versus at most 95 with a foreign chain B from another phage.

**Limitations.** These repetitive chains could match in sequence without zipping into a ribbon. In phage 1, strict shuffles that left 78% of chain B in place matched as many residues as the real chain.

- **Data:** Salt-marsh metatranscriptome assemblies (D1); IMG/VR v4.1 (D2)
- **Inputs:** Phage 1: four near-identical JGI IMG/M metatranscriptome contigs from Skidaway Island (sets 3300023706, 3300016727, 3300023709, and 3300016736), encoding chain A (1,154 residues) and chain B (971 residues). Phage 2: IMG/VR v4.1 contig IMGVR_UViG_3300047157_000186 (249,819 nucleotides), with gene A at nucleotides 140,216–143,665 and gene B at 143,725–146,649. Controls used foreign B chains (199 for phage 1 and 193 for phage 2), and the survey of solved structures used 52,322 Protein Data Bank entries.
- **Method:** For every gapless antiparallel register, a custom program counted the Trp, Tyr, and Phe residues in both chains that faced Lys, Arg, His, or Gln. These residue classes were chosen after inspection of the sequences. Each shuffle of chain B was scored in its best register (1,000–2,000 draws per type of shuffle). In two preset tests, ESMFold2 (public weights, five seeds) was run on seven targets with paired alignments and on 21 natural pairs without alignments. Predicted structures of individual related chains came from the public ESM Atlas and from ESMFold2.1-Fast.
- **Outputs:** For each phage, the number of matched residues in each register, the maximum and 99th percentile of each type of shuffle, and the residue pairs in the best register.

### E2. Aquatic metagenome assemblies extend the antiparallel match to most sequence clusters of this gene family and show that it favors particular residue pairs.

To measure how common the antiparallel match is, gene pairs were selected by two terminal motifs rather than by how well they matched. These motifs, taken from pairs already found to match, recovered 602 gene pairs in 73 sequence clusters. Across these clusters, a median 61% of aromatic residues faced Lys, Arg, His, or Gln when the encoded proteins, chains A and B, were aligned antiparallel. This share fell to 24% in distant pairings, in which chain B came from a distant lineage (Fig. 1b). Each cluster was also tested against repeat-preserving shuffles of its chain B. Nearly all clusters (70–71 of 73, depending on the random draw) outscored their shuffles, whereas none of 380 distant pairings did (about 1% in a separate count restricted to two-motif clusters). In most clusters, therefore, repeats and composition alone do not explain the match, although 9% of unrelated repeat-protein pairs narrowly passed a similar test. The matched residues also showed finer preferences: His favored Tyr, and Gln favored Trp. When these preferences were retested on 25 partly independent clusters, the aromatic residue facing His was Tyr in 307 of 317 cases, compared with 120 expected by chance. By contrast, Trp–His, Phe–His, and Tyr–Gln pairs were avoided, occurring only 32 times in total, compared with 303 expected (Fig. 1c). This pattern of favored and avoided pairs fits a pairing code.

**Limitations.** The chains could match without touching, having inherited the pattern from one hairpin-like protein that later split. B chains from the closest relatives nearly always match chain A as well as its natural partner does.

- **Data:** Aquatic metagenome assemblies (D3); IMG/VR v4.1 (D2)
- **Inputs:** 602 gene pairs (same-strand neighbors at most 1,400 nucleotides apart), drawn from 13,357 pairs of open reading frames in 22,011 public aquatic assemblies (JGI IMG/M, ENA, Logan, and NCBI). These candidates had already passed a cut of at least 45 threonine or serine residues in some 100-residue window and the family’s tripeptide filter on both chains. Comparisons used 380 distant pairings, 550 pairs of unrelated repeat proteins from neighboring genes, and 177 reference gene pairs from 87 lineages (IMG/VR v4.1 and other assemblies).
- **Method:** The two motifs were short profiles (14–17 residues for chain A, 15–39 for chain B), sought in the first 110 residues of chain A and the last 110 of chain B. Gene pairs were clustered at a 10-mer containment of at least 0.3, and lineages counted as distant below a 6-mer containment of 0.15. The 380 distant pairings were drawn over 132 representatives, including 57 single-motif clusters; among two-motif clusters alone, about 1% of distant pairings passed in a separate count on 470 gene pairs, in which 75–79 of 81 clusters passed. A custom program counted matched residues in the best gapless antiparallel register. Three types of shuffle reordered chain B by single repeats, by repeats with their neighbors preserved, or by 72-residue blocks, and each shuffled chain was realigned (200 or 1,000 draws). A cluster passed if it exceeded the 99th percentile of each type of shuffle, and a margin of at least 15 matched residues counted as wide. Residue preferences seen in the reference pairs were tested in 25 clusters against within-pair permutations, in registers chosen from Lys and Arg alone. The shuffles, the margin and the preference tests were preset.
- **Outputs:** For each cluster, the best register, number of matched residues, shuffle percentiles, and test outcome. For each type of residue pair, observed and expected counts.

### E3. Metagenome assemblies of related phages show that facing regions of the two chains also tend to change together.

Closely related phages were compared to test whether a change in one chain is mirrored by a change in the region of the other that faces it in antiparallel alignment. Among 460 insertions and deletions (indels) in gene pairs and in single-chain relatives, which encode A and B as one protein, 54% were mirrored, compared with 11% expected by chance. Moreover, in all 24 lineages of the family that were scored, corresponding indels lay in reverse order along the two chains, as antiparallel pairing predicts. A further test examined substitutions at the mostly small residues that alternate, as in a β-strand, with the positions that carry the match (aromatic residues facing Lys, Arg, His, or Gln). These intervening residues were not used to align the chains, yet in 985 held-out gene pairs they too tended to change together. Joint substitutions were 1.75 times as frequent at two and four residues before the facing position as at more distant positions (lower 95% confidence limit, 1.43). Together with the reverse order of the indels, the excess at this small offset fits an antiparallel ribbon with slightly staggered backbones.

**Limitations.** Joint change could reflect the use of only matching gene pairs rather than physical contact. Misaligned or wrongly partnered control chains sometimes showed as large an excess of joint substitutions as correctly aligned partners.

- **Data:** Aquatic metagenome assemblies (D3)
- **Inputs:** 460 indels between relatives that were at least 80% identical (182 in gene pairs, 272 in single-chain relatives, and 6 in mixed comparisons), and 985 held-out gene pairs from about 2.8 TB of aquatic metagenome assemblies.
- **Method:** The order of indels was compared between the chains when each had two or more indels of different sizes. For intervening residues, custom programs compared the rate of joint substitutions two and four residues before the facing position with the rate 6–12 residues away. These test positions were chosen in a separate set of gene pairs, and lineages were weighted equally and bootstrapped. Controls shifted the alignment, paired chains from different comparisons, or counted only substitutions that were isolated in both chains. The tests of joint substitution and indel mirroring were preset, although the indel count and the test of changes facing substituted aromatic, basic, or amide residues used an identity cutoff of 80% instead of the planned 70%, because randomly paired chains can reach about 70% identity. The count of indel order was exploratory.
- **Outputs:** For each comparison of relatives, counts of indels that were mirrored, in reverse order, or in one chain only. For each distance from the facing position, observed and expected joint substitutions.

### E4. Long reads from six marine phage populations show that length changes of equal size in the two chains occur on the same DNA molecule.

Because repetitive genes can be misassembled, mirrored length changes were also sought in PacBio HiFi metagenomes, in which a single read can span both genes. Six phage populations each contained a variant in which a matched region of chain A had changed in length by 12–86 residues and chain B had changed by the same amount (Fig. 3a). In five populations, the two changes lay at positions consistent with facing each other; in the sixth they appeared displaced, but a tandem repeat makes their positions ambiguous. In all six, the two changes were found only together (Fig. 3b): of the 192 molecules that covered both positions, 36 carried both changes and the rest carried neither (one further variant, with unequal changes, was excluded). Reads likewise confirmed seven mirrored changes between the two halves of single-chain relatives, which encode A and B as one protein. In these cases, therefore, mirroring is not an artifact of assembly.

![Six phage populations lie on the line of equal length change in chains A and B, from −86 to +12 residues, and drawn long reads stand beside bars of 36 DNA molecules with both changes, none with only one and 156 with neither.](figures/ev-reads-chart.svg)

**Fig. 3.** In six marine phage populations, equal length changes in protein chains A and B were found only together. (a) Each point compares the two chains’ changes in one population (−86, −40, −28, −18, −16, and +12 residues). (b) Of 192 DNA molecules (long reads) covering the variable positions in both genes, 36 carried both changes, none carried only one, and 156 carried neither. Dashed outlines mark combinations that were not found. One variant with unequal changes was excluded, and further searches also found unequal changes and changes in one chain alone.

**Limitations.** The matching changes could be coincidental, because repeats shared by both genes can favor equal sizes. Further long-read searches found both equal and unequal changes, with three molecules lacking 62–146 residues from one chain alone.

- **Data:** PacBio HiFi metagenomes (D4); Aquatic metagenome assemblies (D3)
- **Inputs:** 3,065 reads with the family’s sequence pattern from 36 PacBio HiFi marine metagenomes (412 Gb), including runs ERR10946523, ERR10946524, ERR16662437, ERR9769279, ERR9769280, ERR9769281, ERR9769285, ERR9769298, SRR28395892, SRR31805819 and SRR32280803. Further searches used 150 marine PacBio runs (1,640 molecules covering both positions) and 21 more long-read runs (about 100 new molecules).
- **Method:** A custom program aligned the reads. The preset test of mirroring frequency considered in-frame length changes of six or more nucleotides that were seen on two or more molecules. A change counted as mirrored when, on the same molecule, the other chain had changed by the same length within 12 residues of the facing position. Passing required five or more independent changes, with at least 60% mirrored (permutation *P* < 0.01). The unequal variant was excluded post hoc from the count of molecules.
- **Outputs:** For each length change, the number of molecules that carry it in both chains, in one chain or in neither.

## Validation

_None._

## Follow-ups

*If two phage proteins zip into an antiparallel ribbon through a residue-pairing code…*

### Q1. Can an incoming chain displace one strand of the ribbon residue by residue, as in DNA?

DNA strands bind tightly yet can trade partners stepwise over hundreds of positions, an ability that proteins with a pairing code might share. One designed coiled coil was disrupted by a peptide targeting its overhanging end [11], whereas other pairs appeared to separate before changing partners [12]. A ribbon held by hundreds of weak contacts might fray at its ends but rarely separate, and misaligned repeats would leave an overhang from which another chain could zip in. Finding such exchange could explain how these repetitive chains reach their proper register.

### Q2. Do some single-chain relatives use the code to fold into branched shapes, as RNA does?

Besides selecting partners, a pairing code could let proteins fold without the usual hydrophobic core. Some single-chain relatives show mirrored changes between their two halves, as expected of hairpins, and cation–aromatic pairs like those in the code help stabilize short synthetic hairpins [13]. Duplicating a hairpin’s tip could create a fork, and more paired segments could build larger shapes, much as coiled-coil pairing folded a designed chain into a tetrahedron [14]. An answer might reveal natural proteins whose shapes can be read from pairing rules.

## Data sources

### D1. Salt-marsh metatranscriptome assemblies

JGI IMG/M assemblies from Skidaway Island, Georgia, containing phage 1

- [3300023706](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023706)
- [3300016727](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300016727)
- [3300023709](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023709)
- [3300016736](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300016736)

### D2. IMG/VR v4.1

Uncultivated virus genomes, including the coastal seawater contig of phage 2 (IMGVR_UViG_3300047157_000186)

### D3. Aquatic metagenome assemblies

Public aquatic assemblies from JGI, ENA, Logan, and NCBI used to choose the 73 clusters

### D4. PacBio HiFi metagenomes

Long-read marine metagenome runs used to test matched length changes

- [ERR10946523](https://www.ebi.ac.uk/ena/browser/view/ERR10946523)
- [ERR10946524](https://www.ebi.ac.uk/ena/browser/view/ERR10946524)
- [ERR16662437](https://www.ebi.ac.uk/ena/browser/view/ERR16662437)
- [ERR9769279](https://www.ebi.ac.uk/ena/browser/view/ERR9769279)
- [ERR9769280](https://www.ebi.ac.uk/ena/browser/view/ERR9769280)
- [ERR9769281](https://www.ebi.ac.uk/ena/browser/view/ERR9769281)
- [ERR9769285](https://www.ebi.ac.uk/ena/browser/view/ERR9769285)
- [ERR9769298](https://www.ebi.ac.uk/ena/browser/view/ERR9769298)
- [SRR28395892](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28395892)
- [SRR31805819](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31805819)
- [SRR32280803](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280803)

## References

1. Brown et al. 2015, PLoS Computational Biology. “The Physiological Molecular Shape of Spectrin: A Compact Supercoil Resembling a Chinese Finger Trap.” Modeling with crosslinking and electron microscopy described spectrin α- and β-chains associating laterally antiparallel as a hollow supercoil, pairing specific complementary repeats despite unequal chain lengths. [Link](https://doi.org/10.1371/journal.pcbi.1004302)
2. Valentová et al. 2024, The EMBO Journal. “Structure and replication of *Pseudomonas aeruginosa* phage JBD30.” Cryo-EM of *Pseudomonas aeruginosa* phage JBD30 showed each of three baseplate tail fibers built from three gp47–gp48 heterodimers of similar fold, which embrace the type IV pilus. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11445458/)
3. Pang et al. 2026, PLoS Biology. “A split nozzle and two-protein chain-like fibers define the tail architecture of *Pseudomonas aeruginosa* podophage A1002.” Cryo-EM of *Pseudomonas aeruginosa* podophage A1002 revealed chain-like tail fibers built from seven gp40 dimers and four gp41 dimers, docked on a nozzle-rope protein. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13730344/)
4. Vinson et al. 1993, Genes & Development. “Dimerization specificity of the leucine zipper-containing bZIP motif on DNA binding: prediction and rational design.” An interhelical salt bridge rule predicted dimerization partners of bZIP leucine zippers. Gel mobility-shift assays confirmed the predictions, and designed proteins behaved as predicted. [Link](https://doi.org/10.1101/gad.7.6.1047)
5. Beck et al. 1993, Journal of Molecular Biology. “Ionic Interactions in the Coiled-coil Domain of Laminin Determine the Specificity of Chain Assembly.” In laminin’s 75-nm triple-stranded coiled coil, counts of interchain ionic interactions resembled the chain preferences observed in vitro, whereas counts of hydrophobic interactions were similar for all chain combinations. [Link](https://doi.org/10.1006/jmbi.1993.1284)
6. Yao et al. 2025, The Journal of Physical Chemistry B. “Evaluation of Orientation-Dependent Cation−π Pairwise Effects within Collagen Triple Helices.” Collagen-mimetic peptides showed N→C axial Arg–aromatic pairs stabilized triple helices while lateral pairs destabilized them, and two complementary Arg/Tyr peptides formed AAB heterotrimers. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12086834/)
7. Root-Bernstein 1982, Journal of Theoretical Biology. “Amino acid pairing.” Model building of all 210 amino acid pairs found at most 26 that could bond, and only on a parallel β-ribbon. The list includes Phe and Tyr with Lys or Arg but not Trp-Arg, Trp-Gln, or Tyr-His. [Link](https://doi.org/10.1016/0022-5193%2882%2990083-2)
8. Biro 2007, Theoretical Biology and Medical Modelling. “The Proteomic Code: a molecular recognition code for proteins.” Reviewed proposed amino acid pairing codes from complementary-codon and hydropathy theories, proposing that co-locating residues are encoded by codons complementary at first and third positions. [Link](https://doi.org/10.1186/1742-4682-4-45)
9. Gallivan & Dougherty 1999, Proceedings of the National Academy of Sciences. “Cation-π interactions in structural biology.” Surveying Protein Data Bank structures for Lys/Arg–aromatic pairs, cation-π interactions proved common, Arg exceeded Lys, and Trp was strongly favored, over one-fourth participating. [Link](https://doi.org/10.1073/pnas.96.17.9459)
10. Calinsky & Levy 2024, The Journal of Physical Chemistry B. “Aromatic Residues in Proteins: Re-Evaluating the Geometry and Energetics of π–π, Cation−π, and CH−π Interactions.” Quantum calculations on protein residue pairs found Lys–aromatic cation-π geometries rarely populated and weaker than Arg’s; His was excluded because of protonation ambiguity. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11403661/)
11. Gröger et al. 2017, Angewandte Chemie International Edition. “Strand Displacement in Coiled‐Coil Structures: Controlled Induction and Reversal of Proximity.” A coiled coil of two peptides of unequal size was reversibly disrupted, under non-denaturing conditions, by a third peptide that targeted its overhanging end. [Link](https://doi.org/10.1002/anie.201705339)
12. Groth et al. 2018, Chemical Science. “Kinetic studies on strand displacement in de novo designed parallel heterodimeric coiled coils.” A study that included more than 100 strand displacement reactions in heterodimeric coiled coils supported a dissociative mechanism. [Link](https://doi.org/10.1039/c7sc05342h)
13. Stanojlovic et al. 2021, ChemBioChem. “A Conformationally Stable Acyclic β‐Hairpin Scaffold Tolerating the Incorporation of Poorly β‐Sheet‐Prone Amino Acids.” Cross-strand contacts between cationic and aromatic side chains, together with a turn-inducing dipeptide, stabilized synthetic β-hairpins that tolerated varied residues on the opposite face. [Link](https://doi.org/10.1002/cbic.202100604)
14. Gradišar et al. 2013, Nature Chemical Biology. “Design of a single-chain polypeptide tetrahedron assembled from coiled-coil segments.” A designed polypeptide of 12 coiled-coil-forming segments self-assembled into a tetrahedron, and deleting segments or scrambling their order prevented correct assembly. [Link](https://doi.org/10.1038/nchembio.1248)

## Related conjectures

- [188. Peptide repeats in a *Bifidobacterium* protein family may pair by a one-to-one code, like DNA bases](../../07-cellular-complexity/188-complementary-repeats-in-protein-hairpins/conjecture.md)
- [137. Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes](../../07-cellular-complexity/137-archaeal-peptide-and-repeat-protein-gene-pairs/conjecture.md)
- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Two proteins of some aquatic phages may pair residue by residue as long antiparallel strands (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/45

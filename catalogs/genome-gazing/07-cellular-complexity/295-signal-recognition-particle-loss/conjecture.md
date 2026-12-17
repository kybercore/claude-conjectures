---
id: 295
title: "Membrane proteins from bacteria lacking the signal recognition particle may still need it when heterologously expressed"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Gene evolution", "Code and translation", "Protein targeting", "Membrane proteins", "Gene loss", "Membrane protein biogenesis", "Microbial evolutionary genomics", "signal recognition particle", "gene loss", "membrane protein targeting", "Diverse bacteria", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases"]
related: [68, 208, 25, 217]
version: 3
released_at: "2026-12-17T16:21:59Z"
source: "https://conjectures.claude.com/genome-gazing/295"
---

# 295. Membrane proteins from bacteria lacking the signal recognition particle may still need it when heterologously expressed

## Teaser

A membrane protein's need for help reaching the membrane would depend partly on the cell around it.

## Significance if true

Most cells use the signal recognition particle (SRP) to target nascent proteins for membrane insertion. Some bacteria have lost SRP, and their membrane proteins might be expected to have adapted to its absence. If the conjecture is correct, these proteins would instead still need SRP when made by another cell’s machinery. In their native cells, slow translation or membrane-bound mRNAs could make SRP dispensable. The need for a targeting factor would thus depend on the cell in which a protein is made.

## Summary

The signal recognition particle (SRP) is described as universally conserved [1], yet several bacteria lack it [2] and *Streptococcus mutans* survives its deletion [3]. In *Escherichia coli*, slower translation partly compensates for SRP loss [4][5], and one small protein inserts without SRP when made from membrane-bound mRNA [6]. A survey of 126,387 near-complete bacterial genomes now finds that 10,938 encode neither the SRP protein Ffh nor its receptor FtsY, reflecting repeated losses that extend to free-living species (Fig. 1a). In most SRP-lacking clades, a ribosomal protein on which SRP docks (uL29) has diverged. Membrane proteins, by contrast, retain the signal that SRP normally recognizes. In 30 SRP-lacking clades from a separate genome set, the first transmembrane helices of these proteins remain about as hydrophobic as in relatives that kept SRP (Fig. 1b). When made by another cell’s machinery, membrane proteins from SRP-lacking bacteria may therefore need SRP as much as their orthologs do.

![SRP brings a hydrophobic first helix to the membrane in typical bacteria, SRP-lacking bacteria keep that helix, and in a heterologous host their protein is proposed to insert with SRP but poorly without it, above bar charts showing almost unchanged helix hydrophobicity and uL29 diverged in 40 of 52 clades.](figures/figure.svg)

**Fig. 1.** Membrane proteins from bacteria lacking the signal recognition particle (SRP) may still need it when heterologously expressed. (a) SRP typically docks on ribosomal protein uL29 and recognizes a nascent protein’s hydrophobic first transmembrane helix for membrane insertion. In SRP-lacking bacteria, this helix is still hydrophobic, but slow translation or membrane-bound mRNA could make SRP dispensable, whereas in a heterologous host the same protein may insert poorly without SRP. Solid lines mark observations, and dashed lines mark proposals. (b) In 30 SRP-lacking clades from a separate genome set, relative hydrophobicity (first helix minus later helices) is only 0.0006 ± 0.0019 kcal per residue lower than in SRP-retaining relatives. The simulated control, a 3% weakening of first helices, lowers this measure by 0.017 kcal per residue. (c) In 40 of 52 clades classified as SRP-lacking, uL29 diverged more than the median ribosomal protein, compared with 26 clades expected by chance. Divergence is the loss of sequence conservation relative to an SRP-retaining sister clade.

## Outcome

**Being tested** *by* Johns Hopkins University

## Evidence

### E1. Genome sequences reveal that dozens of bacterial clades lack SRP and its receptor but retain the machinery for inserting membrane proteins.

A survey of 126,387 near-complete genomes found 10,938 that encode neither the SRP protein Ffh nor its receptor FtsY. Nearly all of these genomes (10,473) fell into 52 clades spread across 36 phyla. Most genomes in these clades (8,066) came from Patescibacteriota (the candidate phyla radiation), a small-genome phylum in which many members were reported to lack two SRP subunits [7]. However, SRP was also absent from larger genomes, as 793 of the 2,407 genomes from other phyla exceeded 2.5 Mb. Two further searches, in genomes sampled from the clades, supported the absence of SRP. First, more sensitive Pfam profiles detected the signal-binding domain of Ffh in only 9 of 208 genomes, compared with all 181 from SRP-retaining sister clades. Second, a conserved motif of the SRP RNA was found in only 3 of 104 genomes, compared with 71 of 91 from sister clades. By contrast, *secY*, *secA*, and *yidC*, which encode components of the insertion machinery, were each present in at least 96% of genomes in SRP-lacking clades. A separate phylogenetic analysis of 32,012 species inferred about 35 independent losses of SRP, or 22 when regain of SRP was given the same weight as loss. Bacteria have thus repeatedly lost the entire targeting system.

**Limitations.** Losses alone do not show that membrane proteins still need SRP, because their insertion could have become easier. The strictest phylogenetic analysis inferred about as many losses for the GTPase gene *lepA* as for SRP.

- **Data:** Genome Taxonomy Database (D1); Pfam (D4); bacterial genome sequences
- **Inputs:** The survey drew on 126,387 bacterial genomes of at least 90% completeness, the Genome Taxonomy Database (GTDB) tree, Pfam domain profiles, and the *E. coli* sequences of Ffh and FtsY. The separate phylogenetic analysis covered 32,012 of the 189,801 bacterial species in GTDB.
- **Method:** Genomes were searched with DIAMOND for Ffh (threshold, 200 bits) and FtsY (170 bits), and those lacking both were grouped on the GTDB tree into clades of at least five genomes. In genomes sampled from these clades and their sister clades, the proteomes were then searched with Pfam profiles, and the DNA was searched for a base-paired motif in helix 8 of the SRP RNA. The phylogenetic analysis counted losses under three treatments of the tree, among them merging weakly supported branches and allowing SRP to be regained.
- **Outputs:** The survey yielded the genomes and clades that lack *ffh* and *ftsY*, their genome sizes, and the frequencies of Ffh domains, the RNA motif, *secY*, *secA*, and *yidC*. The phylogenetic analysis gave estimates of the number of losses.

### E2. Closed chromosomes and annotated proteomes of cultured species confirm that the absence of SRP extends to some free-living bacteria.

Closed chromosomes allow gene loss to be checked without the gaps of draft assemblies. In the closed 3.52-Mb chromosome of *Pelolinea submarina*, a free-living marine fermenter, the genes around *rpsP* lie in the same order as in its relative *Brevifilum*. However, where *Brevifilum* has the SRP protein gene *ffh*, *Pelolinea* has only 268 bp of intergenic DNA. *Tichowtungia* likewise lacks the *ffh* gene that precedes *rpsP* in its relative *Pontiella*. To find any unannotated or divergent copy of *ffh* elsewhere, the closed chromosomes of *Pelolinea*, *Tichowtungia*, and two other bacteria were searched in all six reading frames. Their best matches to the signal-binding domain of Ffh scored only 9–11 bits, compared with 133 bits in *Pontiella*, and the SRP RNA motif was absent. In a separate search of annotated proteomes, *Dehalogenimonas formicexedens* lacked Ffh and its receptor FtsY but retained the SecY channel and YidC insertase. Ffh and FtsY were also missing from three other *Dehalogenimonas* genomes, whereas 20 genomes selected from other families of their phylum (Chloroflexota) encoded both. Finally, *Leptospira biflexa* and *Elusimicrobium minutum* had SecY but neither Ffh nor FtsY, consistent with reports of SRP loss in their groups [8][9]. These cultured bacteria thus appear to insert membrane proteins without SRP.

**Limitations.** SRP loss does not show that nascent proteins reach SecY unaided, because another factor could substitute. Searches in three genera would have missed unannotated SRP genes, and one *Dehalogenimonas* ATPase weakly matched Ffh.

- **Data:** NCBI genome assemblies (D2); NCBI annotated proteomes (D3)
- **Inputs:** The four closed chromosomes were those of *P. submarina* (GCF_003966975.1), *Tichowtungia* (GCF_009905215.1), *Thermospira* (GCF_023525255.1), and CBDATA01 (GCA_965115855.1). *Brevifilum* (GCF_900184705.1) and *Pontiella* (GCA_004299845.1 for gene order, GCF_900890705.1 for the six-frame search) served as SRP-retaining comparators. The separate search covered 49 public proteomes, among them those of *D. formicexedens* (GCF_001953175.1), *E. minutum* (GCF_000020145.1), and *L. biflexa* (GCF_000017685.1).
- **Method:** *Pelolinea* and *Tichowtungia* were compared with their relatives for gene order around *rpsP*. Each closed chromosome was translated in six frames and searched with Pfam profiles of three Ffh domains (filters disabled), and its DNA was searched for the helix 8 motif of the SRP RNA. The proteomes were searched for Ffh, FtsY, and SecY (E < 10⁻⁵) with profile hidden Markov models built from Swiss-Prot sequences, and YidC was identified from the *D. formicexedens* annotation (WP_076004057.1).
- **Outputs:** The analysis yielded gene maps of the *ffh* locus, domain scores and RNA motif counts for each closed chromosome, and each proteome’s best matches to Ffh, FtsY, and SecY.

### E3. Ribosomal protein sequences show that uL29, on which SRP docks, has diverged in most SRP-lacking clades.

Each of the 52 clades classified as SRP-lacking was compared with its SRP-retaining sister clade to find which ribosomal proteins had lost the most conservation. Of up to 50 proteins, uL29 had diverged the most overall. On a scale from 0 (most diverged) to 1, its mean rank was 0.24, compared with 0.38 for the next protein. Moreover, uL29 had diverged more than the median protein in 40 clades (26 expected by chance, *P* = 1.3 × 10⁻⁴; Figs. 1c, 2b) and more than any other protein in 13 of them. In control clades, which have kept SRP but lost one of four unrelated genes, uL29 instead ranked near the middle (mean ranks 0.40–0.53; Fig. 2c). Within uL29, the excess divergence was greatest at the presumed docking site (residues 25–41; Fig. 2a). This site covers both the end of the helix that the SRP protein Ffh clamps [10] and the turn that follows. In this segment, SRP-lacking clades had 137 changes from the consensus sequence, compared with only 40 in their sister clades. Control clades showed little such excess (125 changes, compared with 110 in their sister clades). Together, these results are consistent with relaxed selection on the docking site once SRP no longer binds there.

![Two solved structures show Ffh and SecY each touching uL29 within residues 25–41. Below, ribosomes drawn with and without SRP docked on uL29 sit above bars showing excess uL29 divergence in 40 of 52 SRP-lacking clades against 26 expected by chance, beside a dot plot in which uL29 ranks 0.24 after SRP loss (0 is most diverged), the next protein 0.38, and uL29 in four control groups 0.40 to 0.53.](figures/ev-ribosome-chart.svg)

**Fig. 2.** Ribosomal protein uL29, on which the signal recognition particle (SRP) docks, has diverged in most SRP-lacking clades. Divergence is loss of sequence conservation relative to the sister clade. (a) Solved *Escherichia coli* ribosomes are shown with SRP’s protein Ffh (left, PDB 5GAF) and the membrane channel SecY (right, PDB 5GAE), both in blue. For each ribosome, only uL29 and uL23 are drawn. Both partners touch uL29 within residues 25–41 (orange), the stretch that loses the most conservation in SRP-lacking bacteria. Ffh also touches residues 16–24 and 42. (b) uL29 diverged more than the median ribosomal protein in 40 of 52 SRP-lacking clades, compared with 26 expected by chance. (c) With ribosomal proteins ranked from 0 (most diverged) to 1, uL29 averaged 0.24 in these clades, compared with 0.38 for the next protein. In control clades, which kept SRP but lost one of four unrelated genes, uL29 averaged 0.40, 0.46, 0.47, and 0.53, where 0.5 indicates no effect.

**Limitations.** The divergence could reflect altered SecY docking rather than relaxed selection, because SecY and SRP bind overlapping uL29 sites [10]. SRP crosslinks mainly to another ribosomal protein, uL23 [11], which did not diverge unusually in SRP-lacking clades.

- **Data:** ribosomal protein sequences; Pfam (D4)
- **Inputs:** The analysis used sequences and Pfam family profiles of 50 ribosomal proteins. The sequences came from the 52 clades classified as SRP-lacking by the DIAMOND search, from control clades lacking *lepA*, *greA*, *ruvB*, or *rnc*, and from the sister clade of each.
- **Method:** Each protein was scored against its Pfam profile as a measure of conservation. Within each clade, ribosomal proteins were ranked by how far this score fell below that in the sister clade, and the ranks were scaled and averaged across clades. Changes from the consensus sequence were counted in each clade and its sister clade for three segments of the uL29 alignment (positions 3–24, 25–41, and 42–60), with exploratory boundaries for the middle segment.
- **Outputs:** The comparison yielded the mean rank of each ribosomal protein, the rank of uL29 in each clade, and counts of changes from the consensus by segment and by residue.

### E4. Membrane protein sequences from SRP-lacking bacteria, by contrast, show little change in the hydrophobicity of first transmembrane helices, which SRP is thought to recognize.

Without SRP to recognize it, a protein’s first transmembrane helix might be expected to weaken, becoming less hydrophobic relative to the later helices. This expectation was tested in a separate set of 13,398 bacterial genomes, including 640 that lacked both the SRP protein Ffh and its receptor FtsY. Across 30 SRP-lacking clades, the relative hydrophobicity of first helices was instead about the same as in the nearest SRP-retaining relatives (a decrease of only 0.0006 ± 0.0019 kcal per residue; Fig. 3). The measure was nonetheless sensitive to small changes: a simulated 3% weakening of first helices lowered it by 0.017 kcal per residue (Fig. 3). The recognition signal has thus outlasted the particle, consistent with a model in which SRP became dispensable in these bacteria while the proteins that it once targeted stayed the same. In this model, the proteins would still need SRP when made by another cell’s machinery.

![Three rows pair a membrane protein drawing with a bar chart in which, compared with SRP-retaining relatives, first-helix hydrophobicity in SRP-lacking clades falls by only 0.0006 kcal per residue (0.005 for aligned proteins), far less than the 0.017 of a simulated 3% weakening.](figures/ev-helices-chart.svg)

**Fig. 3.** First transmembrane helices change little in hydrophobicity after loss of the signal recognition particle (SRP), which is thought to recognize them. Bars show the decrease in relative hydrophobicity (first helix minus later helices of the same protein). The nearest SRP-retaining relatives define zero (top). In 30 SRP-lacking bacterial clades (middle), the decrease is 0.0006 ± 0.0019 kcal per residue for all membrane proteins and 0.005 ± 0.002 for those that could be aligned. The positive control (bottom), a simulated 3% weakening of first-helix hydrophobicity, gives a decrease of 0.017.

**Limitations.** Hydrophobicity alone does not show that the proteins still need SRP, and codons after first helices showed no slowing in SRP-lacking bacteria. First helices weakened in 35 of 52 SRP-lacking clades in a larger survey, though they also weakened in most control clades.

- **Data:** membrane protein sequences; bacterial genome sequences
- **Inputs:** The main comparison used membrane protein sequences from SRP-lacking clades and their nearest SRP-retaining relatives among 13,398 bacterial genomes. A second comparison used the 52 clades classified as SRP-lacking and 107 control clades of the larger genome survey.
- **Method:** For each protein, the hydrophobicity of later transmembrane helices was subtracted from that of the first. This relative hydrophobicity was compared between SRP-lacking clades and their nearest SRP-retaining relatives, for all membrane proteins and for aligned proteins, with a simulated 3% weakening of first helices as a positive control. In the larger survey, a clade was counted as having weaker first helices if their relative hydrophobicity was lower than in its sister clade.
- **Outputs:** The comparisons yielded observed and simulated differences in relative hydrophobicity (kcal per residue) and counts of clades with weaker first helices.

## Validation

_None._

## Follow-ups

*If bacteria repeatedly lost the signal recognition particle (SRP) without adapting their membrane proteins…*

### Q1. Does a bacterium’s need for SRP grow with the width of its cell?

Cell shape may help decide which molecular machines are essential. In *Escherichia coli*, a mutation that slows translation gives new proteins more time to reach the membrane and partly offsets SRP loss [5]. A shorter journey might help similarly, and two SRP-lacking species from different phyla are very thin: *Pelolinea submarina* is 130–150 nm wide [12] and *Elusimicrobium minutum* is 170–300 nm wide [13]. An answer could show whether SRP is what lets bacteria combine wide cells with fast translation.

### Q2. Do bacteria that lose SRP also lose many of their smallest membrane proteins?

Losing a delivery system may limit which kinds of protein a lineage can keep. Slow translation might partly replace SRP for long membrane proteins but should not help short ones that are finished before they emerge from the ribosome. One such protein, the 27-residue YohP of *Escherichia coli*, needs SRP for insertion in vitro [14], although translation from membrane-bound mRNA can bypass SRP [6]. Repeated loss of these proteins could reveal a cost of life without SRP, and those that remain might rely on membrane-bound mRNAs.

## Data sources

### D1. Genome Taxonomy Database

Bacterial tree and taxonomy used to group near-complete genomes into clades

### D2. NCBI genome assemblies

Closed chromosomes of four SRP-lacking bacteria and genomes of the SRP-retaining relatives Brevifilum and Pontiella

- [GCF_003966975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003966975.1/)
- [GCF_009905215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009905215.1/)
- [GCF_023525255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023525255.1/)
- [GCA_965115855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965115855.1/)
- [GCF_900184705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900184705.1/)
- [GCA_004299845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004299845.1/)
- [GCF_900890705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900890705.1/)

### D3. NCBI annotated proteomes

Proteins of 49 bacteria, including Dehalogenimonas species, Elusimicrobium minutum and Leptospira biflexa

- [GCF_001953175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001953175.1/)
- [GCA_000143165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000143165.1/)
- [GCA_001005265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001005265.1/)
- [GCF_039749495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_039749495.1/)
- [GCF_014672715.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014672715.2/)
- [GCF_000020145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000020145.1/)
- [GCF_000017685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000017685.1/)

### D4. Pfam

Profiles of Ffh domains and ribosomal protein families

### D5. Swiss-Prot

Ffh, FtsY and SecY sequences used to build search profiles (up to 150 entries each, seeded on the *E. coli* proteins)

- [SRP54_ECOLI](https://www.uniprot.org/uniprotkb/P0AGD7)
- [FTSY_ECOLI](https://www.uniprot.org/uniprotkb/P10121)
- [SECY_ECOLI](https://www.uniprot.org/uniprotkb/P0AGA2)

### D6. Structures shown

Experimental structures drawn in the figures

- [5GAF](https://www.rcsb.org/structure/5GAF)
- [5GAE](https://www.rcsb.org/structure/5GAE)

## References

1. Mayer et al. 2021, Frontiers in Microbiology. “Dynamics of Bacterial Signal Recognition Particle at a Single Molecule Level.” Tracking Ffh, FtsY and ribosomes in *Shewanella putrefaciens*, this study described SRP as a universally conserved ribonucleoprotein present in all domains of life. [Link](https://doi.org/10.3389/fmicb.2021.663747)
2. Rosenblad et al. 2009, RNA Biology. “Kinship in the SRP RNA family.” Comparative analysis of SRP RNA sequences and structures identified several bacteria lacking all SRP components and proposed seven taxonomic alignment groups for the SRP RNA family. [Link](https://doi.org/10.4161/rna.6.5.9753)
3. Hasona et al. 2005, Proceedings of the National Academy of Sciences. “Streptococcal viability and diminished stress tolerance in mutants lacking the signal recognition particle pathway or YidC2.” Deleting *ffh*, scRNA and *ftsY* in *Streptococcus mutans* left viable but acid- and salt-sensitive strains (also oxidant-sensitive without *ffh*); combined loss with YidC2 nearly abolished growth. [Link](https://doi.org/10.1073/pnas.0508778102)
4. Zhao et al. 2021, mBio. “Signal Recognition Particle Suppressor Screening Reveals the Regulation of Membrane Protein Targeting by the Translation Rate.” *Escherichia coli* lacking *ffh* survived via translation-initiation suppressor mutations that slowed translation, but grew about fivefold slower and still mistargeted some inner membrane proteins such as PotB. [Link](https://doi.org/10.1128/mbio.02373-20)
5. Zhao et al. 2021, Frontiers in Microbiology. “Compensating Complete Loss of Signal Recognition Particle During Co-translational Protein Targeting by the Translation Speed and Accuracy.” An *Escherichia coli* SRP suppressor with an S10-operon Shine–Dalgarno mutation survived Ffh loss but grew slowly, with a long lag and a damaged, detached inner membrane. [Link](https://doi.org/10.3389/fmicb.2021.690286)
6. Sarmah et al. 2023, Cell Reports. “mRNA Targeting Eliminates the Need for the Signal Recognition Particle During Membrane Protein Insertion in Bacteria.” In *Escherichia coli*, YohP translated from membrane-bound mRNA inserted without SRP, whereas cytosolic mRNA required it; the authors could not exclude SRP dependence for larger transcripts. [Link](https://doi.org/10.1016/j.celrep.2023.112140)
7. Moreira et al. 2021, Nature Communications. “Reductive evolution and unique predatory mode in the CPR bacterium *Vampirococcus lugosii*.” Genome completeness checks of the CPR bacterium *Vampirococcus lugosii* found all single-copy marker genes except two signal recognition particle subunits, noted as absent in many CPR bacteria. [Link](https://doi.org/10.1038/s41467-021-22762-4)
8. Fouts et al. 2016, PLoS Neglected Tropical Diseases. “What Makes a Bacterial Species Pathogenic?: Comparative Genomic Analysis of the Genus *Leptospira*.” Comparing 20 *Leptospira* genomes, no genes for SRP protein Ffh, receptor FtsY or SRP RNA were found, a loss also noted for *Dehalococcoides* and apparently SAR86. [Link](https://doi.org/10.1371/journal.pntd.0004403)
9. Harris & Goldman 2021, PLoS Computational Biology. “The very early evolution of protein translocation across membranes.” Phylogenetic surveys found few Elusimicrobia with SRP proteins FtsY and Ffh but long-branched SecY, suggesting SecY possibly evolved rapidly to compensate for SRP loss. [Link](https://doi.org/10.1371/journal.pcbi.1008623)
10. Jomaa et al. 2016, Nature Communications. “Structures of the *E. coli* translating ribosome with SRP and its receptor and with the translocon.” Cryo-EM of *Escherichia coli* ribosome complexes showed Ffh NG loops clamping the uL29 N-terminal helix, with SecY loop 6/7 contacting overlapping uL29 residues. [Link](https://doi.org/10.1038/ncomms10471)
11. Gu et al. 2003, RNA. “The signal recognition particle binds to protein L23 at the peptide exit of the *Escherichia coli* ribosome.” Site-specific photocrosslinking from two Ffh N-domain positions in *Escherichia coli* SRP labeled predominantly ribosomal protein L23 at the 50S peptide exit. [Link](https://doi.org/10.1261/rna.2196403)
12. Imachi et al. 2013, International Journal of Systematic and Evolutionary Microbiology. “Pelolinea submarina gen. nov., sp. nov., an anaerobic, filamentous bacterium of the phylum Chloroflexi isolated from subseafloor sediment.” *Pelolinea submarina*, a member of the phylum Chloroflexi from subseafloor sediment, grew as filaments longer than 10 µm and 130–150 nm wide. [Link](https://doi.org/10.1099/ijs.0.057547-0)
13. Geissinger et al. 2009, Applied and Environmental Microbiology. “The Ultramicrobacterium ‘ Elusimicrobium minutum ’ gen. nov., sp. nov., the First Cultivated Representative of the Termite Group 1 Phylum.” *Elusimicrobium minutum*, the first isolate of the phylum Elusimicrobia, had typically rod-shaped but variable cells 0.17–0.3 µm wide. [Link](https://doi.org/10.1128/aem.02697-08)
14. Steinberg et al. 2020, PLoS Biology. “Posttranslational insertion of small membrane proteins by the bacterial signal recognition particle.” SRP was essential in vitro for posttranslational insertion of the 27-residue *Escherichia coli* protein YohP, whose mRNA localized preferentially to the membrane in cells, independently of translation. [Link](https://doi.org/10.1371/journal.pbio.3000874)

## Related conjectures

- [68. Some freshwater T4-like phages may supply their own 16S ribosomal RNA to host ribosomes](../../06-mobile-dna/068-a-ribosomal-rna-gene-in-phages/conjecture.md)
- [208. Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells](../../07-cellular-complexity/208-candidate-bacterial-homologs-of-orai/conjecture.md)
- [25. The human noncoding RNA *LINC03112* may encode a peptide conserved across jawed vertebrates](../../08-animals-and-humans/025-candidate-peptide-from-a-noncoding-rna/conjecture.md)
- [217. Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins](../../07-cellular-complexity/217-candidate-slatt-relatives-in-plants/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Membrane proteins from bacteria lacking the signal recognition particle may still need it when heterologously expressed (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/295

---
id: 122
title: "Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "Fungi", "Invertebrates", "RNA processing", "Gene evolution", "Splicing and RNA processing", "Gene gain and loss", "Introns and inteins", "Noncoding RNA", "Protists", "RNA biology", "Evolutionary biology", "spliceosome", "snRNA", "introns", "Corals, Trichoplax, early fungi, social amoebae, Chromosphaera", "Animals", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "Protein databases"]
related: [175, 101, 1, 100]
version: 4
released_at: "2026-12-17T16:20:08Z"
source: "https://conjectures.claude.com/genome-gazing/122"
---

# 122. Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns

## Teaser

An extra counterpart of the spliceosome’s catalytic U6 RNA has coevolved with unusual introns that number only 1–16 per genome.

## Significance if true

Spliceosomes use small nuclear RNAs (snRNAs) to recognize introns and cut them out of messenger RNA precursors. Only two spliceosomes are known: the major one removes most introns, and the minor one removes a rare second class. If the conjecture is correct, corals, some early-diverging fungi, and social amoebae would have a third spliceosome that uses extra snRNAs to remove another rare class. Some eukaryotes would thus maintain separate splicing machinery for just a handful of introns.

## Summary

In the major spliceosome, U2 snRNA pairs with an intron’s branch site, and U4 delivers U6, which pairs with the 5′ splice site and forms the active site [1]. Variant snRNAs have been reported but were assigned to the known spliceosomes [2][3][4][5][6], and minor-like and hybrid introns have been described across eukaryotes [5]. Genomes of corals, some early-diverging fungi, and social amoebae now reveal extra U2-, U4-, and U6-type snRNAs (Fig. 1a). These RNAs largely co-occur with rare introns whose distinctive splice and branch sites define a third class. RNA-seq shows that third-class introns are spliced even in *Chromosphaera*, a protist with the extra snRNAs but no detectable minor spliceosome. Moreover, the U6-type RNA conserves most of the U6 active site and has coevolved with the introns’ 5′ splice sites. On branches mostly outside animals, an estimated 10.6 compensatory changes kept RNA and intron base-paired, compared with 1.5–3.0 in shuffled controls (Fig. 1c). The extra snRNAs may therefore form a third spliceosome that binds these introns and cuts them out (Fig. 1a).

![The major and minor spliceosomes each remove their introns, and a dashed third spliceosome of extra U2-, U4- and U6-type snRNAs in corals, some fungi and social amoebae may remove a rare intron that begins with ATACCA, above bars that show extra snRNA genes in stony corals, Mortierellaceae fungi and social amoebae but not sea anemones, and more compensatory changes between the U6-type RNA and the 5′ splice site than in shuffled controls.](figures/figure.svg)

**Fig. 1.** Extra small nuclear RNAs (snRNAs) may form a third spliceosome that removes third-class introns, rare introns (1–16 per genome) with distinctive splice and branch sites. (a) Major and minor spliceosomes (domes) use snRNAs to pair with these two sites in their own introns (most and few introns, respectively), and the extra snRNAs may bind third-class introns similarly. Solid lines mark observed features, and dashed lines mark proposed ones. (b) Extra snRNA genes were found in 48 of 48 stony coral genomes, 29 of 30 Mortierellaceae fungal species, and 10 of 10 social amoeba genera (although not in two *Dictyostelium* clades), but in 0 of 29 sea anemone genomes, which largely lack third-class introns. (c) In compensatory changes, the U6-type snRNA and the intron’s 5′ splice site both change but remain base-paired. An estimated 10.6 such changes occurred on phylogenetic branches mostly outside animals (114 taxa searched), compared with 1.5 and 3.0 in controls that shuffle changes among branches or nucleotide positions.

## Outcome

_None._

## Evidence

### E1. Genomes of corals, some early-diverging fungi, and social amoebae encode extra snRNAs that largely co-occur with a rare third class of introns.

A search of 299 animal genomes found extra U2-, U4-, and U6-type snRNA genes in corals, some of their relatives, and the placozoan *Trichoplax*, and a search of 516 animal genomes for the U2- and U6-type genes found them in no other animals. In the first search, all 48 stony corals examined had at least one such gene (48 assemblies of 47 species in 40 genera), compared with 0 of 29 sea anemones (Figs. 1b, 2). Among fungi, the U6-type gene occurred in 29 of 30 species of the early-diverging family Mortierellaceae. In social amoebae, U4- and U6-type genes were found in all ten genera searched, although not in two *Dictyostelium* clades, including that of *D. discoideum* (Figs. 1b, 2). Many eukaryotes have lost the minor spliceosome [3][7][8], and the lineages with the extra snRNAs include species both with and without a detectable one. In a third search, of 238 animal genomes (one per genus), 80 of the 81 with extra snRNA genes also encoded the minor snRNAs U6atac and U12. Outside animals, however, the extra snRNAs have persisted through seven inferred losses of the minor spliceosome in amoebae and one in the protist *Chromosphaera perkinsii*. Whether or not minor splicing remains, genomes with the extra snRNAs carry introns of a third class, which begin with ATACCA, GTACCA, or a close variant and number only 1–16 per genome. With few exceptions, these introns and the extra snRNAs have been kept or lost together (Fig. 2).

![A grid of five lineages shows extra snRNA genes in 48 of 48 stony coral genomes, 29 of 30 Mortierellaceae species and 10 of 10 social amoeba genera, together with 1 to 16 third-class introns per genome, whereas the genes were not found in 29 sea anemones or two Dictyostelium clades, and genomes without them largely lack the introns.](figures/ev-range-chart.svg)

**Fig. 2.** Extra small nuclear RNA (snRNA) genes largely co-occur with third-class introns, which begin with ATACCA, GTACCA or a close variant. The upper row counts animal genomes with extra U2-, U4-, or U6-type genes; fungal species with the U6-type gene; and social amoeba genera with U4- and U6-type genes. These genes were not found in sea anemones or two clades of the social amoeba *Dictyostelium*. The lower row shows that third-class introns number 1–16 per genome with extra snRNAs and are largely absent otherwise, although two similar introns occur in amoebae without these RNAs.

**Limitations.** The extra snRNAs could simply be old duplicates of minor snRNAs, which some resemble. Their link to third-class introns rests on few independent cases, and two similar introns occur in amoebae without extra snRNAs.

- **Data:** GenBank/RefSeq genome assemblies; Proteomes (D5); Rfam snRNA models (D6)
- **Inputs:** GenBank and RefSeq assemblies of animals in three overlapping sets (299, 516, and 238 assemblies), and 192 assemblies of amoebae, early-diverging fungi, and unicellular relatives of animals, including *Chromosphaera* (GCA_002811675.1). Additional tests used 70 assemblies, among them 27 from amoebae and 10 from sea anemones. Proteins were sought in six amoeba and eight animal proteomes (including GCF_000004695.1, GCF_000190715.1, and GCF_964030605.1). Rfam (15.1 and September 2026) supplied models of nine spliceosomal snRNAs.
- **Method:** The sets of 299 and 238 animal assemblies were searched with custom position-profile programs seeded partly on animal genes, and reversed genomes served as controls for the set of 299. In the set of 299, two single-gene hits outside corals, their relatives, and *Trichoplax* were discounted: one on a 500-nucleotide octocoral-like contig in a sponge assembly and one a point above the cutoff in a hydrozoan. The set of 516 was searched with a motif prefilter and HMMER profiles of the U2- and U6-type RNAs, without a U4-type profile or a reversed control. Other assemblies were searched with Infernal covariance models and HMMER profiles built either without the tested genus or without any amoeba or fungus, and reversed genomes served as controls. Known snRNAs were called at Rfam gathering thresholds. One assembly filed as a sea anemone (GCA_044327215.1), the only such assembly with extra snRNA genes, was excluded because its U12 genes match those of a corallimorph and not those of the other 29 sea anemone assemblies. The additional tests were specified in advance, with some thresholds based on known results.
- **Outputs:** Presence, bit score, and E-value of each snRNA gene and protein in each assembly, and inferred losses in each lineage.

### E2. RNA-seq reads show that third-class introns use a distinctive branch site and are spliced even in a protist without a detectable minor spliceosome.

Splicing of third-class introns was detected in RNA-seq data from stony corals, Mortierellaceae fungi, and six social amoebae. Like minor introns, these introns can have AT-AC rather than the usual GT-AG ends, but they carry a different branch sequence. In Mortierellaceae, this sequence occurred in 93 of 98 third-class introns, compared with 0 of 113 minor AT-AC introns. Reads from lariats, the looped introns that splicing releases, placed the branch point at an adenine within this sequence. In these fungi, 18 distinct lariat fragments mapped to this adenine, 11 to the sequence that U12 recognizes in minor introns, and 2 elsewhere. Far more read pairs mapped to this adenine than to control positions, both in stony corals (64 compared with 2) and in the protist *Chromosphaera* (14 compared with 0, from about ten distinct molecules; Fig. 3a). This protist has the extra snRNAs but no detectable minor snRNAs, so any intron that depends on the minor spliceosome should go unspliced. Accordingly, a test that recovered the three minor introns of two control amoebae did not detect splicing at any of 53,550 possible minor-type junctions in *Chromosphaera* (Fig. 3b). Yet the protist did splice a third-class AT-AC intron in the ribosomal protein gene *RPL27* (61,370 spliced reads; Fig. 3b). At least in this species, third-class introns therefore appear not to need the minor spliceosome.

![Two column charts show that lariat read pairs favor the third-class branch adenine over control positions in stony corals (64 against 2) and Chromosphaera (14 against 0), and that Chromosphaera, a protist without a detectable minor spliceosome, has 61,370 spliced reads at a third-class intron in RPL27 and none detected at 53,550 possible minor-type junctions.](figures/ev-lariats-chart.svg)

**Fig. 3.** Third-class introns use a distinctive branch site and, in *Chromosphaera*, appear not to need the minor spliceosome. (a) More RNA-seq read pairs from lariats map to the third-class branch adenine than to control positions in stony corals (64 compared with 2) and *Chromosphaera* (14 compared with 0). Control positions are three other adenines per intron in corals and 113 other possible branch positions in *Chromosphaera*. (b) *Chromosphaera* lacks detectable minor snRNAs yet splices a third-class intron in *RPL27* (61,370 reads). No spliced reads were detected at 53,550 possible minor-type junctions, which join sequences resembling minor splice sites.

**Limitations.** Splice junctions and lariats do not reveal which spliceosome removes an intron. The major spliceosome could remove third-class introns in *Chromosphaera*, as it does for all intron classes in a tunicate that lost minor splicing [9].

- **Data:** NCBI SRA RNA-seq; Genomic DNA reads
- **Inputs:** RNA-seq runs from eight species, including *Chromosphaera perkinsii* (PRJNA360056 and PRJNA1091032, with lariats in SRR5192512). For *Chromosphaera*, 27 Gb of reads were searched for splice junctions and 195 Gb for lariats, along with 19 Gb of DNA reads. Lariats were also sought in 885 stony coral libraries and in 111 runs from early-diverging fungi and *Collodictyon*, of which 14 runs from three Mortierellaceae genera yielded third-class lariats (PRJNA265915, PRJNA411401, PRJNA818722).
- **Method:** Introns were located by spliced protein alignment with a custom program. Possible minor-type junctions were built by joining every [AG]TATC start within a gene to every end 8–140 nucleotides downstream of a U12 branch sequence, and were counted in raw reads. About 480 ordinary introns per species and the minor introns of *Heterostelium album* and *Polysphondylium violaceum* served as controls. Lariats were sought as junctions between an intron’s first nucleotide and every possible branch position (113 control positions in *Chromosphaera*) or, in the 885 coral libraries, the third-class adenine, the U12-type adenine, and three control adenines per intron. Most cutoffs were specified in advance, but the form of the junction count was not, and the Mortierellaceae lariat search was exploratory.
- **Outputs:** Spliced and unspliced reads for each intron, reads for each possible minor-type junction, and lariat read pairs or distinct fragments at each branch position.

### E3. In RNA-seq libraries from corals, which have both known spliceosomes, the splicing of third-class introns varies in part independently of major and minor splicing.

Intron retention, the fraction of transcripts left unspliced, was compared across 3,891 coral RNA-seq libraries, because introns that share a spliceosome tend to be retained together. The two known classes, major and minor [10], showed this tendency, with a correlation of 0.95–0.96 within each class but 0.76 between them (Fig. 4). If third-class introns were removed by a known spliceosome, they should track the corresponding class as closely as its own introns track one another. Instead, the correlation was only 0.77 with minor introns and 0.64 with major introns. By this measure, the third class is about as distinct from the two known classes as they are from each other. The small number of third-class introns does not explain their separation from the minor class, because equally small subsets of minor introns always had correlations of at least 0.87 with the rest of that class. Third-class introns were also sometimes retained preferentially: in 11 datasets from six genera, libraries selected for a rise in third-class retention did not show a comparable rise for major or minor introns. This partial independence is consistent with an unidentified splicing component that only third-class introns require.

![Below a coral and two transcripts, one unspliced and one spliced, five bars show that retention of third-class introns correlates at 0.77 with minor and 0.64 with major introns across 3,891 coral RNA-seq libraries, against 0.76 between those two classes, which use different spliceosomes, and 0.95–0.96 within each.](figures/ev-uncut-chart.svg)

**Fig. 4.** In corals, splicing of third-class introns, which have distinctive splice and branch sites, varies partly independently of major and minor splicing. Bars show correlations of intron retention (the unspliced fraction of transcripts) across 3,891 RNA-seq libraries. Correlations are 0.95–0.96 within the major and minor classes (top) and 0.76 between them (middle). Third-class introns correlate at 0.77 with minor and 0.64 with major introns (bottom), below the expectation for a shared spliceosome (dashed outlines). The control is the lowest correlation (0.87) among 300 minor-intron subsets as small as the third class, each compared with the remaining minor introns.

**Limitations.** A specialized form of the minor spliceosome could still remove third-class introns. Third-class splicing was impaired in all 11 datasets selected for impaired minor splicing, although it was expected to remain normal in at least one-third.

- **Data:** NCBI SRA RNA-seq; Coral intron sequences
- **Inputs:** 3,891 RNA-seq libraries from 117 NCBI SRA projects, grouped into 129 datasets of one species in one study. Intron panels were built for 20 genera (16 stony corals, three octocorals, and the corallimorph *Ricordea*), each with 3–16 third-class introns, up to 330 minor introns, and up to 250 major introns.
- **Method:** The unspliced fraction of each intron was calculated in each library and correlated across libraries, within and between intron classes. As a control, 300 subsets of minor introns were matched to third-class introns for number, retention, and read depth. Libraries were selected for high retention of either minor introns or half of the third-class introns, and retention of the other classes was measured in them. Retention of third-class introns was also compared with their predicted pairing to U1. The expectations were specified in advance, whereas the 300 matched subsets were exploratory.
- **Outputs:** Unspliced fraction for each intron and library, correlations between intron classes overall and by genus, and fold changes in retention in the selected libraries.

### E4. Sequence comparisons show that the U6-type RNA has coevolved with third-class introns and conserves most of the U6 active site, suggesting roles in binding and catalysis.

To test whether the extra snRNAs bind third-class introns, sequences from 114 taxa were searched for compensatory changes, in which RNA and intron both change but remain paired. On branches outside animals and on the two branches leading to animals and to corals and their relatives (other animal branches were left out), the U6-type RNA and the 5′ splice site underwent an estimated 10.6 such changes, compared with 1.5–3.0 in shuffled controls (7.7 compared with 0.8–2.5 in another count without nine taxa whose U6-type gene had been missed by a search with pairing masked; Figs. 1c, 5a). The U2-type RNA and the branch site likewise showed an excess, with a mean of 7.3 changes (an upper bound) compared with 0.9–1.4 (*P* = 0.0001 for both sites; Fig. 5a). Moreover, third-class AT-AC introns lack a signal that the major spliceosome recognizes: a G at position 5, which pairs with U1 and U6. In genomes with only the major spliceosome, 66 of 67 AT-AC introns with unambiguous boundaries had this G, as do the major AT-AC introns of sodium channel genes [11]. By contrast, all 76 AT-AC orthologs of the third-class *RPL27* intron had C at this position. Together, these results suggest that the extra snRNAs bind third-class introns. The U6-type RNA may also catalyze their removal, because 83 distinct U6-type genes conserve six of the eight nucleotides that form the U6 active site (Fig. 5b).

![Under a drawing of the U6-type and U2-type RNAs on a third-class intron, columns show 10.6 compensatory changes at the 5′ splice site against 1.5–3.0 in shuffled controls and at most 7.3 at the branch site against 0.9–1.4, and a second chart shows that 83 U6-type genes conserve six of the eight U6 active-site nucleotides.](figures/ev-pairing-chart.svg)

**Fig. 5.** Sequence comparisons suggest that the U6-type RNA binds third-class introns and may catalyze their removal. (a) Compensatory changes (dots) alter both RNA and intron but preserve their proposed pairing (dashed). On tree branches mostly outside animals, the U6-type RNA and 5′ splice site underwent an estimated 10.6 such changes, compared with 1.5–3.0 in shuffled controls, which redistribute changes among branches or nucleotide positions. The U2-type RNA and branch site underwent a mean of 7.3 (an upper bound), compared with 0.9–1.4. (b) Six of the eight U6 active-site nucleotides are conserved in 83 distinct U6-type genes.

**Limitations.** Catalysis remains unproven, so the extra snRNAs could merely bind introns that the major spliceosome removes. Predictions from RNA–intron pairing held in 7 of 12 cases in further species, below the expected 80%.

- **Data:** Intron and snRNA sequences; NCBI SRA DNA and RNA-seq; Genome assemblies
- **Inputs:** Third-class introns (from *RPL27* or other genes) and snRNAs of 114 taxa, comprising 61 animal genera and 53 fungi and protists, with reads from *Dictyostelium purpureum* (PRJNA957063) and *D. giganteum* (PRJNA1436167). Assemblies of 111 genera supplied 87 U6-type sequences (83 distinct), and 38 genomes with only the major spliceosome were searched for AT-AC introns. The snRNA trees used 44 concatenated sequences (14 major, 17 minor and 13 extra, none of the extra from fungi) over 99 alignment columns.
- **Method:** Ancestral nucleotides of introns and snRNAs were reconstructed separately by parsimony (400 solutions), and compensatory changes were compared with 10,000 shuffles among tree branches or among positions. Of the 83 U6-type genes, 75 were recovered with HMMER profiles (cutoff 17.8 bits) that excluded the tested genus and masked the intron-pairing and active-site nucleotides. The snRNA trees were built with IQ-TREE (partitioned GTR+F+G4) and assessed with 304 single-search bootstraps. Most cutoffs and predictions were specified in advance, when many of the sequences were already known, whereas the rule for ambiguous intron boundaries and the bootstraps were exploratory.
- **Outputs:** Compensatory changes in each reconstruction, substitutions at each U6-type position, the fifth nucleotide of each AT-AC intron, and support for each tree topology.

## Validation

_None._

## Follow-ups

*If corals, some fungi, and social amoebae use a third spliceosome to remove rare introns…*

### Q1. Do cells use the third spliceosome to control ribosome production through *RPL27*?

Keeping a whole spliceosome for a few introns would make sense if it controlled something vital. A conserved third-class intron interrupts the ribosomal protein gene *RPL27*, and in budding yeast, inhibited splicing helps lower another ribosomal protein’s mRNA [12] during certain stresses. The minor spliceosome, relatively inefficient in human cells [13], suggests a mechanism: its unstable version of U6 limits expression [14] of many genes. A similarly limiting U6-type RNA could reveal a dedicated brake on growth in amoebae or corals.

### Q2. Does the third spliceosome find its 5′ splice sites without any U1-like RNA?

A third spliceosome offers a natural test of which steps in splicing are indispensable. U1 snRNA normally finds the 5′ splice site before U6 takes over, yet the extra snRNAs include no known U1 counterpart. Perhaps none is needed: the intron-poor alga *Cyanidioschyzon merolae* appears to lack U1 [15], and in cell extracts, excess human splicing factors can sometimes bypass U1 [16]. Direct recognition by the U6-type RNA could show how one spliceosome serving few introns manages without this handover.

## Data sources

### D1. Coral genome assemblies

Coral and sea anemone genomes searched for the extra snRNAs and third-class introns

- [GCF_964030605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/)
- [GCF_002571385.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385.2/)
- [GCF_003704095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095.1/)
- [GCF_932526225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_932526225.1/)
- [GCF_001417965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001417965.1/)
- [GCA_025960835.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025960835.2/)

### D2. Amoeba and protist genomes

Genomes of social amoebae, early fungi, other protists, and the placozoan *Trichoplax* searched for the extra snRNAs

- [GCF_000150275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/)
- [GCF_000190715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000190715.1/)
- [GCA_000004825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000004825.1/)
- [GCA_900092265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900092265.1/)
- [GCA_002104905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002104905.1/)
- [GCA_000240685.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000240685.2/)
- [GCA_943704495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943704495.1/)
- [GCA_004431415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004431415.1/)

### D3. Minor spliceosome loss data

*Chromosphaera* genome and lariat RNA run, social amoebae, *Ichthyophonus*, and Mortierellaceae RNA projects

- [GCA_002811675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002811675.1/)
- [SRR5192512](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5192512)
- [PRJNA360056](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA360056)
- [PRJNA1091032](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1091032)
- [GCA_054501735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054501735.1/)
- [GCA_001606155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001606155.1/)
- [GCA_015252675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015252675.1/)
- [GCA_003667305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003667305.1/)
- [GCA_900092255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900092255.1/)
- [GCA_002751075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002751075.1/)
- [PRJNA265915](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA265915)
- [PRJNA411401](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411401)
- [PRJNA818722](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA818722)

### D4. Paired-change data

Wild *Dictyostelium purpureum* isolates, *D. giganteum*, ichthyosporeans, early fungi, and major-only genomes

- [PRJNA957063](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA957063)
- [PRJNA1436167](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1436167)
- [GCA_002812295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002812295.1/)
- [ERR9286916](https://www.ebi.ac.uk/ena/browser/view/ERR9286916)
- [SRR1029663](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1029663)
- [SRR1618479](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1618479)
- [SRR8485131](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8485131)
- [SRR7686227](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7686227)
- [SRR8437444](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8437444)
- [SRR8873662](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8873662)
- [GCA_016098135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098135.1/)
- [SRR6225687](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225687)
- [SRR6225700](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225700)
- [GCF_000004695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004695.1/)
- [GCA_000143185.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000143185.2/)
- [GCF_000147415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000147415.1/)
- [GCF_000002985.6](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002985.6/)

### D5. Proteomes

Six social amoeba proteomes, including *D. discoideum* as the control without the extra snRNAs, and eight animal proteomes

- [GCF_000004695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004695.1/)
- [GCA_000277445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000277445.1/)
- [GCA_000004825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000004825.1/)
- [GCF_000203815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000203815.1/)
- [GCF_000787575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000787575.1/)
- [GCF_000190715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000190715.1/)
- [GCF_002042975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002042975.1/)
- [GCF_002571385.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385.2/)
- [GCF_003704095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095.1/)
- [GCF_021976095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021976095.1/)
- [GCF_036669915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/)
- [GCF_036669925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669925.1/)
- [GCF_964030605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/)
- [GCF_000150275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/)

### D6. Rfam snRNA models

Covariance models of major and minor spliceosomal snRNAs

- [RF00003](https://rfam.org/family/RF00003)
- [RF00004](https://rfam.org/family/RF00004)
- [RF00015](https://rfam.org/family/RF00015)
- [RF00020](https://rfam.org/family/RF00020)
- [RF00026](https://rfam.org/family/RF00026)
- [RF00548](https://rfam.org/family/RF00548)
- [RF00007](https://rfam.org/family/RF00007)
- [RF00618](https://rfam.org/family/RF00618)
- [RF00619](https://rfam.org/family/RF00619)

## References

1. Turunen et al. 2012, Wiley Interdisciplinary Reviews: RNA. “The significant other: splicing by the minor spliceosome.” This review described two spliceosomes removing U2- and U12-type introns, with U12-dependent splicing repeatedly lost during evolution, e.g., in *Caenorhabditis elegans* and *Saccharomyces cerevisiae*. [Link](https://doi.org/10.1002/wrna.1141)
2. Pagano et al. 2019, bioRxiv. “An alternative spliceosome defined by distinct snRNAs in early zebrafish embryogenesis.” Profiling zebrafish egg and adult snRNA variants by PCR-sequencing found embryogenesis-specific and somatic-specific variants of each major snRNA, differing often in loops, not mRNA-binding sites. [Link](https://doi.org/10.1101/858944)
3. Dávila López et al. 2008, Nucleic Acids Research. “Computational screen for spliceosomal RNA genes aids in defining the phylogenetic distribution of major and minor spliceosomal components.” Screened 149 eukaryotic genomes for spliceosomal RNA genes, finding minor-spliceosome U11 and U6atac RNAs in several new lineages and supporting an early origin with repeated losses. [Link](https://doi.org/10.1093/nar/gkn142)
4. Larue et al. 2021, Current Biology. “Expansion and transformation of the minor spliceosomal system in the slime mold *Physarum polycephalum*.” A genomic search in *Physarum polycephalum* found a single candidate U12 snRNA whose branchpoint-binding sequence carried two transition mutations relative to the core motif. [Link](https://doi.org/10.1016/j.cub.2021.04.050)
5. Olthof et al. 2024, Nucleic Acids Research. “Taxonomy of introns and the evolution of minor introns.” A survey of 263 species described minor-like and hybrid introns and a putative divergent U4atac gene in the fungus *Basidiobolus*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11347168/)
6. Marz et al. 2008, Journal of Molecular Evolution. “Evolution of Spliceosomal snRNA Genes in Metazoan Animals.” A survey of the nine spliceosomal snRNA families across metazoan genomes found multiple copies in most genomes, with paralog groups that arose independently in several clades but did not persist over long evolutionary times. [Link](https://doi.org/10.1007/s00239-008-9149-6)
7. Vosseberg et al. 2023, Molecular Biology and Evolution. “Integrating Phylogenetics With Intron Positions Illuminates the Origin of the Complex Spliceosome.” Phylogenetic reconstruction traced 145 spliceosomal proteins, including 13 minor-spliceosome-specific ones, to the last eukaryotic common ancestor and inferred at least 23 independent losses of the minor spliceosome. [Link](https://doi.org/10.1093/molbev/msad011)
8. Bartschat & Samuelsson 2010, BMC Genomics. “U12 type introns were lost at multiple occasions during evolution.” Predicting introns from ESTs across eukaryotes, it found U12 introns present only where U12 snRNAs occurred, inferring at least nine losses of minor splicing, including *Dictyostelium*. [Link](https://doi.org/10.1186/1471-2164-11-106)
9. Soo et al. 2026, Nucleic Acids Research. “Deployment of non-canonical splicing in tunicate genomes is mediated by divergent U2AF function and changing m6A modification in U1 and U6 snRNA.” The tunicate *Fritillaria borealis*, whose lineage lost the minor spliceosome, needs the major one for all its intron classes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13326754/)
10. Moyer et al. 2020, Nucleic Acids Research. “Comprehensive database and evolutionary dynamics of U12-type introns.” The study classified introns into only U2-type or U12-type across 24 genomes of vertebrates, invertebrates, plants, and yeasts, including no corals or social amoebae. [Link](https://doi.org/10.1093/nar/gkaa464)
11. Lin et al. 2010, BMC Evolutionary Biology. “Evolutionary dynamics of U12-type spliceosomal introns.” Comparing orthologous U12-type introns across metazoan genomes, it noted that AT-AC introns spliced by the major spliceosome in sodium channel genes all carry G at position +5. [Link](https://doi.org/10.1186/1471-2148-10-47)
12. Gabunilas and Chanfreau 2016, PLoS Genetics. “Splicing-Mediated Autoregulation Modulates Rpl22p Expression in Saccharomyces cerevisiae.” In *Saccharomyces cerevisiae*, the ribosomal protein Rpl22p inhibited splicing of *RPL22B*, and splicing inhibition helped lower the mature transcript during specific stresses. [Link](https://doi.org/10.1371/journal.pgen.1005999)
13. Niemela et al. 2014, Nucleic Acids Research. “Global analysis of the nuclear processing of transcripts with unspliced U12-type introns by the exosome.” In human cells, minor introns were on average twofold more retained than surrounding major introns, indicating less efficient splicing and supporting a role in regulating mRNA levels. [Link](https://doi.org/10.1093/nar/gku391)
14. Younis et al. 2013, eLife. “Minor introns are embedded molecular switches regulated by highly unstable U6atac snRNA.” U6atac, the minor spliceosome’s catalytic snRNA, was highly unstable, and its stabilization by a stress-activated kinase enhanced expression of hundreds of genes with minor introns. [Link](https://doi.org/10.7554/elife.00780)
15. Stark et al. 2015, Proceedings of the National Academy of Sciences. “Dramatically reduced spliceosome in Cyanidioschyzon merolae.” No U1 snRNA candidate or predicted U1-associated proteins were found in *Cyanidioschyzon merolae*, a red alga reported to have only 26 intron-containing genes. [Link](https://doi.org/10.1073/pnas.1416879112)
16. Crispino and Sharp 1995, Genes & Development. “A U6 snRNA:pre-mRNA interaction can be rate-limiting for U1-independent splicing.” In U1-depleted extracts, abundant human (HeLa) SR proteins promoted splicing of specific substrates, and greater complementarity between U6 and the 5′ splice site region could facilitate this splicing. [Link](https://doi.org/10.1101/gad.9.18.2314)

## Related conjectures

- [175. Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing](../../03-splicing/175-u6-like-elements-inside-introns/conjecture.md)
- [101. The parasite *Toxoplasma gondii* may lower its minimum intron length for splicing in early oocysts](../../03-splicing/101-stage-specific-splicing-of-short-introns/conjecture.md)
- [1. Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons](../../03-splicing/001-exons-shorter-than-a-codon/conjecture.md)
- [100. Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes](../../03-splicing/100-introns-in-plant-dsrna-viruses/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/122

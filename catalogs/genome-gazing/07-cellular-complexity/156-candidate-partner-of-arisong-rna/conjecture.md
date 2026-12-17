---
id: 156
title: "The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Invertebrates", "Gene evolution", "Enzymes and metabolism", "Marine", "Freshwater", "Gene gain and loss", "Noncoding RNA", "Gene loss", "Evolutionary genomics", "RNA biology", "ubiquitin pathway", "small nuclear RNA", "gene co-loss", "Demosponges, glass sponges, and protists (ciliates, amoebae)", "Animals", "Evolution", "Genes and RNA", "Proteins", "Genomes", "DNA reads", "RNA reads", "Structures"]
related: [175, 273, 226, 35]
version: 2
released_at: "2026-12-17T16:20:33Z"
source: "https://conjectures.claude.com/genome-gazing/156"
---

# 156. The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog

## Teaser

Demosponges have repeatedly lost this protein and the noncoding RNA Arisong together, and sponge genomes rarely encode one without the other.

## Significance if true

Ubiquitin-conjugating (E2) enzymes tag proteins with ubiquitin, aided by ligases that select the targets. Such ligases are not known to include a dedicated family of small noncoding RNAs as a subunit. If the conjecture is correct, RNAs of the Arisong family in many sponges and protists would form a complex with a protein that contains both an E2 domain and a predicted ligase-like fold. An enzyme that tags proteins could thus be built partly from RNA.

## Summary

Some ubiquitin ligases bind RNA [1], and two of them receive substrates from the human noncoding RNA HOTAIR [2]. The fly ligase MSL2 works with the long noncoding roX RNAs [3]. Another noncoding RNA, Arisong, was discovered in ciliates and resembles small nuclear RNAs [4], but it has no known protein partner. A broad search for Arisong in sponge genome assemblies now links this RNA to a candidate partner, termed the E2-fusion protein. In this protein, a ubiquitin-conjugating (E2) domain is fused to a predicted ligase-like fold and an RNA recognition motif (Fig. 1a). The genes for the protein and the RNA are either both present or both absent in 104 of 107 assemblies, and this pairing usually holds in protists too. Moreover, demosponges have repeatedly lost the two genes together, and of 55,551 sponge proteins, only the E2-fusion protein was lost in all seven lineages scored as having lost Arisong (Fig. 1c). The protein and the RNA may therefore share a function as parts of one ribonucleoprotein.

![Unlike a usual E2 enzyme and ligase, which have no known RNA subunit, the E2-fusion protein may bind Arisong RNA in a ribonucleoprotein, drawn dashed, and bars show that the two genes rarely occur apart in sponges and protists and that only this protein was lost in all seven sponge lineages scored as losing Arisong.](figures/figure.svg)

**Fig. 1.** The E2-fusion protein, a relative of ubiquitin-conjugating (E2) enzymes, may form a ribonucleoprotein with the noncoding RNA Arisong. (a) Whereas usual E2 enzymes have no known RNA subunit and tag targets with ubiquitin (Ub) using a separate ligase, this protein joins an E2 domain to a predicted ligase-like fold, an RNA recognition motif, and leucine-rich repeats (not shown). The Arisong and E2-fusion genes are usually kept or lost together. Dashes mark proposed or predicted features. Target tagging and Arisong binding are experimentally untested, and co-folding did not predict a complex. (b) Of 107 sponge genome assemblies, 55 contain both the Arisong and E2-fusion genes, 49 contain neither, and 3 contain only one. The corresponding counts for 167 protist assemblies are 90, 70, and 7. (c) All seven sponge lineages scored as having lost Arisong also lost the E2-fusion protein. Among 55,551 sponge proteins ranked by losses shared with Arisong, the next best protein (control) was lost in four of these lineages. In a second ranking of 5,513 genes, the next best was lost in five.

## Outcome

_None._

## Evidence

### E1. Sponge genome assemblies show that the E2-fusion gene and Arisong rarely occur without each other and have repeatedly been lost together in demosponges.

Genome assemblies of 107 sponge species were searched for the genes that encode the E2-fusion protein and Arisong, an RNA predicted to span about 100 nucleotides. Both genes were present in 55 assemblies and both were absent from 49, leaving only three with one gene alone (Fig. 2a). This pairing usually held in protists too, where one survey found 90 assemblies with both genes, 70 with neither, and 7 with only one (Fig. 1b). When the sponges were placed on a species tree, the demosponge absences that were not overturned by reads corresponded to nine joint losses (Fig. 2a). To test whether so many losses could coincide by chance, 55,551 sponge proteins were ranked by how often they had been lost with Arisong. This ranking used a partly different set of 78 assemblies, in which seven lineages were scored as having lost the RNA. All seven lineages had also lost the E2-fusion protein (Fig. 2b), whereas no other protein had been lost in more than four of them (orthologs from seven proteomes were ranked separately). In an independent ranking that could also score genes with paralogs, the E2-fusion protein again stood alone at seven, and the next of 5,513 genes was lost in five (Fig. 2b). Related proteins with the E2 domain and fold, but without the leucine-rich repeats or RNA recognition motif, occur without Arisong in about 18 genera, including *Tetrahymena*. Because the E2-fusion and Arisong genes are not syntenic, their repeated joint loss in sponges suggests a shared function.

![Columns show that 55 of 107 sponge assemblies have both the E2-fusion and Arisong genes, 49 neither and three only one, with nine joint losses in demosponges after checking reads, and bars show that the E2-fusion protein was lost in all seven lineages scored as having lost Arisong, against four for the next of 55,551 proteins and five for the next of 5,513 genes.](figures/ev-genomes-chart.svg)

**Fig. 2.** In sponges, the genes for Arisong RNA and the E2-fusion protein, a relative of ubiquitin-conjugating enzymes, rarely occur apart. (a) Of 107 genome assemblies, 55 contain both genes, 49 contain neither, 2 contain only Arisong, and 1 contains only the E2-fusion gene (19 with a narrower Arisong search). The arrow marks nine joint losses inferred in demosponges after reads were checked. (b) In a partly different set of 78 assemblies, all seven lineages scored as having lost Arisong also lost the E2-fusion protein. The controls, the next best protein and gene in two independent rankings by losses shared with Arisong (31 genomes for the gene ranking), were lost in four and five lineages, respectively.

**Limitations.** Joint loss could reflect a shared pathway or lifestyle rather than binding. A narrower search for Arisong left 19 assemblies, instead of one, with the E2-fusion gene alone, so the co-occurrence may be overstated.

- **Data:** Sponge genome assembly (D3); Reference protein sequences (D1)
- **Inputs:** NCBI assemblies of 107 of the 126 sponge species chosen (GenBank to November 2026). For the ranking, 55,551 proteins pooled from seven sponge proteomes, and 78 assemblies, of which at least 13 were not among the 107. Protist assemblies from sets of 179 and 196, and 38 proteomes for the separate comparison. Reference proteins XP_001428959.1 (*Paramecium*), XP_019849909.1 (*Amphimedon*), and KAI6655121.1 (*Oopsacas*), and 1,255 Arisong gene regions from 133 species.
- **Method:** Arisong genes were identified with a covariance model, in one narrower and two broader searches. Scores were at least 58.2 bits for presence and at most 27.6 bits for absence (55.5 and 48.1 bits for the protein) in windows preselected by short sequence matches. In 77 whole assemblies, the same model reached 34.6 bits in *Sycon ciliatum* and 34.3 bits in *Agelas tubulata* among those scored as lacking Arisong. The cutoff was 35 bits, and reversed sequence scored at most 26.4 bits. The 55.5-bit protein match (*Spongilla lacustris*) lies near the C terminus, and that assembly lacks the ligase-like region. A custom program scored losses by six-frame searches, with each protein as a separate query, and ranked the proteins retained in at least 85% of demosponge assemblies with Arisong. For this ranking, Arisong status was assigned by taxon name, six demosponges were set aside, and five calcareous or homoscleromorph sponges were not scored.
- **Outputs:** Presence of each gene in each assembly, joint losses by lineage, and the number of losses that each protein shares with Arisong.

### E2. Raw genomic reads suggest that most of the joint absences tested in sponges are not artifacts of incomplete assembly.

Because an incomplete assembly can mimic gene loss, the E2-fusion gene and Arisong were also sought in raw genomic reads from 18 sponge species. Matching reads were scarce or absent in 10 of the 11 species whose assemblies had neither gene. Each of these 10 species yielded at most one E2-fusion read and at most 17 Arisong reads, compared with 110–1,432 reads of the single-copy control gene *RPB1*. A second search, of DNA and RNA sequencing runs, found neither gene in 33 of 35 further species whose assemblies lacked the pair. This count was reached after matches to one or both genes in ten of these species were set aside as weak hits or as traces of other organisms. The three exceptions, one in the first search and two in the second, proved to have both genes rather than just one. Reads also revealed the missing gene in all three discordant species, whose assemblies had only one of the two. Thus, once reads were taken into account, none of the 107 sponge species had one gene without the other (61 had both and 46 had neither, of which 43 could be tested in reads).

**Limitations.** Absence from the reads need not mean loss, because both genes could have diverged beyond detection. A separate read-depth test supported seven joint absences at its main cutoff but only one at a stricter cutoff.

- **Data:** Sponge raw genomic reads (D2)
- **Inputs:** Genomic reads of 18 sponge species, from 17 long-read runs and one short-read run (SRR28476278). These included the discordant species *Eunapius fragilis* (ERR14749922), *Haliclona vansoesti* (ERR15606417), and *H.* cf. *arcuarius* (ERR14835534), as well as *Thenea schmidti* (ERR15170344) and *Geodia barretti* (ERR15495292). Also searched were a deep *G. barretti* library (ERR10857169), contigs assembled from RNA and DNA runs of 35 further species, and contigs from one *Aphrocallistes vastus* run (ERR11436237).
- **Method:** A custom program counted reads matching k-mers from other genera, in up to 15 Gb per run. E2-fusion counts are those of the best-matching k-mer, with microsatellite k-mers excluded post hoc. The read-depth test used whole runs and shorter k-mers from the assembly hits, with human RPB1 and RPB2 as control queries. Its main, preset cutoff required a gene-to-control depth ratio of at least 0.2 for presence, or below 0.02 (at a control depth of at least 10) for absence. A looser and a stricter cutoff were exploratory.
- **Outputs:** Read counts for the E2-fusion gene, Arisong, and *RPB1* in each species, and a call for each run (both genes, one, neither, or unresolved).

### E3. Domain searches and structure models show that the E2-fusion protein combines an RNA recognition motif with an E2 domain and a predicted ligase-like fold.

To explore what the E2-fusion protein does, its domains were compared with known protein families and structures. The ubiquitin-conjugating (E2) domain retains the usual catalytic cysteine in ciliates and some amoebae, but in all seven sponge genera examined, the domain instead has a cysteine seven residues earlier. The region next to this domain did not match any Pfam family, yet its predicted structure resembled that of a ubiquitin ligase (Fig. 3). Models of this region from two sponges, an amoeba, and a ciliate all matched the ligase module of UBR4 better than any other Protein Data Bank entry searched. The similarity lay in the fold (TM-score 0.64–0.67 over 354 residues) rather than in the sequence, which was only 11–13% identical. This ligase-like fold is in turn joined to leucine-rich repeats and an RNA recognition motif (RRM). The U2 small nuclear ribonucleoprotein (snRNP) uses the same two elements to hold its RNA, although its repeats are of a different type. The architecture thus fits a protein that both recognizes RNA and modifies other proteins.

![The predicted middle region of an Amphimedon E2-fusion protein and the solved UBR4 ligase module are shown separately and superposed, revealing similar folds.](figures/ev-fold-structure.svg)

**Fig. 3.** The middle region of an *Amphimedon* E2-fusion protein resembles the ligase module of UBR4. The ESMFold2 model of XP_019849909.1 (residues 233–596, orange, mean pLDDT 81) is superposed on the solved module (PDB 8BTL chain A, gray), with unaligned parts pale. Over 306 aligned residues, the TM-score is 0.65 by the model’s 364 residues and 0.67 by the reference’s 354. The model shown scores highest of four (TM-scores 0.64–0.67).

**Limitations.** Predicted domains alone do not show that the protein binds RNA or transfers ubiquitin. Co-folding predicted no complex with Arisong, which scored no higher than control RNAs, although steric clashes make this weak evidence against binding.

- **Data:** UBR4 ligase module structure (D6); Pfam-A protein families
- **Inputs:** E2-fusion proteins from two sponges, *Acrasis*, and *Stylonychia*; the hemi-RING and UZI ligase module of UBR4 (PDB 8BTL); Pfam-A 39.0; and an alignment of 47 E2 regions (without *Paramecium*). For the 48 whole-protein co-folds, each protein’s cognate Arisong RNA, with antisense, shuffled, and U5 RNAs as controls.
- **Method:** Domains and repeats were classified with hmmscan. Structures were predicted with ESMFold2, searched against a subset of the Protein Data Bank with Foldseek, and compared in its TM-align mode. Co-folds were made in ESMFold2 and scored by ipTM, or by ipSAE for isolated domains. The tests of a guide role asked whether the variable 5′ arms of Arisong mimic protein-binding sites of housekeeping RNAs (380 arm families; preset), match orthologous mRNAs (19 assemblies), or are exchanged between the constant 3′ hairpin regions (28 genera).
- **Outputs:** Best structural match and TM-score for each model, repeat type and cysteine position for each protein, interface score and clashes for each co-fold, and matches for each arm family.

### E4. Small-RNA reads provisionally indicate that Arisong is cleaved in cells, yielding a fragment that appears in *Paramecium* Piwi pull-downs but has not been linked to RNA silencing.

Public small-RNA and tRNA sequencing libraries were searched to learn what form Arisong takes in cells. Reads from a sponge, an amoeba, and ciliates indicated that the RNA is cleaved in a conserved loop (UAUUCC) of its 3′ hairpin region (Fig. 4a). The resulting 3′ fragment was examined further in *Paramecium*, a ciliate that also encodes the E2-fusion protein. There, the fragment was enriched in pull-downs of Ptiwi13, one of the Piwi proteins that mediate RNA silencing (Fig. 4b), whereas three other Piwi proteins showed little or no preference for it. Ptiwi13 did not capture all RNAs alike, as control fragments from small nuclear RNAs (snRNAs) were enriched less and pooled tRNA fragments were not enriched. However, the enrichment of the Arisong fragment depended on the baseline. Relative to the input, which came from a line that overexpresses Ptiwi13, the enrichment was 26- to 31-fold among reads of 19–22 nucleotides (Fig. 4b). Relative to a wild-type culture, by contrast, the enrichment was only about 2- to 3-fold, varying with the read lengths counted. Overall, these data suggest that Arisong is processed in cells, but they do not connect it to the E2-fusion protein.

![An apparent cut in the UAUUCC loop of Arisong RNA, indicated by sponge, amoeba and ciliate reads, yields a 3′ fragment, and bars show that it reaches 2,811 to 3,314 reads per million in three Paramecium Ptiwi13 pull-downs, 26- to 31-fold over the input (108) but only about 3-fold over wild type (960).](figures/ev-pulldowns-chart.svg)

**Fig. 4.** Sequencing reads provisionally indicate that Arisong RNA is cleaved, yielding a 3′ fragment that appears in Piwi pull-downs but has not been linked to RNA silencing. (a) Sponge, amoeba and ciliate reads place the approximate cut site in a conserved hairpin loop. (b) Bars count fragment reads of 19–22 nucleotides in *Paramecium* small-RNA libraries. Three pull-downs of the Piwi protein Ptiwi13 contain 2,811, 3,314 and 3,285 reads per million, compared with 108 in the input (RNA from the Ptiwi13-overexpressing line before pull-down) and 960 in wild type (the larger of two libraries from cells without overexpression).

**Limitations.** The apparent cleavage could be an artifact, because decay during harvest would leave the same fragment. The fragment’s Ptiwi13 association might be nonspecific, as its enrichment only slightly exceeded one tRNA fragment’s in one analysis.

- **Data:** Paramecium Piwi pull-downs (D5); Acanthamoeba tRNA-seq libraries (D4)
- **Inputs:** *Paramecium* small-RNA libraries (PRJEB38766, PRJEB33364), including two wild-type libraries (the larger used as the baseline) and, for each of Ptiwi13 and Ptiwi14, three pull-downs [5] and one overexpression input. Pull-downs of Ptiwi08 and Ptiwi09, and knockdowns of the Dicer enzymes Dcr1 and Dcl4 (two serotypes, two replicates each). One library from the sponge *Amphimedon* and three tRNA-seq libraries from the amoeba *Acanthamoeba* (PRJNA1154650).
- **Method:** A custom program counted a read as the 3′ fragment if its first 15 nucleotides matched the hairpin region from TCCGG or TTCCGG onward. Levels were normalized per million scanned reads. The window of 19–22 nucleotides was chosen post hoc, and comparisons with U2, U5 and U6 snRNA fragments used all read lengths. The Dicer test was preset.
- **Outputs:** Levels of Arisong and control fragments in each library, and their enrichment over input and wild type.

## Validation

_None._

## Follow-ups

*If Arisong RNA forms a complex with the E2-fusion protein, a relative of ubiquitin-conjugating enzymes…*

### Q1. Do Arisong’s variable arms act as baits that select RNA-binding proteins for tagging with ubiquitin?

Ubiquitin ligases usually recognize targets through protein surfaces, but an RNA subunit could select proteins by the RNA they bind. Human HOTAIR RNA brings two proteins to their ubiquitin ligases [2], and a noncoding RNA of the bacterium *Deinococcus* alters an enzyme’s specificity [6] by tethering a protein cofactor. If the E2-fusion protein binds Arisong’s constant 3′ hairpin, each variable 5′ arm could capture a different target. Arm-specific targets might show how one enzyme gains substrates as RNA genes duplicate and diverge.

### Q2. Do cells switch off the E2-fusion protein by cutting Arisong’s conserved loop?

Ribonucleases could directly control protein fate if ubiquitin tagging depends on an RNA. Bound RNA appears to stimulate the human ubiquitin ligase TRIM25 [7], and Arisong might likewise activate the E2-fusion protein. That protein has an RNA recognition motif and leucine-rich repeats, and a similar combination binds a hairpin loop in the human spliceosome [8], so cutting Arisong’s loop could prevent binding. Because a sponge, an amoeba, and ciliates show provisional signs of this cut, an answer might reveal an ancient eukaryotic switch.

## Data sources

### D1. Reference protein sequences

E2-fusion protein of *Paramecium*, *Amphimedon*, and *Oopsacas*

- [XP_001428959.1](https://www.ncbi.nlm.nih.gov/protein/XP_001428959.1)
- [A0BSP4](https://www.uniprot.org/uniprotkb/A0BSP4)
- [XP_019849909.1](https://www.ncbi.nlm.nih.gov/protein/XP_019849909.1)
- [KAI6655121.1](https://www.ncbi.nlm.nih.gov/protein/KAI6655121.1)

### D2. Sponge raw genomic reads

Whole-genome read runs of 18 sponge species used for presence and absence checks

- [ERR14749974](https://www.ebi.ac.uk/ena/browser/view/ERR14749974)
- [ERR16680695](https://www.ebi.ac.uk/ena/browser/view/ERR16680695)
- [ERR15606417](https://www.ebi.ac.uk/ena/browser/view/ERR15606417)
- [SRR37881881](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37881881)
- [ERR15170344](https://www.ebi.ac.uk/ena/browser/view/ERR15170344)
- [ERR13510315](https://www.ebi.ac.uk/ena/browser/view/ERR13510315)
- [ERR15495292](https://www.ebi.ac.uk/ena/browser/view/ERR15495292)
- [ERR12015695](https://www.ebi.ac.uk/ena/browser/view/ERR12015695)
- [ERR14835534](https://www.ebi.ac.uk/ena/browser/view/ERR14835534)
- [ERR15677628](https://www.ebi.ac.uk/ena/browser/view/ERR15677628)
- [ERR12666651](https://www.ebi.ac.uk/ena/browser/view/ERR12666651)
- [SRR28476278](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28476278)
- [ERR15170360](https://www.ebi.ac.uk/ena/browser/view/ERR15170360)
- [ERR14708143](https://www.ebi.ac.uk/ena/browser/view/ERR14708143)
- [ERR14749922](https://www.ebi.ac.uk/ena/browser/view/ERR14749922)
- [ERR14842676](https://www.ebi.ac.uk/ena/browser/view/ERR14842676)
- [ERR13605529](https://www.ebi.ac.uk/ena/browser/view/ERR13605529)
- [ERR13382532](https://www.ebi.ac.uk/ena/browser/view/ERR13382532)

### D3. Sponge genome assembly

Assembly filed as *Pleroma turbinatum*, placed among glass sponges by sequence

- [GCA_965278805.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965278805.2/)

### D4. Acanthamoeba tRNA-seq libraries

Three *Acanthamoeba* tRNA-seq libraries used to count where Arisong reads start

- [PRJNA1154650](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1154650)

### D5. Paramecium Piwi pull-downs

*Paramecium* Ptiwi13 and Ptiwi14 pull-downs, inputs, wild type, and Dicer knockdowns

- [PRJEB38766](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38766)
- [PRJEB33364](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB33364)

### D6. UBR4 ligase module structure

Human UBR4 hemi-RING and UZI module, best Protein Data Bank match of the predicted fold

- [8BTL](https://www.rcsb.org/structure/8BTL)

## References

1. Hildebrandt et al. 2017, Scientific Reports. “Interaction profiling of RNA-binding ubiquitin ligases reveals a link between posttranscriptional regulation and the ubiquitin system.” Mapped stable interactors of six human RNA-binding ubiquitin ligases, noting at least 26 putative RING-type ligases grouped by RNA-binding domain, revealing links between RNA processing and ubiquitin machinery. [Link](https://doi.org/10.1038/s41598-017-16695-6)
2. Yoon et al. 2013, Nature Communications. “Scaffold function of long non-coding RNA HOTAIR in protein ubiquitination.” In human cells, HOTAIR bound E3 ligases Dzip3 and Mex3b and their substrates Ataxin-1 and Snurportin-1, promoting their ubiquitination and degradation. [Link](https://doi.org/10.1038/ncomms3939)
3. Valsecchi et al. 2021, Nature. “RNA nucleation by MSL2 induces selective X chromosome compartmentalization.” [Link](https://doi.org/10.1038/s41586-020-2935-z)
4. Jung et al. 2011, Nucleic Acids Research. “Exploiting *Oxytricha trifallax* nanochromosomes to screen for non-coding RNA genes.” Screening *Oxytricha trifallax* nanochromosomes lacking protein-coding genes found few novel ncRNA genes but identified a new small RNA family, Arisong RNAs, resembling snRNAs. [Link](https://doi.org/10.1093/nar/gkr501)
5. Drews et al. 2021, RNA Biology. “Two Piwis with Ago-like functions silence somatic genes at the chromatin level.” Produced the *Paramecium* Ptiwi13 and Ptiwi14 pull-downs and reported that Ptiwi13 also enriches rRNA and snRNA fragments. [Link](https://doi.org/10.1080/15476286.2021.1991114)
6. Chen et al. 2013, Cell. “An RNA Degradation Machine Sculpted by Ro Autoantigen and Noncoding RNA.” In *Deinococcus radiodurans*, a noncoding Y RNA tethered the RNA-binding protein Rsr to a ribonuclease, adapting the enzyme to degrade structured RNAs. [Link](https://doi.org/10.1016/j.cell.2013.02.037)
7. Sanchez et al. 2018, Journal of Molecular Biology. “TRIM25 Binds RNA to Modulate Cellular Anti-viral Defense.” RNA binding modulated the ubiquitination activity of human TRIM25 in vitro, and the results, taken with other studies, indicated enhancement through allosteric effects or clustering. [Link](https://doi.org/10.1016/j.jmb.2018.10.003)
8. Price et al. 1998, Nature. “Crystal structure of the spliceosomal U2B″–U2A′ protein complex bound to a fragment of U2 small nuclear RNA.” The human spliceosomal protein U2B″ bound a hairpin loop of U2 RNA only together with U2A′, whose leucine-rich repeats contacted the RNA-binding domain of U2B″. [Link](https://doi.org/10.1038/29234)

## Related conjectures

- [175. Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing](../../03-splicing/175-u6-like-elements-inside-introns/conjecture.md)
- [273. Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals](../../08-animals-and-humans/273-hair-cell-gene-loss-in-mammals/conjecture.md)
- [226. Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing](../../03-splicing/226-shared-exons-in-a-sponge/conjecture.md)
- [35. The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway](../../08-animals-and-humans/035-histidine-synthesis-genes-in-animals/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/156

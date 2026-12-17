---
id: 161
title: "X11, an uncultured lineage from coastal mud, may branch between Asgard archaea and eukaryotes"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Archaea", "Protists and algae", "Organelles and symbiosis", "Marine", "Eukaryote origins", "Ribosomes", "Phylogenetics", "Cell evolution", "Origin of eukaryotes", "Asgard archaea", "Environmental RNA", "X11, an uncultured lineage of warm coastal mud", "Microbes", "Evolution", "Genes and RNA", "RNA reads", "Genomes", "Protein databases"]
related: [143, 70, 216, 69]
version: 2
released_at: "2026-12-17T16:20:34Z"
source: "https://conjectures.claude.com/genome-gazing/161"
---

# 161. X11, an uncultured lineage from coastal mud, may branch between Asgard archaea and eukaryotes

## Teaser

The ribosomal RNAs of X11 are archaeal in structure, yet in most analyses their sequences narrowly place the lineage as sister to all eukaryotes.

## Significance if true

Asgard archaea are the closest known relatives of eukaryotes, yet they lack the nucleus and mitochondria that the last eukaryotic common ancestor already had. The steps between these two kinds of cell must be inferred, because no living lineage is known to have branched off along the way. If the conjecture is correct, X11, an uncultured lineage from coastal mud, would be such an offshoot. Studying it could reveal which features of complex cells came first.

## Summary

In phylogenomic trees, the branch leading to eukaryotes (the eukaryote stem) joins the Asgard archaea [1][2] within or beside the group Heimdallarchaeia [3][4]. Such trees rely on genomes, but environmental ribosomal RNA (rRNA) has revealed further deep lineages, including putative Asgard relatives [5] and novel eukaryotes, two of which (NL5 and NL11) branched outside all eukaryotic sequences in their survey’s reference tree [6]. Trees of concatenated 16S and 23S rRNAs from coastal-mud metatranscriptomes now place X11 on the eukaryote stem (Fig. 1a). Even models that allow for site-specific base preferences and for convergence with eukaryotes mostly favor this position over the best one within archaea. The margin is narrow, at 11–22 log-likelihood units (−3 to 24 across trees and alignments in an independent reanalysis; Fig. 1b). The mud also contains mRNAs that covary in abundance with X11’s rRNA, and membrane proteins encoded by these mRNAs likewise favor the stem. X11 may thus have branched off after the eukaryotic line split from Asgard archaea but before the last eukaryotic common ancestor.

![A genome tree with no offshoot between Asgard archaea and eukaryotes stands beside an rRNA tree in which a dashed branch leaves the eukaryote stem for X11, an unseen cell known from its 16S and 23S rRNAs, above bars showing that X11’s rRNA favors the stem, only narrowly once convergence is modeled, and that co-occurring membrane proteins also favor it.](figures/figure.svg)

**Fig. 1.** X11, an uncultured lineage from coastal mud, may branch from the eukaryote stem, the branch leading to the last eukaryotic common ancestor. (a) Simplified trees distinguish X11’s observed ribosomal RNAs (rRNAs, solid) from its proposed cell and branch (dashed). The usual genome tree has no known stem offshoot. Asgard archaea have no nucleus. (b) Bars show the stem’s log-likelihood lead over the best archaeal position (0, no preference), with tips spanning ranges. Under the standard model, X11 rRNA scores 94–105 units, whereas known Asgard archaea (control) score at most 4.6 (21 in a second taxon set, where X11 scores 95). Once convergence with eukaryotes is modeled, the lead is narrow: X11 scores 11–22 in the main analysis and −3 to 24 in an independent reanalysis, both allowing site-specific base preferences, and 2–5 in a low-power test without these preferences. (c) Candidate proteins (16 fragments) are encoded by mRNAs of unidentified source that covary with X11 rRNA. With convergence modeled, the proteins score 54–68 units, whereas simulated archaea (control) score at most 6. The membrane subset (six fragments from four proteins, comprising three membrane proteins and one soluble subunit) scores 52–63, and the ribosomal subset (seven proteins) scores an inconclusive 6–7.

## Outcome

**Being tested** *by* Anthropic

## Evidence

### E1. Ribosomal RNA trees place X11 on the eukaryote stem, as sister to all eukaryotes, but only narrowly once convergent evolution is modeled.

The separately assembled 16S and 23S rRNAs of X11 are archaeal in structure, and the 23S appears to be circular, as in archaea but not eukaryotes [7]. Nevertheless, in trees that included 58 Asgard archaea, the concatenated rRNAs fell outside every Asgard clade and grouped with eukaryotes (100% bootstrap support; Fig. 2a). The standard general time-reversible (GTR) model favored the eukaryote stem over the best archaeal position by 94–105 log-likelihood units, whereas this lead was at most 4.6 units for known Asgard archaea tested in this taxon set (in one of the two alignments, before a contaminated sequence was removed) and up to 21 units for archaeal controls in the second set described below, where X11’s lead was 95 units (Figs. 1b, 2b). However, deep placements depend on model fit [1], and an archaeon could be drawn to the stem if its rRNA had converged on that of eukaryotes. Such convergence was therefore modeled explicitly in a second taxon set. Under GTR, X11’s lead then fell to 2–5 units, but this test lacked power, as even simulated stem lineages had only small leads. Under site-profile models, which let base preferences vary among sites, X11 retained a lead of 11–22 units (Fig. 2b). In the main analysis under these models, no simulated archaeon matched this lead, and 60 real archaea scored at most 1.3 units. Site-profile models thus still favor the stem, although narrowly.

![Beside a tree in which X11 joins either the eukaryote stem or the archaea, bars show that X11’s support for the eukaryote stem is 94–105 log-likelihood units under the standard model (Asgard archaea, at most 4.6, or 21 in a second taxon set) but, with convergence modeled, 2–5 under GTR and 11–22 under site-profile models (60 archaea, at most 1.3).](figures/ev-rrna-chart.svg)

**Fig. 2.** Ribosomal RNAs of lineage X11 favor the eukaryote stem, the branch leading to eukaryotes, but do so narrowly once convergence with eukaryotes is modeled. (a) The tree shows both candidate positions, with general time-reversible (GTR) bootstrap support. (b) Bars show the stem’s lead over the best archaeal position, with known archaea as controls. X11 scores 94–105 log-likelihood units under standard GTR. With convergence modeled in a second taxon set, it scores 11–22 under site-profile models, which allow site-specific base preferences, and 2–5 under GTR. The comparison with 60 real archaea is formally invalid because its positive control, weaker artificial convergence, went undetected.

**Limitations.** X11 could be a fast-evolving archaeon whose rRNA is misplaced, as other environmental rRNAs have been [8][9][10]. An independent reanalysis found inconsistent support for the eukaryote stem, and some simulated archaea matched X11’s score.

- **Data:** Hong Kong seagrass RNA (D1); GTDB release 232 (D3); Rfam 15 rRNA models (D5)
- **Inputs:** X11 16S and 23S contigs, assembled with a custom program from the public reads of SRA runs SRR35786808 and SRR35786807. Alignments of 127 and 128 sequences, with 58 Asgard archaea (four Hodarchaeales) from GTDB release 232 and eukaryotes from PDB and PR2 v5. A second set of 126 taxa (43 Asgard archaea) for the convergence models. As controls, 60 real archaea chosen for their long branches (24 Asgard and 36 DPANN; 59 distinct rRNAs). Rfam 15 covariance models RF01959, RF02540, RF01960, and RF02543.
- **Method:** Sequences were aligned to archaeal and eukaryotic covariance models with Infernal, and trees were built in IQ-TREE (GTR+F+R5, 1,000 ultrafast bootstraps). Custom programs scored placements, with a 12-profile mixture in place of CAT-GTR, and fitted convergence models in which X11 and the stem can share shifts in rate and base preference. Control archaea were placed without their relatives, and the DPANN controls were fitted under one convergence model. Strong artificial convergence was created by substituting eukaryotic bases into Asgard rRNAs (125–187 of 3,187 columns), and half that strength served as the positive control. Criteria for the placement, simulation and segment tests were specified in advance, and the richest convergence models were exploratory.
- **Outputs:** Branch support and log-likelihood leads for X11, controls, and simulations under each model and alignment. Leads for individual rRNA segments and read coverage at assembly junctions.

### E2. Metatranscriptome read counts reveal mRNAs that covary with X11’s rRNA at three coastal sites, providing candidates for the lineage’s protein-coding genes.

Because the genome of X11 has not been sequenced, its genes were sought among mRNAs from coastal mud. An mRNA from X11 should appear only in sequencing runs that contain X11’s rRNA, and the two should rise and fall together. Indeed, candidate mRNAs for ribosomal proteins, the elongation factor EF-1α, and the translocon subunit Sec61 accompanied the rRNA in Texas, Hong Kong, and nearby Shenzhen. These mRNAs were not found in the 28 runs with little or no X11 rRNA (0–52 molecules), where sequencing depth alone would have predicted about 15 ribosomal-protein read pairs (Fig. 3a). At each site, pooled housekeeping mRNAs also rose and fell with the rRNA (Spearman’s ρ = 0.71–0.85; Fig. 3b). Although some runs had been used to select the mRNAs, the correlation persisted in 34 held-out Texas runs (ρ = 0.75, compared with −0.04 and 0.44 for two sets of control mRNAs). The covarying mRNAs, which also include those for EF-2, ESCRT proteins, and tubulins, are of both archaeal and eukaryotic type. Overall, the counts modestly favor X11 itself as the source of these mRNAs, rather than a neighboring organism that covaries by chance (likelihood ratio 2–10).

![Under a drawing of X11 and the ribosomal-protein, EF-1α and Sec61 mRNAs that it may encode, bars show that candidate ribosomal-protein mRNAs give 59 read pairs in mud sequencing runs with X11 rRNA and none in runs with little or none of it, where about 15 were expected, and a second chart shows that candidates correlate with X11 rRNA in Texas (0.71), Shenzhen (0.77), Hong Kong (0.85, control 0.76) and 34 held-out Texas runs (0.75, controls 0.44 and −0.04).](figures/ev-counts-chart.svg)

**Fig. 3.** Candidate mRNAs of unidentified source covary with rRNA of the uncultured lineage X11, which may encode them. (a) Candidate ribosomal-protein mRNAs yield 59 read pairs in sequencing runs with X11 rRNA but none in runs with little or none of it, where sequencing depth predicts about 15. (b) Pooled candidate housekeeping mRNAs correlate with X11 rRNA in Texas (ρ = 0.71), Shenzhen (0.77), and Hong Kong (0.85 vs. 0.76 for noncandidate control mRNAs). In held-out Texas runs, which were not used to select candidates, the correlation is 0.75, vs. 0.44 and −0.04 for two sets of control mRNAs.

**Limitations.** Covariation does not establish X11 as the mRNAs’ source, because a tightly associated organism or virus would produce the same pattern. The covariation was not reproduced in DNA reads, another season, or sparse data from another site.

- **Data:** Hong Kong seagrass RNA (D1); Shenzhen mangrove RNA (D2); GTDB release 232 (D3)
- **Inputs:** RNA reads from 83 sequencing runs: 23 from sediment in and beside a Hong Kong seagrass meadow (SRR35786795 to SRR35786817), 45 from Texas marsh, 12 from Shenzhen (nine field runs, PRJNA1176214; three microcosms, PRJNA1281289), and three others. Sets of 41 control and 549 matched control mRNAs.
- **Method:** Candidate mRNAs were selected partly by codon usage. A custom program counted read pairs at least 88% identical to each mRNA (59 ribosomal-protein, 69 EF-1α, and 38 Sec61 pairs) and ranked runs by their number of distinct X11 rRNA molecules. Counts were normalized to sequencing depth before Spearman correlations were calculated for each site. Links to the rRNA were sought in 6,464 unique mRNA read pairs. Criteria for the Texas correlation (ρ of at least 0.8), the tubulin test in 14 further Texas runs, and the recurrence of control mRNAs were specified in advance, and most other counts were exploratory.
- **Outputs:** Read pairs per mRNA set in X11-rich, X11-poor, and X11-free or nearly free runs, and correlations per site.

### E3. Protein trees also favor the eukaryote stem for membrane proteins encoded by the covarying mRNAs, but are inconclusive for ribosomal proteins once convergence is modeled.

To trace the origin of the mRNAs that covary with X11’s rRNA, 16 fragments of the encoded proteins were concatenated and placed on a tree of archaea and eukaryotes. Even under the most stringent models of convergent evolution, the fragments favored the eukaryote stem over the best archaeal position by 54–68 log-likelihood units, whereas 13 simulated archaea reached at most 6 units (Fig. 1c). The seven ribosomal proteins contributed little to this lead, together scoring only 6–7 units, and most of it came instead from the membrane proteins Sec61, STT3, and V-ATPase subunit c, analyzed with the soluble V-ATPase subunit B (Fig. 1c). This membrane set favored the stem by 52–63 units over archaea and by 59–80 units over living eukaryotes. Chimeric sequences could distort such placements, as one study suggested for the EF-2 of Lokiarchaeota [11]. However, the fragments do not appear to be misassembled from archaeal and eukaryotic reads, because 131 of 209 individual molecules, read without assembly, already encoded both archaea-specific and eukaryote-specific residues. In a separate count, this combination appeared in five of seven genes and was about as common in two fast-evolving eukaryotes, so it does not by itself indicate a stem position. Given their placement, the membrane proteins may belong to a stem lineage, but it is not known whether that lineage is X11.

**Limitations.** The stem placement could arise from concatenating genes of separate archaea and eukaryotes, because artificial mixtures often mimicked it. The 16 protein fragments scored below every simulated stem lineage under the most stringent models.

- **Data:** SRA coastal-mud metatranscriptomes; GTDB release 232 (D3); EukProt (D6)
- **Inputs:** Sixteen protein fragments (3,126 alignment columns; 3–35 read pairs each) and 31 further ribosomal proteins from SRA coastal-mud metatranscriptomes, with raw reads from 82 runs. A reference tree of 173 taxa and 110 markers from GTDB release 232 and EukProt. Controls from 2,525 archaeal genomes, 969 eukaryote species, and 21,722 viral genomes.
- **Method:** A custom program placed the fragments on a fixed reference tree under C60 site profiles. Convergence was modeled as shared shifts in rate and amino acid preference, with C60 or 128 fitted profiles, on a second reference tree that lacks DPANN archaea and has eukaryotes beside Njordarchaeia. Controls were trimmed to matching columns and placed without their close relatives, and simulations were refitted with the model that generated them. The individual molecules read without assembly came from nine genes. The richest convergence model was exploratory.
- **Outputs:** Log-likelihood lead and position along the stem for each gene and concatenated set, under standard and convergence models, with the corresponding values for controls and simulations.

## Validation

_None._

## Follow-ups

*If X11, an uncultured lineage from coastal mud, branches between Asgard archaea and eukaryotes…*

### Q1. Does X11 make ATP on internal membranes, using the enzyme that became the lysosome’s proton pump?

Internal membranes are a hallmark of eukaryotes, yet their original function is unknown. Proton pumps like the lysosome’s V-ATPase probably evolved from ATP synthases [12], and comparison with the archaeon *Sulfolobus* implies that the V-ATPase moved in from an ancestral cell’s surface [13]. Gene trees suggest that key eukaryotic features preceded mitochondria [14], and if this move did too, the internalized enzyme may have kept making ATP. X11, whose candidate proteins include V-ATPase subunits, might preserve that stage and show whether internal membranes first supplied energy.

### Q2. Did giant viruses take some of their seemingly ancient genes from X11’s lineage?

Whether giant viruses helped shape the first eukaryotes depends on when these viruses arose. Several genes of amoeba-infecting medusavirus branch at the root of eukaryotes [15], and some giant-virus aminoacyl-tRNA synthetases appear to predate the last eukaryotic common ancestor [16]. Yet X11 would have split off before that ancestor, so genes taken from X11 much later would look equally old. Close matches in X11 could reveal a host outside the eukaryotes and weaken the case that giant viruses are so ancient.

## Data sources

### D1. Hong Kong seagrass RNA

RNA and DNA of sediment under and beside seagrass at San Tau, Hong Kong

- [PRJNA1344283](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1344283)
- [PRJNA1344282](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1344282)
- [SRR35786806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786806)
- [SRR35786807](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786807)
- [SRR35786808](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786808)
- [SRR35786815](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786815)

### D2. Shenzhen mangrove RNA

RNA of mangrove sediment, Shenzhen

- [PRJNA1176214](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1176214)
- [SRR31076167](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31076167)
- [SRR31076168](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31076168)
- [PRJNA1281289](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1281289)

### D3. GTDB release 232

Archaeal and bacterial reference genomes used for backbones and controls

### D4. RNAcentral release 28

Noncoding RNA sequences searched for matches to X11 rRNA

### D5. Rfam 15 rRNA models

Archaeal and eukaryotic covariance models for 16S and 23S alignment

- [RF01959](https://rfam.org/family/RF01959)
- [RF02540](https://rfam.org/family/RF02540)
- [RF01960](https://rfam.org/family/RF01960)
- [RF02543](https://rfam.org/family/RF02543)

### D6. EukProt

Eukaryote proteomes used for protein backbones and controls

## References

1. Williams et al. 2019, Nature Ecology & Evolution. “Phylogenomics provides robust support for a two-domains tree of life.” Analyses of over 3,000 gene families found eukaryotes consistently nested within archaea, near Heimdallarchaeota, in a two-domains tree when model fit to data was considered. [Link](https://doi.org/10.1038/s41559-019-1040-x)
2. Imachi et al. 2020, Nature. “Isolation of an archaeon at the prokaryote–eukaryote interface.” Isolated the Asgard archaeon *Candidatus* Prometheoarchaeum syntrophicum MK-D1 and, using a ribosomal-protein tree of cultured organisms, placed it as sister to eukaryotes. [Link](https://doi.org/10.1038/s41586-019-1916-6)
3. Eme et al. 2023, Nature. “Inference and reconstruction of the heimdallarchaeial ancestry of eukaryotes.” Phylogenomic analyses of expanded Asgard archaeal genomes, with recoding and fast-site removal, placed eukaryotes nested within Heimdallarchaeia as sister to the order Hodarchaeales. [Link](https://doi.org/10.1038/s41586-023-06186-2)
4. Zhang et al. 2025, Nature. “Deep origin of eukaryotes outside Heimdallarchaeia within Asgardarchaeota.” Phylogenomic analyses of 223 new Asgard archaeal genomes placed eukaryotes as sister to the sampled Heimdallarchaeia as a whole, not nested inside that group beside Hodarchaeales. [Link](https://doi.org/10.1038/s41586-025-08955-7)
5. Karst et al. 2018, Nature Biotechnology. “Retrieval of a million high-quality, full-length microbial 16S and 18S rRNA gene sequences without primer bias.” Primer-free sequencing of full-length small-subunit rRNA revealed several deeply branching phylum-level lineages putatively related to the Asgard archaea. [Link](https://doi.org/10.1038/nbt.4045)
6. Romero-Gutiérrez et al. 2025, bioRxiv; published as Nature Communications 2026, doi:10.1038/s41467-026-78712-5. “Global environmental genomics reveals vast uncultivated protist diversity and taxonomic blind spots.” Screened over 30,000 assembled metagenomes and single-cell genomes for small-subunit rRNA genes, recovering extensive uncultivated protist diversity and 13 novel high-rank eukaryotic lineages. [Link](https://doi.org/10.1101/2025.03.26.645542)
7. Shi et al. 2026, Genome Biology. “Circularization of 23S rRNA but not 16S rRNA within archaeal ribosomes.” [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12918454/)
8. Berney et al. 2004, BMC Biology. “How many novel eukaryotic 'kingdoms'? Pitfalls and limitations of environmental DNA surveys.” Analyzing 484 environmental SSU rRNA sequences (81 new, 403 published), the study found that purported novel eukaryotic kingdoms were overestimated, partly through misplaced fast-evolving sequences, chimeras, and incomplete taxon sampling. [Link](https://doi.org/10.1186/1741-7007-2-13)
9. Wu et al. 2011, PLoS ONE. “Stalking the Fourth Domain in Metagenomic Data: Searching for, Discovering, and Interpreting Novel, Deep Branches in Marker Gene Phylogenetic Trees.” Screening Global Ocean Sampling metagenomes found all 18 candidate deep-branching ss-rRNAs reflected alignment problems, while novel *recA*/*rpoB* branches plausibly came from viruses, ancient paralogs, or unknown lineages. [Link](https://doi.org/10.1371/journal.pone.0018011)
10. Barns et al. 1996, Proceedings of the National Academy of Sciences. “Perspectives on archaeal diversity, thermophily and monophyly from environmental rRNA sequences.” Two Yellowstone hot-spring rRNA sequences, for which the name Korarchaeota was proposed, branched deep among archaea or as sister to eukaryotes, depending on data set and method. [Link](https://doi.org/10.1073/pnas.93.17.9188)
11. Da Cunha et al. 2017, PLoS Genetics. “Lokiarchaea are close relatives of Euryarchaeota, not bridging the gap between prokaryotes and eukaryotes.” Reanalyzing Lokiarchaeota data, it found RNA polymerase trees placing Asgard archaea sister to Euryarchaeota and attributed the eukaryote affinity to chimeric, probably contaminated EF2 sequences. [Link](https://doi.org/10.1371/journal.pgen.1006810)
12. Cross and Müller 2004, FEBS Letters. “The evolution of A‐, F‐, and V‐type ATP synthases and ATPases: reversals in function and changes in the H+/ATP coupling ratio.” Among A-, F-, and V-type ATPases, a reversal from ATP synthase to proton pump was proposed to involve duplication and partial inactivation of the proton-binding subunit. [Link](https://doi.org/10.1016/j.febslet.2004.08.065)
13. Gogarten et al. 1989, Proceedings of the National Academy of Sciences. “Evolution of the vacuolar H+-ATPase: implications for the origin of eukaryotes.” Two vacuolar ATPase subunits were about 50% identical to *Sulfolobus acidocaldarius* counterparts, implying that the eukaryotic enzyme arose by internalization of an archaea-like ancestor’s plasma membrane ATPase. [Link](https://doi.org/10.1073/pnas.86.17.6661)
14. Tobiasson et al. 2026, Nature. “Dominant contribution of Asgard archaea to eukaryogenesis.” Gene trees traced most conserved eukaryotic systems mainly to Asgard archaea, implying a model in which key features of cell organization evolved before the mitochondrial ancestor was captured. [Link](https://doi.org/10.1038/s41586-025-09960-6)
15. Yoshikawa et al. 2019, Journal of Virology. “Medusavirus, a Novel Large DNA Virus Discovered from Hot Spring Water.” Medusavirus, grown in *Acanthamoeba castellanii*, was placed at the root of the eukaryotic clades in trees of several key genes, including that for DNA polymerase. [Link](https://doi.org/10.1128/jvi.02130-18)
16. Kijima et al. 2024, Molecular Biology and Evolution. “Complex Genomes of Early Nucleocytoviruses Revealed by Ancient Origins of Viral Aminoacyl-tRNA Synthetases.” Trees of aminoacyl-tRNA synthetases from large and giant DNA viruses suggested that some of the viral enzymes originated before the last eukaryotic common ancestor. [Link](https://doi.org/10.1093/molbev/msae149)

## Related conjectures

- [143. Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription](../../03-splicing/143-permuted-5s-rrna/conjecture.md)
- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)
- [216. Two lineages of sediment RNA viruses may infect Asgard archaea, previously linked only to DNA viruses](../../06-mobile-dna/216-candidate-rna-viruses-of-lokiarchaeia/conjecture.md)
- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). X11, an uncultured lineage from coastal mud, may branch between Asgard archaea and eukaryotes (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/161

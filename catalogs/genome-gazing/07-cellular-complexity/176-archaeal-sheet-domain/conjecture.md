---
id: 176
title: "Some archaeal Fic proteins may bind their own promoters through a small β-sheet domain"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Archaea", "DNA/RNA binding", "Protein structure", "Gene regulation", "DNA-binding and RNA-binding proteins", "DNA-binding proteins", "Protein folds", "Microbiology", "DNA-binding domains", "Promoter motifs", "Fic proteins", "Archaea and bacteria", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures"]
related: [178, 137, 272, 206]
version: 3
released_at: "2026-12-17T16:20:43Z"
source: "https://conjectures.claude.com/genome-gazing/176"
---

# 176. Some archaeal Fic proteins may bind their own promoters through a small β-sheet domain

## Teaser

Archaeal Fic genes that encode the domain are preceded by two matching 10-bp motifs about twice as often as Fic genes without it.

## Significance if true

Many prokaryotic proteins regulate their own transcription through a familiar DNA-binding fold, such as the helix-turn-helix. If the conjecture is correct, some protein-modifying enzymes of the Fic family in archaea would instead use a small, uncharacterized β-sheet domain to bind paired motifs in their own promoters. The same domain occurs in a few unrelated enzymes, and the motifs would tend to accompany it from gene to gene. An enzyme could thus gain or lose self-regulation along with a single domain.

## Summary

Two bacterial Fic proteins with a helix-turn-helix can bind their own promoters [1][2], and one represses transcription at two inverted 10-bp repeats [1]. Self-repression also occurs among integrases [3], which can bind DNA through a three-stranded β-sheet [4]. Genome surveys now show that genes encoding the archaeal β-sheet domain, which is predicted to have a similar fold, are often preceded by two matching 10-bp motifs (boxes; Fig. 1a). Across archaeal genera that encode Fic proteins both with and without the domain, two identical boxes preceded on average 53% of Fic genes with the domain (Fig. 1b), compared with 27% of those without it and 9% of random genes. Box sequence also varied with domain sequence: archaeal genes for unrelated proteins tended to share boxes when their domains were similar, and residues on one face of the modeled β-sheet covaried with individual bases of the boxes. In archaea, the domain may thus bind the paired boxes in its own gene’s promoter and so regulate that gene (Fig. 1a).

![Gene maps compare a bacterial Fic protein with a helix-turn-helix, which represses its own gene at two promoter repeats, with an archaeal Fic protein whose β-sheet domain may bind two promoter boxes and regulate its gene, above bars showing that box pairs precede 53% of archaeal Fic genes with the domain, 27% of those without it and 9% of random genes, and that 14 of 15 selected gene pairs with similar domains on unrelated proteins share boxes, against 2.0 expected.](figures/figure.svg)

**Fig. 1.** An archaeal β-sheet domain (predicted fold) may regulate its own gene by binding paired 10-bp promoter motifs (boxes). (a) The bacterial Fic protein CccR binds inverted repeats in its own promoter through a helix-turn-helix and represses its own transcription. In archaea, boxes are observed (solid), whereas binding and regulation are proposed (dashed). (b) On average across 462 archaeal genera (451 for random genes), two identical boxes precede 53% of Fic genes encoding the domain, compared with 27% of Fic genes without it and 9% of random genes (both controls). The difference narrows when control Fic genes encode a similarly long N-terminal region (53% compared with 36%, not shown). (c) Of 15 selected archaeal gene pairs encoding similar β-sheet domains in otherwise unrelated proteins, 14 share a box sequence at eight or more of its ten bases, compared with 2.0 pairs expected by chance (control).

## Outcome

_None._

## Evidence

### E1. In archaeal genomes, Fic genes that encode the β-sheet domain are preceded by paired 10-bp boxes about twice as often as Fic genes without it.

A survey of prokaryotic genomes found the domain in 14 types of protein, usually near the N-terminus. The 13,184 genes analyzed mostly encode nucleotidyltransferases or small stand-alone proteins in bacteria, and mostly Fic proteins in archaea. A separate test compared the DNA upstream of Fic genes with and without the domain, in archaeal genera that have both kinds of Fic gene. Averaged across these genera, two identical boxes preceded 53% of Fic genes with the domain (Fig. 2), compared with 27% of those without it and 9% of random genes. Genes with the domain were also enriched for box pairs under two other definitions of a box, and the enrichment extended to bacteria, although pairs were rare at genes for several types of protein and were not detected at any of 29 integrase genes. Some repressors, such as NrdR, are known to bind paired sites [5][6], and in archaea the boxes usually lay where a bound protein could obstruct transcription. Indeed, a permissive motif matrix found pairs at 1,595 archaeal genes with the domain and a predicted TATA box, and at 1,550 of them the pair flanked the TATA box. Archaeal genes with the domain and a box pair also had a near-consensus TATA box more often than random genes did (72% compared with 41%). This excess would fit a repressor, because activator-dependent promoters are usually far from consensus, but it goes with the domain rather than with detected pairs. When one mismatch was allowed, 84% of archaeal Fic genes with the domain had such a TATA box with or without an exact pair, compared with 56% of Fic genes without the domain and 50% of random genes.

![Under a map of two identical 10-bp boxes upstream of a Fic gene, bars show that such a pair precedes 53% of archaeal Fic genes with the β-sheet domain, 27% of those without it and 9% of random genes.](figures/ev-boxes-chart.svg)

**Fig. 2.** In archaea, paired boxes (two identical 10-bp sequences) precede Fic genes encoding the β-sheet domain about twice as often as Fic genes without it. The map shows paired boxes upstream of a Fic gene. Bars give the percentage of genes preceded by paired boxes, averaged across 462 genera (451 for random genes), for Fic genes with the domain (53%) and two controls, Fic genes without it (27%) and random genes (9%). The difference narrows when Fic genes without the domain are restricted to those encoding a similarly long N-terminal region (53% compared with 36%, not shown).

**Limitations.** Box pairs alone do not show that the domain binds them or represses its gene. The pairs are not domain-specific: archaeal Fic genes lacking the domain had them three times as often as random genes.

- **Data:** GTDB genomes (D1); Transcription start sites (D5); PLSDB and INPHARED (D6)
- **Inputs:** The main survey covered 9,468 archaeal and 189,746 bacterial GTDB genomes, and exact pairs were tested separately in 5,024 of the archaeal genomes. A second, independent survey covered 6,228 archaeal and 40,000 randomly drawn bacterial GTDB genomes. Other inputs were one transcription start measured by differential RNA-seq (*Haloferax volcanii* *HVO_A0256*; PMC4983044) and, for a survey of repeats, 44,049 plasmids, 28,190 phages, and 111 *Thermus* assemblies. An example locus, from Bathyarchaeia, is CAWDXS010000003.1:1292977–1294000 (GCA_963806385.1).
- **Method:** The domain was detected with two profiles built with MAFFT and hmmbuild, one for its archaeal long-hairpin branch (25-bit threshold) and one for its mainly bacterial short-hairpin branch (30 bits). In the main survey, a custom program sought a 10-mer beginning with TGT at −27 to −11 and, on either strand of the same 100 nucleotides, a copy identical at 9 or more of the 10 bases. The second survey used its own box definition. The comparison of Fic genes with and without the domain (462 genera) counted any 10-mer with an exact copy on either strand 12–60 nucleotides away in the 120 nucleotides upstream, only at genes with at least 100 gene-free nucleotides there. The permissive archaeal matrix was built from the TGT motifs and scored their first five bases, and bacterial pairs were detected with three family matrices at 10 bits. Controls were random genes, relatives lacking the domain, and, for the TGT and bacterial tests, shuffled windows. A near-consensus TATA box (two purines followed by TTTA[AT]A) was sought at all 1,995 archaeal genes with pairs detected by the permissive matrix. The 1.5-fold limit and the expected excess with the domain (threefold overall, fivefold between closest Fic relatives) were preset, whereas the main survey was exploratory. The comparison with domain-lacking Fic genes of similar N-terminal length was exploratory.
- **Outputs:** Genes with the domain were counted by protein type and phylum. The frequency of box pairs was recorded for each definition and control set, as were box positions relative to predicted promoters.

### E2. Sequence comparisons of archaeal genes indicate that the boxes tend to accompany the domain from one type of protein to another.

Archaeal genes with the domain were each compared with a partner, the gene that encodes the most similar domain on a different type of protein. If the domain has been exchanged between types of protein, partners should share a box sequence but keep the spacing between boxes that is typical of their own protein type. Of 15 selected genes for non-Fic enzymes, 14 indeed shared their box sequence with the partner at eight or more of its ten bases, compared with 2.0 expected by chance (12 at nine or more, compared with 0.7; Figs. 1c, 3a). In two larger sets, box sequences also agreed in most comparisons (87 of 94 and 80 of 111; Fig. 3a). Spacing, by contrast, matched the partner’s in only 17 of the 111 main-survey comparisons, where 52 matches would be expected with a random gene of the same protein type. A second test used the glycyl-tRNA synthetases (GlyRS) of the archaeal order Pacearchaeales, whose gene tree implies repeated gains or losses of the domain. A motif matrix trained on these genes detected the gene-proximal box at 166 of 257 genes with the domain but at only 1 of 220 without it (Fig. 3b). In 42 of 68 comparisons between nearest relatives with and without the domain, only the gene with the domain had this box, and the reverse was not found. In these synthetases, the box thus appears to be gained or lost together with the domain.

![Gene maps and bars show that a gene and its partner, which encodes the most similar domain on another protein type, share a box sequence in 14 of 15 selected cases against 2.0 expected by chance and in 87 of 94 and 80 of 111 comparisons, and that the box precedes 166 of 257 glycyl-tRNA synthetase genes with the domain but 1 of 220 without it.](figures/ev-exchange-chart.svg)

**Fig. 3.** Upstream 10-bp motifs (boxes) tend to accompany an archaeal β-sheet domain across protein types. (a) A gene’s partner encodes the most similar domain on another protein type. Partners shared a box sequence for 14 of 15 selected non-Fic enzyme genes, compared with 2.0 expected by chance (control), and in 87 of 94 and 80 of 111 comparisons in two larger sets. (b) A motif matrix trained on Pacearchaeales glycyl-tRNA synthetase (GlyRS) genes detected the gene-proximal box at 166 of 257 such genes with the domain and 1 of 220 without it (control).

**Limitations.** Shared descent or joint transfer could keep the domain and boxes together without any binding. Extra box copies lay downstream of genes far more often than expected, so boxes may be recombination junctions or mobile-element ends.

- **Data:** GTDB genomes (D1)
- **Inputs:** Box sharing was counted in sets of 15 and 94 comparisons, in 111 from the main survey, and in 98 from the second survey. The tree comprised 551 Pacearchaeales GlyRS sequences, 311 of them with the domain. An example pair is found in GCA_964366925.1 (with the domain) and GCA_964383425.1 (without). The mobile-element analysis included a *Methanolobus* locus at 1815592–1823011 in GCA_000306725.1.
- **Method:** Each partner encoded the closest relative of the domain on another protein type (at least 70% identity in the two surveys), and box sharing was scored against chance. The 15 selected genes had boxes, and their closest domain relative lay on another protein type. The gene-proximal box was scored by a custom program, with matrices trained either on GlyRS or on Fic and minimal nucleotidyltransferase boxes. The domain and the rest of the protein were compared as predictors of box sharing within gene triplets, in a preset test (133 triplets) and an exploratory fit (two sets, of 204 and 306 triplets). Tests for mobile elements examined target-site duplications, terminal inverted repeats, nearby recombinases, boxes after the stop codon, and motifs flanking IS1634 elements.
- **Outputs:** Each set yielded an observed and an expected count of shared boxes. Each GlyRS gene tested was scored for the domain and for the gene-proximal box.

### E3. Alignments of related archaeal genes further show that individual residues of the domain covary with individual bases of the boxes.

To find residues that might recognize particular bases, substitutions in the domain were compared with substitutions in its boxes. Among 867 pairs of related archaeal genes, about 24 pairs differed at residue 22 of the domain, and most of these also differed at base 1 of the box. This residue–base link had a covariation score of 7.8, compared with at most 5.1 in shuffled data (Fig. 4a). A separate analysis, scored on a different scale, traced substitutions along trees that connect related proteins. In archaeal Fic proteins, it identified seven residue–base links that outscored every control position outside the domain (best z score 10.3, compared with at most 4.16; Fig. 4b). Five of the top links in Fic proteins again ranked highest in a second, independent genome survey. In 364 genes held out from the analysis, the seven links jointly outscored all 20,000 random sets of positions (z score 7.85, compared with at most 7.6). In a further test on archaeal Fic genes, the six residues that best tracked box sharing in the phylum Nanobdellota predicted it in all other phyla, and the reverse. The two selected sets of residues had z scores of 3.6 and 3.7, compared with at most 2.2 for 500 random sets of six residues and 0.8 and 1.7 for the rest of the domain. Four residues in both sets (5, 14, 29, and 31) are among the seven links. Moreover, the tree analysis linked Arg or Lys to guanine, Glu or Asp to cytosine, and Val or Ile to thymine, a pattern that resembles the known readout of bases by proteins. Together, these associations suggest that the domain recognizes specific DNA sequences in archaea.

![Under drawings that link box bases to domain residues, columns show residue 22 with base 1 scoring 7.8 against at most 5.1 in shuffled data, and the best link inside the domain of Fic proteins with a z score of 10.3 against at most 4.16 outside it.](figures/ev-covariation-chart.svg)

**Fig. 4.** Residues of the archaeal β-sheet domain covary with bases of its boxes, the 10-bp motifs preceding its gene. (a) Related genes differing at residue 22 (about 24 pairs) usually also differ at base 1 (circles versus triangles). This link’s covariation score, measuring how consistently both positions change together, is 7.8, compared with at most 5.1 in 500 data shuffles, but only 2.3 within domain subfamilies (not shown). (b) When substitutions are traced along trees of archaeal Fic proteins, seven residue–base links outscore every control position outside the domain (best z score 10.3, compared with at most 4.16).

**Limitations.** Shared descent, or joint exchange of the domain and its boxes, could produce these links without domain–DNA contact. Covariation scores fell below the shuffled-data maximum when gene pairs were compared within archaeal domain subfamilies.

- **Data:** GTDB genomes (D1)
- **Inputs:** The gene-pair analysis drew on 867 pairs of related archaeal genes and on the six most strongly covarying bacterial residues. The trees comprised main-survey genes for four families: 1,455 archaeal Fic proteins, 669 bacterial Fic proteins, 1,959 NTP_transf_8 nucleotidyltransferases, and 1,034 stand-alone proteins. The 364 held-out genes encoded non-Fic proteins, including tRNA synthetases and minimal nucleotidyltransferases, or Fic proteins lacking the Fic motif.
- **Method:** In gene pairs, changes of residue were scored against changes of base, and the scores were compared with 500 shuffles and recalculated within domain subfamilies. The threshold of four bacterial matches was preset. For the tree analysis, genes were thinned to 95% identity and joined into spanning trees by their protein sequence outside the domain. A custom program then computed Cochran–Mantel–Haenszel z scores along the edges, stratified by protein identity and by the fractions of domain and box that had changed. Positions outside the domain and shuffles within strata served as controls.
- **Outputs:** Each analysis yielded a score for every residue–base combination and a control maximum. Held-out z scores and the number of residues shared by bacteria and archaea were also recorded.

### E4. In an AlphaFold model, six covarying residues of archaeal Fic proteins line one face of the β-sheet in the same order as their bases in the box.

AlphaFold predicts that the archaeal domain forms three antiparallel β-strands packed against one helix (pLDDT 91.1). The strands contain six of the seven residues that covary with box bases in Fic proteins. All six point away from the helix, compared with 13 of the 24 strand positions overall. The spatial order of the six residues closely matches the order of their bases in the box (rho 0.986, *P* ≈ 0.005), whereas their order in the protein sequence does not (rho −0.232). The residues span 26 Å, which is compatible with the nine base steps of one box in the major groove. The predicted structure also resembles a known DNA-binding fold, which forms the three-stranded arm-binding domain of integrases [4] (Fig. 5) and recurs in mobile endonucleases [7][8]. Models of the β-sheet domain reached TM-scores of 0.57–0.64 against one arm-binding domain (normalized to model length; 0.38–0.52 against those of the Tn916 and λ integrases), and 29 tyrosine integrases have the β-sheet domain at the usual position of the arm-binding domain. Among Pfam families, the archaeal domain clearly matched only DUF6788 and the N-terminus of IS1634 transposases. Pfam suggests DNA binding as one function for members of both families, and the same function has been proposed for an N-terminal antitoxin domain [9]. Overall, these features of the β-sheet domain fit a DNA-binding role.

![A predicted archaeal protein domain is superposed on the solved arm-binding domain of an integrase, showing a weak resemblance with a TM-score of 0.61.](figures/ev-fold-structure.svg)

**Fig. 5.** An archaeal domain is predicted to resemble the arm-binding domain of an integrase. The predicted domain (orange, AlphaFold DB A0A849QMJ7) is superposed on the solved arm-binding domain (gray, PDB 3JU0). Unaligned parts are pale. The TM-score, a measure of structural similarity, is 0.61 when normalized by the length of the predicted domain. The likeness is weak, and a reversed chain scores 0.42.

**Limitations.** Shared descent could explain why the six residues covary with box bases. Homology to solved DNA-binding β-sheets is not established, because the domain matched two arm-binding Pfam families no better than the best reversed-sequence control.

- **Data:** AlphaFold models (D3); Protein Data Bank (D4); Pfam (D2)
- **Inputs:** The archaeal long-hairpin branch was represented by AlphaFold model A0A849QMJ7, and the mainly bacterial short-hairpin branch was represented by models A0A356IYB5, A0A351YVJ8, and A0A1C6J8M8. Solved structures came from the PDB and included the integrase arm-binding domain 3JU0. The Pfam search used 27,408 profiles and 150 long-hairpin domain sequences.
- **Method:** The position of each covarying residue along the sheet was correlated with the position of its base in the box. This correlation was compared with those for all 720 possible orders and for sets of six random outward-facing positions. Models were searched against the PDB, and A0A849QMJ7, A0A356IYB5, and a further model, X0ZXH0 (residues 1–58), were compared with 3JU0 by TM-score. Pfam matches were counted at *P* < 0.001, and reversed sequences served as the control.
- **Outputs:** The analysis gave the orientation and spatial order of each covarying residue, the structural similarity of each model and the number of sequences matching each Pfam family.

## Validation

_None._

## Follow-ups

*If an archaeal β-sheet domain regulates its own gene by binding paired promoter motifs…*

### Q1. Does the domain turn an archaeal glycyl-tRNA synthetase into a sensor of glycine shortage?

Because enzymes already recognize their substrates, gaining a DNA-binding domain could be an evolutionary shortcut to nutrient sensing. Uncharged tRNA, a synthetase substrate that signals starvation, overrides a transcription terminator [10] in *Bacillus subtilis* and eases a yeast synthetase’s repression of its own translation [11]. In Pacearchaeales, many glycyl-tRNA synthetases carry the domain, and uncharged tRNA might pull them off their promoters when glycine runs short. An answer could show whether these archaea raise synthetase production on demand, without a separate regulator.

### Q2. Does activating an archaeal Fic enzyme also release it from its own promoter?

When an enzyme is its own repressor, one switch could control both its activity and its synthesis. Tetramer formation opposes activation [12] of a *Neisseria meningitidis* Fic enzyme, and in its mammalian relative FICD, monomers modify a target protein, whereas dimers undo the modification [13]. If the archaeal enzymes behave similarly and bind their paired motifs as dimers, separating the subunits might start modification and transcription together. An answer could reveal whether newly made enzyme then limits the response by restoring dimers.

## Data sources

### D1. GTDB genomes

9,468 archaeal and 189,746 bacterial genomes searched for the domain and upstream boxes; example assemblies listed

- [GCA_963806385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963806385.1/)
- [GCA_964366925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964366925.1/)
- [GCA_964383425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964383425.1/)
- [GCA_000306725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000306725.1/)

### D2. Pfam

Protein family profiles, including DUF6788 and the IS1634 transposase N-terminal domain

- [PF20586](https://www.ebi.ac.uk/interpro/entry/pfam/PF20586/)
- [PF30413](https://www.ebi.ac.uk/interpro/entry/pfam/PF30413/)
- [PF12281](https://www.ebi.ac.uk/interpro/entry/pfam/PF12281/)

### D3. AlphaFold models

Predicted structures of four proteins that carry the domain

- [A0A849QMJ7](https://www.uniprot.org/uniprotkb/A0A849QMJ7)
- [A0A356IYB5](https://www.uniprot.org/uniprotkb/A0A356IYB5)
- [A0A351YVJ8](https://www.uniprot.org/uniprotkb/A0A351YVJ8)
- [A0A1C6J8M8](https://www.uniprot.org/uniprotkb/A0A1C6J8M8)

### D4. Protein Data Bank

Experimental structures for fold comparison, including an integrase arm-binding domain

- [3JU0](https://www.rcsb.org/structure/3JU0)

### D5. Transcription start sites

Published differential RNA-seq map of *Haloferax volcanii*, covering the domain-encoding gene *HVO_A0256*

- [PMC4983044](https://pmc.ncbi.nlm.nih.gov/articles/PMC4983044/)

### D6. PLSDB and INPHARED

Plasmid and phage sequences surveyed for spaced inverted repeats, including *Thermus* conjugative elements

## References

1. Wang et al. 2022, Nature Communications. “A secreted effector with a dual role as a toxin and as a transcriptional factor.” Footprinting showed that the Fic protein CccR protects two inverted 10-bp repeats separated by 26 bp in its own promoter, which it represses. [Link](https://doi.org/10.1038/s41467-022-35522-9)
2. Runge et al. 2026, FEBS Letters. “The *Shewanella oneidensis* Fic enzyme SoFic targets the switch‐I region of EF‐Tu for AMPylation.” Showed that the *Shewanella oneidensis* Fic enzyme SoFic modifies and demodifies elongation factor EF-Tu and binds its own promoter DNA in vitro, suggesting a dual role in transcription and translation. [Link](https://doi.org/10.1002/1873-3468.70457)
3. Panis et al. 2010, PLoS Genetics. “Tight Regulation of the intS Gene of the KplE1 Prophage: A New Paradigm for Integrase Gene Regulation.” Reporter fusions in *Escherichia coli* showed that KplE1 prophage integrase IntS repressed its own promoter about fivefold, attributed to direct binding near the −10 box. [Link](https://doi.org/10.1371/journal.pgen.1001149)
4. Smyshlyaev et al. 2021, Molecular Systems Biology. “Sequence analysis of tyrosine recombinases allows annotation of mobile genetic elements in prokaryotic genomes.” Classified prokaryotic tyrosine recombinases and described the canonical N-terminal arm-binding domain as three β-strands and one helix; SXT-subgroup integrases carried an additional strand and helix. [Link](https://doi.org/10.15252/msb.20209880)
5. Rozman Grinberg et al. 2022, Nature Communications. “A nucleotide-sensing oligomerization mechanism that controls NrdR-dependent transcription of ribonucleotide reductases.” Cryo-EM of *Streptomyces coelicolor* NrdR showed a dATP/ATP-loaded tetramer binding two NrdR boxes through pairs of approximately 43-residue N-terminal zinc ribbons, each preceding an ATP-cone. [Link](https://doi.org/10.1038/s41467-022-30328-1)
6. Shahid et al. 2025, Molecular Microbiology. “NrdR in Streptococcus and Listeria spp.: DNA Helix Phase Dependence of the Bacterial Ribonucleotide Reductase Repressor.” Binding assays with four bacterial NrdRs and an *Escherichia coli* reporter indicated optimal binding when whole helix turns, commonly three, separated NrdR box centers. [Link](https://doi.org/10.1111/mmi.15349)
7. Balaji et al. 2005, Nucleic Acids Research. “Discovery of the principal specific transcription factors of Apicomplexa and their implication for the evolution of the AP2-integrase DNA binding domains.” Sequence and structure searches traced the AP2-integrase DNA-binding fold, finding it in the PI-SceI homing endonuclease and repeatedly combined with mobile endonucleases and recombinases. [Link](https://doi.org/10.1093/nar/gki709)
8. Barth et al. 2023, NAR Genomics and Bioinformatics. “Nuclease genes occupy boundaries of genetic exchange between bacteriophages.” Surveying phage homing endonucleases, the study found *Vibrio* phage ICP1 proteins pairing N-terminal HNH with C-terminal AP2 domains, citing earlier reports of this family in protists, cyanobacteria, and phages. [Link](https://doi.org/10.1093/nargab/lqad076)
9. Kurata et al. 2022, Proceedings of the National Academy of Sciences. “A hyperpromiscuous antitoxin protein domain for the neutralization of diverse toxin domains.” Surveyed Panacea antitoxins across genomes and identified PAD1, lacking detectable homology to known domains, whose N-terminal position and conserved histidines suggested possible DNA binding. [Link](https://doi.org/10.1073/pnas.2102212119)
10. Zhang and Ferré-D’Amaré 2014, Molecular Cell. “Direct Evaluation of tRNA Aminoacylation Status by the T-Box Riboswitch Using tRNA-mRNA Stacking and Steric Readout.” The *Bacillus subtilis glyQS* T-box riboswitch recognized uncharged tRNA without any tRNA-binding protein, and this contact stabilized the riboswitch’s antiterminator conformation. [Link](https://doi.org/10.1016/j.molcel.2014.05.017)
11. Levi and Arava 2019, PLoS Biology. “mRNA association by aminoacyl tRNA synthetase occurs at a putative anticodon mimic and autoregulates translation in response to tRNA levels.” In yeast, higher levels of uncharged histidine tRNA reduced the association of histidyl-tRNA synthetase with its own mRNA and increased translation of the enzyme. [Link](https://doi.org/10.1371/journal.pbio.3000274)
12. Stanger et al. 2016, Proceedings of the National Academy of Sciences. “Intrinsic regulation of FIC-domain AMP-transferases by oligomerization and automodification.” Tetramer formation opposed activation of *Neisseria meningitidis* NmFic and, together with self-modification, made its activity depend nonmonotonically on its concentration. [Link](https://doi.org/10.1073/pnas.1516930113)
13. Perera et al. 2019, The EMBO Journal. “An oligomeric state‐dependent switch in the ER enzyme FICD regulates AMPylation and deAMPylation of BiP.” The endoplasmic reticulum Fic enzyme FICD switched from a dimer that removed AMP from the chaperone BiP to a monomer that attached AMP. [Link](https://doi.org/10.15252/embj.2019102177)

## Related conjectures

- [178. Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences](../../02-gene-editors/178-palindromes-in-coding-dna/conjecture.md)
- [137. Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes](../../07-cellular-complexity/137-archaeal-peptide-and-repeat-protein-gene-pairs/conjecture.md)
- [272. Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids](../../02-gene-editors/272-a-candidate-crispr-guide/conjecture.md)
- [206. A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes](../../06-mobile-dna/206-mobile-element-with-two-integrases/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some archaeal Fic proteins may bind their own promoters through a small β-sheet domain (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/176

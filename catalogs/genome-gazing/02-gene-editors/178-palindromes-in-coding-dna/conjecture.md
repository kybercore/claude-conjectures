---
id: 178
title: "Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Archaea", "DNA/RNA binding", "Gene regulation", "DNA-binding and RNA-binding proteins", "DNA-binding proteins", "Tandem repeats", "Microbiology", "Molecular evolution", "protein-DNA recognition", "dual coding", "winged-helix domains", "Bacteria and archaea (132 phyla)", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures"]
related: [301, 59, 176, 319]
version: 2
released_at: "2026-12-17T16:20:46Z"
source: "https://conjectures.claude.com/genome-gazing/178"
---

# 178. Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences

## Teaser

Most RhuM, ORF6N and YhcG genes contain such a palindrome, and some of its bases change together with protein residues that may contact them.

## Significance if true

DNA-binding proteins usually recognize sites that lie outside their own genes. If the conjecture is correct, many members of several protein families in bacteria and archaea would instead recognize a palindrome within their own coding sequence. The same stretch of DNA would then both encode part of a putative DNA-binding domain and serve as its target. A protein domain and its binding site would thus be inherited and transferred as a single unit.

## Summary

The plasmid-encoded protein SpdA2 binds a palindrome within its own gene [1], and pT181-family initiators [2] and other proteins have known or candidate binding sites that overlap their genes [3][4][5][6][7][8]. Genome scans now reveal a conserved palindrome inside thousands of bacterial and archaeal genes, which encode six families of putative DNA-binding domains. Across 8,594 genomes, the palindrome occurs in 71–86% of genes from three of these families (RhuM, ORF6N, and YhcG), compared with 1–2% of genes from 12 other regulator families. As expected for a protein and its binding site, certain palindrome bases change together with residues encoded elsewhere in the gene, and in RhuM this covariation extends even to synonymous base changes (Fig. 1a, c). Moreover, structural models of five families place the covarying residues on the domain’s predicted DNA-contacting face. Where present, the palindrome may therefore be bound by the domain that it helps to encode, so that the domain and its site are inherited and transferred together (Fig. 1a).

![A typical protein binds a site outside its gene, whereas a protein of six bacterial and archaeal families may bind a palindrome inside its own gene, above bars showing the palindrome in 71–86% of genes from three families against 1–2% of other regulator genes, and a RhuM residue changing in 24 of 25 gene pairs with a synonymous palindrome change against 8–16% of controls.](figures/figure.svg)

**Fig. 1.** Many bacterial and archaeal proteins may bind a DNA palindrome within their own coding sequence. (a) The six families include RhuM, ORF6N, and YhcG. Unlike a typical binding site, the palindrome (opposing arrows, about 27 base pairs) helps encode the protein, so gene and site may transfer together. Covarying residues, which change together with palindrome bases, lie on the predicted DNA-contacting face in five of six families. Dashes mark proposed events. (b) Across 8,594 genomes, the palindrome occurs in 86% of ORF6N, 82% of RhuM, and 71% of YhcG genes, compared with 1–2% of genes from 12 other regulator families (controls). Frequencies in the remaining three families (not shown) span 4–74% across scans. (c) A predicted DNA-contacting residue encoded outside the palindrome changed in 24 of 25 pairs (96%) of related RhuM genes whose palindromes differ by a synonymous base change. This residue changed in 8–16% of control pairs, which are matched for divergence but retain the same base. The white bar extension spans that range.

## Outcome

_None._

## Evidence

### E1. Genome scans reveal a conserved palindrome inside genes of six families, including most RhuM, ORF6N, and YhcG genes.

The palindrome spans about 27 base pairs of coding sequence, at a position characteristic of the gene’s family. In 8,594 bacterial and archaeal genomes, it occurred in 71–86% of RhuM, ORF6N, and YhcG genes (Figs. 1b, 2a), compared with 1–2% of genes from 12 other regulator families. This and further scans, each counting one position per family, found the palindrome less often in DinD (50%) and Bro-N (19–42%) genes and found it in 4–74% of KilA-N genes (Fig. 2a); counting any position in or beside the domain raised the last two frequencies to 59–84%. A separate survey of all six families recovered 6,074 palindromes from 132 phyla. If these palindromes were by-products of protein sequence or codon bias, they would survive the shuffling of synonymous codons. Instead, shuffling lowered their frequency from 77–89% to 2–9% of the surveyed genes. The palindromes were also conserved between close relatives, which differed at only 6.3% of fourfold degenerate positions in the palindrome arms, compared with 53.6% in flanking DNA (Fig. 2b). This conservation argues against a mutational hot spot but could reflect an RNA hairpin. In that case, G·T mismatches between the arms should outnumber A·C mismatches, because RNA tolerates G·U pairs. The hairpins of transcription terminators showed this bias (266 G·T versus 86 A·C mismatches), but the pooled palindromes did not (855 versus 889). The palindrome therefore appears to be conserved as double-stranded DNA.

![Bars show the palindrome in 86% of ORF6N, 82% of RhuM, 71% of YhcG, 50% of DinD, 19–42% of Bro-N and 4–74% of KilA-N genes against 1–2% in twelve control families, and two columns above a gene map show that close relatives differ at 6.3% of synonymous sites in the palindrome arms against 53.6% in flanking DNA.](figures/ev-palindrome-chart.svg)

**Fig. 2.** Genes of six families contain a conserved palindrome. (a) In 8,594 bacterial and archaeal genomes, the palindrome occurs at one family-specific position in 86% of ORF6N, 82% of RhuM, and 71% of YhcG genes, compared with 1–2% in 12 other regulator families (control). Values for DinD (50%), Bro-N (19–42%) and KilA-N (4–74%) include further scans. (b) Close relatives (over 80% identity) differ at 6.3% of synonymous (fourfold degenerate) sites in the palindrome’s arms, its two complementary halves, compared with 53.6% in flanking DNA (control). Arrows mark the arms on the gene map.

**Limitations.** The palindrome could still act in mRNA, because coding palindromes can form hairpins [9]. Hairpin-compatible G·T mismatches outnumbered A·C by 477 to 82 in frame-shifted ORF6N palindromes, although the encoded residues usually dictate mismatch type.

- **Data:** GTDB R232 genomes (D1); Pfam domain models (D3); Example RhuM gene (D2)
- **Inputs:** The main scan used Pfam profiles and 8,594 genomes from the Genome Taxonomy Database (GTDB R232; every second archaeal and every 40th bacterial representative), and the further scans used other subsets of this release. The six-family survey covered 7,317 domains in 6,747 genomes, one genome per taxonomic family. The two newer sets comprised 1,400 genomes released from February to December 2026 and 12,880 genomes released since February 2026. An example RhuM gene (Pfam PF13310) lies on contig CAXXKE010000005.1 of *Krumholzibacteriota* assembly GCA_963674845.2.
- **Method:** In the exploratory six-family survey, domains were identified with HMMER3, using four custom profiles and the Pfam profiles for KilA-N and the YhcG domain DUF1016_N (independent E-value below 0.0001, at least 70% coverage). Palindromes with a central spacer of 0–7 nucleotides were scored by a custom program at the alignment position where they were most frequent. A palindrome was counted if it scored at least 8 (+1 per complementary pair, −2 per mismatch). The main scan applied the same score to genes found with Pfam profiles (at least 70% of the profile), counting palindromes centered within 4 nucleotides of each family’s most frequent position. Controls were other positions, unrelated domains, and shuffles of synonymous codons within each gene. Close relatives shared more than 80% identity.
- **Outputs:** Palindrome frequencies were recorded for each family, genome set, and control. Synonymous differences were counted in the arms and flanks, and G·T and A·C mismatches were counted in each set.

### E2. Sequence alignments show that certain protein residues covary with particular palindrome bases, even at synonymous positions in RhuM and one Bro-N subfamily.

Individual base pairs of the palindrome covaried with residues encoded elsewhere in the gene, as expected if the gene’s protein product, rather than another factor, binds the palindrome. In held-out taxonomic orders, these residues predicted the bases of ORF6N, RhuM, and YhcG palindromes in the usual reading frame with 78–93% accuracy, compared with 58–69% for a common-descent control that copied the base from the nearest related gene. The covarying residues lie in two predicted DNA-contacting elements, namely a recognition helix and a wing. Helix residues, unlike wing residues, tended to occur with the bases that the same amino acids are known to prefer in the major groove (45 of 61 cases, compared with 24.3 expected with permuted bases). However, the palindrome itself encodes a peptide within the protein, and the residues could be coevolving with this peptide rather than with the DNA. Synonymous changes separate the two explanations, because they alter a base but not the peptide. In RhuM, 25 pairs of related genes with identical peptides differed by such a change. A helix residue had also changed in 24 of these pairs, compared with 8–16% of matched control pairs without the base change (Fig. 3a). One Bro-N subfamily’s residues predicted a synonymous base in 96% of 24 clusters (50% for shuffled residues; Fig. 3b). Some RhuM and Bro-N residues thus seem to track bases, not only the peptide. Earlier authors raised, then doubted, the idea that RepA_N residues encoded in the origin determine which origin is bound [3].

![Under small gene maps, bars show that a RhuM helix residue changed in 24 of 25 gene pairs with a synonymous base change against 8–16% of matched controls, and that residues of one Bro-N subfamily predicted a synonymous base in 96% of 24 clusters against 50% when shuffled.](figures/ev-covariation-chart.svg)

**Fig. 3.** Some residues appear to covary with synonymous bases of a palindrome (opposing arrows) within their own gene. (a) A predicted DNA-contacting helix residue changed in 24 of 25 RhuM gene pairs with a synonymous palindrome change, compared with 8–16% of divergence-matched control pairs without that change. (b) In one Bro-N subfamily, actual residues correctly predicted a synonymous base in 96% of 24 sequence clusters, compared with 50% for shuffled control residues. However, these clusters were chosen because that base had changed, so guessing the commonest alternative base performed at least as well as using actual residues. Maps are not to scale.

**Limitations.** The residues could still be coevolving with the palindrome’s encoded peptide, because the synonymous tests rest on a few substitutions. Bro-N residues predicted a synonymous base no better than guessing the commonest alternative base.

- **Data:** GTDB R232 genomes (D1); Pfam domain models (D3)
- **Inputs:** Major-groove preferences were tested in the six-family survey of 6,747 genomes, and residue–base chemistry was tested separately in a related gene set. The 25 RhuM pairs came from at least 14 lineages, and both genes of each pair encoded the same nine-residue peptide. The Bro-N clusters came from 12,880 genomes released since February 2026.
- **Method:** A custom program ran mean-field direct coupling analysis between protein alignment positions and palindrome base pairs, with the palindrome-encoded residues masked. The RhuM pairs were compared with divergence-matched control pairs in which the base was unchanged. Residue-to-base tables were tested on held-out taxonomic orders. Tables built from GTDB R232 were also applied unchanged to the 12,880 newer genomes, with shuffled residues and other protein positions as controls. The RhuM synonymous test and a 70% accuracy threshold for the separate test of residue–base chemistry were specified in advance.
- **Outputs:** Rates of residue change were recorded for each class of gene pair, including the controls. The accuracy of base prediction was recorded for each family and position.

### E3. Genome searches show that the covariation partly extends to noncoding copies of the palindrome upstream of some genes.

Some genes that lack an internal palindrome have one upstream, a median of 51 nucleotides from the start codon. Because these upstream copies do not encode a peptide, they offer a second test of whether protein residues covary with the bases themselves. The bases of each copy were therefore predicted from the protein encoded beside it, using the covariation seen in internal palindromes. Across 227 genes, the fraction of bases predicted correctly was 0.78, compared with 0.62 when the bases were permuted (Fig. 4). This agreement between residues and upstream bases suggests that coevolution with the palindrome-encoded peptide is not the only source of the covariation.

![Gene maps contrast an internal palindrome, whose bases covary with protein residues, with a noncoding copy a median of 51 nucleotides upstream, and two bars show that protein residues predict 0.78 of upstream bases in 227 genes, against 0.62 of permuted bases.](figures/ev-copies-chart.svg)

**Fig. 4.** Covariation between protein residues and the bases of internal (within-gene) palindromes partly extends to noncoding palindrome copies. The maps show how covariation seen in internal palindromes (left) was used to predict the bases of each upstream copy from the protein encoded beside it (right). These copies lie a median of 51 nucleotides (nt) from the start codon. Bars (bottom) show that, across 227 genes lacking an internal palindrome, the fraction predicted correctly was 0.78 for actual upstream bases, compared with 0.62 when the bases were permuted as a control.

**Limitations.** Agreement between residues and upstream bases could reflect common descent, because the control ignored gene relatedness. Helix residues did not predict noncoding palindrome bases in the KilA-N family or in one of two Bro-N groups.

- **Data:** GTDB R232 genomes (D1); Pfam domain models (D3)
- **Inputs:** A search of 38,484 genomes, one per genus, supplied the upstream copies, including those of the 227 tested genes.
- **Method:** Residue-to-base tables derived from internal palindromes were applied to each protein’s sequence. The predicted bases were compared with the copy upstream of its gene and, as a control, with permuted bases.
- **Outputs:** Prediction accuracy and distance to the start codon were recorded for the upstream copies.

### E4. AlphaFold models of five of the six families place the covarying residues on the predicted DNA-contacting face of a winged-helix fold.

The residues that covary with palindrome bases were identified from sequence alone, so their locations in the folded protein offer a separate test of DNA contact. As expected if they contact bases, most of these residues had few spatial neighbors in the models and were thus exposed: 25 of 36 had six or fewer neighbors, whereas the medians for all residues were 8–12 (Fig. 5b). In addition, the models of RhuM, ORF6N, DinD, Bro-N, and KilA-N resembled the winged-helix domain of the fungal regulator Mbp1 (Fig. 6). Earlier sequence analysis had predicted this fold for KilA-N and DNA binding for KilA-N and Bro-N [10]. In PCG2, a relative of Mbp1, this fold contacts DNA through its recognition helix and its wing. The covarying residues mapped to these same elements, at seven positions in the Mbp1 helix and one in the wing. The five families, although aligned separately, also shared one pattern of covariation: helix residues covaried with the inner part of each palindrome arm (base pairs 3–8 from the center), whereas wing residues covaried with the outer part (base pairs 10–13; Fig. 5a). This arrangement fits a dimer that places one subunit on each arm.

![In a proposed winged-helix dimer, seven helix positions covary with base pairs 3 to 8 of each palindrome arm and one wing position with base pairs 10 to 13, and a range plot shows that 25 of 36 covarying residues have six or fewer neighbors, against medians of 8 to 12 for all residues.](figures/ev-fold-chart.svg)

**Fig. 5.** AlphaFold models of five of six families place covarying residues, which change together with bases of the gene’s internal palindrome, on the predicted DNA-contacting face. (a) Seven recognition-helix positions covary with base pairs 3–8 from the palindrome center, and one wing position covaries with base pairs 10–13. This arrangement fits a dimer (dashed outlines), but binding has not been measured. (b) Residues with fewer spatial neighbors, counted within a half-sphere, are more exposed. Of 36 covarying residues, 25 have 0–6 neighbors, whereas the medians for all residues in the models (control) are 8–12.

![Predicted RhuM, ORF6N and Bro-N domains are each shown beside and superposed on the solved DNA-binding domain of yeast Mbp1, which they modestly resemble.](figures/ev-fold-structure.svg)

**Fig. 6.** Predicted RhuM, ORF6N and Bro-N domains resemble the DNA-binding domain of yeast Mbp1. The models (orange, AlphaFold DB A0A1Y1R9X8, A0A7Y3DSR4 and A0A7C1DV00, respectively) are superposed on the solved winged-helix domain of Mbp1 (gray, PDB 1BM8). In the same order, 84, 81 and 89 residues align, with root-mean-square deviations of 4.0, 3.2 and 3.0 Å. Unaligned parts are pale. The likeness is modest, with TM-scores of 0.42–0.53 normalized by the lengths of the predicted domains.

**Limitations.** Modest predicted resemblance to a DNA-binding fold does not establish palindrome binding, which has not been measured. The five winged-helix families appear related, so with the sixth family they give only two independent cases.

- **Data:** AlphaFold Database (D5); Protein Data Bank (D4)
- **Inputs:** The comparison used AlphaFold models of the RhuM, ORF6N, DinD, Bro-N, KilA-N, and DUF1016_N domains. The reference structures were Mbp1 (PDB 1BM8), Noc (PDB 6Y93), and the PCG2–DNA complex.
- **Method:** Domain models were superposed on Mbp1 or Noc, and a TM-score was calculated for each superposition. Covarying positions from direct coupling analysis were mapped onto Mbp1 and compared with the known DNA contacts of PCG2. The Noc comparison used a separate set of domain models. To estimate exposure, each residue’s neighbors were counted within a half-sphere, with the median of all residues as the baseline.
- **Outputs:** A TM-score was recorded for each family. For each covarying position, the exposure, the corresponding reference residue, and the associated base pair were recorded.

## Validation

_None._

## Follow-ups

*If thousands of bacterial and archaeal proteins bind DNA palindromes within their own genes…*

### Q1. Is YhcG an antiphage nuclease that reads its gene’s palindrome as a mark of self?

Mobile elements must survive the defenses they carry, and the simplest mark of self might be the defense gene. In *Salmonella*, the protein BstA blocks invading phages, but a short DNA sequence in its locus protects the prophage encoding BstA [4]. The palindrome might similarly restrain bacterial YhcG, a predicted nuclease related to restriction enzymes [11], sparing elements that multiply the site as they replicate. An answer could reveal a widespread defense whose protein and palindrome change together as invaders copy the mark.

### Q2. Do KilA-N and Bro-N domains bring ready-made self-repression to the new genes they join?

Domain shuffling makes new proteins, but it might also supply their regulation. KilA-N and Bro-N domains appear to be extensively shuffled in DNA viruses [10], and a palindrome inside a domain, unlike one upstream, would always move with that domain. The bacterial regulator C.Kpn2I binds inside its gene and stalls RNA polymerase [6], so a new fusion might likewise repress itself without needing a particular promoter. An answer could show whether such a portable brake permits fusions with enzymes that are costly when overproduced.

## Data sources

### D1. GTDB R232 genomes

Bacterial and archaeal genomes used for further counts of the palindrome

### D2. Example RhuM gene

*Krumholzibacteriota* genome whose RhuM gene carries a perfect 27-bp palindrome at codons 83–92

- [GCA_963674845.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963674845.2/)
- [CAXXKE010000005.1](https://www.ncbi.nlm.nih.gov/nuccore/CAXXKE010000005.1)

### D3. Pfam domain models

Profile models for RhuM, KilA-N, and DUF1016_N domains

- [PF13310](https://www.ebi.ac.uk/interpro/entry/pfam/PF13310/)

### D4. Protein Data Bank

Mbp1 winged-helix domain and Noc structures used for fold comparison

- [1bm8](https://www.rcsb.org/structure/1BM8)
- [6Y93](https://www.rcsb.org/structure/6Y93)

### D5. AlphaFold Database

Predicted protein structures searched with the RhuM domain model

### D6. Rfam 14.1

RNA family models searched at 240 sites for hairpins (no match)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [AF-A0A1Y1R9X8](https://alphafold.ebi.ac.uk/entry/A0A1Y1R9X8)

## References

1. Thoma et al. 2014, Frontiers in Microbiology. “The stability region of the *Streptomyces lividans* plasmid pIJ101 encodes a DNA-binding protein recognizing a highly conserved short palindromic sequence motif.” Found a conserved 12-bp palindrome (*sps*) within *spdA* coding regions of many *Streptomyces* plasmids; gel shifts showed pIJ101 SpdA2 bound *sps* in its own gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4170104/)
2. Projan et al. 1985, Molecular and General Genetics. “Comparative sequence and functional analysis of pT181 and pC221, cognate plasmid replicons from *Staphylococcus aureus*.” In the *Staphylococcus aureus* plasmids pT181 and pC221, the replication origin lay within the N-terminal part of the initiator’s coding sequence (RepC, RepD), and hybrid initiators suggested that each protein recognizes the divergent region within its own origin. [Link](https://doi.org/10.1007/BF00330758)
3. Weaver et al. 2009, Plasmid. “The replicons of Gram-positive bacteria: A family of broadly distributed but narrow host range plasmids.” Reviewed the RepA_N replicons of Gram-positive bacteria as a family of plasmids that are broadly distributed yet have narrow host ranges. [Link](https://doi.org/10.1016/j.plasmid.2008.11.004)
4. Owen et al. 2021, Cell Host & Microbe. “Prophages encode phage-defense systems with cognate self-immunity.” Prophage-encoded KilA-N-like BstA blocked exogenous phage DNA replication by abortive infection, while a cognate 63-bp DNA *aba* element within its own locus spared the resident prophage. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8585504/)
5. McPhillips et al. 2026, Nucleic Acids Research. “Stable inheritance of the *Streptomyces* linear plasmid SCP1 by dual ParABS partition systems.” ChIP-seq showed SCP1 ParB1 and ParB2 bind *parS* sites around their own operons, including sites inside *parB1* and *parB2*, with *parB1* essential for SCP1 stability. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13245405/)
6. Klimuk et al. 2018, Nucleic Acids Research. “Controller protein of restriction–modification system Kpn2I affects transcription of its gene by acting as a transcription elongation roadblock.” C.Kpn2I bound a site within its own coding region and stalled elongating RNA polymerase; among 285 homologs, 71 carried the motif near gene starts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6237814/)
7. Roy et al. 2002, Gene. “Evolution of DNA binding motifs and operators.” Found operator-like sequences in DNA encoding the DNA-binding motifs of DeoR, CytR, LRP, LuxR, and PurR (not seven others); proposed an ancestor with a site there. [Link](https://repository.ias.ac.in/43170/)
8. Retallack et al. 1993, Proceedings of the National Academy of Sciences. “A single-base-pair mutation changes the specificities of both a transcription activation protein and its binding site.” In phage P22, a single-base-pair mutation where the PRE -35 site overlaps the *c1* gene start altered both C1’s amino terminus and its target, switching activation specificity. [Link](https://pubmed.ncbi.nlm.nih.gov/8415741/)
9. Mikhailov et al. 2019, Nucleic Acids Research. “Coding palindromes in mitochondrial genes of Nematomorpha.” Horsehair worm mitochondrial genomes carried perfect inverted repeats up to 284 bp inside protein-coding genes, with both arms encoding conserved amino acids and repeat phases biased toward weaker protein constraint. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6649704/)
10. Iyer et al. 2002, Genome Biology. “Extensive domain shuffling in transcription regulators of DNA viruses and implications for the origin of fungal APSES transcription factors.” Computational analysis defined the KilA-N domain from poxvirus D6R/N1R proteins and the distinct Bro-N domain from baculoviral Bro proteins as DNA-binding domains, linking KilA-N to fungal APSES. [Link](https://doi.org/10.1186/gb-2002-3-3-research0012)
11. Kosinski et al. 2005, BMC Bioinformatics. “The PD-(D/E)XK superfamily revisited: identification of new members among proteins involved in DNA metabolism and functional predictions for domains of (hitherto) unknown function.” Sequence comparisons and modeling assigned YhcG, a protein of unknown function, to the PD-(D/E)XK nuclease superfamily, which was first identified in restriction enzymes. [Link](https://doi.org/10.1186/1471-2105-6-172)

## Related conjectures

- [301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes](../../02-gene-editors/301-candidate-repeat-binding-proteins-in-bacteria/conjecture.md)
- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)
- [176. Some archaeal Fic proteins may bind their own promoters through a small β-sheet domain](../../07-cellular-complexity/176-archaeal-sheet-domain/conjecture.md)
- [319. Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome](../../02-gene-editors/319-dna-recognition-by-hatm-transposases/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Thousands of bacterial and archaeal proteins may bind DNA palindromes within their own coding sequences (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/178

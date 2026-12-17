---
id: 70
title: "A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "Code and translation", "Marine", "RNA editing and modification", "Genetic code and translation", "Ribosomes", "Protists", "RNA biology", "Protist evolution", "C-to-U editing", "ribosomal RNA", "Euglenozoa", "uncultured Gaulosia-related euglenids, Bonaire mats", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Single-cell data"]
related: [40, 148, 250, 308]
version: 3
released_at: "2026-12-17T16:19:32Z"
source: "https://conjectures.claude.com/genome-gazing/70"
---

# 70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA

## Teaser

In microbial mats from Bonaire, this uncultured protist’s DNA mostly has C at these positions, yet its ribosomal RNA almost always shows U.

## Significance if true

Ribosomal RNAs (rRNAs) form the core of the ribosome, and those encoded in the nucleus are expected to be faithful copies of their genes. If the conjecture is correct, one sea-floor lineage of euglenids, a group of single-celled flagellates, would be an exception, converting many cytidines in these RNAs to uridines after transcription. Its ribosome assembly would thus include an RNA editing step. More generally, the rRNA genes used to classify an organism would not always predict the RNA in its ribosomes.

## Summary

C-to-U editing of rRNA is known in the mitochondria of the plant *Selaginella* [1] and of diplonemids [2], which are relatives of euglenids. Outside mitochondria, C-to-U changes have been reported at a few positions in tRNAs [3][4], 7SL RNA [5], and human precursor rRNA [6]. However, DNA and RNA reads from microbial mats in Bonaire now reveal about 90 positions at which the nuclear rRNA of one uncultured euglenid lineage differs from the corresponding DNA. In reads otherwise identical to one reference sequence, these positions were C in 96.1% of DNA base calls but U in 99.7% of RNA base calls (Fig. 1a, b). A wider scan found very few differences of other types, and some related lineages showed a similar bias toward C-to-U differences. The Bonaire lineage may thus transcribe its 18S and 28S rRNAs with C at these conserved positions and then edit the C to U (Fig. 1a).

![On the way from gene to ribosome, yeast copies T into U without editing, whereas a sea-floor euglenid has C in the gene but U in the rRNA, joined by a dashed step that edits cytidine to uridine, and bars show 96.1% C in DNA against 99.7% U in rRNA and 81 C-to-U differences against one each of two other types.](figures/figure.svg)

**Fig. 1.** A sea-floor euglenid may edit cytidine (C) to uridine (U) in nuclear ribosomal RNA (rRNA). (a) Yeast, a typical eukaryote, transcribes U from gene-encoded T, whereas the euglenid may transcribe C, which an unknown enzyme would convert to U. Euglenid 18S and 28S rRNAs differ from the DNA at about 90 conserved positions (4 drawn). Editing would restore the yeast base at 36 of 39 alignable 18S positions. Solid outlines mark observations, and dashed outlines mark proposed steps. (b) Bars pool base calls (n) at 92 candidate editing positions (91 covered in rRNA) from reads otherwise identical to one reference sequence. DNA calls were 96.1% C and 3.9% T, whereas rRNA calls were 0.3% C and 99.7% U. Because DNA and RNA came from different cells, T-encoding gene copies could still supply the U. (c) Of about 6,750 unselected positions scanned, 81 had C in DNA but U in rRNA. Other types of difference served as the control and comprised one U-to-C (T in DNA) and one A-to-G difference.

## Outcome

_None._

## Evidence

### E1. Metagenomes and metatranscriptomes of Bonaire microbial mats reveal about 90 rRNA positions at which one euglenid lineage has mostly C in DNA but U in RNA.

DNA and RNA were compared in exact-match fragments, which are identical to one reference rDNA unit except at 92 candidate editing positions (all but one in 18S and 28S). At these positions, 96.1% of 1,991 DNA base calls were C, whereas 99.7% of 164,666 RNA base calls were U (Fig. 2). A wider scan of about 6,750 unselected positions likewise found 81 C-to-U differences but only 1 U-to-C and 1 A-to-G difference (majority bases of at least 70% in both DNA and RNA, in fragments with at most one purine–pyrimidine mismatch, a filter that limits transversions; Fig. 1c). Several tests addressed whether the U simply comes from gene copies that encode T. First, such copies should yield DNA fragments that are all T at the candidate positions, yet none of the 221 exact-match DNA fragments spanning four or more positions was all T (Fig. 2). This result limits T-encoding copies to under 1.5% of exact-match DNA. Second, although exact matching combines different strains, the 28S RNA that could be traced to C-encoding strains still had U in 1,011 base calls and C in 4. Third, precursor rRNA that retained its 5′ spacer had U in 38 of 40 closely matching fragments, whereas the corresponding DNA almost always had C. The positions are conserved in the sense that yeast encodes T at 36 of the 39 alignable 18S positions, so U restores the usual base (Fig. 1a). These results favor editing and suggest that, at the few 5′-most 18S positions examined, U appears before the spacer is removed.

![A euglenid rRNA with U is drawn between its two possible sources, genes with C and a dashed T-encoding copy not found in 221 DNA fragments, beside bars showing C in 96.1% of 1,991 DNA base calls and U in 99.7% of 164,666 rRNA base calls.](figures/ev-rrna-chart.svg)

**Fig. 2.** One Bonaire euglenid lineage has mostly C in DNA but U in rRNA at 92 candidate editing positions. Left, five positions illustrate how U could arise from editing or from T-encoding gene copies. Right, bars pool base calls (n) from exact-match fragments, which match one reference rDNA unit except at candidate positions. Calls were 96.1% C in DNA and 99.7% U in rRNA (91 positions covered). The all-T DNA control tests for T-encoding copies, but none of 221 DNA fragments spanning four or more positions had T at every one. DNA and RNA came from different cells.

**Limitations.** The U could be transcribed from T-encoding gene copies, because DNA and RNA came from different cells. The share of RNA matching T-encoding strains, although minor, far exceeded those strains’ share of the DNA.

- **Data:** NCBI SRA sequencing runs; BioProject PRJNA1429302; Assembled rDNA reference
- **Inputs:** Project PRJNA1429302 provided 12 DNA runs (SRR37433709–14, 17, 28, 37–40) and 20 unstranded RNA runs (SRR37433715, 16, 18–27, 29–36). The reference rDNA unit was assembled from SRR37433739. The exact-match comparison used 9 DNA and 20 RNA runs, the wider scan used 7 DNA runs, and looser matching used all 12. The precursor comparison used 12 DNA and 10 RNA runs.
- **Method:** A custom program mapped both reads of each fragment with purine/pyrimidine seeds, retained exact matches, and removed duplicates (median DNA depth, 23-fold). The 92 positions included one in the spacer ITS1. Looser matching also allowed differences at the other candidate positions of this euglenid clade. RNA was traced to C-encoding strains through strain-specific 28S variants whose DNA fragments had C at the candidate positions (66 of 145 variants, 50 of them covered by RNA). Fragments with the 5′ spacer were selected by 31-mers, allowing at most 2% other differences. The limit without exact matching was calculated from 47 fragments of one spacer family. The random-primer control compared the bases read by the primers at 83 candidate positions with those at gene-encoded U. The subsample comprised 1% of mature RNA, and the held-out test chose positions in two mats and assessed them in the other two.
- **Outputs:** Counts of C and T (DNA) or C and U (RNA) at each position, the pattern of these bases along each fragment, and an upper limit on the frequency of T-encoding copies.

### E2. DNA and RNA reads from other sequencing projects show similar C-to-U differences in the rRNA of related lineages.

In a coral-dwelling relative of the Bonaire lineage, rRNA had U at 68 of 70 candidate positions. The DNA, by contrast, had a mixture of C and T across these positions, with C in half to three-quarters of reads. If this mixture included a strain that encodes T at every position, that strain could supply the U without editing. However, none of 79 DNA fragments spanning six or more positions was all T, whereas 15 of 17 such RNA fragments were all U (Fig. 3b). An all-T strain would therefore account for less than about 4% of DNA fragments. Across a wider range of related lineages, some encoded C and others T at a given position, even in the 18S gene, which is used to classify euglenids [7]. The number of C-to-U positions varied as well, from zero to about 100 per lineage in one analysis. Nevertheless, DNA and RNA differed mainly in the same direction as in Bonaire, with C-to-U outnumbering U-to-C differences in each of three pairs of near-identical sequences (Fig. 3a).

![Back-to-back bars show that three pairs of near-identical DNA and rRNA from related euglenids have 75, 63 and 10 C-to-U differences but only 9, 3 and 1 U-to-C differences, and bars below a dashed all-T strain that could supply the U show that a coral-dwelling relative has 0 of 79 DNA fragments all T and 15 of 17 rRNA fragments all U.](figures/ev-kin-chart.svg)

**Fig. 3.** Euglenids related to the Bonaire lineage show similar C-to-U differences (C in DNA, U in rRNA). (a) Three near-identical DNA and rRNA pairs have 75, 63, and 10 C-to-U positions versus 9, 3, and 1 in the reverse, U-to-C control. Pair 3 comes from a largely inconclusive analysis. (b) In a coral-dwelling relative, a strain encoding T at every candidate C-to-U position could supply U without editing. However, none of 79 DNA fragments (control) spanning six or more positions was all T, whereas 15 of 17 such rRNA fragments were all U. In both panels, DNA and rRNA could represent different strains.

**Limitations.** The apparent editing could reflect strain differences, because DNA and RNA were sampled separately. Public DNA sequences with T at candidate positions were at least one-third as common as those with C, versus under one-tenth expected.

- **Data:** NCBI SRA DNA runs; DDBJ DRA runs; SRA RNA-seq runs
- **Inputs:** The coral-dwelling lineage was examined in DNA runs SRR29432003, SRR25343838, SRR25343839, and DRR747072 and RNA runs SRR12012331, SRR16519947, SRR31924842, and SRR31924843, with additional reads from SRR28002475. Its 18S and 28S reference contigs were assembled from DRR551162. The DNA and RNA pairs were DRR551162 with SRR31924843, SRR29432014 with SRR31924842 (both RNA runs from PRJNA1207708), and SRR31357529 with SRR40286601.
- **Method:** Positions in the coral-dwelling lineage were selected where the reference had C but run SRR31924843 had at least 90% U, and reads from three RNA projects and three other DNA projects were counted post hoc. The search of public runs, specified in advance, counted index matches to k-mers of 25–31 nucleotides with either C or T at two or more C-to-U positions. Power for the test across projects was assessed in advance. In 13 deep-sea cores, DNA was paired where possible with an inferred cDNA library, which was expected to reach 99% T in 80% of the pairs.
- **Outputs:** Counts of C and T (DNA) or C and U (RNA) at each position, and C-to-U and U-to-C differences in each pair.

### E3. DNA and RNA reads from the Bonaire mats also show C-to-U differences outside rRNA, at 37 positions in one cluster of small nuclear RNA (snRNA) genes.

The reads were mapped to a gene cluster that encodes U1, U2, and U4, three snRNAs of the spliceosome. At the candidate positions in this cluster, 350 of 351 DNA base calls were C, but 361 of 364 RNA base calls were U (Fig. 4). A second analysis covered 30 positions, including some in another lineage’s U2 gene, and likewise found U in nearly all RNA base calls, whereas the RNA retained C at 97 other positions. Moreover, none of 55 DNA fragments spanning three or more positions had the all-T pattern expected from a T-encoding gene copy. To infer which organism carries the cluster, the cluster’s sequencing depth was followed across 12 mat samples, because the depths of sequences from one genome should rise and fall together. Of 49 rDNA segments compared, the spacers of the Bonaire lineage tracked the cluster most closely (Spearman’s rho 0.96). This correlation tentatively places the snRNA and rRNA differences in the same euglenid.

![A drawing shows C in the U1, U2 and U4 genes, U in the snRNAs and a dashed T-encoding copy that none of 55 DNA fragments matched (similar copies included, 30 positions), and columns flip from almost only C in DNA to almost only U in snRNA.](figures/ev-snrna-chart.svg)

**Fig. 4.** Preliminary data from Bonaire microbial mats show C-to-U differences in one small nuclear RNA (snRNA) gene cluster. The diagram shows 3 of 37 candidate positions. The control tests for the all-T pattern (dashed) expected from a T-encoding gene copy, but none of 55 DNA fragments spanning three or more positions had this pattern. Bars pool all 37 positions, where 350 of 351 DNA base calls were C and 361 of 364 snRNA base calls were U. The bars exclude closely similar gene copies, which could encode T and supply the U without editing. The 55 fragments, from a second analysis of 30 positions, include these copies.

**Limitations.** Closely similar gene copies could encode T and supply the U without editing. The cluster could belong to another lineage, because eight RNA runs containing the euglenid’s rRNA yielded none of the 14 expected snRNA fragments.

- **Data:** BioProject PRJNA1429302; SRA metagenomic DNA run
- **Inputs:** DNA and RNA runs came from the Bonaire project PRJNA1429302. Contigs with the U1, U2, and U4 genes were assembled from DNA run SRR37433738.
- **Method:** Bases were counted at each position after reads had been mapped to the snRNA genes with custom programs. The second analysis chose positions by a different rule and included closely similar gene copies. The DNA depth of the cluster was compared with that of each rDNA segment by Spearman correlation, and the link in RNA was tested in the eight runs that had not been used to define the positions.
- **Outputs:** Counts of C and T (DNA) or C and U (RNA) at each position, and the depth correlation for each rDNA segment.

### E4. Single-cell RNA-seq shows U at candidate rRNA positions in two related euglenid cells of unknown genotype, but searches did not identify a responsible enzyme or guide RNA.

A single-cell RNA-seq run from the coral *Oculina* captured two cells of a euglenid related to the Bonaire lineage. Their rRNA had U at all 47 candidate positions covered, without any C in 1,082 base calls. The cells also expressed DYW deaminases (about 20), which are potential editing enzymes but were not tested against rRNA. One deaminase of this type contributes to mitochondrial C-to-U editing in the related flagellate *Diplonema papillatum* and carries an array of RNA-binding pentatricopeptide repeats (PPRs) [8]. If such arrays selected positions for editing in euglenids, their predicted targets should match rRNA. However, the targets of 16 arrays from another related euglenid, *Gaulosia striata*, did not match rRNA better than those of shuffled arrays. Searches for antisense guide RNAs did not find a match either, so nuclear C-to-U editing remains a proposed mechanism.

**Limitations.** U in rRNA is not evidence of editing, because the cells’ unidentified DNA could simply encode T. The closest DNA from other projects had T about as often as C at the candidate positions.

- **Data:** 10x single-cell RNA-seq; Single-cell transcriptome SRA run
- **Inputs:** The two cells (about 0.83 and 0.86 million reads) came from the *Oculina* 10x single-cell run SRR29367137. The transcriptome of one picked *G. striata* cell came from SRR23304602.
- **Method:** The rRNA bases of each cell were counted, and 18S sequences were compared, with custom programs. After a search for the cells’ own DNA, bases at the candidate positions were counted in the closest DNA from other projects. PPR arrays and shuffled arrays were scored against rRNA, and guide RNAs were sought through antisense 12-mers and box C/D guide windows. The threshold for rejection was T at half or more of the positions read. It was specified in advance, as were the base-pairing and pseudouridine tests and the further predictions.
- **Outputs:** Counts of C and U in each cell’s rRNA, pairwise 18S identities, and PPR and guide matches relative to controls.

## Validation

_None._

## Follow-ups

*If a seafloor euglenid edits C to U at conserved positions in its nuclear rRNA…*

### Q1. Is nuclear editing confined to compartments like the nucleolus, away from the euglenid’s mRNAs?

Editing that restores conserved bases is known mostly from mitochondria and chloroplasts, and a nuclear exception could reveal why. Large nuclear transcriptomes may invite too many off-target edits [9]; in human cells, a plant mitochondrial editing factor altered over 900 unintended sites [10]. Confinement would suit the euglenid’s apparent targets (precursor rRNA and possibly spliceosomal RNAs), which other eukaryotes modify using nucleolar and Cajal body guide RNAs [11]. An answer could show whether nuclear compartments make editing tolerable by excluding mRNAs.

### Q2. Do some editing sites shield the rRNA genes from mobile introns that target conserved DNA?

Regulatory roles aside, restoring a base by editing seems no better than encoding it, unless the altered DNA is itself useful. Group I introns occupy conserved sites in slime mold rRNA genes [12], and some spread selfishly using DNA-cutting enzymes. Yeast can resist one such enzyme through target-site point mutations [13], and editing might let the euglenid carry protective T-to-C mutations without altering its ribosomes. Edits favoring intron targets over other conserved sites could show that editing, which may originate neutrally [14], can become a defense.

## Data sources

### D1. Bonaire mat runs

DNA and RNA sequencing runs of Bonaire microbial mats holding the *Gaulosia*-related lineage

- [PRJNA1429302](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429302)
- [SRR37433709](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433709)
- [SRR37433710](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433710)
- [SRR37433711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433711)
- [SRR37433712](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433712)
- [SRR37433713](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433713)
- [SRR37433714](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433714)
- [SRR37433717](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433717)
- [SRR37433728](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433728)
- [SRR37433737](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433737)
- [SRR37433738](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433738)
- [SRR37433739](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433739)
- [SRR37433740](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433740)
- [SRR37433715](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433715)
- [SRR37433716](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433716)
- [SRR37433718](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433718)
- [SRR37433719](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433719)
- [SRR37433720](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433720)
- [SRR37433721](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433721)
- [SRR37433722](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433722)
- [SRR37433723](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433723)
- [SRR37433724](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433724)
- [SRR37433725](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433725)
- [SRR37433726](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433726)
- [SRR37433727](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433727)
- [SRR37433729](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433729)
- [SRR37433730](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433730)
- [SRR37433731](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433731)
- [SRR37433732](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433732)
- [SRR37433733](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433733)
- [SRR37433734](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433734)
- [SRR37433735](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433735)
- [SRR37433736](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433736)

### D2. Coral-dwelling lineage runs

DNA and RNA runs of a coral-dwelling lineage related to the Bonaire euglenids

- [PRJNA995890](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA995890)
- [PRJNA1207708](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207708)
- [SRR29432003](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29432003)
- [SRR25343838](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343838)
- [SRR25343839](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343839)
- [DRR747072](https://www.ncbi.nlm.nih.gov/sra/?term=DRR747072)
- [SRR12012331](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12012331)
- [SRR16519947](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16519947)
- [SRR31924843](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924843)
- [SRR31924842](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924842)
- [SRR28002475](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28002475)
- [DRR551162](https://www.ncbi.nlm.nih.gov/sra/?term=DRR551162)

### D3. Outside DNA-RNA pairs

Near-identical DNA and RNA runs from different labs compared position by position

- [DRR551162](https://www.ncbi.nlm.nih.gov/sra/?term=DRR551162)
- [SRR31924843](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924843)
- [SRR31357529](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31357529)
- [SRR40286601](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40286601)
- [SRR29432014](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29432014)
- [SRR31924842](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31924842)

### D4. Coral single-cell run

*Oculina* coral 10x single-cell RNA run holding two cells of the clade

- [SRR29367137](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29367137)

### D5. *Gaulosia striata* cell

Single picked-cell transcriptome of *Gaulosia striata*

- [SRR23304602](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23304602)

## References

1. Hecht et al. 2011, Genome Biology and Evolution. “Extreme RNA Editing in Coding Islands and Abundant Microsatellites in Repeat Sequences of *Selaginella moellendorffii* Mitochondria: The Root of Frequent Plant mtDNA Recombination in Early Tracheophytes.” *Selaginella moellendorffii* mitochondria showed 13 C-to-U editing sites in the two rRNAs, alongside 2,139 C-to-U sites in mRNAs. [Link](https://doi.org/10.1093/gbe/evr027)
2. Valach et al. 2017, Scientific Reports. “Keeping it complicated: Mitochondrial genome plasticity across diplonemids.” Across four *Diplonema*/*Rhynchopus* species, mt-SSU rRNA underwent clustered C-to-U and A-to-I editing, leveling A+T content from a 16% to 7% cross-species difference. [Link](https://doi.org/10.1038/s41598-017-14286-z)
3. Randau et al. 2009, Science. “A Cytidine Deaminase Edits C to U in Transfer RNAs in Archaea.” In *Methanopyrus kandleri*, the tRNA-specific deaminase CDAT8 edited C to U at tRNA position 8, restoring the canonical U8 required for proper tRNA folding. [Link](https://doi.org/10.1126/science.1170123)
4. Rubio et al. 2007, Proceedings of the National Academy of Sciences. “An adenosine-to-inosine tRNA-editing enzyme that can perform C-to-U deamination of DNA.” RNAi knockdown of the *Trypanosoma brucei* tRNA deaminase reduced both C-to-U and A-to-I tRNA editing in vivo, and the enzyme deaminated cytidine in ssDNA in vitro. [Link](https://doi.org/10.1073/pnas.0702394104)
5. Ben-Shlomo et al. 1999, Journal of Biological Chemistry. “RNA Editing Associated with the Generation of Two Distinct Conformations of the Trypanosomatid *Leptomonas collosoma* 7SL RNA.” *Leptomonas collosoma* 7SL RNA had two conformers differing only at position 133, where apparent post-transcriptional C-to-U editing converted the gene-encoded C to U. [Link](https://doi.org/10.1074/jbc.274.36.25642)
6. McCool et al. 2024, PLoS Biology. “The cytidine deaminase APOBEC3A regulates nucleolar function to promote cell growth and ribosome biogenesis.” Nuclear RNA-seq of MCF10A cells detected nine C-to-U variant sites on 47S pre-rRNA at 0.34–23.39%, five reduced modestly by APOBEC3A depletion. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11257408/)
7. Cavalier-Smith 2016, European Journal of Protistology. “Higher classification and phylogeny of Euglenozoa.” Revised euglenozoan higher classification into three subphyla with many new euglenoid taxa, supported by the first site-heterogeneous 18S rDNA trees. [Link](https://doi.org/10.1016/j.ejop.2016.09.003)
8. Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” In *Diplonema papillatum*, silencing the sole PPR-DYW protein PPRD1 or its partner DAPX1 reduced C-to-U and A-to-I editing across 110 mitochondrial sites. [Link](https://doi.org/10.64898/2026.09.04.749523)
9. Sloan 2025, Journal of Evolutionary Biology. “Can transcriptome size and off-target effects explain the contrasting evolution of mitochondrial vs nuclear RNA editing?” A perspective proposed that efficient targeting and low off-target risk let restorative editing emerge repeatedly in mitochondria, by routes not feasible in larger nuclear transcriptomes. [Link](https://doi.org/10.1093/jeb/voaf042)
10. Lesch et al. 2022, Nucleic Acids Research. “Plant mitochondrial RNA editing factors can perform targeted C-to-U editing of nuclear transcripts in human cells.” In human cells, the plant mitochondrial C-to-U editing factor PPR56 edited its co-transcribed native target and more than 900 off-target sites. [Link](https://doi.org/10.1093/nar/gkac752)
11. Deryusheva et al. 2021, RNA. “SnoRNA guide activities: real and ambiguous.” A study in yeast and vertebrate cells described eukaryotic rRNAs and spliceosomal snRNAs as heavily modified, with small nucleolar and Cajal body-specific RNAs serving as guides. [Link](https://doi.org/10.1261/rna.078916.121)
12. Furulund et al. 2021, Non-Coding RNA. “A Phylogenetic Approach to Structural Variation in Organization of Nuclear Group I Introns and Their Ribozymes.” A study of myxomycete slime molds noted that nuclear group I introns interrupt rRNA genes at conserved sites, and found homing endonuclease genes in some introns. [Link](https://doi.org/10.3390/ncrna7030043)
13. Muscarella and Vogt 1993, Molecular and Cellular Biology. “A Mobile Group I Intron from Physarum polycephalum can Insert Itself and Induce Point Mutations in the Nuclear Ribosomal DNA of Saccharomyces cerevisiae.” Expressing a mobile *Physarum polycephalum* intron killed *Saccharomyces cerevisiae* by breaking its rDNA, but some resistant survivors carried point mutations at the cleavage site, apparently in every repeat. [Link](https://doi.org/10.1128/mcb.13.2.1023)
14. Gray 2012, Biochemistry. “Evolutionary Origin of RNA Editing.” A review proposed that editing systems originate by constructive neutral evolution, with the machinery in place before it is needed and then allowing otherwise harmful mutations to persist. [Link](https://doi.org/10.1021/bi300419r)

## Related conjectures

- [40. RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton](../../04-central-dogma/040-proposed-rna-editing-in-relic-nuclei/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)
- [250. Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing](../../03-splicing/250-stop-codon-editing-in-radiolarians/conjecture.md)
- [308. Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines](../../03-splicing/308-densely-altered-sea-floor-rna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/70

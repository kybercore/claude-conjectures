---
id: 140
title: "Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Genome rearrangement", "Mobile elements", "RNA-guided systems", "CRISPR", "Mobile genetic elements", "Retroelements", "Recombination", "Microbial genomics", "Molecular evolution", "CRISPR adaptation", "Reverse transcriptase", "Cas1 integrase", "Uncultured Acidobacteriota and Myxococcota bacteria from metagenomes", "Microbes", "Genes and RNA", "Evolution", "Proteins", "Genomes", "DNA reads", "Protein databases"]
related: [7, 225, 110, 243]
version: 1
released_at: "2026-12-17T16:20:22Z"
source: "https://conjectures.claude.com/genome-gazing/140"
---

# 140. Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites

## Teaser

In metagenomes, this module lacks nearby CRISPR effector genes but sometimes lies beside repeats that flank a single gene rather than a short spacer.

## Significance if true

In bacterial CRISPR immunity, the Cas1–Cas2 integrase records infections by inserting short foreign sequences, called spacers, between the repeats of an array. Some Cas1 proteins perform this task while fused to a reverse transcriptase. If the conjecture is correct, one rare clade of these fusions, acting alone or with recombinases, would insert whole genes between repeats that resemble recombination sites. Enzymes known for building immune memory could thus also move genes in some bacteria.

## Summary

CRISPR-associated reverse transcriptases (RTs) are usually encoded beside a CRISPR array [1], to which RT–Cas1 fusions can add short spacers [2][3]. However, at least four RT–Cas1 loci on single contigs had neither arrays nor effectors listed [1]. Cas1 also occurs in transposon-like elements called casposons [4], and the Cas1 of one casposon can insert much longer DNA in vitro [5]. Metagenomic contigs now show that a rare RT–Cas1 clade from uncultured Acidobacteriota and Myxococcota retains its catalytic motifs but, like its sister clade, lacks the usual CRISPR neighbors. None of 30 loci in the rare clade had an effector gene nearby, and none of the 14 that could be assessed for arrays had an array. Instead, some loci carried a site that resembles *dif*, the chromosomal target of Xer recombinases. Much as CRISPR repeats flank spacers, direct repeats of this site flanked a total of 13 inserts, each containing a single gene. The clade’s RT–Cas1–Cas2 module may therefore insert single genes between *dif*-like sites, alone or with Xer recombinases (Fig. 1a).

![Ordinary RT–Cas1–Cas2 inserts short spacers between CRISPR repeats, whereas a rare clade may insert a single gene between two dif-like sites upstream of RT–Cas1, alone or with Xer recombinases, and bars show that the rare clade lacks CRISPR neighbors but carries the site in 12 of 35 gene groups.](figures/figure.svg)

**Fig. 1.** A rare reverse transcriptase (RT)–Cas1–Cas2 module may insert single genes between sites resembling *dif*, the chromosomal target of Xer recombinases. (a) Gene maps compare ordinary RT–Cas1 loci (distant relatives serving as controls) with rare-clade loci, whose Cas2 is predicted. Ordinary modules insert short spacers between CRISPR repeats, whereas the rare module may insert genes (13 inserts found) between *dif*-like sites (triangles) upstream of RT–Cas1, alone or with Xer recombinases. Solid lines mark observed features, and dashed lines mark proposed ones. (b) CRISPR neighbors (effector genes or spacer arrays) occurred at 80 of 99 ordinary loci, 0 of 30 rare-clade loci (14 assessable for arrays), and 0 of 54 sister-clade loci. The dashed bar shows that, based on ordinary loci trimmed to matching flank lengths, about 12 rare-clade loci were expected to have neighbors if loci are independent. (c) The *dif*-like site occurred at 0 of 93 ordinary loci and in 12 of 35 rare-clade gene groups (sets of related RT–Cas1 genes).

## Outcome

_None._

## Evidence

### E1. Metagenomic contigs did not show CRISPR effector genes beside any of 30 loci of a rare RT–Cas1 clade, or spacer arrays beside the 14 that could be assessed for them.

CRISPR neighbors, meaning effector genes or spacer arrays, were present at 80 of 99 ordinary RT–Cas1 loci (distant relatives that served as controls; Fig. 1b). In the DNA flanking the rare clade’s RT–Cas1 and Cas2 genes, by contrast, even a permissive search did not find any effector gene, and arrays were not found at any locus whose assembly could reveal them (the other 16 loci came from Logan, an assembly collection that did not show arrays even at 219 ordinary loci; Fig. 2a). Two further analyses tested whether contig breaks could account for these missing neighbors. First, because short-read assemblies break at arrays, raw reads were examined at the ends of contigs. These reads contained array-like repeats at six of nine ordinary loci, but not at any of nine rare-clade loci (one-sided Fisher *P* ≈ 0.005; Fig. 2b). Second, the 99 ordinary loci were trimmed to the flank lengths available for the rare clade. If rare-clade loci had neighbors as often as these trimmed loci, about 12 of the 30 should still have had a neighbor (*P* = 3.9 × 10⁻⁹ for finding none, assuming independent loci; Fig. 1b). Counting each cluster of related loci only once lowered this expectation to 3.9 loci, but the absence remained significant (*P* = 0.0019).

![Gene maps show effector genes or a spacer array at 80 of 99 ordinary RT–Cas1 loci but effector genes at 0 of 30 and arrays at 0 of 14 rare-clade loci, and bars show array-like repeats in raw reads at contig ends for 6 of 9 ordinary loci against 0 of 9 rare-clade loci.](figures/ev-neighbours-chart.svg)

**Fig. 2.** CRISPR neighbors (effector genes or spacer arrays) were not found beside a rare reverse transcriptase (RT)–Cas1 clade in metagenomic contigs. (a) Gene maps compare neighbors at ordinary loci (distant relatives serving as controls) and rare-clade loci. Only 14 of the 30 rare-clade loci had assemblies that could reveal arrays. (b) Because arrays can break short-read assemblies, raw reads were examined at contig ends. Bars show that these reads contained array-like repeats at 6 of 9 ordinary loci and 0 of 9 rare-clade loci.

**Limitations.** Missing neighbors do not rule out a CRISPR role, because the rare clade could still add spacers to distant arrays. The absence is not unique, as all 54 sister-clade loci also lack CRISPR neighbors.

- **Data:** NCBI, ENA, JGI; Logan assembled contigs; GTDB release 232 (D6)
- **Inputs:** 85 rare-clade loci from NCBI, ENA, JGI, and Logan contigs, which yielded 30 loci with at least 300 amino acids of RT–Cas1. Controls were 219 ordinary loci from Logan and 99 from 89 genomes in the Genome Taxonomy Database (GTDB), including one genome (GCA_964489685.1) of the wider clade formed by the rare clade and its sister. The raw-read comparison used 9 of 19 rare-clade loci that lie within 3 kb of a contig end and had a sequencing run at hand (18 of them among the 27 of 30 loci that lie that close).
- **Method:** Loci were merged at 95% RT–Cas1 identity, and up to 10 kb was searched on each side. A custom program called arrays as three or more repeats (23–50 nt, at least 85% identical) separated by dissimilar spacers (18–60 nt). Effectors were sought with HMMER and Pfam profiles, at gathering thresholds and permissively (E < 0.001). Expected counts summed, across rare-clade loci, the fraction of trimmed ordinary loci with a neighbor. This expected-count rule was fixed after hosts were searched but before flanks were examined. Scoring Logan loci only for effectors was exploratory, as was the raw-read comparison, which used the terminal 25 nt of contigs.
- **Outputs:** Effector genes and spacer arrays at each locus, expected neighbor counts for four sets of loci, and array-like repeats at contig ends.

### E2. DNA sequences beside some of the clade’s loci instead contain a *dif*-like site, two copies of which can flank a single gene.

The DNA within 5 kb of the rare clade’s RT–Cas1 genes contained a recurring 37-nt site that resembles *dif*, the chromosomal target of Xer recombinases. This site occurred in 12 of the clade’s 35 gene groups (sets of related RT–Cas1 genes, fragments included), but was not found at any of 93 ordinary RT–Cas1 loci (Fig. 1c). In five groups (one of them outside the 35), direct repeats of the site flanked a total of 13 inserts, each containing a single gene. At 481–1,376 nt, these inserts were far longer than CRISPR spacers. The site also occurred empty, without an insert, in four groups, and raw reads showed the empty and filled forms together in 3 of 13 groups examined. Such coexistence was not seen at any of 45 control sites (weaker matches to the site elsewhere). Only one host genome, assembled from long reads, was found to contain both an insert and its parent gene (the matching gene elsewhere in the genome). In this long-read host, two exact repeats beside the RT–Cas1–Cas2 module flank a whole host gene, and this insert shares 488 identical nucleotides with its parent gene, 317 kb away. This arrangement is consistent with the insertion of single genes by the module, alone or with Xer recombinases (Fig. 1a).

**Limitations.** Xer recombinases alone could have made the inserts, because Xer-family enzymes are linked to known gene cassettes [6]. The site also occurs in many hosts of ordinary RT–Cas1 and flanks single genes in two genera without the module.

- **Data:** Host genome assemblies (D1); LBMAG42 module contig (D3)
- **Inputs:** DNA flanking 35 rare-clade gene groups, 37 sister-clade groups, and 93 ordinary loci, and 64 kb around the module of the host LBMAG42 (contig BJHF01000017.1). Whole-genome searches covered the long-read host (GCA_963815655.1), 89 ordinary hosts, and 9,697 Acidobacteriota and Myxococcota. Raw reads were examined for the long-read host, 13 other rare-clade groups, and 45 weaker matches to the site.
- **Method:** Flanking DNA was searched for direct repeat pairs (30–60 nt, at least 90% identical, within 4 kb). The search for the 37-nt site was exploratory and omitted each group’s own copy when that group was scored. Resemblance of the long-read host’s 36-nt repeats to *dif* was judged by eye, and its insert was compared with the rest of its genome. The repeat-pair count, the test of whether the sister clade shares the site, the expected pattern of insert ends, and a raw-read test of eight selected groups were specified in advance. Searches for other dif-like direct repeats in the sister clade were exploratory.
- **Outputs:** Repeat pairs and insert lengths at each locus, empty and filled *dif*-like sites in each gene group, and the position and identity of the parent gene in the long-read host.

### E3. Protein alignments show that the clade retains its RT and Cas1 catalytic motifs, and predicted structures suggest a short Cas2 and a pseudo-ATPase domain.

Pfam profiles identified both an RT and a Cas1 domain in the 1,173-amino-acid fusion protein of one rare-clade host (LBMAG42). Across the clade, the fusion proteins are as little as 36% identical, yet nearly all retain the RT motif YADD and the catalytic residues of Cas1 wherever their sequences cover these positions. Such conservation suggests that both active sites remain under constraint in these proteins. In addition, at about ten examined loci, the fusion gene overlaps a short reading frame whose product is predicted to fold like Cas2 and the related protein VapD (AlphaFold2, pLDDT 92.8; Fig. 3). The clade’s module thus appears to share three of its parts (RT, Cas1, and Cas2) with a previously characterized CRISPR integrase, the Cas6–RT–Cas1–Cas2 complex [7]. In place of Cas6, however, the fusion has an N-terminal domain whose sequence is rare, matching only 9 of 1.84 billion protein cluster representatives. This domain is closest in predicted fold to the ATPases VirB4 and HerA (DALI Z = 11.0 and 10.6). Because its ATP-binding motifs are altered (arginine replaces the Walker A lysine, and Walker B is degenerate), the domain is inferred to be a pseudo-ATPase.

![The predicted structure of a short protein is shown beside and superposed on solved Cas2 and VapD structures, matching their folds with TM-scores of 0.76 and 0.67.](figures/ev-fold-structure.svg)

**Fig. 3.** The short protein is predicted to fold like Cas2 and the related VapD. Its 78-residue model (orange, AlphaFold DB A0A4P5VZU1, mean pLDDT 81) is superposed on Cas2 (gray, PDB 7KFT chain B) and the VapD D7N mutant (gray, PDB 6ZI1 chain AAA). Respectively, 73 and 70 residues align, with TM-scores of 0.76 and 0.67 normalized by the model’s length and 0.64 each by the solved lengths. Parts that are unaligned or more than 8 Å apart are pale. The shared fold is a common one.

**Limitations.** The predicted Cas2 could reflect CRISPR-like integration into a distant array, because CRISPR integrases include this subunit. Integration by the characterized Cas6–RT–Cas1–Cas2 complex declined in vitro once substrates exceeded 55 nt, far below gene length [7].

- **Data:** Protein Data Bank structures; Protein cluster representatives; LBMAG42 fusion protein
- **Inputs:** The LBMAG42 fusion protein (GDX79842.1), 11 aligned members of the rare clade, 29 related Cas2 sequences, 1.84 billion protein cluster representatives, and Protein Data Bank structures, including 7KFT.
- **Method:** Domains were assigned with Pfam, NCBIfam, and PADLOC profiles, and a profile of the N-terminal domain (about residues 20–400) was searched against the cluster representatives. AlphaFold2 models of this domain and of Cas2 (78 amino acids in LBMAG42) were compared with known structures using Foldseek, and the N-terminal model was also compared using DALI. Alignments were inspected for the Walker motifs, YADD, and the catalytic residues of Cas1 (E of EGRAG, and D and E of FDLIEPFR).
- **Outputs:** Domain boundaries, conservation of each motif across the aligned members, and the confidence and structural matches of each model.

### E4. Genome-wide searches leave open whether the clade uses distant arrays: one near-complete host genome lacks arrays and effectors, but three other hosts encode effectors.

Even without CRISPR neighbors, the RT–Cas1–Cas2 module could work in trans with a type III CRISPR system encoded elsewhere, as proposed for other such modules [8]. The clade’s hosts, which are uncultured Acidobacteriota and Myxococcota, should then carry both an array and type III effector genes. This combination occurred in 67 of 89 hosts of ordinary RT–Cas1 (including 12 of 12 genomes with at most 10 contigs and 37 of 55 with over 100 contigs), but not in any of the three rare-clade hosts compared with them (Fig. 4b). One of the three has an intact module in a near-complete genome assembled from long reads. No array, effector gene, or other Cas1 was found in this long-read host, although arrays are also rare in its relatives (1 of 20 genomes). Nor was an array found in the other two hosts, whose assemblies are fragmented, but both carry type III genes on short contigs, as well as another Cas1 (whole or partial; Fig. 4a). In one of these two hosts, only about the first 150 codons of RT–Cas1 are assembled (without this host, 1 of 2 compared hosts carries type III genes). Outside this comparison, however, a fourth host with a near-complete genome does carry an array (type I), which lies with effector genes and another Cas1–Cas2 on a different contig from the module (Fig. 4a).

![A grid shows no effector genes or array found in near-complete host 1, type III genes but no array in fragmented hosts 2 and 3, and effector genes with a type I array in near-complete host 4, while bars show both type III genes and an array in 67 of 89 ordinary RT–Cas1 hosts and 0 of 3 compared rare-clade hosts.](figures/ev-hosts-chart.svg)

**Fig. 4.** Genome-wide searches leave open whether a rare reverse transcriptase (RT)–Cas1 clade uses distant CRISPR arrays. (a) Effector genes and spacer arrays are shown for four host genomes. Fragmented assemblies could miss arrays, and RT–Cas1 is only partly assembled in host 3. (b) Type III effector genes and an array occurred together in 67 of 89 control genomes (75%), which encode ordinary (CRISPR-associated) RT–Cas1, and in 0 of 3 rare-clade hosts. This comparison excluded host 4 and missed the 0.01 significance threshold (*P* = 0.018).

**Limitations.** The module could still use distant arrays that were missed in fragmented assemblies. Sister-clade evidence favors this possibility: 82% of those hosts carry arrays or type III genes elsewhere, versus 47% of matched relatives.

- **Data:** Host genome assemblies (D1); Newer host assembly (D2); GTDB release 232 (D6)
- **Inputs:** The three compared hosts were GCA_963815655.1 (long reads, 97.6% complete, two contigs), GCA_014191855.1 (LBMAG42, 329 contigs), and GCA_964492355.1 (1,004 contigs). Additional hosts were GCA_964766165.1 (type I array), GCA_964355155.1 (about 69% complete), and GCA_964476845.1 (apparently broken module). Controls were 89 of the 357 hosts of ordinary RT–Cas1 in GTDB, and 60 relatives without the module from the same genus, family, or order as a rare-clade host.
- **Method:** The compared hosts (each at least 80% complete) and the controls were searched with a custom array program and with Pfam profiles at gathering thresholds. An array required at least four repeats, or three that were at least 95% identical, and one low-complexity call in the long-read host was excluded. A type III call required Cas10, or at least two Cas7/RAMP genes within ten genes. Groups were compared with one-sided Fisher tests, and the comparison with ordinary hosts was specified in advance (*P* < 0.01, at least four species). The type I host was searched with 127 CRISPR Pfam profiles and a custom array program.
- **Outputs:** Spacer arrays, effector genes and additional Cas1–Cas2 genes in each genome.

## Validation

_None._

## Follow-ups

*If a rare reverse transcriptase–Cas1–Cas2 module inserts single genes between dif-like sites…*

### Q1. Does the module copy messenger RNAs, so that bacteria duplicate the genes they express most?

Gene duplication is usually an accident, but some bacteria may have an enzyme for it. A reverse transcriptase–Cas1 fusion in *Marinomonas mediterranea* acquires CRISPR spacers from RNA [2], so the module’s inserts, one of which duplicates a host gene, may also begin as RNA. Abundant transcripts might then be copied most often, much as mouse genes more active in reproductive tissues tend to leave more RNA-derived copies [9]. An answer could show whether the environment, through gene expression, steers which bacterial genes gain copies.

### Q2. Does the module turn ordinary genes into mobile cassettes that spread to other bacteria?

Bacteria trade many genes as cassettes flanked by recombination sites, yet how genes first gain those sites is unclear. One model, proposed for bacterial integrons, involves a reverse transcriptase [10], as does this module. The genes it inserts might be ready to move, because Xer recombinases can excise DNA between directly repeated *dif* sites [11] in *Escherichia coli* and integrate some mobile elements [12] into bacterial genomes. The answer could show whether a rare enzyme makes cassettes that common recombinases help spread.

## Data sources

### D1. Host genome assemblies

Near-complete Acidobacteriota host and fragmented host LBMAG42 carrying the module, and a fragmented genome (GCA_964492355.1) with only the start of RT–Cas1, cut at a contig end

- [GCA_963815655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963815655.1/)
- [GCA_014191855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014191855.1/)
- [GCA_964492355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964492355.1/)

### D2. Newer host assembly

Near-complete host with a type I array and effectors on another contig

- [GCA_964766165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964766165.1/)

### D3. LBMAG42 module contig

Contig and proteins of the fusion gene and its neighbors in a Myxococcota genome

- [BJHF01000017.1](https://www.ncbi.nlm.nih.gov/nuccore/BJHF01000017.1)
- [GDX79842.1](https://www.ncbi.nlm.nih.gov/protein/GDX79842.1)
- [GDX79840.1](https://www.ncbi.nlm.nih.gov/protein/GDX79840.1)

### D4. Soil metagenome project

Soil samples, one containing the module on a 457-kb contig

- [PRJEB58634](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB58634)

### D5. Array-caller control genome

*Marinomonas mediterranea* MMB-1, with known arrays and type III-B genes

- [GCF_000192865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000192865.1/)

### D6. GTDB release 232

Representative genomes, taxonomy and completeness of hosts and comparison sets

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [7KFT](https://www.rcsb.org/structure/7KFT)
- [6ZI1](https://www.rcsb.org/structure/6ZI1)
- [AF-A0A4P5VZU1](https://alphafold.ebi.ac.uk/entry/A0A4P5VZU1)

### D8. Genomes and metagenomes behind the counts

| Data | Accessions |
|---|---|
| Near-complete host genome in two contigs, carrying the RT-Cas1 gene | GCA_963815655.1 CAWFHK010000001.1:3107680-3111238 |
| Two fragmented host genomes carrying type III CRISPR genes | GCA_014191855.1 BJHF01000017.1:58017-61538 minus (GDX79842.1), GCA_964492355.1 |
| The 30 RT-Cas1 loci, one representative sequence contig each | GCA_963815655.1 CAWFHK010000001.1 3109220-3111241+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR13958303 contig 6601 36665-40225+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | GCA_014191855.1 BJHF01000017.1 58017-61538- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300045005 Ga0438299_002044 14637-16955+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300003315 P22013IDBA_10001398 79-3144- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300025826 Ga0210033_1002688 3550-7116+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR34943919 contig 13981 8276-11842- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR30681691 contig 93062 6157-9567- |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ930065 ERR2281800.PRJEB17505.256318_metagenome.k127_40684 4651-8193- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR15669520 contig 68948 6438-9890- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR21903018 contig 17465 5253-8783+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR29457796 contig 127815 3893-5725- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR32456828 contig 15699 4706-8185- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR24858483 contig 11795 500-2527- |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ930062 ERR2281799.PRJEB17505.256318_metagenome.k127_38467 2464-6003- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300037046 Ga0377237_016337 151-3171+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ24794656 NODE_56265_length_8323_cov_4.062046 2922-6479+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR28842990 contig 84322 1825-5385- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR29887050 contig 13663 241-1446- |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR28285590 contig 107545 2043-3959+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERZ28593947 LIAN20-1_SAMN11649398_METAG-scaffold_7645 1475-4951+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR29076162 contig 115400 1323-4940- |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERR4998647 contig 582625 490-1641+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | SRR15461227 contig 1312971 690-1592+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300008007 Ga0100386_10108220 20-1042+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | ERR14790946 contig 130637 339-1346+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | DRR493918 contig 263492 494-3736- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300056725 Ga0438324_044988 435-2495- |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300037755 Ga0395776_0506438 84-1034+ |
| The 30 RT-Cas1 loci, one representative sequence contig each | 3300048839 Ga0498923_0086805 179-3241- |
| Sister-clade host genomes (52; the host comparison counted 49) | GCA_002414905.1, GCA_003164255.1, GCA_004321915.1, GCA_011390535.1, GCA_016703945.1, GCA_020048895.1, GCA_020445315.1, GCA_021783935.1, GCA_021802685.1, GCA_021811105.1, GCA_021831685.1, GCA_022711315.1, GCA_023230485.1, GCA_023381615.1, GCA_024276595.1, GCA_026393895.1, GCA_030655515.1, GCA_031367325.1, GCA_031392945.1, GCA_031395015.1, GCA_034005005.1, GCA_036733965.1, GCA_039809605.1, GCA_041946865.1, GCA_043772355.1, GCA_043776215.1, GCA_046160545.1, GCA_049509315.1, GCA_049653085.1, GCA_050012095.1, GCA_903906695.1, GCA_903920695.1, GCA_903924465.1, GCA_903927495.1, GCA_937936675.1, GCA_963696015.1, GCA_963767315.1, GCA_963844495.1, GCA_963851345.1, GCA_964244245.1, GCA_964360125.1, GCA_964447205.1, GCA_964447405.1, GCA_964488865.1, GCA_964510335.1, GCA_964569855.1, GCA_964577445.1, GCA_964593355.1, GCA_964602505.1, GCA_964608995.1, GCF_030689685.1, GCF_041916345.1 |
| Host genomes of ordinary RT–Cas1 modules | GCA_002367355.1, GCA_002382065.1, GCA_002748505.1, GCA_002748755.1, GCA_002774355.1, GCA_002779995.1, GCA_002791545.1, GCA_002898555.1, GCA_003142915.1, GCA_003694325.1, GCA_011051565.1, GCA_013152795.1, GCA_015484555.1, GCA_016938735.1, GCA_018268715.1, GCA_018818065.1, GCA_018830135.1, GCA_018902755.1, GCA_020073365.1, GCA_020200155.1, GCA_020446045.1, GCA_020721745.1, GCA_021646465.1, GCA_021774735.1, GCA_021824625.1, GCA_022360445.1, GCA_022758985.1, GCA_022759035.1, GCA_024709165.1, GCA_026992735.1, GCA_027065125.1, GCA_027083445.1, GCA_028599115.1, GCA_030685015.1, GCA_030826915.1, GCA_031976395.1, GCA_032595685.2, GCA_032654645.1, GCA_034931985.1, GCA_035294925.1, GCA_035380245.1, GCA_036522835.1, GCA_037127995.1, GCA_038207515.1, GCA_038230535.1, GCA_040755055.1, GCA_040882465.1, GCA_041477005.1, GCA_041694215.1, GCA_045864815.1, GCA_046597185.1, GCA_049974825.1, GCA_050117315.1 |
| Host genomes of ordinary RT–Cas1 modules | GCA_902727995.1, GCA_903857165.1, GCA_903881085.1, GCA_903893785.1, GCA_903953895.1, GCA_963674735.2, GCA_963834015.1, GCA_964464205.1, GCA_964471975.1, GCA_964487155.1, GCA_964489685.1, GCA_964513695.1, GCA_964561825.1, GCA_964572405.1, GCA_964606405.1, GCA_964636395.1, GCA_964650375.1, GCA_965219665.1, GCA_965363745.1, GCA_965656875.1, GCF_000192865.1, GCF_002155915.1, GCF_002813775.1, GCF_009601025.1, GCF_009720755.1, GCF_017901155.1, GCF_023734135.1, GCF_028689295.1, GCF_036860695.1, GCF_041738855.1, GCF_041915215.1, GCF_048571135.1, GCF_049844595.1, GCF_050053475.1, GCF_051930985.1, GCF_965225885.1 |
| Relatives of the hosts without the module | GCA_002433485.1, GCA_002724675.1, GCA_005776735.1, GCA_005778355.1, GCA_016875315.1, GCA_016875435.1, GCA_023150875.1, GCA_023954745.1, GCA_024229515.1, GCA_030685065.1, GCA_031360505.1, GCA_031370065.1, GCA_033853815.1, GCA_035263845.1, GCA_035500755.1, GCA_035602095.1, GCA_036271035.1, GCA_038224325.1, GCA_039800105.1, GCA_039933215.1, GCA_043750895.1, GCA_046726795.1, GCA_046728075.1, GCA_049273755.1, GCA_903844155.1, GCA_903875225.1, GCA_903885375.1, GCA_903921785.1, GCA_903959175.1, GCA_937891735.1, GCA_943328795.2, GCA_945861635.1, GCA_945862325.1, GCA_947445035.1, GCA_947484175.1, GCA_947486185.1, GCA_947490345.1, GCA_963738945.1, GCA_963741435.1, GCA_963763535.1, GCA_963764025.1, GCA_963805495.1, GCA_963815865.1, GCA_963823185.1, GCA_963837495.1, GCA_964344575.1, GCA_964359125.1, GCA_964416435.1, GCA_964425605.1, GCA_964426935.1, GCA_964436045.1, GCA_964490445.1, GCA_964493735.1 |
| Relatives of the hosts without the module | GCA_964504165.1, GCA_964512225.1, GCA_964512375.1, GCA_964558555.1, GCA_964584075.1, GCA_964596025.1, GCA_964620495.1 |

## References

1. Toro et al. 2017, Scientific Reports. “The Reverse Transcriptases Associated with CRISPR-Cas Systems.” Phylogenetic analysis of 118 CRISPR-associated RTs found arrays usually within 1 kb of the RT gene, and two uncultured archaeal RTs apparently lacking arrays or *cas* genes. [Link](https://doi.org/10.1038/s41598-017-07828-y)
2. Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a type III RT–Cas1 fusion acquired RNA spacers in vivo in an RT-dependent manner, and with Cas2 ligated RNA into the array in vitro. [Link](https://doi.org/10.1126/science.aad4234)
3. Mohr et al. 2024, Science Advances. “Mechanisms used for cDNA synthesis and site-specific integration of RNA into DNA genomes by a reverse transcriptase–Cas1 fusion protein.” *Marinomonas mediterranea* RT–Cas1 with Cas2 added short 3′ DNA tails, preferentially of A residues, to RNA protospacers, enabling their direct integration into CRISPR arrays. [Link](https://doi.org/10.1126/sciadv.adk8791)
4. Krupovic et al. 2014, BMC Biology. “Casposons: a new superfamily of self-synthesizing DNA transposons at the origin of prokaryotic CRISPR-Cas immunity.” Genomic analysis identified archaeal and bacterial casposons, transposon-like elements lacking known transposases whose Cas1 was predicted to mediate integration and excision, resembling CRISPR spacer insertion. [Link](https://doi.org/10.1186/1741-7007-12-36)
5. Hickman & Dyda 2015, Nucleic Acids Research. “The casposon-encoded Cas1 protein from *Aciduliprofundum boonei* is a DNA integrase that generates target site duplications.” In vitro, purified casposon Cas1 from *Aciduliprofundum boonei* integrated inverted-repeat oligonucleotides and a 2.8-kb mini-casposon into random target DNA, creating 14–15 bp target site duplications. [Link](https://doi.org/10.1093/nar/gkv1180)
6. Martinkus et al. 2025, Current Biology. “Poly-immunity arrays associated with Rhs toxins confer wide protection against competitors.” Described Xer passenger cassettes in several bacterial genera, associated with Rhs and CDI toxins and apparently encoding their own Xer-family recombinase, and left open whether they integrate at *dif*-like sites. [Link](https://doi.org/10.1016/j.cub.2025.11.047)
7. Wang et al. 2021, Nature Communications. “Structural coordination between active sites of a CRISPR reverse transcriptase-integrase complex.” A cryo-EM structure of a *Thiomicrospira* Cas6–RT–Cas1–Cas2 complex revealed an altered Cas2 dimer interface; most full-site dsDNA integrations (12 of 14) occurred at the leader–repeat junction. [Link](https://doi.org/10.1038/s41467-021-22900-y)
8. Silas et al. 2017, mBio. “On the Origin of Reverse Transcriptase-Using CRISPR-Cas Systems and Their Hyperdiverse, Enigmatic Spacer Repertoires.” Phylogenetic survey of CRISPR-associated reverse transcriptases found about half of RT-*cas* loci lacked effector genes but often carried arrays, suggesting the module can combine, or perhaps act in trans, with diverse type III systems. [Link](https://doi.org/10.1128/mbio.00897-17)
9. Podlaha and Zhang 2009, Trends in Genetics. “Processed pseudogenes: the ‘fossilized footprints’ of past gene expression.” In mice, gene expression in reproductive tissues and early development correlated highly with the rate of inherited retroposition, the source of processed pseudogenes. [Link](https://doi.org/10.1016/j.tig.2009.09.002)
10. Léon and Roy 2009, Journal of Bacteriology. “Potential Role of Group IIC-attC Introns in Integron Cassette Formation.” A *Serratia marcescens* group II intron targeted integron recombination sites and putative gene terminators, suggesting a model in which recombination, splicing, and reverse transcription form cassettes. [Link](https://doi.org/10.1128/jb.00674-09)
11. Bloor and Cranenburgh 2006, Applied and Environmental Microbiology. “An Efficient Method of Selectable Marker Gene Excision by Xer Recombination for Gene Replacement in Bacterial Chromosomes.” Native Xer recombinases of *Escherichia coli* and *Bacillus subtilis* excised an engineered chromosomal marker gene flanked by directly repeated *dif* sites, leaving a single site. [Link](https://doi.org/10.1128/aem.72.4.2520-2525.2006)
12. Midonet and Barre 2014, Microbiology Spectrum. “Xer Site-Specific Recombination: Promoting Vertical and Horizontal Transmission of Genetic Information.” A review described how some mobile elements integrate using the widespread Xer recombinases, a strategy that should ease spread to new hosts but requires overcoming the cell’s usual controls. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0056-2014)

## Related conjectures

- [7. CRISPR-like arrays in diverse microbes may capture whole foreign genes](../../02-gene-editors/007-kilobases-of-dna-between-crispr-like-repeats/conjecture.md)
- [225. Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria](../../02-gene-editors/225-gene-cassette-arrays-in-flavobacteria/conjecture.md)
- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)
- [243. Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2](../../02-gene-editors/243-crispr-capture-of-reverse-transcribed-dna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/140

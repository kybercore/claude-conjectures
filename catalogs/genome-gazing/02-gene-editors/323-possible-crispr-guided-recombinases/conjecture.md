---
id: 323
title: "Some mobile elements of Desulfobulbales bacteria may be inserted by CRISPR-guided tyrosine recombinases"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Mobile elements", "RNA-guided systems", "CRISPR", "Mobile genetic elements", "Guide RNAs", "Transposons", "Recombination", "CRISPR biology", "Type I-E Cascade", "Type I-C Cascade", "Tyrosine recombinases", "Desulfobulbales bacteria; a type I-C clade with named Lachnospiraceae hosts", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [134, 98, 230, 183]
version: 1
released_at: "2026-12-17T16:22:15Z"
source: "https://conjectures.claude.com/genome-gazing/323"
---

# 323. Some mobile elements of Desulfobulbales bacteria may be inserted by CRISPR-guided tyrosine recombinases

## Teaser

Natural CRISPR-guided DNA insertion would extend beyond transposases to an unrelated family of enzymes.

## Significance if true

Some transposons use a CRISPR guide RNA to direct their transposase to an insertion site. Tyrosine recombinases, which include Cre and lambda integrase, can also insert mobile elements, but they select their sites through protein–DNA contacts. If the conjecture is correct, some tyrosine recombinases in Desulfobulbales bacteria would instead be positioned by a guide RNA, so a new guide would send an element to a new site. Natural CRISPR-guided insertion would thus extend beyond transposases to an unrelated enzyme family.

## Summary

Some Tn7-like transposons encode Cascade, a CRISPR complex that uses a spacer (guide sequence) to bind target DNA without cleaving it [1][2]. These transposons insert beside this target, and in one subtype a spacer, usually the last in their CRISPR array, matches the flanking host DNA [3] (Fig. 1a). Some Mu transposons encode an inactive Cas12 or a Cas3-less type I-A Cascade, and one with Cas12 has a putative homing spacer matching DNA 68 bp past its right end [4]. Guided non-Tn7 elements that encode a type I-E Cascade but lack the Cas3 nuclease have also been proposed [5]. Metagenome contigs now reveal spacer matches beside Desulfobulbales mobile elements with a Cas3-less type I-E Cascade. In the discovery dataset, the last spacer partially matched the flanking DNA on 27 of 29 contigs, whereas only 3 of 223 control spacers from canonical I-E systems did (Fig. 1b). Spacer matches recurred, although less often, at other insertion sites. Unlike the Tn7-like transposons, however, the elements did not encode a Tn7 transposase in the DNA searched, and some instead lay near genes for tyrosine recombinases. These recombinases may take the place of the transposase, inserting an element at the site specified by its last spacer (Fig. 1a).

![A Tn7-like transposon and a Desulfobulbales element each lie beside host DNA that matches their last CRISPR spacer, where Cascade with its guide RNA directs a transposase in the first and, as a dashed proposal, a tyrosine recombinase in the second, above bars in which spacer matches and nearby recombinase genes are more frequent for the elements than for controls.](figures/figure.svg)

**Fig. 1.** CRISPR-guided tyrosine recombinases may insert some *Desulfobulbales* mobile elements. (a) In some Tn7-like transposons, the Cascade complex binds DNA matching a spacer and directs a transposase to insert the transposon. In *Desulfobulbales* elements, no Tn7 transposase was found. Cascade may direct a recombinase instead, although the recombinase gene may lie outside the element. Dashes mark proposed features. (b) Last spacers partially matched flanking host DNA on 27 of 29 discovery contigs (those first examined), versus 3 of 223 control spacers from canonical I-E systems (encoding Cas1 or Cas3). In a separate test without located element ends, spacers matched at 11 of 22 sites (at least 80% expected if guided), versus 4 of 460 swapped pairings of a site with another element’s last spacer. (c) Genes for tyrosine recombinases resembling those of mobile GMT islands lay near Cascade genes in 14 of 34 lineages (groups of closely related elements), including 8 of 11 with long contigs (spanning the element or extending at least 15 kb upstream), versus 0 of 42 canonical I-E systems.

## Outcome

_None._

## Evidence

### E1. Metagenome contigs show that Cas3-less type I-E elements of Desulfobulbales often lie 50–59 nucleotides from host DNA that matches their last spacer.

To look for signs of guided insertion, each element’s spacers were compared with the host DNA past its right end (the end nearest the CRISPR array). The first comparison used 29 contigs on which this end could be located (the discovery contigs). On 27 of these contigs, the last spacer in the array partially matched the host DNA, whereas only 3 of 223 control spacers from canonical I-E systems had such a match (Fig. 2). In a second control, 2 of 1,160 other I-E arrays (from outside these elements) had a match in nearby DNA. The 27 matches shared one orientation, with the protospacer-adjacent motif (PAM) on the side away from the element, and lay at a nearly constant distance from its end. To test whether this distance recurs, 16 further insertion sites were then examined. At 14 of them, the last spacer matched host DNA 50–59 nucleotides (nt) past the end, whereas the last spacers of other elements, from other spacer families, rarely matched there (8 of 451 pairings of a site with such a spacer; Fig. 2). This distance is similar to that predicted between CRISPR-associated Tn7-like transposons and their targets [6]. Moreover, within one host gene, *comEC*, three closely related I-E elements occupied different sites, yet each lay 54–56 nt from the sequence that matches its own last spacer. The insertion site thus varies with the spacer while the distance and orientation of the match remain consistent, a pattern that fits guided insertion.

![An arrow joins the last spacer of an element’s CRISPR array to matching host DNA 50–59 nucleotides beyond its right end, and below it long bars for last spacers (27 of 29 discovery contigs, 14 of 16 further sites) stand against near-zero bars for controls (3 of 223 spacers and 8 of 451 pairings).](figures/ev-spacer-chart.svg)

**Fig. 2.** Cas3-less type I-E elements of Desulfobulbales often lie 50–59 nucleotides (nt) from host DNA matching their last spacer. The map shows this partial match and its protospacer-adjacent motif (PAM) past the element’s right end, which is nearest the CRISPR array. Bars show that last spacers matched on 27 of 29 discovery contigs (the initial set with located right ends), versus 3 of 223 control spacers from canonical I-E systems (encoding Cas1 or Cas3). Last spacers also matched at 14 of 16 further insertion sites, versus 8 of 451 control pairings of these sites with last spacers from other spacer families.

**Limitations.** Spacer matches alone do not establish guided insertion, because Cascade could instead bind afterward to block the element’s reentry. A related element with a different Cascade inserts without any matching spacer.

- **Data:** NCBI assemblies; ENA assemblies; Logan contigs (D3); JGI IMG/M metagenomes
- **Inputs:** The 29 discovery contigs (the 27 with a match represent 20 insertion sites in 11 lineages) were drawn from 124 contigs of these elements that lack *cas1* and *cas3*, and each extended at least 95 nt past a located right end. The 16 further sites lay outside this set. NCBI, ENA, and Logan assemblies supplied the 22 sites for the test without located ends, and new spacer families were sought in contigs from 3,490 public runs.
- **Method:** Spacers (about 30 nt) were aligned to the DNA past each right end, and distances were measured to the near edge of the match. At the 16 further sites, ends were located before any spacer was compared. In the test without located ends, a custom program searched both strands for ungapped matches. In the search for new spacer families, ends were located by a sequence motif. The criteria of this search, the 80% threshold, and the control with other I-E arrays were specified in advance. The discovery count and the 450-nt window (specified value, 300 nt) were exploratory. The raw-read search for element pairs and the wastewater junction comparison were exploratory and limited to known sites.
- **Outputs:** The number of mismatches, the distance from the right end, and the PAM orientation were recorded for each contig or site, and a match rate was calculated for each control.

### E2. Assembled contigs place tyrosine recombinase genes upstream of the Cascade genes of some I-E elements.

To identify the enzyme that inserts the I-E elements, the DNA upstream of their Cascade genes (toward the left end) was searched for mobility genes. Although other Cascades are associated with Tn7-like [1] or telomeric transposons [7][8], the annotated DNA between Cascade and the recombinases, or upstream on contigs without the recombinases, did not encode the Tn7 transposase or any other intact DDE transposase. Instead, tyrosine recombinase genes were found in 14 of 34 lineages (groups of closely related elements; Fig. 1c). The predicted enzymes resemble the recombinases of GMT islands, a known class of mobile elements [9]. The genes for these GMT-type recombinases lay 0.7–23 kb upstream, so a short contig could end before reaching them. In 11 lineages, however, the contigs extended at least 15 kb upstream or spanned the whole element. Eight of these lineages had a GMT-type recombinase, whereas these recombinases were not found beside any of 42 canonical I-E loci of Desulfobulbales, 21 of which were assembled to 15 kb upstream (Fig. 3). Complete elements were rarely recovered, but one (24.7 kb) contained a recombinase gene together with the Cascade gene *cas6* and the CRISPR array. The tyrosine recombinases are therefore candidates for the inserting enzyme.

![A long contig reaches a tyrosine recombinase gene 0.7 to 23 kb upstream of the Cascade genes and a short contig ends before it, above bars that show the gene in 14 of 34 element lineages and 8 of the 11 with long contigs, against none of 42 canonical I-E control loci, 21 of them on long contigs.](figures/ev-linkage-chart.svg)

**Fig. 3.** Genes for GMT-type tyrosine recombinases, which resemble those of mobile GMT islands, lie upstream of Cascade genes in some lineages of Desulfobulbales mobile I-E elements. Maps show how short contigs could miss the recombinase genes. Bars (bottom) show recombinase genes in 14 of 34 lineages (41%), including 8 of 11 (73%) with long contigs, which extend at least 15 kb upstream or span the element. None were found beside 42 canonical type I-E CRISPR loci of Desulfobulbales (control), including 21 with long contigs. Whether the recombinases belong to the elements is undecided.

**Limitations.** Proximity does not establish that the recombinases belong to the elements, and Cascade could be merely a GMT island’s cargo or neighbor. One complete 7-kb element has a matching spacer but lacks the recombinases.

- **Data:** GTDB release 232 (D1); Logan contigs (D3); Pfam (D5)
- **Inputs:** The search covered 461 representative Desulfobulbales genomes from GTDB r232, together with NCBI, ENA, and Logan contigs and newly assembled public runs (including SRR27460540 and SRR35213559). The sequences examined individually included the 24.7-kb element (SRR33939664), two further copies (SRR33214769 and GCA_027018775.1), the 7-kb element (ERZ27276773 and ERZ23499850), and one long read (SRR29786057).
- **Method:** Genes were predicted with pyrodigal-gv and searched with pyhmmer against Pfam-A (E ≤ 0.001) and a profile of the Tn7 transposase TnsB. Longer assemblies were searched with tblastn. Only matches to the family’s own two GMT-type recombinases were counted (profiles, at least 60 bits; on longer assemblies, same-strand tblastn matches to one of them, at least 150 bits). Other mobility genes were sought between Cascade and the recombinases, or upstream on contigs without them. Lineages were defined at 90% Cas7 or Cas8 identity. The thresholds for linkage (80%) and against it (50%) were specified in advance. The use of longer assemblies, the distance for rejecting linkage (25 kb) and the comparison of the 24.7-kb element with its empty insertion site were exploratory. At the specified distance of 15 kb, the estimate was 49%, or 52% if one 154-residue integrase fragment is counted, on either side of the threshold.
- **Outputs:** The length of upstream sequence, the position and strand of the nearest recombinase gene, and any other mobility genes were recorded for each lineage. The Kaplan-Meier estimate was calculated by distance from *cas8*.

### E3. Assembled contigs reveal a second family of elements, of type I-C, in which some lineages have tyrosine recombinase genes and weaker spacer matches.

Features of the Desulfobulbales elements recur in a divergent clade of type I-C systems (the I-C family), whose identified hosts are Lachnospiraceae. Like a separate I-C system described in an earlier survey [4], this family appears to lack Cas3; that survey also listed a Y1 tyrosine recombinase among putative CRISPR auxiliary genes [4]. Although Tn7-like transposons carry other I-C systems [5], searches of the family’s available sequence did not find the Tn7 genes *tniQ* or *tnsC*. Instead, some lineages encoded tyrosine recombinases in the same operon as Cascade. The recombinase genes lay directly upstream of the Cascade genes at 18 of the family’s 41 loci, but at only 1 of several hundred other I-C loci. To look for signs of guided insertion, spacers were then compared with the host DNA past ten right ends, on discovery contigs from five lineages. At nine of these ends, exactly one spacer matched the host gene that the element interrupts, whereas none of 43 control spacers matched significantly. The nine matches were only partial (19–23 of 29 nt identical). In three of the five lineages, however, the match began at nearly the same distance from the end (41–47 nt), even though their spacers are unrelated. Some I-C lineages thus resemble the I-E elements, although their spacer matches are weaker.

**Limitations.** Cascade could be merely cargo, with proteins rather than a guide choosing insertion sites, as in GInt genomic islands [10]. Three of four examined elements also encode serine recombinases, so the inserting enzyme is unknown.

- **Data:** NCBI assemblies; ENA assemblies; Logan contigs (D3)
- **Inputs:** The analysis used 563 type I-C *cas7* loci, including 13 near-complete operons of the I-C family from NCBI, ENA, and Logan assemblies. The family comprised 14 lineages, five of which had contigs spanning a right end. The 39 related elements without Cascade (31 genera) came from a search of 18,312 whole genomes.
- **Method:** The family was delimited in a Cas7 tree (node support 0.987) and divided into lineages at 60% identity. Its neighboring genes were annotated as far as the sequence allowed, which was 8 kb upstream at 15 loci. Spacers were aligned to the flanking host DNA, matches with *P* ≤ 0.01 were counted as significant, and distances were measured to the near edge of the match. Two other analyses used reversed or swapped spacers as controls.
- **Outputs:** Gene content was recorded for each locus, and the identity, strand and distance of any spacer match were recorded for each right end.

### E4. Raw metagenome reads reveal spacer matches at additional insertion sites in both families, although fewer than half of these sites matched a known spacer.

To measure how often spacers match beyond the discovery contigs, additional insertion sites (held-out sites) were sought in raw reads that span an element end. A site was counted as matching if any known spacer of a related element matched host DNA at about the same distance from the end as on the discovery contigs. In the I-C family, 37 of 83 held-out sites matched (45%), whereas only about 1–4% would do so by chance. The rate also exceeded that for spacers swapped between elements (13%), a control that was measured separately on contigs. The I-E test was narrower, covering one wastewater lineage and its close relatives and excluding *comEC*, a host gene in which insertions were already known. Outside this gene, 4 of 12 sites matched (33%), two of them already known. These four matches were exact or nearly so, but they involved spacers other than the last in the array. Spacer matches therefore recur at the held-out sites, although at rates far below the roughly 90% seen on the discovery contigs.

**Limitations.** Spacer matches alone do not establish CRISPR guidance, because spacers could have been acquired at or after insertion. Most predicted insertions near known spacer targets, and most spacers predicted from known insertion sites, were not found.

- **Data:** Sequence Read Archive (D4)
- **Inputs:** The 83 held-out I-C sites (11 batches) and the 12 I-E insertion sites came from the raw reads of public metagenomes. Rare, recent I-E insertions were sought in whole runs, including SRR14510437, SRR33956863 and SRR33939664.
- **Method:** An I-C match required at least 22 of 32 nt identical to a spacer already known from the same lineage or its close relatives, 40–50 nt from the end. An I-E match required at least 26 of 32 nt identical to any known spacer of the family (22 for a last spacer), at the expected distance. The I-E thresholds (40% for support and 15% for rejection), the per-batch I-C threshold and a minimum of five sequenced fragments from rare insertions were specified in advance. The I-C match cutoff and distance window, and the pooling of spacers and batches, were exploratory.
- **Outputs:** The best spacer match and its distance from the end were recorded for each site. Match rates were calculated by batch and family, and fragments from rare insertions were counted in whole runs.

## Validation

_None._

## Follow-ups

*If CRISPR-guided tyrosine recombinases insert some mobile elements of Desulfobulbales bacteria…*

### Q1. Did an ability to join unrelated DNA sequences let these recombinases adopt a CRISPR guide?

RNA guidance may evolve most readily in enzymes that can act wherever a guide sends them. The tyrosine recombinase of phage lambda relies on a short identical sequence [11] in both DNAs it joins, whereas that of the bacterial transposon Tn1549 needs almost no match [12]. The Desulfobulbales elements often lie 50–59 nucleotides from varied guide targets, as if distance mattered more than local sequence. If their closest unguided relatives already join unrelated sequences, this trait could predict which other recombinases have adopted guides.

### Q2. Do the elements target *comEC* because blocking DNA uptake stops their hosts from deleting them?

CRISPR guides can steer mobile elements to harmless sites but could also disarm the host. Natural transformation (recombination with imported DNA) can delete prophages [13] in *Streptococcus pneumoniae*, and some genomic islands in *Acinetobacter baumannii* suppress transformation by interrupting a host gene [14]. Three related Desulfobulbales elements with distinct guides occupy different sites within the DNA uptake gene *comEC*, hinting that selection favored breaking it. Any other genes that such elements repeatedly interrupt might then be unrecognized defenses against mobile DNA.

## Data sources

### D1. GTDB release 232

Representative Desulfobulbales genomes searched for Cascade and recombinase genes; one has the 7-kb element’s flanking genes 3 kb apart, without the element

- [GCF_005116575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_005116575.1/)

### D2. NCBI and ENA assemblies

Public metagenome assemblies carrying Desulfobulbales element contigs, including the closed recombinase-less element

- [GCA_027018775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027018775.1/)
- [GCA_047619065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047619065.1/)
- [GCA_028684915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028684915.1/)
- [GCA_003249645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003249645.1/)
- [ERZ27276773](https://www.ebi.ac.uk/ena/browser/view/ERZ27276773)
- [ERZ23499850](https://www.ebi.ac.uk/ena/browser/view/ERZ23499850)
- [ERZ27256991](https://www.ebi.ac.uk/ena/browser/view/ERZ27256991)

### D3. Logan contigs

Assemblies of public SRA runs carrying element contigs

- [SRR25425419](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25425419)
- [SRR26541449](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26541449)
- [SRR27460540](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27460540)
- [SRR35023089](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35023089)
- [SRR35213559](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35213559)

### D4. Sequence Read Archive

Public runs assembled for deeper views upstream of the I-E Cascade

- [SRR33956857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33956857)
- [SRR28961194](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28961194)
- [SRR33939664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33939664)
- [SRR33939668](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33939668)
- [SRR22387821](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22387821)
- [SRR29786057](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29786057)
- [SRR33214769](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33214769)

### D5. Pfam

Protein domain profiles for Cascade, Cas1, recombinase, and transposase genes

- [PF09481](https://www.ebi.ac.uk/interpro/entry/pfam/PF09481/)
- [PF09485](https://www.ebi.ac.uk/interpro/entry/pfam/PF09485/)
- [PF09344](https://www.ebi.ac.uk/interpro/entry/pfam/PF09344/)
- [PF09704](https://www.ebi.ac.uk/interpro/entry/pfam/PF09704/)
- [PF08798](https://www.ebi.ac.uk/interpro/entry/pfam/PF08798/)
- [PF01867](https://www.ebi.ac.uk/interpro/entry/pfam/PF01867/)
- [PF00589](https://www.ebi.ac.uk/interpro/entry/pfam/PF00589/)
- [PF09299](https://www.ebi.ac.uk/interpro/entry/pfam/PF09299/)

## References

1. Faure et al. 2019, Nature Reviews Microbiology. “CRISPR–Cas in mobile genetic elements: counter-defence and beyond.” Surveyed CRISPR-Cas components in mobile elements, finding three Tn7-like transposon groups encoding minimal type I systems capable of target recognition but not cleavage, possibly guiding transposon integration. [Link](https://doi.org/10.1038/s41579-019-0204-7)
2. Peters et al. 2017, Proceedings of the National Academy of Sciences. “Recruitment of CRISPR-Cas systems by Tn7-like transposons.” Many Tn7-like transposons carry minimal type I-F or I-B CRISPR-Cas systems, inferred from their genes to bind but not cleave targets, and proposed to direct transposition to the sites that their spacers match. [Link](https://doi.org/10.1073/pnas.1709035114)
3. Petassi et al. 2020, Cell. “Guide RNA Categorization Enables Target Site Choice in Tn7-CRISPR-Cas Transposons.” Across type I-F3 Tn7-like CRISPR-Cas transposons, a spacer matching host DNA about 48 bp beyond the element’s right end was found, usually the last spacer in the array. [Link](https://doi.org/10.1016/j.cell.2020.11.005)
4. Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Terascale clustering found Mu transposons with Cas3-less type I-A or inactive Cas12, one with a homing spacer 68 bp past the right end, plus an apparently Cas3-less I-C. [Link](https://doi.org/10.1126/science.adi1910)
5. Rybarski et al. 2021, Proceedings of the National Academy of Sciences. “Metagenomic discovery of CRISPR-associated transposons.” A metagenomic search expanded CRISPR-associated transposon diversity, adding Type I-C and Type IV families and identifying putative non-Tn7 candidates with a nuclease-dead Cas12a or a Cas3-less type I-E Cascade. [Link](https://doi.org/10.1073/pnas.2112279118)
6. Benler et al. 2021, mBio. “Cargo Genes of Tn7-Like Transposons Comprise an Enormous Diversity of Defense Systems, Mobile Genetic Elements, and Antibiotic Resistance Genes.” Computational delineation of Tn7-like transposon ends showed nearly all predicted CRISPR-associated transposon insertion sites lay 50–60 bp from the protospacer-containing target site. [Link](https://doi.org/10.1128/mbio.02938-21)
7. Hsieh et al. 2025, Science. “Telomeric transposons are pervasive in linear bacterial genomes.” Identified several independently evolved telomeric transposon families in cyanobacteria and *Streptomyces*, some replacing native telomeres. [Link](https://doi.org/10.1126/science.adp1973)
8. Makarova et al. 2025, Nature Microbiology. “An updated evolutionary classification of CRISPR–Cas systems including rare variants.” This updated classification described CAST varieties derived from subtypes I-D, I-C, and IV-A, and a TniQ-lacking I-E5 variant associated with telomeric transposons. [Link](https://doi.org/10.1038/s41564-025-02180-8)
9. Mahata et al. 2024, Nature Microbiology. “Gamma-Mobile-Trio systems are mobile elements rich in bacterial defensive and offensive tools.” Comparative genomics and *Vibrio parahaemolyticus* experiments showed GMT islands are active mobile elements carrying anti-phage defense systems, T6SS effectors, and antibiotic-resistance genes. [Link](https://doi.org/10.1038/s41564-024-01840-5)
10. Bardaji et al. 2017, Scientific Reports 7, 46254. “Four genes essential for recombination define GInts, a new type of mobile genomic island widespread in bacteria.” Mutagenesis and a synthetic minimal element showed that the four *ginABCD* genes were each essential for site-specific integration and excision of GInt islands in *Pseudomonas*. [Link](https://doi.org/10.1038/srep46254)
11. Rajeev et al. 2009, Microbiology and Molecular Biology Reviews. “Challenging a Paradigm: the Role of DNA Homology in Tyrosine Recombinase Reactions.” A review contrasted lambda integrase, Cre, and Flp, for which a short identical core sequence was important, with tyrosine recombinases that recombined differing cores. [Link](https://doi.org/10.1128/mmbr.00038-08)
12. Rubio-Cosials et al. 2018, Cell. “Transposase-DNA Complex Structures Reveal Mechanisms for Conjugative Transposition of Antibiotic Resistance.” Structures of the Tn1549 tyrosine transposase explained how DNA distortion and cleavage enabled strand exchange with minimal homology, which appeared to let such transposons insert at diverse sites. [Link](https://doi.org/10.1016/j.cell.2018.02.032)
13. Kwun et al. 2025, Molecular Biology and Evolution. “Chromosomal Curing Drives an Arms Race Between Bacterial Transformation and Prophage.” In naturally competent pneumococci, recombination with imported DNA deleted each of three prophages about as efficiently as it transferred base substitutions. [Link](https://doi.org/10.1093/molbev/msaf259)
14. Godeux et al. 2020, Antimicrobial Agents and Chemotherapy. “Scarless Removal of Large Resistance Island AbaR Results in Antibiotic Susceptibility and Increased Natural Transformability in Acinetobacter baumannii.” In two *Acinetobacter baumannii* strains, removing AbaR islands restored high natural transformability, and the data indicated that island insertion inactivated the transformation gene *comM*. [Link](https://doi.org/10.1128/aac.00951-20)

## Related conjectures

- [134. A green algal mobile element may target different DNA motifs depending on its last exon](../../02-gene-editors/134-mobile-element-targeting-in-green-algae/conjecture.md)
- [98. Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA](../../02-gene-editors/098-possible-crispr-guided-dna-marks/conjecture.md)
- [230. Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes](../../02-gene-editors/230-trna-matching-transposon-tail/conjecture.md)
- [183. CRISPR-associated transposons in *Azospirillum*, *Endozoicomonas* and a cyanobacterium may replace host DNA between two guide targets](../../02-gene-editors/183-two-guide-crispr-transposons/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some mobile elements of Desulfobulbales bacteria may be inserted by CRISPR-guided tyrosine recombinases (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/323

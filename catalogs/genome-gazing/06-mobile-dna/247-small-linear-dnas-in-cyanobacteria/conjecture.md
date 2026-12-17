---
id: 247
title: "Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Chromosome biology", "Mobile elements", "DNA/RNA binding", "Freshwater", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "Plasmids", "Replication and repair", "Chromosomes", "Microbiology", "telomere resolvase", "family B DNA polymerase", "hairpin telomeres", "Microbes", "Genes and RNA", "Proteins", "DNA reads", "Genomes", "Protein databases"]
related: [39, 307, 141, 231]
version: 1
released_at: "2026-12-17T16:21:28Z"
source: "https://conjectures.claude.com/genome-gazing/247"
---

# 247. Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase

## Teaser

In three cyanobacterial cultures, most nanopore reads reaching the ends of these DNAs fold back along the opposite strand, as if passing around a hairpin.

## Significance if true

Ordinary replication cannot copy a linear DNA to its very end. Some bacteria and phages solve this problem by closing each end into a hairpin, which a telomere resolvase regenerates after copying. The copying itself relies on a host polymerase or a multiprotein machine. If the conjecture is correct, small hairpin-ended DNAs in some cyanobacteria would encode their own polymerase alongside the resolvase. These DNAs could show how little is needed to replicate a linear genome.

## Summary

No bacterial element is known to encode both a telomere resolvase and a family B DNA polymerase, although unrelated brown algal viruses encode both [1]. In cyanobacteria, separate studies have reported hairpin-ended chromosomes and plasmids [2][3] (including small *Nostoc* plasmids inferred from reads and suggested to be phage remnants [3]) as well as a divergent group of family B DNA polymerases [4]. Public long reads and assemblies now show that some polymerases of this group are encoded, together with a telomere resolvase, on small DNA elements (Fig. 1a). At the ends of several such elements, nanopore reads fold back along the opposite strand, as they do at known hairpins. In cultures of the cyanobacteria *Planktothrix*, *Brasilonema*, and *Lyngbya*, 86–91% of the reads that arrived at the end of an element folded back, compared with only 2–11% of reads of 1 kb or more in the same runs (Fig. 1b). Moreover, the resolvase is missing from nearly all of the elements’ circular relatives, which have no ends to seal. Some cyanobacteria may thus harbor a new class of small, hairpin-ended linear DNAs that encode both a family B polymerase and a telomere resolvase (Fig. 1a).

![A typical hairpin-ended DNA encodes a telomere resolvase and is copied by a host polymerase, whereas a small cyanobacterial element also encodes a family B polymerase that may copy it, and bars show that reads fold back at its ends as at a known hairpin and that circular relatives rarely have the resolvase.](figures/figure.svg)

**Fig. 1.** Some cyanobacteria may harbor small hairpin-ended DNAs (elements) encoding both a family B DNA polymerase and a telomere resolvase. (a) A host polymerase or multiprotein machine copies typical hairpin-ended DNAs of some bacteria and phages, whereas the elements may use their own polymerase. Lower drawings show half-copied DNAs with the resolvase resealing their ends, and dashes mark proposed features. (b) In three cultures, 86–91% of nanopore reads reaching element ends fold back, returning along the opposite strand. This rate compares with 92% at a known *Agrobacterium* hairpin (positive control, different library type) and 2–11% of reads of at least 1 kb from these cultures (same-run control, equal-halved folds, sampled in two runs). In the *Planktothrix* element’s interior, 45% of reads fold back, probably as a library artifact. Open bar tips show ranges. (c) In assemblies, the resolvase is encoded by 48 of 53 clusters with terminal inverted repeats but by only 1 of 36 clusters of circular relatives, which encode the polymerase but have no ends to seal.

## Outcome

_None._

## Evidence

### E1. Public nanopore reads fold back at the ends of small DNA elements that encode a polymerase and a telomere resolvase, suggesting that these ends are hairpins.

At a hairpin, a nanopore read should run along one strand and return along the other, folding back in two equal halves. Such fold-backs marked the ends of three elements from cultures of the cyanobacteria *Planktothrix*, *Brasilonema*, and *Lyngbya* and, less certainly, of a fourth element from lake water. However, nanopore sequencing can also produce fold-backs as artifacts, and in *Planktothrix* nearly all fold-backs elsewhere in the run had equal halves too. The fold-back rate at the ends was therefore compared with the background rate across each run. In the three cultures, 86–91% of the reads that arrived at an end folded back (73–86% when reads starting there are included), compared with only 2–11% of reads of 1 kb or more that folded with equal halves (sampled in two runs; Fig. 2). A second, blinded analysis of two of these cultures gave similar rates at the ends. Because reads also fold back in a circular dimer, where inverted copies join, equal halves were then used to distinguish this structure from a hairpin. The halves were rarely equal for a simulated dimer but were equal in 342 of 408 reads that spanned the presumed *Planktothrix* hairpin. Known *Agrobacterium* hairpins gave a comparable proportion (66 of 89 reads). Taken together, these comparisons support hairpin ends for the three cultured elements, although the studies behind these elements and the lake element come from only two laboratories.

![Bars beside drawings of a read at each kind of DNA end show that 86 to 91% of arriving nanopore reads fold back at the presumed hairpin ends of the Planktothrix, Brasilonema and Lyngbya elements and 92% at a known Agrobacterium hairpin, against under 1% at the open ends of phages T7 and lambda. Equal-halved folds occur in 2 to 11% of reads of 1 kb or more in the same cultures.](figures/ev-foldback-chart.svg)

**Fig. 2.** Nanopore reads fold back along the opposite strand at the ends of small DNA elements, suggesting hairpins. Of reads reaching an end, 399/466 fold back in *Planktothrix*, 70/78 in *Brasilonema*, and 63/69 in *Lyngbya* (including a related element). Below, 96/104 fold back at a known *Agrobacterium* hairpin, compared with 2/762 and 2/1,693 at the open ends of phages T7 and lambda. Background, the rate of equal-halved folds among reads ≥1 kb (sampled in two of the three cultures), is 2–11% (the bar marks the maximum). In the *Planktothrix* element’s interior, 45% of reads also fold back (not shown), probably as a library artifact.

**Limitations.** Fold-backs do not prove natural hairpins, because library end repair could have sealed open palindromic ends. Three other elements sequenced without end repair still gave fold-backs, but only 6 of 18 had equal halves.

- **Data:** Sequence Read Archive (SRA); European Nucleotide Archive (ENA)
- **Inputs:** Nanopore reads of the four elements from cultures and lake water, including reads of *Planktothrix rubescens* ZS_5C6 (ERR17367011, PRJEB114346). Transposase-library reads of three elements from Lake Erie and biofilms, and long reads of further sludge, pond, and lake elements. Known hairpins of *Agrobacterium* (nanopore SRR31799200, SRR30117798, SRR30117799, SRR30117800; PacBio SRR29384764) and *Borrelia* (SRR41407543, PRJNA1293716). Open ends of phages T7 and lambda, and protein-capped ends of *Streptomyces*. Inconclusive runs, including SRR27558939 (PacBio, *Microcoleus*), SRR35645343 (PacBio, an integrated copy), SRR40194066, ERR15660424, SRR33985132, and SRR38976599.
- **Method:** A custom program identified reads that contained both an internal sequence and its reverse complement. Fold-back rates at the ends were calculated from reads that arrived at an end. Halves were counted as equal if the fold lay at 45–55% of read length (45–56% for the lake-water element). For the biofilm runs, library type was inferred from adapter sequences. Enrichment in a DNase-treated sewage plasmid preparation was measured against chromosomal contigs of similar G+C content. To distinguish a hairpin from a circle, a stricter count in the blinded analysis required fold-backs to return beyond the terminal inverted repeat. This requirement was exploratory, whereas the 70% threshold and the test for head-to-head (fold-back) junctions in the sludge element were specified in advance.
- **Outputs:** Counts of reads that fold back or have equal halves at each element end, and fold-back rates for each run and control.

### E2. Public assemblies show that the resolvase is common in linear elements but rare in circular relatives, and CRISPR spacer matches point to cyanobacteria as likely hosts.

To determine whether the resolvase is associated with linear form, the elements were compared with circular relatives that also encode the polymerase. Linear elements were recognized by inverted repeats (at least 15 nucleotides) at the two ends of a contig. The resolvase was encoded by 48 of 53 such elements but was missing from nearly all circular relatives (35 of 36 sequence clusters; Fig. 1c). The polymerase, in turn, appeared to substitute for other replication enzymes, which indirectly suggests that it acts in replication. A primase or helicase was almost never found alongside the polymerase in resolvase-encoding elements or their circular relatives, and one 7.6-kb element from Lake Erie had recognizable genes only for the polymerase and resolvase (its host is unknown). By contrast, 9 of 10 linear relatives that lacked the polymerase encoded a primase, helicase, or replication initiator. To identify likely hosts, the sequences of the elements were then compared with CRISPR spacers. Nine elements had high-scoring matches to 24 spacers, all of them from cyanobacteria, whereas reversed sequences used as decoys gave only one match. The *Planktothrix* element also had the same base-modification signature as the *Planktothrix* chromosome, which likewise points to a cyanobacterial host.

**Limitations.** Inverted repeats at assembled contig ends do not prove hairpins. Only 60 of 169 polymerase-free sequence clusters (mostly partial contigs) encoded another replication enzyme, below the 80% expected if the polymerase replaces such enzymes.

- **Data:** GTDB genome representatives; Pfam protein families; PDB90 structure profiles
- **Inputs:** Public genome and metagenome assemblies, and assemblies of public sequencing runs. A separate set of mostly partial contigs that encode the resolvase. Deposited sequences of a 14 kb linear element of *Gloeothece verrucosa* PCC 7822 [5] (CP002204) and of *Stanieria* PCC 7437 (NC_020052, NC_019766). CRISPR spacers from 204,527 genomes (GTDB r232 representatives and all Cyanobacteriota and Planctomycetota). Pfam 38, Pfam 39.0, and PDB90 profiles.
- **Method:** Polymerases were grouped at 50% identity into 571 clusters, and circular clusters were counted separately from clusters with terminal inverted repeats. Genes, including the DNA-packaging genes (terminases and FtsK-type ATPases), were grouped with DIAMOND and annotated with HMMER at Pfam gathering thresholds. In the 18 fully examined elements, reading frames of at least 60 codons were searched against Pfam, supplemented by HH-suite and, for some frames, ESMFold2 and Foldseek. Spacer matches were scored over at most 60 nucleotides (match +1, mismatch −2). The host criteria, specified in advance, were a score of at least 28, two distinct spacers or elements, and ten times the decoy count.
- **Outputs:** Form (linear, circular, or integrated) and gene content of each cluster, and counts of spacer and decoy matches for each host phylum.

### E3. Assembled end sequences track an element’s resolvase clade more closely than its polymerase clade, as expected if the resolvase forms the ends.

In public assemblies, the ends of the elements were distinctive: 15 of 28 started with the same five-nucleotide motif, whereas only 14 of 3,424 other palindromic ends did so. If each element’s resolvase forms these ends at a specific palindromic site, as the resolvase of phage N15 does [6], elements with related resolvases should have similar ends (Fig. 3a). Across 23 elements, differences in end sequence did increase with distance on the phylogenetic tree of the resolvase (Spearman rho 0.52, *P* = 0.0002–0.001; Fig. 3b). The same differences correlated more weakly with distance on the tree of the polymerase (rho 0.15, *P* = 0.04–0.18). To test whether shared ancestry alone could produce this pattern, control ends were simulated on the polymerase tree. Their correlation with the resolvase tree averaged only 0.06, well below that of the real ends (*P* = 0.0005; Fig. 3b). The link between end sequence and resolvase clade thus withstood this control for shared ancestry.

![Beside a drawing in which related resolvases are expected to form similar DNA ends and distant resolvases different ends, three bars show that end differences correlate with distance on the resolvase tree (rho 0.52) more than on the polymerase tree (0.15), while simulated control ends average 0.06 against the resolvase tree.](figures/ev-tips-chart.svg)

**Fig. 3.** End sequences of 23 DNA elements track telomere resolvase clade more closely than DNA polymerase clade. (a) If each resolvase forms its element’s presumed hairpin ends, elements with related resolvases should have similar ends. (b) Differences in end sequence correlate more strongly with distance on the resolvase phylogenetic tree (Spearman rho 0.52) than on the polymerase tree (0.15). Control ends, simulated on the polymerase tree to represent shared ancestry alone, have a mean correlation of 0.06 with the resolvase tree. For real ends, the correlation with the resolvase tree was not significant within six or eight resolvase clades (*P* = 0.004 within four clades).

**Limitations.** Correlation across clades does not show that individual resolvases recognize distinct ends. The end–resolvase correlation weakened without distantly related resolvases and two ends from related sequencing runs, and varied when single clades were removed.

- **Data:** Public sequencing study assemblies
- **Inputs:** Twenty-eight element ends from assemblies of 21 public studies, and 3,424 other palindromic ends for comparison. The end sequence, resolvase and polymerase of 23 elements.
- **Method:** Proteins were aligned with MAFFT and trimmed with trimAl (gap threshold 0.6), and trees were inferred with FastTree (LG model, gamma-distributed rates). Differences between end sequences were compared with tree distances by Mantel tests with Spearman correlation. Significance was assessed by shuffling within polymerase clades, by phylogenetic permutation and by simulation on the polymerase tree. The comparison and its controls were specified in advance, whereas the inclusion of 4 of the 23 elements was exploratory.
- **Outputs:** Motif counts for each set of ends, and correlation coefficients and *P* values for each tree and subset of elements.

### E4. Sequence alignments show that the polymerase retains most of its catalytic residues and is under purifying selection, as expected of a functional enzyme.

To assess whether the polymerase could copy the elements, its active sites were examined in 570 sequences from the elements and their relatives. Although the enzyme belongs to PolB_SITDG, a divergent group of family B polymerases [4], most catalytic residues of its palm and proofreading exonuclease domains were conserved in 95–100% of the sequences. Amino acid changes were also constrained, with a median dN/dS of 0.18 across ten pairs of close relatives. In structural superpositions, AlphaFold models of two related Planctomycetota polymerases resembled phage phi29 polymerase (Fig. 4), and ESMFold2 models of three resolvases likewise resembled the telomere resolvases TelA and TelK. Overall, the conservation of the polymerase gives indirect support to a role in copying the elements.

![A predicted Planctomycetota polymerase superposed on the solved phage phi29 polymerase aligns with most of that structure, while large parts of the model have no counterpart.](figures/ev-fold-structure.svg)

**Fig. 4.** A related *Planctomycetota* polymerase is predicted to resemble phage phi29 polymerase. The model (orange, AlphaFold DB A0A225DEG1, residues 10–870, mean pLDDT 91) is superposed on the solved phi29 structure (gray, PDB 2PYL chain A), with 515 residues aligned. The TM-score is 0.53 over the model’s 861 residues and 0.77 over the reference’s 571. Unaligned parts are pale, and large parts of the model have no counterpart. This polymerase is not the elements’ own.

**Limitations.** Conservation alone does not show that this polymerase, rather than host enzymes, copies the elements. The resolvase of the best-supported element, from *Planktothrix*, has a substitution at a catalytic residue, so it may be inactive.

- **Data:** AlphaFold structure models; Protein Data Bank (PDB); UniProt protein sequences
- **Inputs:** A set of 570 polymerase sequences from linear, circular, and integrated elements and from contigs of undetermined form, with ten closely related pairs for dN/dS. AlphaFold models of two Planctomycetota polymerases (A0A225DEG1, and A0A5Q3L732, which lacks most of the exonuclease domain) and two pipolin polymerases (A0A812GNA7, A0A1Y2UG14), and ESMFold2 models of three resolvases. Solved structures of phi29 polymerase (PDB 2PYL), TelA (4E0G), and TelK (2V6E).
- **Method:** Polymerases were aligned with MAFFT, and conservation was counted at the catalytic positions of the exonuclease and palm domains. Selection was estimated as pairwise dN/dS between closely related genes. Predicted structures were superposed on solved structures with TM-align (version 20220412), and priming and strand-displacement features were assessed against the pipolin and phi29 polymerases.
- **Outputs:** Conservation at each catalytic position, dN/dS for each gene pair, a superposition for each model, and the presence or absence of each such feature.

## Validation

_None._

## Follow-ups

*If small hairpin-ended DNAs in cyanobacteria encode both a DNA polymerase and a telomere resolvase…*

### Q1. Do the hairpins let one polymerase copy both strands continuously, without a lagging strand?

DNA replication could shed much of its machinery if neither strand were copied in fragments. These DNAs almost never encode a known helicase or primase, and their hairpins join both strands into one loop. The polymerase might replicate that loop unaided: among distant relatives, the phage phi29 enzyme separates strands as it copies [7], and one from bacterial mobile elements makes its own primers [8]. An answer could show whether two enzymes suffice, the polymerase making linked copies and the resolvase separating them.

### Q2. Have these small DNAs made some cyanobacterial chromosomes linear by donating their ends and resolvase?

How circular chromosomes become linear is puzzling, because they must gain telomeres and a way to maintain them. One crossover with these small DNAs could supply both, perhaps explaining a 430-kb linear chromosome [9] in the cyanobacterium *Cyanothece* 51142. In *Borrelia*, which already has a resolvase, a synthetic telomere sequence linearized a circular DNA [10], and in *Streptomyces*, plasmids likely carry telomeres between strains [11]. Remnants of the polymerase gene near chromosome ends could show that these small DNAs have reshaped host genomes.

## Data sources

### D1. Planktothrix long reads

Nanopore reads of a *Planktothrix rubescens* culture containing the 9.7 kb element

- [ERR17367011](https://www.ebi.ac.uk/ena/browser/view/ERR17367011)
- [PRJEB114346](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB114346)

### D2. Other culture and lake reads

Nanopore reads of the *Brasilonema*, *Lyngbya*, and lake-water elements

- [SRR37771149](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37771149)
- [SRR36204698](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36204698)
- [ERR15462212](https://www.ebi.ac.uk/ena/browser/view/ERR15462212)

### D3. Known hairpin control

Long reads of *Agrobacterium* and *Borrelia* with hairpin ends

- [SRR31799200](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31799200)
- [SRR29384764](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29384764)
- [SRR30117798](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30117798)
- [SRR30117799](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30117799)
- [SRR30117800](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30117800)
- [SRR41407543](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41407543)
- [PRJNA1293716](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1293716)

### D4. Integrated copy reads

PacBio reads of an integrated copy of a family member

- [SRR35645343](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35645343)

### D5. Undecided HiFi element

PacBio HiFi reads of a *Microcoleus* element with polymerase and resolvase

- [SRR27558939](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27558939)

### D6. Collection strain genomes

Linear and circular records of *Gloeothece verrucosa* PCC 7822 and *Stanieria* PCC 7437

- [CP002204](https://www.ncbi.nlm.nih.gov/nuccore/CP002204)
- [NC_020052](https://www.ncbi.nlm.nih.gov/nuccore/NC_020052)
- [NC_019766](https://www.ncbi.nlm.nih.gov/nuccore/NC_019766)

### D7. Protein structures

AlphaFold polymerase models and solved phi29 polymerase and telomere resolvase structures

- [A0A225DEG1](https://www.uniprot.org/uniprotkb/A0A225DEG1)
- [A0A5Q3L732](https://www.uniprot.org/uniprotkb/A0A5Q3L732)
- [2PYL](https://www.rcsb.org/structure/2PYL)
- [4E0G](https://www.rcsb.org/structure/4E0G)
- [2V6E](https://www.rcsb.org/structure/2V6E)

## References

1. Duchêne et al. 2026, Nature Microbiology. “Latent endogenous giant viruses drive active infection and inheritance in a multicellular algal host.” Integrated *Ectocarpus* phaeoviruses carried DNA polymerase and telomere resolvase genes; nanopore reads reverting sense-to-antisense at a palindromic site suggested hairpin telomeres or replication intermediates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13236599/)
2. Hsieh et al. 2025, Science. “Telomeric transposons are pervasive in linear bacterial genomes.” Identified independently evolved telomeric transposon families in cyanobacteria and *Streptomyces* that move using two transposon ends, likely via transiently bridged telomeres, and have sometimes replaced native telomeres. [Link](https://doi.org/10.1126/science.adp1973)
3. Gagunashvili & Andrésson 2018, BMC Genomics. “Distinctive characters of *Nostoc* genomes in cyanolichens.” Inferred covalently closed hairpin ends on three linear *Nostoc* plasmids from palindromic reads and coverage drops, and suggested that the elements might be phage remnants. [Link](https://doi.org/10.1186/s12864-018-4743-5)
4. Kazlauskas et al. 2020, Nucleic Acids Research. “Diversity and evolution of B-family DNA polymerases.” Clustering of B-family DNA polymerases defined a divergent PolB_SITDG group from cyanobacteria and algae, named for its MotifC, where the first conserved aspartate was replaced by a hydrophobic residue. [Link](https://doi.org/10.1093/nar/gkaa760)
5. Bandyopadhyay et al. 2011, mBio. “Novel Metabolic Attributes of the Genus *Cyanothece*, Comprising a Group of Unicellular Nitrogen-Fixing Cyanobacteria.” Compared six *Cyanothece* genomes and reported three linear elements in strain PCC 7822 (now *Gloeothece verrucosa*), the smallest 14 kb with 13 coding sequences. [Link](https://doi.org/10.1128/mbio.00214-11)
6. Houmel et al. 2025, The EMBO Journal. “Phage-encoded TelN inhibits bacterial Mre11-Rad50 nuclease to protect hairpin telomeres.” Showed that phage N15 resolvase TelN, which forms covalently closed hairpin telomeres, also protects them from *E. coli* Mre11-Rad50 independently of its catalytic activity. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12624138/)
7. Rodríguez et al. 2005, Proceedings of the National Academy of Sciences. “A specific subdomain in φ29 DNA polymerase confers both processivity and strand-displacement capacity.” Deleting one subdomain from phage phi29 DNA polymerase abolished its intrinsic ability to displace a strand during synthesis and drastically reduced its processivity. [Link](https://doi.org/10.1073/pnas.0500597102)
8. Redrejo-Rodríguez et al. 2017, Cell Reports. “Primer-Independent DNA Synthesis by a Family B DNA Polymerase from Self-Replicating Mobile Genetic Elements.” A family B polymerase encoded by pipolins, mobile elements of bacteria and mitochondria, displaced DNA strands and began copying a template without a preexisting primer. [Link](https://doi.org/10.1016/j.celrep.2017.10.039)
9. Welsh et al. 2008, Proceedings of the National Academy of Sciences. “The genome of Cyanothece 51142, a unicellular diazotrophic cyanobacterium important in the marine nitrogen cycle.” The genome of *Cyanothece* sp. ATCC 51142 comprised a large circular chromosome, four small plasmids, and a 430-kb linear chromosome. [Link](https://doi.org/10.1073/pnas.0805418105)
10. Chaconas et al. 2001, The EMBO Journal. “Telomere resolution in the Lyme disease spirochete.” In *Borrelia*, a synthetic 140-bp sequence modeled on a replicated telomere was resolved in vivo and was sufficient to convert a circular replicon to a linear form. [Link](https://doi.org/10.1093/emboj/20.12.3229)
11. Algora-Gallardo et al. 2021, Microbial Genomics. “Bilateral symmetry of linear streptomycete chromosomes.” Among streptomycetes, telomere types were not associated with particular clades and were judged likely to be shared between strains by plasmid-driven horizontal gene transfer. [Link](https://doi.org/10.1099/mgen.0.000692)

## Related conjectures

- [39. Some Mucorales molds may inherit a giant-virus-derived genome split into hundreds of small extrachromosomal DNAs](../../06-mobile-dna/039-dna-swarms-in-molds/conjecture.md)
- [307. Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements](../../06-mobile-dna/307-predicted-reppolymerase-fusion/conjecture.md)
- [141. Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription](../../06-mobile-dna/141-chromosome-end-snatching/conjecture.md)
- [231. A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends](../../02-gene-editors/231-hypervariable-gene-ends-in-cyanobacteria/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/247

---
id: 65
title: "Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of *Omnitrophales* bacteria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Protein structure", "Protein folds", "Microbial genomics", "Protein sequence analysis", "large bacterial proteins", "sequence motifs", "Omnitrophota", "Uncultured Omnitrophales bacteria (phylum Omnitrophota)", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases"]
related: [313, 78, 48, 166]
version: 3
released_at: "2026-12-17T16:19:28Z"
source: "https://conjectures.claude.com/genome-gazing/65"
---

# 65. Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of *Omnitrophales* bacteria

## Teaser

In predicted proteomes, the five-residue motif recurs far beyond chance, with 33 copies in one protein, and is depleted inside domains identified by homology.

## Significance if true

Bacteria usually make one protein from each gene, whereas viruses often make polyproteins that a protease cuts at short recognition sequences. In the bacterial order *Omnitrophales*, many unusually large proteins carry multiple copies of one short motif. If the conjecture is correct, this motif would divide them into segments. As a linker, the motif would hold these segments together, but as a cleavage site it would allow a protease to release them. A single bacterial gene could then yield many separate proteins.

## Summary

Most giant genes surveyed in prokaryotes encode surface proteins or polyketide and nonribosomal peptide synthetases [1]. Giant proteins of *Omnitrophota*, the phylum that includes *Omnitrophales*, have likewise been interpreted as single-chain adhesins, multienzymes or repeat scaffolds [2][3][4], although cleavage has been proposed for the very largest [5]. Predicted proteomes now show that many large *Omnitrophales* proteins (at least 2,000 residues) carry multiple copies of the motif RSEΦR, where Φ is a hydrophobic residue. One such protein has 33 copies, compared with 0.08 expected by chance (Fig. 1a). Proteins rich in the motif, mostly from one bacterial family, occur in 77 of 95 *Omnitrophales* genomes that encode large proteins (Fig. 1c), but in only 1 of 839 such genomes from the phylum’s other orders. Within these proteins, the motif avoids recognizable domains, as expected for a junction between segments. Given its recurrence and placement, RSEΦR may mark uncut linkers or protease cleavage sites in large *Omnitrophales* proteins.

![A drawing compares a typical large bacterial protein with an Omnitrophales protein whose 33 RSEΦR motifs may link its segments or let a protease cut them apart, above charts showing that the motif is rare inside domains and that motif-rich proteins are nearly confined to Omnitrophales.](figures/figure.svg)

**Fig. 1.** Repeated RSEΦR motifs (Φ, hydrophobic residue) may mark linkers or protease cleavage sites in large *Omnitrophales* proteins (at least 2,000 residues). (a) A typical large bacterial protein is a single chain. One predicted protein (11,695 residues), an extreme case, carries 33 copies (spacing illustrative), compared with a mean of 0.08 in shuffled sequences. Dashed outlines show two untested proposals, in which the segments between copies stay linked or a protease separates them. (b) In nine RSEΦR-rich proteins (large proteins with at least five copies and tenfold enrichment over chance) from one genome, 3 of 187 copies lie inside domain cores, defined as end-trimmed alignments to homologs. Random placement predicts 32.1 copies (dashed bar). This 11-fold depletion falls to 3.9-fold with wider domain borders. (c) Among genomes that encode large proteins, RSEΦR-rich proteins occur in 77 of 95 from *Omnitrophales*, mostly in one family, but in only 1 of 839 from related orders (the rest of the phylum *Omnitrophota*).

## Outcome

_None._

## Evidence

### E1. Predicted *Omnitrophales* proteomes show that RSEΦR recurs far beyond chance in some large proteins, and that stretches resembling export signals are enriched just after the motif.

In one uncultured *Omnitrophales* bacterium, nine large, RSEΦR-rich proteins contained 187 copies of the motif, whereas the rest of the proteome contained only 14. One of the nine, an 11,695-residue protein, carried 33 exact copies, compared with a mean of 0.08 in shuffled versions of its sequence (Fig. 2a). These copies divide the protein into 34 segments, which do not appear to be products of separate genes, because they share one complete open reading frame and their junctions are not enriched for ribosome-binding (Shine-Dalgarno-like) sequences. The junctions could instead be linkers left by gene fusion, or cleavage sites like those of RNA virus polyproteins [6] and the self-cleaving MARTX toxin of *Vibrio cholerae* [7] (Fig. 1a). In either case, a segment would begin at a former or newly created N terminus, where export signals normally lie. Across a wider set of RSEΦR-rich proteins, 36 of 6,458 copies were closely followed by a stretch resembling a twin-arginine export signal, compared with 5.2 expected by chance (Fig. 2b). By contrast, lysine variants of this signal, which are poorly recognized for export, followed only 8 copies, although the number expected was the same. Thus, a few segments, mostly from one *Omnitrophales* family, begin with sequences that resemble the start of an exported protein.

![Two bar charts, each under a small drawing of a protein chain, show 33 RSEΦR copies in one 11,695-residue protein against 0.08 after shuffling, and 36 of 6,458 copies followed by a twin-arginine-like stretch against 8 for lysine variants and 5.2 expected by chance.](figures/ev-count-chart.svg)

**Fig. 2.** RSEΦR motifs (Φ, hydrophobic residue) recur in some predicted *Omnitrophales* proteins and occasionally precede stretches resembling export signals. (a) One protein carries 33 copies (spacing illustrative), compared with a mean of 0.08 in 1,000 shuffles of its sequence. (b) Of 6,458 copies in 696 RSEΦR-rich proteins, 36 are followed within 25 residues by a stretch resembling a twin-arginine export signal. Lysine variants of this signal, which are poorly recognized for export, serve as a control and follow 8 copies. The dashed bar shows the 5.2 copies expected by chance for each type of stretch.

**Limitations.** These sequence patterns cannot distinguish cleavage sites from uncut gene-fusion linkers. Twin-arginine-like stretches followed repeated motifs equally often in genomes with and without the translocase gene *tatC*, which counts against their being export signals.

- **Data:** GenBank genome assembly; GTDB R232 proteins
- **Inputs:** Protein JAKLFP010000006.1_78 (11,695 residues), its coding sequence and all other Prodigal-predicted proteins of genome GCA_022711115.1 (genus JAKLFP01, order *Omnitrophales*) in Genome Taxonomy Database (GTDB) release R232. For export signals, 696 RSEΦR-rich proteins (6,458 copies) from 105 of 136 genomes searched. For the nine pooled motifs, 229 genomes with *tatC* and 110 near-complete genomes without it. For peptides, 372,749 mass spectra from soil, peat and aquifer water (fractions of PRIDE PXD042980, PXD019912 and PXD009096).
- **Method:** Custom programs counted exact matches to RSE[AVILMFWYC]R, a motif chosen for its frequency. The gene for the 11,695-residue protein was scanned for in-frame stop codons (translation table 11), and its junctions were scanned for Shine-Dalgarno-like sequences (AGGAG, GGAGG or AGGA) near a potential start codon (ATG, GTG or TTG). Twin-arginine-like stretches were found by pattern matching and had to begin within 25 residues after a copy (for the nine pooled motifs, a different pattern lying within 35 residues). Spectra were searched at a 1% error cutoff. The shuffle and ordering controls, gene and junction scans, membrane topology test and spectra search were specified in advance. The direction of signal enrichment was known before testing, and comparisons with lysine variants were exploratory.
- **Outputs:** Exact copies per protein, per shuffle and per motif ordering. Shine-Dalgarno-like sequences per junction. Observed and expected numbers of stretches resembling export signals after the motif.

### E2. Homology searches of nine RSEΦR-rich proteins from one *Omnitrophales* genome show that the motif is depleted about 4- to 11-fold inside recognizable domains.

If RSEΦR separates domains, it should be rare inside them. To test this prediction, domains were mapped independently of the motif, by aligning the nine proteins to homologs of ordinary length. When the ends of these alignments were trimmed, the remaining homology cores contained only 3 of the 187 RSEΦR copies, compared with 32.1 expected by chance (11-fold depletion; Fig. 1b). By contrast, control motifs that recur in the same nine proteins did not avoid the cores. When the domain borders were widened to the union of all alignments, RSEΦR was still depleted 3.9-fold (Fig. 3). Moreover, of 17 pairs of domains within 250 residues of each other, 13 had an exact or imperfect RSEΦR copy between them (13 of 19 before two split matches to one family were set aside, and 6 of 11 within 120 residues; no chance rate was calculated). Nor was the depletion limited to this genome: in a larger set of *Omnitrophota* proteins with repeated motifs, only 4 of 5,219 RSEΦR copies fell inside Pfam domains, compared with 386 expected. RSEΦR thus lies largely outside recognizable domains, as either an uncut linker or a cleavage site would.

![Under a protein whose domains are mapped by aligned homologs, bars show 3.9-fold fewer RSEΦR copies in widened domains and 11-fold fewer in homology cores (3 of 187, against 32.1) than expected by chance.](figures/ev-domains-chart.svg)

**Fig. 3.** The RSEΦR motif (Φ, a hydrophobic residue) is depleted inside recognizable domains of nine RSEΦR-rich proteins from one *Omnitrophales* genome. The diagram (top, positions illustrative) shows widened domains (the union of all end-trimmed alignments to homologs) and homology cores (the best-scoring nonoverlapping alignments, also end-trimmed). The bars (bottom) show RSEΦR copies inside domains as a percentage of the number expected by chance if copies fell at random positions (dashed bar, 100%). Widened domains contained about 26% of the expected number, and homology cores contained 9.3% (3 of 187 copies, compared with 32.1 expected).

**Limitations.** Depletion inside domains is not specific to RSEΦR, because the phylum’s other repeated motifs also avoid domains. Only 3.4% of motif copies in 554 RSEΦR-rich proteins have recognizable (Pfam) domains on both sides.

- **Data:** Swiss-Prot (D4); Pfam-A (D5); UniRef100 and NR (D6)
- **Inputs:** The nine RSEΦR-rich proteins of genome GCA_022711115.1, including JAKLFP010000006.1_78, and 899 *Omnitrophota* proteins with repeated motifs. The reference sets were Swiss-Prot, Pfam-A, UniRef100, NR and ordinary-length proteins (60–900 residues) from *Omnitrophota* and other phyla.
- **Method:** Domains were identified with DIAMOND (ultra-sensitive, E ≤ 1e−5, covering at least 70% of an ordinary-length protein) or with hmmsearch against Pfam (independent E ≤ 1e−5). Custom programs derived the counts expected in homology cores from circular shifts (10,000 for the 11,695-residue protein). For the 17 pairs of neighboring domains, a copy was counted if it lay in the gap or within 15 residues of it. Imperfect copies differed at one fixed residue. The test with homology cores was specified in advance for the 11,695-residue protein, whereas the pooled count in nine proteins (5,000 shifts), the 17 pairs, the wider borders and the Pfam count in 899 proteins were exploratory.
- **Outputs:** Observed and expected copies inside domains, and fold depletion, for each definition of the borders. Motif presence per pair of neighboring domains, and database matches per segment.

### E3. Genomes from across the phylum *Omnitrophota* show that RSEΦR-rich proteins are common in *Omnitrophales*, mostly in one family, but nearly absent from the other orders.

In the Genome Taxonomy Database (GTDB), 77 of the 95 *Omnitrophales* genomes that encode large proteins had an RSEΦR-rich protein (Fig. 4), compared with 1 of 839 such genomes from the phylum’s other orders. In those orders, the motif otherwise occurred only at chance level, and newer GenBank assemblies did not add any RSEΦR-rich protein. A DNA search of more than half a million bacterial and archaeal genomes outside *Omnitrophales* likewise found only rare, short clusters of copies. Within *Omnitrophales*, by contrast, 554 of 1,883 large proteins were RSEΦR-rich. These proteins, many of them truncated by a contig end, carried a median of eight copies, so one with 33 copies is an extreme case. The RSEΦR-rich proteins spanned four of the order’s ten families, but most (478) came from *Aquincolibacteriaceae*. To test whether the motif’s position is conserved, domain borders that carry the motif in one genome were mapped onto homologs. In the other orders, RSEΦR was present at only 1 of 365 homologous borders. In *Omnitrophales*, however, it was present at 38% of 156 such borders, compared with 8% of random sequence windows. These positions therefore appear to be partly conserved within *Omnitrophales*.

![Below a protein with five RSEΦR copies, a long bar divided by family shows an RSEΦR-rich protein in 77 of 95 Omnitrophales genomes (64 of 66 in Aquincolibacteriaceae and 13 of 29 in other families), against 1 of 839 genomes from the phylum’s other orders.](figures/ev-spread-chart.svg)

**Fig. 4.** Within the phylum *Omnitrophota*, RSEΦR-rich proteins are nearly confined to the order *Omnitrophales*. These large proteins (at least 2,000 residues) carry at least five RSEΦR motifs (Φ, a hydrophobic residue), enriched at least tenfold over chance. The top diagram shows illustrative motif positions. The bars below show that, among genomes encoding large proteins, 77 of 95 (81%) in *Omnitrophales* encode an RSEΦR-rich protein, compared with 1 of 839 (0.1%) in the other orders. The 77 comprise 64 of 66 *Aquincolibacteriaceae* genomes and 13 of 29 genomes from other families.

**Limitations.** RSEΦR could reflect a general trait of large proteins, because repeated motifs were nearly as common in control phyla. Domain borders chosen without regard to RSEΦR carried it less often than random sequence windows did.

- **Data:** GTDB R232 representatives (D2); GenBank Omnitrophota assemblies (D3)
- **Inputs:** Prodigal-predicted proteins of GTDB R232 representatives (1,030 *Omnitrophota*, 1,050 control and 569 other genomes). The control phyla were *Pseudomonadota*, *Bacillota*, *Actinomycetota*, *Cyanobacteriota*, *Planctomycetota*, *Myxococcota* and *Bacteroidota*. DNA of 646 GenBank *Omnitrophota* assemblies (released September 4, 2025, to December 3, 2026), 35,474 GTDB R232 genus representatives (at least 70% complete) and 519,439 newer bacterial and archaeal genomes (released through December 3, 2026, with a cap on genomes from named species).
- **Method:** Large proteins were counted as RSEΦR-rich if they had at least five copies and at least tenfold enrichment. Custom programs scored each order in which at least three genomes encoded large proteins. Motifs of any sequence required six copies, flank identity below 35% and tenfold enrichment (Bonferroni-corrected Poisson *P* below 1e−6). GenBank assemblies were searched in six frames and classified using 25 ribosomal proteins. In the DNA search, clusters required four in-frame copies, each within 700 codons of the next, and counted as short below 1,200 codons, a limit set after the hits were seen. Borders from the nine RSEΦR-rich proteins of genome GCA_022711115.1 were mapped onto homologs with at least 70% domain coverage. The tests across orders were specified in advance, whereas the repeat filter, the random-window comparisons and the count at motif-bearing borders were exploratory.
- **Outputs:** RSEΦR-rich proteins per genome, family and order. Proteins with any repeated motif in *Omnitrophota* and in control phyla. Motif presence per homologous border and per random window.

### E4. Coding sequences show that variants at the motif’s glutamate and last arginine are rare, at roughly chance level, and that its serine is almost always encoded by TCN codons.

In the *Omnitrophales* family *Aquincolibacteriaceae*, genes for RSEΦR-rich proteins contained the motif’s DNA consensus 1,390 times in frame but only 4 times in other frames, indicating that the motif is translated. Across 696 RSEΦR-rich proteins, the encoded peptide varied mainly at two positions (Fig. 5a). Alanine replaced the serine 1,281 times, compared with 56 expected by chance, so RAEΦR belongs to the same pattern. Variants at the hydrophobic position were also strongly enriched, whereas those at the glutamate or either arginine occurred only at chance level overall. If selection acts only on the peptide, even exact copies should vary freely in their synonymous codons, although less so between serine’s TCN and AGY sets, which are two substitutions apart [8]. In one genome, however, TCN codons encoded the serine in 186 of 192 copies, compared with only about half of control RSE tripeptides and, in a separate count, 66% of other serines (70% in other control tripeptides) in the same proteins (Fig. 5b). All 16 other *Omnitrophales* genera examined shared this bias, and several families also had biased codons at other motif positions. Copies descended from one DNA sequence would share codons in this way, but 185 of the 192 copies lacked the similar flanks that recent duplication would leave. The bias therefore fits either older copying or a constraint on the DNA or RNA sequence.

![A drawing of the five motif residues puts variants at chance level for glutamate and both arginines and above chance for serine and Φ, and bars show that TCN codons encode 186 of 192 motif serines against 61 of 113 in control RSE tripeptides and 66% of other serines in the motif’s proteins.](figures/ev-codons-chart.svg)

**Fig. 5.** Coding sequences show limited variation in the RSEΦR motif (Φ, hydrophobic residue). (a) Amino acid variants exceed chance expectations at serine and Φ but not, overall, at glutamate or either arginine, although some protein sets have excess first-arginine or glutamate-to-glycine variants. (b) In one *Omnitrophales* genome, TCN rather than AGY (AGC or AGT) codons encode 97% of motif serines (186 of 192) in proteins of at least 1,500 residues. By comparison, TCN encodes 66% of other serines in the same proteins and 54% of serines (61 of 113) in control RSE tripeptides from shorter proteins.

**Limitations.** The codon bias could reflect linker copying or DNA or RNA signals rather than protease cleavage. Codons of a wider motif differed between species about as freely as neighboring codons in three families, except possibly at serine.

- **Data:** Source genome coding sequences; GTDB Omnitrophales genomes
- **Inputs:** Genes for RSEΦR-rich proteins from 64 *Aquincolibacteriaceae* genomes. For amino acid variants, 696 RSEΦR-rich proteins (6,458 copies) from 105 of 136 genomes searched. From genome GCA_022711115.1, the coding sequences of 192 RSEΦR copies in proteins of at least 1,500 residues and of 113 RSE tripeptides in shorter proteins (nine of them RSEΦR copies). Motif and genome-wide serine codons from 16 other *Omnitrophales* genera (one genome each, those richest in the motif).
- **Method:** Custom programs counted the DNA consensus in each frame of both strands and compared amino acid variants with chance expectations. Codon identity between copies was compared with that expected from genome-wide codon usage (translation table 11), both in the 11,695-residue protein and across all 192 copies. In the 16 other genera, motif serine codons were compared with genome-wide usage. Codon differences between species were counted for the wider pattern R-[SAP]-E-x-R in three families. Flanks (30 residues on each side of the motif) were compared all against all with blastp and counted as duplicates at E ≤ 1e−3 or at least 40% identity over 60 residues. These thresholds and a limit of 0.10 on excess codon identity were specified in advance, whereas scoring the codons of the four fixed residues both separately and as a mean was exploratory.
- **Outputs:** Consensus matches per reading frame. Observed and expected amino acid variants, codon frequencies and excess codon identity per motif position. The share of TCN serine codons per genus, and flank duplication per copy.

## Validation

_None._

## Follow-ups

*If repeated RSEΦR motifs mark linkers or cleavage sites in large Omnitrophales proteins…*

### Q1. Do *Omnitrophales* genes gain and swap whole segments by recombining at their RSEΦR junctions?

A repeated junction might let bacteria build new proteins much as eukaryotes shuffle exons. In *Peptostreptococcus magnus*, linker-encoding DNA was proposed to promote domain shuffling [9], and in *Helicobacter pylori*, DNA-recognition domains appear to move by recombination at flanking repeats [10]. RSEΦR largely avoids recognizable domains, so recombination between copies could move domains intact and might explain the motif’s biased codons. Swaps precisely at this 15-nucleotide site, which offers little homology for ordinary recombination, could reveal a dedicated mechanism for assembling giant genes.

### Q2. If RSEΦR is cut, have other *Omnitrophota* lineages evolved their own motifs with matching proteases?

Bacterial polyproteins could be common yet overlooked if each lineage marks its junctions differently. RSEΦR-rich proteins are nearly confined to one order, but the phylum’s other repeated motifs also avoid domains and might have dedicated proteases. Similarly, one C-terminal motif in *Vibrio* and other bacteria almost always co-occurs with a protease [11] that cleaves it [12] in *Vibrio cholerae*, and certain *Verrucomicrobia* appear to have their own motif–enzyme pair [13]. Comparing such proteases across *Omnitrophota* could show whether polyproteins arose repeatedly or one ancestral enzyme coevolved with its many sites.

## Data sources

### D1. Source genome

Uncultured *Omnitrophales* genome carrying the 11,695-residue protein

- [GCA_022711115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022711115.1/)
- [PRJNA797519](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797519)

### D2. GTDB R232 representatives

Genomes and predicted proteins of 1,030 *Omnitrophota*, 1,050 control, and 569 other representatives

### D3. GenBank Omnitrophota assemblies

646 assemblies named *Omnitrophota* or its clades, released Sep 4, 2025, to Dec 3, 2026

### D4. Swiss-Prot

Reviewed proteins used to define ordinary-length protein modules

### D5. Pfam-A

Protein domain families used to draw domain borders

### D6. UniRef100 and NR

Protein sequences used for deeper homology borders

## References

1. Reva & Tümmler 2008, Environmental Microbiology. “Think big – giant genes in bacteria.” Across 580 prokaryotic genomes, more than 90% of the 80 giant genes over 20 kb encoded surface proteins or polyketide/nonribosomal peptide synthetases. [Link](https://doi.org/10.1111/j.1462-2920.2007.01500.x)
2. Seymour et al. 2023, Nature Microbiology. “Hyperactive nanobacteria with host-dependent traits pervade Omnitrophota.” Giant ORFs >20 kb occurred in 20/23 *Omnitrophia* genomes, often with adhesion domains; one *Aquincolibacterium lacustre* ORF carried nine dockerin domains, possibly adhesins. [Link](https://doi.org/10.1038/s41564-022-01319-1)
3. Kizina et al. 2022, Applied and Environmental Microbiology. “Methanosaeta and “Candidatus Velamenicoccus archaeovorus”.” Described a 39,678-residue protein of *Candidatus* Velamenicoccus archaeovorus as a very large multienzyme surface protein. [Link](https://doi.org/10.1128/aem.02407-21)
4. Nielsen & Lui 2026, bioRxiv. “A complete-genome view of phylum Omnitrophota and a multi-order capacity for very long proteins.” Described very long *Omnitrophota* proteins as multienzyme clusters or repeat scaffolds; inexact tandem repeats occurred in 86% of long genes (strict ones in 17%). [Link](https://doi.org/10.64898/2026.06.07.730766)
5. West-Roberts et al. 2023, bioRxiv. “Giant genes are rare but implicated in cell wall degradation by predatory bacteria.” Predicted giant proteins over 30,000 aa, most common in *Omnitrophota*, carried attachment and carbohydrate-degradation domains, suggesting roles in prey adhesion and cell wall digestion. [Link](https://doi.org/10.1101/2023.11.21.568195)
6. Spall et al. 1997, Seminars in Virology. “Polyprotein Processing as a Strategy for Gene Expression in RNA Viruses.” Treated polyprotein processing as a strategy for gene expression in RNA viruses. [Link](https://doi.org/10.1006/smvy.1997.0102)
7. Egerer & Satchell 2010, PLoS Pathogens. “Inositol Hexakisphosphate-Induced Autoprocessing of Large Bacterial Protein Toxins.” *Vibrio cholerae* MARTX toxin was autoprocessed by an InsP6-activated cysteine protease domain at four defined Leu sites flanking its effectors, releasing them. [Link](https://doi.org/10.1371/journal.ppat.1000942)
8. Rogozin et al. 2016, Proceedings of the National Academy of Sciences. “Evolutionary switches between two serine codon sets are driven by selection.” Analyzed evolutionary switches between serine’s two disjoint codon sets (TCN and AGY), which require two nucleotide substitutions. [Link](https://doi.org/10.1073/pnas.1615832113)
9. Château and Björck 1996, Proceedings of the National Academy of Sciences. “Identification of interdomain sequences promoting the intronless evolution of a bacterial protein family.” Shuffling of a module into a *Peptostreptococcus magnus* surface protein led to a model in which DNA encoding flexible spacers promoted in-frame recombination between domains. [Link](https://doi.org/10.1073/pnas.93.16.8490)
10. Furuta et al. 2011, PLoS ONE. “Domain Movement within a Gene: A Novel Evolutionary Mechanism for Protein Diversification.” DNA-recognition domains of *Helicobacter pylori* restriction-modification systems appeared to have moved within and between genes, probably by recombination at flanking DNA repeats. [Link](https://doi.org/10.1371/journal.pone.0018819)
11. Haft and Varghese 2011, PLoS ONE. “GlyGly-CTERM and Rhombosortase: A C-Terminal Protein Processing Signal in a Many-to-One Pairing with a Rhomboid Family Intramembrane Serine Protease.” A rhomboid-like protease subfamily was almost perfectly co-distributed with its putative target, a C-terminal sequence shared by mostly unrelated proteins in *Shewanella*, *Vibrio*, and other genera. [Link](https://doi.org/10.1371/journal.pone.0028886)
12. Gadwal et al. 2018, PLoS Pathogens. “C-terminal processing of GlyGly-CTERM containing proteins by rhombosortase in Vibrio cholerae.” The rhomboid-like protease rhombosortase cleaved the *Vibrio cholerae* protein VesB at its C-terminal GlyGly-CTERM motif and was required for VesB localization at the cell surface. [Link](https://doi.org/10.1371/journal.ppat.1007341)
13. Haft et al. 2011, Journal of Bacteriology. “Archaeosortases and Exosortases Are Widely Distributed Systems Linking Membrane Transit with Posttranslational Modification.” Comparative genomics paired variant C-terminal sorting signals with distinct exosortases, putative processing enzymes of one superfamily, in certain *Verrucomicrobia* and several proteobacteria. [Link](https://doi.org/10.1128/jb.06026-11)

## Related conjectures

- [313. Thousands of protein families in some large T4-like phages may carry N-terminal head-targeting signals](../../06-mobile-dna/313-candidate-sorting-signals-for-phage-heads/conjecture.md)
- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [48. SR1 bacteria with a variant genetic code may carry genes that their bacterial hosts translate](../../01-genetic-codes/048-standard-code-like-genes-in-sr1-bacteria/conjecture.md)
- [166. Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin](../../07-cellular-complexity/166-plant-inflammasome-like-module/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of *Omnitrophales* bacteria (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/65

---
id: 219
title: "The nitroplast, a nitrogen-fixing organelle, may import an algal methyltransferase to modify its ribosomal RNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Protists and algae", "RNA editing", "Code and translation", "Organelles and symbiosis", "Gene evolution", "Marine", "RNA editing and modification", "Genetic code and translation", "Gene gain and loss", "Symbiosis", "Modified bases", "Ribosomes", "Protein targeting", "Algae", "RNA modification", "Endosymbiosis and organelle evolution", "ribosomal RNA methylation", "protein import", "nitrogen-fixing organelle", "Haptophyte alga Braarudosphaera bigelowii and its nitroplast (UCYN-A)", "Plants and algae", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "Genomes", "DNA reads", "Protein databases"]
related: [181, 70, 2, 261]
version: 1
released_at: "2026-12-17T16:21:06Z"
source: "https://conjectures.claude.com/genome-gazing/219"
---

# 219. The nitroplast, a nitrogen-fixing organelle, may import an algal methyltransferase to modify its ribosomal RNA

## Teaser

The organelle’s rRNA appears modified at the site that RlmH methylates, yet the *rlmH* gene was not found in any of 47 organelle genomes.

## Significance if true

Host enzymes can modify the ribosomes of organelles, but mitochondria and chloroplasts are too ancient to reveal how early such modification begins. A younger organelle, the nitroplast, arose from a nitrogen-fixing cyanobacterium and already imports proteins from its algal host. If the conjecture is correct, these proteins would include RlmH, a ribosomal RNA methyltransferase whose gene is missing from the nitroplast and nearly all of its free-living relatives. Hosts could thus modify an organelle’s core machinery early in its evolution.

## Summary

In many bacteria, uridine 1915 (U1915) of 23S rRNA is converted to pseudouridine, which RlmH then methylates [1][2][3] (Fig. 1a). The product, 3-methylpseudouridine, leaves a trace in RNA sequencing data because reverse transcriptase misreads it. Marine metatranscriptomes now reveal such misreads in nitroplast rRNA. In the nitroplast lineage hosted by the alga *Braarudosphaera bigelowii*, U1915 was misread in 71% of pooled RNA read pairs but not in any DNA read pairs. This difference indicates that the rRNA is modified, yet the *rlmH* gene was not detected in any of 47 nitroplast genomes (Fig. 1b, c). Instead, the alga’s transcripts encode two forms of RlmH: one is presumed to serve the chloroplast, whereas the other, an apparent duplicate, is fused to the sequence that targets proteins to the nitroplast. The nitroplast may therefore import this duplicate to make 3-methylpseudouridine at U1915 (Fig. 1a).

![A bacterium methylates U1915 of its 23S rRNA with its own RlmH, whereas the nitroplast may import an algal RlmH that carries a nitroplast targeting sequence, and bars show that nitroplast rRNA is often misread at U1915 although no rlmH gene was found in nitroplast genomes.](figures/figure.svg)

**Fig. 1.** The alga *Braarudosphaera bigelowii* may supply its nitrogen-fixing organelle, the nitroplast, with the methyltransferase RlmH. (a) In many bacteria, RlmH from their own gene methylates pseudouridine at 23S rRNA position U1915. The alga appears to encode one RlmH presumed to serve the chloroplast and an apparent duplicate fused to the nitroplast targeting sequence. This duplicate may be imported and methylate nitroplast 23S rRNA. Dashes mark proposed or undetected features. (b) Reverse transcriptase misreads methylated U1915 as another base. In this alga’s nitroplast lineage, U1915 was misread in 71% of 642 pooled RNA sequencing read pairs, indicating an unidentified modification. Nitroplast DNA, the control for genomic substitution, showed no misreads in 736 read pairs. Misread rates in cyanobacterial RNA were 65% for *Prochlorococcus* (control with *rlmH*) and 0.10% for *Synechocystis* (control without *rlmH*). (c) Searches found *rlmH* in none of 47 nitroplast genomes, whereas RluD-family pseudouridine synthase genes, the control for gene detection, were found in all four genomes tested.

## Outcome

_None._

## Evidence

### E1. Marine metatranscriptomes indicate that nitroplast 23S rRNA is modified at U1915, the nucleotide that RlmH methylates in bacteria.

Methylation by RlmH prevents U1915 from base pairing, so reverse transcriptase misreads the site as another base. Such misreads were rare in two free-living relatives of the nitroplast: *Crocosphaera watsonii* (0.5% of reads), which usually lacks *rlmH*, and cultured *Synechocystis* (0.10%), which lacks the gene. Misreads were absent or nearly absent in the nitrogen-fixing endosymbiont of the diatom *Epithemia*. By contrast, misreads were common in *Synechococcus* (74%) and *Prochlorococcus* (65%), cyanobacteria that encode RlmH and served as positive controls (Fig. 2). The nitroplast (UCYN-A) resembled these controls rather than the two relatives. In data pooled from three sequencing projects, U1915 was misread in 102 of the 143 rRNA molecules assigned to the nitroplast by the sequence flanking this site (Fig. 2). A stricter assignment rule gave a similar rate (64% of reads) in seven further projects with working positive controls. Six other projects were excluded because their positive controls had under 10% misreads; in a separate count, 12% of nitroplast reads there were misread (16 of 137), and the 13 projects pooled gave 55%. The site was most often misread as adenine, as in the controls, and the overall misread rate remained high when three nitroplast lineages were counted separately, including A2, the lineage found in *B. bigelowii*. A substitution in the genome could mimic a misread, but it would appear in DNA as well as in RNA. In lineage A2, however, U1915 was misread in 71% of 642 pooled RNA read pairs but not in any of 736 DNA read pairs (one whole-genome-amplified library; the RNA came from other, environmental samples; Figs. 1b, 2). The misreads thus point to a modification of the RNA itself.

![A bar chart with a small drawing of the site for each group shows U1915 misread in 55% to 71% of nitroplast RNA sequences, much as in two bacteria with RlmH, but rarely in two free-living relatives and not at all in the nitroplast DNA control.](figures/ev-mark-chart.svg)

**Fig. 2.** Reverse transcriptase misreads indicate that nitroplast 23S rRNA is modified at U1915. Bars show the percentage of sequences with misreads (any base except T, usually A). Misreads are rare in free-living relatives but common in the positive controls *Synechococcus* (74%) and *Prochlorococcus* (65%), whose RlmH methylates U1915. Nitroplast RNA was misread in 102 of 143 molecules from three projects, 55% of reads from 13 further projects (including six whose positive controls failed), and 71% of read pairs from lineage A2, hosted by *Braarudosphaera bigelowii*. A2 DNA, the control for genomic substitution, shows no misreads.

**Limitations.** Misreads do not establish RlmH methylation, because other modifications or misassigned reads remain possible, though less favored. The nitroplast signal was uneven: one project had no misreads in six read pairs despite a working positive control.

- **Data:** Sea RNA runs (D2); Sorted-cell DNA runs (D3); Control RNA runs (D4)
- **Inputs:** The 143 rRNA molecules came from five marine RNA runs (SRR28369014, SRR28369195, SRR28369264, SRR27504699, SRR28431429) of three projects (PRJNA1088233, PRJNA1062801, PRJNA1091352). Together with a sixth run (SRR40458645) from a fourth project (PRJNA1520463), which did not supply any of the 143 molecules, these runs cover UCYN-A lineages A1, A4, and probably A2. The seven further projects were PRJNA515070, PRJEB43946, PRJNA982163, PRJEB61548 (deposited as genomic WGS, although the study describes both DNA and RNA samples), PRJNA903389, PRJNA329908, and PRJNA1051093. Counts by lineage used 30 RNA runs from 8 of these 11 projects and from PRJNA1286155 and PRJEB94162. Nitroplast DNA came from sorted cells (SRR29740220, SRR29740223) and a separate A2 run (DRR256276). Control RNA included *C. watsonii* (culture SRR28353221 and four of the seven projects), *Microcystis* (SRR28168971, SRR28374903), *Epithemia clementina* (SRR30347337), and 486 *Synechocystis* runs, whose reads came mostly from PRJNA772179, PRJNA628017, PRJNA224696, and PRJNA608723.
- **Method:** Custom programs counted any base other than T at U1915 (*E. coli* numbering) as a misread. A read pair with nitroplast sequence on both sides of U1915 was counted as one molecule, whereas the stricter rule counted single reads that matched the nitroplast from position −50 to +8, U1915 aside. This rule also required the read pair to match the nitroplast sequence from +45 to +75, which differs from that of *C. watsonii* at +68. The rule could score overlapping mates twice, but a count by read pair gave 63% (380 of 603). Read pairs were assigned to lineage A1, A2, or A4 by lineage-specific bases, with the same rule for RNA and DNA. The expected misread rates, including at least 40% for the nitroplast and under 1% for relatives without *rlmH*, were specified before the full counts. The looser rule, which used one downstream base and was tested in the seven further projects, was also specified in advance, as were the survey of bacterial orders and the rejection criterion for the count of *C. watsonii*-like reads. The stricter rule was exploratory, and the exclusion of projects whose positive controls had under 10% misreads, the survey rechecks, and the decision not to apply the rejection criterion were all post hoc.
- **Outputs:** Misread and total counts at U1915 were obtained for each organism and run.

### E2. Searches of 47 nitroplast genomes did not find an *rlmH* gene to account for the modification at U1915.

In *E. coli*, U1915 is modified by two enzymes: RluD converts it to pseudouridine, and RlmH is required to methylate it [1][2] (Fig. 3a). Nitroplast (UCYN-A) genomes yielded candidates for only the first of these enzymes. The proteins predicted from these genomes had no strong match to a sequence profile of RlmH. Nor did a search of four genomes in all six reading frames reveal an unannotated *rlmH*, although it recovered RluD-family genes from each (Fig. 3a, b). Nearly all of the nitroplast’s free-living relatives also lack *rlmH*, which was found in only 21 of 1,013 species of the order Cyanobacteriales. Of the 86 other species in the nitroplast’s family, only *Crocosphaera* sp. Alani8 had a detectable copy, whose phylogeny and locus suggest that it was acquired late. If the nitroplast instead encodes a different methyltransferase for U1915, that enzyme might be recognized by its absence from relatives without the modification. In each of the two nitroplast genomes tested, 36 proteins lacked a close match in two such relatives, but none of them was a known RNA methyltransferase. In one genome, all 36 either had homologs in other relatives without *rlmH* or appeared too short to be enzymes. The searches thus did not identify any nitroplast enzyme for the methylation step.

![A grid under the two steps that modify U1915 shows both genes in E. coli but an empty dashed box for rlmH in 47 nitroplast genomes, beside a chart in which four nitroplast bars stay at 7 or 8 bits and the Prochlorococcus control reaches 109.](figures/ev-genomes-chart.svg)

**Fig. 3.** Searches of nitroplast genomes did not find the methyltransferase gene *rlmH*. (a) In *E. coli*, RluD converts uridine 1915 (U1915) of 23S rRNA to pseudouridine, which RlmH then methylates. RluD-family genes were found in all four nitroplast genomes searched in six reading frames, whereas *rlmH* was found in none of 47, including these four. (b) Bars show each genome’s best match to the RlmH sequence profile in the six-frame search. The four nitroplast genomes scored 7, 7, 8, and 7 bits, compared with 109 bits for the *Prochlorococcus* genome, a positive control that encodes RlmH.

**Limitations.** Genome searches could miss a nitroplast enzyme that has changed its target to U1915. Proteins in one nitroplast genome without close matches in two relatives include 21 outside any Pfam family and an enzyme with a methyltransferase fold.

- **Data:** UCYN-A and comparison genomes (D1)
- **Inputs:** The nitroplast set comprised four genomes searched in six frames (GCF_000025125.1, GCF_020885515.1, GCA_051971635.1, GCA_051971645.1), seven other genomes (GCA_000737945.1, GCA_002380595.1, GCA_022450625.1, GCA_049116595.1, GCA_913046295.1, GCA_964002575.1, GCA_964012855.1), and 36 further assemblies. Comparisons used two relatives (GCF_001050835.1, GCF_029919255.1), *Prochlorococcus* (GCF_000018065.1), three *Synechocystis* sp. PCC 6803 assemblies (GCF_000009725.1, GCF_000284455.1, GCF_000340785.1), and 1,013 GTDB species representatives of Cyanobacteriales.
- **Method:** Each genome’s proteins, predicted with pyrodigal where needed, were searched with the RlmH profile (Pfam SPOUT_MTase) in pyhmmer at an E-value cutoff of 0.001. Matches of 50 bits or more were counted as *rlmH* (21 Cyanobacteriales species, 50–178 bits); weaker ones (83 species, 11–35 bits, among them two nitroplast species at 12 bits) were not. For six-frame searches, genomes were translated through stop codons, filters were relaxed, and the E-value cutoff was 10. Cyanobacteriales were surveyed from their existing protein annotations, and TrmD served as a positive control. Proteins of GCF_000025125.1 and GCF_020885515.1 were compared with those of the two relatives using phmmer (E-value cutoff 1e−6). A protein whose best bit score was below half its length was counted as unmatched and annotated with Pfam. The survey and the second test for a changed target, a modified form of the first, were exploratory, whereas the criterion for excess read starts in *Synechocystis* was specified in advance.
- **Outputs:** Each genome was scored for *rlmH*, and six-frame searches gave the best bit scores for the RlmH and RluD families. Length, Pfam domains, and homologs were recorded for each unmatched protein.

### E3. Host transcripts and DNA encode a candidate for the missing enzyme, an algal RlmH fused to the nitroplast targeting sequence.

The genome-reduced nitroplast [4] imports algal proteins [5], so a methyltransferase for its rRNA could come from the host. Such an arrangement is known in vertebrate mitochondria [6] and is predicted for the photosynthetic organelle of the amoeba *Paulinella* [7]. A possible parallel involves bacterial symbionts: the mealybug *Planococcus citri* carries an *rlmI*-like RNA methyltransferase gene of bacterial origin that has a recognizable eukaryotic signal peptide and is expressed about 26 times more strongly in the bacteriome than in the whole insect [8]. Candidates for the nitroplast’s methyltransferase were therefore sought among 3,615 predicted host proteins that carry uTP, the C-terminal nitroplast targeting sequence. These proteins, pooled from many samples, included 14 full-length sequences of an RlmH–uTP fusion (Fig. 4). The fusion is also encoded in host DNA and retains all 12 conserved residues of the RlmH family. In a phylogeny, the fusion fell among the RlmH proteins of haptophytes, the algal group that includes the host, as sister to the RlmH of *Phaeocystis* (branch support 0.89). Most other haptophyte copies (9 of 14) begin with a leader of 35–62 residues that could target them to the chloroplast. In the fusion, the corresponding region has only 17 residues, but *B. bigelowii* also expresses a second RlmH, which appears to have a chloroplast-type leader and to lack uTP. This form, inferred from two separate contigs, was found alongside the fusion in reanalyzed RNA-seq reads [9] from a cultured strain that has lost its nitroplast. Together, these results suggest that the fusion arose when a duplicate of the presumed chloroplast enzyme acquired uTP.

![RlmH of other haptophytes and an inferred host copy each begin with a leader and point by a dashed arrow to a chloroplast, whereas the fusion from another host lineage below them has only 17 residues before RlmH, ends in uTP and points by a dashed arrow to the nitroplast.](figures/ev-writer-chart.svg)

**Fig. 4.** The haptophyte *Braarudosphaera bigelowii* encodes the rRNA methyltransferase RlmH fused to uTP, the targeting sequence for its nitrogen-fixing organelle, the nitroplast. Most RlmH copies of other haptophytes (top) and an inferred second *B. bigelowii* RlmH (middle) begin with leaders that could target them to the chloroplast. The fusion (bottom, 14 full-length marine sequences from another host lineage, among 3,615 predicted uTP proteins) has a shorter N terminus and retains all 12 conserved RlmH residues, but its import and activity are untested. Dashes mark the inferred protein and the proposed duplication and targeting. Domains are not to scale.

**Limitations.** Neither import nor activity of the fusion has been tested. Its very hydrophobic, signal-peptide-like N terminus could send it elsewhere, and another host methyltransferase found in the nitroplast proteome [5] could modify the rRNA instead.

- **Data:** Cultured alga RNA reads (D5); Nitroplast proteome deposit (D6)
- **Inputs:** The 3,615 predicted host proteins were collected by searching 195 public assemblies from 29 projects with twelve published uTP sequences. Other RlmH sequences came from *E. coli* and from haptophytes, diatoms, and red algae in EukProt (including EP00964, EP00320, EP00908, EP00322, and EP00310). The remaining inputs were RNA reads of *B. bigelowii* KC1-P2 (DRR256530) [9] and the search database of the nitroplast proteome (44,283 sequences; Dryad 10.5061/dryad.2z34tmptf) [5].
- **Method:** RlmH domains found by hmmsearch (SPOUT_MTase profile) were aligned for the phylogeny if they reached 45 bits and 105 profile columns. A custom program searched assembled contigs of the cultured strain with the fusion protein. The algal RlmH was sought in the proteome database with a custom Smith-Waterman program and with DIAMOND (very-sensitive mode, E-value cutoff 0.001), and *Phaeocystis* and *E. coli* RlmH were added as positive controls.
- **Outputs:** Domain positions, conserved residues, leader length, identity, and phylogenetic placement were recorded for each RlmH sequence. The searches also gave the read depth of each contig and an alignment score for each sequence in the proteome database.

## Validation

_None._

## Follow-ups

*If the alga Braarudosphaera bigelowii supplies its nitrogen-fixing organelle with the rRNA methyltransferase RlmH…*

### Q1. Has the nitroplast gained other rRNA or tRNA modifications from enzymes that first served the chloroplast?

Protein import may give a young organelle new traits besides replacing lost ones. RlmH, rare among the nitroplast’s free-living relatives, apparently acquired its nitroplast targeting sequence as a copy of a presumed chloroplast enzyme, and other enzymes may have followed, since both organelles descend from cyanobacteria. A replacement chloroplast in the dinoflagellate *Karenia mikimotoi* likewise seems to use its predecessor’s RNA-editing pathway [10], and trypanosome mitochondria carry a tRNA modification that bacteria lack [11]. Further borrowed modifications could show that an older organelle shapes how a younger one makes proteins.

### Q2. Does a nitroplast protease switch on imported RlmH by cutting off its targeting sequence?

A targeting sequence could decide both where an enzyme goes and when it starts working. Bacterial RlmH needs its C-terminal tail for catalysis [3], so the algal enzyme’s C-terminal targeting sequence may obstruct the active site. A cut is plausible, because mitochondria and chloroplasts cleave N-terminal targeting sequences after import [12], and cyanobacterial proteases trim the C terminus of maturing hydrogenases [13]. Activation by cleavage could reveal how a young organelle comes to process imported proteins, perhaps by reusing an ancestral protease.

## Data sources

### D1. UCYN-A and comparison genomes

Eleven UCYN-A genomes plus *Prochlorococcus*, *Rippkaea*, and one *Crocosphaera* genome searched for *rlmH*

- [GCA_000737945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000737945.1/)
- [GCA_002380595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002380595.1/)
- [GCA_022450625.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022450625.1/)
- [GCA_049116595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049116595.1/)
- [GCA_051971635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051971635.1/)
- [GCA_051971645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051971645.1/)
- [GCA_913046295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_913046295.1/)
- [GCA_964002575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964002575.1/)
- [GCA_964012855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964012855.1/)
- [GCF_000025125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000025125.1/)
- [GCF_020885515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020885515.1/)
- [GCF_000018065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000018065.1/)
- [GCF_029919255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029919255.1/)
- [GCF_001050835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001050835.1/)

### D2. Sea RNA runs

Six public sea metatranscriptome runs containing nitroplast 23S rRNA reads, from four projects

- [SRR28369014](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369014)
- [SRR28369195](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369195)
- [SRR28369264](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28369264)
- [SRR27504699](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27504699)
- [SRR28431429](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28431429)
- [SRR40458645](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40458645)
- [PRJNA1088233](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1088233)
- [PRJNA1091352](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1091352)
- [PRJNA1062801](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1062801)
- [PRJNA1520463](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1520463)

### D3. Sorted-cell DNA runs

DNA reads of sorted UCYN-A cells, the unmodified-template control

- [SRR29740220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29740220)
- [SRR29740223](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29740223)

### D4. Control RNA runs

RNA reads of *Crocosphaera watsonii*, *Microcystis*, *Epithemia clementina*, and a *Crocosphaera* ribotype misread at U1915

- [SRR28353221](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28353221)
- [SRR28168971](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28168971)
- [SRR28374903](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28374903)
- [SRR30347337](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30347337)
- [SRR27504657](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27504657)

### D5. Cultured alga RNA reads

RNA reads of *Braarudosphaera bigelowii* strain KC1-P2, which has lost its nitroplast

- [DRR256530](https://www.ncbi.nlm.nih.gov/sra/?term=DRR256530)

### D6. Nitroplast proteome deposit

Coale 2024 host and UCYN-A protein search set and import candidates

- [10.5061/dryad.2z34tmptf](https://doi.org/10.5061/dryad.2z34tmptf)

## References

1. Ero et al. 2008, RNA. “Identification of pseudouridine methyltransferase in *Escherichia coli*.” Deletion, complementation, and in vitro assays showed that *E. coli* YbeA, renamed RlmH, N3-methylates pseudouridine 1915 of 23S rRNA, acting on 70S ribosomes rather than 50S subunits. [Link](https://doi.org/10.1261/rna.1186608)
2. Purta et al. 2008, RNA. “YbeA is the m3Ψ methyltransferase RlmH that targets nucleotide 1915 in 23S rRNA.” In *Escherichia coli*, *ybeA* (renamed *rlmH*) was required for m3Ψ1915 methylation of 23S rRNA, with homologs in most bacterial lineages but essentially absent from archaea and eukaryotes, apart from orthologs in plant chloroplasts; it noted cyanobacterial genomes with *rluD* but no *rlmH*. [Link](https://doi.org/10.1261/rna.1198108)
3. Koh et al. 2017, Scientific Reports. “Small methyltransferase RlmH assembles a composite active site to methylate a ribosomal pseudouridine.” Structural and kinetic work on *Escherichia coli* RlmH noted that 23S rRNA U1915 is pseudouridylated then N3-methylated to m3Ψ, a conversion widely conserved among eubacteria. [Link](https://doi.org/10.1038/s41598-017-01186-5)
4. Thompson et al. 2012, Science. “Unicellular Cyanobacterium Symbiotic with a Single-Celled Eukaryotic Alga.” Showed that the genome-reduced nitrogen-fixing cyanobacterium UCYN-A lives in mutualistic symbiosis with a unicellular prymnesiophyte alga, exchanging fixed nitrogen for fixed carbon. [Link](https://doi.org/10.1126/science.1222700)
5. Coale et al. 2024, Science. “Nitrogen-fixing organelle in a marine alga.” Showed that the nitrogen-fixing cyanobacterium UCYN-A is integrated into algal cell architecture and division and imports algal-encoded proteins, qualifying as an early-stage organelle, the nitroplast. [Link](https://doi.org/10.1126/science.adk1075)
6. Bar-Yaacov et al. 2016, PLoS Biology. “Mitochondrial 16S rRNA Is Methylated by tRNA Methyltransferase TRMT61B in All Vertebrates.” Vertebrate mitochondrial 16S rRNA was found to be methylated by the tRNA methyltransferase TRMT61B. [Link](https://doi.org/10.1371/journal.pbio.1002557)
7. Lhee et al. 2020, Molecular Biology and Evolution. “Amoeba Genome Reveals Dominant Host Contribution to Plastid Endosymbiosis.” A *Paulinella micropora* genome predicted 291 chromatophore-targeted proteins in silico, 208 forming an ancestral organelle proteome, including nucleotide metabolism and oxidative stress functions. [Link](https://doi.org/10.1093/molbev/msaa206)
8. Husnik et al. 2013, Cell. “Horizontal Gene Transfer from Diverse Bacteria to an Insect Genome Enables a Tripartite Nested Mealybug Symbiosis.” Found that the genome of the mealybug *Planococcus citri* carries at least 22 expressed genes acquired from diverse bacteria, most of which likely complement genes missing from its nested bacterial symbionts. One of the 22 is an *rlmI*-like RNA methyltransferase. [Link](https://doi.org/10.1016/j.cell.2013.05.040)
9. Suzuki et al. 2021, Frontiers in Plant Science. “Unstable Relationship Between Braarudosphaera bigelowii (= Chrysochromulina parkeae) and Its Nitrogen-Fixing Endosymbiont.” Some cultured *Braarudosphaera bigelowii* strains lost their UCYN-A2-like endosymbiont, and RNA-seq of a symbiont-free strain showed no endosymbiotic gene transfer, suggesting an unstable relationship. [Link](https://doi.org/10.3389/fpls.2021.749895)
10. Dorrell and Howe 2012, Proceedings of the National Academy of Sciences. “Functional remodeling of RNA processing in replacement chloroplasts by pathways retained from their predecessors.” In *Karenia mikimotoi*, transcripts of the replacement chloroplast were edited and given poly(U) tails, as in ancestral dinoflagellate chloroplasts but not in the replacement’s free-living relatives. [Link](https://doi.org/10.1073/pnas.1212270109)
11. Sample et al. 2015, Nucleic Acids Research. “A common tRNA modification at an unusual location: the discovery of wyosine biosynthesis in mitochondria.” Wyosine, a tRNA modification absent from bacteria, was found in mitochondria of kinetoplastids (the trypanosome group), and phylogeny suggested that the wyosine pathway evolved through gene duplication. [Link](https://doi.org/10.1093/nar/gkv286)
12. Garrido et al. 2022, Genome Biology and Evolution. “The Evolutionary History of Peptidases Involved in the Processing of Organelle-Targeting Peptides.” Eukaryotes were inferred to have acquired the peptidases that cleave and degrade N-terminal targeting peptides at the time of the mitochondrial and chloroplast endosymbioses. [Link](https://doi.org/10.1093/gbe/evac101)
13. Devine et al. 2009, BMC Microbiology. “Diversity and transcription of proteases involved in the maturation of hydrogenases in Nostoc punctiforme ATCC 29133 and Nostoc sp. strain PCC 7120.” In cyanobacteria, the specific proteases HupW and HoxW were described as completing maturation of nickel-iron hydrogenase large subunits by cleaving their C termini. [Link](https://doi.org/10.1186/1471-2180-9-53)

## Related conjectures

- [181. A ciliate may have turned an aerobic bacterium into an organelle using an N-terminal targeting sequence](../../07-cellular-complexity/181-candidate-organelle-in-a-ciliate/conjecture.md)
- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)
- [2. Frameshifted chloroplast genes in some *Cladophora* algae may yield in-frame mRNAs that lack the inserted nucleotides](../../03-splicing/002-frameshifted-chloroplast-genes/conjecture.md)
- [261. Hypervariable box C/D snoRNA-like guides may target mRNAs of strain-variable genes in two marine algae](../../02-gene-editors/261-algal-snorna-like-guide-libraries/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The nitroplast, a nitrogen-fixing organelle, may import an algal methyltransferase to modify its ribosomal RNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/219

---
id: 274
title: "*Eremothecium* fungi may have domesticated the mobile-element nuclease Fanzor2 together with its guide RNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Fungi", "Genome rearrangement", "Mobile elements", "RNA-guided systems", "CRISPR", "Mobile genetic elements", "TnpB and Fanzor", "Domesticated genes", "Guide RNAs", "Nucleases", "Evolutionary genomics", "RNA biology", "domestication", "Fanzor nuclease", "mating type", "Eremothecium (Ashbya) fungi, budding yeasts", "Genes and RNA", "Proteins", "Evolution", "Genomes", "Structures"]
related: [283, 284, 201, 198]
version: 1
released_at: "2026-12-17T16:21:44Z"
source: "https://conjectures.claude.com/genome-gazing/274"
---

# 274. *Eremothecium* fungi may have domesticated the mobile-element nuclease Fanzor2 together with its guide RNA

## Teaser

Fanzor2 genes normally belong to mobile elements, but six *Eremothecium* genomes each carry one copy at the same locus, beside a candidate guide RNA.

## Significance if true

Fanzors are eukaryotic nucleases that cut DNA at sites specified by a guide RNA. They are typically encoded by mobile elements and are not known to serve their hosts. If the conjecture is correct, a domesticated Fanzor would instead act as a host enzyme in *Eremothecium* fungi, relatives of baker’s yeast. These fungi keep mating-type cassettes but, like their *Kluyveromyces* and *Lachancea* relatives, lack the switching nuclease HO, and switching has not been directly observed in *Eremothecium*. Fanzor2 could make the DNA break that would initiate it, a task that known yeast nucleases perform without a guide. DNA cleavage by a nuclease bound to its own guide RNA would then be part of a eukaryotic life cycle.

## Summary

Like other Fanzors [1][2], Fanzor2 needs a guide RNA, which mobile elements encode at the 3′ end of the nuclease gene. Earlier surveys found a Fanzor2 gene in *Eremothecium* [3] and flagged it as possibly domesticated, without proposing a function [4]. Six genome assemblies from four *Eremothecium* lineages now show that this gene has remained at one locus and retained its catalytic residues (Fig. 1a). The DNA just downstream encodes a candidate guide RNA, and public RNA-seq shows abundant RNA over this region in three of these lineages, separate from the Fanzor2 mRNA in two. This RNA contains a predicted fold with a conserved core, in which 23 of 28 substitutions preserve base pairing, compared with 10 expected by chance. Weaker evidence hints at a link to mating: the gene shares a promoter motif with mating genes, and the RNA partly matches the mating-type locus. *Eremothecium* may thus have domesticated Fanzor2 as a host nuclease guided by this RNA, with the mating-type locus as one possible target (Fig. 1a).

![A mobile element carries Fanzor2 and its guide RNA between loci with no known host role, whereas Eremothecium keeps the gene at one locus beside a candidate guide RNA and may use it to cut the mating-type locus and switch mating type, above bar charts of the protein's slow evolution and the RNA's conserved base pairing.](figures/figure.svg)

**Fig. 1.** *Eremothecium* fungi may have domesticated Fanzor2 as an RNA-guided host nuclease. (a) Fanzor2 is typically encoded by mobile elements with no known host role (left), but in six genomes from four *Eremothecium* lineages, its gene remains at one locus beside a candidate guide RNA detected in 3 of 4 lineages. This RNA could direct Fanzor2, whose catalytic residues are intact, to cut the mating-type locus and initiate mating-type switching, although the RNA matches that locus only at chance level in one of two clades. Solid lines mark observations, and dashed lines mark proposals. (b) Fanzor2 has accumulated 0.390 amino acid substitutions per site across the genus, compared with a median of 0.833 for other genes from the same six genomes. (c) In the candidate guide RNA’s core (the conserved helices of its predicted fold), 23 of 28 substitutions preserve predicted base pairing, compared with 10 expected by chance, that is, if substitutions accumulated regardless of pairing.

## Outcome

_None._

## Evidence

### E1. Six *Eremothecium* genome assemblies each carry one slowly evolving Fanzor2 gene at the same locus, with its catalytic residues intact.

The six assemblies represent four lineages of the genus: the *Ashbya* group, *E. cymbalariae*, *E. coryli*, and *E. sinecaudum*. In all four, the Fanzor2 gene lies between *OAZ1* and *CWC21*, as previously recorded for three species [5]. By contrast, it was not found at this locus in any of 41 genomes from nine other genera. This distribution indicates that the gene was gained on the branch leading to *Eremothecium*. Since that gain, all four lineages have retained the Asp–Glu–Asp triad that the RuvC nuclease domain needs to cleave DNA. The gene has a frameshift in the *E. cymbalariae* assembly, but this is probably a sequencing error, as public reads from wild *E. cymbalariae*-like yeasts (six fragments from three studies) show an open reading frame. A possible frameshift in an *Ashbya*-like yeast, seen in two RNA fragments, remains unresolved.

The protein as a whole has evolved slowly across the genus, at about half the median rate of reference genes from the same genomes (0.390 compared with 0.833 amino acid substitutions per site; Fig. 1b). The ratio of nonsynonymous to synonymous divergence (dN/dS) between *Ashbya gossypii* and *A. aceri* was also below the reference median (0.038 compared with 0.060), but mainly because synonymous divergence (dS) was high. Between two genomes filed as *E. coryli* (about 9% divergent), however, dS was below the median, yet dN/dS was still only about 0.02 (based on five amino acid changes), lower than in about 90% of genes. The slow protein evolution and low dN/dS values are consistent with the purifying selection previously reported for the *A. gossypii* gene [4].

**Limitations.** Conservation alone does not show that the gene is domesticated rather than selfish. The Fanzor2 protein was expected to covary with its candidate guide RNA, but seven low-powered tests did not detect this.

- **Data:** NCBI genome assemblies; SRA metagenome reads; SRA plant sequencing reads; Outgroup fungal genomes
- **Inputs:** The six assemblies are those of *A. gossypii* ATCC 10895 (GCF_000091025.4) and FDAG1 (GCA_000968835.1), *A. aceri* (GCA_000412225.2), *E. cymbalariae* (GCF_000235365.1), *E. coryli* (GCA_000710315.1), and *E. sinecaudum* (GCF_001548555.1). Forty-one genomes from nine other genera served as outgroups. Further Fanzor2 sequences came from a second genome filed as *E. coryli* (GCA_062053292.1), metagenome contigs (SRR24994263), and plant sequencing runs (SRR24758205, SRR31190754, SRR31190756, DRR1020574–DRR1020576, SRR11191066, SRR15569066, SRR18210040). The reference genes were 4,027 single-exon genes of *A. gossypii*, including 2,919 shared by the six assemblies.
- **Method:** Genomes were translated in six frames, and orthologs were recognized by shared five-residue words and aligned semi-globally with custom programs (minimum coverage 85%). Substitutions per site across the genus (tree length) came from a non-negative least-squares fit of Kimura amino acid distances to a fixed tree. The rate on each branch was measured against 390 genes with a comparable tree length. Both direct counts and a codon model were used to estimate dN/dS. Covariation was sought among 35 protein–RNA pairs, in seven tests specified in advance. A limited literature search did not reveal a host function for any Fanzor.
- **Outputs:** For each genome, Fanzor2 copy number, location, and RuvC residues. For each outgroup, whether the locus is occupied. For each gene, pairwise dN/dS, tree length, and relative branch rates.

### E2. Alignments and public RNA-seq reveal a candidate guide RNA downstream of the Fanzor2 gene, conserved in its predicted fold and detected in three of four lineages.

The candidate RNA comes from block B, a previously annotated conserved sequence beginning about 250–465 nucleotides (nt) past the Fanzor2 stop codon. If block B folds as RNA, substitutions should tend to preserve its predicted base pairs. Across eight aligned sequences, 23 of 28 single substitutions in the core helices preserved pairing, compared with 10 expected by chance (*P* about 0.0002; Fig. 1c). Across all 52 predicted pairs, 27 substitutions preserved pairing and 17 broke it. In four further lineages, 18 of 29 substitutions (62%) preserved pairing, below the expected 70% but above the median of 39% for permuted pairings (*P* = 0.004). Block B also ranked first for preserved pairing among 326 conserved blocks in four genomes, a set that included tRNAs and small nuclear RNAs, although one small nuclear RNA block came close. Block B’s core pairs contained G·U 67 times but never the mismatch A·C (79 and 4 times, respectively, across all 52 pairs), which indicates that the Fanzor2 strand is the one that folds. Near the fold’s 3′ end, 21 unpaired nucleotides form the proposed guide segment, which would bind target DNA. Related Fanzor2 guide RNAs have a similar overall layout, which weakly supports this role, but most have a hairpin that the *Eremothecium* RNA lacks.

A guide must also be transcribed, so block B transcripts were sought in public RNA-seq of plants carrying wild yeasts. Yeasts resembling *E. cymbalariae* and *E. coryli* expressed an RNA that is separate from Fanzor2 mRNA and spans block B on the strand predicted to fold. Across four *E. cymbalariae*-like runs, block B RNA ranked among the top 3–24% of yeast genes by read count, whereas Fanzor2 mRNA was almost absent. One run from an *Ashbya*-like yeast also contained block B RNA, although its reads did not cross the guide segment. In poly(A)-selected reads of an *E. sinecaudum*-like yeast, however, block B RNA was scarce or absent (5 read pairs over 300 nt, compared with a median of 19 per gene), although an untailed form could be missed.

In the *E. cymbalariae*- and *E. coryli*-like yeasts, the block B transcript is about 350 nt long, roughly twice the length predicted for the guide RNA. Of the transcript’s 38 poly(A) tails, 25 joined 10–20 nt past the guide segment (13 of 26 excluding those at a genomic A tract). In RNA ending there, a weak predicted helix can still close around the guide, hindering but not barring its pairing with target DNA. In *E. cymbalariae*-like yeasts, many RNA-seq fragments stopped earlier, at or soon after the start of the guide segment. Of the fragments spanning the 8 nt before the guide, 58 of 69 in goji ended by guide nucleotide 3, and about half in maple ended by nucleotide 9. These stops could be true ends of RNAs that lack most of the guide, or breaks from library preparation. Together, conserved pairing and transcription suggest that block B encodes a folded RNA.

**Limitations.** The RNA is abundant where Fanzor2 mRNA is nearly absent, so it could function independently. A pull-down of *Eremothecium* Fanzor2 identified no noncoding RNA (patent application US20250304934A1), although the constructs may have lacked block B.

- **Data:** NCBI genome assemblies; SRA metagenome reads; SRA plant RNA-seq reads; Protein Data Bank
- **Inputs:** The eight aligned sequences came from the six assemblies and from contigs of public runs (SRR24994263, SRR35336433). Pairing was retested in four further lineages (SRR30186934, SRR11840508, SRR28909775, SRR41825694). Pairing was also ranked among 326 conserved blocks from four genomes. Comparisons used the RNA-encoding ends of related mobile Fanzor2 elements (29 lineages) and the solved ApmFz2 complex (PDB 9B0L). Transcripts were sought in RNA-seq of maple seed (SRR24758194, SRR24758197, SRR24758205, SRR24758207), *Senna* (SRR11730474), mung bean (SRR17531649–SRR17531651), goji (DRR1020574–DRR1020576), bitter gourd (SRR18210040), and foxtail millet (13 runs of SRP262374).
- **Method:** The alignment was folded by a custom minimum-free-energy program that combines simplified energies with a covariance term. Each substitution was placed on the species tree and scored for whether it preserved a pair. The core (44 of the 52 predicted pairs) was an exploratory choice. To obtain the *P* value, evolution from the reconstructed ancestor was simulated 400,000 times, with the observed number of substitutions on each branch (transition fraction 0.46) and helices chosen anew each time. The further lineages were tested against permuted pairings and a 70% threshold specified in advance. Read pairs from eight RNA-seq runs were mapped to the loci of *E. cymbalariae* and *E. coryli*, and three goji runs supplied further fragment ends. The runs with *Ashbya*-like and *E. sinecaudum*-like yeasts were unstranded. Other yeast genes served as the reference for abundance, and untemplated A tracts marked poly(A) sites.
- **Outputs:** The consensus fold of block B and, for each helix, the numbers of pair-preserving and pair-breaking substitutions.

### E3. Promoter sequences from three species show that the Fanzor2 gene, like mating genes, has a candidate repressor-binding site that could confine expression to haploid cells.

In diploid budding yeasts, the a1-α2 heterodimer represses haploid-specific genes, including the gene for HO, the nuclease that initiates mating-type switching. A conserved a1-α2 binding site upstream of the Fanzor2 gene would therefore suggest that this gene is also haploid-specific (Fig. 2). All six *Eremothecium* assemblies had a candidate a1-α2 site in this region, matching 9–12 of the 12 consensus positions. However, close matches are common in any one genome: 8–10% of promoters match at least 10 positions. To single out conserved sites, 4,079 ortholog groups were ranked by the total number of positions matched across three species (*A. gossypii*, *E. sinecaudum*, and *E. cymbalariae*). The Fanzor2 gene ranked near the top, alongside three genes in the mating pheromone pathway (*STE4*, *STE5*, and *STE18*; Fig. 2). Its high rank remained significant after correction for multiple testing (*P* = 0.014) and persisted under three alternative scoring methods. In RNA-seq of wild yeasts that express both a1 and α2, Fanzor2 mRNA was scarce. Repression by a1-α2 could explain this scarcity, although antisense RNA covered the gene in one lineage. Overall, the promoter hints at a role for Fanzor2 in haploid cells.

![With gene maps proposing that Fanzor2 is on in haploid cells and off in diploid cells, a dot plot of promoter matches to the a1-α2 site places Fanzor2 (33 of 36) among the mating genes STE18 (31), STE5 (32) and STE4 (34), ahead of a gene sharing the STE18 site (31), the next six genes (30) and most of 4,079 genes (24–27).](figures/ev-promoter-chart.svg)

**Fig. 2.** Like three mating genes, the Fanzor2 gene has a candidate binding site for the a1-α2 repressor. In the untested model (top), a1-α2 represses Fanzor2 in diploid cells, confining expression to haploid cells. Scores (bottom) count how many of 12 a1-α2 consensus positions each promoter’s best site matches, summed over three *Eremothecium* species. Fanzor2 scores 33 of 36, whereas *STE4*, *STE5*, and *STE18* score 34, 32, and 31. The remainder of the 4,079 ranked genes form the control, in which one gene sharing the *STE18* site scores 31, the next six score 30, and most score 24–27. The *P* value for Fanzor2’s rank is corrected for multiple testing.

**Limitations.** A candidate binding site does not establish that expression is haploid-specific. Fanzor2’s high rank depends on summing across species: in *A. gossypii* alone, 236 genes match the consensus as well as its conserved site does.

- **Data:** NCBI genome assemblies; SRA metagenome reads; SRA plant RNA-seq reads
- **Inputs:** The ranking used DNA upstream of 4,079 groups of one-to-one orthologs in *A. gossypii* (GCF_000091025.4), *E. sinecaudum* (GCF_001548555.1), and *E. cymbalariae* (GCF_000235365.1). The Fanzor2 promoter was examined in all six assemblies and a metagenome (SRR24994263). Expression was measured in RNA-seq of maple seed (SRR24758194, SRR24758197, SRR24758205, SRR24758207), goji (DRR1020574–DRR1020576), and foxtail millet (the eight runs of SRP262374 richest in yeast reads).
- **Method:** Up to 800 nt upstream of each start codon, both strands were searched for the a1-α2 consensus (CRTGT-N7-TACATCA) with a custom program. Each gene’s best site scored up to 12 in each species, and the three scores were added. The frequency of matches in a single genome was measured within 600 nt of the start codon. The correction for multiple testing covered the different motifs and statistics tried. The three alternative methods searched a uniform 400-nt window, scored sites with a *Saccharomyces cerevisiae* weight matrix, or adjusted for sequence length.
- **Outputs:** Each gene’s best site in each species, with its position and score, and a ranking of ortholog groups by total score.

### E4. Genome scans point to the mating-type locus as a possible target, but its match to the proposed guide is at chance level in one of two clades.

The candidate a1-α2 binding site in the Fanzor2 promoter raised the possibility that the nuclease targets the mating-type locus. In *Eremothecium*, this locus occurs in several copies (cassettes), although these fungi lack the nuclease HO [6]. To identify candidate targets, whole genomes were scanned for sites that match the proposed guide segment and recur across lineages. In each of four scans, the best such site lay in the cassettes, at the end of their shared region X (Fig. 3). A cut there, 12–19 nt before the mating-type-specific region, could initiate mating-type switching, as cuts by HO [7] or the domesticated transposase Kat1 [8] do in related yeasts. In one clade (*E. sinecaudum* and *E. coryli*), the guide segment would form 14 consecutive base pairs with X, including one G·U pair (Fig. 3). The adjoining triplet, ACG, is a candidate for the target-adjacent motif (TAM) that a Fanzor also requires. Only 1–2% of shuffled guides found an equally good site beside ACG, although the match was unremarkable when the TAM was ignored.

Related families, however, argue against ACG as the TAM. The nuclease’s Glu194, an acidic residue, matches the residue that contacts the TAM’s central base pair in the Fanzor2 enzyme ApmFz2. None of 29 families with an acidic residue at this position had a TAM with a central C, compared with 19 of 81 other families. The contrast was weaker when the 104 families first compared were counted by clade (0 of 14 compared with 7 of 30; one-sided *P* = 0.053), and the acidic families may represent few independent lineages. The match to X was also shorter in the other *Eremothecium* clade (*Ashbya* and *E. cymbalariae*). There, the guide segment would form just 9 consecutive pairs, no better than the best matches of shuffled guides (Fig. 3). Moreover, characterized Fanzor2 enzymes are not fully active with 9-nt guides [1]. With pairing from guide nucleotide 1, the match to the end of X did not consistently exceed chance across the four scans. When pairing was assumed to start one nucleotide before the guide segment, 22% of shuffled guides found an equally good match in one genome scan and 0–1.5% did so in the other three. Finally, the guide segment does not covary with its proposed target. This target lies in the *MATa2* coding sequence, at or beside the start of *RNH203*, so the end of X may be conserved because of either gene. Overall, the scans give only weak support for this target, and both the family comparison and the lack of covariation weigh against it.

![A map places the best recurring site at the end of region X of the mating-type locus, and two bars show that the proposed guide would form 14 consecutive pairs in E. sinecaudum and E. coryli, above chance only when the adjoining ACG is required, but 9 in Ashbya and E. cymbalariae, no better than shuffled guides.](figures/ev-match-chart.svg)

**Fig. 3.** Genome scans weakly support the mating-type locus as a Fanzor2 target. The map places the best guide match recurring across lineages in region X, which all copies of the locus share. Below, bars count predicted consecutive base pairs between X and the proposed guide RNA in two *Eremothecium* clades. Shuffled guides, whose nucleotides are reordered, define chance matching. The 14-pair match in *E. sinecaudum* and *E. coryli*, including one G·U, exceeds chance only when ACG, the candidate target-adjacent motif (TAM), is required, whereas the 9-pair match in *Ashbya* and *E. cymbalariae* is at chance level.

**Limitations.** The match could reflect chance, because the guide segment was not defined independently of it. The mating-type site met none of five definitions of a true target, each requiring 12 consecutive base pairs in both clades.

- **Data:** NCBI genome assemblies; Fanzor/TnpB protein sequences; Protein Data Bank
- **Inputs:** The scans used the genomes and proposed guides of the four lineages. Of the 21 cassettes, two came from *E. cymbalariae* (its assembly lacks the reported *HMRa* [6]), three from *E. coryli*, and four from each of the other four assemblies. TAM recognition was assessed from the ApmFz2 structure (PDB 9B0L) and from 110 families of Fanzor2 and TnpB proteins, whose TAMs are mostly inferred.
- **Method:** In the blind scans, custom programs matched each lineage’s guide (beginning 5′-ACCACAUAA) against both strands of its genome, with no TAM requirement. For each of several starts, the top site recurring at orthologous positions was tested against 200–400 sets of shuffled guides. In separate searches, matches over 12–15 nt had to lie beside ACG, AAC (the TAM for a start one nucleotide earlier), or a looser form of these motifs. Fisher’s exact test related the residue equivalent to Glu194 (Glu260 in ApmFz2) to the central TAM nucleotide. The match to X was exploratory, whereas the thresholds of each scan and the five sequence-blind definitions of a target (12 consecutive pairs, at most one G·U) were specified in advance. The boundaries of the guide segment were also exploratory.
- **Outputs:** For each scan and start, the top recurring site and how often shuffled guides equaled it. For each genome, the pairing with X and any competing sites. For each family, the central TAM nucleotide and the residue equivalent to Glu194.

## Validation

_None._

## Follow-ups

*If Eremothecium fungi have domesticated the RNA-guided nuclease Fanzor2 from a mobile element…*

### Q1. Did Fanzor2 acquire its guide sequence when a mobile ancestor inserted into the mating-type locus?

To serve its host, a selfish nuclease must gain a useful target. Fanzor’s bacterial relative TnpB records its transposon’s insertion site in its guide [9] and cuts vacant sites, maintaining the transposon [10] through recombination. If Fanzor2 cuts the mating-type locus, its guide sequence may be flanking DNA that was moved with the gene, by rearrangement rather than transposition, from an old insertion at that locus, where the yeast *Kluyveromyces lactis* can switch mating type by cutting probable transposon remnants [8]. An answer could show whether a chance insertion turned transposon maintenance into mating-type switching.

### Q2. Does trimming of the long guide transcript control when Fanzor2 can cut DNA?

Any domesticated nuclease must be kept from cutting at the wrong time. In two *Eremothecium* lineages, the candidate guide’s transcript is roughly twice the predicted length and might be an inactive precursor. Fanzor2 could trim it, much as prokaryotic TnpB can process its guide from its own, potentially inhibitory mRNA [11], or host enzymes could trim it, much as the RNA exosome of baker’s yeast processes telomerase RNA [12]. An answer could show whether the host tamed this nuclease partly through its RNA.

## Data sources

### D1. Eremothecium genome assemblies

Six assemblies of five *Eremothecium* species, *A. gossypii* in two strains, and a second genome filed as *E. coryli*

- [GCF_000091025.4](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000091025.4/)
- [GCA_000968835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000968835.1/)
- [GCA_000412225.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000412225.2/)
- [GCF_001548555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001548555.1/)
- [GCF_000235365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000235365.1/)
- [GCA_000710315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000710315.1/)
- [GCA_062053292.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062053292.1/)

### D2. E. sinecaudum GenBank records

Chromosome and mitochondrial records of *E. sinecaudum* ATCC 58844 with the depositors’ conserved-sequence mark

- [CP014242](https://www.ncbi.nlm.nih.gov/nuccore/CP014242)
- [CP014243](https://www.ncbi.nlm.nih.gov/nuccore/CP014243)
- [CP014244](https://www.ncbi.nlm.nih.gov/nuccore/CP014244)
- [CP014245](https://www.ncbi.nlm.nih.gov/nuccore/CP014245)
- [CP014246](https://www.ncbi.nlm.nih.gov/nuccore/CP014246)
- [CP014247](https://www.ncbi.nlm.nih.gov/nuccore/CP014247)
- [CP014248](https://www.ncbi.nlm.nih.gov/nuccore/CP014248)
- [CP014249](https://www.ncbi.nlm.nih.gov/nuccore/CP014249)
- [NC_030895.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_030895.1)

### D3. Sequencing runs with yeast contigs

A metagenome run and a wild citrus RNA-seq run (filed as genomic DNA) holding contigs of unnamed *Eremothecium* lineages

- [SRR24994263](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24994263)
- [SRR35336433](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35336433)

### D4. Plant sequencing runs

Plant samples carrying *E. cymbalariae*-like, *E. coryli*-like, *Ashbya*-like, or *E. sinecaudum*-like yeasts

- [SRR24758194](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758194)
- [SRR24758197](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758197)
- [SRR24758205](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758205)
- [SRR24758207](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24758207)
- [SRR11730474](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11730474)
- [SRR17531649](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17531649)
- [SRR17531650](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17531650)
- [SRR17531651](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17531651)
- [SRR31190754](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31190754)
- [SRR31190756](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31190756)
- [DRR1020574](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1020574)
- [DRR1020575](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1020575)
- [DRR1020576](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1020576)
- [SRR11191066](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11191066)
- [SRR15569066](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15569066)
- [SRR18210040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18210040)
- [SRR11814697](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814697)
- [SRR11814711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814711)
- [SRR11814787](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814787)
- [SRR11814790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814790)
- [SRR11814794](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814794)
- [SRR11814797](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814797)
- [SRR11814808](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814808)
- [SRR11814815](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814815)
- [SRR11814846](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814846)
- [SRR11814857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814857)
- [SRR11814870](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814870)
- [SRR11814930](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814930)
- [SRR11814964](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11814964)

### D5. Outgroup yeast genomes

Annotated budding-yeast assemblies without the gene, used for comparison

- [GCF_000146045.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/)
- [GCF_000002515.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002515.2/)
- [GCF_000142805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000142805.1/)
- [GCF_000026365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000026365.1/)

## References

1. Saito et al. 2023, Nature. “Fanzor is a eukaryotic programmable RNA-guided endonuclease.” Eukaryotic Fanzor proteins cleaved dsDNA guided by omegaRNA and edited human cells, with activity emerging at 7–10-nt guides and plateauing around 11–13 nt (11–12 nt for two Fanzor2 enzymes). [Link](https://doi.org/10.1038/s41586-023-06356-2)
2. Jiang et al. 2023, Science Advances. “Programmable RNA-guided DNA endonucleases are widespread in eukaryotes and their viruses.” Surveyed diverse Fanzors across eukaryotes and viruses, finding transposase associations and multiple evolutionary radiations, and showed they are RNA-guided DNA endonucleases that edit human cell genomes. [Link](https://doi.org/10.1126/sciadv.adk0171)
3. Bao & Jurka 2013, Mobile DNA. “Homologues of bacterial TnpB_IS605 are widespread in diverse eukaryotic transposable elements.” Homology searches identified TnpB-like Fanzor1 and Fanzor2 proteins in 26 eukaryotic genomes and 18 dsDNA viruses, with several species carrying a single Fanzor family. [Link](https://doi.org/10.1186/1759-8753-4-12)
4. Gilbert & Cordaux 2013, Genome Biology and Evolution. “Horizontal Transfer and Evolution of Prokaryote Transposable Elements in Eukaryotes.” Screening 430 eukaryote genomes found 80 horizontally transferred IS607-like sequences in 14 species, with selection analyses suggesting recent transfer and/or domestication into new eukaryote genes. [Link](https://doi.org/10.1093/gbe/evt057)
5. Wendland & Walther 2014, Genome Biology and Evolution. “Chromosome Number Reduction in *Eremothecium coryli* by Two Telomere-to-Telomere Fusions.” Reported the *Eremothecium coryli* genome; a supplementary gene-order table lists the gene between *OAZ1* and *CWC21* in three species without discussing it. [Link](https://doi.org/10.1093/gbe/evu089)
6. Wendland & Walther 2011, G3: Genes, Genomes, Genetics. “Genome Evolution in the Eremothecium Clade of the Saccharomyces Complex Revealed by Comparative Genomics.” Sequencing the *Eremothecium cymbalariae* genome revealed a MAT locus with HMLα and HMRa silent cassettes on CHR1 and no *HO* homolog, proposing mating-type switching studies. [Link](https://doi.org/10.1534/g3.111.001032)
7. Hanson & Wolfe 2017, Genetics. “An Evolutionary Perspective on Yeast Mating-Type Switching.” Reviewed the function and evolution of mating-type switching components in *Saccharomyces cerevisiae*, *Schizosaccharomyces pombe*, *Kluyveromyces lactis* and methylotrophic yeasts, including cassette silencing and MAT cleavage. [Link](https://doi.org/10.1534/genetics.117.202036)
8. Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” Showed that domesticated hAT transposase Kat1 switched *Kluyveromyces lactis* from MATa to MATα by cutting hairpin-capped double-strand breaks at ancient transposon remnants, requiring a programmed frameshift. [Link](https://doi.org/10.1073/pnas.1406027111)
9. Mears et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “RNA-guided nucleases enable a gene drive of insertion sequences in plasmids.” Bacterial TnpB recorded its transposon’s insertion site in its guide RNA and cleaved plasmids lacking the element, spreading the element through the plasmid population. [Link](https://doi.org/10.1101/2025.02.20.638934)
10. Žedaveinytė et al. 2024, Science. “Antagonistic conflict between transposon-encoded introns and guide RNAs.” Bacterial IS605-family TnpB proteins were described as homing endonucleases that used transposon-encoded guides to cleave vacant genomic sites, maintaining the transposon through homologous recombination. [Link](https://doi.org/10.1126/science.adm8189)
11. Nety et al. 2023, The CRISPR Journal. “The Transposon-Encoded Protein TnpB Processes Its Own mRNA into ωRNA for Guided Nuclease Activity.” Purified TnpB generated its guide RNA from its own mRNA by 5′ processing, and a region of that mRNA inhibited DNA cleavage, a potential regulatory mechanism. [Link](https://doi.org/10.1089/crispr.2023.0015)
12. Coy et al. 2013, PLoS ONE. “The Sm Complex Is Required for the Processing of Non-Coding RNAs by the Exosome.” In *Saccharomyces cerevisiae*, the exosome processed telomerase RNA from a polyadenylated precursor into its mature form, a step that required an intact binding site for Sm proteins. [Link](https://doi.org/10.1371/journal.pone.0065606)

## Related conjectures

- [283. Nature has fused some Fanzors to nucleic acid-modifying enzymes, as labs do with Cas9](../../02-gene-editors/283-enzymes-fused-to-fanzors/conjecture.md)
- [284. Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs](../../02-gene-editors/284-archaeal-tnpb-relatives-and-trna/conjecture.md)
- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [198. Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases](../../05-genome-rearrangement/198-homing-endonucleases-and-recombination-hot-spots/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). *Eremothecium* fungi may have domesticated the mobile-element nuclease Fanzor2 together with its guide RNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/274

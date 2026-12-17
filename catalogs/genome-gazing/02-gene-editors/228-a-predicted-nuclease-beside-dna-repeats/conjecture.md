---
id: 228
title: "A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Genome rearrangement", "DNA/RNA binding", "DNA-binding and RNA-binding proteins", "Tandem repeats", "Nucleases", "Mutation", "DNA-binding proteins", "Microbial genomics", "Bacterial gene regulation", "simple sequence repeats", "sigma-54", "GIY-YIG nuclease", "Bacteria of many phyla, outside Campylobacterota", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "Protein databases"]
related: [51, 301, 282, 231]
version: 1
released_at: "2026-12-17T16:21:12Z"
source: "https://conjectures.claude.com/genome-gazing/228"
---

# 228. A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats

## Teaser

Almost all AAG and AAGC repeats near its gene begin beside a possible binding site that resembles half of a sigma-54 promoter.

## Significance if true

Simple sequence repeats switch or tune bacterial genes by gaining or losing repeat units, changes thought to arise mainly from replication slippage. If the conjecture is correct, a predicted nuclease in some bacteria would bind beside specific repeats, mostly near its own gene, and make them change more often. Because these repeats usually lie in or near genes for sensor proteins, the changes could alter the sensors or their expression. A single protein would thus help determine where a genome varies.

## Summary

Bacteria have highly mutable loci [1] and undergo phase variation [2], which in *Campylobacter jejuni* arises mainly from slippage at repeats [3], but nucleases can also affect repeat length. For example, RNase III is reportedly required for changes in one *Haemophilus* repeat [4], and in yeast, targeted DNA nicks beside long GAA repeats can drive their expansion [5]. Genomes from many bacterial phyla now link simple repeats to a predicted GIY-YIG nuclease with a sigma-54-like DNA-binding domain. The predicted nuclease gene usually lies near an AAG (equivalently, GAA) or AAGC repeat, except in the phylum Campylobacterota. These repeats often vary in length, as similar repeats do elsewhere, but are distinguished by an adjacent “half-site” (TTGC or TTGA) that resembles the −12 half of a sigma-54 promoter (Fig. 1a). This half-site precedes 177 of 181 AAG or AAGC repeats near the gene, compared with 25 of 138 in related genomes lacking the gene (Fig. 1b). The predicted nuclease may thus bind the half-site and, from there, promote length changes in the adjoining repeat (Fig. 1a).

![A typical DNA repeat changes length by slippage, whereas a predicted sigma-54-like nuclease, drawn dashed, may bind a TTGC half-site beside a repeat near its gene and make it change more often, above bars showing the half-site at almost all AAG or AAGC repeats near the gene but few in relatives without it, and such repeats in most genomes with the gene but few without it.](figures/figure.svg)

**Fig. 1.** A predicted bacterial nuclease may promote length changes in DNA repeats near its gene. (a) Typical repeats (left) gain or lose units (yellow boxes, AAG) through replication slippage. Near the gene (right), the nuclease’s sigma-54-like domain may bind a half-site (orange boxes), a TTGC or TTGA sequence resembling half of a sigma-54 promoter. The nuclease would then make the adjoining repeat change length more often (triple arrows), although whether these repeats change faster than others is unresolved. Dashed parts are proposed, and repeats are shortened. (b) A half-site precedes 177 of 181 AAG or AAGC repeats within 5 kb of the gene, compared with 25 of 138 anywhere in control genomes, which are relatives lacking the gene. (c) Of 165 genomes with the gene, 123 have an AAG or AAGC repeat of at least 20 nucleotides near the gene, whereas 107 of 2,057 control genomes have one anywhere.

## Outcome

_None._

## Evidence

### E1. Genome sequences around the predicted nuclease gene show that a promoter-like half-site abuts simple repeats far more often than expected by chance.

The predicted nuclease gene usually lay within 5 kb of an AAG or AAGC repeat (57 of 66 loci with complete flanks), except in the phylum Campylobacterota (0 of 5 loci). These repeats were mostly in or near genes for sensor proteins, including histidine kinases and chemotaxis receptors. The predicted nuclease itself combines a GIY-YIG domain with a sigma-54-like DNA-binding domain, a fusion not addressed by a study of domain gain in sigma-70 factors [6]. This DNA-binding domain could recognize sequences like those that sigma-54 binds in promoters, namely a GG at −24 and a TTGC at −12. In sigma-54, however, these elements are contacted by different parts of the protein, the C-terminal RpoN domain at −24 and the ELH-HTH at −12 [7]. One such sequence, a −12-like half-site (TTGC or TTGA), abutted a simple repeat near the gene in 231 of 316 groups of close homologs, compared with 26 in shuffled controls (Fig. 2). These half-sites were found in 25 of the 32 phyla surveyed, mainly on the gene’s strand. In a stricter test, with longer repeats and broader groups, half-sites were again enriched over shuffled controls, both alone and with the upstream GG. Moreover, this GG tracked the conservation of two basic residues that contact it in sigma-54 [8]: among 680 nonredundant predicted nucleases with a half-site beside a repeat, the GG occurred at the loci of 92% of those that retain both residues, compared with 25% of the others. The predicted nuclease may therefore bind the sequence beside the repeat.

![The −12 TTGC of a sigma-54 promoter lines up with a TTGC half-site that precedes a repeat near the predicted nuclease gene, above a long bar for the 231 of 316 homolog groups with such a half-site and a short bar for the 26 in shuffled controls.](figures/ev-junction-chart.svg)

**Fig. 2.** Promoter-like half-sites (TTGC or TTGA) abut simple repeats near the predicted nuclease gene more often than expected by chance. The map aligns an example half-site with the −12 element of a sigma-54 promoter. Bars (bottom) count groups of close nuclease homologs, without phylogenetic correction. A half-site abuts a repeat in 231 of 316 groups, compared with 26 for shuffled flanks, a control in which repeat-flanking sequences are randomized. A stricter test with longer repeats and broader groups also showed enrichment but was inconclusive because too few groups had half-sites.

**Limitations.** Shared ancestry or the spread of one DNA cassette could inflate the half-site counts. The stricter test found half-sites in only 8 of 60 homolog groups once the two main repeat types were excluded.

- **Data:** INSDC and JGI contigs (D3); Logan assemblies (D4); GTDB release 232 (D1)
- **Inputs:** Searches of NCBI, ENA, JGI, Logan, and the Genome Taxonomy Database (GTDB) supplied 3,561 loci, which encode 1,654 distinct proteins. The queries were 60 diverse search hits and seven seed proteins (seed records NC_014394.1, NZ_AP021884.1, NZ_CP031367.1, NZ_CP168939.1, and JAVCDH010000003.1). A group was counted if at least 3 kb of sequence was available downstream of the gene.
- **Method:** A hidden Markov model identified proteins of 280–700 amino acids, and those with the activator-interacting or polymerase core-binding domain of sigma-54 were excluded. In the exploratory survey (316 groups), proteins were grouped at 85% identity, and custom programs searched up to 8 kb of the gene’s strand for pure repeats of at least 15 nt with units of 2–6 nt. Repeats on the opposite strand were counted separately. The stricter test, which was specified in advance, grouped proteins at 40% identity (MMseqs2), used repeats of at least 20 nt with units of 2–12 nt, and required a site at half or more of a group’s loci. It scored the half-site alone and with the upstream GG (GG-N8-TTG[CA]) on both strands of the gene and of 3 kb downstream, allowed offsets of 3 nt, and used 200 shuffles. AAG and AAGC repeats and their positions were counted in separate scans of GTDB, and sequence contexts were defined by single-linkage clustering of the flanks.
- **Outputs:** Groups with a site were counted for each test and its controls. The strand of each repeat, the phylum of each locus, and the flank homology and sensor proximity of each group were also recorded.

### E2. Genome comparisons show that the half-site precedes almost all AAG and AAGC repeats near the gene, but only a minority where the gene is absent.

To test whether the half-site is a general feature of AAG and AAGC repeats, genomes with the predicted nuclease gene were compared with relatives that lack it. The half-site preceded 177 of 181 such repeats within 5 kb of the gene, but only 25 of 138 in the relatives (Fig. 3). The repeats themselves also accompanied the gene, much as other repeats accompany certain transposase [9][10] and GIY-YIG nuclease genes [11]. Of 165 genomes with the predicted nuclease gene, 123 had an AAG or AAGC repeat near it, whereas only 107 of 2,057 relatives had one anywhere (Fig. 1c). In principle, the combination of half-site and repeat could be a general property of the repeat-bearing sensor genes, but in genomes without the predicted nuclease, only 16 of 4,529 regions around homologs of these sensors had this combination. Finally, if the half-site were part of an ordinary sigma-54 promoter, it would not be expected in genomes without sigma-54 itself. Yet in draft genomes where the sigma-54 gene (*rpoN*) was not found, 21 of 24 loci outside Campylobacterota still had the site, which argues against this possibility. Overall, in the genomes examined, the combination of half-site and repeat was associated with the predicted nuclease locus rather than with the sensor family.

![Two stacked bars, each beside a map of its usual locus, show a half-site before 177 of 181 AAG or AAGC repeats near the predicted nuclease gene, but before only 25 of 138 in relatives without the gene.](figures/ev-background-chart.svg)

**Fig. 3.** The half-site (TTGC or TTGA) precedes almost all AAG and AAGC repeats near the predicted nuclease gene. Maps (left) show typical loci, and bars (right) count repeats with and without a half-site. In 165 genomes carrying the gene (top), the half-site precedes 177 of 181 repeats within 5 kb of the gene. In 2,057 related genomes lacking the gene (control, bottom), the half-site precedes only 25 of 138 repeats found anywhere in the genome. Counts are not phylogenetically corrected.

**Limitations.** The gene could travel with the repeat as a mobile unit without changing it. One test found the repeat at 7 of 8 sensor loci apparently lacking the gene (4 in genomes with fragments of it).

- **Data:** GTDB release 232 (D1); INSDC and JGI contigs (D3); Logan assemblies (D4)
- **Inputs:** AAG and AAGC repeats were counted in 165 GTDB genomes with the gene and in 2,057 genomes without it from the same taxonomic families or orders. Sensor homologs came from 670 genomes. Gene loss was sought in 958 copies of the loci and in 364 *Arcobacter butzleri* assemblies. Motifs resembling whole sigma-54 promoters were counted in two sets of genomes without the gene (75,153 and about 149,000 genomes).
- **Method:** The counts in genomes and in sensor regions used repeats of at least 20 nt. Sensor genes were defined as Prodigal open reading frames with a Pfam signaling domain (such as PAS, GAF, GGDEF, EAL, or HisKA), and their homologs were identified with DIAMOND blastx (30% identity over at least 60% of their length). Each region extended 1.5 kb to either side of a homolog, and both of its strands were scored.
- **Outputs:** Half-sites were counted per repeat and per sensor region, in genomes with and without the gene. Genome-wide motif counts were compared with chance expectation.

### E3. Codon usage and noncoding repeats suggest that the half-site is a signal in the DNA and not merely a by-product of sensor protein conservation.

Within sensor genes, the AAG repeats are read as GAA codons and encode runs of glutamate that begin in the amino acid motif G-x-x-[LIVF]-A-E-E. The codon before the alanine supplies the TT of the half-site and the alanine codon supplies the GC, so conservation of the sensor protein alone could produce the site. To test this possibility, synonymous codons were permuted within each repeat-bearing gene, which changes the DNA but preserves the protein and its codon usage. Permutation removed most of the sites, lowering the mean share of coding repeats with a half-site from 0.83 to 0.33. Moreover, the codon before the alanine ended in the required TT at all 521 glutamate runs examined, whereas only 29% of codons for the same amino acids had this ending elsewhere in these genes (Fig. 4a). Repeats outside predicted open reading frames offered a separate test, because the protein motif cannot supply their sites. The mean share of these noncoding repeats with a half-site was 0.76, compared with 0.12 in shuffled controls (Wilcoxon *P* = 1.5 × 10⁻⁵; Fig. 4b). Together, the codon bias and the noncoding half-sites argue that conservation of the sensor protein is not the whole explanation.

![Under drawings of the half-site inside a sensor gene and in noncoding DNA, bars show that all 521 codons before the alanine end in TT against 29% of codons for the same amino acids elsewhere, and that the mean share of noncoding repeats with a half-site is 0.76 against 0.12 with shuffled flanks.](figures/ev-codons-chart.svg)

**Fig. 4.** Codon usage and noncoding repeats suggest that the half-site (TTGC or TTGA preceding a repeat) is a DNA signal. Example sequences are shortened (N, any base). (a) In sensor genes, an alanine precedes the repeat-encoded glutamates. All 521 codons before this alanine end in the half-site’s TT, compared with 29% of codons for the same amino acids elsewhere in these genes. (b) Outside predicted genes, the share of repeats with a half-site averages 0.76 across 28 groups of predicted nuclease loci, compared with 0.12 for shuffled flanks (adjacent DNA randomized while preserving dinucleotide composition).

**Limitations.** Sensor protein conservation partly explains the half-site, because about 40% of sites survived synonymous codon shuffling. The half-site’s TT codon ending also preceded 20 of 40 similar repeats in genomes apparently lacking the predicted nuclease.

- **Data:** INSDC and JGI contigs (D3); Logan assemblies (D4)
- **Inputs:** The analysis used repeats of at least 20 nt that lay within 3 kb of the predicted nuclease gene, with one locus per distinct protein. They were classed as coding or noncoding according to Prodigal open reading frames. The 521 repeats whose codons were counted came from 30 groups.
- **Method:** Custom programs permuted the synonymous codons outside each coding repeat 100 times and rescored the sites. TT-ending codons before the alanine were compared with codons for the same amino acids elsewhere in the open reading frame. Noncoding repeats were compared with dinucleotide-preserving shuffles of their flanks by Wilcoxon tests across groups. All three tests were designed after the protein motif had been seen.
- **Outputs:** Each group gave an observed and a randomized site frequency, with coding and noncoding repeats treated separately. The codon before the alanine was recorded for each repeat.

### E4. Sequences of near-identical loci show that the repeats often differ in length, but leave unresolved whether they change faster than similar repeats elsewhere.

If the predicted nuclease alters its locus, as the phage GIY-YIG nuclease SegB does by tandem amplification [12], repeat length could differ between otherwise near-identical copies of that locus from separate samples. Lengths did differ in 88 of 147 pairs of such copies (60%; Fig. 5a), much as simple repeats are known to vary between *Arcobacter butzleri* strains [13]. At lengths of 18–36 nt, differences were more frequent in repeats at a half-site than in other repeats near the gene (80 of 138 versus 9 of 37 pairs; odds ratio 4.1, 95% CI 1.8–9.3), but the latter mostly had different repeat units. Among AAG repeats alone, the two frequencies were similar (57 of 89 versus 5 of 8 pairs), so this comparison, in which most of the other repeats keep a one-letter variant of the site, does not show that the half-site adds variability. If the gene itself adds variability, repeats near it would be expected to differ in length markedly more often than similar repeats in genomes that lack it. In an additional set of loci, such an excess was found between copies without flanking substitutions (mean share of differing comparisons per locus, 38% versus 18%; Fig. 5b), most clearly for AAG repeats. However, in the main analysis of this set, which used copies with at least one flanking substitution and up to 1% divergence, the excess was smaller than expected (44% versus 34%; Fig. 5b). These results leave open whether the protein promotes local variation, a role that was sought but not clearly found for a predicted exonuclease in *Campylobacter jejuni* [14].

![With a drawing of aligned copies of a locus, a chart shows that 88 of 147 pairs differ in repeat length, and bars show a wider gap between repeats near the nuclease gene and controls when flanks lack substitutions (38% versus 18% of comparisons) than in the main analysis (44% versus 34%).](figures/ev-length-chart.svg)

**Fig. 5.** Repeats near the predicted nuclease gene often differ in length, but whether they change faster than similar repeats elsewhere is unresolved. (a) Among 147 pairs of near-identical loci from separate samples, 88 differ in repeat length and 59 do not. (b) At additional loci, when flanks have no substitutions, lengths differ in a mean of 38% of comparisons per locus near the gene vs. 18% in controls (similar repeats in genomes lacking the gene). In the main analysis, using copies with at least one flanking substitution and up to 1% divergence, this excess (44% vs. 34%) is smaller than expected if the gene adds variability.

**Limitations.** Length differences could reflect ordinary slippage or assembly artifacts rather than nuclease activity. Similar repeats in one comparison differed about as often without the gene as with it, although both frequencies may be saturated.

- **Data:** INSDC and JGI contigs (D3); Logan assemblies (D4)
- **Inputs:** The 147 pairs of copies had mean repeat lengths of at least 18 nt. The other nearby repeats were those within 10 kb of the gene that did not have a half-site (15 of them with AAG or AAGC units). Copies without flanking substitutions came from 32 additional loci with the gene and 157 loci without it. The separate comparison used 71 pairs of AAG repeats from species lacking the gene, with one to nine mismatches in 200 flanking nucleotides.
- **Method:** Custom programs paired copies from different samples if their flanks (150 nt on each side) had one to nine mismatches, and one pair was taken from each 97% identity cluster. Repeats at half-sites were compared with other nearby repeats by Fisher test, and faster change was defined as an odds ratio of at least 3 with *P* below 0.01. Both comparisons at the additional loci and the test within cultures were specified in advance, although the copies came from a wider search than planned, fixed before lengths were compared. The comparison of more divergent copies (0.3–1% flank divergence) was exploratory, and that of more closely related strains (under 1% genome distance) was post hoc.
- **Outputs:** Length differences were recorded for each pair and summarized by group. The proportion of differing pairs was calculated for all repeats and for AAG repeats alone.

## Validation

_None._

## Follow-ups

*If a bacterial nuclease resembling sigma-54 promotes length changes in DNA repeats near its gene…*

### Q1. Can the nuclease build a new repeat beside its binding site, making a stable gene variable?

Mutable repeats help bacteria adapt, but how genes acquire them is less clear. AAG or AAGC repeats usually accompany the nuclease gene but are rare in related bacteria lacking it. A repeat could begin as a tandem duplication, like those formed during repair of adjacent DNA nicks [15] in *Arabidopsis* or caused by a mutant topoisomerase [16] in *Escherichia coli*. New repeats at previously bare binding sites might show that acquiring the nuclease changes how nearby genes evolve.

### Q2. Does the nuclease diversify a population’s sensory thresholds by lengthening and shortening glutamate runs in sensors?

Populations whose cells differ in sensitivity to a signal could be prepared for several environments at once. In sensor genes, each AAG unit (read as GAA) adds a charged glutamate that may bias the protein toward its active or inactive state. Repeat length can tune a transcriptional regulator [17] in yeast, and simulations of *Escherichia coli* suggest that varied environments can favor diverse chemotactic behaviors [18]. Thresholds that track repeat length might show that bacteria use an enzyme to renew heritable differences in sensing.

## Data sources

### D1. GTDB release 232

Representative bacterial genomes, 163 carrying the gene and 707 gene-less relatives of the same families or orders, and in a separate count 165 and 2,057

### D2. Seed genome records

INSDC records carrying seed family genes, including a *Euphemobacter frigidus* contig

- [NC_014394.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_014394.1)
- [NZ_AP021884.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP021884.1)
- [NZ_CP031367.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP031367.1)
- [NZ_CP168939.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP168939.1)
- [JAVCDH010000003.1](https://www.ncbi.nlm.nih.gov/nuccore/JAVCDH010000003.1)
- [GCA_030765805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030765805.1/)

### D3. INSDC and JGI contigs

Genome and metagenome contigs around family genes from NCBI, ENA, and JGI

### D4. Logan assemblies

Contigs assembled from public sequencing runs in the Sequence Read Archive

### D5. Pfam

Protein domain models for sigma-54 DNA-binding, GIY-YIG, and sensor domains

## References

1. Moxon et al. 1994, Current Biology. “Adaptive evolution of highly mutable loci in pathogenic bacteria.” Argued that bacterial genomes contain highly mutable 'contingency’ loci alongside low-mutation ‘housekeeping’ genes, and that this coexistence results from adaptive evolution. [Link](https://doi.org/10.1016/s0960-9822%2800%2900005-1)
2. van der Woude & Bäumler 2004, Clinical Microbiology Reviews. “Phase and Antigenic Variation in Bacteria.” This review surveyed bacterial proteins under phase or antigenic variation and the molecular mechanisms producing it, with roles in pathogenesis, immune evasion, and diagnostics. [Link](https://doi.org/10.1128/cmr.17.3.581-611.2004)
3. Cayrou et al. 2021, Frontiers in Microbiology. “Phase Variation During Host Colonization and Invasion by Campylobacter jejuni and Other Campylobacter Species.” Reviewed *Campylobacter jejuni* phase variation, describing stochastic slipped-strand mispairing at G/C tracts, with continual switching during replication apparently unaltered by environmental signals. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8355987/)
4. Rapún-Araiz et al. 2025, Nucleic Acids Research. “A 5′-UTR cis-acting RNA element targeted by RNase III is essential for DNA simple sequence repeat-dependent phase variation in *Haemophilus influenzae*.” Showed that RNase III, which cuts double-stranded RNA, raises expression of the *Haemophilus influenzae* adhesin HMW1A by processing *hmw1* mRNA, and reported that it is also required for length changes in the ATCTTTC repeat upstream of the gene. [Link](https://doi.org/10.1093/nar/gkaf1332)
5. Li et al. 2024, bioRxiv. “DNA Nicks Drive Massive Expansions of (GAA)n Repeats.” In yeast, Cas9-nickase nicks beside GAA repeats drove frequent large expansions, strongest for nicks 5′ of the repeat, with a threshold of 28–33 repeats. [Link](https://doi.org/10.1101/2024.06.12.598717)
6. Tiwary & Seshasayee 2026, bioRxiv. “Phylogenetic evidence for the emergence of bacterial σ-factors by domain fusion.” Phylogenetic analysis of sigma2 and sigma4 domains in bacterial and phage proteins suggested that the likely ancestors of sigma factors were transcription regulators with just one domain, which bound DNA, and that further domains were added over time. [Link](https://doi.org/10.64898/2026.10.08.757525)
7. Glyde et al. 2018, Molecular Cell. “Structures of Bacterial RNA Polymerase Complexes Reveal the Mechanism of DNA Loading and Transcription Initiation.” Cryo-EM structures of sigma-54 RNA polymerase complexes on promoter DNA showed the C-terminal RpoN domain contacting the −24 region and the ELH-HTH contacting the −12 region. [Link](https://doi.org/10.1016/j.molcel.2018.05.021)
8. Doucleff et al. 2007, Journal of Molecular Biology. “Structural Basis of DNA Recognition by the Alternative Sigma-factor, σ54.” The solution structure of the C-terminal RpoN domain of *Aquifex aeolicus* sigma-54 bound to the −24 element placed two conserved arginines of the RpoN box against its conserved guanines; the domain did not bind the −12 element. [Link](https://doi.org/10.1016/j.jmb.2007.04.019)
9. Nunvar et al. 2010, BMC Genomics. “Identification and characterization of repetitive extragenic palindromes (REP)-associated tyrosine transposases: implications for REP evolution and dynamics in bacterial genomes.” Putative IS200/IS605-related tyrosine transposase genes in gammaproteobacteria were always flanked by inverted REPs, whose genomic abundance correlated with gene presence, suggesting they proliferate REPs. [Link](https://doi.org/10.1186/1471-2164-11-44)
10. Quentin et al. 2018, BMC Genomics. “Single-strand DNA processing: phylogenomics and sequence diversity of a superfamily of potential prokaryotic HuH endonucleases.” A prokaryotic genome survey classified HuH-Y transposase relatives into 12 subclasses, finding REP-associated tyrosine transposase genes of five subclasses flanked by subclass-specific REP sequences in REPtron-like arrangements. [Link](https://doi.org/10.1186/s12864-018-4836-1)
11. Chenal et al. 2025, Nature Communications. “Discovery of the widespread site-specific single-stranded nuclease family Ssn.” Ssn nucleases of the GIY-YIG superfamily cut single-stranded DNA at specific sequences, and 71% of regions around their homologs’ genes held related repeats. [Link](https://doi.org/10.1038/s41467-025-57514-1)
12. Chihara et al. 2026, Nature Communications. “Phage homing endonuclease amplifies anti-defense genes to evade bacterial immunity.” Showed that phage T6 homing endonuclease SegB drives tandem amplification of its own *tRNA-Tyr*–*segB* locus, and distant anti-defense genes, to evade Septu and OLD immunity in T6, and ToxIN immunity in the related phage T4. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13096335/)
13. Isidro et al. 2019, bioRxiv. “Virulence and antibiotic resistance plasticity of *Arcobacter butzleri*: insights on the genomic diversity of an emerging human pathogen.” Screened 49 *Arcobacter butzleri* genomes for simple sequence repeats and found six genes with repeats of varying length between strains inside them and three with variable repeats upstream, with roles such as lipopolysaccharide modification and motility/chemotaxis. [Link](https://doi.org/10.1101/775932)
14. Cameron et al. 2015, mBio. “High-Frequency Variation of Purine Biosynthesis Genes Is a Mechanism of Success in *Campylobacter jejuni*.” Found high-frequency variation in two *Campylobacter jejuni* purine genes and tested whether a DNA-binding factor promotes it; deleting a captured predicted exonuclease lowered the overall mutation rate, without a clear role in that variation. [Link](https://doi.org/10.1128/mbio.00612-15)
15. Schiml et al. 2016, Proceedings of the National Academy of Sciences. “Repair of adjacent single-strand breaks is often accompanied by the formation of tandem sequence duplications in plant genomes.” In *Arabidopsis thaliana*, repair of adjacent single-strand breaks made by a Cas9 nickase regularly produced direct repeats close to the breaks, as well as deletions. [Link](https://doi.org/10.1073/pnas.1603823113)
16. Bachar et al. 2019, Nucleic Acids Research. “Point mutations in topoisomerase I alter the mutation spectrum in E. coli and impact the emergence of drug resistance genotypes.” In *Escherichia coli*, a single amino acid substitution in DNA topoisomerase I caused a high rate of short tandem duplications that were independent of existing sequence repeats. [Link](https://doi.org/10.1093/nar/gkz1100)
17. Gemayel et al. 2015, Molecular Cell. “Variable Glutamine-Rich Repeats Modulate Transcription Factor Activity.” In yeast, incremental changes in the number of glutamine-rich repeats in the transcriptional regulator Ssn6 produced systematic, length-dependent changes in the expression of target genes. [Link](https://doi.org/10.1016/j.molcel.2015.07.003)
18. Frankel et al. 2014, eLife. “Adaptability of non-genetic diversity in bacterial chemotaxis.” Simulations of *Escherichia coli* chemotaxis indicated that different environments selected for different behaviors, so populations facing diverse environments would ideally diversify when time for navigation was limited. [Link](https://doi.org/10.7554/elife.03526)

## Related conjectures

- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes](../../02-gene-editors/301-candidate-repeat-binding-proteins-in-bacteria/conjecture.md)
- [282. Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain](../../02-gene-editors/282-a-candidate-rna-guided-giy-yig-nuclease/conjecture.md)
- [231. A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends](../../02-gene-editors/231-hypervariable-gene-ends-in-cyanobacteria/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/228

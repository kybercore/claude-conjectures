---
id: 90
title: "Some gut phages may use codon choice to space chemical marks along one DNA strand"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "DNA modification", "Gut", "Phages and archaeal viruses", "Modified bases", "Phage biology", "7-deazaguanine", "nanopore sequencing", "synonymous codon choice", "Uncultured gut relatives of Bacillus cereus phage BCD7", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [221, 255, 5, 28]
version: 3
released_at: "2026-12-17T16:19:45Z"
source: "https://conjectures.claude.com/genome-gazing/90"
---

# 90. Some gut phages may use codon choice to space chemical marks along one DNA strand

## Teaser

Codon choice keeps GG evenly spaced along the coding strand, which usually gives few nanopore reads, with errors peaking at GG.

## Significance if true

Some phages evade bacterial restriction enzymes by replacing guanines in their DNA with 7-deazaguanines. Where these modified bases have been mapped, they lie on both strands. If the conjecture is correct, certain gut phages would instead modify only the coding strand, which carries nearly all their genes, so the two strands would differ chemically along the whole chromosome. Within the genes, synonymous codon choice would keep the modified sites evenly spaced. A gene could then specify both a protein and a pattern of DNA modification.

## Summary

The modified bases of phages include 7-deazaguanines [1][2], which occur at motifs such as GA and GG [3][4][5]. Genome sequences of some uncultured relatives of *Bacillus cereus* phage BCD7 now show that synonymous codon choice keeps GG more evenly spaced than composition predicts, but only on the coding strand (Fig. 1a). The same strand is usually read poorly by nanopore sequencing, which is sensitive to modifications in native DNA. In gut or manure metagenome runs not labeled as amplified, 26 phages with this spacing gave only 590 coding-strand reads in total, compared with 6,758 template-strand reads (Fig. 1b). Moreover, base-calling errors in the coding-strand reads typically peaked at GG. Amplification should erase a modification, and in runs labeled as amplified, three such phages showed neither effect. These BCD7 relatives may thus carry a base or backbone modification at GG on the coding strand alone, with codon choice tuned to keep the modified sites evenly spaced (Fig. 1a).

![Two DNA duplexes contrast phages that carry 7-deazaguanine on both strands with some gut relatives of phage BCD7, whose evenly spaced GG may be modified on the coding strand alone, above bar charts showing few coding-strand nanopore reads from native but not amplified DNA and coding-strand errors peaking at GG.](figures/figure.svg)

**Fig. 1.** Some gut relatives of *Bacillus* phage BCD7 may modify GG dinucleotides on the coding strand alone. (a) Where mapped in phages, the modified base 7-deazaguanine lies on both strands. In the BCD7 relatives, synonymous codon choice evens out GG spacing on the coding strand (light orange), which carries nearly all genes. Solid outlines mark observed features, dashed outlines mark proposed DNA modifications, and positions are illustrative. (b) In nanopore runs presumed native (not labeled as amplified), 26 phages with this spacing gave 590 coding-strand and 6,758 template-strand reads. In control runs labeled as amplified, whose DNA should lack modifications, three such phages gave 43 and 39 reads, respectively. (c) Across 18 native runs, the coding-strand rate of nanopore base-calling errors, which modifications can raise, reached about 35% over GG and the next two bases, compared with 14.5% at positions 8–12 bases away. On the complementary template strand, which serves as the control, both rates were 10–11% (bars show 11%).

## Outcome

_None._

## Evidence

### E1. Genome sequences of some BCD7 relatives show that synonymous codon choice evens out the spacing of GG on the coding strand alone.

The spacing of GG dinucleotides was measured in seven contigs from uncultured relatives of phage BCD7. In this phage family, nearly all genes point in the same direction, so one strand is the coding strand along almost the whole genome. On this strand, GG occurred once per 20–25 nucleotides, a density that reflects sequence composition. However, the spacing was more even than composition predicts: in all but one contig, only 1–5% of the gaps between GGs exceeded 60 nucleotides. To test whether codon choice contributes to this spacing, GG was scored at synonymous sites, where it can be formed or avoided without changing the protein. On the coding strand, these sites avoided GG when the GGs on either side were under 30 nucleotides apart (log-odds about −2). Conversely, they favored GG when this distance was 80–100 nucleotides (log-odds +2.9; Fig. 2). This preference for GG in long gaps was absent or weak in two controls: the template strand (log-odds −0.1 to +0.1) and two contigs from uncultured phages with 7-deazaguanine biosynthesis genes and GG evenly spaced across both strands (at most +0.7; their modified base is inferred; Fig. 2). Thus, in the six contigs scored (three of them among the seven in which spacing was measured), codon choice both keeps GGs apart and closes long gaps between them.

![Under a coding strand whose synonymous sites avoid GG in a short gap and form it in a long gap, columns show the log-odds of coding-strand GG at synonymous sites rising from about −2 in gaps under 30 nucleotides to +3.2 in gaps of 100–130, while long gaps give −0.1 to +0.1 on the template strand and at most +0.7 in two contigs with 7-deazaguanine genes.](figures/ev-spacing-chart.svg)

**Fig. 2.** Codon choice evens out coding-strand GG spacing in six contigs from phage BCD7 relatives. Synonymous sites, where GG can form without changing the protein, avoid GG in short gaps between flanking GGs and favor it in long gaps (top). From shortest to longest gap, the log-odds of GG at these sites are about −2, −1.5, −0.8, −0.3, +0.6, +1.8, +2.9, and +3.2 (bottom left). In the controls (bottom right), long gaps give −0.1 to +0.1 on the template strand and at most +0.7 in two contigs with 7-deazaguanine genes.

**Limitations.** The even spacing of GG could reflect a coding constraint, such as codon-pair bias, rather than DNA modification. Phage BCD7 itself lacks the spacing, which was found in relatives that probably form a single clade.

- **Data:** IMG/VR family genomes (D6); BCD7 reference genome (D1)
- **Inputs:** The family was represented by 445 IMG/VR genomes that encode the BCD7 capsid protein (47 with QueC), including *Bacillus cereus* phage BCD7 itself (JN712910, 93,839 bp). Gaps were measured in seven contigs with evenly spaced GG. Codon choice was examined in six such contigs (three in common, among them 3300029305_001557) and in two control contigs with 7-deazaguanine biosynthesis genes.
- **Method:** The distance from each GG to the next was recorded on both strands. Synonymous sites were grouped by the length of the gap that a GG at the site would close, and the log-odds of GG were calculated for each group. For the nanopore tests, each contig’s GG spacing was scored relative to a synonymous shuffle. In a separate survey of the family, a spacing z-score of at least 7 for any motif was counted as even spacing.
- **Outputs:** Gap lengths by contig and strand, log-odds of synonymous GG by gap length, and presence of even spacing in each family genome.

### E2. In native nanopore sequencing, most phages with evenly spaced GG give few coding-strand reads, and errors in those reads peak at GG, suggesting that the strand is modified.

To test for a modification, nanopore reads from the two strands were compared in 22 gut, feces, or manure metagenome runs counted as native (not labeled as amplified). In total, 26 BCD7 relatives with evenly spaced GG gave only 590 coding-strand reads, compared with 6,758 template-strand reads (Fig. 1b). Besides this deficit, the coding strand had a peak of base-calling errors (miscalls) at GG, as expected of a modified site [6]. Across 18 of the runs, the coding-strand miscall rate reached about 35% over GG and the next two bases. It fell to 14.5% at bases 8–12 nucleotides away, whereas the template-strand rate stayed at 10–11% (Fig. 1c). When reads were grouped by phage and project, the deficit appeared in 45 of 49 read sets, and the peak appeared in 15 of the 20 sets tested (Fig. 3). Both effects were rare in control phages (2 of 84 and 1 of 57 sets, respectively). Amplification should erase a modification, and in runs labeled as amplified, three phages with the spacing lacked both effects (43 coding-strand and 39 template-strand reads). Nicks at a motif could also deplete the reads of one strand [7], but they would make reads end at that motif, whereas the coding-strand reads ended at GG at only about the chance rate. Moreover, nicks should not hinder PacBio HiFi sequencing, whose library preparation repairs them. Yet in one pig sample, three phages with the spacing gave only 3 HiFi reads, compared with 365 nanopore reads, whereas control phages typically gave similar numbers of each. These results argue against nicks and fit a modification of coding-strand GG.

![Beside drawings of 590 coding-strand against 6,758 template-strand reads and of errors gathered at a GG that may be modified, bars show few coding-strand reads in 45 of 49 read sets from phages with evenly spaced GG against 2 of 84 control sets, and an error peak at GG in 15 of 20 against 1 of 57.](figures/ev-nanopore-chart.svg)

**Fig. 3.** Nanopore reads of native DNA (not labeled as amplified) suggest coding-strand modification in most phages with evenly spaced GG dinucleotides. Bars compare read sets (reads grouped by phage and project) from these phages and from control phages, chosen to lack the spacing. (Top) Together, 26 phages with the spacing gave fewer coding-strand than template-strand reads. Coding-strand reads made up under 25% of reads in 92% of sets (45/49), compared with 2% (2/84) for control phages. (Bottom) Coding-strand base-calling errors peaked at GG in 75% of sets tested (15/20), compared with 2% (1/57) for control phages. Drawn reads are illustrative.

**Limitations.** Sequencing artifacts could mimic the proposed modification, which has not been measured chemically. Coding-strand errors at GG exceeded those at other G-containing dinucleotides by the predicted margin in only 8 of 17 read sets.

- **Data:** Native nanopore gut and manure runs (D2); Amplified nanopore runs (D3); Pig sample, three platforms (D5)
- **Inputs:** The 22 nanopore runs not labeled as amplified came from a dog project (PRJEB115259), a Korean cattle project (PRJNA1522089), and seven other projects (PRJNA1398240, PRJEB86838, PRJEB88111, PRJNA1445377, PRJNA1279599, PRJNA1513435, and PRJNA1425442). Four more projects (PRJNA753018, PRJNA1374179, PRJNA1282711, and PRJNA1225320) supplied eight runs labeled as amplified. Other data were HiFi (SRR37880799), nanopore (SRR37880800), and Illumina (SRR37880801) runs of one pig sample and a PacBio run from a bioreactor (SRR35197005). A collection of gut assemblies supplied the contigs with evenly spaced GG (spacing z-score at least 6, highest for GG) and those of the control phages (z-score under 2). This collection comprised public Logan contigs and contigs assembled from public reads with a custom program.
- **Method:** Only 20-mers without GG or CC were used to retrieve reads, at most 300 per run and group of 20-mers (three runs were searched in part). After alignment with minimap2 (map-ont), a custom program counted the reads that reached 70% identity over 1,000 nucleotides or 80% of their length. Contigs with 30% of their 25-mers in common were treated as one phage. A set of at least 20 reads was counted as showing the deficit if under 25% came from the coding strand. For a peak, coding-strand miscalls at isolated GG had to reach 1.8 times the rate 8–12 nucleotides away (for template strands and control phages, the cutoff was 1.3 times). This exploratory measure was tested in ten runs that had not been used to define it. The tests of other dinucleotides, read ends (60 unaligned nucleotides tolerated), and amplification were specified in advance. The HiFi test and the second test of miscall excess, on fold-back reads that cover both strands of one molecule, were exploratory and were defined after related results were known. The dog and Korean cattle projects were separated post hoc, and miscall rates were pooled over the other 18 runs.
- **Outputs:** Read counts by strand for each phage and project and for the runs labeled as amplified, miscall rates around GG on each strand, the rate at which reads end at GG, and read counts by sequencing platform.

### E3. Illumina reads start less often beside coding-strand GG in some libraries, adding support from a second sequencing method.

The start positions of Illumina reads were examined because the Tn5 transposase and nucleases used to fragment DNA can cut less often beside modified bases, causing a local drop in read starts. From sequence alone, 19 contigs (about 8–10 phages) were predicted to be modified at coding-strand GG. In 18 of them, coding-strand starts dropped more at GG than at the seven other dinucleotides tested (Fig. 4), falling to 0.4–0.8 of the level at template-strand GG. This pattern appeared in only 1 of 18 control contigs, for which no such modification was predicted. With starts counted slightly closer to GG, the pattern recurred in 75 of 93 phage–library pairs from 62 other projects. It was less frequent in relatives without even spacing (2 of 5) and in unrelated contigs (4 of 36; Fig. 4). A drop on one strand could also arise if GG were part of a longer, asymmetric motif, but in two deeply sequenced runs, the drop held for all 16 combinations of flanking bases. It thus seems to depend on the strand itself, as does methylation by some plasmid enzymes [8]. Finally, the drop was weak or absent in 11 of 12 libraries made by multiple displacement amplification. Like the nanopore signal, the drop therefore appears to require native DNA.

![Bars show that read starts drop most at coding-strand GG in 18 of 19 contigs predicted to be modified at coding-strand GG against 1 of 18 contigs with other predictions, and in 75 of 93 phage–library pairs against 2 of 5 relatives without even spacing and 4 of 36 unrelated contigs.](figures/ev-starts-chart.svg)

**Fig. 4.** In some Illumina libraries, fewer reads start beside coding-strand GG. Reads start at Tn5 transposase or nuclease cuts, which a modification could hinder. Coding-strand starts dropped more at GG than at other tested dinucleotides in 95% of phage contigs with predicted coding-strand GG modification, compared with 6% of contigs with other predictions. In other projects, with starts counted slightly closer to GG, this pattern recurred in 81% of phage–library pairs, compared with 40% of relatives without evenly spaced GG and 11% of unrelated contigs.

**Limitations.** The drop could instead reflect sequence bias of DNA-cutting enzymes, combined with genes favoring one strand. Read starts cannot show which strand is modified, since template-strand reads also drop opposite coding-strand GG.

- **Data:** Illumina read-start runs (D4)
- **Inputs:** The test of predicted contigs used 19 contigs predicted to be modified at GG and 18 control contigs. Illumina reads came from mouse (SRR15322608, SRR15322610, and SRR15322612), pig (SRR22372607), chicken (SRR30977711), and sheep (DRR656556) runs, and from SRR3621238, DRR595519, and SRR873596. The further runs came from Tn5 libraries (SRR20632252, SRR29834415, and SRR29834466) and from libraries counted as sheared (SRR35554711, SRR35554788, SRR38270043, SRR38270044, DRR1201132, DRR990720, SRR34880868, SRR9866676, and DRR872582). Of the latter, SRR34880868 was filed as WGA, with no shearing recorded. The PCR-free pig libraries [9] came from PRJEB101201. Another 62 projects supplied 93 phage–library pairs, which were compared with 5 relatives without even spacing, 36 unrelated contigs, and 12 phage–library pairs from amplified DNA. The 12 libraries made by multiple displacement amplification were counted separately.
- **Method:** In the predicted and control contigs, the two strands were compared by their read starts at offsets −6 to +1 from the first base of each dinucleotide, relative to the contig mean. In the further runs, starts were scored 2–6 nucleotides before each dinucleotide (where Tn5 libraries lose starts before GG), and the 16 dinucleotides were ranked by coding-to-template ratio once for each phage with at least 400 starts. Both this test and the predictions of motif and strand were specified in advance. A window of −4 to +1 was then taken from the libraries counted as sheared and applied to the 62 other projects. The test for a strand difference in either direction (chi-square, offsets −4 to +6) was exploratory and used each phage’s best run in half of the further runs. Gene content was used to select the BCD7-family contigs of the PCR-free pig libraries.
- **Outputs:** Relative read starts around each dinucleotide, by strand and contig, and each phage’s rank for GG among the 16 dinucleotides.

## Validation

_None._

## Follow-ups

*If some gut relatives of phage BCD7 modify GG dinucleotides on the coding strand alone…*

### Q1. Does the modifying enzyme find the coding strand by following transcription or replication?

These phages may reveal how an enzyme tells two DNA strands apart when both carry its target sequence. In *Escherichia coli*, transcription exposes the coding strand [10] to an introduced deaminase, whereas one-strand methylation of certain plasmids appears to depend on how they replicate [8]. An enzyme that follows transcription rather than replication should switch strands at the few phage genes that point backward. Those genes could show whether the modification records how the chromosome was expressed or how it was copied.

### Q2. Does an unmodified template strand let these phages survive defenses that excise modified bases?

Modifying DNA poses a dilemma for phages, because marks that block some host defenses attract others. The defense enzyme Brig1 excises modified bases [11] from phage T4 DNA, but a similar attack at GG would spare the template strand. That strand might rebuild the genome, much as the normal strand of laboratory-made phage DNA passes on its sequence [12] when *Escherichia coli* inactivates a uracil-containing partner. An answer could show whether one strand deters restriction enzymes while the other keeps a recoverable copy.

## Data sources

### D1. BCD7 reference genome

*Bacillus cereus* phage BCD7 genome, 93,839 bp

- [JN712910](https://www.ncbi.nlm.nih.gov/nuccore/JN712910)

### D2. Native nanopore gut and manure runs

Native nanopore metagenome runs from nine gut or manure projects

- [PRJNA1398240](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1398240)
- [PRJEB86838](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB86838)
- [PRJEB88111](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB88111)
- [PRJNA1445377](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1445377)
- [PRJNA1279599](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1279599)
- [PRJNA1513435](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513435)
- [PRJNA1425442](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1425442)
- [PRJEB115259](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB115259)
- [PRJNA1522089](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1522089)

### D3. Amplified nanopore runs

Nanopore runs labeled as amplified that were searched for GG-spaced phages

- [SRR15373236](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15373236)
- [SRR15373229](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15373229)
- [SRR36310408](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36310408)
- [SRR36310047](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36310047)
- [SRR36309843](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36309843)
- [SRR36310136](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36310136)
- [SRR34283275](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34283275)
- [SRR32548179](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32548179)

### D4. Illumina read-start runs

Illumina gut metagenome runs from Tn5, sheared, and unspecified libraries

- [SRR15322608](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322608)
- [SRR15322610](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322610)
- [SRR15322612](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15322612)
- [SRR22372607](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22372607)
- [SRR3621238](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3621238)
- [SRR30977711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30977711)
- [DRR595519](https://www.ncbi.nlm.nih.gov/sra/?term=DRR595519)
- [DRR656556](https://www.ncbi.nlm.nih.gov/sra/?term=DRR656556)
- [SRR20632252](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20632252)
- [SRR29834415](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29834415)
- [SRR29834466](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29834466)

### D5. Pig sample, three platforms

One pig gut sample sequenced by PacBio HiFi, nanopore, and Illumina

- [SRR37880799](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37880799)
- [SRR37880800](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37880800)
- [SRR37880801](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37880801)

### D6. IMG/VR family genomes

Virus genomes carrying the BCD7 capsid protein, including a relative that a sheep gut run also covers

- [3300029305_001557](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300029305)

## References

1. Hutinet et al. 2019, Nature Communications. “7-Deazaguanine modifications protect phage DNA from host restriction systems.” The study showed phage DpdA inserts 7-deazaguanine derivatives replacing up to about 32% of genomic guanines, and cataloged 182 viruses encoding DpdA or pathway genes. [Link](https://doi.org/10.1038/s41467-019-13384-y)
2. Cui et al. 2023, Nucleic Acids Research. “Four additional natural 7-deazaguanine derivatives in phages and how to make them.” The study identified four new phage DNA 7-deazaguanines (mdPreQ1, fdPreQ1, dDG, dCDG), new DpdA transglycosylase subfamilies, and predicted biosynthetic enzymes DpdL, DpdN, and DpdM. [Link](https://doi.org/10.1093/nar/gkad657)
3. Kot et al. 2020, Nucleic Acids Research. “Detection of preQ0 deazaguanine modifications in bacteriophage CAjan DNA using Nanopore sequencing reveals same hypermodification at two distinct DNA motifs.” Nanopore sequencing with CRISPR-Cas9 mutants showed phage CAjan’s preQ0 deazaguanine modification depended on phage genes and occurred site-specifically, mainly at GA and GGC motifs. [Link](https://doi.org/10.1093/nar/gkaa735)
4. Olsen et al. 2023, Nucleic Acids Research. “A novel Queuovirinae lineage of *Pseudomonas aeruginosa* phages encode dPreQ0 DNA modifications with a single GA motif that provide restriction and CRISPR Cas9 protection in vitro.” *Pseudomonas aeruginosa* phage iggy replaced about 16.5% of genomic 2'-deoxyguanosine with dPreQ0 at a strict GA motif, protecting DNA from restriction enzymes and Cas9. [Link](https://doi.org/10.1093/nar/gkad622)
5. Hylling et al. 2025, PHAGE. “Novel Modification Sites of dPreQ0 in *Aminobacter niigataensis* Phage Erebus Provide New Insights into the Role of 7-Deazaguanine Modifications in Bacteriophages.” Nanopore sequencing and LC-MS placed preQ0 at GG and AG motifs in the cultured phage Erebus. [Link](https://doi.org/10.1177/26416549251376357)
6. Liu et al. 2024, Genome Research. “Nanopore strand-specific mismatch enables de novo detection of bacterial DNA modifications.” Base modifications in bacterial DNA caused nanopore base-calling errors in the reads of one strand but not the other, which allowed modified motifs to be found without an unmodified control. [Link](https://doi.org/10.1101/gr.279012.124)
7. Dougherty et al. 2025, Virus Research. “Novel bacteriophages targeting wheat phyllosphere bacteria carry DNA modifications and single-strand breaks.” Nanopore sequencing of *Pseudomonas* phage Rembedalsseter showed one-strand coverage dropping to near zero at 13 WACTRTGAC motifs, interpreted as motif-associated single-strand nicks rather than modifications. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11780129/)
8. Fomenkov et al. 2020, Nucleic Acids Research. “Plasmid replication-associated single-strand-specific methyltransferases.” Plasmid-borne *Burkholderia* and *E. coli* methyltransferases placed m6A at SAY motifs almost only on the leading strand, modifying about 40% of sites on PolI-dependent plasmid replicons only. [Link](https://doi.org/10.1093/nar/gkaa1163)
9. Yergaliyev et al. 2026, ISME Communications. “Toward reproducible pig gut microbiome profiling through standardized methodologies.” Benchmarking 12 extraction kits on pig feces, the study sequenced 120 PCR-free paired-end 150 bp shotgun metagenomes, finding metagenomic profiles comparatively robust to kit choice. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13155110/)
10. Ramiro et al. 2003, Nature Immunology. “Transcription enhances AID-mediated cytidine deamination by exposing single-stranded DNA on the nontemplate strand.” In *Escherichia coli*, transcription enhanced mutation by the antibody-diversifying deaminase AID on the exposed nontemplate (coding) strand but not on the template strand. [Link](https://doi.org/10.1038/ni920)
11. Hossain et al. 2024, Nature. “DNA glycosylases provide antiviral defence in prokaryotes.” Brig1, a DNA glycosylase found by screening soil DNA in *Escherichia coli*, excised α-glucosyl-hydroxymethylcytosine bases from the phage T4 genome and inhibited viral replication. [Link](https://doi.org/10.1038/s41586-024-07329-9)
12. Kunkel 1985, Proceedings of the National Academy of Sciences. “Rapid and efficient site-specific mutagenesis without phenotypic selection.” In laboratory-made double-stranded phage M13 DNA, a uracil-containing strand was biologically inactive in wild-type *Escherichia coli*, so the sequence of its uracil-free complement was strongly favored. [Link](https://doi.org/10.1073/pnas.82.2.488)

## Related conjectures

- [221. Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages](../../01-genetic-codes/221-a-nearly-guanine-free-dna-strand/conjecture.md)
- [255. Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA](../../01-genetic-codes/255-modified-cytosine-in-gut-phages/conjecture.md)
- [5. Genes of the alga *Emiliania huxleyi* may carry a modified base mainly on their sense strand](../../01-genetic-codes/005-sense-strand-dna-mark/conjecture.md)
- [28. A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine](../../01-genetic-codes/028-signs-of-modified-adenine-in-viral-dna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some gut phages may use codon choice to space chemical marks along one DNA strand (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/90

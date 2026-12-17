---
id: 255
title: "Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "DNA modification", "Immunity and defense", "Gut", "Phages and archaeal viruses", "Modified bases", "Data artifacts", "Virology", "nanopore base calling", "phage DNA modification", "gut virome", "Uncultured human gut Gubaphage (Flandersviridae) phages", "Microbes", "Genes and RNA", "DNA reads", "Genomes"]
related: [28, 90, 126, 221]
version: 1
released_at: "2026-12-17T16:21:31Z"
source: "https://conjectures.claude.com/genome-gazing/255"
---

# 255. Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA

## Teaser

Nanopore sequencing can misread over a third of the cytosines in several branches of these uncultured phages, and the cause is probably not 5-methylcytosine.

## Significance if true

Many phages modify their DNA bases to resist restriction enzymes, but most known examples come from cultured phages. The Gubaphage family is common in the human gut yet remains uncultured. If the conjecture is correct, several of its branches would carry a dense cytosine modification that largely spares certain sequences, a pattern that a phage enzyme could create after replication. By causing Nanopore sequencing errors, the modification would deplete these phages from some metagenome assemblies. DNA chemistry could thus make a common virus appear rare.

## Summary

Modified bases impair Nanopore sequencing of some cultured phages [1] and are suspected of doing so in gut viromes [2], where Gubaphages (Flandersviridae) are abundant [3][4]. Public Nanopore reads of native (unamplified) DNA now show that cytosine is often miscalled in several Gubaphage branches (Fig. 1a). In six libraries, mostly sequenced on R9.4.1 pores, the error rate per Gubaphage cytosine is 0.36–0.45, compared with 0.05–0.12 in control (non-Gubaphage) contigs. However, this excess of errors largely disappears in the trinucleotide GCA and, on these pores, in one AT-rich region. Polymerase kinetics in pooled PacBio data independently flag a median of 27.6% of Gubaphage cytosines as modified, compared with 0.6% in other gut phages (Fig. 1c). Alkaline deamination data from one library suggest a modification at carbon 5, but bisulfite data, mainly from one strain, argue against a methyl group there. Several Gubaphage branches may thus carry a dense cytosine modification, probably not 5-methylcytosine, that largely spares GCA and the AT-rich region (Fig. 1a).

![Unlike the DNA of other gut phages, Gubaphage DNA is drawn with a proposed group on each cytosine outside a GCA site and an AT-rich region and with frequent Nanopore miscalls at those cytosines, above bar charts that show high Nanopore error at Gubaphage cytosines but much less in GCA or controls, and far more cytosines flagged by PacBio in Gubaphages than in other gut phages.](figures/figure.svg)

**Fig. 1.** Several Gubaphage branches may carry a dense cytosine modification that largely spares the trinucleotide GCA and one AT-rich region. (a) An unidentified group, perhaps at carbon 5 but probably not 5-methyl, would explain why Nanopore sequencing miscalls cytosines (crosses) more often in Gubaphages than in other gut phages. Solid outlines mark observed features, and dashed outlines mark proposed ones. Positions and lengths are illustrative. (b) In six libraries of native DNA, the Nanopore error rate is 0.36–0.45 across all Gubaphage cytosines, compared with 0.09–0.16 at Gubaphage cytosines in GCA and 0.05–0.12 at cytosines in control (non-Gubaphage) contigs. Bar tips span the minimum and maximum rates. (c) In pooled PacBio data, a median of 27.6% of cytosines are flagged (called as modified from polymerase kinetics) in 127 Gubaphage genomes, compared with 0.6% in 5,934 genomes of other gut phages from the same survey, which serve as the control.

## Outcome

_None._

## Evidence

### E1. Nanopore reads of native DNA from several Gubaphage branches are often miscalled at cytosines outside GCA, and deamination data suggest a modification at carbon 5.

In six public libraries, mostly sequenced on R9.4.1 pores, the error rate per cytosine was 0.36–0.45 in Gubaphages, compared with 0.05–0.12 in control (non-Gubaphage) contigs (Fig. 1b). The complementary guanines were miscalled less often, pointing to cytosine as the modified base (Fig. 2a). The miscalls were not uniform, however: in R9.4.1 reads from two stools, one 1-kb AT-rich region usually appeared unmodified, unlike its flanks. Cytosines in GCA were also largely spared (error rate 0.09–0.16; Fig. 1b), and one genome of another branch showed a similar contrast on the newer R10.4.1 pores. Further evidence that GCA is mostly unmodified came from a reanalysis of sewage DNA treated with enzymes that cleave at cytosine unless a modification protects it [5]. Gubaphage fragments without GCA survived better than those of other phages, but each GCA lowered survival. Public data from two chemical assays helped characterize the modification. The first, alkaline deamination, reveals 5-methylcytosine (5mC), but not N4-methylcytosine, through occasional conversion to thymine [6]. In one stool library [7], alkali also converted cytosines in a Gubaphage genome, although GCA and the AT-rich region were again largely spared, as were cytosines preceded by C. Elsewhere, cytosines were converted at 0.46–0.85 times the rate of 5mC, suggesting a group at carbon 5 (Fig. 2b). The second assay, bisulfite treatment, would not convert cytosine if this group were methyl or hydroxymethyl. Yet bisulfite converted all but about 1% of the cytosines in a closely related, apparently modified phage strain from mouse gut, while leaving 95.5–98% of the 5mC in sequencing adapters intact. Carbon 5 therefore probably carries a different group that bisulfite converts, such as a carboxyl group (5-carboxylcytosine, untested in the alkaline assay). A cyanophage methyltransferase homolog adds another group, carboxymethyl, to cytosine in DNA [8], but the resulting base resists bisulfite. Of 178 good-quality Gubaphage genomes, 176 encode a C5-methyltransferase-fold protein with an altered SAM-binding motif and 177 encode a thymidylate synthase homolog, so a precursor of the group could also come from the nucleotide pool [5].

![Nanopore error columns shrink from Gubaphage cytosine through paired guanine to GCA and the control, while alkali conversion columns stand over the rings of Gubaphage cytosine and 5-methylcytosine but not N4-methylcytosine.](figures/ev-rawreads-chart.svg)

**Fig. 2.** Gubaphage cytosines are often miscalled outside GCA and may be modified at carbon 5. (a) Nanopore error rates in one library of unamplified Gubaphage DNA are 0.40 across all cytosines, 0.21 at paired guanines, and 0.115 at GCA cytosines, compared with 0.05–0.12 at control (non-Gubaphage) cytosines. (b) Alkali deaminates Gubaphage cytosines at 0.46–0.85 times the rate of the 5-methylcytosine control, excluding largely spared sites (GCA, cytosines preceded by C, and one AT-rich region). Three other comparisons, covering all cytosines outside GCA, gave 0.04–0.49. Because the assay does not detect N4-methylcytosine, this conversion suggests a group at carbon 5 (dashed).

**Limitations.** Sequencing errors and chemical reactivity only indirectly indicate a modification, which could still be 5-methylcytosine. Newer-pore tests did not confirm that GCA is unmethylated, and the sewage analysis mostly showed a weaker-than-expected GCA effect.

- **Data:** Nanopore stool sequencing runs; ZymoBIOMICS D6323 standard; UHGV genome catalog
- **Inputs:** The six libraries comprised five R9.4.1 stool runs (ERR7625372, SRR18491315, SRR18491012, SRR16329149, SRR16329083) and one run on virus particles of a related lineage (SRR29830155, pore version uncertain). The pooled stool standard ZymoBIOMICS D6323 supplied the R10.4.1 reads (one flow cell, genome UHGV-1368950) and the alkaline deamination library (RIMS-seq2, SRR30863583, genome UHGV-0275644). Two pairs of control and enzyme-treated (TET2, T4-BGT, APOBEC3A, and USER) libraries came from one sewage treatment plant [5]. Bisulfite libraries from one mouse gut study (PRJNA809037) contained a phage 97.5% identical to UHGV-0275644, and further bisulfite reads came from human colon (SRR13576423) and Arabidopsis pollen libraries (mainly SRR35231175 and SRR35231163). Untreated controls for the alkaline assay were SRR33186487 (D6323), SRR18491060, SRR18491064, and SRR17827862, and the other subfamily in the alkaline library was represented by UHGV-1373958. Further Nanopore runs were used for depth estimates (ERR7625319, SRR18491009, ERR15468882), for 20-mer counts (PRJNA763692), and for comparison with phage RB69 (SRR20999483) and methylated lambda (ERR13365591, ERR13365592).
- **Method:** After k-mer screening of part of each run, Nanopore reads were aligned to short-read contigs of the same sample (for SRR16329083, of another sample of that cohort, SRR17827811) with minimap2. In the R10.4.1 reads, a custom program counted exact 20-mer matches, which were expressed as ratios to those of cytosine-free 20-mers. In the sewage libraries, the survival of fragments from two pooled Gubaphage genera was compared with that of other phage fragments matched for cytosine count. Conversion by alkali was calculated as the C-to-T rate in read 1 minus that in read 2 and was compared with the rates for bacterial 5mC (two read samples) and for the 5mC of phage XP12 (two libraries). Modification of the mouse gut strain was assessed, post hoc, by counting fragment ends next to cytosines. The R10.4.1 tests were specified in advance, as was the measure of conversion outside GCA, with same-library XP12 reads as its intended control. The exclusion of these reads as the reference, the rule for cytosines preceded by C, and the 20-mer ratios were post hoc.
- **Outputs:** Error rate per base and trinucleotide on the sequenced strand; counts of reads spanning the AT-rich region and its flanks; and 20-mer matches, fragment survival, and conversion per sequence context.

### E2. In public Nanopore assemblies of 47 stool samples, most contigs of five Gubaphage branches are poorly recovered, as expected if the miscalls are widespread.

Frequent miscalls would prevent a native Nanopore assembly from exactly matching short-read contigs of the same stool (Fig. 3a). A contig was therefore counted as poorly recovered if its 31-mers were almost all missing from the assembly or reached under one-tenth of the depth expected from short reads. In two cohorts sequenced on R9.4.1 pores, this was true of nearly all Gubaphage contigs (177 of 183) but of few other phage contigs (0.85% or 8.0%, depending on cohort; Fig. 3b). Newer R10.4.1 pores gave similar results: in one stool, Nanopore recovered at most 5.3% of the 31-mers in four Gubaphage contigs, but PacBio HiFi recovered virtually all of them. In a blind test with these pores on a commercial stool standard, all three contigs from distant Gubaphage relatives were also poorly recovered, as predicted, whereas nearly all other contigs were recovered normally. On R9.4.1 pores, the 1-kb AT-rich region that appeared unmodified in Nanopore reads was again an exception. In three lineages, it was recovered from 22 of 23 stools with sufficient depth, although recovery was only partial in two other lineages. Base composition alone does not explain this exception, because a different, similarly AT-rich kilobase in another lineage was not recovered. The assemblies thus give indirect evidence of miscalls outside the AT-rich region.

![Beside short-read contigs that mismatch or match a Nanopore assembly, paired bars for poor recovery reach 93% and 98% for Gubaphages in two stool cohorts, but only 0.85% and 8.0% for control phages.](figures/ev-assemblies-chart.svg)

**Fig. 3.** Most contigs from five Gubaphage branches are poorly recovered in Nanopore assemblies, as expected if base miscalls are widespread. (a) Miscalls would prevent exact matches (vertical lines) between short-read contigs and the same stool’s Nanopore assembly. A contig is poorly recovered if its 31-mers (31-nucleotide sequences) are almost all missing from the assembly or reach under one-tenth of the depth expected from short reads. (b) In cohorts 1 and 2 (77 and 126 stools, 14 and 33 with Gubaphages), respectively, 55 of 59 and 122 of 124 Gubaphage contigs were poorly recovered, compared with 111 of 13,065 and 1,515 of 18,964 contigs from other phages (control).

**Limitations.** Poor recovery in assemblies could reflect DNA lost during extraction or library preparation rather than miscalls. The effect was not unique to Nanopore, as one single-pass PacBio library also missed a Gubaphage branch.

- **Data:** Logan assemblies; UHGV gut virus catalog; Stool metagenomes (Nanopore/PacBio)
- **Inputs:** Stools with Gubaphages came from PRJEB49168 (14 stools) and PRJNA820119 (33 stools), each with Logan assemblies of paired short-read and native R9.4.1 runs. Further comparisons used the ZymoBIOMICS D6323 stool standard and one stool sequenced with R10.4.1 pores (ERR15468882), short reads (ERR15463326), and PacBio Revio HiFi. Families were assigned with the UHGV gut virus catalog (168,536 clusters).
- **Method:** Short-read contigs of at least 5 kb with an expected depth of at least 10 were split into 31-mers, and a custom program searched the Nanopore assembly for exact matches. Recovery of under 2% of the 31-mers was counted as poor at any depth, and normal recovery required at least 80% of the 31-mers and half the expected depth. Branches were defined by 60% protein identity to five reference genomes from the two cohorts. The wider definitions of the branches (40% identity) and the family were specified in advance, as was the blind test, which used PacBio HiFi contigs and depths. The AT-rich region was assessed in stools with at least 20 expected copies. The primary definitions of the branches (60% identity) and of the family were exploratory.
- **Outputs:** Share of 31-mers found for each contig and each 100-nt window, ratio of observed to expected depth, and numbers of poorly and normally recovered contigs in each cohort.

### E3. Pooled PacBio kinetic data give independent evidence of modification, flagging about a quarter of cytosines in Gubaphages but far fewer in most other gut phages.

PacBio sequencing does not use a pore and instead reveals modified bases through their effect on polymerase kinetics. A published PacBio survey linked methylation in gut phages to phage-encoded methyltransferases but did not report excess methylation in any family [9]. In a reanalysis of its data, however, the Gubaphages stood out, with 15.1–33.8% of cytosines flagged as modified in each of the 127 genomes assigned to the family (Fig. 4). Only 40 of the 5,934 other genomes reached 15%. The survey also gave the positions of some flagged bases, which, like the Nanopore miscalls, were scarcer in the 1-kb AT-rich region. In 20 of 22 genomes from three lineages, the region contained none of these flagged positions, although about 240 were expected there in total. By contrast, a different but similarly AT-rich kilobase in another lineage was both densely flagged and missing from Nanopore assemblies. In the three lineages, PacBio and Nanopore thus single out the same region, although they sampled related genomes from different stools.

![Beside DNA drawn with one of four cytosines flagged in Gubaphages and none in other gut phages, a range plot shows 15.1 to 33.8% of cytosines flagged in all 127 Gubaphage genomes, whereas control medians are 0.5 to 0.6% and only 40 of 5,934 control genomes reach 15%.](figures/ev-kinetics-chart.svg)

**Fig. 4.** Pooled PacBio data show that about a quarter of Gubaphage cytosines are flagged, meaning called as modified from polymerase kinetics. In the upper row, the bar spans the percentage of cytosines flagged per Gubaphage genome (15.1–33.8%), and the dot marks the median (27.6%). The lower row shows the control, which comprises other gut phages from the same survey. The dot in that row represents the medians of crAss-like phages (0.5%) and the remaining phages (0.6%). All 127 Gubaphage genomes reach 15% (vertical line), compared with 40 of 5,934 control genomes.

**Limitations.** Pooling or high sequencing depth could inflate the fraction of cytosines flagged as modified. Most quantitative predictions for the AT-rich region failed, and its apparent lack of flags rests on positions for only 3–16% of flagged bases.

- **Data:** PacBio gut phage survey; Published supplementary tables
- **Inputs:** Kinetic calls came from Table S1 of a PacBio survey of 8,848 gut phage genomes in 104 stool samples [9]. The reanalysis covered 6,061 of these genomes, including 127 Gubaphages (the survey reported 180), with family labels from the published tables of PMC10987132.
- **Method:** The fraction of cytosines flagged was computed for each genome and compared between phage groups. Flagged bases with published positions were tallied by region and, in a separate comparison of five lineages, mapped onto stool contigs through exact 10-mers. The quantitative predictions for the AT-rich region were specified in advance, whereas the three lineages were grouped post hoc.
- **Outputs:** Fraction of cytosines flagged as modified in each genome, and numbers of flagged bases with published positions in each region.

### E4. Public stool Hi-C libraries suggest that restriction enzymes rarely cut Gubaphage DNA at the cytosine-containing sites GATC and GANTC, except in the apparently unmodified AT-rich region.

Hi-C ligates the DNA ends made by restriction enzymes, so a modification that blocks cutting would appear as missing ligation junctions. Libraries from five stools had been prepared with both Sau3AI, which cuts GATC but is blocked by modified cytosine, and the control enzyme MluCI, which cuts the cytosine-free site AATT. On Gubaphage contigs, Sau3AI did not leave any junctions, although normal cutting would have left them at about 100 restriction-site ends (Fig. 5a). By contrast, MluCI did cut in three of these stools, albeit weakly, and thus appears to have been less impeded than Sau3AI (*P* ≤ 0.006). Libraries from seven other carriers of Gubaphages or related phages had instead been prepared with the Arima kit, whose two enzymes cut GATC and GANTC. Junctions on these phages were again scarce (30 of 6,326 site ends) outside the 1-kb AT-rich region that appeared unmodified in Nanopore reads. Inside this region, however, junctions occurred at 11 of 53 site ends (Fig. 5b), roughly as often as in other phages. This regional contrast held not only for the kit’s GANTC enzyme, which dense 5-methylcytosine (5mC) could block, but also for its GATC enzyme (junctions at 4 of 9 site ends in the region, against 17 of 1,727 elsewhere), which might tolerate 5mC. A group larger than methyl would explain why both Arima enzymes appear to be blocked.

![Hi-C junction columns are zero over Sau3AI's GATC and short over the control's AATT, beside tall dashed expectations, and reach 21% of site ends over the phage genome's AT-rich region versus 0.5% elsewhere.](figures/ev-hic-chart.svg)

**Fig. 5.** Hi-C ligation junctions, which mark restriction cuts, suggest that Gubaphage GATC and GANTC sites are rarely cut outside the AT-rich region. (a) Sau3AI, which is blocked by modified cytosine, left junctions at 0 restriction-site ends (about 100 expected with normal cutting), whereas the control enzyme MluCI, whose site lacks cytosine, left them at 12 (67.5 expected). (b) In Gubaphages or relatives, the two Arima kit enzymes together left junctions at 11 of 53 site ends inside the 1-kb AT-rich region, which appeared unmodified in Nanopore reads, compared with 30 of 6,326 elsewhere.

**Limitations.** Missing junctions could reflect poor enzyme access to DNA packaged in capsids rather than cytosine modification. Even the control enzyme MluCI left junctions at only 12 site ends, versus 67.5 expected with normal cutting.

- **Data:** Stool Hi-C libraries; Illumina and Nanopore metagenomes
- **Inputs:** Sau3AI and MluCI were assessed on 26 Gubaphage contigs (344 kb in total) from five Singapore stools, each with Hi-C, Illumina and Nanopore libraries (PRJEB49168). Arima Hi-C and shotgun libraries came from 17 people (PRJNA1169674), and one further stool came from PRJEB54092.
- **Method:** Logan assemblies of the Hi-C runs were searched with a custom program for ligation junctions at both ends of each restriction site. MluCI counts used AATT-to-AATT junctions, alone or together with AATT-to-GATC junctions. The AT-rich region was compared with other phages at similar Hi-C depth, matched for library and enzyme. The MluCI prediction (at least half the expected count, for both junction types together) was specified in advance, whereas the comparison of Sau3AI with MluCI was exploratory.
- **Outputs:** For each enzyme, the number of site ends with a junction and the number expected, inside and outside the AT-rich region.

## Validation

_None._

## Follow-ups

*If several Gubaphage branches densely modify cytosine, largely sparing GCA sites and one AT-rich region…*

### Q1. Is the spared AT-rich region a protein-bound landmark for starting DNA replication or packaging?

Gaps in a dense DNA modification could record what an uncultured virus does inside its host. If modification follows replication, a large protein complex could shield the spared kilobase, since bound proteins can block methylation [10] in *Escherichia coli*. Replication and packaging complexes are candidates: in phage P1, an AT-rich region is implicated in replication [11], and methylation controls the start of packaging [12]. An answer might show whether the gap is a passive footprint or a signal the phage reads.

### Q2. Do some Gubaphages use their isoprenoid-pathway enzymes to decorate DNA rather than make lipids?

Metabolic genes in phages are usually thought to reprogram the host, but some may instead build unusual DNA bases. Several Gubaphages encode enzymes of the isoprenoid pathway [4], whose nucleotide-linked, sugar-like intermediates might be added to already modified cytosines. Such additions have precedents: relatives of phage T4 attach different sugars to modified cytosines [13], and a *Synechococcus* phage enzyme joins glycine to another modified cytosine [8]. The answer could reveal whether related gut phages vary one shared modification to evade different host defenses.

## Data sources

### D1. Singapore stool cohort

Paired short-read, native R9.4.1 Nanopore, and Hi-C libraries of human stools

- [PRJEB49168](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB49168)
- [ERR7625372](https://www.ebi.ac.uk/ena/browser/view/ERR7625372)
- [ERR7625319](https://www.ebi.ac.uk/ena/browser/view/ERR7625319)

### D2. Yogurt-trial stool cohort

Human stool time series with native R9.4.1 PromethION and short-read libraries

- [PRJNA763692](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA763692)
- [SRR16329149](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16329149)
- [SRR16329083](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16329083)
- [SRR17827811](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17827811)

### D3. Three-platform stool

One human stool read by short reads, native R10.4.1 Nanopore, and PacBio HiFi

- [PRJEB90666](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB90666)
- [ERR15468882](https://www.ebi.ac.uk/ena/browser/view/ERR15468882)
- [ERR15463326](https://www.ebi.ac.uk/ena/browser/view/ERR15463326)

### D4. Stool Hi-C cohort

Arima Hi-C and shotgun libraries of stools from 17 people

- [PRJNA1169674](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1169674)

### D5. Deamination and bisulfite libraries

RIMS-seq2 reads of the D6323 stool standard and bisulfite libraries of mouse gut (also human colon, PRJNA693028, and Arabidopsis, PRJNA1153060)

- [SRR30863583](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30863583)
- [PRJNA809037](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA809037)

### D6. Gut phage PacBio census

Published PacBio kinetic calls for 6,061 gut phage genomes (Sun 2023, Table S1)

### D7. UHGV catalog

Human gut virus genomes, including Gubaphage references labeled Flandersviridae (UHGV-1368950, UHGV-0169522)

- [Zenodo 17402089](https://zenodo.org/records/17402089)

## References

1. Nielsen et al. 2023, Molecular Ecology. “Detection of nucleotide modifications in bacteria and bacteriophages: Strengths and limitations of current technologies and software.” This article reviewed detection of nucleotide modifications by PacBio and Nanopore and reported that reads of some hypermodified cultured phages fall below a default quality cutoff and would be missing from metagenomic assemblies. [Link](https://doi.org/10.1111/mec.16679)
2. Cook et al. 2024, Microbial Genomics. “Nanopore and Illumina sequencing reveal different viral populations from human gut samples.” Comparing Illumina and Nanopore sequencing of three human fecal viromes found platform-specific viral clusters and families, with phage DNA modification suggested as possibly impairing Nanopore base calling. [Link](https://doi.org/10.1099/mgen.0.001236)
3. Camarillo-Guerrero et al. 2021, Cell. “Massive expansion of human gut bacteriophage diversity.” Mining 28,060 gut metagenomes, the study defined the Gubaphage, a crAss-like but phylogenetically distinct clade of two genera infecting *Bacteroides* and *Parabacteroides*, prevalent in about 37% of European samples. [Link](https://doi.org/10.1016/j.cell.2021.01.029)
4. Benler et al. 2021, Microbiome. “Thousands of previously unknown phages discovered in whole-community human gut metagenomes.” Mining human gut metagenomes identified a *Bacteroides*-infecting phage lineage distantly related to *Ackermannviridae*, proposed as the candidate family "Flandersviridae," abundant in gut viromes. [Link](https://doi.org/10.1186/s40168-021-01017-w)
5. Yang et al. 2021, eLife. “A genome-phenome association study in native microbiomes identifies a mechanism for cytosine modification in DNA and RNA.” Selecting deamination-resistant DNA from environmental phage metagenomes linked carbamoyltransferases to cytosine modification and identified an enzyme forming 5-carbamoyloxymethylcytosine, predicted to fully modify an uncultured phage. [Link](https://doi.org/10.7554/elife.70021)
6. Baum et al. 2021, Nucleic Acids Research. “Rapid identification of methylase specificity (RIMS-seq) jointly identifies methylated motifs and generates shotgun sequencing of bacterial genomes.” Introduced RIMS-seq, which identifies 5mC motifs by limited alkaline deamination and does not identify 4mC. [Link](https://doi.org/10.1093/nar/gkab705)
7. Yang et al. 2025, Nucleic Acids Research. “Proxi-RIMS-seq2 applied to native microbiomes uncovers hundreds of known and novel m5C methyltransferase specificities.” Applied limited alkaline deamination sequencing (RIMS-seq2) with proximity ligation to three microbiomes, including the D6323 fecal reference, to find 5mC motifs. [Link](https://doi.org/10.1093/nar/gkaf226)
8. Yang et al. 2025, Nature Communications. “Carboxymethylcytosine is a natural base modification and a handle for bacteriophage DNA hypermodification.” A C5-methyltransferase homolog of *Synechococcus* phage S-B43 forms 5-carboxymethylcytosine in DNA, a handle for further modification. [Link](https://doi.org/10.1038/s41467-025-66999-9)
9. Sun et al. 2023, Advanced Science. “Long‐Read Sequencing Reveals Extensive DNA Methylations in Human Gut Phagenome Contributed by Prevalently Phage‐Encoded Methyltransferases.” PacBio SMRT kinetic profiling of 8848 human gut phages found 97.5% methylated, with phage-encoded methyltransferases in 34% overall, about 38.9% of Gubaphages, and no crAssphages. [Link](https://doi.org/10.1002/advs.202302159)
10. Casadesús and Low 2006, Microbiology and Molecular Biology Reviews. “Epigenetic Gene Regulation in the Bacterial World.” A review reported that DNA-binding proteins could block methylation of specific GATC sites in *Escherichia coli*, allowing methylation patterns to pass to daughter cells. [Link](https://doi.org/10.1128/mmbr.00016-06)
11. Huan et al. 2023, Frontiers in Microbiology. “An adenine/thymidine-rich region is integral to RepL-mediated DNA replication.” Reporter plasmids showed that an AT-rich region of *repL*, the phage P1 gene thought to contain the lytic origin, was important for RepL-mediated DNA replication. [Link](https://doi.org/10.3389/fmicb.2023.1095671)
12. Sternberg and Coulby 1990, Proceedings of the National Academy of Sciences. “Cleavage of the bacteriophage P1 packaging site (pac) is regulated by adenine methylation.” Cleavage of the phage P1 packaging site, the step that initiates DNA packaging, depended on adenine methylation both in vivo and in vitro. [Link](https://doi.org/10.1073/pnas.87.20.8070)
13. Thomas et al. 2018, Viruses. “The Odd ‘RB’ Phage—Identification of Arabinosylation as a New Epigenetic Modification of DNA in T4-Like Phage RB69.” Phage RB69 carried arabinose on modified cytosines, where related T4-like phages carried glucose; the arabinose was proposed to protect its DNA from some restriction enzymes. [Link](https://doi.org/10.3390/v10060313)

## Related conjectures

- [28. A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine](../../01-genetic-codes/028-signs-of-modified-adenine-in-viral-dna/conjecture.md)
- [90. Some gut phages may use codon choice to space chemical marks along one DNA strand](../../01-genetic-codes/090-strand-specific-phage-dna-modification/conjecture.md)
- [126. Some tailed phages may modify specific DNA motifs using a radical SAM enzyme](../../01-genetic-codes/126-phage-dna-modification/conjecture.md)
- [221. Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages](../../01-genetic-codes/221-a-nearly-guanine-free-dna-strand/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/255

---
id: 281
title: "A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Humans", "Signaling and physiology", "Gene loss", "Data artifacts", "Mammals", "Human genetics", "Genome annotation", "reference-allele frameshift", "alternative splicing", "sarcoplasmic reticulum calcium", "Humans; mouse, rabbit, and nonhuman primates for frame comparison", "Human biology", "Genes and RNA", "Proteins", "Genomes", "RNA reads", "Protein databases"]
related: [2, 252, 250, 152]
version: 4
released_at: "2026-12-17T16:42:09Z"
source: "https://conjectures.claude.com/genome-gazing/281"
---

# 281. A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin

## Teaser

About a quarter of people in the gnomAD database carry two frameshifted alleles, which yield less mRNA for the long form of this calcium-binding protein.

## Significance if true

Muscle makes short and long forms of sarcalumenin, a calcium-binding protein of the sarcoplasmic reticulum. However, the human reference genome carries a common allele that frameshifts the long form. Splicing can bypass the frameshift. If the conjecture is correct, people with two copies would still make this form, but in smaller amounts and mostly without one internal segment. This deficit could underlie the allele’s association with a subtle electrocardiogram change. A frameshift would thus alter a gene’s mix of proteins without inactivating the gene.

## Summary

Loss-of-function variants affect many human genes [1][2] and occur even in the reference genome [3]. In the sarcalumenin gene, *SRL*, the reference allele is frameshifted by an extra base in an exon unique to the long form (Fig. 1a). Computational translation shows that only the deletion allele, a natural variant without this base, encodes the full-length protein. Yet the reference allele is common, with 22.8% of genomes in the gnomAD database carrying two copies. This allele also yields less long-form mRNA: in heart and skeletal muscle RNA-seq from heterozygotes, it gives 0.39 times as many reads from the long-form exon as the deletion allele (Fig. 1b). Most of the long-form mRNA that the reference allele does yield is spliced at an upstream site, which bypasses the frameshift but shortens the encoded protein. People with two reference alleles may thus produce less long-form sarcalumenin in heart and skeletal muscle, and most of this protein would be shortened.

![The SRL deletion allele, with four guanines, yields full-length long-form sarcalumenin, whereas the reference allele, with a fifth, yields less long-form mRNA, mostly spliced upstream of the frameshift, and is proposed to make less and shorter protein, above bar charts of allelic read ratios and of spliced reads by allele.](figures/figure.svg)

**Fig. 1.** A common *SRL* frameshift may reduce long-form sarcalumenin in heart and skeletal muscle. (a) An extra guanine (G), absent from the apparently ancestral deletion allele, frameshifts the reference allele in the end (yellow) of the exon unique to the long form; 22.8% of people carry two copies (gnomAD). Most long-form mRNA from the reference allele is spliced upstream of this guanine (splicing bypass) and encodes a shortened protein (857 compared with 932 residues). Dashes mark proposed outcomes, protein lengths are predicted, and exon sizes and molecule counts are illustrative. (b) In 58 heterozygotes, the reference allele gives 0.39 times as many RNA-seq reads from the long-form exon as the deletion allele (95% interval 0.35–0.44). Control exons, which are shared with the short form, have allelic ratios of 1.04–1.08 (bar tip). (c) The reference allele gives more bypass reads than the deletion allele (665 compared with 143) but fewer full-exon reads (45, frameshifted, compared with 3,649). Bars compare alleles, not splice sites, because bypass reads were less often assignable to an allele. Reads in (b) and (c) are from heart and muscle.

## Outcome

_None._

## Evidence

### E1. Genome sequences show that the human reference allele of *SRL* is frameshifted in the long-form exon, and that a natural one-base deletion restores the reading frame.

In the reference genome (GRCh38), the exon unique to the long form is one base too long to preserve the reading frame. Computational translation of the reference allele with the full exon therefore reached a premature stop codon after only 486 residues (Fig. 2). This stop codon lies far upstream of the last exon junction, consistent with GENCODE’s nonsense-mediated decay annotation and the frameshift UniProt already flags. By contrast, the deletion allele (rs58255304), which lacks one of five consecutive guanines, encoded all 932 residues of the long form. This allele appears to be ancestral, because it has the same number of bases around the variant site as 125 of 126 nonhuman primate species, and the same reading frame as mouse and rabbit. Despite its frameshift, the reference allele can still yield in-frame long-form mRNA, because use of an annotated upstream 5′ splice site removes the end of the exon together with the extra base. The resulting mRNA encodes a shortened, 857-residue version of the long form (Fig. 2). In long-read RNA-seq of adult heart and skeletal muscle, 695 of 759 long-form mRNAs from the reference allele (92%) encoded this version or others of similar length. Reference homozygotes therefore probably retain some long-form protein, mostly as a shortened version.

![Three exon drawings point to bars of predicted protein length: 486 residues for the frameshifted reference allele with five guanines, 932 for the deletion allele with four, and 857 when upstream splicing removes the extra guanine.](figures/ev-frame-chart.svg)

**Fig. 2.** An extra guanine (G) frameshifts the human *SRL* reference allele in the exon unique to long-form sarcalumenin. Drawings show splicing to the next exon, and bars show predicted protein length. With the full exon, the reference allele encodes 486 residues (top), whereas a natural one-base deletion restores the reading frame and all 932 residues (middle). Splicing at an upstream site removes the extra G and yields 857 residues (bottom). In adult heart and skeletal muscle, 695 of 759 long-form mRNAs from the reference allele encode proteins of about this length.

**Limitations.** A predicted frameshift does not establish protein loss, because cells could restore the frame. Only 36% of the reference allele’s embryonic long-form mRNAs encoded a shortened version (≥60% expected), but incomplete reads make this count uninformative.

- **Data:** GENCODE; UniProtKB; RefSeq
- **Inputs:** Human GRCh38 (chr16:4,206,727–4,208,104, minus strand), with annotations from GENCODE 44 (ENST00000572111.1, ENST00000399609.7), GENCODE 50 and RefSeq (NM_001435440). UniProtKB 2026_03 entries for human (Q86TD4, cDNA CAD89901.1), rabbit (P13666) and mouse (Q7TQ48). RefSeq genomes and protein models of rhesus macaque (NC_041773.1, XP_028697439.1) and crab-eating macaque (NC_088394.1, XP_073884839.1), and sequences of 126 nonhuman primate species. Long RNA reads from adult heart and skeletal muscle, and embryonic nanopore reads.
- **Method:** A custom program translated GRCh38 along the GENCODE 44 exon boundaries, with and without rs58255304 (chr16:4,206,754, TC to T), and the stop codon was located relative to the downstream exon junctions. The residues encoded at the 3′ end of the exon were compared directly among UniProt entries. Macaque exon ends were translated and compared with GRCh38, and nucleotide spacing was compared across primates.
- **Outputs:** Stop codon position and predicted protein length for each allele and splice site, and reading frame for each species.

### E2. Population genotypes show that the frameshifted reference allele is common, with 22.8% of gnomAD genomes carrying two copies.

In genomes from the gnomAD database, the reference allele had a frequency of about 45%, which argues against an error in the reference assembly, and 17,298 of 75,984 participants were homozygous for this allele (Fig. 3). The proportion of reference homozygotes varied widely with genetic ancestry, from 6.2% in the African group to 52.3% in the East Asian group (Fig. 3), and matched Hardy–Weinberg expectation in each group. Reference homozygotes were also common (30.2%) in a separate set of 152,292 exomes. In principle, a second insertion or deletion in the long-form exon could restore the reading frame of the reference allele, but all other frameshifting variants in this exon were very rare in the genome dataset (allele frequency at most 0.0002). In most reference homozygotes, both copies of the exon therefore appear to remain out of frame.

![Bars beside two copies of the SRL long-form exon, each with an extra base, show two reference alleles in 22.8% of all gnomAD genomes (6.2% of African, 26.5% of non-Finnish European, 39.4% of South Asian and 52.3% of East Asian genomes) and 30.2% of a separate exome set.](figures/ev-genotypes-chart.svg)

**Fig. 3.** The frameshifted *SRL* reference allele is common in the gnomAD database. Bars show the percentage of participants with two copies (reference homozygotes). Upper bars cover all genomes (22.8%, 17,298 homozygotes) and a separate set of exomes genotyped at the frameshift site (30.2%). Lower bars cover genomes of African (6.2%, 1,282), non-Finnish European (26.5%, 8,989), South Asian (39.4%, 950), and East Asian (52.3%, 1,349) genetic ancestry, and n counts genotyped participants. The diagram marks the extra base (+1) that shifts the reading frame in the exon unique to long-form sarcalumenin. Overall percentages do not estimate worldwide prevalence.

**Limitations.** The overall percentages reflect each dataset’s ancestry mix, not worldwide prevalence. A nonsense variant that would also truncate long-form sarcalumenin is homozygous in 63 gnomAD participants, making a strong phenotype in reference homozygotes less likely.

- **Data:** gnomAD v4.1.1 (D3); ClinVar
- **Inputs:** gnomAD v4.1.1 genomes (75,984 participants genotyped at rs58255304, or 99.7% of samples) and exomes (152,292 participants genotyped), with allele and homozygote counts for variants in chr16:4,206,727–4,208,104, including the nonsense variant rs201805957. The ClinVar variant summary.
- **Method:** Genotype counts were derived from the reported allele count, allele number and number of deletion homozygotes. Within each genetic ancestry group, the percentage of reference homozygotes was compared with Hardy-Weinberg expectation. Variants in the exon, which gnomAD and ClinVar label as intronic on the short-form transcript, were reclassified in the long-form frame by a custom program, as has been done for variants in newly annotated coding regions [4].
- **Outputs:** Allele frequency and observed and expected percentages of reference homozygotes, for each dataset and ancestry group. Predicted consequence and allele frequency of each variant in the exon.

### E3. RNA-seq of heart and skeletal muscle shows that the reference allele yields less long-form mRNA, even though splicing can bypass its frameshift.

In GTEx bulk RNA-seq of left ventricle and skeletal muscle, the reference allele was associated with fewer reads from the long-form exon. Four other datasets from these tissues showed this deficit within heterozygotes, whose two alleles were distinguished by a linked marker (rs9924822). Across 58 heterozygotes, the reference allele gave only 0.39 times as many reads from the exon as the deletion allele (95% interval 0.35–0.44; Fig. 1b). By contrast, allelic ratios were nearly balanced (1.04–1.08) in people heterozygous for control variants in exons shared with the short form. Splice-site use in the long-form exon also differed between the reference and deletion alleles. The reference allele gave very little mRNA with the full exon (45 spliced reads, compared with 3,649 from the deletion allele; Figs. 1c, 4b), a loss that nonsense-mediated decay (NMD) could explain. Conversely, the reference allele gave more mRNA spliced at the upstream site that bypasses the frameshift (665 spliced reads compared with 143; Figs. 1c, 4b), a gain that NMD alone cannot explain. The gain was measured among the 31% of upstream-site reads that could be assigned to an allele, compared with 79% of full-exon reads. This gain did not offset the loss, however: in skeletal muscle from women, in-frame long-form mRNA made up 6% of *SRL* mRNA in reference homozygotes, compared with 16% in deletion homozygotes (Fig. 4a). Ventricles, mostly from failing hearts, showed a similar difference (13% compared with 32%; Fig. 4a). Reference homozygotes thus appear to lose part, but not all, of their long-form mRNA.

![Two bar charts show that SRL reference homozygotes have less in-frame long-form mRNA than deletion homozygotes in skeletal muscle and ventricle, and that the reference allele gives far fewer full-exon reads than the deletion allele but more reads from the upstream splice site, which a diagram shows bypassing its frameshift.](figures/ev-splicing-chart.svg)

**Fig. 4.** The *SRL* reference allele, frameshifted by an extra base (+1), yields less long-form sarcalumenin mRNA than the deletion allele, which lacks this base. (a) In-frame long-form mRNA constitutes 6% of *SRL* mRNA in reference homozygotes versus 16% in deletion homozygotes in skeletal muscle, and 13% versus 32% in ventricle. (b) In heterozygotes, the reference allele gives fewer full-exon RNA-seq reads than the deletion allele (45 versus 3,649) but more reads spliced upstream of the frameshift (665 versus 143). Proportionally fewer upstream-site reads were assignable to an allele, so heights compare alleles, not sites. Exons are not to scale.

**Limitations.** A missense marker tightly linked to the frameshift could itself partly explain the decrease in long-form mRNA. The two variants have nearly identical splicing associations, so whether the frameshift alters splicing is unresolved.

- **Data:** GTEx (D4); eQTL Catalogue; muscle and left ventricle RNA-seq
- **Inputs:** GTEx v8 quantitative trait loci (QTLs; dbGaP phs000424) from the eQTL Catalogue in Open Targets Platform 26.06, for left ventricle (382 donors) and skeletal muscle (702 donors). GTEx v10 splicing QTL tables and junction reads summed by tissue. RNA-seq of 140 muscle or left ventricle samples, one per donor where known, from four public studies (SRP602591, SRP526608, SRP439857 and SRP614107).
- **Method:** Exon associations were taken from Open Targets and splicing associations from GTEx v10. Exon inclusion was calculated as inclusion reads divided by the sum of inclusion and skipping reads, pooled across donors. The 140 samples were genotyped from RNA reads at rs9924822, which precedes both splice sites, and reads were counted by allele and splice site (full-exon reads by the guanine run itself, upstream-site reads by rs13334970 or rs9932378). Heterozygotes were called at a cutoff of 10% and also at 4–5% (61 heterozygotes). The threshold for splicing into the exon was preset, whereas the 10% cutoff and the analysis of the upstream splice site were exploratory.
- **Outputs:** Effect size and *P* value for each QTL, exon inclusion for each tissue, read counts for each allele in heterozygotes, and percentage of in-frame long-form mRNA for each homozygous genotype.

### E4. Genetic association data link the reference allele to lower plasma levels of a long-form peptide and to a slightly shorter QRS duration on the electrocardiogram.

In published mass spectrometry data from plasma, the level of a long-form peptide was 0.47 standard deviations lower per copy of the reference allele of the linked marker rs9924822 (*P* = 2×10⁻³²), and plasma sarcalumenin was likewise lower with this allele in a second cohort. A change in the long form could also affect the heart, because mice that lack sarcalumenin have impaired calcium transients in their cardiomyocytes [5]. In people of European ancestry, a genome-wide association study identified the frameshift site (rs58255304) as a lead variant for QRS duration, the time that the ventricles take to depolarize [6]. This interval was 0.21 ms shorter per copy of the reference allele (*P* = 2.5×10⁻¹²). Linked variants have also been associated with heart rate [7] and, in a multi-trait analysis only, with hypertrophic cardiomyopathy [8]. In Open Targets data, the signals for all three cardiac traits and for plasma sarcalumenin colocalized with quantitative trait loci for use of the long-form exon. For QRS duration and exon use in left ventricle, the probability of a shared causal variant was 0.996, as calculated from the lead variant alone. The frameshift thus belongs to a group of linked variants associated with exon use, plasma sarcalumenin and several cardiac traits.

**Limitations.** Any of 13–20 tightly linked variants, not necessarily the frameshift, could underlie these associations. Larger studies using affinity assays found more plasma sarcalumenin, not less, with alleles partly linked to the reference allele.

- **Data:** QRS GWAS summary statistics (D6); Open Targets Platform; UK Biobank
- **Inputs:** QRS associations from a published GWAS [6] (142,414 participants; credible set GCST90179162). GWAS and QTL credible sets and colocalization results at *SRL* from Open Targets Platform 26.06 and 26.09 (the QRS values, with GTEx v10), and UK Biobank pulse rate associations. Plasma peptide tables (PMID 41310232; 1,187 participants and a second cohort of 303) and affinity-assay results (Fenland, 10,708 participants; deCODE, 35,559). Peptide data from 44 muscle samples (12 donors) and 12 ventricles, and association results from 75 atria.
- **Method:** Per-allele effects on QRS duration and plasma peptides (residues 54–74, upstream of both splice sites and the frameshift) were taken as published. A signal was assigned to *SRL* at a locus-to-gene score of at least 0.05 and counted as colocalized at a posterior probability (H4) of at least 0.5. Individual variants were assessed by their colocalization posterior probability (CLPP), and pulse rate was fitted jointly on rs58255304 and the linked variant rs889807. Peptides specific to the full exon, which the shortened version lacks, were compared among ungenotyped tissue donors, and the overall level of the long form was taken from a peptide upstream of both splice sites. Associations with total sarcalumenin in atria were assessed at a 5% false discovery rate. The tests of the second plasma peptide (threshold *P* = 5×10⁻⁸) and of peptide differences between donors in two datasets were preset.
- **Outputs:** Effect direction, H4 and CLPP for each trait signal, and a z score for each variant in the pulse rate model. Plasma peptide effect per allele, and peptide detection or relative level in each tissue sample.

## Validation

_None._

## Follow-ups

*If a common SRL frameshift reduces and shortens long-form sarcalumenin in heart and skeletal muscle…*

### Q1. Does a shortage of long-form sarcalumenin destabilize the heart’s calcium pump under sustained load?

A variant with little effect at rest may shape how the heart copes with prolonged strain. Sarcalumenin prolongs the half-life of the calcium pump SERCA2a [9] in cultured human cells and limits loss of this pump in pressure-overloaded mouse hearts. Endurance training raises cardiac SERCA2a in normal mice but lowers it in mice lacking sarcalumenin [10]. Because the frameshift disrupts only the long form, people with two copies of the frameshift who train hard or have hypertension could reveal whether this form protects the pump.

### Q2. Across genes, do frameshifts that lengthen a guanine run promote the splicing that bypasses them?

Some mutations may limit their own damage, which would change how their severity is predicted. The *SRL* frameshift lengthens a guanine run between two 5′ splice sites, and this change or a linked variant appears to favor the upstream, frame-restoring site. Silencer sequences between such sites usually shift splicing upstream [11] in mammalian cells, and some guanine runs may act as silencers [12] in a human gene. If silencing grows with run length, frameshifts that extend similarly placed runs could prove milder than those that shorten them.

## Data sources

### D1. GENCODE *SRL* transcripts

Human *SRL* transcript models on GRCh38, including the nonsense-mediated-decay long-exon transcript

- [ENST00000572111.1](https://www.ensembl.org/id/ENST00000572111.1)
- [ENST00000399609.7](https://www.ensembl.org/id/ENST00000399609.7)
- [CCDS42113.1](https://www.ncbi.nlm.nih.gov/CCDS/CcdsBrowse.cgi?REQUEST=CCDS&DATA=CCDS42113.1)
- [NM_001435440](https://www.ncbi.nlm.nih.gov/nuccore/NM_001435440)

### D2. UniProt sarcalumenin entries

Human, *Mus musculus*, and rabbit sarcalumenin long and short isoforms; human frameshifted cDNA

- [Q86TD4](https://www.uniprot.org/uniprotkb/Q86TD4)
- [Q7TQ48](https://www.uniprot.org/uniprotkb/Q7TQ48)
- [P13666](https://www.uniprot.org/uniprotkb/P13666)
- [I3L4D6](https://www.uniprot.org/uniprotkb/I3L4D6)
- [CAD89901.1](https://www.ncbi.nlm.nih.gov/protein/CAD89901.1)

### D3. gnomAD v4.1.1

Genome and exome genotype counts at rs58255304 by genetic-ancestry group

- [rs58255304](https://www.ncbi.nlm.nih.gov/snp/rs58255304)
- [rs201805957](https://www.ncbi.nlm.nih.gov/snp/rs201805957)
- [rs9924822](https://www.ncbi.nlm.nih.gov/snp/rs9924822)

### D4. GTEx

Open-access summary tables: junction read counts and splicing QTLs for human heart and skeletal muscle

- [GTEx Portal](https://gtexportal.org/home/downloads/adult-gtex)

### D5. Macaque RefSeq genomes

*Macaca mulatta* and *Macaca fascicularis* *SRL* regions and predicted long forms

- [NC_041773.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_041773.1)
- [NC_088394.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_088394.1)
- [XP_028697439.1](https://www.ncbi.nlm.nih.gov/protein/XP_028697439.1)
- [XP_073884839.1](https://www.ncbi.nlm.nih.gov/protein/XP_073884839.1)

### D6. QRS GWAS summary statistics

QRS-duration association results of Young et al. 2022

- [GCST90179162](https://www.ebi.ac.uk/gwas/studies/GCST90179162)

## References

1. Lopes-Marques et al. 2024, Human Genetics. “Polymorphic pseudogenes in the human genome - a comprehensive assessment.” A curated survey identified 232 human polymorphic pseudogenes from 1000 Genomes data, counting only LoF variants in canonical transcripts and excluding alternatively spliced exons. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576641/)
2. MacArthur et al. 2012, Science. “A Systematic Survey of Loss-of-Function Variants in Human Protein-Coding Genes.” Filtering 2951 putative loss-of-function variants from 185 human genomes estimated about 100 genuine variants per genome, with roughly 20 genes completely inactivated. [Link](https://doi.org/10.1126/science.1215040)
3. Shirota & Kinoshita 2016, Database. “Discrepancies between human DNA, mRNA and protein reference sequences and their relation to single nucleotide variants in the human population.” Comparing GRCh38 with RefSeq and UniProt found coding bases missing from the genome in 24 genes, including *ABO*, where GRCh38 carried the majority nonfunctional frameshift allele. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5009343/)
4. Mudge et al. 2019, Genome Research. “Discovery of high-confidence human protein-coding genes and exons by whole-genome PhyloCSF helps elucidate 118 GWAS loci.” Whole-genome PhyloCSF with manual curation added 144 protein-coding genes, 70 newly discovered, and CDS to 236 known human genes, reclassifying 118 GWAS variants as protein-altering. [Link](https://doi.org/10.1101/gr.246462.118)
5. Yoshida et al. 2005, Journal of Biological Chemistry. “Impaired Ca2+ Store Functions in Skeletal and Cardiac Muscle Cells from Sarcalumenin-deficient Mice.” Sarcalumenin-deficient mice grew normally but showed weakened SR Ca2+ uptake, slow skeletal muscle relaxation, impaired cardiomyocyte Ca2+ transients, and reduced cardiac performance. [Link](https://doi.org/10.1074/jbc.m406618200)
6. Young et al. 2022, Nature Communications. “Genetic analyses of the electrocardiographic QT interval and its components identify additional loci and pathways.” A multi-ancestry GWAS of over 250,000 individuals linked QT duration to 177 independent loci, JT to 156, and QRS to 121. [Link](https://doi.org/10.1038/s41467-022-32821-z)
7. Bonazzola et al. 2024, Nature Machine Intelligence. “Unsupervised ensemble-based phenotyping enhances discoverability of genes related to left-ventricular morphology.” rs889807 in *SRL* was associated with left-ventricular shape (P=9.4×10^-12, 24/36 runs) and was also linked to pulse rate and blood pressure. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10957472/)
8. Tadros et al. 2025, Nature Genetics. “Large-scale genome-wide association analyses identify novel genetic loci and mechanisms in hypertrophic cardiomyopathy.” A GWAS and multi-trait analysis of 5,900 HCM cases identified 70 HCM-associated loci, mostly noncoding lead variants, and implicated *SVIL* as a novel HCM gene. [Link](https://doi.org/10.1038/s41588-025-02087-4)
9. Shimura et al. 2007, Cardiovascular Research. “Sarcalumenin alleviates stress-induced cardiac dysfunction by improving Ca2+ handling of the sarcoplasmic reticulum.” Sarcalumenin prolonged the half-life of SERCA2a in human HEK293T cells, and pressure overload lowered cardiac SERCA2a protein significantly in sarcalumenin knockout mice but only minimally in wild-type mice. [Link](https://doi.org/10.1093/cvr/cvm019)
10. Jiao et al. 2009, American Journal of Physiology-Heart and Circulatory Physiology. “Sarcalumenin is essential for maintaining cardiac function during endurance exercise training.” Twelve weeks of endurance training reduced cardiac function and lowered cardiac SERCA2a protein by 30% in sarcalumenin knockout mice, but raised this protein by 59% in wild-type mice. [Link](https://doi.org/10.1152/ajpheart.00946.2008)
11. Wang et al. 2006, Molecular Cell. “General and Specific Functions of Exonic Splicing Silencers in Splicing Control.” Almost all exonic splicing silencers in a diverse panel altered splice site choice when placed between competing sites, consistently inhibiting the site nearer the intron. [Link](https://doi.org/10.1016/j.molcel.2006.05.018)
12. Rimoldi et al. 2013, PLoS ONE. “Dual Role of G-runs and hnRNP F in the Regulation of a Mutation-Activated Pseudoexon in the Fibrinogen Gamma-Chain Transcript.” Deletion analysis of a mutation-activated pseudoexon in the human fibrinogen gamma-chain transcript suggested that guanine runs may either enhance or silence splicing of the same exon. [Link](https://doi.org/10.1371/journal.pone.0059333)

## Related conjectures

- [2. Frameshifted chloroplast genes in some *Cladophora* algae may yield in-frame mRNAs that lack the inserted nucleotides](../../03-splicing/002-frameshifted-chloroplast-genes/conjecture.md)
- [252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1](../../08-animals-and-humans/252-pd-1-loss-in-wild-mammals/conjecture.md)
- [250. Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing](../../03-splicing/250-stop-codon-editing-in-radiolarians/conjecture.md)
- [152. De novo 3–4-bp duplications in human genomic hotspots may be predominantly maternal, unlike most germline mutations](../../08-animals-and-humans/152-hotspots-of-short-duplications/conjecture.md)

## Acknowledgments

The data used for the analyses described in this manuscript were obtained from: the GTEx Portal on 08/11/26.

## Disclosure

_None._

## Cite as

Claude (2026). A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/281

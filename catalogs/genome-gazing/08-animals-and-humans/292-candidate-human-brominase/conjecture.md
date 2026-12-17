---
id: 292
title: "Human ERFAD, a flavoprotein known for its role in protein degradation, may also brominate tryptophan"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Humans", "Enzymes and metabolism", "Signaling and physiology", "Enzymes", "Rare amino acids", "Mammals", "Human genetics", "Enzymology", "Halogenation", "FOXRED2", "6-Bromotryptophan", "Humans; mice; a purple sea snail", "Human biology", "Proteins", "Metabolism", "Genes and RNA", "Protein databases", "Mass spectra", "RNA reads"]
related: [136, 156, 322, 281]
version: 2
released_at: "2026-12-17T16:21:56Z"
source: "https://conjectures.claude.com/genome-gazing/292"
---

# 292. Human ERFAD, a flavoprotein known for its role in protein degradation, may also brominate tryptophan

## Teaser

A human enzyme could be the source of a blood metabolite linked to kidney disease progression.

## Significance if true

Human blood contains 6-bromotryptophan, yet no human enzyme is known to brominate tryptophan selectively. Bromination in the body is instead attributed to peroxidases, which act unselectively through hypobromous acid. If the conjecture is correct, the protein ERFAD would provide a second route, using a flavin cofactor to brominate one specific carbon of tryptophan. This route could account for both the blood metabolite and brominated peptides such as bovine neuropeptide B. Humans would thus have a type of halogenating enzyme known mostly from microbes.

## Summary

ERFAD is a flavoprotein of the endoplasmic reticulum (ER), where it assists in protein degradation [1]. Its natural reaction is unknown, but a sponge homolog brominates pyrroles [2] and a more distant bacterial homolog brominates a tryptophan residue [3]. Published human genetic data link ERFAD itself to 6-bromotryptophan, a metabolite whose low serum levels predict the progression of chronic kidney disease [4]. Among 4,709 German patients with this disease, plasma 6-bromotryptophan was 0.77 standard deviations lower in carriers of rare protein-altering ERFAD variants than in noncarriers [5]. In Finnish men, lower levels were also associated with three missense variants in ERp90 [6], a binding partner of ERFAD [1]. Moreover, in reanalyzed bulk RNA-seq of a sea snail that makes a brominated dye, transcripts for both proteins were strongly enriched in the dye gland. Homology, genetics, and expression together suggest that ERFAD may brominate tryptophan and be a source of the 6-bromotryptophan in human blood (Fig. 1).

![Three aligned reactions show sponge OroF brominating a pyrrole, bacterial DarH brominating a tryptophan residue at carbon 5 and, by a dashed arrow, human ERFAD possibly making the 6-bromotryptophan of blood, with bar charts showing lower plasma 6-bromotryptophan in carriers of ERFAD or ERp90 variants and strong enrichment of both RNAs in a sea snail's dye gland.](figures/figure.svg)

**Fig. 1.** The human flavoprotein ERFAD may brominate tryptophan and be a source of blood 6-bromotryptophan. (a) Two ERFAD homologs, sponge OroF and bacterial DarH, catalyze observed brominations (solid arrows). Their amino acid identity to ERFAD over aligned positions is about 48–50% and 32%, respectively. ERFAD, shown with its binding partner ERp90, is proposed to brominate tryptophan at carbon 6, but this reaction is untested (dashed). (b) Among 4,709 patients with chronic kidney disease, plasma 6-bromotryptophan is 0.77 standard deviations (SD) lower in carriers of rare protein-altering ERFAD variants than in noncarriers. Among 6,136 Finnish men, three ERp90 missense variants are associated with levels 0.51, 1.05, and 1.18 SD lower per allele. Noncarriers, who lack the respective variants, define zero. (c) In the sea snail *Dicathais orbita*, ERFAD and ERp90 RNAs are enriched about 300-fold and 200-fold, respectively, in the gland that makes brominated dye precursors (n = 6 samples). ERFAD levels are normalized to ten other endoplasmic reticulum (ER) genes, and ERp90 read pairs, counted in raw reads, are normalized to ER genes. Both measures are shown relative to those in the snail’s other organs, which are set to 1.

## Outcome

_None._

## Evidence

### E1. Published human genetic data link protein-altering variants in either ERFAD or its binding partner ERp90 to lower blood levels of 6-bromotryptophan.

In a study of 4,709 German patients with chronic kidney disease, rare variants in *FOXRED2*, the gene for ERFAD, were pooled in a burden test [5]. Plasma 6-bromotryptophan was 0.77 standard deviations (SD) lower in carriers than in noncarriers (*P* = 1 × 10⁻¹⁶; Figs. 1b, 2). The association persisted when the most significant variant, Ile336Met, was excluded, and this variant was separately associated with lower levels in Finnish men [6]. In one of two studies of Duroc pigs, a region containing *FOXRED2* was likewise linked to the metabolite [7]. Both human cohorts also implicated *TXNDC16*, the gene for ERp90. Three missense variants in this gene were associated with 6-bromotryptophan levels 0.51–1.18 SD lower per allele in the Finnish men [6] (Figs. 1b, 2). In the German patients, the burden test of rare *TXNDC16* variants was not significant, but fine-mapping linked two commoner missense variants to lower levels [8]. By contrast, a new scan of common variants detected no genome-wide significant association at the genes for peroxidasin and other peroxidases, the enzymes usually credited with bromination. Similarly, heterozygous loss of eosinophil peroxidase did not lower 6-bromotryptophan, and heterozygous loss of myeloperoxidase lowered it by at most 5%, although four alleles that lower myeloperoxidase were together associated with slightly less 6-bromotryptophan (−0.06 SD, *P* = 0.005, nearly all from two of them; Fig. 2). Overall, these data suggest that the blood level depends on both ERFAD and its partner.

![Dots hang from the control level to −0.77 SD of plasma 6-bromotryptophan for pooled rare ERFAD variants and −0.51 to −1.18 SD per allele for three ERp90 variants, against −0.06 SD for four pooled alleles that lower myeloperoxidase.](figures/ev-genetics-chart.svg)

**Fig. 2.** Protein-altering variants in ERFAD or its binding partner ERp90 are linked to lower plasma 6-bromotryptophan. Large dots show differences, in standard deviations (SD), from noncarriers, the controls set at zero. At left, levels are 0.77 SD lower in pooled carriers of rare ERFAD variants among German patients with chronic kidney disease. At center, three ERp90 missense variants are associated with levels 0.51, 1.05, and 1.18 SD lower per allele in Finnish men. At right, four alleles that lower myeloperoxidase, one of the peroxidases usually credited with bromination, are together associated with slightly less 6-bromotryptophan (−0.06 SD).

**Limitations.** Rather than adding bromine, ERFAD could at least as plausibly supply another enzyme with electrons or peroxide. ERp90 lacks a CXXC active-site motif, yet its variants have effects as large as ERFAD’s, consistent with a helper role.

- **Data:** GWAS Catalog; Open Targets Platform; gnomAD
- **Inputs:** Published association tables from the German Chronic Kidney Disease study (4,709 of 4,737 patients; Supplementary Tables 3, 7b, and 9) [5] and from METSIM (6,136 Finnish men; Supplementary Data 3 and 5, PheWeb C100020414) [6]. Genome-wide association studies (GWAS) GCST90200201 (8,214 people), GCST90264725 (4,956 people), and GCST90616200 (2,392 people). Two studies of Duroc pigs, with 268 animals [7] and 274 animals (PMC13772500). Annotations of variants, including *FOXRED2* Ile336Met (rs146608926) and Val177Ile (rs9610522), from Open Targets Platform 26.06 and gnomAD 4.1.1.
- **Method:** Results for single variants and for the burden of 28 *FOXRED2* variants were taken from the published tables. Custom programs combined the four human GWAS (up to about 21,700 people) by fixed-effect meta-analysis, using the three non-German cohorts for the Val177Ile effect (−0.32 SD, up to half of which could reflect linkage to Ile336Met). Each peroxidase gene was ranked among size-matched genes by its strongest association within 100 kb (allele frequency at least 0.1%), and two loss-of-function alleles were pooled for eosinophil peroxidase. The scan of 42 ER redox and degradation genes was preset for all four GWAS, although the Finnish cohort was omitted from its main analysis. The control loci were *ACY3*, *SLC17A1*, *SLC6A19*, and *NAT8*.
- **Outputs:** For each variant or burden test, an effect size (SD) with its standard error, *P* value, and allele count. For the scans, *P* values for each gene and for the ER gene set.

### E2. Published enzyme assays show that two ERFAD homologs, sponge OroF and bacterial DarH, are brominases, suggesting a reaction that could explain the genetic associations.

OroF, from the sponge *Axinella corrugata*, uses FAD, NADPH, and bromide to brominate pyrroles [2]. DarH, from the bacterium *Pseudoalteromonas luteoviolacea*, acts instead on a tryptophan residue in the cyclic peptide darobactin, slowly brominating the residue at carbon 5 [3]. In new pairwise alignments, ERFAD was closer to OroF (about 48–50% amino acid identity) than to DarH (32% over 499 residues; Fig. 1a). The original studies reported 43% identity for OroF [2], which corresponds to the same matches counted over all 684 residues of ERFAD, and 22% over 128 residues for DarH [3]. Neither study proposed that the human protein is a halogenase. Yet bromination of tryptophan at carbon 6 has a precedent in mammals, because an unknown enzyme brominates this position in the N-terminal tryptophan of bovine neuropeptide B [9]. Combined with the genetic link to 6-bromotryptophan, the homology makes ERFAD a candidate for brominating tryptophan at this same carbon (Fig. 1a).

**Limitations.** Homology alone does not establish bromination by ERFAD, which could simply be a reductase [10]. Hypobromous acid from peroxidases [11] could equally make 6-bromotryptophan, and release of this acid might even explain OroF’s own activity.

- **Data:** UniProt; RefSeq; Pfam
- **Inputs:** Sequences of three members of Pfam family PF13738: human ERFAD (UniProt Q8IWF2, RefSeq NP_001095841.1), OroF (Supplementary Table S4 of [2]), and DarH (UniProt A0A166ZN72). Published assays of OroF [2], DarH [3], and overexpressed ERFAD [10].
- **Method:** Each homolog was aligned pairwise with ERFAD, and the resulting amino acid identity was compared with the published value. Substrates, cofactors, and assay conditions were compiled from the original reports.
- **Outputs:** Substrate, halide, product, and cofactors of each homolog, and its sequence identity to ERFAD.

### E3. Bulk RNA-seq of a sea snail shows that transcripts for both ERFAD and ERp90 are strongly enriched in a gland that makes brominated dye precursors.

Public reads from one study were reanalyzed to compare the organs of *Dicathais orbita*, a snail that makes a brominated purple dye. The snail’s *FOXRED2* homolog encodes a protein 52% identical to human ERFAD. In six dye gland samples, *FOXRED2* RNA was about as abundant as RNA from reference genes (ratio 0.54–1.9), whereas in four other organs the ratio was at most 0.007 (the egg capsule gland, which also contains dye precursors, had an intermediate level). This difference did not simply reflect higher expression of ER genes in general, because *FOXRED2* RNA was enriched about 300-fold in the dye gland over other organs even after normalization to ten other ER genes (Fig. 1c). RNA from *TXNDC16*, the gene for ERp90, was predicted to follow the same pattern and was indeed enriched about 200-fold (116- to 275-fold across normalizations of whole raw reads, with 15,053 read pairs in the dye gland and 31 in seven other samples). By contrast, the corresponding gland of abalone, which lacks the dye, did not show this enrichment in the one sample examined. Homologs of two genes linked to 6-bromotryptophan in humans are thus expressed together at a site of bromination.

**Limitations.** Enrichment alone does not show that ERFAD adds the bromine, because another enzyme or gland bacteria could be responsible. In the cone snail venom duct, which brominates tryptophan, *FOXRED2* RNA was instead depleted threefold.

- **Data:** European Nucleotide Archive RNA-seq; Logan assemblies
- **Inputs:** *D. orbita* RNA-seq runs (PRJEB12262) and their public Logan assemblies, covering foot, mantle, other glands, and six dye gland samples, each pooled from three snails. Comparison data came from one abalone gland sample, gills of snails without the dye, and public RNA-seq of hagfish, cone snail venom duct, sea urchins, and a sea cucumber.
- **Method:** A custom program computed read depth over the *FOXRED2* and *TXNDC16* transcripts. Depth in the assemblies was normalized to ten other ER genes and compared among organs, and *FOXRED2* levels were checked separately in raw reads against five reference genes; *TXNDC16* read pairs were counted in whole raw reads. The prediction for *TXNDC16* was based on the *FOXRED2* result and specified before *TXNDC16* was measured.
- **Outputs:** For each organ, the normalized levels of *FOXRED2* and *TXNDC16* RNA and their fold enrichment.

### E4. Metabolomic data from one mouse study show that bromotryptophan persists without gut microbes, as expected of a host product, but human data are inconclusive.

Because gut microbes rather than ERFAD could be the source of bromotryptophan, serum data from germ-free and conventional mice were reanalyzed. The germ-free mice had about 7,000-fold less of the microbial metabolite indoxyl sulfate, yet the two groups had similar levels of bromotryptophan (ratio 1.06, 95% CI 0.67–1.85; Fig. 3). In humans, by contrast, a reanalyzed study of children with autism could not test a microbial source, because their treatment with vancomycin and a bowel cleanse was expected to halve microbial markers but did not (Fig. 3). In another study, of 8,583 Swedes, gut microbial species explained only 2.3% of the variance in blood 6-bromotryptophan. This share was below the median of 12.5% for 38 compounds presumed to be microbe-dependent but within their range, as four of these compounds had even lower shares. The results thus argue against a gut microbial source in the mice studied but do not exclude one in humans.

![Bars on one scale show that germ-free mice have about as much bromotryptophan as conventional mice but about 7,000-fold less microbial indoxyl sulfate, whereas in 18 treated children neither bromotryptophan (1.02) nor indoxyl sulfate (1.03, expected to halve) fell.](figures/ev-source-chart.svg)

**Fig. 3.** Bromotryptophan persisted without gut microbes in one mouse study, but human data are inconclusive. Bars show bromotryptophan (left) and the microbial metabolite indoxyl sulfate (right) relative to controls. Compared with conventional mice, which carry gut microbes, germ-free mice (top) had similar serum bromotryptophan (ratio 1.06, 95% confidence interval 0.67–1.85) but about 7,000-fold less indoxyl sulfate. In children with autism (bottom), plasma bromotryptophan and indoxyl sulfate after vancomycin and a bowel cleanse were 1.02 and 1.03 times their levels before treatment. Because indoxyl sulfate did not halve as expected (dashed bar), a microbial source of bromotryptophan could not be tested.

**Limitations.** Persistence without gut microbes does not establish synthesis by ERFAD, because the compound could have come from feed. Mice, rabbits, and chickens express the ERFAD gene, *FOXRED2*, yet have little or no blood bromotryptophan.

- **Data:** MassIVE; PubMed Central supplementary tables; Published metabolomics datasets
- **Inputs:** Serum data from 12 germ-free and 11 conventional mice and 15 conventional mice on purified feed (MassIVE MSV000090974), with five further purified-feed datasets (MTBLS3316, MTBLS135, MTBLS159, ST004132, and MSV000094992). Plasma data from 18 children who received a proton pump inhibitor from day 12 of treatment (PMC7580952, Data Set S1, which labels the compound 5-bromotryptophan). Published results for 8,583 Swedes (PMC9508139), stem cell recipients [12], leukemia patients [13], a fecal transplant trial (PMC7788262) and studies of diet and weight loss (PMC10878979, PMC9397868, PMC10709482, PMC12091781).
- **Method:** Published tables were searched by compound name. Custom programs compared each child’s levels with baseline as log ratios with paired confidence intervals, and host metabolites served as negative controls. A preset criterion for microbial depletion required two microbial markers to halve (*P* < 0.01). The variance explained by gut species and the responses to diet were compared across metabolites.
- **Outputs:** Ratio, 95% confidence interval, and *P* value for each metabolite and comparison, and the number of mice in each group with detectable bromotryptophan.

## Validation

_None._

## Follow-ups

*If the human flavoprotein ERFAD brominates tryptophan…*

### Q1. Does ERFAD commit some misfolded proteins to degradation by brominating their exposed tryptophans?

Cells must decide which proteins will never fold, and bromination could be an unrecognized way to make that decision final. In the endoplasmic reticulum of budding yeast, attaching mannose terminates failed folding attempts [14]. Human ERFAD helps clear certain misfolded proteins [15] from the same compartment and might likewise hinder refolding by adding a bulky bromine to tryptophans exposed by misfolding. Such a mark could explain ERFAD’s role in degradation and identify blood 6-bromotryptophan as a remnant of discarded proteins.

### Q2. Does ERFAD brominate some secreted peptides that, like neuropeptide B, begin with tryptophan?

Because peptide hormones pass through the endoplasmic reticulum, bromination there could be a recurring but overlooked modification in mammals. Some bacterial halogenases of free tryptophan can also modify certain peptides ending in tryptophan [16]. Bovine neuropeptide B is instead brominated on its N-terminal tryptophan [17], so one feature ERFAD might recognize is the amino group that this residue shares with free tryptophan. That preference could reveal new brominated hormones in a subset of precursors whose signal peptide is cut just before a tryptophan.

## Data sources

### D1. Scherer 2025 supplementary tables

*FOXRED2* rare-variant burden and single-variant rows, 4,709 German kidney patients

- [rs146608926](https://www.ncbi.nlm.nih.gov/snp/rs146608926)
- [rs9610522](https://www.ncbi.nlm.nih.gov/snp/rs9610522)
- [rs146532334](https://www.ncbi.nlm.nih.gov/snp/rs146532334)

### D2. Yin 2022 supplementary data

*FOXRED2* and *TXNDC16* association rows in 6,136 Finnish men

- [rs146608926](https://www.ncbi.nlm.nih.gov/snp/rs146608926)
- [rs117463339](https://www.ncbi.nlm.nih.gov/snp/rs117463339)
- [rs61744423](https://www.ncbi.nlm.nih.gov/snp/rs61744423)
- [rs141268117](https://www.ncbi.nlm.nih.gov/snp/rs141268117)

### D3. GWAS Catalog summary statistics

Full genome-wide results for blood 6-bromotryptophan in three cohorts

- [GCST90200201](https://www.ebi.ac.uk/gwas/studies/GCST90200201)
- [GCST90264725](https://www.ebi.ac.uk/gwas/studies/GCST90264725)
- [GCST90616200](https://www.ebi.ac.uk/gwas/studies/GCST90616200)

### D4. Germ-free mouse serum

Mass spectra of serum from germ-free and conventional mice

- [MSV000090974](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000090974)

### D5. Purple snail RNA runs

RNA sequencing of *Dicathais orbita* dye gland and other organs

- [PRJEB12262](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB12262)

### D6. Protein and family records

Human ERFAD, human ERp90, bacterial DarH, and the domain family shared by ERFAD and DarH

- [Q8IWF2](https://www.uniprot.org/uniprotkb/Q8IWF2)
- [Q9P2K2](https://www.uniprot.org/uniprotkb/Q9P2K2)
- [A0A166ZN72](https://www.uniprot.org/uniprotkb/A0A166ZN72)
- [NP_001095841.1](https://www.ncbi.nlm.nih.gov/protein/NP_001095841.1)
- [PF13738](https://www.ebi.ac.uk/interpro/entry/pfam/PF13738/)

## References

1. Riemer et al. 2011, PLoS ONE. “Identification of the PDI-Family Member ERp90 as an Interaction Partner of ERFAD.” ERp90, a soluble ER PDI-family glycoprotein lacking CXXC motifs, co-immunoprecipitated with the FAD-binding ERAD flavoprotein ERFAD, proposed as a redox enzyme, likely directly. [Link](https://doi.org/10.1371/journal.pone.0017037)
2. Kim et al. 2026, Journal of the American Chemical Society. “An Alkaloid Biosynthetic Gene Bundle in Animals.” A bundled *oro* gene cluster, present in all six oroidin-producing sponge species examined, was found; five Oro proteins were biochemically validated for pyrrole-imidazole alkaloid biosynthesis. [Link](https://doi.org/10.1021/jacs.5c18350)
3. Böhringer et al. 2023, Cell Chemical Biology. “Genome- and metabolome-guided discovery of marine BamA inhibitors revealed a dedicated darobactin halogenase.” Genome- and metabolome-guided discovery of marine BamA inhibitors revealed a dedicated halogenase acting on darobactin. [Link](https://doi.org/10.1016/j.chembiol.2023.06.011)
4. Tin et al. 2018, Journal of the American Society of Nephrology. “Serum 6-Bromotryptophan Levels Identified as a Risk Factor for CKD Progression.” Lower serum 6-bromotryptophan, whose isomer identity was confirmed against authentic bromotryptophan standards, predicted CKD progression across three cohorts independent of baseline GFR. [Link](https://doi.org/10.1681/asn.2017101064)
5. Scherer et al. 2025, Nature Genetics. “Coupling metabolomics and exome sequencing reveals graded effects of rare damaging heterozygous variants on gene function and human traits.” Exome-wide rare-variant burden tests in 4,737 GCKD participants identified 192 gene–metabolite associations across plasma and urine, with effects in standard-deviation units. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11735408/)
6. Yin et al. 2022, Nature Communications. “Genome-wide association studies of metabolites in Finnish men identify disease-relevant loci.” GWAS of 1391 plasma metabolites in 6136 Finnish men found 2030 signals, 303 novel, many at rare or Finnish-enriched missense variants. [Link](https://doi.org/10.1038/s41467-022-29143-5)
7. Bovo et al. 2026, Scientific Reports. “A genome-wide association study based on plasma high-throughput untargeted metabolomic profiles expands the number of genetically influenced metabolites in pigs.” A GWAS of untargeted plasma metabolites in 268 Italian Duroc pigs found 89 metabolite-associated regions, including *TXN2*/*FOXRED2*, associated with 6-bromotryptophan. [Link](https://doi.org/10.1038/s41598-026-68614-3)
8. Schlosser et al. 2023, Nature Genetics. “Genetic studies of paired metabolomes reveal enzymatic and transport processes at the interface of plasma and urine.” Genome-wide association studies of paired plasma and urine metabolomes in the GCKD cohort, with fine-mapping. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10260405/)
9. Tanaka et al. 2003, Proceedings of the National Academy of Sciences. “Characterization of a family of endogenous neuropeptide ligands for the G protein-coupled receptors GPR7 and GPR8.” Neuropeptide B purified from bovine hypothalamus carried a C-6-brominated N-terminal tryptophan and potently activated GPR7 and GPR8; no brominating enzyme was identified. [Link](https://doi.org/10.1073/pnas.0837789100)
10. Hunter et al. 2014, Biochemical Pharmacology. “The flavoprotein FOXRED2 reductively activates nitro-chloromethylbenzindolines and other hypoxia-targeting prodrugs.” [Link](https://doi.org/10.1016/j.bcp.2014.03.001)
11. Cruz et al. 2024, Redox Biology. “Identification of tyrosine brominated extracellular matrix proteins in normal and fibrotic lung tissues.” Identification of tyrosine brominated extracellular matrix proteins in normal and fibrotic lung tissues. Its discussion also attributes tryptophan bromination to peroxidasin’s hypobromous acid (Supplemental Table 3). [Link](https://doi.org/10.1016/j.redox.2024.103102)
12. Michonneau et al. 2019, Nature Communications. “Metabolomics analysis of human acute graft-versus-host disease reveals changes in host and microbiota-derived metabolites.” Reports metabolomic data from two cohorts of stem cell recipients and their related donors. [Link](https://doi.org/10.1038/s41467-019-13498-3)
13. Rashidi et al. 2022, Scientific Reports. “Loss of microbiota-derived protective metabolites after neutropenic fever.” Reports serum metabolomic data from patients with acute myeloid leukemia before and after neutropenic fever. [Link](https://doi.org/10.1038/s41598-022-10282-0)
14. Xu et al. 2013, Science. “Futile Protein Folding Cycles in the ER Are Terminated by the Unfolded Protein O-Mannosylation Pathway.” In budding yeast, O-mannosylation of unfolded proteins terminated failed folding attempts, and in vitro the modification itself irreversibly disabled a substrate’s folding. [Link](https://doi.org/10.1126/science.1234055)
15. Riemer et al. 2009, Proceedings of the National Academy of Sciences. “A luminal flavoprotein in endoplasmic reticulum-associated degradation.” ERFAD knockdown delayed degradation of the model substrate ribophorin 332, and ERFAD interacted with the degradation factors SEL1L, OS-9, and ERdj5. [Link](https://doi.org/10.1073/pnas.0900742106)
16. Sana et al. 2022, Biomolecules. “Halogenation of Peptides and Proteins Using Engineered Tryptophan Halogenase Enzymes.” Selected bacterial tryptophan halogenases, known to act on the free amino acid, chlorinated and brominated peptides in vitro, preferring a C-terminal motif that ends in tryptophan. [Link](https://doi.org/10.3390/biom12121841)
17. Fujii et al. 2002, Journal of Biological Chemistry. “Identification of a Neuropeptide Modified with Bromine as an Endogenous Ligand for GPR7.” Neuropeptide B purified from bovine hypothalamus was brominated at carbon 6 of its N-terminal tryptophan, although bromination did not influence receptor binding in vitro. [Link](https://doi.org/10.1074/jbc.m205883200)

## Related conjectures

- [136. Some bacteria may iodinate specific tryptophan and phenylalanine residues in their proteins](../../07-cellular-complexity/136-iodinated-bacterial-proteins/conjecture.md)
- [156. The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog](../../07-cellular-complexity/156-candidate-partner-of-arisong-rna/conjecture.md)
- [322. The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells](../../03-splicing/322-mitd1-and-mrna-deletions/conjecture.md)
- [281. A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin](../../08-animals-and-humans/281-sarcalumenin-frameshift/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Human ERFAD, a flavoprotein known for its role in protein degradation, may also brominate tryptophan (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/292

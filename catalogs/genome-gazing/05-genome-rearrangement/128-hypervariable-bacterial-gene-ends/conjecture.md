---
id: 128
title: "A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Genome rearrangement", "Mobile elements", "Gut", "Mobile genetic elements", "Mutation", "Retroelements", "Microbiology", "Molecular evolution", "reverse transcriptase", "targeted hypermutation", "gut microbiome", "Gut Alistipes bacteria of mice and humans", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [95, 9, 231, 110]
version: 1
released_at: "2026-12-17T16:20:12Z"
source: "https://conjectures.claude.com/genome-gazing/128"
---

# 128. A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends

## Teaser

In one mouse cohort, four surface-protein genes had hypervariable ends, yet genome searches did not find a separate template that could be copied into them.

## Significance if true

Many bacteria use an error-prone reverse transcriptase to diversify specific proteins. In all known cases, the enzyme belongs to a diversity-generating retroelement and copies a separately stored template into the target gene. If the conjecture is correct, an uncharacterized reverse transcriptase in some gut *Alistipes* would instead recopy the ends of surface-protein genes in place, and its copying errors would create new protein variants. A gene could thus serve as the template for its own diversification.

## Summary

The reverse transcriptases (RTs) that miscopy a stored template belong to diversity-generating retroelements (DGRs) [1][2][3], whose targets include pilus genes in gut *Bacteroides* [4] (Fig. 1a). Many other bacterial RTs remain uncharacterized [5][6]. Fecal metagenomes from one mouse cohort now reveal hypervariable 3′ ends in four surface-protein genes near one such RT in *Alistipes timonensis*. Like some DGR targets [7], these ends are tagged by a downstream hairpin. Together, they carried 69 variant alleles, whereas six untagged ends carried only one (Fig. 1b). In a genome-wide count, tagged ends were still about 20 times as variable as the untagged ends of other genes for predicted exported proteins. Gut metagenomes, mostly human, further show that tagged ends are more diverse in strains with this RT than in strains with a DGR in its place. Genome searches recovered the stored templates of these DGRs but did not find a stored template for the ends near the RT. The RT may instead mutate these ends by recopying them in place (Fig. 1a).

![A diversity-generating retroelement miscopies a stored template into a gene's 3′ end, whereas in Alistipes no stored template was found and dashed arrows run from the end through a reverse transcriptase back to the same end and on to protein variants, above bars showing 69 variant alleles at hairpin-tagged ends against one at untagged ends and 12 to 21 distinct ends in strains with this enzyme against 2 to 8 in strains with the retroelement.](figures/figure.svg)

**Fig. 1.** An uncharacterized reverse transcriptase (RT) in gut *Alistipes* may mutate surface-protein genes by recopying their 3′ ends. (a) Diversity-generating retroelements (DGRs) miscopy a stored template into target genes, whereas this RT may recopy ends in place with errors. Stripes mark illustrative mutations, and dashed elements are proposed or not found. (b) In fecal metagenomes from one mouse cohort, four *A. timonensis* gene ends located near the RT and tagged by a downstream hairpin carried 69 single-base variant alleles. The next 120 nt upstream (all ten genes pooled) carried none, and six untagged control ends, which lack intact hairpins, carried one. Genome-wide, tagged ends were about 20 times as variable as untagged ends of other genes for predicted exported proteins. (c) In draws of 25 gut metagenome studies, three tagged genes (one bar each) had 12, 20, and 21 distinct end sequences in *Alistipes* strains with this RT, compared with 2, 3, and 8 for the same genes in control *Alistipes* strains with a DGR in place of the RT. This contrast depends on the analysis used.

## Outcome

_None._

## Evidence

### E1. Fecal metagenomes from one mouse cohort show that hairpin-tagged *Alistipes* gene ends near an uncharacterized reverse transcriptase (RT) are far more variable than untagged ends.

Single-base variant alleles were counted at the 3′ ends of ten *Alistipes timonensis* genes. Four of these ends, all in surface-protein genes clustered near the RT, are tagged by an intact downstream hairpin. Together, they carried 69 variant alleles, whereas the six untagged ends carried only one, a 105-fold excess per site (Fig. 2a). In a separate, genome-wide count, the excess was still about 20-fold over the untagged ends of other genes for predicted exported proteins and 15-fold over the ends of fimbrial-type surface genes (Fig. 2b). Although the tagged ends resemble some targets of diversity-generating retroelements (DGRs) in having a hairpin [7], the nearby RT is not part of a DGR and is instead distantly related to the UG38 group of RTs [8]. A prophage on the same chromosome does carry a DGR, whose variants were compared with those at the tagged ends to test for a shared signature. Relative to the consensus sequence, both sets included replacements of all four bases, so this feature did not distinguish them. However, variable sites in the DGR’s target avoided one codon position, whereas those in tagged ends fell about equally at all three (*P* = 0.007). Variation is thus focused on the tagged ends but lacks the codon signature of this DGR.

![Columns over two gene drawings show 69 variant alleles in 10,030 sites at four hairpin-tagged ends against one in 15,240 sites at six untagged ends, a 105-fold excess, and paired bars show a genome-wide excess of about 20-fold over untagged ends of other exported-protein genes and 15-fold over ends of fimbrial-type surface genes.](figures/ev-cohort-chart.svg)

**Fig. 2.** Hairpin-tagged ends of *Alistipes timonensis* surface-protein genes vary more than untagged ends in fecal metagenomes from one mouse cohort. Ends (the last 170 coding nucleotides) are tagged if an intact hairpin follows. (a) Tagged ends near a reverse transcriptase (RT) gene carry 68.8 single-base variant alleles per 10,000 sites, versus 0.66 at untagged control ends. Each site is one nucleotide position in one cage. The 105-fold excess rests on one control allele. (b) In a separate, genome-wide count, the excess is about 20-fold over untagged ends of other exported-protein genes and 15-fold over ends of fimbrial-type surface genes.

**Limitations.** The variation could come from an error-prone bacterial polymerase rather than the RT. The variants need not be new mutations because the cohort lacked a baseline sample; those shared between *Alistipes* lineages include preexisting alleles and could reflect DNA exchange.

- **Data:** Mouse fecal metagenomes; *Alistipes timonensis* genomes
- **Inputs:** Sixty-four fecal metagenome runs from 15 mouse cages (PRJEB106128; 315 Gb). The cohort’s *A. timonensis* genomes supplied reference sequences for the four tagged ends (genes A–D), the six untagged ends (two with decayed hairpins) and the target of the prophage DGR.
- **Method:** A gene end was defined as the last 170 coding nucleotides. A custom program called a variant allele when a base differed from the major base of its bacterial lineage in at least three sequenced molecules from one cage, on both strands. For the comparison of replaced bases, the DGR’s alleles were likewise scored against the lineage’s sequence. One run was assigned to the cage whose sequences it matched rather than to its labeled cage. As specified in advance, the genome-wide count included patches of imported DNA.
- **Outputs:** Variant alleles per cage-site at tagged ends, untagged ends and stalks, with each allele classed as confined to one of the cohort’s three bacterial lineages or shared between them.

### E2. Gut metagenomes from 6 of 26 other rodent studies also show variants concentrated at tagged ends.

Other rodent studies that sampled *Alistipes* strains with the RT were screened for variant alleles at hairpin-tagged ends. Because targeted mutation should leave the surrounding DNA clonal, raw reads from the six studies with such alleles were then mapped to the whole cluster of surface-protein genes and its flanks. Alleles were eight times as dense at the tagged ends as in the upstream coding regions (stalks), and the flanks did not carry any once 29 calls in two stretches (the first 150 nt of a reference and a 0.6-kb patch judged multicopy), chosen after inspection, were set aside (Fig. 3a). Relative to the flanks and conserved genes combined, the excess at tagged ends was about 55-fold, or 25-fold at matched read depth. However, the bacterial clades that encode the RT were not equally variable. In a separate, wider comparison, tagged ends varied in 8 of 11 studies that sampled either of two sister clades, but in only 2 of 16 that sampled other clades (*P* = 0.003; Fig. 3b). The pattern seen in the mouse cohort thus recurs, but mainly in these two clades.

![Columns over a gene map show about 8 variant alleles per kb at hairpin-tagged ends, against about 1 in stalks, fewer in conserved genes and none in flanks after masking (about 29 calls before), and a second chart shows that tagged ends varied in 8 of 11 studies of two sister clades but in 2 of 16 studies of other clades.](figures/ev-colonies-chart.svg)

**Fig. 3.** In 6 of 26 rodent gut studies, *Alistipes* variants concentrate at tagged ends, the 3′ ends of surface-protein genes followed by a hairpin. (a) In these six studies, chosen for variable ends, tagged ends carried 8.3 variant alleles per kb, versus 1.0 in upstream coding regions (stalks). The controls (conserved genes and DNA flanking the gene cluster) carried 0.65 and 0, respectively, the latter after masking (about 29 calls before masking). The gene map is illustrative. (b) In a separate, wider comparison of clades encoding the reverse transcriptase (RT), tagged ends varied in 72.7% of studies sampling either of two sister clades and 12.5% of those sampling other clades.

**Limitations.** The data favor DNA exchange and diversifying selection over targeted mutation, partly because about half the tagged-end alleles recurred across studies. Evidence that surrounding DNA is clonal is limited or absent in three of six studies.

- **Data:** Rodent gut metagenome reads
- **Inputs:** Raw reads from six rodent gut metagenome studies (PRJNA481409, PRJNA694540, mouse cecal samples of PRJNA607328, PRJNA1285464, PRJNA593830, and PRJNA1188274), selected from the 26 that were screened.
- **Method:** A custom program mapped the reads and called an allele when it had at least four supporting fragments, a frequency of at least 5%, and a read depth of at least 10. Tagged ends were taken as the window 260–100 nucleotides upstream of the hairpin. Allele densities were compared with and without adjustment to the read depth of the flanks. To identify known variants, reads from other studies were searched for 15-mers spanning each allele, with mock alleles as controls.
- **Outputs:** Alleles per kb in each region, their distribution within and between animals, and the number of studies with variable tagged ends in each clade.

### E3. Public gut metagenomes further show that tagged ends are more diverse in strains with the RT than in strains with a DGR in its place.

Because an ordinary DGR replaces the RT in about half of the *Alistipes* gene clusters examined, the same hairpin-tagged genes could be compared between RT strains and DGR strains. In draws of 25 gut metagenome studies, three of these genes each had about 12–21 distinct end sequences in RT strains but only 2–8 in DGR strains (Fig. 1c). Although RT strains also had more diverse upstream coding regions (stalks), the contrast persisted among pairs of strains with identical stalks. In a wider set of sequences, the ends differed in 55% of such pairs with the RT but in only 13% of those with a DGR (Fig. 4a). The contrast likewise held after controlling for divergence in the flanking DNA. Among the RT strains themselves, ends changed less often where a deletion had removed one of the enzyme’s catalytic motifs (motif A). Only 1 of 34 ends had changed beside this form of the RT, compared with 78 of 378 beside the intact form (one-sided *P* = 0.021; Fig. 4b). Together, these comparisons associate the variation with the RT.

![Bars under aligned gene maps show that tagged ends differ in 55% of identical-stalk Alistipes strain pairs with the RT but in 13% of those with a DGR, and that 78 of 378 ends changed beside the intact RT against 1 of 34 beside the RT lacking motif A.](figures/ev-swap-chart.svg)

**Fig. 4.** In gut metagenomes, *Alistipes* gene ends tagged by a downstream hairpin vary more in strains with the reverse transcriptase (RT) than in control strains with a diversity-generating retroelement (DGR) in its place. (a) Among strain pairs with identical stalks (upstream coding regions), tagged ends differed in 55% of RT pairs and 13% of DGR pairs. (b) Among RT strains, 21% of tagged ends (78 of 378) had changed beside the intact RT, compared with 3% (1 of 34) beside the RT lacking catalytic motif A (one-sided permutation test). Both contrasts depend on the analysis used.

**Limitations.** The RT’s activity is untested, and the diversity could instead reflect DNA exchange and diversifying selection. The contrast between RT and DGR strains disappeared when changes in gene ends were counted on a phylogenetic tree.

- **Data:** Public gut metagenomes; *Alistipes dispar* culture genome
- **Inputs:** Distinct ends were counted in random draws of 25 studies, out of 35 to 62 per strain type. The 374 samples, of which 238 were human, came from public gut metagenomes that included 130 runs with the RT. Pairwise comparisons used a wider set of 713 sequence windows. The sister species was represented by 22 runs from 13 studies, and the culture was *A. dispar* WGS1521.
- **Method:** Custom programs counted distinct ends and assigned them to RT or DGR strains by contig linkage and k-mer typing. Strains were paired across studies, and near-clonal pairs (35 with the RT and 27 with a DGR) were identified from 28–51 kb of flanking sequence. Proportions were compared with Fisher’s exact tests. The main test of the motif A deletion permuted the 17 RT alleles, and the second test assessed its effect at the group level.
- **Outputs:** Distinct ends per gene in RT and DGR strains, and the fraction of strain pairs whose ends differ.

### E4. Genome assemblies did not reveal a stored template for the tagged ends near the RT, nor did raw reads identify the source of their variants.

Public *Alistipes* assemblies were searched for copies of the hairpin-tagged ends, because a stored template should resemble its target. The search recovered the known template in all 25 gene clusters with a DGR, but in clusters with the RT it did not detect a copy within the 40–55 kb examined (Fig. 5a). Because templates can apparently also act from remote loci [9], a second search covered the whole assembled genome of the mouse cohort’s strain. It recovered the template of a prophage DGR but, apart from one 35-nucleotide match, did not find a copy of any tagged end. The cohort’s raw reads likewise gave only one candidate template, which appeared to be a chance match. The reads were also searched for donors that could have supplied the variants by DNA exchange, but a near-exact donor was not found for any of the 41 testable alleles confined to individual *Alistipes* lineages. However, the lack of a detectable donor does not reveal how these alleles arose, because 32 of 39 alleles generated by the prophage DGR also lacked a detectable donor (Fig. 5b). Reverse transcription can mutate a gene carried by an engineered retroelement in yeast [10], and the searches leave open the possibility that the *Alistipes* RT recopies the ends themselves, a mechanism debated for antibody genes [11][12].

![Two gene maps show no template found within 40–55 kb in RT clusters but one found for the untagged DGR target end in 25 of 25 DGR clusters, and columns under a drawing of DNA exchange show no donor found for 41 of 41 tagged-end alleles and 32 of 39 prophage DGR alleles.](figures/ev-donors-chart.svg)

**Fig. 5.** Searches found no stored template or donor for hairpin-tagged 3′ gene ends near the *Alistipes* reverse transcriptase (RT), although neither is excluded. (a) Assembled gene clusters were searched for templates resembling these ends. Control clusters carry a diversity-generating retroelement (DGR), which miscopies a known template into an untagged DGR target end. (b) Mouse fecal metagenomic reads were searched for donors, near-exact matches that could have supplied variants by DNA exchange. All 41 testable tagged-end alleles confined to individual *Alistipes* lineages (100%) lacked a detectable donor, but so did 32 of 39 control alleles (82%) generated by a prophage DGR.

**Limitations.** A stored template could still lie outside the assemblies or be too diverged to detect. Other *Alistipes* sequences suggest that gene ends can be copied from a phage template or transferred after DGR diversification.

- **Data:** Mouse fecal metagenomes; Public gut metagenome assemblies
- **Inputs:** All 2,083,546,818 reads from the 64 mouse fecal runs (PRJEB106128), the genome assembled from the public reads of run ERR16079582 with a custom program, and *Alistipes* gene clusters assembled from public gut metagenomes.
- **Method:** Templates were sought in the assembled genome by alignment, and in the reads of 12 runs with paired 12-mer seeds. The sensitivity of this read search was measured with simulated templates at 10× depth. To find donors, a custom program searched all 64 runs. A donor required at least two read pairs that matched an allele exactly over 21 nucleotides but were under 80% identical to the locus. Of the 45 alleles confined to individual lineages, 41 could be tested in this way. The donor search, its thresholds, and recovery of the prophage template were specified in advance, whereas the template searches and the test on DGR-generated alleles were exploratory.
- **Outputs:** Candidate templates for each tagged end, donors for each class of allele, and recovery rates for the controls.

## Validation

_None._

## Follow-ups

*If an Alistipes reverse transcriptase mutates surface-protein genes by recopying their ends in place…*

### Q1. Does recopying let *Alistipes* surface proteins mature like antibodies, refining their binding step by step?

Cumulative, targeted mutation could tailor a gut bacterium’s surface to an individual host. Diversity-generating retroelements can vary ligand-binding residues of *Bacteroides* adhesins [4] but, like the *Bordetella* phage prototype, start from an invariant template [3]. Recopying would instead build on the latest variant, allowing the kind of stepwise evolution that raised one human antibody lineage’s effective affinity 1,000-fold [13]. Because other *Alistipes* strains have a diversity-generating retroelement at this locus, an answer might show when selection favors gradual improvement over repeated draws from one template.

### Q2. Do genes become hypermutable by gaining the downstream hairpin, and stable again by losing it?

One simple tag could make rapid evolution a trait that individual genes acquire and shed. A DNA hairpin transplanted with another targeting sequence gave a *Bordetella* phage retroelement a new target gene [7], and RNA hairpins mark the templates of two zebrafish retrotransposons [14]. A recopied gene is both target and template, so one hairpin might suffice to recruit the enzyme. An answer could show whether genes with decayed hairpins, like two in *Alistipes timonensis*, once diversified and then locked in successful variants.

## Data sources

### D1. Mouse gut metagenomes

Fecal metagenome runs of one mouse cohort carrying *Alistipes timonensis*, 64 runs, 15 cages

- [PRJEB106128](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB106128)
- [ERR16079448](https://www.ebi.ac.uk/ena/browser/view/ERR16079448)
- [ERR16079310](https://www.ebi.ac.uk/ena/browser/view/ERR16079310)
- [ERR16079824](https://www.ebi.ac.uk/ena/browser/view/ERR16079824)

### D2. Other rodent gut studies

Six public projects with rodent gut metagenomes that carry the tagged *Alistipes* gene cluster

- [PRJNA481409](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA481409)
- [PRJNA694540](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA694540)
- [PRJNA607328](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA607328)
- [PRJNA1285464](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1285464)
- [PRJNA593830](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA593830)
- [PRJNA1188274](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1188274)

### D3. Public gut *Alistipes* samples

Public human and mouse gut metagenome runs carrying the *Alistipes* gene cluster, with RT or DGR

## References

1. Paul et al. 2017, Nature Microbiology. “Retroelement-guided protein diversification abounds in vast lineages of Bacteria and Archaea.” Found diversity-generating retroelements, which drive site-specific protein hypervariability, prominent in genomically reduced candidate phyla radiation bacteria and uncultivated DPANN archaea. [Link](https://doi.org/10.1038/nmicrobiol.2017.45)
2. Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Surveying over 30,000 metagenomic DGRs, the study found all known DGRs mutate target variable repeats by error-prone, adenine-biased reverse transcription of a stored template repeat. [Link](https://doi.org/10.1038/s41467-021-23402-7)
3. Handa et al. 2018, Nucleic Acids Research. “Template-assisted synthesis of adenine-mutagenized cDNA by a retroelement protein complex.” Reconstituting the *Bordetella* phage DGR in vitro showed that the bRT-Avd complex intrinsically misincorporated at template adenines, and processive synthesis required DGR RNA downstream of TR. [Link](https://doi.org/10.1093/nar/gky620)
4. Macadangdang et al. 2025, Science. “Targeted protein evolution in the gut microbiome by diversity-generating retroelements.” Identified over 1100 *Bacteroides* DGRs, some diversifying adhesive type V pilus components, and found specific variable sequences enriched during competition in gnotobiotic mice. [Link](https://doi.org/10.1126/science.adv2111)
5. Toro & Nisa-Martínez 2014, PLoS ONE. “Comprehensive Phylogenetic Analysis of Bacterial Reverse Transcriptases.” Phylogenetic analysis of 742 annotated bacterial reverse transcriptases resolved 17 main groups, including group II introns, retrons, DGRs, Abi-like and CRISPR-associated RTs, plus 11 groups of unknown function. [Link](https://doi.org/10.1371/journal.pone.0114083)
6. Sharifi & Ye 2021, Nucleic Acids Research. “Identification and classification of reverse transcriptases in bacterial genomes and metagenomes.” Built class-specific HMMs sorting prokaryotic reverse transcriptases into 41 classes, including 28 uncharacterized groups, and cataloged putative RTs with genomic neighborhoods across bacterial genomes. [Link](https://doi.org/10.1093/nar/gkab1207)
7. Guo et al. 2011, PLoS Genetics. “Target Site Recognition by a Diversity-Generating Retroelement.” In *Bordetella* phage BPP-1, a GC-rich hairpin/cruciform just downstream of the variable repeat was required for efficient retrohoming, with similar hairpins conserved in other phage DGRs. [Link](https://doi.org/10.1371/journal.pgen.1002414)
8. Mestre et al. 2022, Nucleic Acids Research. “UG/Abi: a highly diverse family of prokaryotic reverse transcriptases associated with defense functions.” Systematically classified unknown-group and Abi reverse transcriptases into 42 diverse groups and three classes, most linked to defense or mobile elements, four shown antiphage. [Link](https://doi.org/10.1093/nar/gkac467)
9. Doré et al. 2024, Proceedings of the National Academy of Sciences. “Targeted hypermutation of putative antigen sensors in multicellular bacteria.” In *Thiohalocapsa* PB-PSB1, targets at some template-lacking loci matched a remote template, suggesting *trans* diversification, whereas diversity at other loci was attributed to earlier or *cis* activity by intact variants. [Link](https://doi.org/10.1073/pnas.2316469121)
10. Crook et al. 2016, Nature Communications. “In vivo continuous evolution of genes and pathways in yeast.” In yeast, genes placed in an inducible Ty1 retrotransposon were mutated by its error-prone reverse transcription and reintegrated in the genome. [Link](https://doi.org/10.1038/ncomms13051)
11. Steele 2017, Frontiers in Immunology. “Reverse Transcriptase Mechanism of Somatic Hypermutation: 60 Years of Clonal Selection Theory.” Argued that antibody genes mutate by error-prone reverse transcription of their own transcripts, with the copy integrated back at the same site. [Link](https://doi.org/10.3389/fimmu.2017.01611)
12. Sack et al. 2001, Molecular Immunology. “Testing the reverse transcriptase model of somatic mutation.” Reverse transcriptase inhibitors did not significantly reduce antibody gene hypermutation in mice, evidence against a model in which an error-filled cDNA copy replaces the gene. [Link](https://doi.org/10.1016/S0161-5890%2801%2900058-X)
13. Kepler et al. 2014, Frontiers in Immunology. “Reconstructing a B-Cell Clonal Lineage. II. Mutation, Selection, and Affinity Maturation.” In a reconstructed human antibody lineage, effective affinity for influenza hemagglutinin rose steadily, 1,000-fold from the unmutated ancestor to the best observed antibody. [Link](https://doi.org/10.3389/fimmu.2014.00170)
14. Hayashi et al. 2014, Nucleic Acids Research. “Mechanism by which a LINE protein recognizes its 3′ tail RNA.” The reverse transcriptase-containing proteins of two zebrafish retrotransposons strictly recognized a stem-loop in the 3′ tail of their own RNA, an important step in retrotransposition. [Link](https://doi.org/10.1093/nar/gku753)

## Related conjectures

- [95. A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader](../../05-genome-rearrangement/095-retroelement-randomized-peptides/conjecture.md)
- [9. A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates](../../05-genome-rearrangement/009-stored-templates-for-one-gene/conjecture.md)
- [231. A Y1 transposase may diversify cyanobacterial GUN4 sensor genes by triggering replacement of their 3′ ends](../../02-gene-editors/231-hypervariable-gene-ends-in-cyanobacteria/conjecture.md)
- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/128

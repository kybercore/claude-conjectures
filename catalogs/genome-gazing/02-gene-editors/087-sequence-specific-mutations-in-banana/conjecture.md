---
id: 87
title: "An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Plants", "RNA editing", "DNA/RNA binding", "Organelles and symbiosis", "Genome rearrangement", "Chromosome biology", "Land plants", "RNA editing and modification", "DNA-binding and RNA-binding proteins", "Mutation", "Mitochondria", "Repeat proteins", "Plant molecular biology", "Molecular evolution", "mitochondrial mutation", "PPR proteins", "Plants and algae", "Genes and RNA", "Evolution", "Proteins", "Genomes", "RNA reads", "DNA reads", "Protein databases"]
related: [37, 304, 142, 23]
version: 2
released_at: "2026-12-17T16:19:43Z"
source: "https://conjectures.claude.com/genome-gazing/87"
---

# 87. An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas

## Teaser

Genes in a plant's nucleus could influence the location of mutations in its mitochondrial genome.

## Significance if true

Plants edit their mitochondrial RNA with nuclear-encoded enzymes, each of which recognizes a short sequence and converts a nearby cytosine to uracil. These enzymes are thought to act only on RNA. If the conjecture is correct, one such enzyme in abaca (the fiber banana) and its close relatives would also have altered mitochondrial DNA, leaving inherited cytosine-to-thymine mutations at sites that resemble its RNA targets. A nuclear gene would thus specify where an organelle genome mutates.

## Summary

Plant RNA-editing enzymes, or editors, recognize their targets through arrays of pentatricopeptide repeats (PPRs). Designed PPR proteins can recognize single-stranded DNA in the same way [1], raising the possibility that editors have collateral effects on the genome [2]. A comparison of banana mitochondrial genomes now shows that abaca and its relatives (*Musa* section Callimusa) have accumulated hundreds more C-to-T changes than expected at sites that nearly match one 14-nucleotide motif (Fig. 1a). In abaca mitochondrial DNA that was not used to derive the motif, one test found changes at 79 of the 120 best matches, compared with 5 expected (Fig. 1b). Nuclear DNA, by contrast, did not show an excess. The motif itself resembles the four known RNA targets of the *Arabidopsis* mitochondrial editor MEF100 [3], which has an ortholog in these bananas. An RNA editor may thus have directed these inherited DNA mutations, with MEF100 as the leading candidate.

![The editor MEF100 turns C into U in Arabidopsis mitochondrial RNA, and an editor is proposed (dashed) to act at a similar motif in abaca mitochondrial DNA, where C became an inherited T, above bars showing excess changes in mitochondrial but not nuclear DNA and a ranking that puts all four MEF100 targets in the top five of 592 edited sites.](figures/figure.svg)

**Fig. 1.** An RNA-editing enzyme (editor) may have directed inherited mutations in abaca mitochondrial DNA. Dashes mark proposed steps or expected counts. (a) The *Arabidopsis* editor MEF100 converts C to U in mitochondrial RNA. Abaca and its relatives carry C-to-T mutations at hundreds of sites resembling a 14-nucleotide motif (matches), although direct editor action on DNA is unproven. Y denotes C or T, and N denotes any base. (b) In one of two tests on abaca mitochondrial DNA not used to derive the motif, 79 of the 120 best matches changed, compared with 5 expected by chance given their neighboring nucleotides. Matches in nuclear DNA, the control, had 14 changes, compared with 17 expected. (c) Among 592 edited *Arabidopsis* mitochondrial sites, the four known MEF100 targets rank first, third, fourth, and fifth in similarity to the motif (1 = closest; other sites in gray). At most 0.16% of shuffled motifs ranked the targets of any of 33 known editors as high.

## Outcome

_None._

## Evidence

### E1. Mitochondrial genome sequences show that abaca and its close relatives have accumulated hundreds of excess C-to-T changes at sites resembling one 14-nucleotide motif.

A search of aligned banana mitochondrial genomes for unusually mutable sequence contexts identified the motif TTYGYYGNGYYY[C]G (Y is C or T, and brackets mark the changed cytosine). At near matches to this motif, abaca had over 500 more C-to-T changes than expected. In a test on parts of the abaca mitochondrial genome that had not been used to derive the motif, 79 of the 120 best matches had changed, compared with 5 expected given their neighboring nucleotides (Fig. 2). The count in this test was 78 of 118 after raw reads confirmed the changed sites as mitochondrial. A second such test found fewer changes (43 and 39 in two sets of 120 matches), but still far more than the 2.2 expected (Fig. 2). By contrast, an excess at the motif was not seen in nuclear DNA (14 changes, compared with 17 expected; Fig. 2) or in the mitochondria of 56 other plant families. Within the banana family, sequencing reads from about 45 species traced the excess to Callimusa, the section of the genus *Musa* that includes abaca. The excess began in the ancestor of Callimusa and is much smaller or absent in the section that includes dessert banana (section Musa). These results point to a sequence-specific process that has left inherited mutations in Callimusa mitochondria.

![Under the 14-nucleotide motif, columns show that 79, 43 and 39 of 120 motif matches changed from C to T in abaca mitochondrial DNA, against 5 expected in the first test and 2.2 in the second, whereas nuclear DNA had 14 changes against 17 expected.](figures/ev-motif-chart.svg)

**Fig. 2.** Abaca mitochondrial DNA carries excess C-to-T changes at sites resembling a 14-nucleotide motif (matches). Solid bars count matches that changed at the circled cytosine, and dashed bars show the number expected given neighboring nucleotides. The left panel shows two tests on mitochondrial DNA not used to derive the motif. In the first, 79 of the 120 best matches had changed, compared with 5 expected. In the second, two sets of 120 matches had 43 and 39 changes, compared with 2.2 expected. The right panel shows no excess at matches in nuclear DNA, the control (14 changes, compared with 17 expected).

**Limitations.** The mutation direction is uncertain, because the differences could reflect T-to-C changes in section Musa. The C-to-T excess may extend beyond Callimusa: freely fitted motifs showed a 5-fold excess in section Musa, versus 11-fold in abaca.

- **Data:** Musaceae genome assemblies (D2); Banana mitochondrial records (D3); RefSeq plant mitochondrial genomes
- **Inputs:** The analysis used mitochondrial sequences OZ184674.1 (abaca), LR880933.1, and OZ185503.1, and 13 genome assemblies from the banana family, Musaceae (GCA_021527575.1, GCA_029747655.1, GCA_001649415.1, GCA_004837865.1, GCA_023547065.1, GCA_024322285.1, GCA_030219345.1, GCA_032878595.1, GCA_032878665.1, GCA_904067035.1, GCA_964270295.1, GCA_964270695.1, GCF_036884655.1). Sequencing reads came from about 45 species of this family (PRJNA530661). Other plants were represented by four ginger assemblies (GCA_037833815.1, GCF_018446385.1, GCA_041731415.1, GCA_040939285.1) and by seed-plant mitochondrial genomes from RefSeq.
- **Method:** The motif was found with a custom program, in an exploratory search of alignments made with minimap2 (best one-to-one blocks) and megablast (word size 16, E-value 1e−15). The first held-out test compared abaca with five outgroups from section Musa and *Ensete* (megablast, word size 20, E-value 1e−25). Alternating 50-kb blocks of abaca DNA formed two halves, and each half was scored with a position weight matrix trained on the other. The second test counted its two halves separately. Expected counts allowed for the five-nucleotide context of each site and for single nucleotides up to ten positions away on either side. Reads were used to count the changes private to each branch, and an exploratory count of the 100 closest matches covered both sides of the split between *Musa* and *Ensete*.
- **Outputs:** The analysis gave ranked lists of the best matches (120 and 1,000 sites), and observed and expected changes by dataset and clade.

### E2. Known RNA-editing sites in *Arabidopsis* and predicted targets of banana editors link the 14-nucleotide motif to an RNA editor, with MEF100 as the leading candidate.

Mutations directed by an editor should lie in sequences that resemble its RNA targets. Such targets have been mapped in *Arabidopsis*, so 592 edited sites in its mitochondria were ranked by their similarity to the motif. The four known targets of one editor, MEF100 [3], came first, third, fourth, and fifth (Fig. 1c). Ranks this high were rare by chance: no more than 0.16% of shuffled motifs placed the targets of any of 33 known editors as high. The link also held in reverse: a motif built only from *Arabidopsis* editing data predicted DNA changes in Callimusa (54 changes, compared with 12 expected), but not in the related section Musa. The comparison was extended to banana editors, whose targets were predicted from the PPR code, the residues that specify which nucleotide each repeat binds. When 130 of these editors were ranked by how well their predicted targets fit the Callimusa changes, MEF100 again came first. The sites most similar to its predicted target had 53 changes in Callimusa, compared with 21 expected, whereas in section Musa they changed about as often as expected. Together, these results suggest that the motif is the sequence that an editor recognizes.

**Limitations.** Another editor could be responsible, because MEF100 is implicated by sequence alone. An editor recognizing the motif should edit it in RNA, but the 18 best matches retaining C in abaca DNA were almost unedited.

- **Data:** Arabidopsis mitochondrial editing sites; Banana RNA-seq reads; Abaca DNA reads
- **Inputs:** The 592 edited sites came from *Arabidopsis* mitochondria (NC_037304.1), and known editors and their targets came from a published table [3]. Banana data comprised the repeat sequences of 130 editors and of 264 *Musa beccarii* editors, RNA-seq of dessert banana and abaca, and abaca DNA reads.
- **Method:** PPR proteins were found with hmmsearch (Pfam PPR_2 model, E-value 1e−10), and a custom program expressed each editor’s predicted target as a position weight matrix. For one comparison, the PPR code was trained on editors and editing sites, without mutation data, and cross-validated fivefold over 294 editor families; the ranking of 130 editors used a fixed table of code preferences. For the 264 *M. beccarii* editors, a code was instead fitted to 70 published editors, excluding MEF100 [3]. Separately, the ranking of 130 editors was based on the C-to-T excess at each editor’s highest-scoring sites (top 1 in 300 and, for the counts given, top 1 in 2,000). Shifted registers, the opposite strand and shuffled repeats served as controls. The editing level at a match was the fraction of its RNA reads that were edited.
- **Outputs:** The analysis gave the ranks of the four known MEF100 targets, observed and expected changes by editor and clade, and the editing level at each match.

### E3. Banana RNA-seq indicates that the C-to-T changes arose even where RNA was not detected, making it less likely that they were copied from edited transcripts.

An editor could have caused the changes indirectly if the transcripts that it edited were copied back into DNA (copy-back), a route suggested to explain the loss of editing sites in plant mitochondria [4]. Editing has been linked to mutation before: edited cytosines are reported to mutate to T faster than unedited ones [5], although one study did not find a significant difference in most plant families tested [6]. An earlier comparison of monocot and dicot mitochondria found that edited sites had changed to T about four times as often as unedited synonymous cytosines; this difference did not appear to reflect a more mutable motif or reverse transcription of mature mRNA, and selection was suggested as one possible cause [7]. If copy-back produced the banana mutations, it should have left two signatures. First, the changes should favor transcribed sites (Fig. 3a). However, when the 1,157 best motif matches were classified by their coverage in stranded total RNA-seq of dessert banana, those without detected RNA had 33 changes in Callimusa, close to the 38 expected if transcription made no difference (Fig. 3b). A separate analysis gave a similar result for matches without abaca RNA reads on the motif strand (107 changes, compared with 105.9 expected; Fig. 3b). Second, ordinary RNA edits should also have entered the genome, yet of 595 sites that are strongly edited in dessert banana, 16 are T in abaca DNA (2.7%, compared with 1.6–2.0% of all aligned cytosines). In a separate count, sites edited in *Arabidopsis* changed about 2.8 times as often as unedited cytosines in genes, both in Callimusa (5 of 384 sites) and on the *Ensete* side (14 of 393). Thus, no extra copy-back was detected in Callimusa, although the counts are small. Together, these results weigh against copy-back, but they do not settle whether the editor acted on DNA or through RNA.

![Beside a drawing in which copy-back passes through edited RNA, paired bars show that motif matches without detected RNA changed from C to T about as often as expected if transcription made no difference (33 against 38, and 107 against 105.9).](figures/ev-copyback-chart.svg)

**Fig. 3.** Mitochondrial C-to-T changes arose even where RNA was not detected, making copying of edited transcripts into DNA (copy-back) less likely. (a) Copy-back requires RNA, so it should favor transcribed motif matches, which are sites resembling a 14-nucleotide motif. (b) Changes in abaca and relatives (*Musa* section Callimusa) are compared with those expected if transcription made no difference (dashed bars). Among the 1,157 best matches, those without dessert banana RNA reads had 33 changes, compared with 38 expected. Among the 1,000 best matches analyzed separately, those without abaca RNA reads on the motif strand had 107 changes, compared with 105.9 expected.

**Limitations.** Copy-back of rare or former transcripts remains possible, because RNA came from only one present-day tissue per plant. Motif matches transcribed from both strands changed somewhat more often than expected (92 changes versus 76).

- **Data:** Banana stranded RNA reads; Musa banksii mitochondrial DNA
- **Inputs:** The main analysis used stranded total RNA-seq of dessert banana and, from *Musa banksii* mitochondrial DNA (OZ184663.1), the 1,157 best matches with a Callimusa homolog. The separate analysis used abaca RNA-seq and a list of the 1,000 best matches.
- **Method:** Matches were assigned to four transcription classes (no detected RNA, mRNA strand only, template strand only, and both strands) by the strand of the RNA reads covering them. Expected counts assumed an even rate of change within each bin of motif score. Separately, the 1,000 best matches were grouped by abaca RNA read depth on the motif strand (0, 1–2, 3–9, 10–49, and 50 or more reads).
- **Outputs:** The analyses gave observed and expected changes for each transcription class, and the number of changed matches at each read depth.

### E4. Sequencing reads trace eight amino acid substitutions in MEF100 to the ancestor of Callimusa, in which the excess of C-to-T changes also began.

Abaca has a complete *MEF100* gene, but the related section Musa also has the gene and shows a much smaller excess or none. Because the presence of the gene is not enough to explain the changes, differences specific to Callimusa were sought. The dosage of *MEF100* does not seem to have increased, as every species examined appeared to have a single copy, and expression was not higher in Callimusa. Nor was a loss of DNA repair proteins or editing partners evident, because three Callimusa assemblies retained 45 genes for such proteins. The MEF100 protein itself, however, did change. The eight substitutions that it gained in the ancestor of Callimusa did not alter its predicted target, as its PPR code is the same in three Callimusa species and in *M. acuminata* of section Musa. One substitution, H654R (numbered from the first methionine of the *M. beccarii* gene), lies instead in the DYW deaminase domain, where it places an arginine immediately before the zinc-binding His-Ser-Glu sequence. Arginine was not found at this position in about 65 other MEF100 orthologs. The substitutions are therefore candidate causes of the excess, which the editor might have produced by deaminating exposed single-stranded DNA.

**Limitations.** Shared timing alone does not show that the substitutions made MEF100 act on DNA. The *M. coccinea* clade has all eight substitutions yet added almost no excess mutations (4 changes versus 3 expected).

- **Data:** Musaceae sequencing reads; Plant proteomes; Callimusa genome assemblies
- **Inputs:** The analysis used sequencing reads of abaca and other Musaceae (ERP156615, ERP132279, ERP143030, SRP415028, SRP342611, SRP341526, SRP572520, SRP328066, SRP191922, SRP194238, PRJNA916350), three Callimusa genome assemblies, and 59 RNA-seq runs. Protein comparisons drew on 109 plant proteomes, 92 DYW editors and about 65 orthologs of *Arabidopsis* MEF100 (AT3G61170).
- **Method:** Abaca *MEF100*, which is missing from the genome assembly, was recovered from reads. Copy number was estimated by comparing the read depth of *MEF100* with that of other editor genes, and expression was compared among the 59 RNA-seq runs. Orthologs were aligned, and amino acid substitutions were counted on each branch. One test for direct action on DNA was based on hairpin protection, and prior work was sought in open-access papers.
- **Outputs:** The analysis gave the copy number and expression of *MEF100* in each species, and the amino acid substitutions on each branch.

## Validation

_None._

## Follow-ups

*If an RNA-editing enzyme directed heritable mitochondrial DNA mutations in abaca and related bananas…*

### Q1. Do plant RNA editors make themselves obsolete by writing their edits directly into DNA?

RNA editing has been declining in flowering plant mitochondria, and the editors themselves may be one cause. A site needs no editor once its cytosine becomes thymine, a change attributed to selection [8] or possibly to copying edited RNA into DNA. In *Silene*, any copying seems limited to one or two sites at a time [4], which would also fit occasional DNA editing. Excess mutations in untranscribed DNA resembling a former site could show that the site was erased by its editor, not by selection or copying.

### Q2. Do RNA editors routinely mutate mitochondrial DNA in mature leaves, while repair protects reproductive tissue?

Most plant mitochondrial genes evolve very slowly, yet may be continually damaged by the enzymes that edit their transcripts. A cytosine deaminase introduced into *Arabidopsis* mitochondria increased DNA variants only in mature leaves [9], suggesting that reproductive tissue is better protected. Spontaneous mutation rates in *Arabidopsis* organelles depend strongly on flanking nucleotides [10]; if editors contribute, leaf mutations should favor sequences resembling editing sites. An answer could show whether abaca is unusual in suffering such damage or only in passing it on.

## Data sources

### D1. Abaca mitochondrial genome

Mitochondrial genome assembly of abaca, *Musa textilis*

- [OZ184674.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ184674.1)

### D2. Musaceae genome assemblies

Genome assemblies of *Musa* species and relatives compared for mitochondrial changes

- [GCA_001649415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001649415.1/)
- [GCA_004837865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004837865.1/)
- [GCA_021527575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021527575.1/)
- [GCA_029747655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029747655.1/)
- [GCA_023547065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023547065.1/)
- [GCA_024322285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024322285.1/)
- [GCA_030219345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030219345.1/)
- [GCA_032878595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032878595.1/)
- [GCA_032878665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032878665.1/)
- [GCA_904067035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_904067035.1/)
- [GCA_964270295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270295.1/)
- [GCA_964270695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964270695.1/)
- [GCF_036884655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036884655.1/)

### D3. Banana mitochondrial records

Further *Musa* mitochondrial sequence records

- [LR880933.1](https://www.ncbi.nlm.nih.gov/nuccore/LR880933.1)
- [OZ185503.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ185503.1)
- [OZ184663.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ184663.1)

### D4. Banana sequencing reads

DNA and RNA reads of bananas used for gene recovery, editing, and strand classes

- [ERP156615](https://www.ncbi.nlm.nih.gov/sra/?term=ERP156615)
- [ERP132279](https://www.ncbi.nlm.nih.gov/sra/?term=ERP132279)
- [ERP143030](https://www.ncbi.nlm.nih.gov/sra/?term=ERP143030)
- [SRP415028](https://www.ncbi.nlm.nih.gov/sra/?term=SRP415028)
- [SRP342611](https://www.ncbi.nlm.nih.gov/sra/?term=SRP342611)
- [SRP341526](https://www.ncbi.nlm.nih.gov/sra/?term=SRP341526)
- [SRP572520](https://www.ncbi.nlm.nih.gov/sra/?term=SRP572520)
- [SRP328066](https://www.ncbi.nlm.nih.gov/sra/?term=SRP328066)
- [SRP191922](https://www.ncbi.nlm.nih.gov/sra/?term=SRP191922)
- [SRP194238](https://www.ncbi.nlm.nih.gov/sra/?term=SRP194238)

### D5. Musaceae species reads

Reads of about 45 Musaceae species used to date the changes

- [PRJNA530661](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA530661)

## References

1. Spåhr et al. 2018, Nature Communications. “Modular ssDNA binding and inhibition of telomerase activity by designer PPR proteins.” Consensus designer PPR proteins bound ssDNA sequence-specifically using the RNA recognition code, and telomere-targeted versions blocked human telomerase activity in vitro. [Link](https://doi.org/10.1038/s41467-018-04388-1)
2. Lesch et al. 2022, Nucleic Acids Research. “Plant mitochondrial RNA editing factors can perform targeted C-to-U editing of nuclear transcripts in human cells.” Moss PPR56 and PPR65 editing factors expressed in human cells edited native targets, PPR56 also hundreds of transcriptome off-targets, and possible genomic collateral effects were raised given PPR ssDNA binding. [Link](https://doi.org/10.1093/nar/gkac752)
3. Gutmann et al. 2021, Cells. “The Pentatricopeptide Repeat Protein MEF100 Is Required for the Editing of Four Mitochondrial Editing Sites in *Arabidopsis*.” MEF100 is required for editing at four mitochondrial sites in *Arabidopsis*. The paper also supplied the table of known editors. [Link](https://doi.org/10.3390/cells10020468)
4. Sloan et al. 2010, Genetics. “Extensive Loss of RNA Editing Sites in Rapidly Evolving *Silene* Mitochondrial Genomes: Selection vs. Retroprocessing as the Driving Force.” Editing sites were lost rapidly in fast-evolving *Silene* mitochondrial genomes, and gene conversion with reverse-transcribed mRNA was suggested as an alternative to selection to explain faster C-to-T change at editing sites. [Link](https://doi.org/10.1534/genetics.110.118000)
5. Small et al. 2023, The Plant Cell. “Plant organellar RNA maturation.” Edited cytosines are reported to change to T in DNA faster than other cytosines. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10226603/)
6. Cuenca et al. 2010, BMC Evolutionary Biology. “Are substitution rates and RNA editing correlated?” The difference in the rate of change to T in DNA between edited and other cytosines was not significant in most plant families tested. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2989974/)
7. Shields & Wolfe 1997, Molecular Biology and Evolution. “Accelerated evolution of sites undergoing mRNA editing in plant mitochondria and chloroplasts.” Between monocot and dicot mitochondria, sites edited from C to U in one species had become genomic T in the other about four times as often as unedited synonymous cytosines, which the authors did not attribute to motif mutability or to reverse transcription of mature mRNA. [Link](https://doi.org/10.1093/oxfordjournals.molbev.a025768)
8. Mower 2007, Molecular Biology and Evolution. “Modeling Sites of RNA Editing as a Fifth Nucleotide State Reveals Progressive Loss of Edited Sites from Angiosperm Mitochondria.” A model of flowering plant mitochondrial genes found that editing sites were lost significantly faster than they were gained, and inferred a key role for selection. [Link](https://doi.org/10.1093/molbev/msm226)
9. Wynn et al. 2020, Plants. “Mitochondrial DNA Repair in an Arabidopsis thaliana Uracil N-Glycosylase Mutant.” In a study of *Arabidopsis* uracil repair, mitochondrial expression of the deaminase APOBEC3G increased DNA variants only in mature leaves, implying effective DNA maintenance in reproductive tissue. [Link](https://doi.org/10.3390/plants9020261)
10. Waneka et al. 2025, G3: Genes, Genomes, Genetics. “Disruption of recombination machinery alters the mutational landscape in plant organellar genomes.” High-fidelity sequencing of *Arabidopsis* organelle DNA found unexpected strand asymmetries and large effects of flanking nucleotides on mutation rates, in wild-type plants and *msh1* mutants. [Link](https://doi.org/10.1093/g3journal/jkaf029)

## Related conjectures

- [37. *Wolbachia* TALE-like proteins may cause targeted, heritable mutations in insect rRNA genes](../../02-gene-editors/037-tale-like-repeat-proteins-of-wolbachia/conjecture.md)
- [304. RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies](../../03-splicing/304-rna-edits-in-retrocopies/conjecture.md)
- [142. A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing](../../02-gene-editors/142-candidate-mitochondrial-rna-editors/conjecture.md)
- [23. Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat](../../02-gene-editors/023-wolbachia-family-repeat-code/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/87

---
id: 8
title: "Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene *VLRB* to the telomere"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Vertebrates", "Genome rearrangement", "Chromosome biology", "Immunity and defense", "Recombination", "Immunity", "Chromosomes", "Fishes", "Immunology", "Genome biology", "loss of heterozygosity", "variable lymphocyte receptors", "mitotic recombination", "Sea, Arctic, and Eudontomyzon morii lampreys; one hagfish", "Animals", "Genes and RNA", "Single-cell data", "RNA reads", "Genomes"]
related: [80, 104, 50, 55]
version: 7
released_at: "2026-12-17T16:18:44Z"
source: "https://conjectures.claude.com/genome-gazing/8"
---

# 8. Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene *VLRB* to the telomere

## Teaser

In three sea lampreys, about 40–60% of antibody-producing cells expressed only one parent’s copy of this region, yet its RNA output was not reduced.

## Significance if true

Somatic cells normally keep both parents’ copies of each chromosome. Although recombination can replace the end of one copy with that of the other, in animals this loss of heterozygosity is known mostly from rare cell clones. If the conjecture is correct, many healthy antibody-producing cells in lampreys would undergo such a replacement, beginning at the antibody gene itself. Losing one parent’s alleles of nearly two hundred genes would thus be routine in a vertebrate immune system.

## Summary

Homologous chromosomes can recombine in somatic cells [1], including at mammalian antibody genes [2][3][4]. The lamprey antibody gene, *VLRB*, is assembled anew in each antibody-producing (VLRB) cell [5][6] and lies roughly 10 Mb from the tip of chromosome 21. Single-cell RNA-seq of three sea lampreys now shows that about 40–60% of VLRB cells express only one parent’s copy of the chromosome end beyond this gene, compared with about 1–3% of other cells. Yet the region’s RNA output is not reduced, as if the expressed copy were present twice. Full-length single-cell RNA-seq of another lamprey, *Eudontomyzon morii*, connects this monoallelic expression to the assembled *VLRB* gene, whose transcripts often start with one parent’s sequence and switch to the other’s. Cells with this switch usually express only the second parent’s chromosome end. Many lamprey VLRB cells may therefore replace one parent’s chromosome end with the other’s, becoming homozygous from *VLRB* onward (Fig. 1a).

![Chromosome pairs show one parent’s end possibly replaced from VLRB to the telomere in lamprey antibody-producing cells, and bars show that one-parent expression of this end is common in these cells, rare in others, and linked to a switch of parent within the VLRB RNA.](figures/figure.svg)

**Fig. 1.** Many lamprey antibody-producing (VLRB) cells may become homozygous from the antibody gene *VLRB* to the telomere (about 10 Mb, nearly 200 genes). (a) Other cells express both parents’ copies of this chromosome 21 end (parent 1, blue; parent 2, gold), whereas many VLRB cells express only one, without reduced output. These observations (solid) suggest that either parent’s end may replace the other’s (dashed). Chromosomes are not to scale. (b) In single-cell RNA-seq of three sea lampreys, an estimated 63%, 58%, and 48% of VLRB cells express only one parent’s end, compared with about 1–3% of other blood cells (control). (c) In the lamprey *Eudontomyzon morii*, *VLRB* transcripts often switch from one parent’s sequence to the other’s. Bars show the percentage of VLRB cells expressing only the end inferred to come from parent 2, the source of the transcript’s 3′ sequence. This pattern occurs in 92 of 143 cells with the switch (64%), compared with 35 of 279 without it (13%, control), suggesting that replacement begins inside *VLRB*.

## Outcome

_None._

## Evidence

### E1. Single-cell RNA-seq of sea and Arctic lampreys shows that many antibody-producing (VLRB) cells express only one parent’s copy of the end of chromosome 21.

In blood from three sea lampreys, heterozygous markers showed that an estimated 48–63% of VLRB cells expressed only one copy of this region, the roughly 10 Mb beyond *VLRB* (Figs. 1b, 2). Such monoallelic expression was rare both in other cells (about 1–3%) and on 27 control chromosomes (at most 8% of VLRB cells in one animal). A count under the rule used for chromosome 21 gave at most 8% on 39 chromosomes in this animal and on 9 and 13 chromosomes in the other two, apart from one gene that was often monoallelic in all cell types of one animal. Either parent’s copy could be expressed, but within a cell, even markers 8 Mb apart came from the same parent. Monoallelic cells were also common in Arctic lampreys (36–55% of VLRB cells in seven samples and 24% in the eighth sample; Fig. 2). In another count, the six animals sampled in blood gave 34–54% and the two sampled in kidney 21–32%. The unexpressed copy could have been silenced, deleted, or, as in some human blood cells [7][8], replaced by the other. Silencing or deletion should lower the region’s RNA output unless the other copy compensates, yet output in sea lampreys was not reduced. Silencing alone should also leave a cell with one *VLRB* allele from each parent, usually one assembled and one unassembled [5]. Instead, the spacer of the unassembled allele and the 3′ end of the assembled allele carried the same parent’s markers in 226 of 286 monoallelic sea lamprey cells (79%), compared with 47 of 257 biallelic cells (18%) and 29 of 45 intermediate cells. One animal supplied three-quarters of these cells, and the parental pairing of spacer and 3′ markers was inferred from biallelic cells, because no molecule spans both and six genome assemblies do not fix it. Replacement could explain both the unreduced output and the same-parent markers, so these RNA results favor it over deletion or uncompensated silencing.

![A drawing sorts cells by the parental origin of their RNA, and bars show that only one parent’s copy of the chromosome 21 end is expressed in 63%, 58% and 48% of VLRB cells in three sea lampreys, against about 1–3% of other blood cells and at most 8% on 27 control chromosomes, and in 36–55% of VLRB cells in seven Arctic lamprey samples and 24% in the eighth.](figures/ev-arm-chart.svg)

**Fig. 2.** Many antibody-producing (VLRB) lamprey cells express only one parent’s copy of chromosome 21 beyond *VLRB*. At left, heterozygous markers in single-cell RNA-seq distinguish the two copies. At right, an estimated 63%, 58%, and 48% of VLRB cells express only one copy in three sea lampreys (218–621 cells each), as do 36–55% in seven Arctic lamprey samples and 24% in the eighth sample. Control bars show upper values for this region in other (non-VLRB) blood cells (about 3%) and for 27 control chromosomes in VLRB cells of one sea lamprey (8%).

**Limitations.** RNA alone does not establish replacement, because one copy could be silenced or deleted while the other compensates. T-like cells did not show the similar monoallelic region expected beside their receptor gene *VLRA*.

- **Data:** Sea lamprey single-cell RNA (D1); Lamprey genome assemblies (D4)
- **Inputs:** Single-cell RNA-seq of blood from three sea lampreys (SRR38321596, SRR38321595, SRR31416759) provided 196, 233, and 555 classified VLRB cells (5, 23, and 48 more were intermediate), and the percentages rest on 218, 258, and 621 cells. The reference genome was GCF_048934315.1 (chromosome 21, NC_133687.1). A second analysis, mostly of the same runs, used three sea lamprey samples and eight Arctic lamprey samples (SRR37077291 to SRR37077294, PRJNA1417817).
- **Method:** Heterozygous markers were identified in non-VLRB cells with a custom program (depth at least 15, allele fraction 0.25–0.75), and markers that appeared monoallelic within these cells were removed. A count without this filter gave the same baseline. Markers beyond position 5.95 Mb of chromosome 21 were phased and then scored in held-out cells. The percentage of monoallelic cells in each sea lamprey was estimated with a three-state mixture model, using cells with at least five marker-bearing RNA molecules. An individual cell was called monoallelic if it had at least six such molecules, 88% or more of them from one parent. Control chromosomes required eight such molecules per call and 30 classified cells. Arctic lamprey percentages came from the second analysis, which used two different callers and Gibbs sampling, and clonality in *E. morii* was assessed in a single analysis of long reads. The *VLRA* prediction was specified in advance.
- **Outputs:** Percentage of monoallelic cells in each animal, boundary of the monoallelic region (between positions 5.2 and 5.8 Mb), and parental origin of the assembled and unassembled *VLRB* alleles in each cell.

### E2. Full-length single-cell RNA-seq of the lamprey *Eudontomyzon morii* links the monoallelic chromosome end to *VLRB* transcripts that switch from one parent’s sequence to the other’s.

In 546 of 1,403 VLRB cells from six heterozygous animals, transcripts of the assembled *VLRB* gene began with one parent’s exon 1 and ended with the other’s 3′ sequence. This switch is unlikely to reflect chimeras from library preparation, because a cell’s transcripts usually had the same combination of parental sequences, and controls for chimeras between animals gave false switches in only 5 of 2,201 cells. The data also argue against trans-splicing from the unassembled allele, as exon 1 did not match that allele in 82 of 85 cases, and two reads from one animal showed the switch in unspliced precursors. The two parental sequences thus appear to be joined in the DNA. If the chromosome is replaced from this join onward, everything beyond the gene should come from the same parent as the 3′ sequence. Indeed, among cells with at least five informative molecules, 92 of 143 with the switch (64%) expressed only that parent’s chromosome end, compared with 35 of 279 without it (13%; Fig. 1c); 23 and 16 of these cells, respectively, were intermediate. Three animals supplied 86 of the 92 cells, mostly through one gene 3 Mb from *VLRB*. A count with all 32 short-read runs of these libraries gave 134 of 223 (60%; 45–88% in five animals and 0 of 3 in the sixth animal), compared with 47 of 382 (12%; Fig. 3). In this count, 86% of 1,453 molecules more than 6 Mb from *VLRB* came from that parent in cells with the switch, compared with 55% of 2,532 in cells without it. Alleles beyond the gene were phased to the 3′ allele in these same cells, so their parental origin is inferred. Moreover, the chromosome end yielded about as much RNA in monoallelic as in biallelic cells (ratio 0.97, excluding highly expressed genes), whereas deletion or uncompensated silencing would halve its output. These results favor replacement over either alternative and suggest that it begins inside *VLRB*.

![Under a drawing of a VLRB transcript that switches from parent 1 to parent 2 and of RNA from the chromosome end beyond the gene, bars show that 60% of lamprey VLRB cells with the switch express only parent 2’s end, against 12% of cells without it.](figures/ev-switch-chart.svg)

**Fig. 3.** In six *Eudontomyzon morii* lampreys, a switch between parental sequences within transcripts of the antibody gene *VLRB* is linked to monoallelic expression of the chromosome end beyond *VLRB*. The drawing shows the switch from parent 1’s exon 1 to parent 2’s 3′ sequence. Bars (bottom) show the percentage of antibody-producing (VLRB) cells expressing only parent 2’s chromosome end in short-read single-cell RNA-seq, with parental origin inferred. This pattern occurred in 134 of 223 cells with the switch (60%), compared with 47 of 382 cells without it (12%).

**Limitations.** The switch could reflect local gene conversion without chromosome-end replacement, because *VLRB* assembly copies donor sequences [6]. Copying to the chromosome end should make nearly all cells with the switch monoallelic beyond *VLRB*, but 25 of 143 were biallelic.

- **Data:** E. morii full-length RNA (D2); Lamprey genome assemblies (D4)
- **Inputs:** Full-length (SRR28826944 to SRR28826947) and matched short-read (SRR28826966, SRR28826974) single-cell RNA-seq of *E. morii* covered six animals (seven samples) heterozygous at both ends of *VLRB*, as well as homozygous control animals. The reference genome (GCF_015708825.1) came from a lamprey of another genus, *Lethenteron reissneri*. Data from three sea lampreys and one Arctic lamprey (SRR37077292) were also used. The further counts on the route of replacement added Arctic lamprey runs (SRR37077291, SRR37077293) and single-cell RNA-seq of *L. reissneri* (PRJNA1194219).
- **Method:** Full-length reads from two pooled libraries (supraneural body, five samples; blood, two) were matched to single cells with a custom program. The inherited pairing of exon 1 and 3′ alleles was inferred. The 3′ spacer of the unassembled allele matched the assembled 3′ end in 87 of 91 switched cells from all six animals, as this pairing but not the reverse predicts. The reference assembly and GCA_056783725.1 (filed as *E. morii*) carry this pairing, and 14 chromosomes of seven other animals agree with it. Pooled cells were assigned to animals with a mixture model (groups of at least 40 cells), and doublets were flagged. In the check for chimeras within a cell, its transcripts were counted as agreeing if at least 90% had the same combination of exon 1 and 3′ alleles. RNA output beyond *VLRB* was compared between monoallelic and biallelic cells in a planned set of six *E. morii* and in three sea lampreys. This analysis excluded ribosomal genes, other highly expressed genes and the genes used to classify the cells. The small comparison used 25 monoallelic and 39 biallelic cells and covered the distal part of the chromosome end, more than 6 Mb from *VLRB*.
- **Outputs:** Percentage of VLRB cells with the switch in each sample, parent expressed beyond *VLRB* in each cell, and ratio of RNA output in monoallelic cells to that in biallelic cells.

### E3. In full-length mRNA from one Atlantic hagfish, about a quarter of the sequences from assembled *VLRB* genes show a similar switch between parents.

The switch seen in lampreys was also sought in hagfishes, which are the only other living jawless vertebrates and likewise assemble *VLRB* [9]. In one Atlantic hagfish (*Myxine glutinosa*), 240 of 957 mRNA sequences of the assembled gene had a 5′ leader from one parent and a 3′ end from the other (Fig. 4). This switch was similarly frequent in every organ sampled (22–28% of sequences) and ran about equally often in both directions. If it were caused by chimeras formed during library preparation (library chimeras), switches should also occur within the 3′ end, but only 8 of 1,265 sequences changed parent there (Fig. 4). This control does not span the gene’s assembled repeats, but markers 1.1 kb apart in the 3′ end (7 of 1,089) and in 33 other genes (30 of 4,718) disagreed as rarely in three libraries of this animal. The switch also appeared in 3 of 18 sequences from a second animal, and one of two DNA reads of assembled hagfish *VLRB* genes (two species) showed it. Together, these results suggest that the switch inside *VLRB* is not confined to lampreys.

![Bars beside mRNA drawings show a switch of parent between the VLRB 5′ leader and 3′ end in 25% of sequences from one Atlantic hagfish and 17% from a second, against 0.6% within the 3′ end, the control for library chimeras.](figures/ev-hagfish-chart.svg)

**Fig. 4.** In one Atlantic hagfish, about a quarter of mRNA sequences from the assembled antibody gene *VLRB* switch from one parent’s allele to the other’s. Bars give the percentage switching, in either direction, at the positions diagrammed on the left. The upper bars show switches between the 5′ leader and the 3′ end in the first hagfish (240 of 957 sequences) and in a second hagfish (3 of 18). The lower bar shows the chimera control, which counts switches within the 3′ end. Chimeras formed during library preparation should also switch there, but only 8 of 1,265 sequences do.

**Limitations.** A switch within *VLRB* does not show that hagfishes replace a chromosome end. The switch was expected to be rare in unassembled *VLRB* mRNA but appeared in 5 of 38 sequences, possibly reflecting overrepresented library chimeras.

- **Data:** Hagfish full-length mRNA (D3)
- **Inputs:** Full-length mRNA from two *M. glutinosa* (distinguished by genotype) provided 957 clustered sequences of assembled *VLRB* from the first animal (ERR13757949, ERR13757951, ERR13757952, ERR13757953) and 18 from the second (ERR13757950). The DNA read with the apparent switch came from long-read run ERR12303935.
- **Method:** The 5′ leader and the 3′ end of each *VLRB* mRNA were assigned to a parental allele with a custom program that did not use a reference genome. Chimera formation during library preparation was measured from changes of parent at a marker within the 3′ end. Switches were tallied by organ and direction in a second analysis of the first animal. The analysis of assembled genes was exploratory, whereas the threshold for switches in unassembled mRNA was specified in advance.
- **Outputs:** Percentage of sequences from assembled genes that had the switch in each animal, compared with the control, and switches by organ and by direction in the first hagfish.

## Validation

_None._

## Follow-ups

*If many lamprey antibody-producing cells become homozygous from the antibody gene VLRB to the telomere…*

### Q1. Do lampreys assemble their antibody gene by break-induced replication, an error-prone form of DNA repair?

A risky way of repairing chromosomes may have become a routine way of making antibodies. Break-induced replication, studied mainly in yeast, lets a broken DNA end switch templates [10] and copy hundreds of kilobases, reaching the telomere [11]. Lampreys build *VLRB* by copying from several donor segments [6], so one more switch, to the other parent’s chromosome, could finish the gene and replace the roughly ten megabases beyond it. An answer might identify the copying machinery and show how healthy cells limit its errors.

### Q2. Do inherited variants between *VLRB* and the telomere help decide which antibody-producing clones expand?

Lymphocytes are selected for what they bind, but in lampreys the alleles these cells keep may also matter. Replacing this chromosome end would create rival cells with only maternal or only paternal versions of nearly two hundred genes. In expanded human blood clones, such replacements tended to duplicate proliferation-promoting alleles [12], and in mosaic mice, cells expressing one X-linked variant failed to form lymphocytes when facing normal competitors [13]. An answer could show whether recessive variants, masked in other tissues, shape antibody responses.

## Data sources

### D1. Sea lamprey single-cell RNA

Single-cell RNA from blood of three sea lampreys

- [SRR38321596](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38321596)
- [SRR38321595](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38321595)
- [SRR31416759](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31416759)

### D2. E. morii full-length RNA

Full-length and matched short-read single-cell RNA from *Eudontomyzon morii* lampreys

- [SRR28826944](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826944)
- [SRR28826945](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826945)
- [SRR28826946](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826946)
- [SRR28826947](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826947)
- [SRR28826966](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826966)
- [SRR28826974](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28826974)

### D3. Hagfish full-length mRNA

Full-length *VLRB* mRNA from two Atlantic hagfish, *Myxine glutinosa*

- [ERR13757949](https://www.ebi.ac.uk/ena/browser/view/ERR13757949)
- [ERR13757950](https://www.ebi.ac.uk/ena/browser/view/ERR13757950)
- [ERR13757951](https://www.ebi.ac.uk/ena/browser/view/ERR13757951)
- [ERR13757952](https://www.ebi.ac.uk/ena/browser/view/ERR13757952)
- [ERR13757953](https://www.ebi.ac.uk/ena/browser/view/ERR13757953)

### D4. Lamprey genome assemblies

Assemblies used to map lamprey reads; chromosome 21 as NC_133687.1

- [GCF_048934315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048934315.1/)
- [NC_133687.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_133687.1)
- [GCF_015708825](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015708825/)

## References

1. Al Zouabi et al. 2022, bioRxiv. “Molecular Underpinnings and Environmental Drivers of Spontaneous Loss of Heterozygosity in *Drosophila* Intestinal Stem Cells.” Whole-genome sequencing of spontaneous LOH events in *Drosophila* intestinal stem cells showed they arose primarily via mitotic recombination, likely double Holliday junction crossovers. [Link](https://doi.org/10.1101/2022.07.21.500951)
2. Kingzette et al. 1998, Proceedings of the National Academy of Sciences. “Trans-chromosomal recombination within the Ig heavy chain switch region in B lymphocytes.” Rabbit IgA hybridomas showed VH and Calpha from different IgH alleles joined within the Smu/Salpha switch region, indicating trans-chromosomal recombination at up to 7%. [Link](https://doi.org/10.1073/pnas.95.20.11840)
3. Reynaud et al. 2005, The Journal of Immunology. “Interallelic Class Switch Recombination Contributes Significantly to Class Switching in Mouse B Cells.” Using mice where only interallelic recombination could restore an excluded allele, trans-association of VH and CH genes accounted for up to 7% of IgA and 13% of IgG3 switches. [Link](https://doi.org/10.4049/jimmunol.174.10.6176)
4. Le Noir et al. 2017, Oncotarget. “The IgH locus 3′ cis-regulatory super-enhancer co-opts AID for allelic transvection.” In mouse B cells, the *IgH* 3′RR super-enhancer drove interallelic pairing and recruited AID in trans, rescuing CSR and SHM on 3′RR-deleted alleles, a precursor of frequent trans-CSR. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5355067/)
5. McCurley et al. 2012, Current Genomics. “Immune Related Genes Underpin the Evolution of Adaptive Immunity in Jawless Vertebrates.” This review of jawless-vertebrate immune genes reported that both VLR alleles are transcribed but only one assembles productively, with no cells showing two productive alleles. [Link](https://doi.org/10.2174/138920212799860670)
6. Nagawa et al. 2007, Nature Immunology. “Antigen-receptor genes of the agnathan lamprey are assembled by a process involving copy choice.” Examined VLR gene assembly in the lamprey *Lethenteron japonicum*, finding that short homologies primed copy-choice copying of donor LRR sequences into the recipient gene, yielding hybrid LRRs. [Link](https://doi.org/10.1038/ni1419)
7. Laurie et al. 2012, Nature Genetics. “Detectable clonal mosaicism from birth to old age and its relationship to cancer.” Across over 50,000 subjects, large clonal blood anomalies including uniparental disomy were rare (<0.5% before 50, 2–3% in elderly) and conferred about tenfold higher hematological cancer risk. [Link](https://doi.org/10.1038/ng.2271)
8. Boutin et al. 2021, Nature Communications. “CRISPR-Cas9 globin editing can induce megabase-scale copy-neutral losses of heterozygosity in hematopoietic cells.” In human cord-blood hematopoietic stem/progenitor cells, dual-guide Cas9 globin editing produced megabase LOH in 7/648 clones (1.1%), copy-neutral from cut-site to telomere in the two mapped. [Link](https://doi.org/10.1038/s41467-021-25190-6)
9. Kishishita et al. 2010, EMBO Reports. “Regulation of antigen‐receptor gene assembly in hagfish.” Single-cell PCR in the hagfish *Eptatretus burgeri* found mostly one assembled and one germline VLR allele per cell, with both alleles assembled in about 7% of VLRA and 4% of VLRB cells. [Link](https://doi.org/10.1038/embor.2009.274)
10. Smith et al. 2007, Nature. “Template switching during break-induced replication.” Break-induced replication could proceed through several rounds of strand invasion, DNA synthesis and dissociation, and reinvasion within dispersed repeats could rearrange chromosomes. [Link](https://doi.org/10.1038/nature05723)
11. Saini et al. 2013, Nature. “Migrating bubble during break-induced replication drives conservative DNA synthesis.” In budding yeast, break-induced replication, which can copy hundreds of kilobases to the telomere, proceeded by a mutation-prone, bubble-like fork that depended on the helicase Pif1. [Link](https://doi.org/10.1038/nature12584)
12. Loh et al. 2020, Nature. “Monogenic and polygenic inheritance become instruments for clonal selection.” In expanded human blood clones, copy-neutral loss of heterozygosity tended to replace chromosome segments with homologous segments carrying alleles that promote blood cell expansion. [Link](https://doi.org/10.1038/s41586-020-2430-6)
13. Buenaventura et al. 2024, Nature Genetics. “Competition shapes the landscape of X-chromosome-linked genetic diversity.” In mice mosaic through X inactivation, clones expressing a *Stag2* variant contributed normally to most tissues but failed to form lymphocytes, an absence that required competition from wild-type clones. [Link](https://doi.org/10.1038/s41588-024-01840-5)

## Related conjectures

- [80. A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments](../../05-genome-rearrangement/080-antibody-like-genes-in-lampreys/conjecture.md)
- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)
- [50. Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition](../../05-genome-rearrangement/050-cut-and-paste-receptor-genes/conjecture.md)
- [55. Gar cells may switch expression between two CD2-family genes by somatic DNA inversion](../../05-genome-rearrangement/055-an-invertible-exon-in-gars/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Lamprey antibody-producing cells may routinely lose heterozygosity from the antibody gene *VLRB* to the telomere (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/8

---
id: 54
title: "Naidid worms may precisely excise DNA between direct repeats in nerve cells"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Signaling and physiology", "Marine", "Freshwater", "DNA elimination", "Recombination", "Neuroscience", "Genome biology", "Invertebrate neurobiology", "somatic DNA excision", "direct repeats", "annelids", "naidid annelids: gutless marine worms, Tubifex, Pristina", "Animals", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Single-cell data", "Genomes"]
related: [60, 73, 164, 123]
version: 3
released_at: "2026-12-17T16:19:22Z"
source: "https://conjectures.claude.com/genome-gazing/54"
---

# 54. Naidid worms may precisely excise DNA between direct repeats in nerve cells

## Teaser

Recurrent deletions affect only a minority of genome copies in whole worms, yet in the naidid *Pristina* they predominate in the RNA of nerve cells.

## Significance if true

The cells of an animal usually differ in gene expression rather than in gene sequence. Lymphocytes, which assemble genes by programmed DNA rearrangement, are an exception, and the same has long been proposed for neurons. If the conjecture is correct, naidid worms, a group of small annelids, would provide a further exception: some of their somatic cells, perhaps nerve cells, would alter many genes by excising short DNA segments. Gene rearrangement could thus set cell types apart even outside the immune system.

## Summary

Somatic cells are known to lose DNA in some copepods [1] and in *Drosophila* salivary glands [2]. In the mouse nervous system, evidence for recurrent rearrangements is mixed [3][4], but rare deletions do occur between short direct repeats [5]. DNA reads from whole or pooled worms now show that such deletions recur at specific sites in three naidid lineages, with 1,484 sites in one species alone. The deletions can lie on both haplotypes, as expected if they arise anew in each worm. They affect only a minority of genome copies, yet at many loci in *Olavius algarvensis* they appear in most transcripts. In single-cell RNA-seq of another naidid, *Pristina*, transcripts from 14 of 16 loci carry the deletion more often in nerve cells (neurons and ciliated sensory cells) than in other cells. Some somatic cells, perhaps nerve cells, may thus create the deletions by precisely excising the DNA between the repeats (Fig. 1a).

![Most cells of a naidid worm keep a DNA segment between two direct repeats while some, perhaps nerve cells, may excise it and leave one repeat, above bars that show deletions in a minority of genome copies in three naidid lineages but none found in a control annelid, and deletions in most nerve-cell and muscle transcripts of the affected Pristina loci but few or none elsewhere.](figures/figure.svg)

**Fig. 1.** Naidid worms may precisely excise DNA between direct repeats in some somatic cells, perhaps nerve cells (neurons and ciliated sensory cells). (a) Each deletion removes one repeat and the intervening segment. Solid outlines mark observations, and dashed outlines mark proposals. Only RNA was traced to cell types: it is intact in most cell types, with deletions mainly in nerve cells. (b) In DNA from whole or pooled worms, deletions affect 4–27% of genome copies across gutless worm species (for *O. geniculatus* and *Inanidrilus*, at loci found in other worms), 7–9% across three *Tubifex* library types, and a median of 8.5% at 39 *Pristina* loci. None were found in the non-naidid control, the annelid *Enchytraeus*. (c) In *Pristina* single-cell RNA-seq pooled over 29 loci, deletions appear in 95 of 126 nerve-cell transcripts and 8 of 12 muscle transcripts, but in few or no transcripts from the remaining cell types (other cells, the control).

## Outcome

_None._

## Evidence

### E1. DNA reads from three naidid lineages reveal recurrent deletions between direct repeats in a minority of genome copies.

At certain loci in *Tubifex*, *Pristina*, and gutless marine worms (*Olavius* and *Inanidrilus*), some DNA reads lacked one of two direct repeats and the segment between them (Fig. 2). In *O. geniculatus*, 1,484 such deletions recurred in different worms. Deletions affected 4–27% of genome copies in gutless worms (depending on the species), 7–9% in *Tubifex*, and a median of 8.5% at the 39 loci found in *Pristina* (Figs. 1b, 2). Among gutless worms, the frequency was 4–8% in *O. algarvensis*. At loci found in other worms, it was 11–20% in *O. geniculatus* and 19–27% in two *Inanidrilus* species other than *I. leukodermatus*, compared with 30–35% in the worm in which a locus was found. Template switching remains a possible artifact in amplified libraries, but deletions appeared even in PCR-free *Tubifex* reads and were not found in the non-naidid annelid *Enchytraeus*. Two other explanations, contamination and inheritance, were tested by examining flanking alleles in 149 individually sequenced *O. algarvensis* worms. Contaminating DNA from another worm would lack the alleles of the sequenced individual, yet reads with a deletion carried these alleles as often as intact reads did (ratio 0.98, interval 0.71–1.29). An inherited deletion would be confined to one haplotype, but both haplotypes were affected at 18 of 21 loci. These results point to deletions that arise within each worm. In *Tubifex* nanopore reads, 186 of 214 molecules with a deletion also lacked a neighboring segment at 22 flanks chosen for such gaps, compared with 3 of 337 intact molecules.

![Under a drawing of DNA that lacks one of two repeats and the segment between them, divided bars show such deletions in 4–27% of genome copies in gutless worms (for O. geniculatus and Inanidrilus, at loci found in other worms), 7–9% in Tubifex and a median of 8.5% in Pristina, with none found in the non-naidid control Enchytraeus.](figures/ev-dna-chart.svg)

**Fig. 2.** Deletions between direct repeats recur in a minority of genome copies in three naidid lineages. The diagram shows that each deletion removes one repeat and the intervening segment. In *Olavius geniculatus*, 1,484 deletions were recurrent (present in at least two worms). Bars show percentages of copies with and without deletions, estimated from DNA reads of whole or pooled worms, and middle sections span ranges. Deletions affect 4–27% of copies across gutless worm species (for *O. geniculatus* and *Inanidrilus*, at loci found in other worms), 7–9% across three *Tubifex* library types and a median of 8.5% at 39 *Pristina* loci. None were found in the non-naidid control, the annelid *Enchytraeus*.

**Limitations.** The deletions need not be somatic, because germ cells in the sequenced worms could carry them. Many deletions in gutless worms and some in *Pristina* appear inherited and could mimic excision when worms are pooled.

- **Data:** Gutless worm DNA reads (D1); Tubifex reads, assemblies (D3); Pristina DNA and atlas (D4)
- **Inputs:** The *Tubifex tubifex* data were DNBSEQ, Hi-C, and PCR-free nanopore reads from one possibly pooled sample of this polyploid species complex (PRJNA1440630). The *Pristina leidyi* data were PacBio HiFi reads of worms pooled from a clonal culture (SRR41965454) [6]. *O. geniculatus* reads came from four near-identical worms (SRR6232297, SRR6232293, SRR6232303, SRR5420582). For *O. algarvensis*, the analysis used Logan contigs (SRR6213993), PacBio reads (ERR10960484), DNA reads of 244 individuals, and short reads of 314 individuals (PRJEB42310, PRJEB55913). Other gutless worms included *O. ilvae* (SRR6189569), *Olavius* sp. 4 (SRR6232454), and two species of *Inanidrilus* (SRR5215324, SRR6179347, and, for deletion frequencies, SRR5215421, SRR5215325, SRR5215322, SRR5215423, and SRR5215422), and the control was *Enchytraeus crypticus*.
- **Method:** Worm contigs were searched for exact direct repeats, 12–25 nt long and 45–520 nt apart. The *Pristina* contigs (SRR41965454) and the *Tubifex* contigs used to count neighboring segments (SRR37716318) were assembled from the public reads with a custom program. A custom program then counted k-mers that span each deletion junction or the edges of the intact segment. In *O. geniculatus*, a deletion was called recurrent if two or more worms had it, at loci where the intact form’s depth was 0.4–2 times the median and the deletion’s share was under one-half; 30 of the 1,484 recurrent deletions, all among the 173 found as pairs of assembled forms, have repeats of 10–11 nt. Deletion frequencies were pooled over loci, except in *Pristina* (median of 39 loci). In *Tubifex*, nanopore reads were compared with contigs by unique 11-mers at 80 loci, and loss of a neighboring segment was counted at the 22 flanks where two or more reads showed such a gap. Mismatched repeats (12–13 matching bases, 30–200 nt apart) were classed as forming stable or weak mispairs, and stable mispairs were assumed to anneal better. The test of flanking alleles had a target power specified in advance and was repeated independently from raw reads, with positive and negative controls. Inheritance in *O. algarvensis* was judged post hoc from the distribution of each deletion among worms.
- **Outputs:** Reads with and without the deletion were counted for each locus and library. The haplotype and neighboring deletions were recorded for each molecule, and the fraction of repeat pairs with a deletion was calculated for each mispair class.

### E2. Bulk RNA-seq of *Olavius algarvensis* shows that the deletions, although uncommon in DNA, predominate in RNA at about half to three-quarters of the affected loci.

At 90 deletion loci in whole worms, the repeat-flanked segment was absent from a median of 80% of RNA reads but from only 7.5% of DNA reads (Fig. 3a). This excess of deletions in RNA could arise if transcripts come mainly from the few genome copies that lack the segment. Another possible cause is an artifact of reverse transcription, which can skip the sequence between direct repeats [7]. This artifact should also affect repeats without a DNA deletion, yet at 432 of 440 such control repeats, fewer than 10% of RNA reads lacked the segment (Fig. 3a). The segments are also unlikely to be conventional introns, because they had GT-AG ends no more often than expected by chance. Separately, bulk RNA-seq of 12 tissues from another annelid, the earthworm, linked many of the affected genes to the nervous system. Of 225 earthworm orthologs of genes with deletions, 118 were expressed most strongly in ganglion or nerve cord, compared with only 20 of 298 control genes (*P* = 3 × 10⁻³³; Fig. 3b).

![Divided bars under drawings of a deleted and an intact locus show the deletion in a median 7.5% of DNA reads and 80% of RNA reads at 90 Olavius algarvensis loci, against under 10% of RNA reads at 432 of 440 control repeats, and a second chart shows 118 of 225 earthworm orthologs of genes with deletions expressed most in ganglion or nerve cord, against 20 of 298 control genes.](figures/ev-rna-chart.svg)

**Fig. 3.** Deletions uncommon in *Olavius algarvensis* DNA often predominate in RNA. (a) Across 90 loci, a median 7.5% of DNA reads and 80% of RNA reads lack the repeat-flanked segment (deletion), whereas the rest retain it (intact). Control RNA, from repeats without a DNA deletion, tests for reverse-transcription artifacts. Its bar marks a 10% upper limit for 432 of 440 repeats. (b) Among 12 earthworm tissues, expression peaks in ganglion or nerve cord for 118 of 225 orthologs of genes with deletions, compared with 20 of 298 other earthworm genes (control genes).

**Limitations.** The default explanation remains that nerve cells remove the segments from RNA alone, as nonconventional introns. The excess of deletions in RNA over DNA was not found in another gutless worm, *Inanidrilus leukodermatus*.

- **Data:** Olavius RNA reads (D2); Gutless worm DNA reads (D1); Other annelid reads (D6)
- **Inputs:** For *O. algarvensis*, five DNA libraries (SRR6213993, SRR5251647, SRR5421031, SRR5421034, SRR5421607; the 90 loci) and DNA reads of 244 individuals were compared with 32 bulk RNA-seq libraries from five studies (including ERR10172455 and ERR9682763). DNA and RNA reads of *I. leukodermatus* were also analyzed. The earthworm data came from *Lumbricus rubellus* (SRP250768).
- **Method:** A custom program counted raw reads with and without each segment, using k-mers at the deletion junction and the segment edges. For one set of loci chosen from DNA, the deletion had to occur in two or more of five DNA libraries and in under 30% of DNA reads, at single-copy depth, and the 90 loci compared had four or more RNA reads. The expectation of 60% was specified in advance. Reads were also counted at 103 loci chosen from RNA, and incompletely spliced (intron-retaining) transcripts were compared with spliced ones. Earthworm orthologs were quantified through nine-residue peptides that annelids share and that occur only once in *Pristina*. Expression was called strongest in a tissue that had ten or more reads and at least four times the mean level of the other tissues.
- **Outputs:** The fractions of RNA and DNA reads that lack the segment were calculated for each locus. Splice-site matches were recorded for each segment, and the tissue of strongest expression was recorded for each ortholog.

### E3. Single-cell RNA-seq of *Pristina* traces transcripts with the deletions mainly to neurons, ciliated sensory cells, and perhaps muscle.

In a single-cell atlas of the naidid *Pristina* [8], transcripts from the deletion loci usually lacked the repeat-flanked segment in nerve cells (neurons and ciliated sensory cells) but retained it in most other cell types (Figs. 1c, 4a). Because this comparison pools different genes, it was repeated within each locus. At 14 of the 16 loci that could be tested, transcripts again lacked the segment more often in nerve cells than in other cells (z = 10.5). A link to neurons also emerged in gutless worms, although their deletions affect an almost entirely separate set of genes. Cell-type data are lacking for these naidids, but one-third of their deletion loci could be matched to a homolog in the *Pristina* atlas. Of these homologs, 61% were neuron-specific, compared with 11% of control genes (Fig. 4b). Repeat-rich gene families could explain part of this enrichment, but 26–34% of other genes in the same families and 46% of the homologs’ nearest paralogs (265 of 571) were neuron-specific, lower percentages than among the homologs themselves. Together, these results make nerve cells a candidate source of the DNA deletions.

![Columns show that most Pristina transcripts carry the deletion in neurons, ciliated sensory cells and sparsely sampled muscle but few do in other cells, and a second chart shows that 61% of Pristina homologs of gutless-worm genes with deletions are neuron-specific, against 46% of their nearest paralogs, 26–34% of same-family genes and 11% of control genes.](figures/ev-cells-chart.svg)

**Fig. 4.** Single-cell RNA-seq traces deletion-bearing transcripts mainly to nerve cells and perhaps muscle. (a) Across 29 *Pristina* loci, transcripts lacked the repeat-flanked segment in neurons (30/43), ciliated sensory cells (65/83), muscle (8/12), and other cells (19/588). The bracket summarizes within-locus comparisons of nerve cells with non-nerve cells. (b) Among *Pristina* homologs of gutless-worm genes with deletions, 61% were neuron-specific (expressed most in neurons, at least fourfold the mean elsewhere), compared with 46% of their nearest paralogs (next-best sequence matches), 26–34% of same-family genes, and 11% of control genes from deletion-free repeats or random coding sites.

**Limitations.** RNA alone does not show that nerve cells carry the DNA deletions. DNA deletion frequencies ranged from 0% (none of 36 molecules) to 33% across loci, rather than matching the proportion of nerve cells (14%).

- **Data:** Pristina DNA and atlas (D4); Gutless worm DNA reads (D1)
- **Inputs:** The analysis used 16 runs (GSE230505) of the *P. leidyi* SPLiT-seq atlas [8], its transcripts and predicted proteins, and the 29 deletion loci that it covers. Gutless worms were represented by the protein sequences encoded across deletion junctions and control sites.
- **Method:** Atlas cells were labeled using published markers [8]. Mantel-Haenszel tests compared nerve cells with other cells within each locus that had transcripts from both groups, with and without the segment. Reads that map outside known transcripts were examined in two separate analyses, one of them partly exploratory. The *Pristina* homolog of each gutless-worm protein was its best DIAMOND hit (E < 10⁻⁵), and the search was repeated with phmmer. A gene with 20 or more UMIs was called neuron-specific if neurons expressed it most strongly, at four or more times the mean of other cell types. Control genes came from repeats without deletions, from random coding sites and, at matched expression depth, from the same families. Nearest paralogs were the *Pristina* genes ranked second to fourth among the hits of a deletion locus that were not the best hit of any locus (one analysis). The enrichment thresholds and the expectation of 80% were specified in advance.
- **Outputs:** Transcripts with and without the segment were counted for each locus and cell class. The *Pristina* homolog and its cell-type specificity were recorded for each gutless-worm gene.

### E4. Genome assemblies of *Tubifex* and gutless worms show that the shortest deletion-prone repeats are underrepresented in the coding sequences of neural genes.

If neurons excise DNA between direct repeats, the deletions could damage genes that neurons need. Purifying selection should then make deletion-prone repeats scarce in the coding sequences of neural genes. In *Tubifex*, the shortest such repeats are 11 nt long, and closely spaced repeats of 11–12 nt were indeed scarce in its neural genes. These repeats were about a third as numerous as expected after shuffling synonymous codons (ratio 0.34, 95% interval 0.16–0.54; Fig. 5). This deficit was not found for shorter repeats (8–9 nt), which rarely undergo deletion. Nor was it found in genes of other tissues or in neural genes of 11 other annelids. In gutless worms, a second naidid lineage, the shortest deletion-prone repeats are slightly longer (12 nt), and the deficit began at this greater length. The pattern in both lineages thus fits the predicted selection. It adds indirect evidence, from inherited gene sequences, that neurons may be where the segments are removed.

![Beside a drawing of a gene with two repeats flanking a segment that can be deleted, bars show that 11–12-nt repeats in Tubifex neural genes reach about a third of the expected number (11 against 33), while shorter and longer repeats in the same genes and 11–12-nt repeats in genes of other tissues and in neural genes of 11 other annelids show no deficit.](figures/ev-germline-chart.svg)

**Fig. 5.** The shortest deletion-prone repeats are underrepresented in *Tubifex* neural genes. The drawing shows a possible deletion between direct repeats. Bars show counts of coding-sequence repeats 30–200 nt apart, divided by counts expected after shuffling synonymous codons. In *Tubifex* neural genes (top), this ratio is 1.09 for rarely deleted 8–9-nt repeats, 0.34 for 11–12-nt repeats (whisker, 95% interval 0.16–0.54), and 1.04 for longer repeats. Controls (bottom) are 11–12-nt repeats in *Tubifex* genes of other tissues (1.38), a weak control because their introns show little sign of deletion, and in neural genes of 11 other annelids (1.23).

**Limitations.** The repeat deficit does not show that neurons excise DNA, because removing segments from pre-mRNA would also produce it. Three further tests for selection (codon changes, CpG content, intron repeat density) did not give the predicted results.

- **Data:** Annelid comparison assemblies (D5); Tubifex reads, assemblies (D3); Pristina DNA and atlas (D4)
- **Inputs:** The assemblies came from *T. tubifex* (GCA_059746215.1), 22 individual gutless worms (JGI IMG/M), and 11 control annelids, including *Lumbriculus variegatus* (GCA_056247715.1). The analysis also used *Tubifex* DNA and RNA reads (SRR37716315 to SRR37716318), *Pristina* proteins, and the single-cell atlas [8] (GSE230505).
- **Method:** A custom translated search with *Pristina* proteins located each gene, and one locus per gene was kept. Coding stretches were trimmed by 15 nt, cleared of low-complexity sequence, and scored for the presence of exact repeats 30–200 nt apart. Scoring was repeated on 12 shuffles of synonymous codons that kept the next nucleotide fixed, and genes were bootstrapped to obtain intervals. The repeat-length bins were exploratory, but the criteria for a deficit and the codon, CpG, and intron predictions were specified in advance.
- **Outputs:** Observed and expected numbers of repeats were recorded by species group, expression class, and repeat length.

## Validation

_None._

## Follow-ups

*If naidid worms precisely excise DNA between direct repeats in some cells, perhaps nerve cells…*

### Q1. Have naidid neural genes accumulated disabling insertions that nerve cells must now remove?

DNA rearrangement diversifies genes in lymphocytes, but in neurons it might mend genes. The ciliate *Paramecium* restores genes by precisely excising insertions [9], and certain cyanobacteria remove insertions from nitrogen-fixation genes as nitrogen-fixing cells form [10]. Naidid deletions seem concentrated in neuron-specific genes, where a short transposon that creates suitable flanking repeats could be nearly harmless, because the cells using the gene would remove the transposon. An answer might show how parasitic DNA commits a nervous system to editing its genome.

### Q2. Does transcription determine which segments are excised, giving each type of neuron its own genome?

A neuron that edited the genes it used would carry its identity in its DNA sequence. In budding yeast, transcription can stimulate deletion between direct repeats [11], and in human neurons, somatic deletions are more frequent in highly expressed genes [12]. If naidids exploit this link, each segment would be excised mainly in neurons that transcribe it, helping explain why deletion frequencies vary among loci. The answer could show whether a hazard of transcription has become a step in neuronal differentiation.

## Data sources

### D1. Gutless worm DNA reads

Whole-worm DNA of *Olavius* and *Inanidrilus* species, with one *O. algarvensis* PacBio long-read set and short reads of 314 single *O. algarvensis*

- [SRR6213993](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6213993)
- [SRR6189569](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6189569)
- [SRR6232297](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232297)
- [SRR6232293](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232293)
- [SRR6232303](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232303)
- [SRR5420582](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5420582)
- [SRR6232454](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6232454)
- [SRR5215324](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5215324)
- [SRR6179347](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6179347)
- [ERR10960484](https://www.ebi.ac.uk/ena/browser/view/ERR10960484)
- [PRJEB42310](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB42310)
- [PRJEB55913](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB55913)

### D2. Olavius RNA reads

RNA of *Olavius algarvensis* (32 libraries, five studies) and *O. ilvae* (nine libraries)

- [ERR10172455](https://www.ebi.ac.uk/ena/browser/view/ERR10172455)
- [ERR10172466](https://www.ebi.ac.uk/ena/browser/view/ERR10172466)
- [ERR10172467](https://www.ebi.ac.uk/ena/browser/view/ERR10172467)
- [ERR10172478](https://www.ebi.ac.uk/ena/browser/view/ERR10172478)
- [ERR10172489](https://www.ebi.ac.uk/ena/browser/view/ERR10172489)
- [ERR10172490](https://www.ebi.ac.uk/ena/browser/view/ERR10172490)
- [ERR10172491](https://www.ebi.ac.uk/ena/browser/view/ERR10172491)
- [ERR10172492](https://www.ebi.ac.uk/ena/browser/view/ERR10172492)
- [ERR10172503](https://www.ebi.ac.uk/ena/browser/view/ERR10172503)
- [ERR10172504](https://www.ebi.ac.uk/ena/browser/view/ERR10172504)
- [ERR10172827](https://www.ebi.ac.uk/ena/browser/view/ERR10172827)
- [ERR10172838](https://www.ebi.ac.uk/ena/browser/view/ERR10172838)
- [ERR1034456](https://www.ebi.ac.uk/ena/browser/view/ERR1034456)
- [ERR1147311](https://www.ebi.ac.uk/ena/browser/view/ERR1147311)
- [ERR12717050](https://www.ebi.ac.uk/ena/browser/view/ERR12717050)
- [ERR12717051](https://www.ebi.ac.uk/ena/browser/view/ERR12717051)
- [ERR12717052](https://www.ebi.ac.uk/ena/browser/view/ERR12717052)
- [ERR12717053](https://www.ebi.ac.uk/ena/browser/view/ERR12717053)
- [ERR12717054](https://www.ebi.ac.uk/ena/browser/view/ERR12717054)
- [ERR12717055](https://www.ebi.ac.uk/ena/browser/view/ERR12717055)
- [ERR12717056](https://www.ebi.ac.uk/ena/browser/view/ERR12717056)
- [ERR12717057](https://www.ebi.ac.uk/ena/browser/view/ERR12717057)
- [ERR12717058](https://www.ebi.ac.uk/ena/browser/view/ERR12717058)
- [ERR12717059](https://www.ebi.ac.uk/ena/browser/view/ERR12717059)
- [ERR12717060](https://www.ebi.ac.uk/ena/browser/view/ERR12717060)
- [ERR12717061](https://www.ebi.ac.uk/ena/browser/view/ERR12717061)
- [ERR16022083](https://www.ebi.ac.uk/ena/browser/view/ERR16022083)
- [ERR16022084](https://www.ebi.ac.uk/ena/browser/view/ERR16022084)
- [ERR16022085](https://www.ebi.ac.uk/ena/browser/view/ERR16022085)
- [ERR9682761](https://www.ebi.ac.uk/ena/browser/view/ERR9682761)
- [ERR9682762](https://www.ebi.ac.uk/ena/browser/view/ERR9682762)
- [ERR9682763](https://www.ebi.ac.uk/ena/browser/view/ERR9682763)
- [ERR12717011](https://www.ebi.ac.uk/ena/browser/view/ERR12717011)
- [ERR12717012](https://www.ebi.ac.uk/ena/browser/view/ERR12717012)
- [ERR12717013](https://www.ebi.ac.uk/ena/browser/view/ERR12717013)
- [ERR9682764](https://www.ebi.ac.uk/ena/browser/view/ERR9682764)
- [ERR9682765](https://www.ebi.ac.uk/ena/browser/view/ERR9682765)
- [ERR9682766](https://www.ebi.ac.uk/ena/browser/view/ERR9682766)
- [ERR9682784](https://www.ebi.ac.uk/ena/browser/view/ERR9682784)
- [ERR9682785](https://www.ebi.ac.uk/ena/browser/view/ERR9682785)
- [ERR9682786](https://www.ebi.ac.uk/ena/browser/view/ERR9682786)

### D3. Tubifex reads, assemblies

Short-read, nanopore, Hi-C, and RNA runs of one *Tubifex tubifex* sample, and genome assemblies

- [PRJNA1440630](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1440630)
- [SRP685607](https://www.ncbi.nlm.nih.gov/sra/?term=SRP685607)
- [SRR37716318](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716318)
- [SRR37716317](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716317)
- [SRR37716316](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716316)
- [SRR37716315](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37716315)
- [GCA_059746215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059746215.1/)
- [GCA_059746165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_059746165.1/)

### D4. Pristina DNA and atlas

PacBio HiFi DNA of a pooled clonal *Pristina leidyi* culture and its single-cell RNA atlas

- [SRR41965454](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41965454)
- [SRP759492](https://www.ncbi.nlm.nih.gov/sra/?term=SRP759492)
- [GSE230505](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE230505)

### D5. Annelid comparison assemblies

Assemblies of other annelids and 22 single gutless worms used for repeat counts

- [GCA_056247715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056247715.1/)
- [GCA_905160935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905160935.1/)
- [GCA_945859605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_945859605.1/)
- [GCA_000328365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000328365.1/)
- [GCA_963978895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963978895.1/)
- [GCA_965178065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965178065.1/)
- [GCA_949152475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949152475.1/)
- [GCA_974392615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_974392615.1/)
- [GCA_034190875.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034190875.2/)
- [GCA_943735955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943735955.1/)
- [GCA_041430665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041430665.1/)
- [3300027098](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027098)
- [3300027626](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027626)
- [3300010294](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300010294)
- [3300010298](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300010298)
- [3300005871](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005871)
- [3300004632](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300004632)
- [3300027389](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027389)
- [3300008215](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008215)
- [3300005984](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005984)
- [3300027602](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027602)
- [3300004630](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300004630)
- [3300005978](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005978)
- [3300027398](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027398)
- [3300005648](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005648)
- [3300027500](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027500)
- [3300027318](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027318)
- [3300012887](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300012887)
- [3300027557](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027557)
- [3300006000](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300006000)
- [3300006913](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300006913)
- [3300005652](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005652)
- [3300005653](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005653)

### D6. Other annelid reads

Tissue RNA of *Lumbricus rubellus*; DNA of *Enchytraeus*, *Lumbriculus*, and *Metaphire* without deletion junctions

- [SRP250768](https://www.ncbi.nlm.nih.gov/sra/?term=SRP250768)
- [SRR21208393](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21208393)
- [DRR511448](https://www.ncbi.nlm.nih.gov/sra/?term=DRR511448)
- [SRR37601534](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37601534)
- [SRR12458316](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12458316)

## References

1. Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” In *Mesocyclops edax*, repetitive sequences, mostly transposable elements or likely TE-derived repeats, accounted for about 11 of about 12 Gb eliminated from the somatic genome, with younger elements disproportionately excised. [Link](https://doi.org/10.1186/1471-2164-15-186)
2. Yarosh & Spradling 2014, Genes & Development. “Incomplete replication generates somatic DNA alterations within *Drosophila* polytene salivary gland cells.” Each of 112 underreplicated regions in *Drosophila* salivary gland polytene cells carried many distinct 10–500 kb deletions, giving each cell hundreds of unique deletions. [Link](https://doi.org/10.1101/gad.245811.114)
3. Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” Adult wild-type mouse brains carried more recurrent somatic rearrangements than *Pgbd5*-deficient littermates, with recurrence defined by breakpoints within ±350 bp windows. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12802831/)
4. Hazen et al. 2016, Neuron. “The Complete Genome Sequences, Unique Mutational Spectra, and Developmental Potency of Adult Neurons Revealed by Cloning.” Whole-genome sequencing of neuron-derived nuclear-transfer clones from adult mice found about 100 unique mutations per neuron but no recurrent rearrangements, and rare mobile element insertions. [Link](https://doi.org/10.1016/j.neuron.2016.02.004)
5. Shibata et al. 2012, Science. “Extrachromosomal MicroDNAs and Chromosomal Microdeletions in Normal Tissues.” Two loci of adult mouse brain gave rare microdeletions, most between short direct repeats. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3703515/)
6. Achilleos et al. 2026, bioRxiv. “The annotated chromosome-level genome assembly of the water nymph worm Pristina leidyi (Annelida: Clitellata: Naididae), a model species for regeneration and asexual reproduction.” A chromosome-level genome assembly of *Pristina leidyi* used PacBio HiFi reads from worms of one long-term clonal laboratory colony, with data deposited under PRJNA1563028. [Link](https://doi.org/10.64898/2026.12.03.771182)
7. Schulz et al. 2021, Genome Biology. “Direct long-read RNA sequencing identifies a subset of questionable exitrons likely arising from reverse transcription artifacts.” Apparent exitrons such as the *CD19* exon 2 deletion likely arose during reverse transcription, often between flanking direct repeats, appearing in cDNA-seq but never in direct RNA-seq. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8240250/)
8. Álvarez-Campos et al. 2024, Nature Communications. “Annelid adult cell type diversity and their pluripotent cellular origins.” A SPLiT-seq atlas of 75,218 adult *Pristina leidyi* cells resolved 60 clusters, including novel types and an abundant *piwi*+ putatively pluripotent population, deposited as GSE230505. [Link](https://doi.org/10.1038/s41467-024-47401-6)
9. Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in Paramecium germline genomes.” Germline genomes of nine *Paramecium* species showed that transposable elements could account for the proliferation of segments whose precise excision restored functional genes. [Link](https://doi.org/10.1371/journal.pbio.3001309)
10. Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Some cyanobacteria were known to excise gene-interrupting elements while forming nitrogen-fixing cells (heterocysts); across 38 genomes, most newly identified interrupted genes encoded proteins with heterocyst-specific activity. [Link](https://doi.org/10.1371/journal.pone.0156034)
11. Thomas and Rothstein 1989, Cell. “Elevated recombination rates in transcriptionally active DNA.” In budding yeast, constitutive transcription caused a 15-fold increase in the rate at which an integrated plasmid was lost by recombination between directly repeated *GAL10* sequences. [Link](https://doi.org/10.1016/0092-8674%2889%2990584-9)
12. Kim et al. 2022, Nature Communications. “Prevalence and mechanisms of somatic deletions in single human neurons during normal aging and in DNA repair disorders.” Sequencing of 107 single neurons from 18 neurotypical people showed that somatic deletions increased with age and were more frequent in highly expressed genes. [Link](https://doi.org/10.1038/s41467-022-33642-w)

## Related conjectures

- [60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells](../../05-genome-rearrangement/060-rotifer-dna-in-two-forms/conjecture.md)
- [73. Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA](../../05-genome-rearrangement/073-possible-dna-excision-in-mites/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [123. Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm](../../05-genome-rearrangement/123-transposon-loss-in-pigeon-lice/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Naidid worms may precisely excise DNA between direct repeats in nerve cells (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/54

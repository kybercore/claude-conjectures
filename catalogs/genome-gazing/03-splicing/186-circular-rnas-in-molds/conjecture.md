---
id: 186
title: "Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Fungi", "RNA processing", "DNA/RNA binding", "Splicing and RNA processing", "DNA-binding and RNA-binding proteins", "Nucleases", "RNA biology", "Fungal genomics", "circular RNA", "endoribonuclease cleavage site", "MazF fold", "Filamentous fungi (Fusarium, Trichoderma, Neurospora, Clonostachys)", "Genes and RNA", "Proteins", "Evolution", "RNA reads", "Genomes", "Protein databases"]
related: [26, 83, 213, 143]
version: 1
released_at: "2026-12-17T16:20:51Z"
source: "https://conjectures.claude.com/genome-gazing/186"
---

# 186. Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments

## Teaser

RNA-seq of four molds shows hundreds of circular RNA junctions at one bond of the motif AUACGUU, but almost none at nearby control sites.

## Significance if true

Cells process or destroy some mRNAs by cleaving them at specific sites. Several fungal enzymes known to do so recognize an RNA stem-loop or a short sequence. If the conjecture is correct, an additional nuclease proposed in some molds would instead prefer a longer sequence, as certain prokaryotic toxins do, and would release mRNA fragments that then close into circles. Some circular RNAs would thus be records of mRNA cleavage rather than products of splicing.

## Summary

The eukaryotic nuclease Ire1 can cleave mRNAs at sequences of only two or three nucleotides [1][2], whereas an archaeal MazF toxin recognizes seven [3]. Cleavage sites can be mapped when an mRNA fragment circularizes, because the junction between its ends marks the cleaved phosphodiester bond (Fig. 1a). Public RNA-seq libraries, some treated with RNase R to deplete linear RNA, now reveal such junctions at the second bond of the seven-nucleotide motif AUACGUU (written AU|ACGUU). Four molds of the genera *Fusarium*, *Trichoderma*, and *Neurospora* each have 246–1,181 distinct junctions at this bond, compared with 1 or 2 at control sites nine nucleotides away (Fig. 1b). RNA fragments that begin at the same bond are enriched in another mold, *Clonostachys*, and the motif is retained in a few genes across three fungal classes. The four molds may thus cleave some mRNAs at AU|ACGUU, leaving upstream fragments that close into circles (Fig. 1a).

![Yeast Ire1 cuts an mRNA at a three-nucleotide site, whereas a proposed mold nuclease cuts at AU|ACGUU and the upstream fragment closes into a circle, above bars showing that circle junctions in four molds cluster at the motif and that cut ends in Clonostachys are enriched there.](figures/figure.svg)

**Fig. 1.** Four molds may cleave some mRNAs at the marked bond of AU|ACGUU, producing circular RNAs. (a) Fission yeast Ire1 nuclease cleaves a three-nucleotide site, and the linear fragments are degraded. In molds (*Fusarium*, *Trichoderma*, *Neurospora*), an unknown nuclease would cleave the seven-nucleotide motif, and the upstream fragment’s 3′ end would join its variable 5′ end, forming a circle junction. Solid outlines mark observed features (the downstream fragment was seen in *Clonostachys*), and dashed outlines mark proposed ones. (b) In RNA-seq, distinct circle junctions at the motif number 1,181 in *Fusarium graminearum* (from RNA treated with RNase R to deplete linear molecules), 406 in *Neurospora crassa*, 278 in *Trichoderma reesei*, and 246 in *F. asiaticum*, compared with 1 or 2 per species at control sites nine nucleotides away. (c) In another mold, *Clonostachys*, cut ends (uncapped RNA 5′ ends, as expected of downstream fragments) reach at least four times background at 87 of 204 motif sites (43%), compared with 1.2% of all positions regardless of sequence (control).

## Outcome

_None._

## Evidence

### E1. Public bulk RNA-seq places hundreds of circle junctions at one bond of the motif AU|ACGUU in each of four *Fusarium*, *Trichoderma*, and *Neurospora* species.

A read that spans a circle junction runs from the 3′ end of an RNA fragment back into its 5′ end, so it can map a cleavage to one bond. In *Fusarium graminearum*, such reads revealed 1,181 distinct junctions at 221 AU|ACGUU sites, with the 3′-terminal AU joined to various upstream positions (Fig. 2). There were 406 such junctions in *Neurospora crassa*, 278 in *Trichoderma reesei*, and 246 in *F. asiaticum*. By contrast, control sites shifted by nine nucleotides had only 1 or 2 junctions per species (Fig. 2). Across all genes, the motif ranked first of the 16,384 possible 7-mers by the fraction of its sites with junctions. By the ratio of junction reads to reads through the intact bond, the motif ranked first in three species but third in *N. crassa*. If the junctions were artifacts of library preparation, they should also appear in other fungi, yet four distantly related species, one with libraries prepared like those of *T. reesei*, did not show a similar excess of junctions. If they instead arose when reverse transcriptase switched between linear RNA molecules, the paired-end mates of junction reads should often fall outside the apparent circle. However, only 33 mates did so, compared with 683 expected from such template switching. These results argue against both artifacts.

![Below an mRNA whose AU|ACGUU bond is joined by arcs to upstream 5′ ends, bars show 1,181 distinct circle junctions at that bond in Fusarium graminearum, 406 in Neurospora crassa, 278 in Trichoderma reesei and 246 in Fusarium asiaticum, each against 1 or 2 at control sites nine nucleotides away.](figures/ev-junctions-chart.svg)

**Fig. 2.** Circle junctions, which join an RNA fragment’s 3′ end to its 5′ end, map to the marked bond of the AU|ACGUU motif in four molds. Arcs link this bond to illustrative upstream 5′ ends. Bars count distinct junctions in RNA-seq, summed over motif sites or over control sites nine nucleotides to either side. Motif sites had 1,181 junctions in *Fusarium graminearum*, 406 in *Neurospora crassa*, 278 in *Trichoderma reesei*, and 246 in *F. asiaticum*, whereas control sites had 1 or 2 per species. The *F. graminearum* samples were treated with RNase R to deplete linear RNA.

**Limitations.** A junction does not reveal whether it formed inside cells or during sample handling. The motif alone does not ensure cleavage, as 18 of 28 motif sites in well-covered *F. graminearum* genes lacked junctions.

- **Data:** Fusarium RNA-seq runs (D1); Trichoderma, Neurospora RNA-seq (D2); DUF6590-lacking fungi RNA-seq (D3)
- **Inputs:** RNA-seq of *F. graminearum* (SRR17344583 and SRR17344588 for the species comparison; SRR17344588, SRR17344584, and SRR17344587 for the all-gene analysis), *F. asiaticum* (SRR27452104), *T. reesei* (project SRP417176, and SRP405530 for the all-gene analysis) and *N. crassa* (SRR5621551 and SRR5621553, project SRP108153). The time course was total RNA-seq of *F. graminearum*, untreated and after 1, 2, and 4 hours with the drug edeine, in triplicate (SRR21729517–SRR21729528, project SRP399889) [4]. The distantly related species, all lacking DUF6590, were *Komagataella phaffii* (libraries matched to *T. reesei* in facility and kit type), *Mycosarcoma maydis*, *Schizosaccharomyces pombe*, and *Saccharomyces cerevisiae* (including one genomic DNA run and two runs mixed with *Candida glabrata*).
- **Method:** A custom program found sense-strand sites that lay in or near annotated genes and followed a unique 20-mer. A read was counted as a junction read if at least 14 nucleotides after the bond exactly matched the same strand 30–6,000 nucleotides upstream. Junctions joining two copies of the motif were excluded from the totals. Controls were sites shifted by ±9 nucleotides, the 21 single-nucleotide variants, and other U|A bonds. By preset criteria, a positive species needed at least ten distinct junctions across three or more sites, at a junction rate at least three times that of the variants and five times those of the other controls. The all-gene analysis ranked every 7-mer and compared mate positions with those expected from template switching. In the time course, junction reads were regressed on reads through the bond within 150 sites, and the slope for a fixed share was simulated from the same counts.
- **Outputs:** Counts of junction reads, distinct junctions, and sites with junctions in each species, and junction rates at the motif and at each type of control.

### E2. RNA 5′-end reads from *Clonostachys* and some *Fusarium* samples show an excess of the downstream fragments expected from cleavage at AU|ACGUU.

A cleavage that releases the upstream fragment to form a circle should also leave a downstream fragment that begins with ACGUU (Fig. 1a). Such fragments were sought in published libraries [5] of uncapped RNA 5′ ends (cut ends) from *Clonostachys*, a mold that preys on other fungi. Cut ends reached four times background at 87 of 204 AU|ACGUU sites but at only 1.2% of all positions (Fig. 1c). In each of four runs, the motif ranked first among 7-mers by the fraction of its sites that were cleaved. The signal was precise, as the peak was one nucleotide wide and none of the 21 single-nucleotide variants of the motif exceeded twice background. In one set of extracts containing *Fusarium*, the genes that yield circles also had 4.0 times the expected level of cut ends at the motif. Finally, eight extracts that contained both *Clonostachys* and its prey *Botrytis* provided a control for cleavage after extraction, which should affect the mRNAs of both fungi. In these extracts, however, cut ends at the motif were enriched on *Clonostachys* mRNAs (5.6–9.2 times the expected level) but not on *Botrytis* mRNAs (0.4–1.1 times). This difference suggests that the *Clonostachys* mRNAs were cleaved before the two RNA pools mixed.

**Limitations.** The cut ends could be artifacts of cleavage inside hyphae as samples thaw. The expected downstream fragments were not evident in other 5′-end data from *Fusarium* and *Cytospora* or in *Neurospora crassa* small RNAs.

- **Data:** Clonostachys 5′-end sequencing (D5)
- **Inputs:** Public adapter-ligated libraries of uncapped poly(A) RNA 5′ ends from four *Clonostachys* runs, eight extracts containing both *Clonostachys* and *Botrytis*, and eight extracts containing *Fusarium*. Further 5′-end data came from *Fusarium* fruiting bodies (a separate dataset), *F. oxysporum* and *Cytospora*.
- **Method:** A custom program counted read 5′ ends at each 7-mer and, within each run, ranked the 7-mers (15,113 to 16,201 per run) by the fraction of sites cleaved. Single-nucleotide variants of the motif were the controls for sequence specificity. Where an extract contained both *Clonostachys* and *Botrytis*, the mRNAs of each were scored separately.
- **Outputs:** Rank of each 7-mer in each run, and cut-end enrichment for each site and for each species within an extract.

### E3. Coding sequences from three fungal classes show that a few genes retain AU|ACGUU more often than expected from the encoded proteins and codon usage.

To test whether the proposed cleavage motif has been retained during evolution, ten genes rich in AU|ACGUU sites were chosen in Hypocreales, the order that includes *Fusarium* and *Trichoderma* (class Sordariomycetes). Their orthologs from 88 genera of two other classes, Dothideomycetes and Leotiomycetes, contained 248 sites in coding sequence (Fig. 3a). This count far exceeded those obtained after shuffling synonymous codons (mean 52.8 sites, maximum 75), a control that preserves the encoded proteins and codon usage (Fig. 3a, b). By contrast, such enrichment was not seen for the reverse complement of the motif or in outgroup fungi. When genes were chosen and tested in the same way for nearly all 7-mers, the motif ranked seventh of 16,380 for enrichment in coding sequence (by z score). However, only some of the ten genes (two to about six per class) retained the motif outside Sordariomycetes. In Dothideomycetes, the enrichment was due to *FGSG_09412* and the kinase gene *RAN1*. Thus, *RAN1*, whose mRNA yields circle junctions in *Trichoderma reesei*, is among the genes that retain the motif most widely.

![Bars show 248 observed AU|ACGUU sites against 52.8 expected in Dothideomycetes and Leotiomycetes and 254 against 52 in other Sordariomycetes, beside two sequences, with and without the motif, that encode the same protein.](figures/ev-kept-chart.svg)

**Fig. 3.** In three fungal classes, a few genes retain the proposed cleavage motif AU|ACGUU more often than expected. (a) Bars compare motif sites in coding sequences with the mean after shuffling synonymous codons, a control that preserves proteins and codon usage. Orthologs of ten motif-rich genes chosen in the order Hypocreales contain 248 sites in Dothideomycetes and Leotiomycetes (52.8 expected, whisker marking the maximum of 75) and 254 in Sordariomycetes outside Hypocreales (52 expected). Only some of these genes retain the motif outside Sordariomycetes. (b) An illustrative swap of arginine codons disrupts the motif without changing the protein.

**Limitations.** Shared ancestry among genera may inflate the motif counts in coding sequence. The motif remained enriched without the two strongest genes, but its ranking among 7-mers fell from seventh to 366th.

- **Data:** Fungal genome assemblies (D6)
- **Inputs:** A set of 241 RefSeq and GenBank fungal assemblies, one per genus, with *F. graminearum* (GCF_000240135.3) as the reference. Genes were chosen in 24 Hypocreales genera and tested in 62 Dothideomycete and 26 Leotiomycete genera. Further comparisons used other Sordariomycetes, Chaetothyriales, Eurotiales, and 20 outgroup genera.
- **Method:** DIAMOND reciprocal best hits to *F. graminearum* defined the orthologs. A custom program chose the ten genes by the Poisson *P* value of their site counts in coding sequence and flanks (200 nucleotides upstream and 400 downstream). The controls for coding sequence were 1,000 synonymous-codon shuffles and 200 shuffles that preserved dinucleotides at codon boundaries. The ranks in coding sequence and the count without the two strongest genes used ten shuffles. The control for flanks was the expectation from flanks genome-wide or the mean for single-nucleotide variants, whichever was larger. The tests of coding sequence, of flanks and of rank in flanks were preset, whereas the ranks in coding sequence and the analyses by gene and position were exploratory.
- **Outputs:** Observed and expected site counts for each gene and fungal group, aligned site positions, and ranks among 7-mers.

### E4. Genomes from three fungal classes often contain AU|ACGUU shortly after the stop codon of DUF6590, weakly implicating this MazF-like protein as the nuclease.

In Sordariomycetes (the class of *Fusarium*, *Trichoderma*, and *Neurospora*), the gene most often followed by AU|ACGUU encodes DUF6590, a protein of unknown function that is predicted to fold like the sequence-specific endoribonuclease MazF. The motif lay within 400 nucleotides after a DUF6590 stop codon in 31 of 54 genera, compared with 1.6 genera expected by chance. For comparison, the next-ranked gene, which is single-copy, had such a site in 14 of 53 genera. Per gene copy, however, the lead of DUF6590 was smaller, because only 33 of its 103 copies across these genera had a site. The motif also followed DUF6590 in two other fungal classes. Moreover, in libraries of uncapped RNA 5′ ends from the mold *Clonostachys*, the DUF6590 mRNA itself had a peak of such ends at the motif (756 reads, compared with 0–5 at eight upstream positions). Together, the predicted fold and the recurring site give weak support to a model in which DUF6590 cleaves its own and other mRNAs at the motif. In this model, tRNA ligase may then close the upstream fragments into circles.

**Limitations.** DUF6590 is untested as a nuclease, and its mRNA could merely be another enzyme’s target. Circular RNA junctions did not significantly track DUF6590 presence or mRNA level, and target sites persist in *Ampelomyces* lacking the gene.

- **Data:** Pfam DUF6590 family (D7); Fungal genome assemblies (D6); Carrier fungi RNA-seq (D4)
- **Inputs:** Pfam profile PF20233, 241 RefSeq and GenBank assemblies, annotated genomes of 54 Sordariomycete genera (one per genus), and 12 *Clonostachys* 5′-end libraries. RNA-seq came from the eight species of the junction analysis, from the DUF6590-lacking mold *Blumeria hordei* (SRR19091567, SRR19091568, and SRR19091571), and from six further DUF6590-encoding species (*F. oxysporum*, *Sclerotinia sclerotiorum*, *Botrytis cinerea*, *Aspergillus nidulans*, *A. fumigatus*, and *Talaromyces marneffei*).
- **Method:** DUF6590 was sought with hmmsearch in annotated proteins (PF20233 gathering threshold) and in six-frame ORFs of at least 60 amino acids (E below 1e−5). Sites were counted within 400 nucleotides after stop codons, and read 5′ ends in *Clonostachys* DUF6590 mRNA were counted at the bond and at eight upstream positions. A one-sided Fisher exact test compared junction enrichment between the ten species with DUF6590 and the four distantly related species in which it was not detected. Expected junction reads were calculated from the *T. reesei* junction rate. A literature search covered reports of a motif-binding *Leishmania* nuclease [6], shared motifs at mRNA fragment ends in mice [7] and budding yeast [8], and unexplained mRNA end peaks in *F. oxysporum* [9].
- **Outputs:** Presence of DUF6590 in each genome, presence of a downstream site in each genus, and observed and expected junction reads in each species.

## Validation

_None._

## Follow-ups

*If certain molds cleave some mRNAs at a seven-nucleotide motif, producing circular RNAs…*

### Q1. Do ribosomes stalled at the cleaved motif trigger a second cut that lets circles close?

Circular RNAs might preserve a record of stalled translation that mRNA decay normally erases. An mRNA’s cap blocks circle closure, but cleavage within a coding sequence would leave ribosomes queued, and such queues can trigger upstream cuts whose uncapped 5′ ends are phosphorylated by Trl1 [10] during no-go decay. Trl1 is the yeast tRNA ligase [11], whose mold counterpart might then close circles with lengths set by ribosome spacing. An answer could show that mRNA quality control seals some fragments instead of destroying them.

### Q2. Can cuts at two copies of the motif splice an mRNA without the spliceosome?

A pathway that cuts and rejoins mRNA could change which protein a gene makes, not just how much. In budding yeast, tRNA ligase joins the base-paired exons [12] of *HAC1* mRNA after two cuts by the nuclease Ire1. RNA structure helps determine which yeast Ire1 targets are spliced [13], so motif-rich mold mRNAs might splice too if folding aligns the pieces and prevents recutting. Such splicing could explain why certain genes retain the motif.

## Data sources

### D1. Fusarium RNA-seq runs

RNase R-treated, total and poly(A) RNA-seq of *Fusarium graminearum*; total RNA-seq of *F. asiaticum*

- [SRR17344588](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344588)
- [SRR17344583](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344583)
- [SRR17344584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344584)
- [SRR17344587](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344587)
- [SRR17344577](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344577)
- [SRR17344578](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344578)
- [SRR17344579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344579)
- [SRR17344580](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17344580)
- [SRR27452104](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27452104)
- [SRP399889](https://www.ncbi.nlm.nih.gov/sra/?term=SRP399889)

### D2. Trichoderma, Neurospora RNA-seq

rRNA-depleted or total RNA-seq of *Trichoderma reesei* and *Neurospora crassa*

- [SRR22114140](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114140)
- [SRR22114144](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114144)
- [SRR22114148](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22114148)
- [SRR22966123](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966123)
- [SRR22966127](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966127)
- [SRR22966131](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22966131)
- [SRR23061220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23061220)
- [SRR23061228](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23061228)
- [SRR23061236](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23061236)
- [SRR5621551](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5621551)
- [SRR5621553](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5621553)
- [SRR8065394](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065394)
- [SRR8065398](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065398)
- [SRR8065402](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065402)
- [SRR8065406](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065406)
- [SRR8065410](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065410)
- [SRR8065414](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8065414)

### D3. DUF6590-lacking fungi RNA-seq

RNA-seq of *S. cerevisiae*, *Komagataella phaffii*, *Mycosarcoma maydis*, and *S. pombe*

- [SRR22682038](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682038)
- [SRR22682039](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682039)
- [SRR22682040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22682040)
- [SRR24605046](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605046)
- [SRR24605054](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605054)
- [SRR24605062](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24605062)
- [SRR26225320](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26225320)
- [SRR26225326](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26225326)
- [SRR26225332](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26225332)
- [SRR38202813](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38202813)
- [SRR38202831](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38202831)
- [SRR38202849](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38202849)
- [SRR25915865](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915865)
- [SRR25915871](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915871)
- [SRR25915877](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915877)
- [SRR25915883](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25915883)
- [SRR29363921](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29363921)
- [SRR29363927](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29363927)
- [SRR29363933](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29363933)
- [SRR31657991](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31657991)
- [SRR30711781](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711781)
- [SRR30711785](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711785)
- [SRR30711789](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711789)
- [SRR30711793](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30711793)
- [SRR15880976](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880976)
- [SRR15880979](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880979)
- [SRR15880982](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880982)
- [SRR15880983](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880983)
- [SRR15880984](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880984)
- [SRR15880985](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15880985)
- [SRR32138002](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138002)
- [SRR32138007](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138007)
- [SRR32138012](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138012)
- [SRR32138017](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138017)
- [SRR32138022](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32138022)
- [SRR18673711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18673711)
- [SRR18673735](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18673735)
- [SRR18673759](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18673759)
- [SRR36853343](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853343)
- [SRR36853357](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853357)
- [SRR36853371](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853371)
- [SRR36853385](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853385)
- [SRR36853399](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36853399)

### D4. Carrier fungi RNA-seq

RNA-seq of DUF6590-carrying *Botrytis*, *Sclerotinia*, *F. oxysporum*, *Aspergillus*, and *Talaromyces* with 0–4 junction reads per species (only some of the listed runs were analyzed; SRR3482281 pools *Sclerotinia sclerotiorum* with *Macrophomina phaseolina* isolates, and its sample also lists *Colletotrichum truncatum*)

- [SRR35865558](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35865558)
- [SRR31594097](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31594097)
- [SRR38797795](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38797795)
- [SRR38797796](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38797796)
- [SRR3482281](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3482281)
- [SRR3485026](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3485026)
- [SRR3485027](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3485027)
- [SRR32931039](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931039)
- [SRR32931040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931040)
- [SRR32931041](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931041)
- [SRR32931042](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931042)
- [SRR32931043](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931043)
- [SRR32931044](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32931044)
- [SRR22271590](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271590)
- [SRR22271591](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271591)
- [SRR22271592](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271592)
- [SRR22271593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271593)
- [SRR22271594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271594)
- [SRR22271595](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22271595)
- [SRR26419428](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419428)
- [SRR26419429](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419429)
- [SRR26419430](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419430)
- [SRR26419431](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26419431)
- [SRR19811737](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19811737)
- [SRR19811738](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19811738)
- [SRR19811739](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19811739)
- [SRR40427446](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40427446)
- [SRR40427447](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40427447)
- [SRR40427448](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40427448)
- [SRR36721402](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36721402)
- [SRR36721403](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36721403)
- [SRR34779017](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34779017)
- [SRR34779018](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34779018)
- [SRR34779019](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34779019)
- [SRR24464668](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24464668)
- [SRR24464665](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24464665)
- [SRR24464667](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24464667)
- [SRR5028789](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5028789)
- [SRR5028790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5028790)

### D5. Clonostachys 5′-end sequencing

Degradome libraries of *Clonostachys rosea* confronted with itself or with *Botrytis* or *Fusarium*

- [ERP135965](https://www.ncbi.nlm.nih.gov/sra/?term=ERP135965)

### D6. Fungal genome assemblies

RefSeq/GenBank assemblies of fungi with junctions and fungi with and without DUF6590 used for site and protein searches

- [GCF_000240135.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000240135.3/)
- [GCF_000167675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000167675.1/)
- [GCF_000182925.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000182925.2/)
- [GCF_000146045.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/)
- [GCF_000027005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000027005.1/)
- [GCF_000002945.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002945.2/)
- [GCF_000328475.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000328475.2/)
- [GCF_048999995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048999995.1/)
- [GCF_041146345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041146345.1/)
- [GCA_005382405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_005382405.1/)
- [GCA_003611215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003611215.1/)
- [GCF_000143535.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000143535.2/)
- [GCA_000146945.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000146945.2/)
- [GCF_013085055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013085055.1/)
- [GCF_000011425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000011425.1/)
- [GCF_000002655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002655.1/)
- [GCA_902827195.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902827195.2/)

### D7. Pfam DUF6590 family

Protein family profile for DUF6590, the proposed MazF-fold cutter

- [PF20233](https://www.ebi.ac.uk/interpro/entry/pfam/PF20233/)

## References

1. Kimmig et al. 2012, eLife. “The unfolded protein response in fission yeast modulates stability of select mRNAs to maintain protein homeostasis.” Mapping Ire1-dependent cleavage sites in *Schizosaccharomyces pombe* mRNAs revealed a UG/C consensus, with 34 of 39 sites lying within open reading frames. [Link](https://doi.org/10.7554/elife.00048)
2. Le Thomas et al. 2021, Nature Communications. “Decoding non-canonical mRNA decay by the endoplasmic-reticulum stress sensor IRE1α.” Mapping endomotif-independent cleavage of two RNAs by phosphorylated oligomeric human IRE1α showed less restricted but reproducible processing, mostly at GC sites (60/69 TNFAIP8L1 reads). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8674358/)
3. Masuda & Inouye 2017, Toxins. “Toxins of Prokaryotic Toxin-Antitoxin Systems with Sequence-Specific Endoribonuclease Activity.” This review of sequence-specific endoribonuclease toxins reported that archaeal *Haloquadratum walsbyi* MazF-hw cleaves the seven-base site UU^ACUCA, present in only 183 of 2610 ORFs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5408214/)
4. Kim et al. 2024, mBio. “Edeine B1 produced by *Brevibacillus brevis* reduces the virulence of a plant pathogenic fungus by inhibiting mitochondrial respiration.” Edeine B1 from *Brevibacillus brevis* inhibited growth and protein synthesis of *Fusarium graminearum*, whose transcriptome was sequenced without edeine and 1, 2, and 4 hours after treatment. [Link](https://doi.org/10.1128/mbio.01351-24)
5. Piombo et al. 2022, Applied and Environmental Microbiology. “Comparative Small RNA and Degradome Sequencing Provides Insights into Antagonistic Interactions in the Biocontrol Fungus *Clonostachys rosea*.” Small RNA and degradome sequencing of *Clonostachys rosea*, confronted with itself or with *Botrytis cinerea* or *Fusarium graminearum*, identified 201 potential gene targets of 282 differentially expressed small RNAs. [Link](https://doi.org/10.1128/aem.00643-22)
6. Bhandari et al. 2011, FEBS Letters. “Ubiquitination of mRNA cycling sequence binding protein from *Leishmania donovani* (LdCSBP) modulates the RNA endonuclease activity of its Smr domain.” *Leishmania donovani* LdCSBP bound an octanucleotide-containing S-phase mRNA UTR via CCCH zinc fingers, and its Smr domain cleaved RNA, an activity reduced by ubiquitination. [Link](https://doi.org/10.1016/j.febslet.2011.02.007)
7. Bracken et al. 2011, Nucleic Acids Research. “Global analysis of the mammalian RNA degradome reveals widespread miRNA-dependent and miRNA-independent endonucleolytic cleavage.” Degradome sequencing of mouse tissues found widespread miRNA-independent endonucleolytic cleavage, including cleavage of a group of mRNAs within a CA-repeat consensus sequence. [Link](https://doi.org/10.1093/nar/gkr110)
8. Peach et al. 2015, Nucleic Acids Research. “Global analysis of RNA cleavage by 5′-hydroxyl RNA sequencing.” Sequencing 5′-hydroxyl RNA ends in budding yeast found several mRNA fragments accumulating during the unfolded protein response, some sharing a sequence motif possibly directing cleavage. [Link](https://doi.org/10.1093/nar/gkv536)
9. Chen et al. 2014, PLoS ONE. “Exploring MicroRNA-Like Small RNAs in the Filamentous Fungus *Fusarium oxysporum*.” Degradome sequencing of *Fusarium oxysporum* showed the 16 strongest high peak-to-total cleavage signals, mostly in 3′ UTRs, had no complementary small RNAs. [Link](https://doi.org/10.1371/journal.pone.0104956)
10. Navickas et al. 2020, Nature Communications. “No-Go Decay mRNA cleavage in the ribosome exit tunnel produces 5′-OH ends phosphorylated by Trl1.” On mRNAs truncated in vivo by a ribozyme, cleavage started at the third collided ribosome and released 5′-hydroxyl fragments, which Trl1 phosphorylated before their degradation. [Link](https://doi.org/10.1038/s41467-019-13991-9)
11. Peschek and Walter 2019, eLife. “tRNA ligase structure reveals kinetic competition between non-conventional mRNA splicing and mRNA decay.” Mutational analyses of Trl1, the yeast tRNA ligase, uncovered kinetic competition between RNA ligation and degradation during *HAC1* mRNA splicing. [Link](https://doi.org/10.7554/elife.44199)
12. Gonzalez et al. 1999, The EMBO Journal. “Mechanism of non‐spliceosomal mRNA splicing in the unfolded protein response pathway.” In reconstituted splicing of *Saccharomyces cerevisiae* *HAC1* mRNA, the exons stayed base-paired after cleavage by Ire1 and were joined by tRNA ligase. [Link](https://doi.org/10.1093/emboj/18.11.3119)
13. Li et al. 2018, eLife. “Engineering ER-stress dependent non-conventional mRNA splicing.” RNA structural features separated Ire1 splicing substrates from decay substrates, and a *Schizosaccharomyces pombe* cleavage substrate was engineered into a splicing substrate. [Link](https://doi.org/10.7554/elife.35388)

## Related conjectures

- [26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L](../../04-central-dogma/026-possible-religation-of-cleaved-mrnas/conjecture.md)
- [83. A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA](../../03-splicing/083-prophage-ribozyme-may-circularize-rna/conjecture.md)
- [213. Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs](../../03-splicing/213-viral-ribozymes-and-host-rna/conjecture.md)
- [143. Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription](../../03-splicing/143-permuted-5s-rrna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/186

---
id: 86
title: "*Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Protists and algae", "Code and translation", "Marine", "Genetic code and translation", "Frameshifting", "Stop codons", "Codon reassignment", "tRNA", "Protists", "Genetic code", "Translation", "Marine protists", "Uncultured marine Amoebophrya-like syndinian protists", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Genomes"]
related: [118, 74, 67, 30]
version: 3
released_at: "2026-12-17T16:42:05Z"
source: "https://conjectures.claude.com/genome-gazing/86"
---

# 86. *Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide

## Teaser

In seawater DNA and RNA, some protist genes appear disrupted by UAG, yet they continue to match known proteins once the next nucleotide is skipped.

## Significance if true

Ribosomes normally read mRNA in triplets and end translation at stop codons. Some organisms instead translate these codons as amino acids, and certain ciliates routinely shift reading frame at them. If the conjecture is correct, uncultured marine protists genetically similar to the plankton parasite *Amoebophrya* would do both at UAG, inserting alanine and then skipping one nucleotide. Some of their genes that appear disrupted would therefore encode intact proteins. More broadly, nuclear genetic codes that break the triplet rule would extend beyond ciliates.

## Summary

In one cultured *Amoebophrya* species, in-frame UAG codons [1] are thought to encode glutamine [2]. In *Euplotes* ciliates [3][4] and apparently in *Perkinsus* mitochondria [5][6], these codons instead trigger frameshifts. UAG can also be read as alanine without a shift, as reported in plants [7] and some algal mitochondria [8][9] and predicted in some phages [10]. Seawater DNA and RNA now reveal *Amoebophrya*-like genes with signs of both alanine decoding and frameshifting. Their UAG codons often align with alanine in homologous proteins, and the alignment continues once the next nucleotide is skipped (Fig. 1a). In mRNA from genes identified by an in-frame UAG or UAA, this +1 shift followed 67 of the 85 UAG codons at which the frame could be determined. Two single-cell genomes of related protists also show the shift, mainly where another stop codon directly follows. Uncultured *Amoebophrya*-like protists may thus read UAG as alanine and then continue translation in the +1 frame.

![UAG normally stops translation, but Amoebophrya-like protists may insert alanine, skip one nucleotide and finish the protein, and bars show that shifts follow UAG far more often than control codons and that raw reads nearly always contain the extra nucleotide.](figures/figure.svg)

**Fig. 1.** Seawater sequences suggest that *Amoebophrya*-like protists may read UAG as alanine with a +1 frameshift. (a) UAG normally ends translation (white codons are not translated), but in seawater mRNA from these protists it often aligns with alanine (Ala) in homologous proteins, and the alignment resumes after skipping one extra nucleotide (N). Solid outlines mark observations, and dashed outlines mark proposed translation, which has not been measured. (b) Where mRNA alignment could determine the frame, the shift followed 67 of 85 UAG codons in genes preselected for in-frame UAG or UAA. In genes sampled regardless of their codons (unselected), the shift followed 7 of 20 UAG codons and 37 of 68,124 occurrences of five other codons (control). (c) Raw DNA reads covered shift sites 1,085 times, including duplicates, and always contained the extra nucleotide, which argues against assembly error. Strictly matching RNA reads retained this nucleotide 1,712 times and lacked it 43 times, which argues against its removal by RNA editing.

## Outcome

_None._

## Evidence

### E1. Seawater DNA contigs and single long reads show that some *Amoebophrya*-like genes continue in the +1 reading frame after an in-frame UAG or UAA.

In 49 metagenome contigs selected for in-frame UAG or UAA and for alanine opposite some of these codons, similarity to proteins of *Amoebophrya* and other alveolates did not end at the stop codon but resumed after one extra nucleotide. These +1 shifts often lay where the homologous proteins have alanine. Two aligners that were free to change frame at any codon also found shifts in most of the contigs. Because an assembly error could insert a nucleotide and mimic a shift, the sites were checked in raw reads. Across a wider set of contigs, these reads covered shift sites 1,085 times (duplicates included) and contained the extra nucleotide every time (Figs. 1c, 2b). Shifts also occurred repeatedly along single DNA molecules, sequenced as four long PacBio HiFi reads that were selected for in-frame UAG or UAA. Of the 120 such codons tested in partial genes on these reads, 92 aligned best with a +1 shift, only 1 aligned as an ordinary triplet, and 27 were undecided (Fig. 2a). Taken together, these observations argue against sequencing or assembly error as the source of the shifts.

![Two bar charts with drawings of a UAG site and of raw reads under a contig show that 92 of 120 UAG or UAA codons on four long DNA reads align best with a +1 shift, one as an ordinary triplet and 27 are undecided, and that raw reads contained the extra nucleotide all 1,085 times that they covered shift sites in contigs.](figures/ev-dna-chart.svg)

**Fig. 2.** Seawater DNA indicates that some *Amoebophrya*-like genes continue in the +1 frame after in-frame UAG or UAA. (a) Of 120 such codons on four long reads selected for containing them, 92 aligned best to reference proteins with a +1 shift, which skips one extra nucleotide (N). One codon aligned as an ordinary triplet, and 27 were undecided, clearly favoring neither alignment. (b) As a control for assembly error, raw reads (a few drawn) were checked at shift sites in metagenome contigs. These reads covered the sites 1,085 times, including duplicates, and always contained the extra nucleotide.

**Limitations.** The evidence depends on the alignment method, because the long-read genes were modeled with the shift assumed. A low-sensitivity search of assemblies found eight −1 shifts but only two +1 shifts at UAG or UAA.

- **Data:** Tara Oceans metagenomes (D2); Pacific seawater metagenomes (D3); Seawater shotgun metagenomes (D4); Yellow Sea metagenomes (D5); EukProt
- **Inputs:** The 49 contigs came from 11 samples of the shotgun metagenomes PRJEB4352 (*Tara* Oceans) and PRJNA863324. The four HiFi reads were 3,500–15,527 nucleotides long. EukProt supplied reference proteins of *Amoebophrya* and other alveolates.
- **Method:** Sequences were classed as *Amoebophrya*-like by protein similarity and a shared genetic code. Gene models were built against reference proteins, with each site taken as four nucleotides and introns limited to GU-AG or GC-AG. Each site was then masked and aligned both as four and as three nucleotides, and a call required a 15-point difference in score. Reversed sequences, CAR or GAR codons, and sites shortened to triplets served as controls. Raw reads were counted in the sequencing run from which each contig came, as exact matches to a 28-nucleotide segment across the site or to the same segment without the fourth nucleotide, so reads with any other variant were not counted. Thresholds were specified in advance, but the site-by-site test was exploratory.
- **Outputs:** Each site was called shifted, triplet, or undecided. Intron ends and +1 and −1 shifts were recorded for each gene model, and raw reads covering each site were counted with and without the extra nucleotide.

### E2. In seawater mRNA from genes identified by an in-frame UAG or UAA, most scorable sites retain the +1 shift, often where homologous proteins have alanine.

Because RNA editing could remove the extra nucleotide from shift sites, raw metatranscriptome reads were examined at 50 loci chosen for their shifts. Where strictly matching reads covered these sites, the reads retained the nucleotide 1,712 times and had an ordinary alanine codon instead only 43 times (Figs. 1c, 3a). In RNA contigs that extend these genes, protein alignment could determine the frame after 85 UAG codons. The frame shifted +1 after 67 of these scorable codons (Fig. 1b), whereas it stayed the same after 10 and shifted −1 after 8. The exceptions all lay just upstream of another UAG, where frames are harder to assign and even other codons often appeared to shift. When every such position was excluded, the frame shifted +1 after all 60 remaining UAG codons but stayed the same after 478 of 479 other codons (Fig. 3b). The shift was also visible without alignment, because G+C-rich third codon positions reveal the frame of these genes. Where this pattern was clear, it moved by one nucleotide after 19 of 20 UAG or UAA codons but stayed in place after 32 of 34 sense codons of similar sequence. Finally, in one analysis, nearly half of UAG sites aligned with alanine in homologous proteins, as did just over half of ordinary alanine codons. This resemblance suggests that the UAG sites often encode alanine.

![Codon drawings show UAG followed by an extra nucleotide, often opposite alanine in homologous proteins, and bars compare RNA reads with that nucleotide (1,712) or an alanine codon (43) and frameshifts after UAG codons (60 of 60) or control codons (1 of 479), excluding sites just upstream of another UAG.](figures/ev-rna-chart.svg)

**Fig. 3.** In seawater mRNA from genes selected for in-frame UAG or UAA, most scorable sites (where protein alignment determines the frame) shift +1, often where homologs have alanine (Ala). (a) Strictly matching reads retain the extra nucleotide, which RNA editing could remove, 1,712 times and carry an alanine codon instead 43 times. N denotes any nucleotide. (b) The frame shifts +1 after all 60 UAG codons but changes after 1 of 479 other codons (control). Sites just upstream of another UAG, where frames are harder to assign, are excluded. With these sites included, 67 of 85 UAG codons shift +1.

**Limitations.** RNA sequences alone cannot show how the ribosome reads UAG, because translation has not been measured. Only 7 of 20 UAG codons appeared to shift frame when contigs were sampled regardless of their codons.

- **Data:** Seawater metatranscriptomes (Logan contigs and raw reads); EukProt; Pfam-A
- **Inputs:** Raw reads and contigs (mostly mRNA fragments of 150–400 nucleotides) came from the seawater metatranscriptomes PRJNA1076191, PRJNA1115042, and PRJNA492142. Another 100,039 contigs were sampled from SRR27957805 and SRR27957797 by length and G+C content. EukProt, Pfam-A, and Swiss-Prot supplied the reference sequences.
- **Method:** Raw reads were retrieved with 20-nucleotide probes that lacked shift sites. Reference proteins were selected with DIAMOND 2.2.7 blastx, and a custom alignment program, blind to codon identity, penalized +1 and −1 shifts equally. The 129 contigs extending the genes were scored whole, including the sequence already known. Thresholds were specified in advance, except the one for concluding that only some UAG codons shift (one-fifth in frame), which was set for an independent count. The 30-nucleotide exclusion upstream of UAG, the strict read matching, the in-frame definition, and the cutoff for weak matches (below 50% identity to Syndiniales proteins) were exploratory.
- **Outputs:** The frame call, the fourth nucleotide, and the aligned residue in homologous proteins were recorded for each site. Raw reads covering each site were counted with and without the extra nucleotide.

### E3. Raw seawater DNA reads show that two candidate alanine tRNA genes with enlarged anticodon loops co-occur with the shifting genes across samples.

Long HiFi reads from two seas contain a tRNA gene array with two candidates for decoding the shift sites. Both have the G3:U70 base pair that identifies alanine tRNAs, but their anticodon loops have eight nucleotides instead of the usual seven. Such an enlarged loop could read a stop codon and the next nucleotide as one quadruplet, a mechanism proposed for *Euplotes* [11] but predicted to be rare in nature [12]. The two anticodons, GCUA and GUUA, would pair in this way with UAGC and UAAC (Fig. 4a), although not with UAGG or UAGA, which make up 89 of 337 UAG sites. If the candidates come from the same organisms as the shifting genes, they should be enriched in samples that contain those genes. Such enrichment was found in two studies combined, after adjustment for water depth and cruise leg (*P* = 0.0014). Among sequencing runs from shallow, open waters in these studies, the candidates were 19.4-fold more abundant in the 9 runs with multiple well-supported shifting contigs than in the 30 runs without shifting contigs (Fig. 4b). Separate *Tara* Oceans samples also showed an enrichment (4.9-fold, just short of the predicted 5-fold; Fig. 4b).

![A predicted alanine tRNA with an eight-nucleotide anticodon loop faces UAGC in the mRNA of a shifting gene, and bars show that the candidate tRNA genes are 19.4-fold more abundant in 9 shallow, open-water runs with shifting genes than in 30 without, and 4.9-fold in Tara Oceans samples, just short of the predicted fivefold.](figures/ev-trna-chart.svg)

**Fig. 4.** Two candidate alanine tRNA genes co-occur, although inconsistently, with shifting genes (those with a +1 frameshift after UAG or UAA). (a) One predicted tRNA has an eight-nucleotide (nt) loop whose anticodon would pair with UAGC. The other (anticodon 5′-GUUA-3′, not shown) would pair with UAAC. (b) In shallow, open waters, the candidates were 19.4-fold more abundant in sequencing runs with multiple well-supported contigs carrying shifting genes than in runs without shifting genes (control, set to 1). In *Tara* Oceans samples, enrichment was 4.9-fold. The dashed line marks the 5-fold enrichment predicted if both gene types come from the same organisms.

**Limitations.** Co-occurrence does not show that the candidate tRNAs decode the shift sites or even belong to organisms with shifting genes. The candidates went undetected in 12 of 24 sequencing runs that contained shifting genes.

- **Data:** Pacific seawater metagenomes (D3); Seawater shotgun metagenomes (D4); Tara Oceans metagenomes (D2); Yellow Sea metagenomes (D5)
- **Inputs:** Raw reads came from 74 DNA runs totaling about 2,370 Gb, of which 32 runs were from PRJNA863324 (eastern tropical Pacific) and 42 from PRJEB64422. Further data were 52 *Tara* Oceans runs, the Yellow Sea runs SRR22586191 and SRR22586178, and HiFi reads including SRR32280797.
- **Method:** Two custom programs located tRNA cloverleaves. Exact 25- to 26-nucleotide segments of each gene were counted on both strands in whole runs, with duplicate reads included. Associations were tested by Spearman and partial correlation and by permutation within water depth class and cruise leg (exploratory strata). The threshold specified in advance was fivefold enrichment at *P* < 0.01, but the search sequences and the final test were chosen after 26 of the 74 runs had been examined.
- **Outputs:** Each run yielded a presence call and a count of reads per Gb for every tRNA gene. Enrichments, correlations and P values were obtained by study and stratum.

### E4. Two single-cell genomes and two genome bins of related protists also show +1 shifts after UAG or UAA, but mainly where another stop codon follows.

To link shifts to individual organisms, known proteins were aligned to two single-cell genomes [13] from Syndiniales, the parasite group that includes *Amoebophrya*. The alignments indicated that both cells read all three stop codons as alanine within genes. After UAG or UAA, the frame also shifted +1 when another stop codon directly followed (530 of 531 sites in one analysis), but rarely when A, C or G followed (Fig. 5). Mostly in one cell, UAA (and, at two sites, UAG) also shifted before the tyrosine codons UAU and UAC (25 of 27 sites, compared with 2 of 42 for UAG or UAA before other sense codons that begin with U; Fig. 5). One cell encodes an alanine tRNA, also detected in seawater, whose eight-nucleotide anticodon loop would pair with the UAGU formed when a stop codon follows UAG. However, UAG followed by UUN also forms UAGU yet rarely shifted in this cell, which argues against quadruplet decoding. Shifts before stop codons recurred in two genome bins of this cell’s lineage, from the Gulf of Naples (427 of 481 sites) and the Antarctic. This second lineage has a narrower pattern than the *Amoebophrya*-like seawater contigs, whose shifts do not require a following stop codon. Finally, strains were compared downstream of shift sites in the Naples bin and downstream of UAG in selected seawater contigs. In both lineages, differences between strains fell mainly on third codon positions of the +1 frame, as expected if that frame encodes protein.

![Bars show a +1 frameshift at 530 of 531 sites in two single-cell genomes and 427 of 481 in a Naples genome bin where a stop codon follows UAG or UAA, against 5 of 1,274 before A, C or G and 2 of 42 before non-tyrosine sense codons that begin with U, while UAG or UAA also shifts before a tyrosine codon at 25 of 27 sites, mostly in one cell.](figures/ev-cells-chart.svg)

**Fig. 5.** In Syndiniales relatives of *Amoebophrya*, protein alignments skip one nucleotide (+1 frameshift) after UAG or UAA mainly where another stop codon follows. Bars show percentages of sites shifting, beside example codons. Before stop codons, 530 of 531 sites shift in two single-cell genomes (one analysis) and 427 of 481 in a Gulf of Naples genome bin, compared with 5 of 1,274 control sites before A, C, or G (three cells). Below, 25 of 27 UAG or UAA sites before tyrosine codons shift, mostly in one cell, compared with 2 of 42 control UAG or UAA sites before other sense codons beginning with U.

**Limitations.** The shifts could reflect slow stop-codon reading rather than alanine tRNA decoding. Frame-breaking indels should be rare in coding sequence but made up 12.5% of strain differences near UAG in seawater contigs, versus 6.1% near sense codons.

- **Data:** Seawater tRNA sequencing (D8); Tara Oceans single-cell genomes; Syndiniales single-cell genomes; Cultured Amoebophrya genome (D6); Long DNA reads and Gulf of Naples genome bin (D7)
- **Inputs:** The *Tara* Oceans single-cell genomes [13] were TOSAG48_3 and TOSAG47_7, with TOSAG47_5 (third cell) and TOSAG41_10 (glutamine-reading relative). The Gulf of Naples bin was GCA_977009445.1, and the Antarctic bin was assembled from contigs of metagenome SRR22098094, PRJNA894514. The broader pattern was sought in 18 sorted-cell samples, 13 single infected cells (PRJNA1121905), Blanes Bay single-cell reads (PRJEB108838), and genomes of cultured *Amoebophrya* strains. Further data were 66 seawater tRNA libraries (PRJNA1201851), sequences from other seas, and sequences of another group that reads UAG as alanine, including long read ERR14842685.
- **Method:** Frameshift-aware DIAMOND blastx aligned scaffolds from the first three cells (genomes 12–20% complete) to reference proteins, excluding introns and requiring E ≤ 1e-5 over at least 30 codons. For the Naples bin, stop codons scored zero, and +1 and −1 shifts had equal penalties. Strain differences were counted downstream of shift sites in this bin and downstream of UAG in seawater contigs chosen for their shifts, with sense codons as controls. ARAGORN 1.2.41 and a custom program located tRNA genes, and trees were built with IQ-TREE 3.1.3. Thresholds were specified in advance for alignments at 50% identity and for the shift rate in the Naples bin. Counts at 35% identity, the tree test, and the split of strain differences by distance (about 8 nucleotides from a UAG or UAA in any frame) were exploratory.
- **Outputs:** Shifted and triplet sites were counted for each stop codon and following triplet. The anticodon loop length and scaffold were recorded for each tRNA gene.

## Validation

_None._

## Follow-ups

*If Amoebophrya-like protists read the stop codon UAG as alanine and then skip one nucleotide…*

### Q1. Did four-nucleotide reading begin as a ribosomal slip at pairs of reassigned stop codons?

How a codon can change length without disrupting existing genes is a basic evolutionary puzzle. Related protists may preserve an earlier stage, apparently reading stop codons as alanine and shifting frame mainly where two are adjacent. In *Escherichia coli*, adjacent rare arginine codons cause frameshifts when their tRNA runs short [14], and engineered tRNAs with enlarged anticodon loops can read UAG plus one nucleotide [15]. An answer might show that a similar alanine tRNA gradually turned a decoding error into a coding rule.

### Q2. Does this code let proteins evolve through one-nucleotide deletions that would destroy ordinary genes?

Breaking the triplet rule could turn destructive mutations into raw material for evolution. Disrupted reading frames may be restored by ribosomal frameshifting [16] in some birds’ mitochondria and by second mutations [17] in a few human genes. In these protists, a one-nucleotide deletion shortly before UAG would hide that codon, so the normally skipped nucleotide would restore the frame, leaving a few new amino acids. An answer could show whether proteins evolve faster near UAG, where frame-breaking variants seem more common.

## Data sources

### D1. Seawater metatranscriptomes

Polyadenylated RNA from seawater, source of mRNA contigs and raw RNA reads

- [PRJNA1076191](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1076191)
- [PRJNA1115042](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1115042)
- [PRJNA492142](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA492142)

### D2. Tara Oceans metagenomes

Ocean shotgun DNA from *Tara* Oceans, source of DNA contigs and tRNA gene counts

- [PRJEB4352](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB4352)

### D3. Pacific seawater metagenomes

Shotgun DNA from the eastern tropical Pacific, source of contigs and tRNA counts, and one further seawater run, SRR20439963 (PRJNA858011), from which the GCUA tRNA gene was read

- [PRJNA863324](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA863324)
- [PRJNA858011](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA858011)

### D4. Seawater shotgun metagenomes

Second study of seawater shotgun DNA used for tRNA gene counts

- [PRJEB64422](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB64422)

### D5. Yellow Sea metagenomes

Yellow Sea seawater shotgun DNA containing eight-nucleotide-loop alanine tRNA genes

- [PRJNA910293](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA910293)

### D6. Cultured Amoebophrya genome

Genome assembly of cultured *Amoebophrya* sp. ex *Karlodinium veneficum*

- [GCA_047430905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047430905.1/)

### D7. Long DNA reads and Gulf of Naples genome bin

Long DNA reads, the Gulf of Naples genome bin, and the run behind the Antarctic bin

- [SRR32280806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280806)
- [SRR32280797](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280797)
- [SRR32280798](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280798)
- [SRR28395890](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28395890)
- [ERR12716959](https://www.ebi.ac.uk/ena/browser/view/ERR12716959)
- [ERR12716960](https://www.ebi.ac.uk/ena/browser/view/ERR12716960)
- [GCA_977009445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977009445.1/)
- [SRR22098094](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22098094)

### D8. Seawater tRNA sequencing

tRNA libraries of seawater off O’ahu, searched for the second lineage’s tRNAs

- [PRJNA1201851](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1201851)

## References

1. DeMontigny & Bachvaroff 2025, G3: Genes, Genomes, Genetics. “The nuclear and mitochondrial genomes of amoebophrya sp. ex *Karlodinium veneficum*.” In the *Amoebophrya* sp. ex *Karlodinium veneficum* genome, stop-codon-containing gene models were predicted with miniprot, and any alignments containing frameshifts were discarded. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12005148/)
2. Bachvaroff 2019, PLoS ONE. “A precedented nuclear genetic code with all three termination codons reassigned as sense codons in the syndinean Amoebophrya sp. ex Karlodinium veneficum.” Transcriptome alignments from cultured *Amoebophrya* sp. ex *Karlodinium veneficum* indicated UAA/UAG encode glutamine and UGA tryptophan, with UGA also contingently serving as the sole stop. [Link](https://doi.org/10.1371/journal.pone.0212912)
3. Lobanov et al. 2017, Nature Structural & Molecular Biology. “Position-dependent termination and widespread obligatory frameshifting in *Euplotes* translation.” *Euplotes crassus* and *E. focardii* showed widespread frameshifting at stop codons, with 47 different codons preceding stops giving +1 or +2 frameshifts. [Link](https://doi.org/10.1038/nsmb.3330)
4. Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in *Euplotes* ciliates is a result of neutral evolution.” Across nine *Euplotes* species, internal UAA/UAG stops directed highly efficient +1 or +2 ribosomal frameshifting, a nontriplet code unseen in other cellular organisms, maintained by neutral evolution. [Link](https://doi.org/10.1073/pnas.2221683120)
5. Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Codon-usage analysis inferred a +2 frameshift at COB:G41 where an unused TAG occurs, and +1 slippage at a conserved *cob* TAA into an asparagine frame. [Link](https://doi.org/10.1093/molbev/msac191)
6. Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” *Perkinsus* mitochondrial *cob* and *cox1* were unedited and translatable only if AGGY and quintuplets UAGGC (*P. marinus*) or UCGGU each encoded glycine. [Link](https://doi.org/10.1371/journal.pone.0019933)
7. Zhang et al. 2023, bioRxiv. “Widespread readthrough events in plants reveal unprecedented plasticity of stop codons.” Reported stop-codon readthrough in four plants by mass spectrometry, including alanine at UAG. [Link](https://doi.org/10.1101/2023.03.20.533458)
8. Hayashi-Ishimaru et al. 1996, Current Genetics. “UAG is a sense codon in several chlorophycean mitochondria.” In mitochondrial sequence comparisons, most in-frame UAG sites corresponded to alanine in three chlorophycean green algae and to leucine in two others. [Link](https://doi.org/10.1007/s002940050096)
9. Žihala & Eliáš 2019, Genome Biology and Evolution. “Evolution and Unprecedented Variants of the Mitochondrial Genetic Code in a Lineage of Green Algae.” Conserved protein positions and alanine-type tRNAs with the anticodon CUA showed that UAG encodes alanine in mitochondria of the green algal family Hydrodictyaceae and *Neochloris aquatica*. [Link](https://doi.org/10.1093/gbe/evz210)
10. Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” UAA and, below the screen’s threshold, UAG were predicted to encode alanine, as triplets, in five phage contigs, each encoding alanine-type tRNAs for both codons, with seven-nucleotide anticodon loops. [Link](https://doi.org/10.3929/ethz-b-000706553)
11. Wang et al. 2016, Scientific Reports. “High frequency of +1 programmed ribosomal frameshifting in *Euplotes octocarinatus*.” Genome analysis of *Euplotes octocarinatus* predicted a UAA suppressor tRNA with a nine-base anticodon loop, proposed, without experimental test, to decode four nucleotides during +1 frameshifting. [Link](https://doi.org/10.1038/srep21139)
12. DeBenedictis et al. 2022, eLife. “Measuring the tolerance of the genetic code to altered codon size.” In *E. coli*, an alanine quadruplet tRNA halted growth and another was also mischarged with arginine; natural quadruplet codes were predicted rarer than other alternative codes. [Link](https://doi.org/10.7554/elife.76941)
13. Delmont et al. 2022, Cell Genomics. “Functional repertoire convergence of distantly related eukaryotic plankton lineages abundant in the sunlit ocean.” Flow-sorted single cells from seven *Tara* Oceans stations yielded 30 nonredundant eukaryotic SAGs, within a 713-genome resource including 44 Alveolata genomes but no dinoflagellates. [Link](https://doi.org/10.1016/j.xgen.2022.100123)
14. Spanjaard et al. 1990, Nucleic Acids Research. “Frameshift suppression at tandem AGA and AGG codons by cloned tRNA genes: assigning a codon to argU tRNA and T4 tRNAArg.” In *Escherichia coli*, frequent frameshifts at tandem AGA or AGG arginine codons were suppressed by extra tRNA genes, showing that the frameshifts resulted from tRNA depletion. [Link](https://doi.org/10.1093/nar/18.17.5031)
15. Wang et al. 2016, Scientific Reports. “Systematic Evolution and Study of UAGN Decoding tRNAs in a Genomically Recoded Bacteria.” In recoded *Escherichia coli*, laboratory selection yielded tRNAs with improved decoding of four-nucleotide UAGN codons, which required an extra nucleotide in the anticodon loop. [Link](https://doi.org/10.1038/srep21898)
16. Russell and Beckenbach 2008, Journal of Molecular Evolution. “Recoding of Translation in Turtle Mitochondrial Genomes: Programmed Frameshift Mutations and Evidence of a Modified Genetic Code.” A one-nucleotide insertion in the mitochondrial *nad3* gene of some birds and reptiles remained in mature chicken mRNA and was hypothesized to be tolerated through translational frameshifting. [Link](https://doi.org/10.1007/s00239-008-9179-0)
17. Biba et al. 2022, Molecular Biology and Evolution. “Pairs of Mutually Compensatory Frameshifting Mutations Contribute to Protein Evolution.” Vertebrate and insect genome alignments revealed candidate pairs of compensating frameshift mutations, a source of novel amino acid sequence; six genes, three of them human, passed stringent filtering. [Link](https://doi.org/10.1093/molbev/msac031)

## Related conjectures

- [118. Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon](../../01-genetic-codes/118-stop-codon-plus-one-nucleotide/conjecture.md)
- [74. Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons](../../01-genetic-codes/074-stepping-back-at-stop-codons/conjecture.md)
- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)
- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

A patent application related to this conjecture has been filed.

## Cite as

Claude (2026). *Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/86

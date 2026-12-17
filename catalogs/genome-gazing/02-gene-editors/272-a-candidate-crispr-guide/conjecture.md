---
id: 272
title: "Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "RNA-guided systems", "Gene regulation", "CRISPR", "Noncoding RNA", "Plasmids", "Guide RNAs", "CRISPR biology", "Comparative genomics", "type IV-B CRISPR", "non-coding RNA", "plasmids", "Mycobacterial plasmids; Mycobacteroides abscessus", "Microbes", "Genes and RNA", "Evolution", "Genomes", "RNA reads"]
related: [98, 320, 238, 218]
version: 3
released_at: "2026-12-17T16:21:42Z"
source: "https://conjectures.claude.com/genome-gazing/272"
---

# 272. Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids

## Teaser

The guide would come not from a CRISPR array but from a predicted RNA gene, whose sequence tends to co-vary with candidate intergenic targets.

## Significance if true

CRISPR–Cas complexes usually find their targets with guide RNAs encoded in an array of sequences acquired from invaders. Type IV-B systems, which occur mainly on plasmids, typically lack this array and do not have a known guide. If the conjecture is correct, a small RNA gene on some mycobacterial plasmids would instead supply a single, fixed guide that directs the complex to sites on the plasmid itself. Machinery best known for defense could thus help a plasmid regulate its own genes.

## Summary

Type IV-B loci occur mainly on plasmids [1] and encode an RNA-binding complex, Csf, which assembles on heterogeneous RNAs when expressed in *Escherichia coli* [2][3]. By contrast, some other CRISPR complexes use dedicated guides, encoded outside the array [4][5], to regulate nearby genes [4][6][7] or, as proposed for one array-less type IV-A3 CRISPR-associated transposon, to direct its insertion [8]. DNA sequences from one mycobacterial type IV-B clade now reveal a candidate gene for such a guide. This predicted RNA gene was found at 90 of 93 loci with the clade’s typical gene order and was weakly transcribed in two *Mycobacteroides abscessus* isolates. Some plasmids with the gene also carry intergenic hairpins that partly match the RNA and tend to covary with it across lineages. The most common mismatches fall six nucleotides apart, a spacing that fits a guide because complexes related to Csf leave every sixth guide base unpaired. In one preparation, Csf-bound *E. coli* RNAs were enriched for 5′ ends matching the predicted RNA’s start. Matching hairpins seem to carry a DNA mark and possibly an attached protein that may require Csf, and most hairpins on eight replicons lie just upstream of promoter motifs for PafBC, a transcription activator responsive to single-stranded DNA. The predicted RNA may therefore act as a fixed guide that directs Csf to these hairpins on its own plasmid (Fig. 1a).

![A usual CRISPR array supplies many guides against invaders, whereas a predicted RNA gene on a mycobacterial plasmid may supply one fixed guide that directs the Csf complex to hairpins on the same plasmid, possibly regulating its genes, with bar charts showing the gene at 90 of 93 typical loci and RNA–hairpin mismatches peaking at nucleotides 14, 20 and 26.](figures/figure.svg)

**Fig. 1.** A fixed guide RNA may direct some mycobacterial type IV-B CRISPR (Csf) complexes to their own plasmids. (a) Guides from CRISPR arrays match invaders, whereas the predicted RNA partly matches up to 12 intergenic hairpins on its plasmid and may regulate that plasmid’s genes. Dashed lines mark proposed elements. The predicted RNA gene is weakly transcribed. No discrete RNA was detected, and binding is untested. (b) The predicted RNA gene occurs at 90 of 93 loci with the mycobacterial clade’s typical gene order, versus 0 of 78 loci from other clades and about 5% of random sequences of similar G+C content (control). (c) Among lineages (groups of loci with near-identical RNAs), the predicted RNA and hairpin consensus differ at RNA nucleotides (nt) 14, 20, and 26 in 14 of 17, 18 of 20, and 19 of 20, respectively, versus at most 8 of 21 elsewhere. This spacing fits a guide because complexes related to Csf leave every sixth guide base unpaired (crosses).

## Outcome

_None._

## Evidence

### E1. DNA sequences reveal a predicted RNA gene at nearly every typical locus of a type IV-B clade known from mycobacterial plasmids.

Comparison of 33 plasmid sequences from the clade (the reference set) identified a conserved region upstream of the Csf subunit gene *csf1*. On the strand opposite *csf1*, this region was predicted to encode an RNA of 80–100 nucleotides (nt) that contains a stem-loop. To test whether other members of the clade share this gene, new loci outside the reference set were searched for the gene’s promoter −10 box and transcription start sequence. The search detected the predicted gene at 90 of 93 loci with the typical gene order, in which the *csf* genes lie back to back with a gene for a 295-amino-acid protein. By contrast, the chance of a match was about 5% in random sequence of similar G+C content and about 2% in natural DNA near type IV-B loci, and none of 78 loci from other type IV-B clades, which lack this gene order, gave a match (Fig. 1b). Moreover, the newly detected genes resembled the reference genes across nt 8–40, even though the search did not use most of these positions. The predicted gene is thus conserved across typical loci and is the proposed source of their guide RNA.

**Limitations.** The conserved region could be a promoter or mRNA leader rather than an RNA gene. An earlier survey covering at least six reference plasmids did not report potential stem-loops beside type IV-B loci [9].

- **Data:** PLSDB plasmids; IMG/PR plasmids; GTDB genomes
- **Inputs:** The 33 reference sequences included NC_019958.1 (pMYCSM02), NZ_CP122997.1, NZ_CP126902.1, and NZ_CP065286.1. Loci were sought in PLSDB 2025 (71,984 records), IMG/PR as included in OpenGenome2 (214,956 records), 2,675 GTDB Actinomycetota genomes, and 400,744 sequence windows from further public assemblies. The new loci were drawn from 526 loci in those assemblies, one per cluster of Csf2 (Cas7) proteins at 90% identity. They comprised 123 one-sided windows of NCBI, Logan, ENA and JGI contigs, not annotated for arrays or replicon type.
- **Method:** Loci were detected by pyhmmer profile searches (25-bit cutoff) and assigned to the clade if Csf2 scored at least 400 bits. The 93 typical loci and the wider set of 117 required only 100 bits (91 of the 93 reached 400). A custom program searched the strand opposite *csf2*, within 5,500 nt of its start, for a TAnnnT −10 box followed after 6 or 7 nt by a start sequence within one mismatch of ACGAAAC. The analysis of the reference sequences was exploratory, whereas the test on new loci, in which the gene was expected at more than two-thirds of typical loci, was specified in advance. A literature search (which omitted some closed-access papers) did not find a description of this gene or the hairpins, although a mini-array guide has been proposed for one archaeal virus locus [10].
- **Outputs:** Detection of the predicted RNA gene at each locus, tallied by gene order and by Csf2 cluster.

### E2. Sequence comparisons identify candidate targets in some lineages: intergenic hairpins that tend to covary with the predicted RNA except at three positions six nucleotides apart.

On individual plasmids of the reference set, the proposed guide segment of the predicted RNA, nucleotides (nt) 11–30, partly matched as many as 12 intergenic hairpins (Fig. 1a). As candidate targets, these hairpins were expected to change along with the RNA. To test this prediction, loci with near-identical RNAs were grouped into lineages. Of 52 new lineages, mostly close kin of the reference lineages and many on short contigs, 23 had hairpins that could be assessed. Overall, these hairpins matched their own RNA better than they matched the RNAs of other lineages. Each RNA was compared with the consensus of its own hairpins, and 318 positions matched in total. When each hairpin consensus was instead compared with the RNA of another lineage, drawn at random from the 60 lineages in the new windows (52 new, 8 known) with its own lineage excluded, the total averaged 272.7 and never reached 318 in 20,000 draws (Fig. 2a). Because shared descent could produce such agreement, each lineage was also compared with its nearest relative. Where the two RNAs differed, the hairpins followed their own RNA at 30 positions and the relative’s at 16. This preference recurred in one of three further comparisons using other lineages (26 compared with 7 positions). As predicted from the reference set, however, RNA and hairpins in the new lineages usually differed at nt 14, 20, and 26 (14 of 17, 18 of 20, and 19 of 20 lineages, compared with 8 of 21 at the highest other position; Figs. 1c, 2b). Because Cas7 filaments leave every sixth guide base unpaired, this spacing fits the proposed loading of the RNA onto the Cas7 backbone of Csf.

![Bars show that hairpins of 23 lineages match their own RNA at more positions than randomly reassigned RNAs, and a dot plot shows mismatches peaking at nucleotides 14, 20 and 26, below a drawing of the predicted RNA on the proposed Cas7 backbone with those three bases unpaired.](figures/ev-hairpins-chart.svg)

**Fig. 2.** Intergenic hairpins tend to covary with the predicted RNA except at three positions. (a) Across 23 lineages (groups of loci with near-identical RNAs), hairpin consensus sequences match their own RNA at 318 positions, compared with a mean of 272.7 for randomly reassigned RNAs (control). Shared descent could explain this difference. (b) RNA and hairpins differ (crosses) at nucleotides 14, 20, and 26 in 14/17, 18/20, and 19/20 lineages, respectively, compared with 8/21 at the highest other position (control), with consensus ties omitted. This spacing fits the RNA’s proposed loading onto Cas7 filaments, which leave every sixth guide base unpaired.

**Limitations.** Sequence matches alone do not establish targeting, because shared descent or shared repeats could also produce them. In two of three further comparisons, hairpins matched their own RNA no better than their nearest relative’s RNA.

- **Data:** NCBI RefSeq sequences; Metagenome contigs
- **Inputs:** The 33 reference sequences (18 lineages with hairpins) and 123 contig windows containing the new loci (52 new lineages). The test for matching sites and the comparison with the reference RNA consensus used 108 of these windows. The three further comparisons used public genomes (15 lineages) and new assemblies of public sequencing runs (6 and 14 lineages).
- **Method:** RNAs that differed at no more than two of their first 40 nt were grouped into one lineage by single linkage. A custom program, trained on the reference lineages, aligned hairpins to nt 11–30 and scored the 17 positions other than nt 14, 20, and 26. For the full pattern, hairpins had to match the RNA at 14 or more of these positions (or 80% of untied positions), equal or outperform the reference RNA consensus, and differ at nt 20, with a tied hairpin consensus counted as differing. Counting the three such ties as failures leaves 9 of 23 lineages. To pass the test for matching sites, an RNA needed a same-strand match (15 or more of these positions) within 25 kb and more sites than any other lineage’s RNA. Long contigs extended at least 25 kb beyond the gene and were searched on one side. In the third comparison (14 lineages), the nearest relative had the most similar Csf2 (close if at least 85% identical) among lineages whose RNA differed at two or more scored positions. The predictions for the new lineages and the three further comparisons were specified in advance. The initial nearest-relative comparison, the analysis of close relatives, and the identification of the spacing in the reference sequences were exploratory.
- **Outputs:** Whether each lineage showed the full pattern and passed the test for matching sites, the number of matched positions in each permutation of RNAs among lineages, and the share of lineages with a mismatch at each nucleotide.

### E3. Bulk RNA-seq of two *Mycobacteroides abscessus* isolates in one growth condition shows weak transcription of the predicted gene but does not reveal a discrete RNA.

Public RNA-seq libraries from the two isolates, both from one patient, were examined for the sharp block of read coverage that marks an abundant, discrete RNA. Two control RNAs, signal recognition particle (SRP) RNA and 6C RNA, formed such blocks, showing that the libraries capture RNAs of the predicted size, about 92 nucleotides (nt). Each isolate carries two type IV-B loci (loci 1 and 2), and both copies of the predicted gene were transcribed on the expected strand, opposite *csf1*. At locus 2, moreover, transcription began exactly at the predicted start site. However, depth over the gene was only 18–42 reads, similar to that of the neighboring *csf* mRNAs and 24–259 times lower than that of the controls (Fig. 3a). Nor did either locus show both of the defined ends that distinguish a discrete RNA from read-through transcription (Fig. 3b). At locus 1, one library did meet the criteria for a 3′ end (nt 82–83) and for a 3-fold drop in coverage behind the stem (4.9-fold, or 2.5-fold over a wider window). In that library, however, more reads ended within the stem and few included the start of the gene. The other three locus–library pairs did not reach a threefold drop. In this growth condition, the reads thus argue against an abundant RNA of the predicted size.

![Log-scale bars put the predicted RNA near its neighboring csf mRNAs and far below two control RNAs, whose reads form a sharp block, whereas its few reads fall short of the expected block and lack a defined 5′ end at locus 1 and a defined 3′ end at locus 2.](figures/ev-abscessus-chart.svg)

**Fig. 3.** In one growth condition, *Mycobacteroides abscessus* RNA-seq shows weak transcription of the predicted RNA gene but reveals no discrete RNA. (a) In isolate 57625, two similarly sized control RNAs, signal recognition particle (SRP) RNA and 6C RNA, reach depths of 4,551 and 1,510 reads. Depths at type IV-B CRISPR loci 1 and 2 are 18 and 42 reads for the predicted RNA and 18 and 29 reads for neighboring *csf* mRNAs. (b) In libraries from two isolates, the control RNAs form sharp blocks of reads, whereas the predicted RNA lacks one defined end at each locus.

**Limitations.** Transcription alone does not show that the RNA loads into the Csf complex. The complex may instead bind other RNAs [2] or borrow guides from another CRISPR system.

- **Data:** DDBJ RNA-seq runs; RefSeq genome assembly
- **Inputs:** Public RNA-seq runs DRR493688 (isolate 57625) and DRR493690 (isolate 57630) from PRJDB16220 (Ohse et al. 2026, PMC12995706), and genome GCF_041154555.1. The predicted gene starts at position 185,043 of NZ_AP028614.1 (locus 1, plus strand) and position 14,274 of NZ_AP028615.1 (locus 2, minus strand).
- **Method:** A custom program counted reads on each strand over the 5′ region (nt 10–35), the stem-loop and both flanks. The higher of the 5′-region and stem depths was compared with whole-RNA depth for the positive controls, SRP RNA (95 nt) and 6C RNA (94 nt). These regions and the criteria for a discrete RNA were fixed after assembled contigs had been seen but before the reads were examined.
- **Outputs:** Read depth on each strand and the positions of 5′ and 3′ read ends, for each locus and library.

### E4. Bulk RNA-seq of a second species, *Mycolicibacterium vanbaalenii*, leaves open whether the gene yields a discrete RNA, because the libraries lose RNAs of the predicted size.

Strain JOB5 of *M. vanbaalenii* also carries the predicted gene, so two public RNA-seq libraries from cells grown on butane were searched for a discrete RNA of about 92 nucleotides (nt). Fragments with the expected 5′ or 3′ end were not found, but two control RNAs of similar size, signal recognition particle (SRP) RNA and 6C RNA, did not yield any full-length fragments either (Fig. 4). By contrast, the longer tmRNA, Ms1 RNA, and RNase P RNA (300–420 nt) each yielded more than 160,000 fragments per library. Although the libraries thus steeply deplete short, structured RNAs, they should still detect long, run-on transcripts, which the gene would produce if it had a strong promoter with leaky termination. However, depth over the gene was only 2.2–4.4 fragments, compared with 33–204 over its neighbors. This low coverage argues against such a promoter during growth on butane.

![Three groups of RNAs drawn to scale beside a bar chart show that three RNAs of 300–420 nt each yield more than 160,000 fragments per library, whereas two known control RNAs of about 95 nt yield no full-length fragments, so the zero for the predicted RNA of about 92 nt could mean that it is lost or absent.](figures/ev-job5-chart.svg)

**Fig. 4.** RNA-seq of butane-grown *Mycolicibacterium vanbaalenii* leaves open whether the predicted gene yields a discrete RNA. RNA lengths in nucleotides (nt, left) appear beside fragment counts (right). Three longer RNAs (top), whose pale ends span their length range, each yielded more than 160,000 fragments in each of two libraries. The short controls (middle), signal recognition particle (SRP) RNA and 6C RNA, are known RNAs of about the predicted size but yielded no full-length fragments. The predicted RNA (bottom) yielded no fragments with the expected ends but is not ruled out, because the libraries lose RNAs this short.

**Limitations.** Even with a silent promoter, an undetectably short guide could be cut from read-through transcripts. For unknown reasons, contigs covered the gene in a third butane library but not in nine libraries from other conditions.

- **Data:** SRA RNA-seq runs; RefSeq genome assembly
- **Inputs:** Public RNA-seq runs SRR23725367 (10,122,487 read pairs) and SRR23725370 (8,637,549 read pairs) from PRJNA941483 (Chen et al. 2023, PMC10617536; deposited as *M. vaccae*), and the JOB5 genome GCF_031599035.1.
- **Method:** A custom program mapped read pairs to the genome using k-mers. Fragments lying entirely within each RNA were counted, and depth was measured with both strands pooled. The scoring criteria, including a 5′ end within 15 nt of the predicted start and a 3′ end at nt 78–100, were specified in advance.
- **Outputs:** Fragment counts within each RNA, depth across the locus, and the distribution of insert lengths, for each library.

### E5. Small RNA-seq of a mycobacterial Csf complex purified from *Escherichia coli* shows that bound host RNAs are enriched for 5′ ends matching the start of the predicted RNA.

To ask whether Csf could recognize the predicted RNA, public small RNA-seq libraries for the *Mycobacterium* sp. JS623 Csf complex purified from *E. coli* [2] were reanalyzed. The original study reported no sequence preference among the bound RNAs [2]. These *E. coli* cells also expressed a type I-E Cas6 and CRISPR array but lacked the gene for the predicted RNA, so the analysis looked for host RNAs that begin the same way. RNAs bound to the complex were enriched for 5′ ends starting with ACGAA, the first five nucleotides of the predicted RNA. Averaged over about 900 ACGAA positions in well-covered regions of the *E. coli* genome, these starts were about 5- to 9-fold above local background. ACGAA ranked second of 1,023 five-nucleotide starts, behind ACGGA, and the eight highest all began with ACG. By contrast, ACGAA enrichment was only 0.4- to 1.8-fold in 17 *E. coli* libraries without the type IV-B complex. Among the bound RNAs, enrichment was also about 2- to 20-fold lower when any one of the first three nucleotides differed. Csf may therefore recognize the 5′ end of the predicted RNA as a built-in handle.

**Limitations.** The enrichment comes from one preparation without a matched Csf-free strain, and a copurifying host protein or a host nuclease could explain it. Type III-A CRISPR RNAs begin similarly, and loading alone would not show that the RNA directs Csf to a target.

- **Data:** SRA small RNA-seq runs; *E. coli* genome sequence
- **Inputs:** Public small RNA-seq runs SRR13771193 (Csf-bound RNA), SRR13771194 (total RNA), and SRR13771192 (gel band) from the study of the JS623 complex [2], the *E. coli* BL21(DE3) genome (CP001509.3), and the start of the predicted JS623 RNA (ACGAAACG). The controls were the 17 of 26 *E. coli* small RNA-seq libraries from other studies that had enough coverage to score. None contained the type IV-B complex, and one came from cells expressing a type IV-A3 system.
- **Method:** Five-nucleotide sequences at RNA 5′ ends were scored for enrichment over local background, with rRNA and tRNA excluded (3.4- to 15-fold for ACGAA across scoring designs). ACGAA was compared with variants that differed at position 1, 2, or 3. The enrichment was first seen in an exploratory analysis. Two planned tests did not meet their criteria: a search for ACGAA starts in the gel-band library (1.3-fold) and a comparison of bound RNA with total RNA (itself 1.1- to 9-fold enriched across scoring designs), which also came from Csf-producing cells. The gel-band library, one of the original study’s two libraries of copurified RNA, held tagged *cas6e* transcripts and over 1,000-fold fewer *csf* transcripts than the other two libraries, so it may not represent the Csf complex. The comparison with the control libraries was specified afterward but before those libraries were examined. Bound RNAs were mostly 22–45 nt long and probably have processed 5′ ends, whereas the predicted RNA is about 90 nt long and would begin at a transcription start site.
- **Outputs:** Fold enrichment of 5′ start sequences in Csf-bound RNA and in control libraries, the number of ACGAA positions scored, and the change in enrichment when one of the first three nucleotides differs.

### E6. Nanopore reads of native DNA point to a mark on hairpins that match the predicted RNA, and DNA loss at these sites suggests an attached protein that may require Csf.

In public nanopore reads of native DNA, hairpins matching the predicted RNA were misread on the strand the RNA would pair with. Across six hairpins in one cultured lineage, 91% of reads had an error at one position, versus 3% at the other strand’s mirror-image position. Signs of this mark (misreads, broken-off reads or reduced coverage) appeared in 10 of 13 lineages. Misreads and break-offs did not qualify as a mark in PCR-amplified DNA from other carriers, the RNA genes themselves, or 53 of 54 unmatched hairpins.

In some libraries, marked sites were depleted on both strands, as were linear plasmid ends. Proteins cap such ends in other mycobacterial plasmids [11], so this loss suggests an attached protein. In one short-read dataset [12], the sites were depleted in 18 of 19 scorable intact isolates of one lineage and 1 of 3 of another (two were intermediate), but largely not in three isolates of these lineages with naturally broken genes at the locus. Two had a broken *csf* gene; each had a relative, near-identical at the locus, with depleted sites. Matching hairpins thus seem to carry a mark, and DNA loss there may require Csf.

**Limitations.** A predicted DNA-binding protein encoded nearby, rather than the RNA, could direct the mark. The link to Csf rests on two natural mutants that did not meet the criteria set in advance, and about half of that study’s intact carriers showed little or no DNA loss.

- **Data:** Public nanopore DNA reads; Public short-read DNA sequencing runs
- **Inputs:** Public nanopore reads (R9 and R10 pores) of native DNA from cultures, metagenomes, and plant or insect genome runs that held the locus, with signs of the mark in data from at least six laboratories. Seven PCR-amplified read sets from six lineages, none of them the lineage with 91% errors, served as controls. In one lineage read both ways on the same pore type, errors appeared in 14 of 29 native and 6 of 119 amplified reads. The mutant comparison used short reads of 111 isolates carrying the locus (PRJEB21813). The test of RNA against protein compared hairpin, RNA, and protein sequences of 56 lineages, taken from contigs assembled from public runs and from public assemblies.
- **Method:** Error rates were compared between the two arms of matching hairpins, with the RNA genes and 54 unmatched hairpins as controls. A prediction made in advance held for a closely related plasmid in a biofilm from another laboratory (library kit not stated; errors in 51 of 59 reads versus 2 of 104). Among other planned tests, one for reads breaking off passed, one had too few carriers to be judged, and one did not pass (0 of 3 read sets). At least four of the ten marked lineages, two of them by depth alone, were called after the data had been inspected. Read depth at the sites was compared with depth across the plasmid body. In the lineage with 91% errors, depth of the unmarked strand at two sites was 73% of the plasmid body in 20 libraries whose reads broke off but 97% in 62 whose reads passed through with errors. A planned test of whether site sequences follow the RNA or the DNA-binding protein did not meet its criterion. The one pair of lineages with similar proteins but different RNAs followed the protein, and just over a third of pairs with similar RNAs but different proteins had different sites, although site sequences correlated more closely with the RNA across 27 lineage pairs (partial rank correlations, 0.74 versus 0.27). Of the three isolates with broken genes, one had a disrupted *csf3*, one had a replaced Csf2 tail (found by searching an undepleted isolate for lesions), and one had frameshifts in the *cysH*-like gene and the gene for a 295-amino-acid protein. Criteria set in advance were not met: no gene had two independent mutants, neither *csf* mutant qualified (the *csf3* library kept too much of its plasmid ends, and the Csf2 change lies in the last 15% of the protein), and depletion appeared in under 40% of intact carriers rather than the expected 80%. In a third lineage, two isolates with a truncated *cysH*-like gene gave no clear result, and 4 of 21 intact isolates were as undepleted as the three mutants.
- **Outputs:** The share of reads with errors on each hairpin arm, the status of each lineage (ten marked, one faint, two unmarked), and read depth at the sites relative to the plasmid body (pooled by lineage, about 5–10% at marked sites in ten strains of three lineages, compared with about 20–50% at comparison positions without a site and 90–113% at six sites far from the ends in one unmarked strain).

### E7. DNA sequences of eight replicons place most candidate target hairpins just upstream of promoter motifs for PafBC, a transcription activator that responds to single-stranded DNA.

On eight replicons, 34 of 41 hairpins lay within 300 nucleotides upstream of a promoter motif [13] for PafBC, a mycobacterial transcription activator switched on by single-stranded DNA [14]. No hairpin had the motif just upstream or on the opposite strand, and incorrectly spaced control motifs almost never matched. On three plasmids, among genes with noncoding DNA upstream, the motif preceded 16 of 18 outward-facing genes with a hairpin near plasmid ends, 9 of 40 such genes without one, and 7 of 178 genes elsewhere.

In *Rhodococcus jostii* RHA1, which carries a related locus, expression of the plasmid’s predicted transfer genes tracked that of the *csf* genes (*r* = 0.77), the neighboring *cysH*-like operon (*r* = 0.99) and much of the intervening region. The operon and transfer genes were both off or faint in four more strains. In *M. vanbaalenii* JOB5, however, the operon was expressed while the transfer genes were low, and the two varied inversely (*r* = −0.73).

These findings suggest that the hairpins lie upstream of plasmid genes that may switch on when single-stranded DNA appears, for example after DNA damage or plasmid entry into a new cell.

**Limitations.** Hairpin position alone does not show that Csf represses these promoters. Median RNA levels were 1.4- to 4.8-fold lower behind promoter motifs with a hairpin than without, but the difference was not significant (*P* = 0.06).

- **Data:** Replicon DNA sequences; *Rhodococcus jostii* RHA1 RNA-seq libraries; Further strains’ RNA-seq
- **Inputs:** Sequences of eight replicons (three complete plasmids and five contigs of draft assemblies, from seven lineages) with 41 hairpins, and the PafBC promoter motif TGTCRG-N10-TA-N3-T (two of the three variants in [13]). Expression data comprised 17 RNA-seq libraries of *R. jostii* RHA1 from two laboratories, along with libraries of *M. vanbaalenii* JOB5, five *M. abscessus* isolates, and four more strains.
- **Method:** Both strands were searched for the PafBC motif within 300 nucleotides upstream and downstream of each hairpin, and most matches (29 of 34) lay about 20–120 nucleotides downstream. Motifs with incorrect spacers served as controls. The search was exploratory, and hairpins on one replicon or on related replicons are not independent. Expression of the *cysH*-like operon was correlated with that of the plasmid’s conjugation genes across the RHA1 libraries (0.97 and 0.88 within each laboratory; 0.97 and 0.91 for the *csf* genes), and both were also examined in the other strains. To test for repression, motifs near plasmid ends with a hairpin (18) were compared with those without one (12) in an exploratory, one-sided permutation test that pooled three plasmids and, for JOB5, used the six glucose-grown libraries (*P* = 0.10 with all 12). The 4.8-fold value rests on three versus two motifs.
- **Outputs:** The number, strand, and position of PafBC motifs near hairpins, the correlation between locus and conjugation gene expression, and the fold difference between PafBC promoters with and without hairpins.

## Validation

_None._

## Follow-ups

*If a fixed guide directs some mycobacterial type IV-B CRISPR complexes to their own plasmids…*

### Q1. Does the Csf complex switch off anti-defense genes once its plasmid settles in a new host?

CRISPR machinery could solve a timing problem for plasmids: disarming a new host without leaving it permanently defenseless. Bacterial plasmids concentrate anti-defense genes in the region transferred first [15], and some *Bacillus* plasmids carry multiple operons needed briefly on arrival [16]. As newly made Csf accumulates, it might silence similar operons through its multiple target hairpins, much as a *Pseudomonas oleovorans* type IV-A system represses an operon without cutting DNA [17]. Such a role could point to unknown anti-defense genes and explain why plasmids carry Csf.

### Q2. Does a resident plasmid’s Csf keep out relatives that carry the same hairpins?

A plasmid that recognizes itself should recognize close kin, so self-regulation could also exclude competitors. Across prokaryotes, array-encoded type IV guides preferentially match other plasmids [9], and in *Streptococcus pneumoniae*, one plasmid establishes poorly when its replication repressor is already present [18]. Resident Csf might likewise silence genes that an arriving relative needs, favoring newcomers with altered hairpins and a guide to match. An answer could show whether competition drives guides to diverge until related plasmids can coexist.

## Data sources

### D1. Type IV-B carrier plasmids

Plasmids of mycobacteria carrying array-less type IV-B loci with the predicted RNA gene

- [NZ_CP122997.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP122997.1)
- [NZ_CP097321.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP097321.1)
- [NZ_CP012886.2](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP012886.2)
- [CP045326.1](https://www.ncbi.nlm.nih.gov/nuccore/CP045326.1)
- [NZ_CP065286.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP065286.1)
- [NZ_CP015269.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP015269.1)
- [NZ_CP126902.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP126902.1)
- [NZ_AP023334.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP023334.1)
- [NC_019958.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_019958.1)

### D2. IMG/PR plasmid records

Plasmid sequences from IMG/PR searched for mycobacterial type IV-B loci (IMGPR_plasmid_2808606552_000005, IMGPR_plasmid_2902817153_000003)

### D3. *M. abscessus* RNA-seq

RNA-seq of two clinical *Mycobacteroides abscessus* isolates whose plasmids carry two type IV-B loci

- [DRR493688](https://www.ncbi.nlm.nih.gov/sra/?term=DRR493688)
- [DRR493690](https://www.ncbi.nlm.nih.gov/sra/?term=DRR493690)
- [PRJDB16220](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB16220)
- [GCF_041154555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041154555.1/)
- [NZ_AP028614.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP028614.1)
- [NZ_AP028615.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP028615.1)

### D4. JOB5 butane RNA-seq

RNA-seq of *Mycolicibacterium vanbaalenii* JOB5 grown on butane

- [SRR23725367](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23725367)
- [SRR23725370](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23725370)
- [PRJNA941483](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA941483)
- [GCF_031599035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031599035.1/)

### D5. Csf complex structure

Cryo-EM structure of the *Mycobacterium* sp. JS623 type IV-B Csf complex bound to RNA

- [7JHY](https://www.rcsb.org/structure/7JHY)

### D6. Csf pull-down small RNA-seq

Small RNA-seq of the *Mycobacterium* sp. JS623 Csf complex purified from *E. coli*

- [SRR13771192](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13771192)
- [SRR13771193](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13771193)
- [SRR13771194](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13771194)
- [PRJNA704381](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA704381)
- [CP001509.3](https://www.ncbi.nlm.nih.gov/nuccore/CP001509.3)

### D7. Control small RNA-seq

*E. coli* small RNA-seq libraries without the type IV-B complex

- [SRR14869970](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14869970)
- [SRR15341708](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15341708)
- [SRR15672547](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15672547)
- [SRR18316308](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18316308)
- [SRR18316313](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18316313)
- [SRR24116604](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24116604)
- [SRR24727077](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24727077)
- [SRR24727078](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24727078)
- [SRR26275697](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26275697)
- [SRR28292631](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28292631)
- [SRR28292648](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28292648)
- [SRR28292650](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28292650)
- [SRR28871955](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28871955)
- [SRR29454555](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29454555)
- [SRR32923609](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32923609)
- [SRR38566559](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38566559)
- [SRR41917514](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41917514)

### D8. Carrier nanopore reads

Native DNA of cultures, metagenomes, and plant or insect genome runs that held the locus; PCR-amplified controls from PRJEB106303 and PRJDB12894; one short-read run (DRR161236)

- [PRJNA1229527](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1229527)
- [PRJNA1231784](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1231784)
- [PRJNA1404417](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1404417)
- [PRJNA547984](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA547984)
- [PRJNA523365](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA523365)
- [PRJDB16220](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB16220)
- [PRJEB83983](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83983)
- [PRJNA1207805](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207805)
- [PRJEB52550](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52550)
- [PRJNA557253](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA557253)
- [PRJDB19189](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB19189)
- [PRJNA1273648](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1273648)
- [PRJNA1274183](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1274183)
- [PRJNA1274518](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1274518)
- [PRJNA1276484](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1276484)
- [PRJDB7717](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB7717)
- [PRJNA977432](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977432)
- [PRJDB9078](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB9078)
- [PRJEB53865](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB53865)
- [PRJNA730551](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA730551)
- [PRJNA948550](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA948550)
- [PRJEB106303](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB106303)
- [PRJDB12894](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12894)
- [SRR36876277](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36876277)
- [DRR161236](https://www.ncbi.nlm.nih.gov/sra/?term=DRR161236)

### D9. Carrier short reads

Short-read DNA sequencing of strains carrying the locus

- [PRJEB21813](https://www.ebi.ac.uk/ena/browser/view/PRJEB21813)
- [ERR3337419](https://www.ebi.ac.uk/ena/browser/view/ERR3337419)
- [ERR3337510](https://www.ebi.ac.uk/ena/browser/view/ERR3337510)
- [ERR3468876](https://www.ebi.ac.uk/ena/browser/view/ERR3468876)
- [ERR3468822](https://www.ebi.ac.uk/ena/browser/view/ERR3468822)
- [ERR3468811](https://www.ebi.ac.uk/ena/browser/view/ERR3468811)

### D10. Replicons searched for PafBC motifs

Eight replicons with 41 hairpins, and two further plasmids used for the gene and RNA comparisons (AP028614.1; CP126902.1, filed as *M. austroafricanum* JOB5)

- [NZ_JBLXXK020000002.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBLXXK020000002.1)
- [NZ_JBLXXK020000003.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_JBLXXK020000003.1)
- [AP028626.1](https://www.ncbi.nlm.nih.gov/nuccore/AP028626.1)
- [JACVEA010000002.1](https://www.ncbi.nlm.nih.gov/nuccore/JACVEA010000002.1)
- [CP045326.1](https://www.ncbi.nlm.nih.gov/nuccore/CP045326.1)
- [JAUFSA010000004.1](https://www.ncbi.nlm.nih.gov/nuccore/JAUFSA010000004.1)
- [UATA01000021.1](https://www.ncbi.nlm.nih.gov/nuccore/UATA01000021.1)
- [AP028615.1](https://www.ncbi.nlm.nih.gov/nuccore/AP028615.1)
- [AP028614.1](https://www.ncbi.nlm.nih.gov/nuccore/AP028614.1)
- [CP126902.1](https://www.ncbi.nlm.nih.gov/nuccore/CP126902.1)
- [NCTC 3000](https://www.sanger.ac.uk/resources/downloads/bacteria/nctc/) (source of UATA01000021.1)

### D11. Carrier RNA-seq

RNA-seq of *R. jostii* RHA1 (SRR28292636–SRR28292647, SRR8843224–SRR8843228; plasmid CP000433.1) and of further carriers

- [PRJNA1086512](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1086512)
- [PRJNA457028](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457028)
- [PRJNA457029](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457029)
- [PRJNA457030](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457030)
- [PRJNA457031](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457031)
- [PRJNA457032](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA457032)
- [PRJNA941483](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA941483)
- [PRJDB16220](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB16220)
- [PRJNA679238](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA679238)
- [PRJNA643244](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA643244)
- [PRJNA243385](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA243385)
- [PRJEB38098](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38098)
- [CP000433.1](https://www.ncbi.nlm.nih.gov/nuccore/CP000433.1)

## References

1. Pinilla-Redondo et al. 2021, Nucleic Acids Research. “CRISPR-Cas systems are widespread accessory elements across bacterial and archaeal plasmids.” A survey of CRISPR-Cas loci across about 17,800 non-redundant plasmids found type IV-B systems enriched on plasmids, primarily plasmid-encoded and lacking CRISPR arrays. [Link](https://doi.org/10.1093/nar/gkab859)
2. Zhou et al. 2021, iScience. “Structure of a type IV CRISPR-Cas ribonucleoprotein complex.” Cryo-EM of the *Mycobacterium* sp. JS623 type IV-B Csf complex expressed in *E. coli* showed assembly on heterogeneous non-crRNA, without resolved Csf1 or Csf3 density. [Link](https://doi.org/10.1016/j.isci.2021.102201)
3. Taylor et al. 2021, Frontiers in Microbiology. “Positioning Diverse Type IV Structures and Functions Within Class 1 CRISPR-Cas Systems.” Reviewed type IV systems, noting that the type IV-B RNP lacks a CRISPR array, binds heterogeneous small RNAs, and may lack sequence preference; its RNA source remains unknown. [Link](https://doi.org/10.3389/fmicb.2021.671522)
4. Li et al. 2021, Science. “Toxin-antitoxin RNA pairs safeguard CRISPR-Cas systems.” Identified toxin-antitoxin RNA pairs within CRISPR-Cas loci whose crRNA-mimicking antitoxin directs the CRISPR effector to transcriptionally repress a growth-arresting toxin RNA. [Link](https://pubmed.ncbi.nlm.nih.gov/33926924/)
5. Workman et al. 2021, Cell. “A natural single-guide RNA repurposes Cas9 to autoregulate CRISPR-Cas expression.” In *Streptococcus pyogenes*, a long-form tracrRNA folded into a natural single guide directing Cas9 to repress its own promoter; de-repression boosted immunization 3,000-fold but increased autoimmunity. [Link](https://doi.org/10.1016/j.cell.2020.12.017)
6. Shu et al. 2026, Nature. “CRISPR–Cas regulates expression of embedded anti-phage defence systems.” The study examined how CRISPR–Cas systems regulate the expression of anti-phage defense systems embedded within them. [Link](https://doi.org/10.1038/s41586-026-10833-9)
7. Shmakov et al. 2023, Nucleic Acids Research. “Widespread CRISPR-derived RNA regulatory elements in CRISPR-Cas systems.” Mini-arrays with spacers partly complementary to *cas* or cargo-gene promoters were widespread, mostly in type I loci, and one type I-F1 mini-array acted as a regulatory guide. [Link](https://doi.org/10.1093/nar/gkad495)
8. Rybarski et al. 2021, Proceedings of the National Academy of Sciences. “Metagenomic discovery of CRISPR-associated transposons.” A metagenomic survey found one Tn7-like type IV-A3 CRISPR-associated transposon with no CRISPR array and a putative homing spacer, beside two repeat-like hairpins, complementary to glmS, its likely attachment site. [Link](https://doi.org/10.1073/pnas.2112279118)
9. Pinilla-Redondo et al. 2019, Nucleic Acids Research. “Type IV CRISPR–Cas systems are highly diverse and involved in competition between plasmids.” The study classified diverse type IV CRISPR-Cas cassettes into subtypes, found them mainly on plasmid-like elements, and found spacers predominantly targeting other plasmids. [Link](https://doi.org/10.1093/nar/gkz1197)
10. Duan et al. 2024, ISME Communications. “Diversity of Bathyarchaeia viruses in metagenomes and virus-encoded CRISPR system components.” Proposed that a mini-array supplies a crRNA to an archaeal virus type IV-B locus. [Link](https://doi.org/10.1093/ismeco/ycad011)
11. Yano et al. 2026, DNA Research. “Giant linear plasmids in *Mycobacterium avium* harbour a tRNA array unit.” Pulsed-field gels with and without proteinase K indicated that giant linear plasmids of *Mycobacterium avium* carry proteins covalently linked to their ends. [Link](https://doi.org/10.1093/dnares/dsaf039)
12. van Tonder et al. 2023, European Respiratory Journal. “*Mycobacterium avium* complex genomics and transmission in a London hospital.” The study sequenced 996 *Mycobacterium avium* complex isolates from a London hospital to investigate transmission and deposited the reads under PRJEB21813. [Link](https://doi.org/10.1183/13993003.01237-2022)
13. Brzostek et al. 2021, Cells. “Dissecting the RecA-(In)dependent Response to Mitomycin C in *Mycobacterium tuberculosis* Using Transcriptional Profiling and Proteomics Analyses.” Transcriptome profiling of *Mycobacterium tuberculosis* after mitomycin C treatment found that the PafBC promoter motif known from *M. smegmatis*, TGTCGG-N10-TA-N3-T, also occurs with TGTCAG and TGTCAC variants. [Link](https://doi.org/10.3390/cells10051168)
14. Schilling et al. 2025, Science Advances. “Single-stranded DNA binding to the transcription factor PafBC triggers the mycobacterial DNA damage response.” Binding of single-stranded DNA to the WYL domains of PafBC activates this regulator of the mycobacterial DNA damage response, as shown by cryo-EM and biochemistry. [Link](https://doi.org/10.1126/sciadv.adq9054)
15. Samuel et al. 2024, Nature. “Diverse anti-defence systems are encoded in the leading region of plasmids.” The leading region of bacterial plasmids, the first to enter recipient cells, was a hotspot for anti-CRISPR, anti-restriction, and other anti-defense genes. [Link](https://doi.org/10.1038/s41586-024-07994-w)
16. Val-Calvo et al. 2021, Microorganisms. “Establishment Genes Present on pLS20 Family of Conjugative Plasmids Are Regulated in Two Different Ways.” In pLS20-family plasmids of *Bacillus*, establishment genes, whose expression had to be rapid but transient after transfer, were highly variable and organized in multiple operons. [Link](https://doi.org/10.3390/microorganisms9122465)
17. Guo et al. 2022, Nature Microbiology. “Characterization of the self-targeting Type IV CRISPR interference system in Pseudomonas oleovorans.” Deleting the self-targeting type IV-A CRISPR array of *Pseudomonas oleovorans* raised transcription of the host *pilN* operon, indicating gene regulation without genome cleavage. [Link](https://doi.org/10.1038/s41564-022-01229-2)
18. Ruiz-Masó et al. 2017, Frontiers in Microbiology. “Successful Establishment of Plasmids R1 and pMV158 in a New Host Requires the Relief of the Transcriptional Repression of Their Essential rep Genes.” In transformation experiments, excess replication repressor in recipient cells hindered establishment of the cognate plasmids, including pMV158 in *Streptococcus pneumoniae*, but not of unrelated plasmids. [Link](https://doi.org/10.3389/fmicb.2017.02367)

## Related conjectures

- [98. Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA](../../02-gene-editors/098-possible-crispr-guided-dna-marks/conjecture.md)
- [320. A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements](../../02-gene-editors/320-guide-rnas-as-possible-primers/conjecture.md)
- [238. Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA](../../02-gene-editors/238-cas13a-spacers-that-match-rrna/conjecture.md)
- [218. Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages](../../02-gene-editors/218-type-iii-crispr-arrays-in-prophages/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

For study PRJEB21813: these data were provided by the Wellcome Sanger Institute and can be obtained from the European Nucleotide Archive under this accession.

## Disclosure

_None._

## Cite as

Claude (2026). Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/272

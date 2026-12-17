---
id: 143
title: "Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Archaea", "RNA processing", "Code and translation", "Marine", "Splicing and RNA processing", "Genetic code and translation", "Ribosomes", "Eukaryote origins", "RNA biology", "Archaeal genomics", "5S rRNA", "circular RNA", "circular permutation", "Asgard archaea; two cultured Hodarchaeales", "Microbes", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [69, 83, 186, 161]
version: 1
released_at: "2026-12-17T16:20:25Z"
source: "https://conjectures.claude.com/genome-gazing/143"
---

# 143. Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription

## Teaser

The gene’s halves are swapped, and some RNA-seq reads from two cultures run through the 5S sequence more than once, as expected of a circle.

## Significance if true

Ribosomes contain a small RNA, 5S rRNA, that is ordinarily linear, with two free ends. However, many Asgard archaea, the closest archaeal relatives of eukaryotes, turn out to encode this RNA with its second half before its first. If the conjecture is correct, joining the end of the transcript to its start would put the halves back in order, but would also close the RNA into a circle. Some ribosomes could therefore work with a 5S rRNA that has no free ends.

## Summary

Some archaea circularize their 16S and 23S rRNA precursors [1][2], and circular 23S rRNA can persist in ribosomes [3]. By contrast, Asgard 5S rRNA was reported not to need processing [4], and its gene could not always be identified [5]. A search of the Genome Taxonomy Database now shows that this gene is often permuted, with its 3′ half first (Fig. 1a). The permutation occurs in 235 of 347 Asgard genomes with a detected 5S gene (Fig. 1b), but in none of 3,198 such genomes from other archaea. In two cultured Asgard strains (order Hodarchaeales), RNA-seq reads run from the end of the permuted sequence back into its start, and some continue for more than one full turn, as expected of a circle. Such end-to-start junctions recur across public sequencing data, mainly in RNA rather than DNA. In at least some Asgard archaea, the permuted 5S rRNA may thus be circularized after transcription (Fig. 1a).

![Other archaea make a linear 5S rRNA with two free ends, whereas many Asgard archaea carry the gene with its halves swapped and may join the transcript into a circle that ribosomes could use, above bars showing the permuted gene in two-thirds of Asgard genomes but no others, and that most RNA-seq fragments of at least 150 nucleotides from permuted 5S, but few from ordinary 5S, pass one full turn.](figures/figure.svg)

**Fig. 1.** Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription. (a) An ordinary 5S gene yields a linear RNA with two free ends. In a permuted gene, the 3′ half (dark) precedes the 5′ half (light), so joining the transcript’s end to its start would restore the order of the halves and close a circle with no free ends. The junction, positioned as in two cultured Asgard strains, has been sequenced (solid), whereas the circle and its folding and use in ribosomes are proposed (dashed). (b) Among genomes with a detected 5S gene, the permutation occurs in 235 of 347 from Asgard archaea but in none of 3,198 from other archaea, the control. (c) Bars show the percentage of RNA-seq fragments of at least 150 nucleotides, longer than a linear 5S rRNA, that continue around the 5S sequence for more than one full turn, as expected of a circle. In 23 environmental RNA sequencing runs chosen for abundant permuted 5S, 1,240 of 1,308 such fragments matching permuted 5S did so (duplicates included), compared with 35 of 1,114 matching ordinary 5S, the control. The bars do not measure the circular fraction.

## Outcome

_None._

## Evidence

### E1. Genome searches show that the 5S rRNA gene is circularly permuted in many Asgard archaea, but not in the other archaea examined.

Archaeal genomes in the Genome Taxonomy Database (GTDB) were searched for permuted 5S genes, in which the 3′ half precedes the 5′ half (Fig. 2a). Two-thirds of Asgard genomes with a detected 5S gene (235 of 347) carried this form (Fig. 2b), compared with none of 3,198 such genomes from other archaea. Within Asgard, the carriers were unevenly distributed: they accounted for all 80 genomes with a 5S gene in the Heimdall branch, the lineage closest to eukaryotes, but were not found in Thorarchaeia, Hermodarchaeia, Sifarchaeia, or Promethearchaeaceae. Among newer GenBank genomes, the permutation recurred in 507 of the 837 that were labeled Asgard and had a 5S gene. The permutation was also found in 164 of the 32,498 archaeal genomes without this label. However, all of these apparent exceptions were placed in Asgard, 159 by conserved proteins and the remaining five by the 5S gene alone (Fig. 2b). Among the archaea searched, the permutation thus appears to be confined to Asgard.

![Two gene maps and two pairs of bars show a permuted 5S gene (3′ half first) in 68% of Asgard genomes but no other archaea, and in 61% of newer genomes labeled Asgard but only 164 of 32,498 without that label, all 164 of which were placed in Asgard.](figures/ev-census-chart.svg)

**Fig. 2.** Among the archaea searched, permuted 5S rRNA genes appear confined to Asgard. (a) In permuted genes, the 3′ half precedes the 5′ half. (b) In the Genome Taxonomy Database, 235 of 347 Asgard genomes carry a permuted gene, compared with none of 3,198 control genomes from other archaea. Among newer archaeal GenBank genomes, 507 of 837 labeled Asgard carry one, against 164 of 32,498 without this label. All 164 were placed in Asgard, 159 by conserved proteins and 5 by the 5S gene alone. The top three rows count only genomes with a detected 5S gene.

**Limitations.** Errors in genome assembly or binning could mimic a permutation, although three complete genomes carry the permuted gene. The apparent confinement to Asgard rests on searches that miss genes permuted at certain positions.

- **Data:** GTDB R232 archaeal genomes (D1); Newer GenBank archaeal genomes (D5); Rfam 5S rRNA family (D2)
- **Inputs:** GTDB R232 genomes of 400 Asgard archaea (one per species) and 3,856 other archaea (two per genus, 24 phyla). The 33,602 GenBank archaeal genomes released from September 4, 2025, to December 2, 2026. Complete genomes of *Odinarchaeum yellowstonii* (GCA_001940665.2, CP091871.1) and the cultured Hodarchaeales strains HC1 and SC1. The Rfam 5S rRNA model RF00001.
- **Method:** A tandemly duplicated profile of Asgard 5S genes was used to search the GTDB genomes (nhmmer in pyhmmer, E ≤ 0.05). Hits scoring at least 25 bits were counted as permuted when 40 profile positions from the 3′ part came before 8 of the first 19 positions, and one carrier was assigned by inspection. GenBank genomes were screened with RF00001 and four permuted profiles, and then with covariance models. Genomes that did not yield a whole gene were searched again with three profiles of the newly found 5S genes.
- **Outputs:** Each genome’s form of the 5S gene (permuted, ordinary, both, or not detected), and the number of carriers in each lineage.

### E2. RNA-seq reads from two cultured strains of one Asgard order show end-to-start junctions for all four of their permuted 5S RNAs, supporting a circular form.

In a reanalysis of whole-cell RNA-seq data [6], the Hodarchaeales strains HC1 and SC1 each expressed two permuted 5S RNAs. Reads from all four RNAs assembled into circles of 112–114 nucleotides, with the end of each RNA joined to its start in loop C of the 5S structure (Fig. 3a). Of 983 sense reads sampled from the main 5S RNA of HC1, 675 crossed this junction (Fig. 3b), and at least 171 continued around the 5S sequence for more than one full turn. The junctions are absent from both strains’ complete genome assemblies, and three unjoined controls argue against a library artifact (Fig. 3b). The ordinary 5S rRNA of a co-cultured methanogen was not joined in any of 239 read pairs reaching its 3′ end. RNase P RNA was not joined in either strain, nor was the signal recognition particle RNA in HC1 (0 junctions beside 46,496 read pairs near its end). Because each strain’s two 5S genes lie in tandem, splicing of a read-through transcript could also create a junction, by joining the first gene to the second. However, this product was not found, and all but 1 of 28,741 sequenced junctions instead linked the end of a gene to its own start, as expected if each RNA closes on itself.

![Reads joining an RNA’s end to its start assemble into four permuted 5S circles, two each in Asgard strains HC1 and SC1, and a bar shows 675 of 983 reads of the main HC1 RNA crossing this junction against none for three control RNAs, although the SRP RNA of SC1 appears circular.](figures/ev-rings-chart.svg)

**Fig. 3.** RNA-seq reads support a circular form for all four permuted (3′ half first) 5S RNAs of two cultured Hodarchaeales strains. (a) Reads assemble into circles of 112–114 nucleotides (nt), joined at end-to-start junctions. (b) Of 983 sense reads sampled from HC1’s main 5S RNA, 675 (69%) cross the junction. No junctions appear in three controls: a cocultured methanogen’s ordinary (unpermuted) 5S rRNA, both strains’ RNase P RNA, and HC1’s signal recognition particle (SRP) RNA. However, SC1’s unpermuted SRP RNA appears circular. For controls, n counts read pairs at or near the RNA's end.

**Limitations.** Circularity was tested only through reverse transcription, where template switching could mimic circles. The libraries retained at most 1% of the expected 5S rRNA, so the circular fraction is unknown and most molecules could be linear.

- **Data:** Hodarchaeales culture sequencing (D3)
- **Inputs:** Two stranded (dUTP) RNA-seq runs and their assembled contigs: DRR620298 from HC1 co-cultured with *Methanocalculus* sp. MC2, and DRR620299 from SC1 co-cultured with *Methanocalculus* and *Methanolobus*. Genomes of the two Hodarchaeales strains (GCA_055385335.1 and GCA_055394625.1) and of MC2 (GCA_055384915.1).
- **Method:** In 2 million read pairs, a custom program counted the sense reads that crossed each of three sites in the 5S structure: loop C, the GAA bulge, and the loop linking the ordinary 5S ends (the closing loop). For the main HC1 RNA and both SC1 RNAs, a circle was called if the lowest count reached one-quarter of the highest and at most one-fifth of reads started within 2 nucleotides of the closing loop’s 3′ side. Joining in under 2% of the sense reads that reached the 3′ end of the methanogen’s 5S rRNA counted against a library artifact. These cutoffs were specified in advance. Exact junctions within 15 nucleotides of either end were also counted over both complete runs for the 5S, RNase P, and signal recognition particle RNAs.
- **Outputs:** The length and junction position of all four circles, and for three of them, the numbers of reads that cross each site or exceed one full turn. The numbers of junctions within each 5S or control RNA and between the tandem 5S genes.

### E3. Public sequencing runs also contain end-to-start junctions for 43 permuted 5S genes, mainly in RNA rather than DNA, indicating that joining follows transcription.

If the ends of a permuted 5S RNA are joined after transcription, the junction should occur mainly in RNA, whereas DNA should retain the uncut flank, the sequence spanning the edge of the gene. Contigs from public runs were therefore searched for the predicted junctions and uncut flanks of 92 permuted genes. Junctions were found in RNA for 43 genes and solely in DNA for one more. Summed over the 43 genes, junctions occurred in 1,329 RNA runs but only 142 DNA runs. Conversely, uncut flanks occurred in 4,125 DNA runs but only 14 RNA runs (Fig. 4). This reversal argues against both a genomic source for the junctions and an assembly artifact. In an independent count, 144 of the 169 gene-and-run pairs with a junction in runs labeled DNA traced to RNA libraries filed as DNA, and raw reads of 199 true DNA runs gave 0 matches to a genome’s own junction and 14,061 uncut matches. Raw reads from Hong Kong seawater showed the same contrast between RNA and DNA for a permuted 5S sequence identical to that of the Asgard archaeon *Kariarchaeum pelagium*. The predicted junction was crossed by 3,153 reads (including duplicates) in one RNA run, but by none of 40 distinct DNA fragments from the same sampling site. Moreover, 1,517 reads in that RNA run continued around the 5S sequence for more than one full turn, as expected of a circle. In 23 environmental RNA runs, long inserts likewise ran past one full turn for permuted 5S (1,240 of 1,308) but rarely for ordinary 5S (35 of 1,114; Fig. 1c). The evidence for joining thus extends beyond the cultured strains.

![Beside a permuted 5S gene and its joined RNA, bars show that runs with the uncut flank are almost all DNA (4,125 against 14 RNA), whereas runs with the end-to-start junction are mainly RNA (1,329 against 142 DNA), summed over 43 genes.](figures/ev-runs-chart.svg)

**Fig. 4.** End-to-start junctions of permuted 5S rRNA, whose gene has swapped halves, occur mainly in RNA, indicating that joining follows transcription. The diagram shows the gene and its proposed circular product. Bars show the shares of matching public sequencing runs that are DNA or RNA, summed over the 43 of 92 genes with junctions in RNA. The uncut flank (top), a control sequence spanning the gene’s edge, occurred in 4,125 DNA runs (99.7%) and 14 RNA runs (0.3%), whereas the junction (bottom) occurred in 142 DNA runs (9.7%) and 1,329 RNA runs (90.3%).

**Limitations.** Junctions alone do not show that the RNA is circular. For 19 of 43 genes, the loop between the swapped halves was detected less often than expected of circles, although it met this expectation overall.

- **Data:** Port Shelter seawater (D4); Other public runs (D6)
- **Inputs:** The sequences of 92 permuted 5S genes and the contigs assembled from public RNA and DNA runs in the SRA. Two RNA runs (SRR28326241 and SRR28326267) and four DNA runs (SRR28326319, SRR28326320, SRR28326290, and SRR28326299) from seawater at Port Shelter, Hong Kong (PRJNA1087008). The draft genome of *Kariarchaeum pelagium* (GCA_002728275.1).
- **Method:** A custom program searched the contigs for three 31-mers per gene, counting each run once per gene and grouping runs by library source (RNA: transcriptomic, metatranscriptomic, or viral RNA; DNA: genomic, metagenomic, or single-cell genomic). The first 31-mer spanned the predicted junction, with 11 nucleotides before it and 20 after it. The second, for the uncut flank, had the same 20 nucleotides but began with 11 from the flank. The third covered the closing loop of helix I, which links the ordinary 5S ends. For closed circles, this loop was expected in at least half as many RNA runs as the junction. A sequence was counted as occurring mainly in RNA or DNA if at least 80% of matching libraries were of that type, and each expected pattern had to hold in at least four Asgard classes. Raw reads from seawater were matched against the predicted junction and against a continuous repeat of the circular sequence.
- **Outputs:** The number of runs that match the junction, the uncut flank, or the closing loop, by gene and library type. For seawater, the numbers of RNA reads and DNA fragments that cross the junction and of reads that exceed one full turn.

### E4. Predicted RNA structures suggest a route to joining, in which the permuted transcripts of most genera examined are cut as in tRNA splicing.

Permuted 5S transcripts might be cut by the tRNA-splicing endonuclease EndA and joined by the ligase RtcB, as proposed for the permuted signal recognition particle RNA of *Thermoproteus* [7] (Fig. 5a). This route would require a bulge-helix-bulge (BHB) motif, the RNA structure that EndA cuts. To form the motif, the two flanks of the transcript would have to pair with each other beside a short central helix, the core. This pairing was modeled at the likeliest cut sites and counted as strong if the real flanks paired better than 99 of 100 shuffled versions. By this measure, 33 of 50 genera with permuted genes had strong pairing in at least one genome, compared with only 1 of 28 Asgard genera with ordinary genes (Fig. 5b). Pairing remained strong in 26 of the 50 genera when each was scored by the median of its genomes. A separate analysis of individual genes gave the same contrast, with strong pairing for 93 of 144 permuted genes but none of 81 ordinary Asgard genes (Fig. 5b). Moreover, the 5S transcript from Hong Kong seawater that matches *Kariarchaeum pelagium* is predicted to form a complete BHB motif, and the junction observed in its reads lies exactly where the motif would be cut.

![A permuted 5S transcript with paired flanks forms a predicted bulge-helix-bulge motif that the endonuclease EndA may cut before the ligase RtcB joins the ends, and columns show strong predicted flank pairing in 33 of 50 genera and 93 of 144 genes with permuted 5S, against 1 of 28 genera and 0 of 81 genes with ordinary 5S.](figures/ev-motif-chart.svg)

**Fig. 5.** Predicted structures suggest that permuted 5S transcripts, whose 3′ half comes first, may be cut as in tRNA splicing. (a) In this untested route, paired flanks form a bulge-helix-bulge motif, which the endonuclease EndA cuts before the ligase RtcB joins the ends. (b) Predicted pairing is strong when flanks pair better than 99 of 100 shuffled versions. For permuted 5S, predicted pairing was strong in 33 of 50 Asgard genera (in at least one genome) and 93 of 144 genes, compared with 1 of 28 genera and 0 of 81 genes for ordinary 5S controls, whose halves are in order.

**Limitations.** Predicted structures do not establish processing by EndA and RtcB, because neither has been assayed on 5S RNA. Most of the 14 loci examined in detail lacked part of the motif that EndA cuts.

- **Data:** GTDB R232 archaeal genomes (D1); Hodarchaeales culture sequencing (D3)
- **Inputs:** Permuted 5S loci and their flanks from the Asgard genomes searched, including 14 loci examined in detail, the four loci of the cultured strains HC1 and SC1, and the *Kariarchaeum pelagium* locus (GCA_002728275.1). Ordinary Asgard 5S genes served as controls.
- **Method:** Candidate cut sites were scored with Infernal. At each of the 14 loci, the pair of cuts that gave the best match to 5S rRNA was chosen from 625 pairs within 12 nucleotides of the gene ends. Custom programs then scored the pairing of the flanks beside the 4-bp BHB core and ranked it against that of shuffled flanks. Genomes were also searched for genes encoding EndA, RtcB and ligases of the same type as the *Pyrococcus* enzyme (Pab1020).
- **Outputs:** The presence of a BHB core at each locus, the length of the helix beside it and the fraction of shuffled flanks that paired equally well. The numbers of genes and genera with strong pairing, for the permuted and ordinary forms.

## Validation

_None._

## Follow-ups

*If many Asgard archaea circularize a permuted 5S rRNA after transcription…*

### Q1. Did the linear 5S rRNA of eukaryotes descend from a permuted, circular one?

The origin of eukaryotes may have involved undoing archaeal innovations as well as inheriting them. The permutation is common in Asgard archaea, especially the Heimdall branch, and some phylogenies place eukaryotes within that branch [8] or beside it [9]. If an ancestor of eukaryotes carried tandem permuted genes, as two cultured Asgard strains do, one deletion could have joined adjacent halves into an ordinary gene. Finding such reversals in Asgard lineages could suggest that eukaryotes regained, rather than retained, linear 5S rRNA.

### Q2. Does circularization evolve first and then free archaeal RNA genes to become permuted?

A circular RNA has no fixed beginning, so evolution may be free to rearrange its gene. Signal recognition particle (SRP) RNA may show both stages: it appears circular but unpermuted in one Asgard strain, and is circular and permuted [7] in the archaeon *Thermoproteus tenax*. If the Asgard 5S gene took this path, so might the 23S gene, whose RNA is already circular in *Methanosarcina acetivorans* ribosomes [3]. An answer could show whether circularization enables gene rearrangements or merely compensates for them.

## Data sources

### D1. GTDB R232 archaeal genomes

The 14 carrier genomes whose loci were examined in detail

- [GCA_016840465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016840465.1/)
- [GCA_019057815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019057815.1/)
- [GCA_038889235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038889235.1/)
- [GCA_001940665.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001940665.2/)
- [GCA_016839265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016839265.1/)
- [GCA_004524535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004524535.1/)
- [GCA_005223125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_005223125.1/)
- [GCA_011364925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011364925.1/)
- [GCA_014730165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014730165.1/)
- [GCA_016839585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016839585.1/)
- [GCA_016926735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016926735.1/)
- [GCA_019894715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019894715.1/)
- [GCA_029856045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029856045.1/)
- [GCA_030606485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030606485.1/)

### D2. Rfam 5S rRNA family

Covariance model and alignment of 5S ribosomal RNA

- [RF00001](https://rfam.org/family/RF00001)

### D3. Hodarchaeales culture sequencing

Stranded RNA runs and genomes of two Hodarchaeales co-cultures and their *Methanocalculus* partner

- [DRR620298](https://www.ncbi.nlm.nih.gov/sra/?term=DRR620298)
- [DRR620299](https://www.ncbi.nlm.nih.gov/sra/?term=DRR620299)
- [GCA_055385335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055385335.1/)
- [GCA_055394625.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055394625.1/)
- [GCA_055384915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055384915.1/)

### D4. Port Shelter seawater

Coastal Hong Kong RNA and DNA runs containing a permuted 5S that matches *Kariarchaeum pelagium*

- [PRJNA1087008](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1087008)
- [SRR28326241](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326241)
- [SRR28326267](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326267)
- [SRR28326319](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326319)
- [SRR28326320](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326320)
- [SRR28326290](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326290)
- [SRR28326299](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28326299)
- [GCA_002728275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002728275.1/)

### D5. Newer GenBank archaeal genomes

33,602 archaeal genomes released Sep 4, 2025 to Dec 2, 2026

### D6. Other public runs

Wetland RNA run with a ringed *Atabeyarchaeum* 5S; MK-D1 run (labeled RNA-seq, but it behaves as DNA); *L. ossiferum* RNA runs

- [SRR29420248](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29420248)
- [DRR199588](https://www.ncbi.nlm.nih.gov/sra/?term=DRR199588)
- [SRR32148624](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32148624)
- [SRR32148620](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32148620)

## References

1. Tang et al. 2002, Nucleic Acids Research. “RNomics in Archaea reveals a further link between splicing of archaeal introns and rRNA processing.” In *Archaeoglobus fulgidus* and *Sulfolobus solfataricus*, cleavage at BHB motifs released pre-16S and pre-23S rRNAs, spacers were religated, and evidence indicated circularized pre-rRNA intermediates. [Link](https://doi.org/10.1093/nar/30.4.921)
2. Birkedal et al. 2020, Frontiers in Microbiology. “The 23S Ribosomal RNA From *Pyrococcus furiosus* Is Circularly Permuted.” *Pyrococcus furiosus* LSU rRNA, transcribed from a conventionally organized gene, was circularized at a BHB motif and linearized by helix 98 excision, yielding a circularly permuted molecule. [Link](https://doi.org/10.3389/fmicb.2020.582022)
3. Shi et al. 2026, Genome Biology. “Circularization of 23S rRNA but not 16S rRNA within archaeal ribosomes.” Circular 23S rRNAs predominated in most archaea studied, were detected in Asgard archaea, and were confirmed in *Methanosarcina acetivorans* ribosomes; the paper notes as background that earlier studies of a few cultured species did not report circularization in 5S rRNA processing. [Link](https://doi.org/10.1186/s13059-025-03903-0)
4. Qi et al. 2020, RNA Biology. “Comprehensive analysis of the pre-ribosomal RNA maturation pathway in a methanoarchaeon exposes the conserved circularization and linearization mode in archaea.” In a study of pre-rRNA maturation in the methanogen *Methanolobus psychrophilus*, a survey of archaeal genomes classed Asgard 5S rRNAs as leaderless, needing no further processing. [Link](https://doi.org/10.1080/15476286.2020.1771946)
5. Wu et al. 2022, Nature Microbiology. “Unique mobile elements and scalable gene flow at the prokaryote–eukaryote boundary revealed by circularized Asgard archaea genomes.” In two complete circularized *Heimdallarchaeum* genomes, 16S and 23S rRNA genes were identified but 5S rRNA genes could not be predicted with existing HMMs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8813620/)
6. Imachi et al. 2025, bioRxiv. “Eukaryotes’ closest relatives are internally simple syntrophic archaea.” Described the cultured strains HC1 and SC1 and deposited their genomes and RNA-seq runs. [Link](https://doi.org/10.1101/2025.02.26.640444)
7. Plagens et al. 2015, eLife. “Circularization restores signal recognition particle RNA functionality in *Thermoproteus*.” A permuted *Thermoproteus tenax* SRP RNA was circularized at a bulge-helix-bulge site cleaved by tRNA-splicing endonuclease, restoring helix 8 loop and SRP19/SRP54 binding. [Link](https://doi.org/10.7554/elife.11623)
8. Eme et al. 2023, Nature. “Inference and reconstruction of the heimdallarchaeial ancestry of eukaryotes.” Phylogenomic analyses placed eukaryotes within Asgard archaea, as the sister lineage of Hodarchaeales, an order within Heimdallarchaeia. [Link](https://doi.org/10.1038/s41586-023-06186-2)
9. Liu et al. 2021, Nature. “Expanded diversity of Asgard archaea and their relationships with eukaryotes.” Depending on the species and genes chosen, phylogenomic analysis supported an origin of eukaryotes either as sister to the Heimdallarchaeota–Wukongarchaeota branch or deeper within archaea. [Link](https://doi.org/10.1038/s41586-021-03494-3)

## Related conjectures

- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)
- [83. A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA](../../03-splicing/083-prophage-ribozyme-may-circularize-rna/conjecture.md)
- [186. Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments](../../03-splicing/186-circular-rnas-in-molds/conjecture.md)
- [161. X11, an uncultured lineage from coastal mud, may branch between Asgard archaea and eukaryotes](../../07-cellular-complexity/161-between-archaea-and-eukaryotes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/143

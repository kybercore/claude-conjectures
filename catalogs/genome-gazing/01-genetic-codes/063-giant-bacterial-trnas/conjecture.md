---
id: 63
title: "Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Soil", "Genetic code and translation", "tRNA", "RNA biology", "Microbial genomics", "Aminoacyl-tRNA synthetase", "Bacteria of 11 phyla, mostly Actinomycetota", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "RNA reads", "Protein databases"]
related: [81, 180, 200, 29]
version: 3
released_at: "2026-12-17T16:19:28Z"
source: "https://conjectures.claude.com/genome-gazing/63"
---

# 63. Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases

## Teaser

Transfer RNA, a molecule common to all life, would have a previously unrecognized form in some bacteria.

## Significance if true

Transfer RNAs (tRNAs) are charged with amino acids by aminoacyl-tRNA synthetases and normally fold into a compact cloverleaf. If the conjecture is correct, some bacteria would have a family of tRNAs in which a single loop, the D loop, is longer than an entire ordinary tRNA. These giant tRNAs would usually be encoded near an extra synthetase, which could charge some of them with a distinct, perhaps nonstandard, amino acid. The family would be a previously unrecognized form of tRNA.

## Summary

Earlier studies showed that noncanonical tRNAs can have stems of unusual length [1] or be charged by a dedicated aminoacyl-tRNA synthetase [2][3], sometimes encoded by the adjacent gene [4]. The new finding here is that genomes from 11 bacterial phyla encode giant tRNAs, in which an insert extends the D loop from about 8 nucleotides to more than 100 (as many as 329; Fig. 1a). Most of the giant tRNAs sampled resemble one another outside the insert, and public RNA reads show that some are transcribed whole. This study also found that giant tRNA genes have distinctive neighbors. When the anticodon matches the threonine codon ACA or the proline codon CCA, a small nearby gene is often enriched in that codon. Overall, however, the more common neighbor is an extra copy of a synthetase gene, mainly of leucine or arginine type. In one sample, an extra copy lay near 78 of 117 giant tRNA genes but near only 236 of 4,842 control genes. Most bacterial giant tRNAs may thus form one family, usually encoded near such an extra synthetase (Fig. 1a, b).

![An ordinary tRNA stands beside one with a giant D loop, part of a proposed family and encoded near an extra synthetase that may charge it, above bars showing such a synthetase near 67% of giant tRNA genes against 5% of control genes, and 985 RNA reads that retain the insert against none that skip it.](figures/figure.svg)

**Fig. 1.** Most bacterial giant tRNAs, whose D loop is extended by an insert, may form one family, usually encoded near an extra aminoacyl-tRNA synthetase (a copy additional to the housekeeping enzyme). (a) An ordinary tRNA, charged by its synthetase, is compared with a giant tRNA (found in 11 bacterial phyla), which the extra synthetase may charge with a distinct amino acid. Beads represent nucleotides (nt), with the shortest giant loop shown unfolded. Solid lines mark observations, and dashed lines mark proposals. The possible family comprises 56 of 73 sampled giant tRNAs, which cluster at 80% identity when inserts and anticodons are excluded (similar cores). (b) An extra synthetase gene lies near 78 of 117 giant tRNA genes (67%) but near only 236 of 4,842 control genes (5%). (c) Bars count RNA reads, from relatives of the host bacteria, that cross an insert end at eight giant tRNA loci. All 985 reads retain the insert and none skip it, although later splicing remains possible.

## Outcome

_None._

## Evidence

### E1. Genomes from 11 bacterial phyla encode tRNAs with giant D loops, and most of those sampled appear to form one family.

Searches of 198,656 genomes found 339 tRNA genes with a long insert in the D loop. In these giant tRNAs, the loop spans 104–329 nucleotides, compared with about 8 in ordinary tRNAs (Fig. 1a). Despite the insert, the annotation program tRNAscan-SE recognized most such genes as full-length tRNAs (124 of 163 tested). The insert appears to fold back on itself, because the first and last thirds of the loop were predicted to form an average of 19.1 base pairs with each other, compared with 8.7 in shuffled sequences. A folded insert could be a self-splicing intron, like the group II intron in the D loop of one bacterial tRNA [5]. However, none of the 339 inserts matched Rfam models of group I or II introns, and none showed the group I core that was detected in all six control introns. To test whether giant tRNAs are related to one another, a separate sample of 73 was compared after removal of the inserts and anticodons. Of these tRNAs, 56 formed a single cluster at 80% identity (Fig. 1a). Most members of this putative family (49 of 56) had an acceptor stem like that of tRNA-Arg (arginine type).

**Limitations.** The search itself partly explains the apparent family, because it selected genes by shared motifs. Another annotation program, ARAGORN, recognized none as full tRNAs at default settings; they may be tRNA-like domains in other noncoding RNAs [6].

- **Data:** Bacterial genome assemblies; GTDB release 232 (D1)
- **Inputs:** The 339 loci (332 distinct D loops) came from 274 of the 198,656 genomes. A strict search found 222 of these loci, a relaxed search found 110, and a search starting from codon-crowded genes found 7. Six D-loop group I introns served as controls. The 163 genes tested with tRNAscan-SE came from a separate scan of the Genome Taxonomy Database (GTDB r232), which found 186 loci in 11 phyla. The sample of 73 was drawn from up to six genomes per anticodon, and the search without the acceptor motif covered 149,403 GTDB genomes.
- **Method:** Hits were discarded if they contained ambiguous bases, tandem tRNA genes, or repeats, and tRNAscan-SE was run in bacterial mode. ViennaRNA 2.7.2 was used to fold each D stem and loop, with dinucleotide shuffles as controls. To detect introns, inserts were screened for the group I core and compared with Rfam models RF00028 and RF00029 (cmscan, E ≤ 0.01). The tRNA bodies, without insert and anticodon, were matched to their closest ordinary tRNA. Clustering was blinded and used 52 body positions, and the 90% criterion was specified in advance. The search without the acceptor motif required stricter base pairing.
- **Outputs:** Each gene’s D-loop length, predicted base pairing, and intron matches; its acceptor type and closest ordinary tRNA; and the size and sequence identity of each cluster.

### E2. Public RNA reads show that some giant tRNA genes are transcribed into whole molecules that retain the D-loop insert.

Transcription was tested in public RNA libraries, where giant tRNA sequences matched reads from relatives of their bacterial hosts. RNA was enriched over both flanking sequence and a DNA control at 30 of 186 giant tRNA loci but at only 14 of 5,223 nearby control sites (Fig. 2a). Stronger evidence came from two studies whose libraries preserve RNA ends. In the first, which sequenced small RNA from soil and rhizosphere, all 235 reads that matched giant tRNAs came from the sense strand. Moreover, 29 of these reads began exactly at the tRNA’s first nucleotide, whereas at most two began at any other position within ten nucleotides. In the second study, 19 Nanopore cDNA reads from soil each spanned an entire giant tRNA, including the insert (Fig. 2a). Splicing was tested separately, with reads that cross an insert boundary at eight expressed loci from seven genera. Such reads would skip the insert if the RNA were spliced, but all 985 retained it (Figs. 1c, 2b). Nearly all crossed only the 3′ boundary, but in another count at seven loci, all 267 distinct fragments that began within the tRNA’s first 11 nucleotides, where a splice would show, also retained the insert.

![Two bar charts with a gene map and two tRNA cloverleaves show enriched RNA at 16% of giant tRNA genes against 0.3% of nearby control sites, 19 Nanopore reads spanning a whole giant tRNA, and 985 reads that retain the D-loop insert against none that skip it.](figures/ev-rna-chart.svg)

**Fig. 2.** Some giant tRNA genes are transcribed whole, including the insert that enlarges the D loop. (a) RNA was enriched over both flanking sequence and a control from DNA libraries at 30 of 186 giant tRNA genes (16%) but at only 14 of 5,223 nearby control sites (0.3%). Separately, 19 Nanopore cDNA reads each spanned an entire giant tRNA. (b) At eight expressed loci, all 985 reads crossing a boundary between the insert and the rest of the tRNA retained the insert. None showed the spliced form (dashed outline), although later splicing remains possible.

**Limitations.** Insert-retaining molecules could be precursors that are later spliced or cleaved. Expression is poorly supported for giant tRNAs matching codons favored by neighboring genes: only one appeared enriched, and two cultured hosts instead showed transcriptional read-through.

- **Data:** GTDB release 232 (D1); Sequence Read Archive RNA; SRA Nanopore cDNA (D4)
- **Inputs:** 186 GTDB r232 loci, 5,223 control sites from the same regions, and RNA libraries from the Sequence Read Archive, including 17 studies with expressed loci. Small-RNA reads came from SRP505385 (74 runs, 50-nucleotide reads) and SRP508967 (14 runs). Nanopore cDNA reads came from SRP493328 (39 runs, 11.4 Gb), and *Burkholderia* RNA-seq reads came from SRP486040 (4 of 18 runs). Reads for an ACA-matching tRNA came from ERP136688, and those for the second cultured host came from SRP517774.
- **Method:** Reads were retrieved by k-mer search and mapped with a custom program. For the boundary count, runs were chosen because they held at least 40% of an insert’s 31-nucleotide words. A locus counted as expressed if its insert had at least 20 reads and five times the median depth of its flanks. An end counted as exact if at least five reads started within one nucleotide of the predicted position, at five times the local mean. A read crossed a boundary if it had 12 nucleotides on each side, and it skipped the insert if it had a gap of at least 60 nucleotides. These criteria were specified in advance. Both mates of a pair were counted, and at least 90% of boundary-crossing reads were expected to retain the insert. The separate test of enrichment counted the libraries that contained insert or flank k-mers. Its DNA control was post hoc, as was the choice of small-RNA and Nanopore libraries.
- **Outputs:** Read depths over inserts and flanks, read start positions, and counts of reads that retain or skip the insert, by locus and study; and the length and 3′ sequence of each whole Nanopore read.

### E3. Gene neighborhoods show that most giant tRNAs are encoded near an aminoacyl-tRNA synthetase, usually an extra copy and mainly of leucine or arginine type.

In the Genome Taxonomy Database, 84% of giant tRNA genes lay within 8 kb of a synthetase gene, compared with 11% of ordinary tRNA genes (Fig. 3a). Although many loci come from close relatives, this association persisted when each genus was counted once (78% of giant vs. 10% of ordinary tRNA genes, *P* = 5 × 10⁻⁵). In a separate sample, the nearby synthetase was usually an extra copy, encoded in addition to the housekeeping enzyme (Fig. 1b). Such a copy lay near 78 of 117 giant tRNA genes but near only 236 of 4,842 control genes. Both associations were reproduced for giant tRNAs with an arginine-type acceptor stem in recently released genomes. In these genomes, most classified synthetases within 3 kb of a giant tRNA were of leucine or arginine type (38 of 42, compared with 47 of 113 near ordinary tRNAs; Fig. 3b). Because some extra synthetases of archaea charge tRNA poorly or not at all [3], the extra copies in bacteria were compared with their housekeeping counterparts. The copies examined (leucine, arginine, and aspartate types) retained the catalytic motifs but differed in the pocket that selects the amino acid side chain. These enzymes might recognize a different amino acid, as suggested for other synthetase-like proteins with altered pockets [7].

![Under small gene maps, and beside cloverleaves of a giant tRNA with its enlarged D loop and an ordinary tRNA, two bar charts show a synthetase gene within 8 kb of 84% of giant tRNA genes against 11% of ordinary ones, and leucine or arginine type for 90% of classified synthetases within 3 kb of giant tRNAs against 42% near ordinary ones.](figures/ev-synthetase-chart.svg)

**Fig. 3.** Most giant tRNAs, which have extended D loops, are encoded near aminoacyl-tRNA synthetases, mainly of leucine (Leu) or arginine (Arg) type. Ordinary tRNAs lack this extension and serve as the control. (a) A synthetase gene, whether housekeeping or an extra copy, lay within 8 kb of 152 of 181 giant tRNA genes (84%), versus 531 of 4,755 ordinary tRNA genes (11%). (b) In recently released genomes, 38 of 42 classified synthetases (90%) encoded within 3 kb of giant tRNAs were of Leu or Arg type, versus 47 of 113 (42%) near ordinary tRNAs.

**Limitations.** Giant tRNAs and extra synthetases could simply share genomic islands without forming dedicated pairs. Similar giant tRNAs in distant hosts lay near the same synthetase type no more often than expected by chance.

- **Data:** GTDB release 232 (D1); Bacterial genome assemblies
- **Inputs:** 150,179 GTDB r232 genomes. The count by locus used 181 giant and 4,755 ordinary tRNA genes. The count by genus used nearly the same loci (186, in 145 genomes of 40 genera) and 3,587 ordinary tRNA genes from those genomes. Genomes released since September 2025 supplied 1,803 ordinary tRNA genes and 72 groups of giant tRNAs (sequence clusters under 95% identical to the older loci compared). The pocket comparison used 42 extra synthetases from a separate 339-locus set (22 LeuRS-like, 14 ArgRS-like, and 6 AspRS-like) and 40 housekeeping copies from the same genomes. The distant-host test used 175 of the 186 loci and loci from the recent genomes, with a synthetase within 3 kb.
- **Method:** The 186 loci were found with a custom program that required paired stems, a D loop of 60–450 nucleotides, and two motifs, xCRYYYR in the acceptor stem and RYSGG/TTCRA in the T arm. Protein genes within 8 kb were called with pyrodigal and searched with pyhmmer against 15 Pfam models of class I and II synthetases, at gathering cutoffs. The count by genus included any synthetase and used one locus per genus and 20,000 resamplings, with criteria specified in advance (at least twofold enrichment, *P* below 0.001). The control for genomic context used only giant and ordinary tRNAs beside mobile-element or enzyme genes and counted extra synthetases within 8 kb. Catalytic and pocket residues were numbered as in *Escherichia coli*.
- **Outputs:** The synthetase domains within 8 kb of each locus and the Pfam domains of its neighbors, the proportion of tRNA genes near a synthetase in each genus, and the catalytic and pocket residues of each extra synthetase.

### E4. Codon counts show that giant tRNAs matching the threonine codon ACA or proline codon CCA are often encoded beside small genes crowded with that codon.

Small genes beside giant tRNAs were scored for crowding, the repeated use of the tRNA’s cognate codon in preference to its synonyms. A crowded gene was found for 12 of 58 pairs of genus and anticodon, compared with 2.15 expected when anticodons were permuted (*P* = 2 × 10⁻⁴). The CCA-matching anticodon UGG accounted for 8 of these 12, but crowding still exceeded chance without it (4 of 46 pairs, *P* = 0.0016). The association recurred in recently released genomes, where similar giant tRNAs were counted as one group. CCA-crowded genes, nearly all from one protein family, flanked only giant tRNAs that match CCA (7 of 10 groups, compared with 0 of 62 others; Fig. 4). In a search of both strands, ACA-crowded genes likewise flanked only giant tRNAs that match ACA (8 of 16 groups, compared with 0 of 56 others; Fig. 4). In these genes, 83 of the 99 threonine codons were ACA, although this codon is rare in their hosts (0.2–3.8% of threonine codons). In bacteria, however, a sense codon does not always specify its ordinary amino acid [8][9][10], and ACA itself is predicted to encode aspartate in certain Acidimicrobiales [11]. One untested hypothesis is that a giant tRNA, possibly charged by an extra synthetase, reads the crowded codons of its neighboring gene as a distinct, perhaps nonstandard, amino acid.

![Beside a drawing of a giant tRNA whose anticodon matches the ACA codon repeated in the neighboring gene, bars show that ACA-crowded genes flank 8 of 16 ACA-matching giant tRNA groups and none of 56 others, and CCA-crowded genes flank 7 of 10 CCA-matching groups and none of 62 others.](figures/ev-codon-chart.svg)

**Fig. 4.** In recently released bacterial genomes, small genes crowded with ACA or CCA (repeatedly using that codon over its synonyms) flanked only matching giant tRNAs, which have enlarged D loops. At left, an anticodon matches a neighboring gene’s illustrative codons, although whether the tRNA reads them is untested. At right, bars show the percentage of groups (clusters of similar giant tRNAs) encoded beside crowded genes. ACA-crowded genes, sought on both strands, flanked 8 of 16 matching groups and 0 of 56 controls (groups with other anticodons). CCA-crowded genes flanked 7 of 10 matching groups and 0 of 62 controls.

**Limitations.** Crowded codons may specify their ordinary amino acid, because homologs of a few crowded genes favor threonine at ACA sites. Giant tRNAs beside crowded genes often lacked nearby synthetase genes and were barely detected as RNA.

- **Data:** GTDB release 232 (D1); Bacterial genome assemblies
- **Inputs:** 58 genus–anticodon pairs from 186 GTDB r232 loci. Genomes released since September 2025 supplied 72 groups (sequence clusters). Homolog alignments and codon counts in enzyme genes used subsets of a separate 339-locus set.
- **Method:** At one locus per genus–anticodon pair (the first by accession), the tRNA’s strand was scanned within 1.7 kb for ATG-initiated reading frames of 50–260 codons. Such a frame counted as crowded if the cognate codon occurred at least five times, made up at least 60% of synonymous codons, and exceeded its genomic usage (binomial *P* below 10⁻⁵). Anticodons were permuted 10,000 times among the pairs, with preset thresholds of *P* below 0.001 overall and below 0.05 without UGG. The crowding rule for the 72 groups was also specified in advance. Of the two other counts of ACA-matching loci, the first excluded loci found through crowded genes, and the second covered both strands of GTDB genomes. The search of both strands for ACA-crowded genes in recent genomes was exploratory.
- **Outputs:** The presence, position and cognate codon usage of crowded genes in each genus–anticodon pair, and the amino acids that align with the crowded codons in homologs.

## Validation

_None._

## Follow-ups

*If most bacterial giant tRNAs form one family, usually encoded near extra synthetases…*

### Q1. Do giant tRNA loci also encode pathways that make new amino acids for the extra synthetases?

Only 22 amino acids are known in natural genetic codes, and giant tRNAs could point to more. The extra synthetases examined have altered substrate pockets that might accept modified leucine or arginine from enzymes encoded nearby. A precedent exists: a gene cluster from the archaeon *Methanosarcina acetivorans* encodes pyrrolysine’s tRNA, synthetase, and biosynthetic enzymes [12], whereas one from *Streptomyces viridifaciens* pairs a synthetase with tRNA-dependent antibiotic production [13] using ordinary serine. Enzymes that recur with each pocket type could reveal new building blocks for proteins or natural products.

### Q2. Do the extra synthetases recognize the giant D loop, leaving the anticodon free to change?

The genetic code can evolve when a tRNA changes its anticodon but keeps its amino acid. Ordinary relatives of the extra synthetases already read the D-loop corner: the *Thermus thermophilus* arginine enzyme also recognizes an anticodon base [14], but the *Escherichia coli* leucine enzyme does not rely on the anticodon [15]. The extra copies might depend mainly on the giant loop, much as a hairpin grafted onto tRNA recruited an engineered synthetase [16] in *E. coli*. Such recognition could explain how one tRNA family acquired different anticodons.

## Data sources

### D1. GTDB release 232

Representative genomes, mostly bacterial, scanned for giant-D-loop tRNA genes (150,179 genomes)

### D2. NCBI genome assemblies

Example locus in a *Bradyrhizobium* genome (positions 2,208,352–2,208,591, of which RefSeq annotates only the 3′ part, as a 69-nt tRNA-Thr)

- [GCF_045571485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_045571485.1/)
- [NZ_CP120701.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP120701.1)

### D3. SRA small-RNA library

Ligated small RNA of soil, rhizosphere and roots, used for tRNA ends

- [SRP505385](https://www.ncbi.nlm.nih.gov/sra/?term=SRP505385)
- [SRP508967](https://www.ncbi.nlm.nih.gov/sra/?term=SRP508967)

### D4. SRA Nanopore cDNA

Poly(A)-tailed Nanopore cDNA of soil RNA, used for whole reads

- [SRP493328](https://www.ncbi.nlm.nih.gov/sra/?term=SRP493328)

### D5. SRA RNA-seq studies

Public RNA libraries with reads over giant tRNA inserts, including *Burkholderia*

- [SRP525529](https://www.ncbi.nlm.nih.gov/sra/?term=SRP525529)
- [SRP600861](https://www.ncbi.nlm.nih.gov/sra/?term=SRP600861)
- [SRP674277](https://www.ncbi.nlm.nih.gov/sra/?term=SRP674277)
- [SRP431478](https://www.ncbi.nlm.nih.gov/sra/?term=SRP431478)
- [SRP588845](https://www.ncbi.nlm.nih.gov/sra/?term=SRP588845)
- [SRP649411](https://www.ncbi.nlm.nih.gov/sra/?term=SRP649411)
- [ERP138903](https://www.ncbi.nlm.nih.gov/sra/?term=ERP138903)
- [SRP486354](https://www.ncbi.nlm.nih.gov/sra/?term=SRP486354)
- [SRP555986](https://www.ncbi.nlm.nih.gov/sra/?term=SRP555986)
- [SRP570275](https://www.ncbi.nlm.nih.gov/sra/?term=SRP570275)
- [SRP574707](https://www.ncbi.nlm.nih.gov/sra/?term=SRP574707)
- [SRP586438](https://www.ncbi.nlm.nih.gov/sra/?term=SRP586438)
- [SRP554639](https://www.ncbi.nlm.nih.gov/sra/?term=SRP554639)
- [SRP645343](https://www.ncbi.nlm.nih.gov/sra/?term=SRP645343)
- [SRP125939](https://www.ncbi.nlm.nih.gov/sra/?term=SRP125939)
- [SRP716934](https://www.ncbi.nlm.nih.gov/sra/?term=SRP716934)
- [SRP486040](https://www.ncbi.nlm.nih.gov/sra/?term=SRP486040)
- [ERP136688](https://www.ncbi.nlm.nih.gov/sra/?term=ERP136688)
- [SRP517774](https://www.ncbi.nlm.nih.gov/sra/?term=SRP517774)

### D6. Pfam and Rfam

Synthetase domain HMMs and intron covariance models

- [RF00028](https://rfam.org/family/RF00028)
- [RF00029](https://rfam.org/family/RF00029)

## References

1. Mukai et al. 2016, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Metagenomic searches found tRNAs with 8/4 and 9/3 acceptor/T-stem structures, some acting as suppressors in *Escherichia coli* inserting serine, alanine, or cysteine. [Link](https://doi.org/10.1093/nar/gkw898)
2. Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” Reviewed that a dedicated CysRS* charged SelC* tRNA-Cys, and that allo-tRNAs in *E. coli* were charged with Ser or Ala per identity elements, or not charged. [Link](https://doi.org/10.3389/fmicb.2020.596914)
3. Krahn et al. 2022, Frontiers in Physiology. “Diversification of aminoacyl-tRNA synthetase activities via genomic duplication.” Reviewed noncanonical synthetase–tRNA pairs: *Streptomyces* ProRSx charging Ala-anticodon tRNA-ProA with Pro, and *Desulfobacterales* CysRS* charging SelC* to insert Cys at UGA. Also reviewed second archaeal LeuRS copies that aminoacylate poorly (*Halobacteria* LeuRS2) or not at all (*Sulfolobaceae* LeuRS-I). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9437257/)
4. Srinivasan et al. 2002, Science. “Pyrrolysine Encoded by UAG in Archaea: Charging of a UAG-Decoding Specialized tRNA.” In *Methanosarcina barkeri*, *pylT* encoded a CUA-anticodon tRNA reported as charged with lysine (later shown to be pyrrolysine) by the class II synthetase encoded by the adjacent *pylS*, a dedicated pair decoding UAG as pyrrolysine. [Link](https://doi.org/10.1126/science.1069588)
5. Nakagawa et al. 2026, mSystems. “Group I introns in tRNA genes of Patescibacteria.” Among tRNA introns in 4,934 complete bacterial genomes, group II introns occurred at six loci, one of them in a D loop. [Link](https://doi.org/10.1128/msystems.01536-25)
6. Rogers et al. 2012, PLoS ONE. “A Pseudo-tRNA Modulates Antibiotic Resistance in *Bacillus cereus*.” A non-translational *Bacillus cereus* pseudo-tRNA, transcribed within larger iron-regulated RNAs, was proposed to act as a regulatory RNA affecting antibiotic resistance and oxidative-stress genes. [Link](https://doi.org/10.1371/journal.pone.0041248)
7. Mukai et al. 2022, Frontiers in Genetics. “Indirect Routes to Aminoacyl-tRNA: The Diversity of Prokaryotic Cysteine Encoding Systems.” SepRS-like proteins from Thermoplasmata archaea and putative Deltaproteobacteria carried altered Sep-binding pocket motifs, suggesting they may aminoacylate tRNA with an amino acid other than Sep. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8762117/)
8. Mukai et al. 2016, Angewandte Chemie International Edition. “Facile Recoding of Selenocysteine in Nature.” Metabolic labeling or mass spectrometry confirmed that *Aeromonas salmonicida* used a tRNA(Sec) to insert selenocysteine at the cysteine codon UGU. [Link](https://doi.org/10.1002/anie.201511657)
9. Shulgina and Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Predicted from genomes and tRNA identity elements that some bacteria read the arginine codon CGG as tryptophan. [Link](https://doi.org/10.7554/eLife.71402)
10. Kim et al. 2026, preprint. “Sense-to-sense changes in bacterial genetic codes: Experimental validation by cell-free translation and native-host proteomics.” Natural bacterial tRNAs read CGG as tryptophan in *E. coli* cell-free translation, where *E. coli*'s own synthetases sufficed, and *Anaerococcus prevotii* proteomics found tryptophan at six CGG codons and arginine at none. [Link](https://doi.org/10.64898/2026.11.10.764470)
11. Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” In a clade of uncultivated Acidimicrobiales, ACA was predicted to encode aspartate, with a tRNA(UGU) lacking a threonine identity element and no dedicated AspRS found. [Link](https://doi.org/10.1099/mgen.0.001896)
12. Longstaff et al. 2007, Proceedings of the National Academy of Sciences. “A natural genetic code expansion cassette enables transmissible biosynthesis and genetic encoding of pyrrolysine.” A five-gene cluster from *Methanosarcina acetivorans* encoding a tRNA, its synthetase, and three biosynthetic proteins enabled *Escherichia coli* to make pyrrolysine and insert it at UAG codons. [Link](https://doi.org/10.1073/pnas.0610294104)
13. Garg et al. 2008, Proceedings of the National Academy of Sciences. “Investigations of valanimycin biosynthesis: Elucidation of the role of seryl-tRNA.” The valanimycin gene cluster of *Streptomyces viridifaciens* encoded a seryl-tRNA synthetase and an enzyme that transferred serine from tRNA to an intermediate in the antibiotic’s synthesis. [Link](https://doi.org/10.1073/pnas.0708957105)
14. Shimada et al. 2001, Proceedings of the National Academy of Sciences. “Structural and mutational studies of the recognition of the arginine tRNA-specific major identity element, A20, by arginyl-tRNA synthetase.” Structural and mutational work on *Thermus thermophilus* arginyl-tRNA synthetase examined recognition of A20, a base at the tRNA’s outside corner that, with the middle anticodon base, identifies arginine tRNA. [Link](https://doi.org/10.1073/pnas.231267998)
15. Asahara et al. 1993, Journal of Molecular Biology. “Recognition Nucleotides of Escherichia coli tRNALeu and Its Elements Facilitating Discrimination from tRNASer and tRNATyr.” *Escherichia coli* leucyl-tRNA synthetase distinguished its tRNA by A73, the A14 region, and tertiary elements, including the location of G18G19 in the D loop, but not by the anticodon. [Link](https://doi.org/10.1006/jmbi.1993.1277)
16. Mukai 2020, International Journal of Molecular Sciences. “Rational Design of Aptamer-Tagged tRNAs.” In *Escherichia coli*, a moderate-affinity hairpin aptamer on the variable arm of engineered tRNAs recruited histidyl-tRNA synthetase variants fused to the matching protein domain. [Link](https://doi.org/10.3390/ijms21207793)

## Related conjectures

- [81. A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons](../../01-genetic-codes/081-stop-codon-recoding/conjecture.md)
- [180. The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria](../../01-genetic-codes/180-cysteate-and-the-genetic-code/conjecture.md)
- [200. Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin](../../01-genetic-codes/200-viral-trnas-with-an-extra-hairpin/conjecture.md)
- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/63

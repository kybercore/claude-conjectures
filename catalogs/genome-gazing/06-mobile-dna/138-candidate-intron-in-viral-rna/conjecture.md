---
id: 138
title: "A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Eukaryotic viruses", "Fungi", "RNA processing", "Mobile elements", "RNA-guided systems", "CRISPR", "Splicing and RNA processing", "Mobile genetic elements", "Ribozymes", "Introns and inteins", "RNA viruses", "RNA biology", "Virology", "group I intron", "hypovirus", "subviral RNA", "Button mushroom, spruce-root fungus, hypoviruses", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads"]
related: [150, 316, 85, 187]
version: 3
released_at: "2026-12-17T16:20:20Z"
source: "https://conjectures.claude.com/genome-gazing/138"
---

# 138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome

## Teaser

ORFan3 was not found in mushroom DNA but is joined to viral RNA at 141 different sites, two-thirds of which follow its predicted target sequence.

## Significance if true

Group I introns are catalytic RNAs that splice themselves out of transcripts and can insert into other RNAs by reverse splicing, yet they are thought to be inherited only as DNA. If the conjecture is correct, ORFan3, an RNA found in the button mushroom, would be an exception. Lacking a DNA copy, this intron would persist by inserting into the genome of an RNA virus and being replicated with it. RNA genomes, like DNA genomes, could thus harbor mobile introns.

## Summary

ORFan3 was found fused to hypovirus AbV2 (a fusion interpreted as alternative splicing [1]) and was described as possibly subgenomic [2]. RNA fusions can also arise by reverse splicing, in which a group I intron inserts at a site that base-pairs with its guide sequence [3][4]. Sequence comparisons now show that part of ORFan3 resembles such an intron, with a predicted guide that targets G-C-U. In public RNA-seq reads, ORFan3 is joined to AbV2 at 141 sites, of which 67% directly follow this triplet, compared with 1.7% by chance (Fig. 1a, b). Unlike a conventional intron, however, ORFan3 was not found in mushroom genomic reads. Instead, the joined molecules appear to be copied as RNA, because the minus strands made during viral replication also contain junctions, most of them between a related RNA from spruce roots and its hypovirus (Fig. 1c). ORFan3 may thus be a group I intron that exists only as RNA and is replicated within the AbV2 genome (Fig. 1a).

![A typical group I intron is inherited in host DNA, whereas ORFan3, not found in mushroom DNA, is proposed to insert after GCU in hypovirus RNA and be copied with it, and bars show that 67% of its viral junction sites follow GCU against 1.7% by chance and that nearly all minus-strand junctions with a flank long enough to place are with the hypovirus.](figures/figure.svg)

**Fig. 1.** Button mushroom ORFan3 may be an RNA-only group I intron replicated within the hypovirus AbV2. (a) Typical group I introns are inherited as DNA, are transcribed and spliced out, and can insert into RNAs by reverse splicing where their guide sequence base-pairs. ORFan3, which has a predicted intron fold and was not found in sampled mushroom DNA reads, may insert into AbV2 RNA and be copied with it. Solid outlines mark observed features, including each junction (seen separately) where ORFan3 meets another sequence, whereas dashes mark proposed or undetected features. RNA folds are generic. (b) Of 141 AbV2 sites joined to ORFan3, 94 (67%) directly follow GCU, the predicted guide’s target, compared with 1.7% expected by chance from sequence composition. (c) On minus strands, the complementary RNAs made during viral replication, 21 ORFan3 junctions mapped to AbV2 and 1 did not. For a related RNA in spruce roots, 1,388 minus-strand junctions mapped to its hypovirus and 7 did not (ends too short to place are left out).

## Outcome

_None._

## Evidence

### E1. Covariance-model searches show that part of ORFan3 resembles a group I intron in sequence and predicted structure.

The 1,954-nucleotide ORFan3 RNA was compared with the Rfam covariance model of group I introns, which scores conserved base pairing as well as sequence. The model matched nucleotides 136–597 of ORFan3 (E-value below 10⁻¹²) but did not match any of 100 shuffled sequences. If the predicted structure is conserved, its paired bases should also change together during evolution. When ORFan3 and 30 relatives were aligned without regard to pairing, 14 of the 40 base pairs in the predicted core did covary in this way, one of them marginally (Fig. 2). Together, these results support a group I fold. Ribozymes with this fold, unlike the self-cleaving ribozymes known in hypoviruses and some other RNA viruses [5][6], can catalyze the kind of splicing proposed for ORFan3.

![Diagram of the predicted ORFan3 core RNA structure shows a group I intron fold, with 14 covarying base pairs spread across helices P3, P5, P6a, P6b, P7 and P8.](figures/ev-fold-chart.svg)

**Fig. 2.** The predicted core of ORFan3 resembles a group I intron. The diagram shows helices P3 to P9 as predicted by the Rfam group I model. Of the 40 boxed core pairs, 14 covary across ORFan3 and its relatives, one of them marginally. P9 was not tested for covariation. Dots mark G·U pairs, and arrows follow the strand from 5′ to 3′. Dashed circles stand for regions not drawn, and P2 and P2.1 are omitted.

**Limitations.** Predicted structure alone does not establish splicing, which remains untested in vitro. ORFan3’s match to the intron model is borderline, scoring just above the Rfam threshold in one search and just below it in another.

- **Data:** Rfam covariance model; RNA 5′ end libraries
- **Inputs:** The ORFan3 sequence (1,954 nucleotides) and the Rfam covariance model of group I introns. For the alignment, 30 relatives (17 of them DNA copies), not including the spruce-root relative. Libraries of RNA 5′ ends from *A. bisporus*.
- **Method:** ORFan3 came from an exploratory screen that searched about 400 runs for RNAs joined to a co-occurring virus at three or more sites. Two separate searches scored it against the model, and 100 shuffled sequences served as the null. Reads that began at its free 5′ end were checked for the extra guanosine that splicing adds. A literature search did not find any report of a group I intron that naturally and heritably targets a viral RNA genome, although engineered introns can splice a cargo RNA onto such a genome [7].
- **Outputs:** Bit score, E-value, and matching shuffled sequences for each search. Numbers of covarying core pairs and of 5′-end reads with an extra guanosine.

### E2. Mushroom genomic reads do not reveal the DNA copy that ORFan3 would have if it were a conventional intron.

ORFan3 was sought in host DNA to test whether it is encoded there, like conventional group I introns [8], or exists solely as RNA, as some viroid-like elements do [9][10]. The search covered about a fifth of the bases in 829 DNA sequencing runs from the button mushroom. It found only one short match (22 nucleotides), whereas about four were expected by chance. Two of the sequenced strains allowed a more direct test, because they are known to contain ORFan3 RNA. Even when searched in full, the runs from these strains did not match more than 19 consecutive nucleotides of ORFan3. An earlier study likewise did not find ORFan3 in the mushroom genome [1]. A further search, at much lower depth, gave a similar result for an ORFan3 relative found in spruce roots, where its presumed host is an *Amanita* fungus. The 28 DNA runs that contained this fungus did not yield any matching reads, whereas a DNA copy would be expected to yield about 35. These results argue against a DNA copy of ORFan3 in the mushroom and against a species-wide copy of the relative in its presumed host.

**Limitations.** A DNA origin remains possible, because other fungal genomes contain complete ORFan3-like elements. ORFan3 showed no fixed site in the hypovirus proposed to replicate it, and its abundance tracks that virus less closely than it tracks three other RNAs [2].

- **Data:** Mushroom DNA projects (D4); Amanita DNA sequencing runs
- **Inputs:** For ORFan3, 502 Gb from 829 public *A. bisporus* DNA runs, including projects PRJDB41039, PRJNA1106218, and PRJEB98569. For the relative, 20 DNA runs from its Norwegian sampling site (121 Gb) and eight runs from elsewhere that contained the presumed *Amanita* host.
- **Method:** A custom program searched the mushroom DNA reads for 65 ORFan3 22-mers, and the number of short matches was compared with chance. Runs from the two strains that contain ORFan3 RNA were searched in full for the longest exact match. For the relative, matching reads were counted in the runs that contained its presumed host.
- **Outputs:** Matching reads in each DNA run, longest exact match in the two strains, and pooled coverage of the *Amanita* host.

### E3. Mushroom RNA-seq reads instead show ORFan3 joined to the hypovirus AbV2 at many sites, most of which are predicted targets of reverse splicing.

Insertion into viral RNA would leave a junction at each end of ORFan3. In a search of 143 public RNA-seq runs, each end was indeed found joined to AbV2, a virus that almost always accompanies ORFan3 in mushroom samples. The junctions mapped to 141 distinct viral sites, with the 3′ end of ORFan3 joined at 123 of them and its 5′ end at 67 (Fig. 3). If ORFan3 inserts by reverse splicing, which selects sites that pair with an intron’s guide sequence [3], the junctions should follow G-C-U, the target of its predicted guide. This triplet directly preceded 94 of the 141 sites (67%), compared with 1.7% expected by chance. Two further results argue against indiscriminate joining. First, across 80 runs, junctions between the sense strands of the virus and of 205 control RNAs did not clearly favor G-C-U and were about 28,000 times rarer than those of ORFan3, relative to each RNA’s abundance. Second, in one spruce root that contained two alleles of an ORFan3 relative and two strains of its hypovirus, each allele was joined almost exclusively to a different strain. The junctions are thus poorly explained by chimeras formed during library preparation and instead have the site preference expected of reverse splicing.

![Under a drawing of the predicted pairing of ORFan3 with G-C-U in hypovirus AbV2 and of its 5′ and 3′ junctions (67 and 123 sites), bars show that 94 of 141 distinct sites directly follow G-C-U, against 1.7% expected by chance.](figures/ev-joints-chart.svg)

**Fig. 3.** ORFan3 RNA is joined to the hypovirus AbV2 mostly at predicted targets of reverse splicing, in which an intron inserts where its guide sequence base-pairs. At top, dots mark predicted pairing between the ORFan3 guide and its target, G-C-U. Illustrative reads represent junctions found in 143 mushroom RNA-seq runs at 141 distinct viral sites, 67 joined to the 5′ end of ORFan3 and 123 to its 3′ end, with some shared. Below, bars show that 94 sites (67%) directly follow G-C-U, compared with 1.7% expected by chance from sequence composition, whereas 47 (33%) lie elsewhere.

**Limitations.** The junctions could equally arise from ligation and template switching if ORFan3 is a separate, satellite-like RNA [11]. Targeting is not virus-specific, as ORFan3’s 3′ end also joined host RNA with a similar G-C-U preference.

- **Data:** Mushroom RNA-seq projects (D3); AbV2 reference sequence (D1); Button mushroom genome (D2)
- **Inputs:** Public RNA runs deposited as *A. bisporus*: 143 for viral junctions (794 Gb, 15 projects), 80 for the comparison with control RNAs, and 322 for co-occurrence (532 Gb, more than a quarter of their bases). Of the 322 runs, 102 (14 projects) were searched for both viral and host junctions. Two AbV2 sequences (reference KY357507.1 and one of 11,028 nucleotides) and host assemblies GCF_000300575.1, GCA_000300575.2, and GCA_001682475.1.
- **Method:** Junctions were counted in two main searches. The 143-run search used criteria specified in advance and covered only viral RNA, whereas the 102-run search also covered host RNA. The latter required an 18-nucleotide match to an end of ORFan3 (up to one mismatch) beside a mapped 20-nucleotide flank (up to two). Host 5′ junctions were additionally counted in whole runs. Chance was estimated from sequence composition, and sites shared by the two ends were counted by project. For co-occurrence, read pairs were counted by matches to sets of 22-mers from ORFan3 or AbV2. Detection in a run required three such pairs for ORFan3 and ten for AbV2.
- **Outputs:** Junction sites of each ORFan3 end on viral and host RNA, including one 5′ junction on a host mRNA (SRR35109405), with read counts and preceding triplets. Presence of ORFan3 and AbV2 in each run.

### E4. Stranded RNA-seq reveals similar junctions on viral minus strands, mainly for an ORFan3 relative from a spruce-root fungus, indicating that the joined RNAs are copied.

To test whether the joined RNAs are copied, junctions were sought on minus strands, the complementary RNAs made by the viral replicase. Most of the evidence came from the spruce-root relative of ORFan3, which likewise accompanies a hypovirus. In nine root and soil libraries, 1,388 of the relative’s minus-strand junctions mapped to this virus, and only 7 mapped elsewhere (Fig. 4) (24 ends were free and 222 were too short to place). On these strands, the relative’s two ends also tended to be joined to the same viral sites, as insertion requires. In one library, 42 of the 57 sites joined to the 5′ end were also joined to the 3′ end, compared with about 20 expected by chance. ORFan3 itself yielded far fewer minus-strand junctions in mushroom RNA, but these, too, were nearly all with viral RNA (9 of 9 junctions at the 5′ end and 12 of 13 at the 3′ end). In one library, however, a single viral site accounted for about 30% of the relative’s junction reads. Nevertheless, both ORFan3 and its relative appear to be copied together with viral sequence.

![Below a drawing of the proposed copying of a joined plus strand into a minus strand by the viral replicase, bars show 1,388 minus-strand junctions with the hypovirus against 7 not mapped to it for the ORFan3 relative, and 21 against 1 for ORFan3.](figures/ev-strands-chart.svg)

**Fig. 4.** ORFan3 and its relative appear to be copied with hypovirus RNA. At top, the viral replicase is proposed to copy a joined plus strand into a complementary minus strand. Junctions are points where ORFan3 or its relative meets another sequence. Below, bars count minus-strand junctions in stranded RNA-seq that have a flank long enough to place, combining 5′ and 3′ ends. For the spruce-root relative, in nine root and soil libraries, 1,388 junctions mapped to its hypovirus and 7 did not. For ORFan3, in one button mushroom library, 21 junctions mapped to its hypovirus and 1 did not.

**Limitations.** Antisense artifacts or reads assigned to the wrong strand could mimic copying. Free ORFan3 plus strands outnumbered the virus 23- to 30-fold in one library, suggesting that a separate polymerase may amplify ORFan3.

- **Data:** Spruce-root relative libraries (D6); Stranded mushroom library (D5)
- **Inputs:** Nine stranded RNA libraries that contain the spruce-root relative and its hypovirus, from eight root and soil samples and two laboratories. Root library SRR10849351. One stranded total-RNA library of *A. bisporus* (SRR15044029), with a companion total-RNA library (SRR15044030) and 5′-end libraries (SRR15044023–25 and SRR15044027) from the same project (PRJNA743905). Public sewage RNA runs (PRJNA1247874, 11 runs; PRJNA771693, 18 runs).
- **Method:** A custom program sorted junctions by strand, and the 20-nucleotide flanks of ORFan3 were mapped with up to two mismatches. Junctions of the relative were counted without blinding. The chance level for shared sites took read depth into account. Controls for strand assignment included abundant host genes in the mushroom library and housekeeping genes in the root and soil libraries.
- **Outputs:** Junction counts by strand, end, and library, with preceding triplets. Coverage of each candidate intron and its virus by strand.

## Validation

_None._

## Follow-ups

*If button mushroom ORFan3 is an RNA-only group I intron replicated within a hypovirus genome…*

### Q1. Do hypoviruses carry ORFan3-like introns between species and into fungal genomes?

Group I introns spread between species by unclear routes, and RNA viruses may be overlooked carriers. Some fungal genomes contain relatives of ORFan3, perhaps brought from another species by a virus and then copied into DNA. Both steps have precedents in fungi: a hypovirus can pass between two *Cryphonectria* species [12], and genes of double-stranded RNA viruses appear to have entered nuclear genomes [13]. Tracing the DNA-encoded relatives to virus-borne ancestors could reveal an infectious RNA stage in an intron’s life cycle.

### Q2. Does ORFan3 recombine hypovirus genomes by splicing together pieces of different viral molecules?

Recombination drives RNA virus evolution and is usually credited to polymerases, but a catalytic intron would offer another route. An engineered *Tetrahymena* group I intron cuts and rejoins another RNA [14], and a *Lactococcus lactis* group II intron makes chimeras from mRNAs it invades [15]. ORFan3 would insert by cutting viral RNA, mostly after the triplet G-C-U, and might join pieces of two genomes when splicing out. Crossovers concentrated at this triplet could show that mobile introns rearrange the RNA genomes they inhabit.

## Data sources

### D1. AbV2 reference sequence

*Agaricus bisporus* virus 2 variant C19-C1 sequence, in which ORFan3, after four nucleotides, stands in place of the virus’s first 3.1 kb (2,654 nt of the published, shorter AbV2), used as the viral reference

- [KY357507.1](https://www.ncbi.nlm.nih.gov/nuccore/KY357507.1)

### D2. Button mushroom genome

*Agaricus bisporus* genome assemblies used as host reference and host RNA decoys

- [GCF_000300575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000300575.1/)
- [GCA_000300575.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000300575.2/)
- [GCA_001682475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001682475.1/)

### D3. Mushroom RNA-seq projects

Public RNA-seq projects filed as *A. bisporus*, screened for ORFan3, AbV2, and their junctions; two of the three runs of PRJNA980963 were checked and match *Pleurotus tuoliensis*

- [PRJNA1290832](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1290832)
- [PRJNA1225585](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1225585)
- [PRJNA1241130](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241130)
- [PRJNA1241334](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241334)
- [PRJNA1241445](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1241445)
- [PRJNA1312980](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1312980)
- [PRJNA1271140](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1271140)
- [PRJDB43524](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB43524)
- [PRJNA797863](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797863)
- [PRJDB44117](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB44117)
- [PRJNA1310044](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1310044)
- [PRJNA1521065](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1521065)
- [PRJNA951506](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA951506)
- [PRJNA1185483](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1185483)
- [PRJNA1140397](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1140397)
- [PRJNA1140854](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1140854)
- [PRJNA390140](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA390140)
- [PRJNA67597](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA67597)
- [PRJNA628580](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA628580)
- [PRJNA309475](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA309475)
- [PRJNA275107](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA275107)
- [PRJNA743905](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA743905)
- [PRJNA514729](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA514729)
- [PRJNA980963](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA980963)
- [PRJNA770841](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA770841)
- [PRJNA530013](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA530013)

### D4. Mushroom DNA projects

Public *A. bisporus* genomic read projects searched for a DNA copy of ORFan3

- [PRJEB98569](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB98569)
- [PRJNA1106218](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1106218)
- [PRJDB41039](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41039)
- [PRJNA1355005](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1355005)
- [PRJDB19605](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB19605)
- [PRJNA1074499](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1074499)
- [PRJNA61007](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA61007)
- [PRJEB45883](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB45883)
- [PRJNA369308](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA369308)
- [PRJNA544931](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA544931)
- [PRJEB52214](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52214)
- [PRJNA448591](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA448591)
- [PRJNA512907](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA512907)

### D5. Stranded mushroom library

Stranded total-RNA *A. bisporus* library with minus-strand junctions, and its sister libraries

- [SRR15044029](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044029)
- [SRR15044023](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044023)
- [SRR15044024](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044024)
- [SRR15044025](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044025)
- [SRR15044027](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044027)
- [SRR15044030](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15044030)

### D6. Spruce-root relative libraries

Root and soil RNA libraries containing the spruce-root relative joined to its hypovirus

- [SRR10849351](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10849351)
- [SRR32236573](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32236573)
- [SRR11565952](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11565952)
- [SRR9030689](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9030689)
- [SRR11565950](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11565950)
- [SRR9030886](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9030886)
- [SRR11563379](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11563379)
- [SRR6337267](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6337267)
- [SRR6337271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6337271)

## References

1. Deakin et al. 2017, Scientific Reports. “Multiple viral infections in *Agaricus bisporus* - Characterisation of 18 unique RNA viruses and 8 ORFans identified by deep sequencing.” Assemblies showed ORFan3 fused to the AbV2 5′ end (PCR-confirmed) or replacing 2,654 nt there (Sanger-confirmed), interpreted as alternative splicing. [Link](https://doi.org/10.1038/s41598-017-01592-9)
2. Dobbs et al. 2021, mBio. “Viral Interactions and Pathogenesis during Multiple Viral Infections in *Agaricus bisporus*.” ORFan3 co-clustered loosely with hypovirus-like AbV2, was noted as possibly subgenomic to it, and cluster 1 ORFans were proposed as possible defective interfering RNAs. [Link](https://doi.org/10.1128/mbio.03470-20)
3. Roman & Woodson 1998, Proceedings of the National Academy of Sciences. “Integration of the *Tetrahymena* group I intron into bacterial rRNA by reverse splicing in vivo.” The *Tetrahymena* intron reverse-spliced into *Escherichia coli* 23S rRNA in vivo, fully at the homologous junction and partially at 11 guide-complementary sites. [Link](https://doi.org/10.1073/pnas.95.5.2134)
4. Bhattacharya et al. 2005, BMC Evolutionary Biology. “Phylogenetic analyses suggest reverse splicing spread of group I introns in fungal ribosomal DNA.” Fungal rDNA group I intron phylogenies suggested spread into heterologous sites by reverse splicing, with genomic spread requiring subsequent reverse transcription and recombination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1299323/)
5. Lee et al. 2022, bioRxiv. “A vast world of viroid-like circular RNAs revealed by mining metatranscriptomes.” Among 11,420 viroid-like circular RNAs mined from metatranscriptomes and plant transcriptomes, ambiviruses and certain mito-like viruses carried self-cleaving ribozymes on their plus and minus strands. [Link](https://doi.org/10.1101/2022.07.19.500677)
6. López-Galiano et al. 2024, bioRxiv. “RNA viruses that exploit self-cleaving ribozymes for translation initiation.” Reported diverse small self-cleaving ribozymes conserved in the linear genomes of double- and single-stranded RNA viruses of fungi and plants. [Link](https://doi.org/10.1101/2024.05.16.594327)
7. Carter et al. 2010, BMC Molecular Biology. “Targeting of highly conserved Dengue virus sequences with anti-Dengue virus trans-splicing group I introns.” Engineered trans-splicing group I introns joined a carried RNA to conserved sequences of a viral RNA genome. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3000392/)
8. Nielsen & Johansen 2009, RNA Biology. “Group I introns: Moving in new directions.” Group I introns interrupted functional genes, were removed at the RNA level, and were mobile at both DNA and RNA levels, some forming deep host-genome relationships. [Link](https://doi.org/10.4161/rna.6.4.9334)
9. Zheludev et al. 2024, Cell. “Viroid-like colonists of human microbiomes.” Identified Obelisks, circular about 1 kb viroid-like RNAs in human gut and oral metatranscriptomes, encoding novel Oblin proteins, with one hosted by *Streptococcus sanguinis*. [Link](https://doi.org/10.1016/j.cell.2024.09.033)
10. Forgia et al. 2023, Nature Communications. “Hybrids of RNA viruses and viroid-like elements replicate in fungi.” Fungal ambiviruses had circular RNA genomes with paired self-cleaving ribozymes active in vivo, encoded their own RdRp, and replicated by rolling circle, like viroid-like RNAs. [Link](https://doi.org/10.1038/s41467-023-38301-2)
11. Han et al. 2023, PLoS Pathogens. “A special satellite-like RNA of a novel hypovirus from *Pestalotiopsis fici* broadens the definition of fungal satellite.” A hypovirus of *Pestalotiopsis fici* carried a satellite-like RNA without a substantial open reading frame that shared a 170-nucleotide 5′ stretch with the viral RNAs. [Link](https://doi.org/10.1371/journal.ppat.1010889)
12. Liu et al. 2003, Molecular Ecology. “Evidence for interspecies transmission of viruses in natural populations of filamentous fungi in the genus Cryphonectria.” A hypovirus of the chestnut blight fungus was transmitted between *Cryphonectria* species in the laboratory, and viral phylogeny supported such transmission in nature. [Link](https://doi.org/10.1046/j.1365-294x.2003.01847.x)
13. Liu et al. 2010, Journal of Virology. “Widespread Horizontal Gene Transfer from Double-Stranded RNA Viruses to Eukaryotic Nuclear Genomes.” Homologs of totivirus and partitivirus genes were found in the nuclear genomes of fungi and other eukaryotes and were probably transferred from these double-stranded RNA viruses. [Link](https://doi.org/10.1128/jvi.00955-10)
14. Amini et al. 2014, PLoS ONE. “Spliceozymes: Ribozymes that Remove Introns from Pre-mRNAs in Trans.” An engineered *Tetrahymena* group I ribozyme recognized two sites on a separate RNA, removed the sequence between them, and joined the flanks, in vitro and in *Escherichia coli*. [Link](https://doi.org/10.1371/journal.pone.0101932)
15. LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” A self-splicing group II intron of *Lactococcus lactis* invaded cellular mRNAs by reverse splicing, and its subsequent excision generated chimeras between different mRNAs. [Link](https://doi.org/10.1371/journal.pgen.1007792)

## Related conjectures

- [150. Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons](../../03-splicing/150-group-i-intron-like-elements-outside-ribosomal/conjecture.md)
- [316. A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host](../../03-splicing/316-permuted-thermus-ribozyme/conjecture.md)
- [85. RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing](../../03-splicing/085-host-exons-on-viral-rna/conjecture.md)
- [187. A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites](../../03-splicing/187-intron-may-join-distant-exons/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/138

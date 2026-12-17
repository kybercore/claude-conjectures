---
id: 157
title: "A deaminase secreted by some *Colletotrichum* fungi may edit the mRNA of walnut and other hosts"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Fungi", "Plants", "RNA editing", "Immunity and defense", "Organelles and symbiosis", "Land plants", "RNA editing and modification", "Deaminases", "Plant pathology", "anthracnose", "cytidine deamination", "effector gene islands", "Colletotrichum fungi and their infected host plants", "Plants and algae", "Genes and RNA", "RNA reads", "Genomes"]
related: [171, 308, 148, 70]
version: 2
released_at: "2026-12-17T16:42:07Z"
source: "https://conjectures.claude.com/genome-gazing/157"
---

# 157. A deaminase secreted by some *Colletotrichum* fungi may edit the mRNA of walnut and other hosts

## Teaser

In infected walnut fruit, about a tenth of host mRNA molecules acquire clustered C-to-U changes within 72 hours, whereas plastid and fungal RNA are spared.

## Significance if true

RNA editing in plants is best known from plastids and mitochondria, where plant enzymes convert cytidine (C) to uridine (U). If the conjecture is correct, a deaminase secreted by some strains of the anthracnose fungus *Colletotrichum* would perform the same conversion on mRNA from the host’s nuclear genes during infection, changing many cytidines in a single molecule. A pathogen’s own genes would thus alter not just the abundance of host transcripts but also their sequence.

## Summary

Putative editing of nuclear-encoded plant mRNA [1][2] has been attributed to the plant itself. However, at least one pathogen chemically modifies host RNA [3], and bacterial deaminase toxins [4] have been proposed to edit it [5]. A reanalysis of RNA-seq from *Colletotrichum*-infected walnut fruit [6] now reveals C-to-U changes clustered on individual molecules of nuclear-encoded host mRNA. Within 72 hours, the C-to-U rate at the middle C of CCC and CCU motifs rose from 0.1% to 5–6% (Fig. 1a, b). The walnut pathogen belongs to the *C. gloeosporioides* species complex, in which only some strains carry a gene island that encodes a secreted deaminase resembling the bacterial toxin YwqJ. Across infections by this complex, the changes tracked island expression, appearing in 15 of 16 studies with island transcripts but in none of 22 without (Fig. 1c). In other *Colletotrichum* species, related deaminases were associated with changes at different motifs. The island’s deaminase may thus be the enzyme that converts C to U in host mRNA.

![Beside a plant enzyme that changes C to U in organelle RNA, a Colletotrichum fungus with a gene island is proposed to send a deaminase into a walnut cell, where one nuclear-encoded mRNA gains several C-to-U changes, and bars show the changes at CCC and CCU motifs rising during infection and tracking reads near the deaminase gene.](figures/figure.svg)

**Fig. 1.** A deaminase secreted by some *Colletotrichum* strains may edit host mRNA. (a) Plant enzymes convert cytidine (C) to uridine (U) in organelle RNA. In infected walnut, a deaminase encoded on a fungal gene island may enter cells and cause the clustered C-to-U changes (at least four per read) seen at CCC and CCU motifs in nuclear-encoded mRNA. Solid lines mark observations and dashed lines mark untested proposals. Gene and motif positions are illustrative. (b) In fruit mRNA of two walnut lines, the C-to-U rate at the middle C of CCC and CCU motifs rises from 0.1% to 5–6% (bracket, range) by 72 hours of infection. The control G-to-A rate, which measures background changes at the reverse-complement motifs, stays near 0.1%. (c) Among infections by the *C. gloeosporioides* species complex, host mRNA has clusters at these motifs (at least fourfold over control, one-third or more of changes at the motif) in 15 of 16 studies (94%) with island transcripts but in none of 22 control studies with no reads within 5 kb of the deaminase gene.

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq of walnut fruit shows that the plant’s nuclear-encoded mRNA acquires clustered C-to-U changes during *Colletotrichum* infection.

A published time course of gene expression in infected fruit from two walnut lines [6] was reanalyzed for C-to-U changes. At the start, only 22 reads from spliced read pairs in one line and 9 in the other contained a cluster of four or more changes. By 72 hours, these counts had risen to about 42,000 and 32,000 reads (Fig. 2a). The changes favored the middle C of CCY motifs (CCC or CCU). At these sites in coding sequence, the C-to-U rate rose from 0.1% to 5–6% over the same period, whereas the control G-to-A rate stayed near 0.1% (Fig. 2b). This bias toward one type of change contrasts with the many types of RNA–DNA difference reported in *Fusarium*-infected wheat [7]. Rather than being spread evenly, the walnut changes at 72 hours were concentrated in about a tenth of mRNA molecules, where they affected 41–57% of CCY sites. In a separate analysis, RNA segments with every CCY site changed were found in infected fruit but not in uninoculated fruit tissue distant from the infection. Even within the infected samples, the C-to-U rate did not rise in plastid or fungal RNA (Fig. 2b). This selectivity argues against general chemical damage or a library artifact.

![Bars show walnut reads of spliced pairs with four or more C-to-U changes rising from 22 to about 42,000 in one line and from 9 to about 32,000 in the other by 72 hours of infection, a range plot shows the C-to-U rate in walnut mRNA rising from 0.1% to 5–6% while the control G-to-A rate stays near 0.1%, and two symbols mark no C-to-U rise in plastid or fungal RNA.](figures/ev-walnut-chart.svg)

**Fig. 2.** Walnut nuclear-encoded mRNA acquires clustered C-to-U changes during *Colletotrichum* infection of fruit. (a) A cluster comprises four or more changes in one read (positions illustrative). By 72 hours, reads of spliced pairs with a cluster rose from 22 to about 42,000 in walnut line 1 and from 9 to about 32,000 in line 2. (b) The C-to-U rate at the middle C of coding CCY motifs (CCC or CCU) rose from 0.1% to 5–6%. Controls from the same samples (the G-to-A rate at reverse-complement motifs and C-to-U rates in plastid and fungal RNA) did not rise.

**Limitations.** The changes could reflect tissue death or, because the study lacked a wounded control, injury. The main counts come from one replicate, which may not be independent of the other two, and counts were not normalized.

- **Data:** Walnut infection RNA-seq (D1)
- **Inputs:** The main analysis used eight RNA-seq runs (third replicates, SRR28799027–SRR28799034) from PRJNA612972 [6], one for each of four time points in a resistant and a susceptible walnut line. The first 5,431,819 reads were taken from each run (6,516,781 from one). The fungal reads match *C. siamense*, although the pathogen is labeled *C. gloeosporioides*. Further inputs were replicates 1 and 2 (SRR11319272–SRR11319291) and three uninoculated walnut husk libraries, including SRR20584413 and its sister run SRR20584412.
- **Method:** After alignment with minimap2 (spliced short-read mode), 6 nucleotides were trimmed from both ends of each read. An alignment was retained if it spanned at least 70 nucleotides and had no more than one indel and three mismatches, not counting C-to-T or G-to-A. Organellar sequences were separated by alignment, and the minimum mapping quality for nuclear sequences was 20. C-to-U changes on the mRNA strand were counted with a custom program, and G-to-A changes at purine-G-G motifs (the reverse complement of CCY) served as the control. Separate analyses counted RNA segments with every CCY site changed and aligned C-to-T-converted reads to converted references.
- **Outputs:** Number of reads with four or more C-to-U changes per run, C-to-U rate per covered CCY site, and number of fully changed segments.

### E2. Strand and splicing patterns in host RNA-seq place the C-to-U changes in RNA rather than DNA and argue against an artifact of sample preparation.

To distinguish changes in RNA from mutations in DNA, host reads were separated by strand and by splicing state. C-to-T mutations in a gene would appear as G-to-A changes in antisense transcripts, yet these transcripts had C-to-U changes on their own strand. Clustered changes were also far more common in spliced than in unspliced reads, and both patterns indicate that the changes arise after transcription. An apparent link to nonsense-mediated decay (NMD), by which living cells remove mRNAs with premature stop codons, further suggests that the changes precede RNA extraction, because any later changes should not favor NMD targets. In walnut at 72 hours, splice variants with premature stops were enriched 2.1- to 3.6-fold among changed molecules, whereas variants with normal stops were not. The changed molecules thus appear to come from particular cells in which NMD had slowed, through cell death or an immune response. Conversely, where NMD is still active, it should remove mRNAs in which the changes themselves create a stop codon. Such stops were depleted in two other *Colletotrichum* hosts, lupin (in mRNAs with few changes) and *C. nymphaeae*-infected strawberry [8], suggesting that the affected cells in those samples were alive.

**Limitations.** The RNA changes could arise in breached or killed cells rather than living ones. The depletion of new stop codons expected in living cells was not seen in walnut, blueberry, pepper, or heavily changed late-stage lupin.

- **Data:** Walnut infection RNA-seq (D1); Other infection RNA-seq runs (D2)
- **Inputs:** The analysis used RNA-seq of walnut at 72 hours (PRJNA612972) [6], together with public RNA-seq of *C. nymphaeae*-infected strawberry and of infected lupin, blueberry, and pepper.
- **Method:** C-to-U changes were counted separately for sense and antisense transcripts and for spliced and unspliced reads. A custom program tested whether splice variants with premature stops were enriched among changed molecules (sequenced fragments with clustered changes), and variants with normal stops served as the control. Newly created stop codons were tested for depletion, a prediction specified in advance.
- **Outputs:** Strand, splicing state, and stop-codon profile of the changed molecules in each dataset.

### E3. Public RNA-seq studies of the *C. gloeosporioides* species complex link the host changes to expression of a fungal gene island that encodes a deaminase.

The walnut pathogen expressed a secreted YwqJ-like deaminase whose mRNA was about as abundant as fungal *GAPDH* mRNA. The deaminase gene lies on an accessory island and, in one strain, falls within known effector gene clusters [9]. Because only some strains carry this island, infection studies of the *C. gloeosporioides* complex were grouped by island presence, as inferred from RNA reads. Host mRNA had clustered C-to-U changes at CCY motifs in 15 of 16 studies with island reads but in none of 22 without (Fig. 3a). Fungal load does not explain this split, because changes appeared in some infections with only 0.1–0.4% fungal reads but not in others with 12–48%. The association also held within one strawberry study, the only comparison matched for infection stage. There, two island-carrying *C. fructicola* strains gave changes in 11 of 12 samples, whereas a noncarrier gave at most a trace. Because that noncarrier is nonpathogenic, the difference could reflect disease rather than the island. In a blind test on mango, grape, and papaya, however, changes stayed at background levels with eight pathogenic noncarriers. Each yielded 16–110 host molecules with clustered changes, versus 47,924 for a carrier in another mango study (Fig. 3b). This contrast argues against disease alone as the cause. In walnut leaves, another fungus, *Ophiognomonia*, gave no changed RNA segments (0 of 271,223, compared with 769 of 303,907 with *Colletotrichum* in one line).

![Bars show host mRNA marked at the motif by clustered C-to-U changes in 15 of 16 infection studies with the fungal deaminase island expressed and in none of 22 without reads within 5 kb of the deaminase gene, and 47,924 changed host molecules for one known positive control sample against 16–110 per library for 18 libraries of eight pathogenic noncarriers.](figures/ev-island-chart.svg)

**Fig. 3.** Clustered C-to-U changes in host mRNA (positions illustrative) are associated with expression of a deaminase-encoding fungal gene island. (a) Among infections by the *Colletotrichum gloeosporioides* complex, clusters (at least four changes per read) exceeded the control fourfold, with one-third or more of changes at the motif, in 15 of 16 studies with RNA reads within 5 kb of the deaminase gene but in none of 22 control studies without such reads. (b) Clusters were defined as at least two changes at CCC or CCU motifs. The most changed of nine carrier samples from another study, a known positive control, yielded 47,924 host mRNA molecules with clusters, whereas eight pathogenic noncarriers (control strains lacking the island) yielded 16–110 per library (18 libraries) in a blind test.

**Limitations.** Association does not single out the deaminase, because other genes also tracked the changes. A fungal mutant gave 16- to 18-fold more changes than wild type, despite less deaminase mRNA relative to host (not fungal) RNA.

- **Data:** Other infection RNA-seq runs (D2); Walnut infection RNA-seq (D1)
- **Inputs:** The main comparison used public RNA-seq from 38 infection studies of the complex. The blind test used one carrier on strawberry, a previously analyzed mango carrier sample as a positive control, and eight pathogenic noncarriers (six on mango, one on grape, and one on papaya, the last being *C. brevisporum* from another complex). Further RNA-seq came from walnut fruit [6] and leaves (30 runs), one *C. fructicola* strawberry study, 116 samples infected by putative carriers, and rubber tree leaves infected by a fungal *HSF1*-knockdown mutant or its wild type.
- **Method:** A cluster was defined as at least four C-to-U changes in one host read for the main comparison, in which a study was scored as marked only when assembled transcripts with clusters holding two or more motif changes outnumbered the control at least fourfold and a third or more of clustered changes fell at the motif, and as at least two changes at CCY motifs for the strawberry study, the blind test and walnut leaves. G-to-A changes were the control, and island expression was determined from RNA reads. The grouping of studies by island reads was exploratory, whereas the genotype-based predictions of the blind test and the maximum of five other gene families were specified in advance.
- **Outputs:** Presence or absence of clustered changes in each study and sample, and number of host molecules with clustered changes per fungal strain.

### E4. Fungal genomes paired with host RNA-seq further show that the sequence motif of the changes varies with the clade of deaminase that the fungus carries.

Clustered C-to-U changes also appeared in plants infected by the *C. acutatum* species complex, which lacks the deaminase-encoding island, so the link to the island holds only within the *C. gloeosporioides* complex. However, a search of 348 *Colletotrichum* genomes showed that YwqJ-like deaminases are more widespread than the island and form several clades. Genes of the first clade, which includes the island’s deaminase, were intact in 22 of 66 genomes from three species of the *C. gloeosporioides* complex. A second clade was present as a single-copy gene in 127 genomes (Fig. 4), mostly from the *C. acutatum* complex. The changes in host mRNA occurred at CCY when the fungus carried a first-clade deaminase (in walnut, mango, and strawberry), but at a loosely defined ACA motif when it carried a second-clade one (in lupin, blueberry, and pepper; Fig. 4). A third clade was associated with a faint UCA motif in bean. If host lineage determined the motif, lupin should resemble walnut (a fellow rosid) more than blueberry (an asterid). Yet with a second-clade fungus, lupin showed the same motif as blueberry (Fig. 4). The motif thus appears to follow the fungus rather than the host lineage, as expected if a fungal enzyme makes the changes.

![Host mRNA changes occur at CCY with a first-clade fungal deaminase (walnut, mango, strawberry), at ACA with a second-clade one (lupin, blueberry, pepper) and faintly at UCA with a third (bean), so the rosid lupin matches the asterid blueberry rather than the rosid walnut, while balloon flower shows ACA with a deaminase outside the second clade.](figures/ev-clades-chart.svg)

**Fig. 4.** The motif of C-to-U changes in host mRNA appears to follow the clade of YwqJ-like deaminase in the infecting *Colletotrichum* fungus. Rows show clades, infected hosts, and motifs (the changed C and its flanking nucleotides). First-clade genes were intact in 22 of 66 genomes from three species, and second-clade genes were present in 127 of all 348 genomes searched. The host lineage control compares lupin with walnut (same lineage, different deaminase clade) and blueberry (different lineage, same clade). Lupin shares its ACA motif with blueberry rather than walnut. However, balloon flower shows ACA with a deaminase outside the second clade.

**Limitations.** The fungal deaminases, untested on RNA, might not edit it, because some bacterial deaminases mainly target DNA [10]. In a blind test, host mRNA changes appeared in only 7 of 14 studies where the fungus carried a YwqJ-like deaminase gene.

- **Data:** Colletotrichum genome assemblies (D3); Other infection RNA-seq runs (D2); Walnut infection RNA-seq (D1)
- **Inputs:** The search covered 348 *Colletotrichum* assemblies (340 GenBank, 8 RefSeq), including 66 of *C. siamense*, *C. gloeosporioides*, and *C. fructicola*. Examples are *C. fructicola* Nara gc5 (GCA_000319635.2), *C. nymphaeae* SA-01 (GCA_001563115.1), and *C. scovillei* KC05 (GCA_001593745.2). RNA-seq came from infected walnut, mango, strawberry, lupin, blueberry, pepper, bean, and balloon flower, and from 14 studies chosen blind.
- **Method:** DIAMOND blastx (very sensitive mode, E ≤ 1e−8) was run on each deaminase match together with 900 bp of sequence on either side. Deaminase genes were grouped into clades by percent identity, and each motif was taken from the nucleotides flanking changed cytidines in the host. For the 14 studies, predictions from fungal genotype were specified in advance, and changes at any motif were counted.
- **Outputs:** Number of genomes in each species that carry each deaminase clade, and the motif at which changes occurred in each host–fungus pair.

## Validation

_None._

## Follow-ups

*If a deaminase secreted by some Colletotrichum fungi edits the mRNA of host plants…*

### Q1. Does the deaminase spread ahead of the fungus, weakening neighboring cells before they are invaded?

An infection’s outcome may be decided just beyond its edge, where a pathogen’s influence is hard to see. Two blast fungus proteins move into uninvaded rice cells [11], and a smut fungus enzyme can spread between maize cells, altering their metabolism [12]. The deaminase would leave a record wherever it spreads, and walnut edits are concentrated in about a tenth of mRNA molecules, apparently from particular cells. Where those cells lie, and what they express, might show whether defenses falter before hyphae arrive.

### Q2. Does editing of proline codons overload host cells with full-length but misfolded proteins?

By rewriting rather than destroying mRNA, a pathogen could turn protein synthesis against its host. In heavily edited walnut mRNAs, about half the CCC and CCU motifs become CUC and CUU, which, if translated, would replace many prolines without creating stop codons. In yeast, low-level mistranslation can activate the unfolded protein response [13], a sign of endoplasmic reticulum stress, and such stress can kill *Arabidopsis* cells [14]. An answer could show whether host cells suffer more from losing normal proteins or from accumulating faulty ones.

## Data sources

### D1. Walnut infection RNA-seq

RNA-seq of *Colletotrichum*-infected walnut fruit, two lines, infection time course

- [PRJNA612972](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA612972)
- [SRR28799027](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799027)
- [SRR28799028](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799028)
- [SRR28799029](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799029)
- [SRR28799030](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799030)
- [SRR28799031](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799031)
- [SRR28799032](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799032)
- [SRR28799033](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799033)
- [SRR28799034](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28799034)

### D2. Other infection RNA-seq runs

Further public RNA-seq runs counted for clustered C-to-U changes (a subset; named studies also include PRJNA476648, PRJNA872313, PRJNA952825, PRJNA692338, PRJNA776681, PRJNA747857, PRJNA1074080, and PRJNA1169352)

- [SRR39845348](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845348)
- [SRR39845350](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845350)
- [SRR39845353](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845353)
- [SRR39845354](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39845354)
- [SRR36940247](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940247)
- [SRR36940249](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940249)
- [SRR36940254](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940254)
- [SRR36940256](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36940256)
- [SRR34565038](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34565038)
- [SRR32273170](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32273170)
- [SRR32273172](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32273172)

### D3. Colletotrichum genome assemblies

Public *Colletotrichum* assemblies scanned for YwqJ-like deaminase clades and island neighbors (33 of 348 listed)

- [GCA_000313795.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000313795.2/)
- [GCA_000319635.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000319635.2/)
- [GCA_000350065.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000350065.2/)
- [GCA_000446055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000446055.1/)
- [GCA_000582985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000582985.1/)
- [GCA_000696135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000696135.1/)
- [GCA_001484525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001484525.1/)
- [GCA_001563115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001563115.1/)
- [GCA_001563125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001563125.1/)
- [GCA_001563135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001563135.1/)
- [GCA_001593745.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001593745.2/)
- [GCA_001618705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618705.1/)
- [GCA_001618715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618715.1/)
- [GCA_001618725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618725.1/)
- [GCA_001618735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001618735.1/)
- [GCA_001625265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001625265.1/)
- [GCA_001625285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001625285.1/)
- [GCA_001662755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001662755.1/)
- [GCA_001663355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001663355.1/)
- [GCA_001693015.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001693015.2/)
- [GCA_001693025.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001693025.3/)
- [GCA_001855235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001855235.1/)
- [GCA_001937105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001937105.1/)
- [GCA_001951195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001951195.1/)
- [GCA_001951205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001951205.1/)
- [GCA_002189585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002189585.1/)
- [GCA_002249775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002249775.1/)
- [GCA_002249805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002249805.1/)
- [GCA_002314275.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002314275.2/)
- [GCA_002632455.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002632455.2/)
- [GCA_002749775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002749775.1/)
- [GCA_002814275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002814275.1/)
- [GCA_002887685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002887685.1/)

### D4. Pfam domain profiles

NUDIX, Enterotoxin_a, and Scabin-like profiles used to scan island neighborhoods

### D5. Swiss-Prot

Reviewed protein database used to check deaminase homologs

## References

1. Wang et al. 2021, Forestry Research. “A study of RNA-editing in *Populus trichocarpa* nuclei revealed acquisition of RNA-editing on the endosymbiont-derived genes, and a preference for intracellular remodeling genes in adaptation to endosymbiosis.” Poplar xylem RNA-seq yielded 24,653 putative nuclear RNA-editing sites in 8,603 transcripts, mostly synonymous in coding regions, with candidate host PPR and adenosine-deaminase editing machinery identified. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11524294/)
2. Meng et al. 2010, BMC Genomics. “RNA editing of nuclear transcripts in *Arabidopsis thaliana*.” A transcriptome-wide computational search of public MPSS and PARE data predicted diverse one-base editing in 355 nuclear protein-coding transcripts and 36 pre-miRNAs of *Arabidopsis thaliana*. [Link](https://doi.org/10.1186/1471-2164-11-s4-s12)
3. McCaffrey et al. 2026, Cell Host & Microbe. “Bacterial effector modifies host messenger RNA to promote virulence.” The *Legionella* effector FadA binds host mRNA and oxidizes its guanines, blocking translation. [Link](https://doi.org/10.1016/j.chom.2026.07.018)
4. Zhang et al. 2012, Biology Direct. “Polymorphic toxin systems: Comprehensive characterization of trafficking modes, processing, mechanisms of action, immunity and ecology using comparative genomics.” Comparative genomics cataloged over 150 polymorphic toxin domains, including diverse deaminases, and found multiple domains repeatedly transferred to eukaryotes and their viruses. [Link](https://doi.org/10.1186/1745-6150-7-18)
5. Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Classified the deaminase-like fold and identified numerous previously unknown nucleic acid deaminase clades, most of them inferred from context to be toxin domains of bacterial polymorphic and other toxin systems. Named the YwqJ-like deaminases, reported fungal members only from basidiomycetes, and proposed that deaminase toxins of bacterial pathogens edit host RNA. [Link](https://doi.org/10.1093/nar/gkr691)
6. Li et al. 2024, BMC Plant Biology. “A dual RNA-seq analyses revealed dynamic arms race during the invasion of walnut by *Colletotrichum gloeosporioides*.” Time-series dual RNA-seq of *Colletotrichum gloeosporioides*-infected walnut fruit bracts profiled host and fungal differential expression, with no RNA editing analysis reported. [Link](https://doi.org/10.1186/s12870-024-05368-y)
7. Yang et al. 2022, International Journal of Molecular Sciences. “Genome-Wide Identification and Characterization of RNA/DNA Differences Associated with *Fusarium graminearum* Infection in Wheat.” RNA/DNA differences in *Fusarium graminearum*-infected wheat were of 12 types; 36% of putative sites were transitions (C to T 15%, A to G 21%). [Link](https://doi.org/10.3390/ijms23147982)
8. Ozbudak et al. 2025, Frontiers in Plant Science. “Transcriptome analysis of *Colletotrichum nymphaeae*-Strawberry interaction reveals in planta expressed genes associated with virulence.” Sequenced RNA from strawberry leaves and fruit infected by *Colletotrichum nymphaeae* and found fungal genes upregulated during infection, including secreted effectors and tannases. [Link](https://doi.org/10.3389/fpls.2024.1390926)
9. Gan et al. 2021, Environmental Microbiology. “Telomeres and a repeat‐rich chromosome encode effector gene clusters in plant pathogenic *Colletotrichum* fungi.” Accessory effector gene clusters in strawberry-pathogenic *Colletotrichum* strains were syntenic, varied in copy number, and sat near telomeres and on repeat-rich chromosomes. [Link](https://doi.org/10.1111/1462-2920.15490)
10. de Moraes et al. 2021, eLife. “An interbacterial DNA deaminase toxin directly mutagenizes surviving target populations.” The *P. syringae* deaminase toxin SsdA deaminated single-stranded DNA potently but showed only residual RNA activity in vitro and no detectable transcript editing in *E. coli*. [Link](https://doi.org/10.7554/elife.62967)
11. Khang et al. 2010, The Plant Cell. “Translocation of Magnaporthe oryzae Effectors into Rice Cells and Their Subsequent Cell-to-Cell Movement.” Fluorescently labeled effectors PWL2 and BAS1 of the blast fungus *Magnaporthe oryzae* reached the rice cytoplasm and moved into uninvaded neighboring cells. [Link](https://doi.org/10.1105/tpc.109.069666)
12. Djamei et al. 2011, Nature. “Metabolic priming by a secreted fungal effector.” The chorismate mutase Cmu1, secreted by the maize smut fungus *Ustilago maydis*, entered plant cells, could spread to neighboring cells, and changed their metabolic status. [Link](https://doi.org/10.1038/nature10454)
13. Paredes et al. 2012, BMC Biology. “Low level genome mistranslations deregulate the transcriptome and translatome and generate proteotoxic stress in yeast.” Low-level codon misreading engineered in yeast barely affected growth rate but activated the unfolded protein response and reduced protein synthesis. [Link](https://doi.org/10.1186/1741-7007-10-55)
14. Ge et al. 2016, Cell Death & Differentiation. “Inhibition of cathepsin B by caspase-3 inhibitors blocks programmed cell death in Arabidopsis.” In *Arabidopsis*, endoplasmic reticulum stress induced programmed cell death, which was strongly reduced in cathepsin B triple mutants. [Link](https://doi.org/10.1038/cdd.2016.34)

## Related conjectures

- [171. A deaminase from the fungal pathogen *Beauveria* may edit fat-body mRNAs in infected fruit flies](../../03-splicing/171-rna-editing-in-fungal-infection/conjecture.md)
- [308. Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines](../../03-splicing/308-densely-altered-sea-floor-rna/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)
- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A deaminase secreted by some *Colletotrichum* fungi may edit the mRNA of walnut and other hosts (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/157

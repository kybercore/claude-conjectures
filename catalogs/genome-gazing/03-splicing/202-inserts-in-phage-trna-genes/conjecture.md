---
id: 202
title: "Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Phages", "RNA processing", "Code and translation", "Mobile elements", "Gut", "Phages and archaeal viruses", "Splicing and RNA processing", "Genetic code and translation", "Mobile genetic elements", "tRNA", "Introns and inteins", "Nucleases", "RNA biology", "Phage biology", "tRNA introns", "homing endonucleases", "Uncultured phages from gut and rumen metagenomes", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [83, 113, 29, 138]
version: 3
released_at: "2026-12-17T16:20:59Z"
source: "https://conjectures.claude.com/genome-gazing/202"
---

# 202. Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme

## Teaser

Protein-based tRNA splicing could extend beyond archaea and eukaryotes to the viruses of bacteria.

## Significance if true

Archaea and eukaryotic nuclei use proteins to remove tRNA introns, whereas known bacterial tRNA introns are self-splicing ribozymes. However, some phage tRNA genes are split by inserts that encode a DNA-cutting homing endonuclease but lack a recognizable ribozyme. If the conjecture is correct, these inserts would instead be excised from RNA by a protein and, if the tRNA halves were then rejoined, would be ribozyme-free introns. Protein-mediated tRNA splicing could thus extend to the viruses of bacteria.

## Summary

Phage tRNA genes can contain predicted introns [1] or a mobile nuclease gene without detectable intron RNA structure [2], but how such sequences might be removed is unknown. Metagenomic DNA now reveals 417 inserts in phage tRNA genes, all encoding homing endonucleases of one clade. Like protein-spliced tRNA introns [3], these inserts can base-pair with the anticodon of their tRNA. With G–U pairs counted, 83% of inserts do so through their last three nucleotides, compared with 7% when tested with other anticodons (Fig. 1a). Moreover, some RNA-seq reads from livestock guts join an insert’s last nucleotide to its first, as expected after excision and circularization. In a survey of a separate set of 303 inserts, these exact junctions, mostly from one study, occur at 31 inserts but are not found in matched DNA (Fig. 1b). Because the inserts do not match any known ribozyme, a protein nuclease may cut them from RNA at their exact ends, whether or not the tRNA halves are then rejoined (Fig. 1a).

![Three tRNA cloverleaves compare a bacterial ribozyme intron that removes itself, an archaeal or eukaryotic intron cut by a protein, and a phage homing endonuclease insert that an unknown protein may excise to leave an RNA circle and two tRNA halves, above bars showing exact end-to-start junctions at 31 of 303 inserts in RNA but at none of those 31 in matched DNA and possible anticodon pairing in 83% of inserts against 7% with other anticodons.](figures/figure.svg)

**Fig. 1.** A protein may excise homing endonuclease inserts from phage tRNA transcripts. (a) Known bacterial tRNA introns self-splice, whereas archaea and eukaryotic nuclei remove theirs with proteins. The phage inserts lack a known ribozyme, so an unknown protein may cut them out. Whether the tRNA halves rejoin is unknown. Solid outlines mark observed features, and dashes mark proposed features or predicted pairing. (b) Exact junctions join an insert’s last nucleotide to its first, as expected after excision and circularization. They occur in livestock gut RNA reads at 31 of 303 inserts (102 fragments, mostly from one study), but at none of these 31 in matched DNA from the same samples. RNA lacked exact junctions in 34 of 43 cases in which an insert was deeply sequenced. (c) Among 417 separate inserts, 83% can pair their last three nucleotides (beads) with their own anticodon, counting G–U pairs, compared with 7% in the control, which swaps insert ends between genes with different anticodons.

## Outcome

_None._

## Evidence

### E1. Metagenomic DNA reveals phage-type tRNA genes with homing endonuclease inserts whose 3′ ends usually pair with the anticodon (counting G–U pairs).

A search of metagenomes for split tRNA genes recovered 417 inserts (median length 480 nt) that encode PD-(D/E)XK homing endonucleases of one clade. These inserts interrupt genes with 33 different anticodons and typically begin directly after the anticodon, between tRNA positions 36 and 37. Structurally, the inserts only partly resemble protein-spliced introns: just 8 of the 417 had the bulge-helix-bulge motif that marks archaeal introns for splicing [3][4], which argues against removal by the archaeal mechanism. Like archaeal and eukaryotic tRNA introns [3], however, most inserts could base-pair with the anticodon. With G–U pairs counted, the last three nucleotides did so in 83% of inserts, compared with 7% when insert ends were swapped between genes with different anticodons (Figs. 1c, 2b). Such pairing recurred in 87 of 100 held-out clusters of insert sequences from the IMG/VR virus database [5] (Fig. 2b). The three pairs with the anticodon usually belonged to a longer predicted stem, in which the insert’s 3′ end folds back onto both the anticodon and the start of the insert (Fig. 2a). In 343 of the 417 inserts, this stem had at least seven of eight possible pairs. The end of the insert thus varies with the anticodon in a way that usually preserves the stem.

![A tRNA cloverleaf carries a homing endonuclease insert whose last three nucleotides fold back onto the anticodon in a predicted stem, beside three bars showing pairing with the insert’s own anticodon in 83% of 417 metagenomic inserts and 87 of 100 held-out viral clusters, against 7% when ends are swapped.](figures/ev-pairing-chart.svg)

**Fig. 2.** Homing endonuclease inserts in phage-type tRNA genes usually have 3′ ends that can pair with their own anticodon, counting G–U pairs. (a) A predicted stem pairs the insert’s end with the anticodon and the insert’s start. (b) The last three nucleotides can all pair with the anticodon in 83% of 417 metagenomic inserts, compared with 7% in a control that swaps ends between genes with different anticodons. Such pairing recurs in 87 of 100 held-out clusters, which are groups of similar viral insert sequences not used to discover the pattern.

**Limitations.** Anticodon pairing could reflect selection for an unbroken stem rather than a splicing role, because neighboring positions paired about as often. Only 13 of 31 apparently excised inserts in a separate set had fully paired stems.

- **Data:** Metagenome assemblies (ENA, JGI, NCBI); Pfam protein families; IMG/VR phage genomes
- **Inputs:** Metagenomes supplied 5,813 split tRNA genes, of which 862 (619 clusters at 90% identity) had an insert of at least 300 nt that encodes a protein of Pfam family PF11645. The 417 members of the clade came from ENA, JGI, NCBI, and assembled public reads. They were compared with 81 insert-free orthologs, IMG/VR phage genomes [5], and the cultured phage EFP01 (NC_047796.1).
- **Method:** tRNA halves and insert borders were located with a custom program and checked against insert-free orthologs. In a tree of 1,052 endonucleases, the clade (support 0.993) was defined, without regard to pairing, as the widest well-supported group free of group I introns, tRNA-shaped inserts, and reference-genome genes. Pairing with the anticodon required all three pairs, and a fully paired stem required all eight. The analysis of the 417 inserts was exploratory and used metagenomes searched in November 2026.
- **Outputs:** For each insert, the insertion site, the anticodon, the base pair at each position, and any bulge-helix-bulge motif. For each set, the frequency of pairing with cognate and swapped ends.

### E2. RNA reads from livestock guts, unlike matched DNA reads, join the exact ends of some inserts, as expected after excision.

If an insert is cut from the transcript and circularized, sequencing reads should run from its last nucleotide directly into its first. Sheep rumen RNA-seq showed this end-to-start junction at one tRNA-Lys(UUU) insert, where it was exact in eight sequenced fragments but fell one or two nucleotides short in nine. A survey of 146 livestock gut metatranscriptomes extended the search to 303 inserts (separate from the 417 examined for anticodon pairing). Junctions of the exact length appeared at 31 of the 303 inserts (Fig. 1b), but only 15 of the 31 gave more than one distinct fragment. Across the survey, 102 fragments (72 distinct among the 100 mapped) had such a junction (Fig. 3a), compared with 19,939 unspliced reads. Because tandem or circular DNA could produce the same junction, each insert with an exact junction was also examined in matched DNA from the same sample. In these cases, the DNA yielded about as many unspliced reads as the RNA (4,327 and 3,985, respectively) but did not yield any exact junction (Fig. 3a, b), which argues against a DNA source. Exact junctions also recurred beyond the survey: 140 further RNA runs from 36 projects contained 71 more junction reads, at 21 of the 303 inserts (13 of which had none in the survey). However, 56 of the 71 reads came from one cow-feces project that lacks DNA data. Controls for library artifacts also gave little signal: a linear RNA (tmRNA) had almost no exact junctions in the sheep library, and 170 insert-like stems in other RNAs had only rare, inexact junctions. These results suggest that some inserts are excised from RNA precisely at their ends.

![Under a drawing of an insert that may be excised from a tRNA as a circle, bars show 102 fragments joining the insert’s end to its start in livestock gut RNA against 0 in matched DNA, although RNA and DNA give similar numbers of unspliced reads (3,985 and 4,327).](figures/ev-excision-chart.svg)

**Fig. 3.** Livestock gut RNA reads join the exact ends of some inserts in tRNA genes, as expected after excision and circularization. Counts cover the 31 of 303 inserts with exact junctions, which join an insert’s last nucleotide to its first and came mostly from one study. (a) RNA yielded 102 exact junction fragments, whereas matched DNA, the control from the same samples, yielded none. Dashed lines mark the proposed excision and circular insert. (b) Unspliced reads, which cross a tRNA–insert border, were similarly abundant in RNA (3,985) and matched DNA (4,327). The panels use separate scales.

**Limitations.** The junctions could be reverse-transcription artifacts, because the same libraries showed template switching in another RNA. Junctions were not significantly more frequent at inserts than at similar RNA stems when those controls included one DNA-encoded repeat.

- **Data:** Sheep rumen RNA-seq; Sheep rumen metagenomes; Livestock gut SRA projects
- **Inputs:** RNA (SRR39172674, SRR39172620, SRR39172663) and DNA (SRR39369009, SRR39369002) from the rumen of Altay sheep. The survey’s 146 livestock gut samples (502 insert-sample cases) were taken from 1,564 that have both RNA and DNA. One ruminant gut atlas (PRJNA1478216, PRJNA1458678) supplied 139 of the 146, and PRJNA1010706, PRJEB86261, and PRJNA1266846 supplied the rest. The insert-like stems were compared with 126 inserts in tRNA genes other than tRNA-Lys, in 34 runs chosen for their junctions.
- **Method:** The sheep insert came from an IMG/VR search that required anticodon pairing. Survey inserts were found in each sample’s DNA contigs as PF11645-type reading frames between tRNA positions 36 and 37. A custom program counted 29-nt sequences spanning junctions and tRNA-insert borders. Insert-sample cases with at least 100 unspliced reads in RNA libraries were counted as deeply sequenced. Some of these reads may come from DNA, but if half of each library were DNA like the sample’s own, 27 cases would remain, 22 without an exact junction. The survey’s search for junctions was exploratory, and criteria on junction forms were set afterward, before the forms were counted. The tmRNA threshold (under 1% exact junctions) was preset, and tmRNA reads were filtered post hoc for an intact T arm.
- **Outputs:** For each insert and sample, counts of junction fragments and unspliced reads in RNA and DNA. For each junction, its form (exact in length, fitting the 2-nt stagger of an RNase III cut, or shorter).

### E3. Covariance-model searches do not detect a known ribozyme in the inserts, even in those that appear to be excised.

The inserts could in principle remove themselves, as do known bacterial tRNA introns [3], including a few group I introns that encode related endonucleases [6][7]. However, the endonuclease gene fills nearly the whole insert, leaving little room for a group I or II ribozyme (typically about 200 nt or more of folded RNA). Only about 29 nt preceded the gene and 13 nt followed it, compared with 129 and 53 nt, respectively, in group I introns with related endonuclease genes. Because a ribozyme could overlap the gene, whole inserts were also searched with covariance models of RNA sequence and structure. The bacterial and archaeal models in Rfam did not match any of the 417 metagenomic inserts, and 21 ribozyme models did not significantly match any of 138 inserts in a separate set. Even the 31 inserts with exact RNA junctions in the survey did not match group I or II models and did not score higher than shuffled sequences on small-ribozyme models. Rfam’s group I model misses divergent group I introns at the same tRNA position in Patescibacteria [6]. A model built from four such introns recovered each left-out member (30–75 bits). However, this model scored at most 13.4 bits on the 417 inserts or the survey’s 303, no higher than on shuffled sequences (14.5 bits; Fig. 4). In addition, group I tRNA introns nearly always end in G (332 of 333 published examples [6]), whereas only 1 of the 31 inserts with exact RNA junctions and 98 of the 417 end in G. Together, these observations argue against excision by a known ribozyme within the insert.

![Bars beside small RNA drawings show four predicted group I introns scoring 30 to 75 bits on a group I model, whereas the best of 417 metagenomic and 303 survey inserts scores 13.4 against 14.5 for shuffled sequences, and the best of 31 inserts that appear excised scores 15.7 against 16.2 on small-ribozyme models.](figures/ev-ribozyme-chart.svg)

**Fig. 4.** Covariance models, which describe RNA sequence and structure, detect no known ribozyme in phage tRNA inserts. Higher scores indicate closer matches. On a model built from four divergent predicted group I introns (top), each intron scores 30–75 bits when left out of the model (positive control). Inserts score at most 13.4 bits, compared with 14.5 for shuffled sequences (negative control). On small-ribozyme models (bottom), 31 inserts that appear excised score at most 15.7 bits, compared with 16.2 for shuffled sequences. RNA-seq reads join the ends of each of these inserts, suggesting circularization. RNA shapes are generic.

**Limitations.** The searches cannot exclude a novel, degenerate or trans-acting ribozyme. Stop codons interrupt the endonuclease gene in 4 of 31 apparently excised inserts, leaving room for a group I ribozyme unless read as sense codons.

- **Data:** Metagenomic tRNA inserts; Group I intron sequences; Rfam ribozyme models
- **Inputs:** The 417 metagenomic inserts, the 31 with RNA junctions and a separate set of 138 inserts selected by size (433–566 nt) and anticodon pairing. They were compared with 99 group I introns and, for the terminal nucleotide, with 333 group I tRNA introns. The Rfam ribozyme models were group I (RF00028), group II (RF00029), hairpin, hammerhead, HDV, twister, twister-sister, CPEB3, glmS, hatchet, pistol, and hovlinc.
- **Method:** Bacterial and archaeal Rfam models were run on the 417 inserts at gathering thresholds, and the group I and II models were also run without a threshold on every fifth insert (84 inserts). The sets of 138 and 31 were searched with cmsearch (Infernal 1.1.5), the former with all filters off and a cutoff of E < 0.01. Negative controls were shuffled sequences (sets of 84 and 31), and positive controls were ribozyme sequences (set of 31 and, for some families, set of 138).
- **Outputs:** For each model and set, hit counts, best bit scores and E-values. For each insert, the terminal nucleotide and the length outside the reading frame.

### E4. RNA reads do not show that the tRNA halves are rejoined, but mature tRNA is too scarce in the libraries to rule out rejoining.

Splicing would require a second step, in which the two tRNA halves left by excision are rejoined. RNA from the 146 livestock gut samples surveyed for junctions did contain fragments with joined halves, but a phage with an insert-free allele of the tRNA gene would yield identical fragments. Indeed, where a sample had at least 10 joined fragments at an insertion site, its DNA nearly always contained this allele (74 of 75 cases), so these fragments do not demonstrate rejoining. Nor did a separate search of 18 RNA-seq runs find joined fragments attributable to a phage with an insert. However, such negative results are meaningful only if the libraries capture mature tRNA, and in the 146 samples just 4 of 11,078 fragments from neighboring tRNA genes represented mature tRNA. In cyanobacterial (*Synechocystis*) libraries similarly poor in mature tRNA, even a tRNA that must be spliced (tRNA-fMet) gave few joined fragments (0.2% of the unspliced count, compared with 2–31% in richer libraries). A rejoined, mature tRNA would therefore go largely undetected in the random-primed gut libraries, and the fate of the halves remains unknown.

**Limitations.** Cutting without rejoining, known in bacteria [8], remains a strong rival to splicing. Thirteen inserts yielded no joined fragments despite abundant reads from neighboring tRNA genes, which would challenge splicing if mature tRNA were less scarce.

- **Data:** Livestock gut metatranscriptomes; Goat rumen sequencing; Ocean, wastewater metagenomes; *Synechocystis* RNA-seq
- **Inputs:** RNA and matched DNA from the 146 livestock gut samples (502 insert-sample cases, mostly from PRJNA1478216 and PRJNA1458678), and 18 RNA-seq runs searched separately (204 Gb; two are also among the 146). Further data were goat rumen reads (PRJDB41420), public RNA-seq of *Synechocystis* PCC 6803 (25 studies), and ocean (PRJNA1201851) and wastewater (PRJNA948850) DNA assemblies that were searched for inserts.
- **Method:** A custom program counted joined tRNA halves in RNA and the insert-free allele in matched DNA. Capture of mature tRNA was assessed from mature and precursor fragments of neighboring tRNAs. In *Synechocystis*, joined and unspliced tRNA-fMet fragments were counted, and libraries were classed post hoc by the share of 3′ ends with CCA at 26 intronless tRNAs. The tests for and against splicing were preset.
- **Outputs:** For each insert and sample, counts of joined and unspliced RNA fragments and of insert-free DNA reads. For each neighboring tRNA, counts of mature and precursor fragments.

## Validation

_None._

## Follow-ups

*If a protein rather than a ribozyme excises homing endonuclease inserts from phage tRNA transcripts…*

### Q1. Does the homing endonuclease both spread its insert in DNA and excise it from RNA?

A selfish DNA nuclease that also processes RNA would suggest how splicing enzymes originate. The endonuclease presumably cuts DNA near the anticodon, and a predicted stem usually makes this region double-stranded in RNA too, so a similar cut could free the insert. The phage nuclease CasΦ cuts both DNA and RNA [9], and the tRNA splicing enzyme of the archaeon *Methanococcus jannaschii* may descend from a fusion protein with separate active sites for DNA and RNA [10]. An answer could reveal a living counterpart of that proposed ancestor.

### Q2. Do the tRNA repair enzymes that counter host defenses also let phages tolerate these inserts?

By attacking tRNA, bacterial defenses may have prepared phages to carry introns that cannot splice themselves. Phage tRNA repair enzymes counteract the bacterial anticodon nuclease PrrC [11], and those of phage T4 can replace the tRNA splicing ligase [12] in yeast. Like PrrC, the excising protein would cut the anticodon loop, and apparently circular inserts hint at a ligase that could rejoin the tRNA halves. The answer might show whether inserts are harmless in tRNA-repairing phages but disable the tRNA gene when both phage and host lack repair enzymes.

## Data sources

### D1. Sheep rumen reads

Rumen RNA and DNA runs of Altay sheep, DNA and RNA sharing samples

- [SRR39172674](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39172674)
- [SRR39172620](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39172620)
- [SRR39172663](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39172663)
- [SRR39369009](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39369009)
- [SRR39369002](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39369002)
- [SAMN60860827](https://www.ncbi.nlm.nih.gov/biosample/SAMN60860827)
- [SAMN60860834](https://www.ncbi.nlm.nih.gov/biosample/SAMN60860834)

### D2. Livestock gut survey

RNA and DNA runs of 146 livestock gut samples, most from one ruminant gut atlas

- [PRJNA1478216](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1478216)
- [PRJNA1458678](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1458678)
- [PRJNA1010706](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1010706)
- [PRJEB86261](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB86261)
- [PRJNA1266846](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1266846)

### D3. Further insert reads

RNA and DNA runs of pig stool, cattle rectal, and cattle rumen samples carrying further inserts (SRR27422559 and SRR18460294 have identical read and base counts and are probably one library deposited twice; only SRR27422559 was counted)

- [SRR35403829](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35403829)
- [SRR39250275](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39250275)
- [SRR39704318](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39704318)
- [SRR39249897](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249897)
- [SRR14039646](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039646)
- [SAMN61007947](https://www.ncbi.nlm.nih.gov/biosample/SAMN61007947)
- [SAMN61008123](https://www.ncbi.nlm.nih.gov/biosample/SAMN61008123)
- [SRR11059937](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11059937)
- [SRR7971121](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971121)
- [SRR7971122](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7971122)
- [SAMN09094551](https://www.ncbi.nlm.nih.gov/biosample/SAMN09094551)
- [SAMN09094088](https://www.ncbi.nlm.nih.gov/biosample/SAMN09094088)
- [SRR27422559](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27422559)
- [SRR18460294](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18460294)

### D4. Silent insert reads

RNA runs of cattle, sheep, and pig gut or rumen and human stool with inserts lacking junctions

- [SRR39249759](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249759)
- [SRR39249795](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249795)
- [SRR11059936](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11059936)
- [SRR30173068](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173068)
- [SRR30173108](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173108)
- [SRR30173077](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173077)
- [SRR30173067](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30173067)
- [SRR35403828](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35403828)
- [ERR14673631](https://www.ebi.ac.uk/ena/browser/view/ERR14673631)
- [ERR14673632](https://www.ebi.ac.uk/ena/browser/view/ERR14673632)
- [SRR27422559](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27422559)
- [ERR11492191](https://www.ebi.ac.uk/ena/browser/view/ERR11492191)
- [SRR39250198](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39250198)
- [SRR39249967](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249967)
- [SRR39249786](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249786)
- [SRR39249835](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249835)
- [SRR39249974](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39249974)

### D5. Mature tRNA search sets

Goat rumen reads searched for rejoined tRNA; ocean and wastewater assemblies searched for inserts; *Synechocystis* PCC 6803 RNA-seq studies used as a control that must splice

- [PRJDB41420](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41420)
- [PRJNA1201851](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1201851)
- [PRJNA948850](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA948850)
- [PRJEB40560](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB40560)
- [PRJNA675409](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA675409)
- [PRJNA693188](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA693188)
- [PRJNA888863](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA888863)
- [PRJNA1554447](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1554447)
- [PRJNA1018841](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1018841)
- [PRJNA624961](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA624961)
- [PRJNA649552](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA649552)
- [PRJNA692056](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA692056)
- [PRJNA1372014](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1372014)
- [PRJNA1058080](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1058080)
- [PRJDB17802](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB17802)
- [PRJNA800046](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA800046)
- [PRJDB12876](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12876)
- [PRJNA772179](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA772179)
- [PRJNA1261913](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1261913)
- [PRJNA1216051](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1216051)
- [PRJNA1133937](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1133937)
- [PRJNA1017167](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1017167)
- [PRJNA1165008](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1165008)
- [PRJNA587823](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA587823)
- [PRJNA725979](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA725979)
- [PRJNA1080180](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1080180)
- [PRJNA1089068](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1089068)
- [PRJNA1007730](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1007730)

### D6. Carrier genome, nuclease structure

Genome of cultured carrier phage EFP01; crystal structure of homing endonuclease I-Ssp6803I

- [NC_047796.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_047796.1)
- [2OST](https://www.rcsb.org/structure/2OST)

## References

1. Devoto et al. 2019, Nature Microbiology. “Megaphages infect *Prevotella* and variants are widespread in gut microbiomes.” Metagenome-assembled *Prevotella* megaphage genomes over 540 kb encoded up to 35 tRNAs, some carrying conserved introns predicted computationally from DNA sequence, with no splicing demonstrated. [Link](https://doi.org/10.1038/s41564-018-0338-9)
2. Węglewska et al. 2023, Frontiers in Microbiology. “Genome, biology and stability of the Thurquoise phage – A new virus from the Bastillevirinae subfamily.” Genome annotation of *Bacillus* phage Thurquoise found a mobile HNH nuclease gene splitting one tRNA gene into two parts, with no typical group I intron RNA structures detected. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10043171/)
3. Yoshihisa 2014, Frontiers in Genetics. “Handling tRNA introns, archaeal way and eukaryotic way.” Reviewed protein-spliced tRNA introns of archaea and eukaryotic nuclei, absent from bacteria; in archaea, two anticodon nucleotides paired with the intron within a bulge-helix-bulge motif. [Link](https://doi.org/10.3389/fgene.2014.00213)
4. Jay and Inskeep 2015, Biology Direct. “The distribution, diversity, and importance of 16S rRNA gene introns in the order Thermoproteales.” Surveyed archaeal 16S rRNA introns; many encoded homing endonucleases and all formed predicted bulge-helix-bulge motifs, whose excision earlier work attributed to the tRNA splicing endoribonuclease. [Link](https://doi.org/10.1186/s13062-015-0065-6)
5. Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a database of over 15 million uncultivated virus genomes and fragments in 8.7 million vOTUs, with quality, taxonomy, and host metadata available for download. [Link](https://doi.org/10.1093/nar/gkac1037)
6. Nakagawa et al. 2026, mSystems. “Group I introns in tRNA genes of Patescibacteria.” A survey of group I introns in bacterial tRNA genes found PD-(D/E)XK endonuclease genes in cyanobacterial tRNA-fMet introns and in Bacteroidota and Campylobacterota tRNA-Arg introns. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13011429/)
7. Bonocora & Shub 2001, Molecular Microbiology. “A novel group I intron-encoded endonuclease specific for the anticodon region of tRNAfMet genes.” Showed that the ORF in the *Synechocystis* PCC 6803 tRNAfMet group I intron encodes I-Ssp6803I, which cleaves intronless tRNAfMet DNA beside the anticodon. [Link](https://doi.org/10.1046/j.1365-2958.2001.02318.x)
8. Tsurumaki et al. 2024, Journal of Bacteriology. “Comprehensive analysis of insertion sequences within rRNA genes of CPR bacteria and biochemical characterization of a homing endonuclease encoded by these sequences.” Surveying CPR rRNA insertions, the study found all GIY-YIG proteins in insertions matching neither intron group, and short insertions at sites of RNase III-cleaved intervening sequences. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11270868/)
9. Pausch et al. 2020, Science. “CRISPR-CasΦ from huge phages is a hypercompact genome editor.” CasΦ, a compact CRISPR nuclease encoded by huge phages, used a single active site both to process its guide RNA and to cut DNA. [Link](https://doi.org/10.1126/science.abb1400)
10. Bujnicki and Rychlewski 2001, Protein Science. “Unusual evolutionary history of the tRNA splicing endonuclease EndA: Relationship to the LAGLIDADG and PD‐(D/E)XK deoxyribonucleases.” The two domains of the *Methanococcus jannaschii* splicing endonuclease structurally resembled LAGLIDADG and PD-(D/E)XK DNA nucleases, suggesting an ancestor with distinct RNA-cutting and homing-like DNA-cutting activities. [Link](https://doi.org/10.1110/ps.37101)
11. Davidov and Kaufmann 2008, Molecular Microbiology. “RloC: a wobble nucleotide-excising and zinc-responsive bacterial tRNase.” Phage tRNA repair enzymes were known to counteract the bacterial anticodon nuclease PrrC; its relative RloC, from *Geobacillus kaustophilus*, excised an anticodon nucleotide, which could impede such repair. [Link](https://doi.org/10.1111/j.1365-2958.2008.06387.x)
12. Schwer et al. 2004, Proceedings of the National Academy of Sciences. “Portability and fidelity of RNA-repair systems.” RNA ligase 1 and polynucleotide kinase/phosphatase from phage T4 fulfilled the tRNA splicing function of the ligase Trl1 in living yeast cells. [Link](https://doi.org/10.1073/pnas.0305859101)

## Related conjectures

- [83. A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA](../../03-splicing/083-prophage-ribozyme-may-circularize-rna/conjecture.md)
- [113. The parasitic worm *Neoechinorhynchus agilis* may remove hairpin-forming introns from its mRNAs without the spliceosome](../../03-splicing/113-hairpin-introns-in-a-parasitic-worm/conjecture.md)
- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)
- [138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome](../../06-mobile-dna/138-candidate-intron-in-viral-rna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/202

---
id: 50
title: "Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Mobile elements", "Immunity and defense", "Marine", "Mobile genetic elements", "Transposons", "Recombination", "Immunity", "Domesticated genes", "Evolutionary immunology", "Mobile DNA", "somatic transposition", "immunoglobulin receptors", "pogo transposase", "Sea cucumbers, chiefly Apostichopus japonicus", "Animals", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads", "Mass spectra"]
related: [104, 226, 80, 52]
version: 4
released_at: "2026-12-17T16:19:19Z"
source: "https://conjectures.claude.com/genome-gazing/50"
---

# 50. Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition

## Teaser

In one species, mobile gene segments often insert downstream of immunoglobulin exons, which could yield more kinds of receptor than there are inherited receptor genes.

## Significance if true

Jawed vertebrates make far more antibodies than they have antibody genes by joining DNA segments with RAG, a transposon-derived enzyme. If the conjecture is correct, sea cucumbers would have independently recruited a transposon to increase their genome’s coding capacity. Pasting a limited set of receptor segments behind many different exons would let somatic cells build receptors that no inherited gene encodes. This diversity would come from new pairings of inherited parts, rather than from newly created binding sequences.

## Summary

Beyond antibody gene assembly, rare somatic rearrangements transfer segments between human genes [1][2], and other somatic rearrangements reportedly alter immune genes in sea urchins by an unknown mechanism [3]. Sea cucumber genomes now reveal transposon-flanked gene segments, termed tails, that encode the C-terminal parts of receptors. As expected if tails move by cut-and-paste transposition, long DNA reads show both emptied donor sites and new insertions in 13 of 16 animals from three orders. In *Apostichopus japonicus*, new insertions lack convincing signs of inheritance, suggesting that this movement is mainly somatic. Short reads from this species place 59–73% of insertions downstream of broadly defined immunoglobulin (Ig) exons on the same strand, compared with 8–11% expected by chance at nearby sites. In this position, a tail could be spliced to the Ig exon, and some mRNAs do join tails to distant exons. Sea cucumbers may thus increase their genome’s coding capacity, diversifying receptors in somatic cells by pasting a limited set of tails downstream of many distant Ig exons (Fig. 1a, b).

![Beside vertebrate antibody gene assembly by RAG, a sea cucumber receptor tail between transposon ends may be cut out and pasted behind a distant Ig exon, leaving an emptied site and giving a joined mRNA and a proposed receptor, above bars showing more insertions downstream of Ig exons than chance predicts and no convincing inherited ones.](figures/figure.svg)

**Fig. 1.** Sea cucumbers may assemble receptor genes by somatic transposition. Solid outlines mark observations, and dashes mark proposals or expectations. (a) In jawed vertebrates, the transposon-derived enzyme RAG joins V, D, and J segments into an antibody gene. In sea cucumbers, a transposase may cut out a tail (orange), a transposon-flanked segment encoding a receptor’s C-terminal part, and paste it downstream of a distant immunoglobulin (Ig) exon (blue), to which it could be spliced. The exon in joined mRNAs is not always Ig. Insertions and emptied donor sites appeared in 13 of 16 animals. (b) Of 142 tail insertions in *Apostichopus japonicus*, 84–103 (59–73%) lie downstream of broadly defined Ig exons on the same strand, compared with 8–11% expected by chance at nearby sites. With strictly defined Ig exons, the share is 20%, compared with 5% expected (not plotted). (c) No new insertion was convincingly inherited in 841 *A. japonicus* samples, whereas over 100 would be expected if tails moved as often in the germline as in somatic cells.

## Outcome

**Being tested** *by* Anthropic

## Evidence

### E1. DNA reads from sea cucumbers show receptor tails inserted at new sites, and in *A. japonicus* most insertions lie downstream of broadly defined Ig exons.

In 13 of 16 sea cucumbers from three orders, public long-read DNA data showed tail insertions at new sites, as well as the emptied donor sites that cut-and-paste transposition would leave behind. In these animals, 0.1–1.6% of the sequenced tail ends came from new insertions, compared with a background of only 1 in 1.1 million sequenced ends at control sites (Fig. 2a). As expected of transposition, a TA dinucleotide at the target site was duplicated in 16 of 17 fully sequenced insertions (10 of them from one animal). Short reads likewise revealed insertions in 55 of 64 *A. japonicus* (49 with a second detection program). Tails thus appear to move, but movement alone would not create a receptor gene. A tail would also have to insert downstream of an Ig exon and on the same (sense) strand, so that splicing could join the two. With Ig exons broadly defined, this condition was met by 59–73% of the 142 insertions mapped in *A. japonicus* (Fig. 2b), compared with 8–11% expected by chance at nearby sites. Such insertions would bring together separate gene segments in somatic cells, as V(D)J recombination does in vertebrates (Fig. 1a), but they would do so by transposition and leave the DNA junction inside an intron, as RAG apparently did when moving receptor segments into a distant intron in human T cells [2].

![Two bar charts under small gene maps show that new insertions make up 0.1–1.6% of sequenced tail ends in 13 of 16 sea cucumbers, against 1 in 1.1 million ends at control sites, and that 59–73% of 142 insertions lie downstream of broadly defined Ig exons against 8–11% by chance, or 20% against 5% with strictly defined exons.](figures/ev-insertions-chart.svg)

**Fig. 2.** Receptor tails, transposon-flanked gene segments encoding receptor C-termini, appear to move in sea cucumbers. (a) In 13 of 16 animals, 0.1–1.6% of tail ends (triangles) in long reads came from new insertions, compared with a background of 1 in 1.1 million ends at control sites. (b) Of 142 *Apostichopus japonicus* insertions, 84–103 (59–73%) lay downstream of a broadly defined immunoglobulin (Ig) exon on the same strand, where splicing could join tail and exon, compared with 8–11% expected by chance at nearby sites. With strictly defined Ig exons, 29 insertions (20%) met this condition, compared with 5% expected by chance.

**Limitations.** Tail placement could be a by-product of ordinary somatic transposition. Chance expectation for this placement rose to 20–28% beside the tails’ own receptor-family genes, and some ordinary transposons rivaled tail insertion rates in three animals.

- **Data:** Short-read resequencing (D2); Long-read sequencing (D4); Reference genome (D1)
- **Inputs:** Short reads: 64 *A. japonicus*, comprising 40 from one bred population (PRJNA1187369) and 24 others (PRJNA1182943). Reference genome: GCF_037975245.1. Long reads: 25 runs from 16 animals of three orders (PRJNA1429022 and others); a 17th animal, *Chiridota heheva*, lacked transposon-flanked tails. Separate two-species analysis: PRJNA1429022, PRJNA1390431, PRJNA924013. Further runs: ERR17727869, SRR37458750, SRR35940911, ERR15492751, SRR36779726, SRR39588949–SRR39588950. Orientation of out-of-frame tails: 538 *A. japonicus*.
- **Method:** A reference-free program detected insertions and emptied sites in long reads. Two separate programs detected insertions by comparing short reads with the reference genome, and the second of these supplied the insertion positions. Ig exons were annotated blind to these positions. The percentage of insertions downstream of an Ig exon and on the same strand was then compared with chance at nearby sites and across the genome. Thresholds for the test with strictly defined Ig exons were specified in advance.
- **Outputs:** Insertion counts per animal, and the observed and expected percentages of insertions downstream of an Ig exon and on the same strand.

### E2. Resequencing data from 841 *A. japonicus* samples do not show convincing inheritance of new insertions, suggesting that tails move mainly in somatic cells.

An inherited insertion is present in every cell and can therefore be distinguished from a somatic one by its read depth. If tails moved at the same rate in germline and somatic cells, over 100 new insertions in the 841 samples should have been inherited, yet no convincing example was found (Fig. 1c). A blind analysis of nearly all the samples likewise found only two doubtful candidates, compared with 134 expected. Germline movement should also leave insertions in the gonads, but short reads from two of the three gonads examined (*A. japonicus* and *A. californicus*) did not show any. At the somatic rate, these two would have yielded about 19 and 6 insertions, respectively. Together, these results point to less movement in the germline than in somatic cells.

**Limitations.** Counting inherited insertions could underestimate germline movement if gametes or embryos carrying them are lost. The third gonad, from *Isostichopus fuscus*, showed insertions at the somatic rate, although these could lie in its somatic cells.

- **Data:** Short-read resequencing (D2); Gonad, sperm, and tissue reads (D3)
- **Inputs:** Inheritance: 841 *A. japonicus* samples, 834 of them in the blind analysis (PRJNA1182943, PRJNA952736, PRJNA1187369, PRJNA924013, PRJNA1390431). Gonads and sperm: PRJNA413998, SRR14197331, SRR1693439–SRR1693447, SRR34364192–SRR34364193 (10,701 sequenced tail ends from the *A. japonicus* gonad and 3,476 from the *A. californicus* gonad). *Stichopus* gut and body wall: one Hi-C library each (SRR39137294–SRR39137295).
- **Method:** An insertion was counted as inherited if its read depth matched that of one chromosome copy. The expected number was calculated from the somatic rate in the same samples and the fraction of known inherited copies that were detected.
- **Outputs:** Observed and expected numbers of new inherited insertions, and insertions per sequenced tail end in each tissue.

### E3. Genome assemblies of many sea cucumber species contain receptor tails, whose transposon ends evolve slowly, as expected under selection.

The *A. japonicus* reference genome contains about 35 tails flanked by transposon ends, an arrangement also reported for duplicated sequences in other animals [4]. These tails, not all of which have been shown to move, belong to a receptor family that probably includes a known *Fgfr* expansion [5]. The family has about 155 genes, 87 of which encode a predicted Ig domain in their inherited form. Assemblies of 14 other sea cucumber species contain about 10–75 tails each, whereas a *Molpadia* assembly contains only two, and tails were not detected in two species without tube feet (Fig. 3a). Comparisons between species revealed three signs of conservation. First, in nine tails, the region encoding the receptor’s cytoplasmic part was under purifying selection. Second, strong insertion sites (close matches to the tails’ target sequence) were conserved more often when they lay downstream of front exons, to which tails would be spliced. In three American *Apostichopus* species, 83% of sites in this position remained strong, compared with 41% of those elsewhere. Third, the transposon ends changed at no more than about half the rate of similar control sequences (Fig. 3b). This slow change is best explained by selection, which would argue against tails being purely selfish transposons.

![Two bar charts show about 35 receptor tails in Apostichopus japonicus, about 10 to 75 in each of 14 other sea cucumber species, two in Molpadia and none detected in two species without tube feet, and transposon ends changing at no more than about half the rate of similar control sequences without a tail.](figures/ev-genomes-chart.svg)

**Fig. 3.** Many sea cucumber genomes contain receptor tails, gene segments that encode receptor C-terminal regions and are flanked by slowly evolving transposon ends. (a) Genome assemblies contain about 35 tails in *Apostichopus japonicus*, about 10–75 in each of 14 other species, and 2 in *Molpadia*. Tails were not detected in two species without tube feet. (b) Between species, the transposon ends changed at no more than about 0.5 times the rate of the control (similar DNA without a tail, set to 1). This slow change suggests selection, although it could also reflect a lower mutation rate.

**Limitations.** Conserved ends and preferred insertion sites do not show that tails move to build receptors, because other mobile elements share these features. Whole tails showed weaker purifying selection than predicted (dN/dS 0.63 rather than below 0.5).

- **Data:** Reference genome (D1); Other sea cucumber genomes (D6)
- **Inputs:** Reference genome: *A. japonicus* GCF_037975245.1. Tail counts: 22 assemblies from 2026, covering 17 species and including GCA_984586895.1 and GCA_988282945.1. Insertion sites: three American species (GCA_020650975.1, GCA_000934455.1, GCA_010014835.2). Transposon ends: GCA_020650975.1, GCA_000934455.1, GCA_010014835.2, GCA_041315955.1, GCA_047655345.1, and further assemblies.
- **Method:** Tails and receptor family genes were counted in the assemblies, and dN/dS was calculated across five *Apostichopus* assemblies. Strong sites downstream of front exons and elsewhere were scored for whether they remained strong in the American species. Between pairs of species, custom programs compared the rates of change of transposon ends, flanking DNA, and similar control sequences without a tail, and the comparison was repeated with ends chosen in a third species. The test for selection on the ends was specified in advance.
- **Outputs:** Tail counts per species, the percentage of strong sites conserved at each kind of location, and the rate of change of transposon ends relative to control sequences.

### E4. RNA-seq shows that tail-expressing cells of *A. japonicus* preferentially express a candidate transposase and that a minority of receptor mRNAs join tails to distant exons.

The *A. japonicus* genome encodes a pogo-family transposase that retains the DD35D catalytic triad and might cut out the tails, much as a domesticated transposase excises DNA segments in *Paramecium* [6]. In five single-cell RNA-seq libraries from two studies, the mRNA of this candidate was 7–33 times as abundant in tail-expressing cells as in other cells. Once moved, a tail could contribute to a receptor only if splicing joined it in frame to the exon upstream of its new site. Such joins were sought among mRNAs of the tails’ receptor family, using single-cell data and 205 bulk RNA-seq runs. A minority of these mRNAs contained a transposon-flanked tail (17–42%, depending on the tissue and counting method). When present, however, this tail was usually joined to an exon from a distant locus (72–95% of cases). By an idealized estimate, 9–22% of all the family’s mRNAs had an in-frame join of this kind and also encoded a membrane anchor. Some of the joined mRNAs could therefore encode a receptor. By pairing with different exons, about 35 tails could diversify these receptors beyond the family’s roughly 155 inherited genes. How many pairings yield a working protein is unknown.

**Limitations.** Joins to distant exons could arise by RNA trans-splicing rather than transposition. Only 15 of 38 exons joined to tails in *Stichopus* RNA were recognized as immunoglobulin exons, whereas at least half were expected.

- **Data:** Cell RNA sequencing (D5); Reference genome (D1); Proteomics (D7)
- **Inputs:** Transposase expression: five single-cell RNA-seq libraries, SRR28361926–SRR28361929 (PRJNA1049197) and SRR35571166 (PRJNA1333448). Other genera: PRJNA1158944, PRJNA1329007. mRNA junctions: 205 bulk RNA-seq runs and single-cell data (PRJNA1561910, PRJNA1049197, PRJNA1333448). Separate junction analysis: 48 runs (PRJNA1207288, PRJNA578997, and others, including six without usable mRNA, PRJNA1246255). *Stichopus* RNA: PRJNA1429022. Blood-cell DNA: PRJNA1226653. Peptide table: PXD008374.
- **Method:** The transposase sequence was checked for the DD35D triad, and its mRNA level was compared between tail-expressing and other cells. Receptor family mRNAs were scored for a tail and for a join to a distant exon, and the percentage with an intact reading frame and a membrane anchor was estimated. The separate analysis counted junction reads from annotated Ig exons to the family’s C-terminal (tail) exons, excluding one possibly inherited pair. Joined *Stichopus* exons were classified with generic domain models, and the published peptide table was checked for peptides spanning a join.
- **Outputs:** Fold difference in transposase mRNA between tail-expressing and other cells, and the percentages of receptor family mRNAs with a tail, with a join to a distant exon, and with an estimated intact frame and anchor.

## Validation

_None._

## Follow-ups

*If sea cucumbers assemble receptor genes by cut-and-paste transposition in somatic cells…*

### Q1. Does infection expand clones of sea cucumber cells that have assembled particular receptors?

If the assembled receptors sense microbes, they could let an invertebrate remember specific infections. Receptor variety alone does not require cutting DNA, since *Drosophila* immune cells can diversify a receptor by RNA splicing [7]. A tail pasted into DNA, however, would pass to daughter cells, marking a clone that could expand, much as lamprey lymphocytes with assembled receptors proliferate in response to antigen [8]. Lasting, infection-specific clones might show that clonal selection, the basis of vertebrate adaptive immunity, also operates in echinoderms.

### Q2. Do the transcription factors that specify vertebrate lymphocytes switch on receptor assembly in sea cucumbers?

Invertebrate cells that assemble receptors could help explain where vertebrate lymphocytes came from. Lamprey lymphocytes resemble T and B cells [9] despite assembling receptors unrelated to antibodies, so the cell type may predate both receptor systems. A sea urchin has homologs of chordate immune and blood cell regulators [10], whose sea cucumber counterparts might activate the receptor genes and the candidate transposase. A shared program could show that one cell type, older than vertebrates, repeatedly acquired ways to assemble receptors.

## Data sources

### D1. Reference genome

*Apostichopus japonicus* RefSeq assembly

- [GCF_037975245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037975245.1/)

### D2. Short-read resequencing

Whole-genome short reads from 841 *A. japonicus* samples, including the 64

- [PRJNA1187369](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1187369)
- [PRJNA1182943](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1182943)
- [PRJNA952736](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA952736)
- [PRJNA924013](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA924013)
- [PRJNA1390431](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1390431)

### D3. Gonad, sperm, and tissue reads

Gonads of three species, sperm of one donor, and gut and body wall of one animal

- [PRJNA413998](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA413998)
- [SRR14197331](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14197331)
- [PRJNA182998](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA182998)
- [SRR34364192](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34364192)
- [SRR34364193](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34364193)
- [SRR39137294](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39137294)
- [SRR39137295](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39137295)

### D4. Long-read sequencing

Long reads from 16 sea cucumbers of three orders

- [PRJNA1429022](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429022)
- [PRJNA913443](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA913443)
- [PRJNA1207553](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207553)
- [PRJNA1430136](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1430136)
- [PRJNA1264779](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1264779)
- [PRJNA1250249](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1250249)
- [PRJNA1284402](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1284402)
- [PRJNA1267178](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1267178)
- [PRJNA1002404](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1002404)
- [PRJEB77251](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77251)
- [PRJEB94593](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB94593)
- [PRJEB98895](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB98895)
- [PRJEB123619](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB123619)
- [PRJEB126550](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB126550)

### D5. Cell RNA sequencing

*A. japonicus* RNA libraries used for transposase expression

- [SRR28361926](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361926)
- [SRR28361927](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361927)
- [SRR28361928](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361928)
- [SRR28361929](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28361929)
- [PRJNA1049197](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1049197)
- [SRR35571166](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571166)
- [PRJNA1333448](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1333448)

### D6. Other sea cucumber genomes

Assemblies of other sea cucumber species, including American species and species that lack tube feet

- [GCA_020650975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020650975.1/)
- [GCA_000934455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000934455.1/)
- [GCA_010014835.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_010014835.2/)
- [GCA_041315955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041315955.1/)
- [GCA_047655345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047655345.1/)
- [GCA_984586895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_984586895.1/)
- [GCA_988282945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_988282945.1/)

### D7. Proteomics

Published peptide table of an *A. japonicus* gut phosphoproteome

- [PXD008374](https://www.ebi.ac.uk/pride/archive/projects/PXD008374)

## References

1. Chen et al. 2024, Antibody Therapeutics. “A new mechanism of antibody diversity: formation of the natural antibodies containing LAIR1 and LILRB1 extracellular domains.” This review described rare human antibodies, mainly in malaria-exposed donors, that carry inserted LAIR1 or LILRB1 domains, sometimes whole exons, in VDJ or switch regions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11200687/)
2. Messier et al. 2003, The EMBO Journal. “In vivo transposition mediated by V(D)J recombinase in human T lymphocytes.” In human T cells, T-cell receptor signal ends carrying a V–J joint were found inserted in an *HPRT* intron, interpreted as transposition by the V(D)J recombinase. [Link](https://doi.org/10.1093/emboj/cdg137)
3. Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification showed that purple sea urchin coelomocytes, unlike sperm, carried *SpTrf* immune effector gene deletions, duplications, and SNPs, all keeping open reading frames. [Link](https://doi.org/10.3389/fimmu.2019.01298)
4. Tan et al. 2021, Nature Communications. “DNA transposons mediate duplications via transposition-independent and -dependent mechanisms in metazoans.” Found 370 duplicated sequences lying between DNA transposon ends in 100 animal reference genomes, some transcribed and often chimeric with host sequences. [Link](https://doi.org/10.1038/s41467-021-24585-9)
5. Li et al. 2018, Cell Discovery. “Sea cucumber genome provides insights into saponin biosynthesis and aestivation regulation.” Genome analysis of *Apostichopus japonicus* identified 38 *Fgfr* genes, versus 4–13 in other echinoderms or chordates, mostly forming a separate clade and activated during intestine regeneration. [Link](https://doi.org/10.1038/s41421-018-0030-5)
6. Bischerour et al. 2018, eLife. “Six domesticated PiggyBac transposases together carry out programmed DNA elimination in *Paramecium*.” In *Paramecium tetraurelia*, five groups of catalytically inactive PiggyBac-like transposases joined the active transposase Pgm, enabling its nuclear localization and precise genome-wide IES excision. [Link](https://doi.org/10.7554/elife.37927)
7. Watson et al. 2005, Science. “Extensive Diversity of Ig-Superfamily Proteins in the Immune System of Insects.” *Drosophila* immune cells had the potential to express more than 18,000 isoforms of the immunoglobulin-superfamily receptor Dscam, generated by alternative splicing. [Link](https://doi.org/10.1126/science.1116887)
8. Guo et al. 2009, Nature. “Dual nature of the adaptive immune system in lampreys.” Two populations of sea lamprey lymphocytes expressed different types of somatically assembled receptor, and both proliferated in response to antigen. [Link](https://doi.org/10.1038/nature08068)
9. Hirano et al. 2013, Nature. “Evolutionary implications of a third lymphocyte lineage in lampreys.” Lamprey lymphocytes with leucine-rich-repeat receptors resembled T and B cells, and two lineages expressed orthologs of genes that jawed vertebrate T cells use for differentiation. [Link](https://doi.org/10.1038/nature12467)
10. Rast et al. 2006, Science. “Genomic Insights into the Immune System of the Sea Urchin.” The sea urchin genome contained homologs of important immune and blood cell regulators, many previously identified only in chordates. [Link](https://doi.org/10.1126/science.1134301)

## Related conjectures

- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)
- [226. Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing](../../03-splicing/226-shared-exons-in-a-sponge/conjecture.md)
- [80. A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments](../../05-genome-rearrangement/080-antibody-like-genes-in-lampreys/conjecture.md)
- [52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon](../../05-genome-rearrangement/052-transposon-excision-in-sharks/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/50

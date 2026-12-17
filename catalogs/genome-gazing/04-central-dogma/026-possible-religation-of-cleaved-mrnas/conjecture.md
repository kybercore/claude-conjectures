---
id: 26
title: "Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "central-dogma"
topics: ["Vertebrates", "Humans", "RNA processing", "Code and translation", "Immunity and defense", "Splicing and RNA processing", "Genetic code and translation", "Immunity", "Antiviral defense", "Nucleases", "Mammals", "RNA biology", "Innate immunity", "RNase L", "RNA ligation", "Ribosome profiling", "Human A549 lung cells; human blood cells; fused human and mouse cells", "Human biology", "Genes and RNA", "RNA reads"]
related: [322, 186, 258, 213]
version: 3
released_at: "2026-12-17T16:18:58Z"
source: "https://conjectures.claude.com/genome-gazing/26"
---

# 26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L

## Teaser

Reanalyzed RNA-seq reads and ribosome footprints from human A549 cells span RNase L-dependent mRNA deletions bounded by the enzyme’s UU or UA cleavage motifs.

## Significance if true

RNase L is an antiviral enzyme that cleaves viral RNA and cellular mRNAs into fragments, which are thought to be degraded. If the conjecture is correct, human cells would instead religate some twice-cleaved mRNAs without their middle segment. Ribosomes crossing the new junctions would then translate sequences that the genome does not encode. More speculatively, the resulting peptides could become T cell antigens. A defense known for destroying mRNAs would also create new ones.

## Summary

RNase L, which cleaves after UU or UA, drives widespread mRNA decay [1], although some fragments persist and are bound by ribosomes [2][3] (Fig. 1a). Human cells can religate RNA fragments, as shown with RNA-cleaving CRISPR complexes [4][5], and the tRNA ligase RTCB repairs breaks in rRNA and other structured RNAs [6]. Ligation after RNase L cleavage has been proposed for a viral RNA [7], tRNAs [8], and LINE-1 RNA [9], but with at most indirect evidence. Reanalyzed RNA-seq of human A549 lung cells now reveals RNase L-dependent deletions within mRNAs, each leaving a junction between two cleavage sites. Direct RNA sequencing, which reads RNA rather than cDNA, found 703 distinct junctions in coding sequences after RNase L activation, compared with 26 without activation (one library each). Ribosome footprints from one laboratory also spanned such junctions and, in most analyses, were enriched at junction-created stop codons, where translating ribosomes would pause (Fig. 1c). Human cells may thus religate mRNAs cut twice by RNase L and translate across the new junctions (Fig. 1a).

![RNase L cuts an mRNA twice and, instead of being degraded, the outer fragments may be religated without the middle segment and translated into a new peptide, above bars showing more junctions with active RNase L and a larger share of ribosome footprints at junction-created stop codons than at sense codons.](figures/figure.svg)

**Fig. 1.** Human cells may religate and translate mRNAs cleaved by RNase L. (a) RNase L cleaves after UU or UA, and the fragments are usually degraded. In the proposed pathway (dashed), a ligase joins the outer fragments in some mRNAs, and ribosomes translate across this junction, yielding still undetected peptides. (b) Direct RNA sequencing of A549 lung cells (one library per condition) found 703 distinct coding-sequence junctions after RNase L activation, compared with 26 without activation (mock control). (c) Translating ribosomes pause when stop codons enter their A site. Across three studies from one laboratory, junction-created stop codons occupied this site in 57 of 63 junction-spanning ribosome footprints (90%), compared with 29 of 123 (24%) for control junction-created sense codons. Two blinded analyses of one study, counting only junctions not seen without active RNase L, showed weaker enrichment (78% compared with 36% and 63% compared with 42%). Ligation after cell lysis is not excluded.

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq of stimulated A549 cells from three laboratories reveals mRNA deletions that are bounded by RNase L cleavage motifs and depend on the enzyme.

Because RNase L cleaves after UU or UA, an mRNA that was cut twice and religated would carry a deletion, with a new junction between two such sites (Fig. 2a). These UU or UA junctions were counted on about 230 abundant mRNAs in one laboratory’s data [1] from cells stimulated with the double-stranded RNA poly(I:C). Two runs from wild-type cells exceeded background by 154 and 203 junctions per 100 million read positions, whereas runs from RNase L knockouts stayed at background (Fig. 2b). The junctions also depended on RNase L in data from a second laboratory [10] and a third laboratory, although one wild-type library from the third had only four junctions. Two further observations address whether the cut ends were joined inside cells or only after lysis. First, the junctions appeared in cDNA even after denaturing lysis in TRIzol, so they do not require a native lysate. Second, data from fused human and mouse cells contained a few junctions between two different mRNAs, which ligation after lysis should have joined regardless of species. Instead, these junctions crossed species at only 22–40% of the rate predicted by random pairing, compared with 89% for chimeras formed during library preparation. These few junctions may therefore have formed mostly before lysis.

![An RNA-seq read lacks the mRNA segment between RNase L cut sites after UU and UA, and bars show 154 and 203 junctions above background per 100 million read positions in two wild-type A549 runs, against −1 and −2 in two RNase L knockout runs.](figures/ev-knockout-chart.svg)

**Fig. 2.** mRNA deletions bounded by RNase L motifs depend on the enzyme. (a) A deletion between two cleavage motifs (UU or UA) leaves a junction in RNA-seq reads. (b) Bars show distinct junctions on about 230 mRNAs in one laboratory’s A549 lung cells stimulated with the double-stranded RNA poly(I:C). Background, the junction rate at sites shifted by 3–8 nucleotides, was subtracted. Two wild-type runs exceed background by 154 and 203 junctions per 100 million read positions (positions where a junction is detectable), whereas two RNase L knockout runs stay at background (−1 and −2).

**Limitations.** The knockouts test cleavage rather than joining, so the junctions could reflect ligation after lysis or template switching by reverse transcriptase. Purified RNA cut with RNase A reached the junction rates of the A549 samples.

- **Data:** A549 RNA-seq knock-outs (D1); Fused human-mouse cells (D4); GENCODE
- **Inputs:** RNA-seq of wild-type and RNase L knockout A549 cells came from PRJNA510831 (first laboratory, TRIzol lysis), PRJNA1021271 (second, native lysates), and SRP587888 (third, TRIzol lysis and 4sU labeling). Further data came from six libraries of human B cells fused to mouse embryonic stem cells (GSE114238), HEK293 lysates incubated for 4 h with poly(I:C) (GSE324550), and purified RNA treated with RNase A (SRP564862). The reference panels contained about 230 GENCODE v44 MANE mRNAs (PRJNA510831, PRJNA1021271) or 508 mRNAs (PRJNA510831, SRP587888).
- **Method:** Custom programs searched A549 reads for deletions of 4–400 nucleotides, requiring 14-nucleotide flanks with at most one mismatch and excluding sites near exon boundaries. Counts were normalized to the read positions at which a junction was detectable, and the rate at control sites (both cuts shifted by 3–8 nucleotides) was subtracted. Junctions were counted separately in SRP587888, HEK293 lysates, and purified RNA (at RNase A sites). The fused-cell test required 20-nucleotide flanks with two or more species-specific nucleotides, allowed one cut to follow UG, and excluded ortholog pairs. Its threshold, defined for four of the libraries, was exploratory, whereas the knockout threshold (10% of the wild-type rate) was set in advance.
- **Outputs:** Distinct junctions were reported per 100 million read positions for each run, and cross-species junctions were expressed as a share of the number predicted by random pairing.

### E2. Nanopore direct RNA sequencing of A549 cells with active RNase L shows that the deletion junctions exist in the RNA itself and not only in cDNA.

A junction between two RNase L cleavage sites (UU or UA) could arise by ligation or by template switching during reverse transcription, but only ligation would leave it in the RNA strand. In a reanalysis of direct RNA reads [3], wild-type cells given the RNase L activator 2′,5′-oligoadenylate (2-5A) yielded 703 distinct UU or UA junctions in coding sequences, whereas mock-treated cells sequenced to a similar depth yielded only 26 (Fig. 1b). In cells lacking the exonuclease XRN1, the activator likewise raised the number of junctions from 24 to 571 (Fig. 3a). After activation, these junctions were detected in only about 1 mapped read in 6,000 (about 1 in 700 above mock when untranslated regions and junctions with UG before one cut were included). Even so, many mRNAs were affected, as 92 randomly sampled junctions came from 81 genes. To estimate how much reverse transcription contributes, the frequencies of 79 recurrent junctions were compared between direct RNA and cDNA. If all of these junctions were template switches, their direct-to-cDNA ratio would be zero, but it was 0.51–0.63, compared with 0.99 for control splice variants (Fig. 3b). Reverse transcription therefore cannot be the only source of the junctions.

![Below drawings of an RNA junction and of a template switch, two bar charts show that RNase L activation raises distinct junctions in direct RNA reads from 26 to 703 in wild-type and from 24 to 571 in XRN1 knockout A549 cells, and that 79 recurrent junctions have a direct-to-cDNA ratio of 0.51 to 0.63, against zero expected from template switching alone and 0.99 for 203 control splice variants.](figures/ev-direct-chart.svg)

**Fig. 3.** Nanopore direct RNA sequencing of A549 cells detects deletion junctions between RNase L cleavage sites (UU or UA). (a) Distinct junctions in coding sequences numbered 703 with an RNase L activator versus 26 without (mock) in wild-type cells, and 571 versus 24 in cells lacking the exonuclease XRN1. (b) Frequency in direct RNA relative to cDNA was 0.51–0.63 (range of estimates) for recurrent junctions and 0.99 for control splice variants, which exist in RNA. Template switching, in which reverse transcriptase skips a segment, would alone give zero, although it could still explain many cDNA junctions.

**Limitations.** Junctions in extracted RNA could reflect ligation during or after harvest rather than in living cells. An unreplicated knockdown of the RNA ligase RTCB reduced these junctions no more than other junction types.

- **Data:** A549 direct RNA (D2); A549 RNA-seq knock-outs (D1)
- **Inputs:** Direct RNA reads of A549 cells with or without 2-5A (5 µM, 4.5 h) came from PRJNA1269731 (16 runs). The main comparisons used wild-type (SRR33793356, SRR33793357) and *XRN1* knockout (SRR33793364, SRR33793365) runs of 3.8–4.8 million reads each. The cDNA comparison used five runs from PRJNA1021271.
- **Method:** According to the published methods [3], wild-type RNA was extracted from cell pellets in guanidinium, without a native lysate. Custom programs identified deletions of at least 15 nucleotides within one mRNA, away from splice sites and with UU or UA before both cuts. Direct-to-cDNA frequency ratios were calculated for the junctions and for 203 splice variants, with confidence intervals from 2,000 bootstrap samples of genes. The thresholds for this ratio and for the 49-mRNA test were set in advance, but the ratio’s estimator was chosen post hoc.
- **Outputs:** Distinct junctions and junction reads were counted in each condition, and the direct-to-cDNA frequency ratio was estimated with its 95% confidence interval.

### E3. Ribosome footprints from one laboratory’s A549 cells span the deletion junctions and, in most analyses, are enriched at junction-created stop codons, suggesting translation before lysis.

One laboratory’s ribosome profiling data [10] were reanalyzed for footprints that span a junction between two UU or UA cleavage sites. Such footprints revealed 14–94 distinct junctions per run after RNase L activation, compared with 0–3 in mock-treated or RNase L knockout cells. In the same laboratory’s earlier data [2], re-expressing active RNase L in knockout cells restored these footprints, but the catalytically inactive H672N mutant did not (no replicates). Junctions that create a stop codon can reveal whether joining preceded lysis. Ribosomes pause when a stop codon enters their A site, but a ribosome arrested at lysis cannot reach a codon that forms afterward. Provided that elongation stopped at lysis, enrichment of these stop codons in the A site would therefore indicate translation in cells (Fig. 4a). Indeed, across three studies, junction-created stop codons occupied the A site in 57 of 63 footprints, compared with 29 of 123 for junction-created sense codons (Fig. 4b). This enrichment appeared in each study (pooled odds ratio 31, or 28 with 0.5 added to each cell; *P* = 3 × 10⁻¹⁹). In two blinded analyses of one of these studies, the enrichment was weaker (odds ratios 6.2 and 2.4 at RNase L-dependent junctions). Overall, the ribosome positions suggest that some mRNAs were religated and translated inside the cell.

![A ribosome would pause with a junction-created stop codon in its A site if the mRNA was joined before lysis but not after, and paired columns show junction-created stop codons in the A site more often than control sense codons: 57 of 63 against 29 of 123 footprints in three pooled studies, and 45 of 58 against 9 of 25 and 43 of 68 against 20 of 48 in two blinded analyses of one study.](figures/ev-footprints-chart.svg)

**Fig. 4.** In most analyses, ribosome footprints from one laboratory’s A549 cells are enriched at stop codons created by mRNA deletion junctions, suggesting translation before lysis. (a) Provided that elongation stopped at lysis, ribosomes would pause at these codons only if joining preceded lysis. (b) Across three studies, junction-created stop codons occupy the ribosomal A site in 90% of the junction-spanning footprints that contain them, compared with 24% for control junction-created sense codons. Two blinded analyses of one study, counting only junctions absent without active RNase L, show weaker enrichment (78% compared with 36% and 63% compared with 42%). Footprint counts appear below the bars.

**Limitations.** Junction footprints could reflect library artifacts or ligation after lysis rather than joining in cells. Control junctions outside UU or UA cleavage sites also showed stop codon enrichment, even without active RNase L.

- **Data:** A549 ribosome footprints (D3); GENCODE
- **Inputs:** A549 ribosome profiling from one laboratory came from PRJNA663848 (knockout and re-expression, also HAP1 cells), PRJNA1021597 (wild type and knockout), and PRJNA1269731 (14 libraries). Other laboratories’ footprints came from influenza-infected A549 cells (SRP113333) and Zika virus-infected monkey Vero cells (PRJEB62471, ERP147561). The reference panels were 972 highly translated mRNAs (GENCODE v44) for the three-study analysis and 232 mRNAs for the blinded analyses.
- **Method:** Custom programs identified footprints that spanned deletions of 4–400 nucleotides. The three-study analysis used distinct footprints of 27–32 nucleotides that could not be aligned without a gap. Their A sites were placed 15–17 nucleotides from the 5′ end, and stop and sense codons were compared by one-sided Fisher test. Junction peptides were sought in public proteomes, 114,817 cataloged immune peptides, and public mass spectra. Criteria for the blinded analyses, the influenza test, and the control for ligation after lysis were set in advance. Excluding RNase L-independent junctions was part of the overall design but not of the criteria for the blinded analyses. The Vero cell analysis was exploratory.
- **Outputs:** Distinct junctions were counted per run, and junction footprints were expressed per million coding footprints. Junction-created stop and sense codons were tallied inside and outside the A site.

### E4. Bulk RNA-seq of patients’ blood also reveals deletion junctions, which are more frequent after interferon treatment and in interferon-high lupus.

Interferon induces the oligoadenylate synthetase (OAS) enzymes that activate RNase L. Consistent with such activation, junctions between two RNase L cleavage motifs became more frequent in the whole blood of all 21 patients given pegylated interferon for chronic hepatitis B. The increase was about 10-fold by week 5, compared with 1.4- to 1.7-fold for control junctions without the motifs at both sites (Fig. 5a). Likewise, neutrophils from interferon-high lupus patients had 3.5 junction reads per million colinear (unsplit) reads, compared with 0.16 in interferon-low healthy donors (Fig. 5b). In a single, incomplete comparison, these junctions did not clearly coincide with those previously attributed to aberrant splicing in lupus neutrophils [11][12]. Junction frequency was also related to two genetic variants. Among the treated hepatitis B patients, each copy of the *OAS1* rs10774671 G haplotype was associated with 0.45 times as many junctions (interval 0.34–0.61) for a given interferon response score. Across 14 public studies, 17 people heterozygous for the *RNASEL* nonsense allele E265X had about half as many junctions as noncarriers (ratio 0.52, interval 0.28–0.76). These associations suggest that the junctions in people also derive from RNase L cleavage.

![Below a drawing that links interferon through OAS and RNase L to a deletion junction, two bar charts show that junctions between two RNase L motifs rose about 10-fold in the blood of 21 interferon-treated hepatitis B patients, against 1.4- to 1.7-fold for control junctions, and that interferon-high lupus neutrophils had 3.5 junction reads per million, against 0.16 in interferon-low healthy donors.](figures/ev-people-chart.svg)

**Fig. 5.** Deletion junctions, which join two RNase L cleavage motifs (UU or UA), are more frequent after interferon treatment and in interferon-high lupus, consistent with RNase L activation by oligoadenylate synthetase (OAS). (a) In whole blood from 21 interferon-treated hepatitis B patients, deletion junctions (one UG motif allowed) rose about 10-fold by week 5, compared with 1.4- to 1.7-fold for control junctions lacking the motif pair. (b) Neutrophils from interferon-high lupus patients had 3.5 junction reads per million unsplit reads, compared with 0.16 in those from interferon-low healthy controls. Other lupus cohorts, mostly sampled as whole blood, showed no comparable increase.

**Limitations.** Deletion junctions do not show ligation or translation in cells, because they could arise during sample preparation. Other lupus cohorts (mostly whole blood) and interferon-treated hepatitis C liver showed no comparable increase in junctions.

- **Data:** Human blood RNA-seq (D5); *OAS1* rs10774671 genotypes; *RNASEL* null-allele carrier RNA-seq
- **Inputs:** Whole-blood RNA-seq of 21 patients with chronic hepatitis B, before and during pegylated interferon treatment, came from GSE334869. Neutrophil RNA-seq came from patients and healthy donors (GSE261866 and GSE326777, shared libraries counted once) and from healthy cells given interferon in culture (GSE326770). Hepatitis C liver biopsies came from SRP078450 and other public cohorts.
- **Method:** Junctions were counted in cDNA reads with custom programs. In neutrophils, both cuts had to follow UU or UA, whereas in hepatitis B, one cut could follow UG. Sample labels were known for the neutrophil count shown. Fold changes in hepatitis B were calculated within patients. Genotypes were called from RNA reads, and E265X carriers were compared with matched noncarriers. The four tests of further carriers were specified in advance.
- **Outputs:** Junction rates were calculated for each condition or genotype, with fold changes per patient and rate ratios per haplotype copy or carrier group.

## Validation

_None._

## Follow-ups

*If human cells religate and translate mRNAs cleaved by the antiviral enzyme RNase L…*

### Q1. Has any mRNA evolved to be spliced by RNase L, as *XBP1* is by IRE1?

Antiviral cleavage that destroys many mRNAs might also switch a few on. In mammals, IRE1, a relative of RNase L, degrades some mRNAs but splices *XBP1* [13], which is cut twice and religated to encode a transcription factor. RNA structure helps decide between these fates [14] in yeasts, and in animals the cut *XBP1* exons zip into a stem that aligns their ends [15]. Some RNase L junctions recur, and any that are flanked by conserved stems could reveal functional proteins made only during the antiviral response.

### Q2. Does seamless repair of cut mRNAs set how much RNase L activity a cell can survive?

A potentially lethal defense needs a way to tolerate false alarms. RNase L can kill human cells lacking the RNA editor ADAR1 [16], apparently in response to their own RNA, and RNA fragmentation by RNase L triggers death-promoting signaling [10]. Yet mammalian cells can seamlessly join ribozyme-cut mRNAs [17], so RNase L-dependent deletions may be rare traces of a ligase that mostly reseals single cuts. An answer could show that cells treat broken mRNA like broken DNA, repairing mild damage and dying when overwhelmed.

## Data sources

### D1. A549 RNA-seq knock-outs

*Homo sapiens* A549 cells, wild type and RNase L knockout, untreated, 2-5A or poly(I:C); HEK293 lysates and RNase A-treated purified RNA as controls

- [PRJNA510831](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA510831)
- [SRP173964](https://www.ncbi.nlm.nih.gov/sra/?term=SRP173964)
- [PRJNA1021271](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021271)
- [SRP587888](https://www.ncbi.nlm.nih.gov/sra/?term=SRP587888)
- [GSE324550](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE324550)
- [SRP564862](https://www.ncbi.nlm.nih.gov/sra/?term=SRP564862)

### D2. A549 direct RNA

Nanopore direct RNA of wild-type and *XRN1* knockout A549 cells with and without 2-5A

- [PRJNA1269731](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1269731)

### D3. A549 ribosome footprints

Ribosome profiling of A549 cells: knockout, re-expressed active or inactive RNase L, 2-5A, poly(I:C), influenza; Zika virus-infected Vero cells

- [PRJNA663848](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA663848)
- [PRJNA1021597](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021597)
- [PRJNA1269731](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1269731)
- [SRP113333](https://www.ncbi.nlm.nih.gov/sra/?term=SRP113333)
- [PRJEB62471](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB62471)
- [ERP147561](https://www.ncbi.nlm.nih.gov/sra/?term=ERP147561)

### D4. Fused human-mouse cells

RNA-seq of human B cells fused to *Mus musculus* embryonic stem cells

- [GSE114238](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE114238)

### D5. Human blood RNA-seq

Whole blood of hepatitis B patients on peg-interferon; neutrophils of lupus, arthritis, Sjögren’s, and healthy donors; hepatitis C liver biopsies

- [GSE334869](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE334869)
- [GSE261866](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE261866)
- [GSE326777](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326777)
- [GSE326770](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326770)
- [SRP078450](https://www.ncbi.nlm.nih.gov/sra/?term=SRP078450)

## References

1. Burke et al. 2019, Molecular Cell. “RNase L Reprograms Translation by Widespread mRNA Turnover Escaped by Antiviral mRNAs.” The study reported that RNase L drove widespread degradation of cellular mRNAs after dsRNA exposure, lowering bulk translation, while antiviral mRNAs escaped this turnover. [Link](https://doi.org/10.1016/j.molcel.2019.07.029)
2. Karasik et al. 2021, Nucleic Acids Research. “Activation of the antiviral factor RNase L triggers translation of non-coding mRNA sequences.” Ribosome profiling of RNase L-activated human cells showed cleavage-dependent increases in translation of internal coding-sequence ORFs and UTR ORFs, implicating translation of mRNA decay fragments. [Link](https://doi.org/10.1093/nar/gkab036)
3. Karasik et al. 2026, RNA. “Stalled translation on transcripts cleaved by RNase L activates signaling important for innate immunity.” Nanopore and ribosome profiling of RNase L-activated human cells showed persisting, ribosome-bound 3′ mRNA fragments and ribosomes stalled at cleaved ends; the preprint version proposed altORF peptides as possible epitopes. [Link](https://doi.org/10.1261/rna.080699.125)
4. Nemudraia et al. 2024, Science. “Repair of CRISPR-guided RNA breaks enables site-specific RNA excision in human cells.” Site-specific RNA breaks made by type-III CRISPR complexes in human transcripts were repaired in human cells, enabling programmable deletions that restored gene function. [Link](https://doi.org/10.1126/science.adk5518)
5. Colognori et al. 2026, bioRxiv. “Spligation enables programmable chimeric RNA generation in living cells.” In human cells, *Streptococcus thermophilus* Csm cutting two sites excised RNA segments up to about 300 nucleotides, with RtcB fusion enhancing re-ligation, though cis versus trans ligation was unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13001472/)
6. Wirth et al. 2026, bioRxiv. “Eukaryotic tRNA ligases mediate RNA break repair.” Direct RNA sequencing showed that human RTCB and fungal Trl1 repair breaks in rRNA and other structured RNAs, restoring translation by repaired ribosomes. [Link](https://doi.org/10.64898/2026.05.26.727988)
7. Kovanich et al. 2025, Journal of Proteome Research. “Analysis of the Porcine Reproductive and Respiratory Syndrome Virus Nucleocapsid Interactome.” Mapping the PRRSV nucleocapsid interactome found RNA-dependent binding to RTCB, whose knockdown cut viral yield 98-fold, and proposed tRNA ligase repair of RNase L-cleaved viral RNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12604043/)
8. Takenaka et al. 2026, bioRxiv. “RNase L Regulates Antiviral Responsiveness through Cleavage of XBP1 mRNA.” The study proposed that RTCB repairs tRNA halves cut by RNase L and found lower RNase L levels after prolonged RTCB knockdown. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13041845/)
9. Moldovan et al. 2019, Proceedings of the National Academy of Sciences. “RNA ligation precedes the retrotransposition of U6/LINE-1 chimeric RNA.” The study reported U6 RNA joined to LINE-1 RNA by RTCB, and listed RNase L among four nucleases that could cut the LINE-1 RNA, leaving the nuclease unidentified. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6789731/)
10. Karasik et al. 2024, Cell Reports. “Endonucleolytic RNA cleavage drives changes in gene expression during the innate immune response.” Matched RNA-seq and ribosome profiling of wild-type and *RNASEL*-knockout A549 cells showed RNase L cleavage activated ZAKα, JNK, and p38, and altered translation efficiency. [Link](https://doi.org/10.1016/j.celrep.2024.114287)
11. Najjar et al. 2025, ACR Open Rheumatology. “Altered Protein Structures and Neoepitopes in Lupus Neutrophils From Dysregulated Splicing of Messenger RNA.” The study reported unannotated splice junctions in neutrophils of adults with lupus, some predicted to encode neoepitopes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11725403/)
12. Nature 2026. “T and B cells recognize splicing-derived neutrophil neoantigens in lupus.” The study reports T cells and IgG that recognize sequences made by aberrant splicing in lupus neutrophils. [Link](https://www.nature.com/articles/s41586-026-11219-7)
13. Bhattacharyya 2014, Frontiers in Microbiology. “Can’t RIDD off viruses.” A review described how mammalian IRE1 used a nuclease domain homologous to that of RNase L both to splice *Xbp1* mRNA and to degrade selected transcripts. [Link](https://doi.org/10.3389/fmicb.2014.00292)
14. Li et al. 2018, eLife. “Engineering ER-stress dependent non-conventional mRNA splicing.” RNA structural features separated Ire1 splicing substrates from decay substrates in two yeasts, and a *Schizosaccharomyces pombe* cleavage substrate was engineered into a splicing substrate. [Link](https://doi.org/10.7554/elife.35388)
15. Peschek et al. 2015, EMBO Reports. “A conformational RNA zipper promotes intron ejection during non‐conventional XBP1 mRNA splicing.” A conformational change in *XBP1* mRNA ejected the intron and zipped the exons into a stem that juxtaposed their ends for ligation, through features conserved across animals. [Link](https://doi.org/10.15252/embr.201540955)
16. Li et al. 2017, eLife. “Ribonuclease L mediates the cell-lethal phenotype of double-stranded RNA editing enzyme ADAR1 deficiency in a human cell line.” In human A549 lung cancer cells, disabling *RNASEL* rescued the lethality of *ADAR1* deletion, suggesting that endogenous double-stranded RNA caused death through the RNase L pathway. [Link](https://doi.org/10.7554/elife.25687)
17. Lindley et al. 2024, Science. “Ribozyme-activated mRNA trans-ligation enables large gene delivery to treat muscular dystrophies.” Ribozyme cleavage of two separate mRNAs led to their scarless ligation and translation into full-length protein, an activity that was optimized in mammalian cells. [Link](https://doi.org/10.1126/science.adp8179)

## Related conjectures

- [322. The cytokinesis protein MITD1 may promote motif-specific mRNA excision events in human cells](../../03-splicing/322-mitd1-and-mrna-deletions/conjecture.md)
- [186. Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments](../../03-splicing/186-circular-rnas-in-molds/conjecture.md)
- [258. Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack](../../06-mobile-dna/258-trinucleotides-missing-from-algal-viruses/conjecture.md)
- [213. Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs](../../03-splicing/213-viral-ribozymes-and-host-rna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/26

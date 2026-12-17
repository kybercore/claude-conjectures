---
id: 250
title: "Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "Code and translation", "Marine", "RNA editing and modification", "Genetic code and translation", "Stop codons", "Protists", "RNA biology", "Protistology", "Radiolaria", "Collodarian radiolarians (Thalassicolla, Collozoum, Rhaphidozoum)", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads"]
related: [70, 40, 148, 86]
version: 1
released_at: "2026-12-17T16:21:28Z"
source: "https://conjectures.claude.com/genome-gazing/250"
---

# 250. Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing

## Teaser

In ocean plankton samples, genes of radiolarians and their relatives contain premature stop codons at positions where most of the RNA encodes tryptophan.

## Significance if true

A premature stop codon usually disables a gene by truncating its protein. RNA editing can remove such stops, but editing enzymes whose site recognition is known find their targets through a sequence motif, an RNA structure, or a guide RNA. If the conjecture is correct, an RNA editor in collodarian radiolarians, a group of marine protists, would instead use the reading frame to find inherited stops and convert them to tryptophan codons. A cell could thus live with broken genes by repairing only their transcripts.

## Summary

Some organelles appear to read internal stop codons as amino acids [1], whereas others remove them by RNA editing [2][3]. In mitochondria of paradinids, which are rhizarian relatives of radiolarians, genes interrupted by many in-frame stops have extensively edited transcripts [4]. Editing also acts on nuclear-encoded mRNAs [5], and in the fungus *Fusarium* it converts premature stops to the tryptophan codon UGG [6][7]. Pooled plankton DNA and RNA from Tara Oceans now show that genes of radiolarians and their relatives likewise contain premature stops where the RNA mostly has UGG. At selected positions in one sample, 92% of DNA fragments had the stop, compared with only 15% of RNA fragments (Fig. 1a, b). RNA from one sample of the collodarian *Collozoum* further links the presence of UGG to the reading frame. UGG replaced stops more often when apparent splicing errors shifted them into frame, whereas it replaced inherited stops less often on frameshifted molecules, both upstream and downstream of the shift. Collodarians may thus use the reading frame to find inherited stops in nuclear-encoded mRNAs and edit most of them to UGG, restoring tryptophan (Fig. 1a).

![A premature stop truncates a typical cell's protein, whereas a proposed collodarian RNA editor turns an in-frame UAG, but not an out-of-frame one, into UGG to give a full-length protein, and bars below show the stop in 92% of plankton DNA fragments but 15% of RNA fragments, and UGG at 13.7% of Collozoum stops shifted into frame against 0.4% of out-of-frame controls.](figures/figure.svg)

**Fig. 1.** Collodarian radiolarians may use the reading frame to edit inherited premature stops to the tryptophan (Trp) codon UGG. (a) A premature stop typically truncates the protein, whereas the proposed frame-dependent editor would restore tryptophan and leave out-of-frame stops, which span two codons (boxes), unedited. Solid lines mark observations, dashed lines mark proposals, and UAG represents any stop. (b) In one pooled plankton sample, 92% of 536 DNA fragments but 15% of RNA fragments had the stop (blue) at 297 positions selected for having both stop and UGG in RNA. These positions lie in genes of radiolarians and their relatives, which are not proven to be collodarian. (c) Where apparent splicing errors shifted the frame in RNA from one sample of the collodarian *Collozoum*, UGG replaced 13.7% of the new frame’s first stops, compared with 0.4% of out-of-frame control stops. This excess was 36-fold, or 14-fold when the controls came from the same fragments.

## Outcome

_None._

## Evidence

### E1. In pooled plankton DNA, genes of radiolarians and their relatives contain premature stops where RNA from the same samples mostly has the tryptophan codon UGG.

Many collodarian mRNAs occur in two versions, with either a stop or UGG at the same position. At Tara Oceans station 148, positions with both versions had the stop in 92% of DNA fragments but only 15% of RNA fragments, a difference that equally expressed alleles would not produce (Fig. 1b). Such stops appear to be inherited, because those found in the Pacific recurred at this Atlantic station (35 of 38 covered positions). In a larger test, metagenomic DNA from 13 samples was matched to transcripts of the collodarian *Collozoum*. The DNA often had a stop where the transcripts encode tryptophan (1,066 of 4,116 matches), but seldom at out-of-frame TGG triplets (62 of 1,552 matches; Fig. 2a). Even where the DNA showed only the stop, RNA from the same samples nearly always had UGG (10,792 of 11,292 matches, compared with 173 of 460 at out-of-frame triplets, likewise chosen as TGG in the transcripts; Fig. 2b). To account for the UGG, rare intact gene copies would need an estimated 7- to 800-fold higher expression than stop-bearing copies. Alternatively, editing could convert adenosine to inosine [4][7], which is sequenced as G but hinders cDNA priming. Indeed, random priming was about one-third less frequent on the G of apparently edited stops than on gene-encoded UGG. This priming deficit, seen at two stations, suggests that intact copies are not the main source of UGG at inherited stops.

![Bars beside in-frame and out-of-frame alignments of DNA and RNA show that plankton DNA has a stop in 26% of matches at tryptophan codons against 4% at out-of-frame control triplets, and that, where DNA has only the stop, RNA from the same samples has UGG in 96% of matches against 38% at the controls.](figures/ev-inherited-chart.svg)

**Fig. 2.** Pooled plankton DNA often has premature stops where RNA mostly has the tryptophan codon UGG. (a) DNA from 13 samples was compared with transcripts of the radiolarian *Collozoum*. The DNA has a stop, such as TAG, in 1,066 of 4,116 exact 31-nucleotide matches at tryptophan codons (in frame), compared with 62 of 1,552 in the out-of-frame control, where UGG spans two codons. (b) Where the DNA shows only the stop, RNA from the same samples has UGG in 10,792 of 11,292 in-frame matches, compared with 173 of 460 in the out-of-frame control.

**Limitations.** The UGG could still come from rare intact gene copies, because inosine was not detected directly. The excess of DNA stops where *Collozoum* transcripts encode tryptophan was not reproduced with transcripts of another collodarian, *Rhaphidozoum*.

- **Data:** Tara Oceans DNA (D5); Tara Oceans RNA (D4); EukProt proteins
- **Inputs:** Tara Oceans metagenomes and metatranscriptomes from the same filters (180–2,000 µm fraction), including Pacific station 131 and Atlantic station 148 (DNA run ERR1726889 and RNA run ERR1719193). The 13-sample test used 16 DNA runs from 13 filters (one, at station 93, of the 5–20 µm fraction) and transcripts of one *Collozoum* sample (ERR2034987). Further inputs were other Tara DNA runs, five amplified metagenomes from single plastic pieces, two unamplified metagenomes from plastic biofilm, and public contigs of at least 300 nucleotides (release 20260129).
- **Method:** For the station comparisons, a custom program aligned DNA to RNA contigs, which were classified by their best DIAMOND match in EukProt. A position was selected if its contig had UGG and at least two, and at least 5%, of its RNA fragments had a stop. At station 148, these positions lay in 229 genes matching Rhizaria (radiolarians and their relatives). The 13-sample test counted exact 31-mer matches at 18,887 in-frame TGG codons and 6,000 out-of-frame TGG triplets. Its threshold (a fivefold excess of stops in frame) was preset, but these two sets of sites were not. Priming events were pooled over 1,046 stops, and the haplotype test compared the variants linked to the stop in DNA with those linked to UGG in RNA. The station 148 count, the priming and haplotype tests, and the threshold for amplified DNA were all preset. The correction applied to the haplotype test was exploratory.
- **Outputs:** Counts of stop and tryptophan codons in DNA and RNA, by position and frame, and the ratio of observed to expected priming events at each station.

### E2. In RNA-seq of one *Collozoum* sample, UGG replaces stops more often when they are shifted into frame and replaces inherited stops less often on frameshifted molecules.

If premature stops trigger editing, as they are proposed to trigger gene repair in *Escherichia coli* [8], a stop triplet should be edited only when it is in frame. This prediction was tested on RNA fragments with a gap that resembles a splicing error. By shifting the frame, such a gap can turn out-of-frame stop triplets into premature stops. In the collodarian *Collozoum*, UGG replaced the first stop of the new frame 36 times as often as it replaced the controls, which were out-of-frame stop triplets (*P* = 4 × 10⁻⁶⁸; Figs. 1c, 3a). The excess involved all three stop codons and was still 14-fold when the controls came from the same fragments. It recurred in radiolarians and their relatives at two Tara Oceans stations in the Pacific, but was not significant in the noncollodarian radiolarian *Eucyrtidium* or in animals. Conversely, a gap can move an inherited stop out of frame, where it should escape editing. In *Collozoum*, UGG replaced such stops in only 3 of 50 fragments, compared with 40 of 54 fragments in which the gap preserved the frame. The gain of UGG in frame is thus consistent with editing that depends on reading frame, whereas the loss affects frameshifted molecules as a whole (Fig. 3b).

![Bars above small RNA drawings show that UGG replaces stops at 13.7% of positions where a gap shifts them into frame, 36 times the 0.4% of out-of-frame controls, and replaces inherited stops in 92% of fragments without a frameshift against 29% upstream and 8% downstream of one.](figures/ev-shift-chart.svg)

**Fig. 3.** In RNA from one *Collozoum* sample, replacement of stops (UAG shown) by UGG varies with frameshifts at gaps resembling splicing errors. (a) UGG replaces the new frame’s first stop at 63 of 460 positions, compared with 96 of 25,230 for out-of-frame control stops. (b) In a separate analysis, UGG replaces inherited stops (mid-gene positions with both stop and UGG reads) less often both before frameshifting gaps (in frame, 19 of 65 fragments) and after them (out of frame, 7 of 86) than before control gaps that keep the frame (99 of 108). Scales differ between panels.

**Limitations.** Variant gene copies plus mRNA decay could mimic frame-dependent editing. The in-frame UGG excess was smaller or absent in most other ocean samples and in the collodarians *Thalassicolla* and *Rhaphidozoum*.

- **Data:** Collozoum, Eucyrtidium RNA (D2); Thalassicolla RNA reads (D1); Tara Oceans RNA (D4)
- **Inputs:** RNA-seq of *Collozoum* sp. (ERR2034987, 97.9 million reads), *Thalassicolla nucleata* (SRR7533167), *Rhaphidozoum* (ERR3497288), and *Eucyrtidium acuminatum* (ERR2034991). Tara Oceans metatranscriptomes from Pacific stations 131 (ERR1719419 and ERR1719202, one sample) and 93 (ERR1719320) and from two Atlantic samples (ERR1719280 and ERR1719193).
- **Method:** A custom program found frameshifted fragments. An alignment gap was counted as splice-like if it was at least 4 nucleotides long and had GU at its start or AG at its end. Inherited stops were mid-gene positions with both stop and UGG reads, and the controls were out-of-frame stop triplets and animal contigs. Separate counts used an alternative control, the gapped reads that move a triplet into the third frame. The preset thresholds were a fivefold excess of UGG at stops entering the frame and less than half the usual UGG at stops leaving it. The Pacific samples also had to reach *P* < 0.001 and a minimum of five positions at station 131 or four distinct stops at station 93. The count of inherited stops upstream of splice-like gaps (deletions only) used separately selected ERR2034987 contigs and a separate aligner. These contigs were at least 400 nucleotides long and 30-fold deep, with 30–50% G+C and an open frame of at least 100 codons. Each stop was classed as upstream or downstream of the gap, and each distinct fragment was counted once.
- **Outputs:** Counts of fragments with a stop or UGG at the first stop of each new frame and at each inherited stop shifted out of frame.

### E3. In RNA-seq of three collodarians, UGG also replaces near-stop codons (one substitution from a stop) more often in frame, but common new stop alleles mostly remain unchanged.

Frame-dependent editing should act on new stops as well as inherited ones. For example, if a substitution in DNA or RNA turned CAG into UAG, editing would convert this new stop to UGG. Near-stop codons such as CAG should therefore occasionally become UGG, but mainly when they lie in frame. Indeed, UGG replaced CAG, CGA, or CAA at 78 in-frame positions in *Collozoum*, compared with 8.5 predicted from the out-of-frame rate (Fig. 4a). A wider set of near-stop codons gave two- to threefold in-frame excesses in reanalyzed *Thalassicolla* reads [9] and in one *Rhaphidozoum* sample (Fig. 4a). The excess was absent from G+C-rich contigs of the noncollodarian radiolarian *Eucyrtidium* and from the algal symbiont of *Thalassicolla*. If the excess reflects rescued nonsense mutations, positions with UGG should also have a stop allele. However, few did, either in *Collozoum* (2 of 78 positions) or in DNA from one Tara Oceans station (3 of 47 positions). Conversely, at least 10% of the new stop alleles that were common in the *Collozoum* reads were expected to show UGG in two or more fragments, but only 1 of 187 did (Fig. 4b). The *Collozoum* excess thus does not show that mutations are rescued, and could instead reflect stops that arise in RNA rather than DNA.

![Below the proposed route from CAG through the stop UAG to UGG, bars show UGG at in-frame near-stop codons about nine times as often as expected from the out-of-frame rate in Collozoum and two to three times as often in Thalassicolla and Rhaphidozoum, whereas only 1 of 187 common new stop alleles shows UGG against at least 10% expected.](figures/ev-frame-chart.svg)

**Fig. 4.** In RNA of three collodarians, UGG appears to replace near-stop codons (one substitution from a stop) more often in frame than out of frame. Underlines mark changed bases. (a) Editing could convert new stops to UGG. In-frame positions with UGG exceed the number expected from the out-of-frame rate 9.2-fold in *Collozoum*, about 2.6-fold in *Thalassicolla* and 2.8-fold in *Rhaphidozoum*. Codon sets differ among species. (b) Of 187 common new *Collozoum* stop alleles (at least four fragments and 5% of coverage), only 1 (0.5%) shows UGG in two or more fragments, compared with at least 10% expected under editing.

**Limitations.** The default explanation for excess in-frame UGG is site-specific editing shaped by selection [10][11]. The excess was absent from confidently assigned *Rhaphidozoum* contigs but present in ocean RNA negative controls (attributed there to radiolarians and relatives).

- **Data:** Thalassicolla RNA reads (D1); Rhaphidozoum RNA reads (D3); Tara Oceans RNA (D4)
- **Inputs:** RNA-seq of four pooled *Thalassicolla nucleata* cells and their symbionts (SRR7533167, 117 million reads), with contigs assigned by G+C content to the host (30–50%) or the alga (53–72%). RNA-seq of *Collozoum* (ERR2034987), *Rhaphidozoum* (ERR3497288), and *Eucyrtidium* (ERR2034991), and two Tara Oceans metatranscriptomes (ERR1719280 and ERR1719193).
- **Method:** Custom programs counted UGG at CAG, CGA, and CAA in raw reads on the deepest contigs, and separately at a wider set of 13 near-stop codons, all at least two substitutions from UGG. In-frame counts were compared with out-of-frame rates by Poisson tests. Among the controls were the algal contigs and codon changes that do not pass through a stop. A new stop allele was counted as common if it occurred in at least four fragments and 5% of coverage. The test of these alleles in *Collozoum* and the 3-fold threshold for three codons were preset, and the 2.5-fold threshold for 13 codons in *Thalassicolla* was set separately for that count. Attributing the excess in the ocean-RNA negative controls to genes of radiolarians and their relatives was exploratory.
- **Outputs:** Observed and predicted numbers of positions with UGG, by codon and frame, and counts of fragments with the stop, UGG or the intact codon at the position of each common stop allele.

### E4. In sequence alignments, related radiolarians usually have tryptophan where collodarians have an inherited stop, but rarely where UGG replaces a near-stop codon.

Editing to UGG would restore the original amino acid only if the stop arose from a tryptophan codon. In alignments of genes from the collodarians *Thalassicolla* and *Rhaphidozoum*, related radiolarians had tryptophan at 293 of 397 inherited stops, so most of these stops do appear to have arisen from tryptophan codons. UGG at near-stop codons, which are one substitution from a stop, could likewise reflect an ancestral tryptophan codon, or it could come from a paralog that encodes tryptophan. Unlike editing of a new stop, either origin predicts that relatives often have tryptophan at the aligned position. However, relatives had tryptophan at only 4 of 270 such positions and at none of 313 matched control codons (Fig. 5). In both sets, relatives usually had the amino acid of the unchanged codon instead. These results argue against an ancestral or paralogous origin for the UGG at near-stop codons.

![Three bars, each beside an example collodarian codon, show that related radiolarians have tryptophan at 293 of 397 collodarian inherited stops, 4 of 270 near-stop codons with UGG and 0 of 313 matched control codons.](figures/ev-relatives-chart.svg)

**Fig. 5.** Related radiolarians usually have tryptophan where collodarians have inherited stops (mid-gene positions with both stop and UGG reads), but rarely where UGG replaces a near-stop codon (one substitution from a stop). The left panel shows example collodarian codons, with arrows marking replacement in RNA. Matched control codons are comparable codons without this replacement. The right panel shows that tryptophan is the relatives’ most common aligned residue at 293 of 397 inherited stops (74%), 4 of 270 near-stop codons with UGG (1.5%) and none of 313 matched control codons. Ties and stops in relatives count as tryptophan.

**Limitations.** UGG at near-stop codons could reflect site-specific editing rather than editing that depends on reading frame. This evidence is not fully independent, because the relatives’ sequences were also used in the other analyses.

- **Data:** Radiolarian relative runs (D6); Tara Oceans RNA (D4)
- **Inputs:** 450 inherited stops, 378 control codons, and 334 near-stop positions with UGG (265 in *Thalassicolla* and 69 in *Rhaphidozoum*), of which relatives covered 397, 313, and 270. Homologs came from 12 radiolarian RNA-seq runs (ERR2034987, ERR2034991, SRR7533167, ERR3497288, ERR3497282, ERR3497283, ERR3497286, ERR3497289, SRR10997211, SRR15902085, SRR15902107, SRR5929439) and from collodarian contigs of four Tara Oceans runs (ERR1719193, ERR1719419, ERR1719202, ERR1719280).
- **Method:** A custom program masked the tested position, aligned each gene with its homologs and recorded the most common residue at that position. Sequences from the same run or with more than 92% identity were excluded. For near-stop codons, the preset threshold was tryptophan at no more than 15% of at least 30 positions.
- **Outputs:** The most common residue among relatives at each position, classed as tryptophan, the amino acid of the unchanged codon, or neither.

## Validation

_None._

## Follow-ups

*If collodarians use the reading frame to edit inherited premature stops into tryptophan codons…*

### Q1. Have collodarians repurposed the machinery of nonsense-mediated decay to repair faulty mRNAs?

Most eukaryotes already use the reading frame to find and destroy mRNAs with premature stops, so repair may be a short evolutionary step. In human cells, stops far from the poly(A) tail can trigger this decay [12]. In collodarians, the decay factor UPF1 might recruit the editor to such stops, much as a partner protein lets a tRNA deaminase edit mRNA [13] in the fungus *Fusarium*. Editing that fades near the tail could reveal this link and explain how normal stop codons are spared.

### Q2. Can editing be a stepping stone to a nuclear genetic code in which UGA means tryptophan?

Genetic code changes are usually traced to the translation machinery, but editing could give a codon its new meaning first. Restorative editing facilitates the emergence of premature stops [6] in *Fusarium*, and inherited collodarian stops lie mostly where relatives have tryptophan. A UGA-reading tRNA could then be favored for rescuing unedited transcripts, making UGA mean both tryptophan and stop [14], as it appears to in one strain of the protist *Amoebophrya*. A radiolarian that decodes UGA but still edits UAG might reveal this transition in progress.

## Data sources

### D1. Thalassicolla RNA reads

RNA reads of four pooled handpicked *Thalassicolla nucleata* with their symbiotic algae

- [SRR7533167](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7533167)

### D2. Collozoum, Eucyrtidium RNA

RNA reads of one *Collozoum* colony and one *Eucyrtidium acuminatum* sample

- [ERR2034987](https://www.ebi.ac.uk/ena/browser/view/ERR2034987)
- [ERR2034991](https://www.ebi.ac.uk/ena/browser/view/ERR2034991)
- [PRJEB21821](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB21821)

### D3. Rhaphidozoum RNA reads

RNA reads of one *Rhaphidozoum* sample (a second sample of the same project, ERR3497282 to ERR3497285, holds little of the host; two of its runs served as relatives)

- [ERR3497288](https://www.ebi.ac.uk/ena/browser/view/ERR3497288)

### D4. Tara Oceans RNA

Metatranscriptomes of 180–2,000 µm plankton, stations 148, 147, 131, and 93

- [ERR1719193](https://www.ebi.ac.uk/ena/browser/view/ERR1719193)
- [ERR1719280](https://www.ebi.ac.uk/ena/browser/view/ERR1719280)
- [ERR1719419](https://www.ebi.ac.uk/ena/browser/view/ERR1719419)
- [ERR1719202](https://www.ebi.ac.uk/ena/browser/view/ERR1719202)
- [ERR1719320](https://www.ebi.ac.uk/ena/browser/view/ERR1719320)

### D5. Tara Oceans DNA

Metagenome of 180–2,000 µm plankton, station 148, same filter as its RNA

- [ERR1726889](https://www.ebi.ac.uk/ena/browser/view/ERR1726889)

### D6. Radiolarian relative runs

RNA runs of radiolarians used as relatives in alignments

- [ERR3497282](https://www.ebi.ac.uk/ena/browser/view/ERR3497282)
- [ERR3497283](https://www.ebi.ac.uk/ena/browser/view/ERR3497283)
- [ERR3497286](https://www.ebi.ac.uk/ena/browser/view/ERR3497286)
- [ERR3497289](https://www.ebi.ac.uk/ena/browser/view/ERR3497289)
- [SRR10997211](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10997211)
- [SRR15902085](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902085)
- [SRR15902107](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902107)
- [SRR5929439](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5929439)

## References

1. Macher et al. 2023, mBio. “Single-Cell Genomics Reveals the Divergent Mitochondrial Genomes of Retaria (Foraminifera and Radiolaria).” Alignments of radiolarian mitochondrial proteins suggested TGA encoded tryptophan, TAG tyrosine, and TAA occasionally tyrosine while mostly serving as the stop codon. [Link](https://doi.org/10.1128/mbio.00302-23)
2. Richardson et al. 2014, Molecular Biology and Evolution. “Genome-Wide Transcript Profiling Reveals the Coevolution of Plastid Gene Sequences and Transcript Processing Pathways in the Fucoxanthin Dinoflagellate *Karlodinium veneficum*.” In the *Karlodinium veneficum* plastid, editing removed every premature in-frame stop codon across 11 genes in polyuridylylated transcripts, including an *atpA* TGA edited to glutamine. [Link](https://doi.org/10.1093/molbev/msu189)
3. Kugita et al. 2003, Nucleic Acids Research. “RNA editing in hornwort chloroplasts makes more than half the genes functional.” In *Anthoceros formosae* chloroplasts, U-to-C conversions (433 found in total) removed all nonsense codons in 52 genes and 7 ORFs; a distant cis-recognition element was proposed. [Link](https://doi.org/10.1093/nar/gkg327)
4. Yabuki et al. 2025, Microbes and Environments. “Massive RNA Editing in Ascetosporean Mitochondria.” In paradinids, mitochondrial coding regions were fragmented by many in-frame stop codons, and their transcripts showed extensive, apparently restorative A-to-I and C-to-U editing. [Link](https://doi.org/10.1264/jsme2.ME24070)
5. Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” Nuclear transcripts of *Symbiodinium microadriaticum* showed all twelve base-substitution edit types across 1.6% of genes, with coding-region edits mostly nonsynonymous and scarcely affecting stop codons. [Link](https://doi.org/10.1371/journal.pgen.1006619)
6. Qi et al. 2024, Science Advances. “Adaptive advantages of restorative RNA editing in fungi for resolving survival-reproduction trade-offs.” In *Fusarium graminearum*, sexual-stage editing corrected premature stop codons in 71 pseudogenes, 16 needed for fruiting-body germ tissue, resolving reproduction-survival trade-offs. [Link](https://doi.org/10.1126/sciadv.adk6130)
7. Liu et al. 2016, Genome Research. “Genome-wide A-to-I RNA editing in fungi independent of ADAR enzymes.” In *Fusarium graminearum* perithecia, A-to-I editing recoded tandem in-frame UAG stops in *PUK1*, and in-frame UAG stops in 69 other pseudogene-like genes, to UGG, and was required for *PUK1* function. [Link](https://doi.org/10.1101/gr.199877.115)
8. Wang et al. 2016, bioRxiv. “A frameshift mutation is repaired through nonsense-mediated gene revising in *E. coli*.” Frameshift reversion in *E. coli* appeared to be targeted repair signaled by premature termination codons, and a nonsense-mediated gene revising model was proposed. [Link](https://doi.org/10.1101/069971)
9. Liu et al. 2019, Frontiers in Marine Science. “Transcriptome of *Thalassicolla nucleata* Holobiont Reveals Details of a Radiolarian Symbiotic Relationship.” Sequenced the holobiont transcriptome of the solitary radiolarian *Thalassicolla nucleata*, revealing a *Brandtodinium* photosymbiont and a putative Peridiniales parasite. [Link](https://doi.org/10.3389/fmars.2019.00284)
10. Kwok van der Giezen et al. 2025, Molecular Biology and Evolution. “High Conservation of Translation-Enabling RNA Editing Sites in Hyper-editing Ferns Implies They Are Not Selectively Neutral.” Across five *Salviniales* ferns, site-specific U-to-C editing removing premature stop codons and C-to-U start-codon creation were more conserved, with slower DNA reversion, suggesting selective retention. [Link](https://doi.org/10.1093/molbev/msaf241)
11. Du et al. 2026, Proceedings of the National Academy of Sciences. “Beyond gene duplication: A-to-I RNA editing–mediated stop codon readthrough modulates Dbf2 dosage to resolve pleiotropic conflicts.” In *Fusarium graminearum*, UAG stop-loss sites were edited more than UAG missense or synonymous sites, which was attributed to positive selection. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13123824/)
12. Eberle et al. 2008, PLoS Biology. “Posttranscriptional Gene Regulation by Spatial Rearrangement of the 3′ Untranslated Region.” In human cells, physical distance from poly(A)-binding protein was crucial for recognizing a stop as premature, and normal stops could trigger decay when this distance was extended. [Link](https://doi.org/10.1371/journal.pbio.0060092)
13. Feng et al. 2024, Nature Communications. “Unveiling the A-to-I mRNA editing machinery and its regulation and evolution in fungi.” In *Fusarium graminearum*, the tRNA deaminase Tad2–Tad3 edited mRNA, an ability that relied on its interaction with the sexual-stage protein Ame1. [Link](https://doi.org/10.1038/s41467-024-48336-8)
14. Bachvaroff 2019, PLoS ONE. “A precedented nuclear genetic code with all three termination codons reassigned as sense codons in the syndinean Amoebophrya sp. ex Karlodinium veneficum.” Transcript alignments suggested that one *Amoebophrya* strain read UAA and UAG as glutamine and UGA as tryptophan, while UGA also appeared to be its sole stop codon. [Link](https://doi.org/10.1371/journal.pone.0212912)

## Related conjectures

- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)
- [40. RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton](../../04-central-dogma/040-proposed-rna-editing-in-relic-nuclei/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)
- [86. *Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide](../../01-genetic-codes/086-uag-as-alanine-with-a-1-shift/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/250

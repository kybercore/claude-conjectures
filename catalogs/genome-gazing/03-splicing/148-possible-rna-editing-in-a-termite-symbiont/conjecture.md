---
id: 148
title: "In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "Gut", "RNA editing and modification", "Deaminases", "Protists", "RNA biology", "Protistology", "A-to-I RNA editing", "termite gut symbionts", "adenosine deaminases", "Oxymonad flagellate in Reticulitermes flavipes termite guts", "Microbes", "Genes and RNA", "RNA reads", "DNA reads"]
related: [70, 40, 250, 308]
version: 1
released_at: "2026-12-17T16:20:28Z"
source: "https://conjectures.claude.com/genome-gazing/148"
---

# 148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine

## Teaser

In rare copies of the flagellate’s mRNAs from one termite colony, most AU dinucleotides appear as GU, a change that would erase AUG start codons.

## Significance if true

In A-to-I RNA editing, deaminases convert adenosine to inosine, which is read as guanosine and can alter the encoded protein. These enzymes typically recognize RNA structures, such as duplexes and hairpin loops. If the conjecture is correct, a deaminase proposed to act in a termite gut flagellate would recognize a simple sequence, adenosine followed by uridine, so its targets would include the start codon, AUG. Beyond altering proteins, RNA editing could thus erase the signal that starts their synthesis.

## Summary

Even enzymes that recognize RNA structure favor certain nucleotides beside the edited adenosine [1][2][3][4][5], and editing in one fungus depends more on sequence than on structure [6]. However, natural editing is not known to single out adenosines followed by uridine (ApU sites). RNA-seq data now reveal A-to-G changes concentrated at these sites in some dissected guts of the termite *Reticulitermes flavipes* (Fig. 1a). The affected mRNAs trace to a single gut symbiont, an oxymonad flagellate. In one termite colony, rare copies of these mRNAs are changed at 67–93% of their ApU sites (counted in raw reads) but at few other adenosines (Fig. 1b). The changes turn AUG into GUG, and they extend to sites created by splicing, as expected of a process acting on RNA. In some termite guts, an unidentified deaminase may therefore edit the oxymonad’s mRNAs and erase their start codons, selecting adenosines by the following nucleotide rather than by RNA structure (Fig. 1a).

![A typical deaminase edits an adenosine in an RNA hairpin, whereas an unidentified deaminase may edit adenosines followed by U in rare copies of an oxymonad mRNA and turn the AUG start codon into GUG, with bar charts showing that the changes concentrate at ApU sites and extend to sites created by splicing.](figures/figure.svg)

**Fig. 1.** An unidentified deaminase may edit an oxymonad flagellate's mRNAs at adenosines followed by uridine (ApU sites) in some *Reticulitermes flavipes* termite guts. (a) Typical adenosine-to-inosine (A-to-I) editing targets RNA structure and keeps the start codon, whereas the proposed deaminase would target ApU sites in rare mRNA copies, erasing start codons and reducing protein synthesis. Inosine is read as G. Solid lines mark observations, and dashed lines mark proposals. (b) In one colony, assembled transcripts selected for heavy ApU change have G at 98% of ApU sites, compared with 9%, 10%, and 6% of adenosines followed by A, C, and G (other adenosines, the control). In raw reads, changed copies have G at 67–93% of ApU sites, depending on how the copies were selected. (c) All 8 ApU sites created by splicing (solid arrow) are read as G, compared with 4 of 37 other adenosines at exon junctions (control), suggesting that the changes arise in RNA after splicing. A-to-G, adenosines read as G.

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq of termite guts from two laboratories reveals rare mRNA copies in which most adenosines followed by uridine are read as G.

In one gut of a *Reticulitermes flavipes* colony (the main colony), the assembled transcripts (contigs) included 725 pairs, each comprising an mRNA and a copy of it with A-to-G changes. Whereas hyper-editing by ADAR is influenced by the nucleotide before an adenosine [3][7] and favors G or A after it [3], these changes depended mainly on a U after the adenosine. In contigs selected as heavily changed, 97% of adenosines followed by uridine (ApU sites) were read as G, compared with about 8% of other adenosines (Fig. 2a). Accordingly, nearly every AUG in these contigs (98%) was read as GUG, implying loss of start codons, because A-to-I editing of a reporter’s start codon lowered its output by about 80% in vitro [8]. In the main colony’s raw reads, too, changed molecules had G at most of their ApU sites (67–93%, depending on how the molecules were selected; Fig. 2b). The pattern recurred in a few molecules from a second laboratory’s colony (58–97% of ApU sites; Fig. 2b). In the sample from that colony, the changes lay almost entirely on the mRNA strand (40 of 42 stranded reads, from 24 fragments). This bias favors an origin in RNA, because changes made in double-stranded DNA would be expected to affect both strands, although transcription by a phage polymerase can bias a DNA deaminase toward one strand in vitro [9]. Further support came from ApU sites that arise only when exons are joined. All 8 of these sites were changed, compared with 4 of 37 other adenosines at exon junctions, showing that the change can follow splicing (Fig. 1c).

![Columns above an mRNA and its changed copy show 98% of adenosines followed by U read as G in heavily changed contigs, against 9%, 10% and 6% of those followed by A, C and G, beside ranges of 67–93% in the main colony's raw reads and 58–97% in a few molecules from a second laboratory.](figures/ev-editing-chart.svg)

**Fig. 2.** Rare mRNA copies in *Reticulitermes flavipes* guts have most adenosines followed by uridine (ApU sites) read as G. (a) In main-colony contigs selected for heavy ApU change, 8,894 of 9,110 non-independent ApU sites (98%, or 97% by a separate count) are read as G, compared with 9%, 10%, and 6% of adenosines followed by A, C, and G (control). Example sites appear below. (b) Changed copies have G at 67–93% of ApU sites in the main colony's raw reads, depending on how molecules were selected, and at 58–97% in a few molecules from a second laboratory's colony.

**Limitations.** The changes could reflect unregulated deamination in a few dying, stressed, or infected cells rather than editing. Partly changed reads, expected to number under 10% of fully changed reads, reached 18–41% in the main colony.

- **Data:** Termite gut RNA-seq (D1); Second laboratory gut RNA (D2)
- **Inputs:** Six *R. flavipes* gut RNA-seq runs were analyzed as raw reads and assembled contigs. Project PRJNA715376 supplied poly(A)+ (SRR14212488, SRR14212501) and poly(A)− (SRR14212531, SRR14212536) libraries from two guts of the main colony (a control and one whose fauna had been removed and reestablished). The same project supplied a gut from colony 16A23b (SRR14212499), and the remaining run came from the second laboratory (SRR33480224, from PRJNA1198669).
- **Method:** A custom program matched changed contigs to unchanged ones. The mRNA strand was identified from stranded reads and open reading frames, and at most 10% of changed molecules were expected on the opposite strand. In raw reads, the rate of change at ApU sites was estimated from 24-mer counts and from reads in which at least two of four such sites were changed. It was also measured by selecting molecules on one part of their sequence and counting changes in the remainder. The controls were A-to-G changes at other adenosines, T-to-C changes, and opposite-strand (ApU-to-ApC) changes. The indirect test for inosine compared the frequency of random priming at changed adenosines with that at genomic guanosines. Genes were classified by eye.
- **Outputs:** A-to-G rates by flanking nucleotide and splice-junction type, the strand of each read, and the share of changed copies by gene class.

### E2. Read depth and protein phylogeny trace the changed copies to one gut symbiont, an oxymonad flagellate related to *Pyrsonympha*.

Because transcripts from one organism should vary together in abundance, the affected mRNAs were assigned to source organisms by the read depth of their unchanged copies across eight guts. Of the 178 contigs that could be assigned in this way, 167 tracked a single organism, which a tree of 19 proteins identified as an oxymonad, sister to a *Pyrsonympha*-like flagellate from the same gut (Fig. 3a). Changes introduced during library preparation or sequencing should affect every organism in a library, so the oxymonad was then compared with the parabasalids (another group of gut flagellates) and the termite. Among conserved genes, 9 of the oxymonad’s 112 contigs had a changed copy, whereas none of the 66 parabasalid and 81 termite contigs did (Fig. 3b). At the oxymonad’s rate, about 12 of those contigs would have had a changed copy, so the restriction to the oxymonad argues against a technical artifact.

![Bars and a two-tip tree show that 167 of 178 affected contigs track one oxymonad, sister to a Pyrsonympha-like flagellate, and that 9 of 112 conserved-gene contigs of the oxymonad have a changed copy, against 0 of 66 in parabasalids and 0 of 81 in the termite, where an artifact would give about 12 in all.](figures/ev-owner-chart.svg)

**Fig. 3.** In termite guts, mRNA copies with A-to-G changes trace to one oxymonad flagellate. (a) Of 178 affected contigs (assembled transcripts) assigned to organisms by read depth across eight guts, 167 track the oxymonad, sister to a *Pyrsonympha*-like flagellate. (b) Among conserved genes, 9 of 112 oxymonad contigs have a changed copy, whereas none do in two same-library controls: parabasalids (other gut flagellates) and the termite. The dashed bar shows the roughly 12 such contigs expected in both controls combined if a technical artifact affected them at the oxymonad's rate.

**Limitations.** The changed copies could instead belong to a sister lineage or a few cells infected by a symbiont or virus. Searches that included known editing families [2][10][11] found no convincing candidate enzyme.

- **Data:** Pyrsonympha single cells (D5); Termite gut RNA-seq (D1)
- **Inputs:** Read depths came from eight guts, and the tree was based on a 2,251-column alignment of 19 proteins. Three single-cell runs (SRR37537400, SRR37537401, SRR37537402) supplied the *Pyrsonympha* sequences, and one gut library supplied the conserved-gene contigs. The enzyme search covered 457 deaminase-like and polymerase-like contigs in 12 runs, and the families considered included ADAR, TadA, DYW, and OLD. The oxymonad’s TAD2 was examined in 69 RNA runs that included three affected colonies.
- **Method:** Contigs whose read depths varied together across guts were assigned to the same organism. The tree was built with FastTree (LG+G model), and ribosomal proteins were also compared with those of the *Pyrsonympha* cells. Each candidate enzyme was scored against Pfam families, and its read depth was compared between affected and unaffected guts.
- **Outputs:** The source of each contig, the position of the oxymonad in the tree, the number of contigs with a changed copy in each organism, and the Pfam score and read depth of each candidate enzyme.

### E3. A wider RNA-seq survey finds the changed copies in only some dissected *R. flavipes* guts and not in whole termites.

To measure how widely the change occurs, raw RNA-seq reads were searched for short windows of the oxymonad’s mRNAs, either unchanged or changed at every adenosine followed by uridine (ApU site). In one gut of the strongly affected main colony, about 2% of the matching reads were changed (in genes chosen for having a changed copy; under 1% in unselected mRNAs), whereas guts from two other colonies were only weakly affected (Fig. 4a). A broader screen of 212 other sequencing runs with at least 20,000 oxymonad marker reads did not find a second strongly affected colony. A widespread change should also have appeared in whole termites sequenced by a third laboratory, but all 73,893 of their matching read pairs (summed over contigs) were unchanged (Fig. 4a). This contrast between guts and whole termites could be due to dissection, yet four other dissected guts were nearly free of the change. Because a search for fully changed windows seldom detects partial changes, these four guts were also searched for changes at any two ApU sites. A sample of their reads contained only one changed molecule, whereas 17 would be expected at the rate found in a weakly affected gut (Fig. 4b). Dissection alone is therefore not enough to cause the change.

![Bars show 2.4 and 3.4 changed oxymonad reads per 100 unchanged in two dissected guts of the main colony, 0.08 and 0.02 in guts of two other colonies and 0 of 73,893 reads in whole termites, while four other dissected guts gave 1 changed molecule against 17 expected at the rate in a weakly affected gut.](figures/ev-survey-chart.svg)

**Fig. 4.** Oxymonad mRNAs with A-to-G changes were found in only some dissected *Reticulitermes flavipes* guts. (a) Bars show reads changed at every ApU site (adenosine followed by uridine) in windows of selected genes, per 100 unchanged reads. Two main-colony guts gave 2.4 (2,473 changed vs. 103,858 unchanged) and 3.4 (1,317 vs. 38,288), whereas two weakly affected guts gave 0.08 (8 vs. 9,750) and 0.02 (6 vs. 29,811). Whole termites from other colonies gave none. (b) Sampled reads from four other guts contained 1 molecule changed at any two ApU sites, compared with 17 expected at the rate in a weakly affected gut.

**Limitations.** Handling or dying cells could explain the change, because all clear positives are dissected guts. Guts placed directly in lysis buffer lacked the change but came from other colonies, confounding handling with colony differences.

- **Data:** Termite gut RNA-seq (D1); Second laboratory gut RNA (D2); Whole-body termite RNA (D3)
- **Inputs:** RNA-seq runs of dissected guts came from project PRJNA715376 (among them SRR14212495, SRR14212494, SRR14212503, and SRR14212514). The second laboratory’s data were from gut (SRR33480224, from PRJNA1198669) and body (SRR33480226) samples, and the third laboratory’s were nine whole-termite runs (PRJNA379073; 87 Gb, including SRR5341585 and SRR5341591). Nine pools of guts placed directly in lysis buffer (PRJNA275308) and total RNA from another termite species, *R. flaviceps* (SRR39848368), were searched separately. The broader, reference-free screen covered 1,104 termite, wood-roach, and flagellate runs, including the 212 other runs with at least 20,000 oxymonad marker reads (42 labeled as gut).
- **Method:** For the first search, 3,356 windows were drawn from 297 unchanged main-colony contigs (SRR14212488), and a custom program counted the reads that matched each window in its unchanged or fully changed form. The search for changes at any two ApU sites used 22-nucleotide windows and 1.4 Gb of each run, and its expected count came from the rate in colony 16A23b. A run needed at least 5,000 unchanged reads to be evaluated. For whole termites, thresholds were specified in advance, both for wide occurrence (at least 10 changed reads on five or more contigs) and against it (none among 20,000 or more unchanged reads). The choice of windows was exploratory.
- **Outputs:** Numbers of changed and unchanged reads per run under each search.

### E4. Gut DNA reads from other colonies match the oxymonad’s unchanged mRNAs but not the changed copies.

To test whether the changed copies are transcribed from mutated pseudogenes, five DNA-sequencing runs of *R. flavipes* guts were searched for short windows of the affected mRNAs, with and without their A-to-G changes. After probable bacterial sequences and one GC-rich repeat had been excluded, 821 reads matched the windows, and all were unchanged. By contrast, about 7–25 changed reads would be expected if changed copies were as common in this DNA as in the RNA of the strongly affected main colony (0.8–3.0%, depending on the mRNAs counted). Deamination of the opposite DNA strand would leave a different trace, turning ApT (the DNA form of ApU) into ApC, but the reads did not contain these changes either. For the colonies sampled, both results argue against a genomic origin of the changed copies.

**Limitations.** The main colony’s oxymonad could still carry changed copies in its unexamined genome. The test has little power: few changed reads were expected, and other colonies mostly lack the change even in their RNA.

- **Data:** Termite gut DNA (D4); Termite gut RNA-seq (D1)
- **Inputs:** The five gut DNA runs (SRR8296335 and SRR8296337 to SRR8296340, from PRJNA509211) totaled 68 million read pairs. Two other DNA runs (SRR29409602 and a quarter of SRR32843504) were searched separately. The 5,301 query windows were 31 nucleotides long and contained four ApU sites on average. The main colony’s RNA came from SRR14212488 and SRR14212501.
- **Method:** A custom program counted the raw reads that matched each window in its unchanged, changed, or opposite-strand (ApT-to-ApC) form, allowing A or G at other adenosines. Expected counts came from the share of changed reads in RNA, either in the 310 windows found in DNA (3.0%) or in unselected mRNAs (0.8–1%). The criteria against a genomic origin were specified in advance. They required at least 20 unchanged reads covering at least 10 genes, and they did not allow changed reads to exceed 1% of unchanged reads or to outnumber opposite-strand reads. The GC-rich repeat and nine probably bacterial windows were excluded post hoc.
- **Outputs:** Unchanged, changed, and opposite-strand DNA reads per window, and expected numbers of changed reads.

## Validation

_None._

## Follow-ups

*If an ApU-selective deaminase edits an oxymonad’s mRNAs and erases their start codons…*

### Q1. Does ApU editing defend the oxymonad against RNA viruses by erasing their start codons?

A cell might fight viruses without having to tell their RNA from its own. The oxymonad could replace edited mRNAs from its DNA, whereas an edited viral RNA genome would lose its start codons permanently. Sequence-specific defenses can leave traces: RNA phages of *Escherichia coli* underuse the site cut by its nuclease MazF [12], and many human viruses underuse motifs favored by APOBEC3 deaminases [13]. Finding oxymonad viruses that avoid ApU, perhaps even at start codons, could identify this editing as a form of immunity.

### Q2. Does the deaminase also edit the initiator tRNA, making ACG a preferred start codon?

One tRNA sets where translation begins, so editing it could change which proteins a cell makes. This initiator’s CAU anticodon contains ApU and, once edited, would act as CGU and pair with ACG, a codon without ApU. In the fungus *Fusarium graminearum*, anticodon-editing enzymes can also edit mRNAs [14], and in *Escherichia coli*, initiator tRNAs with altered anticodons can start translation at matching codons [15]. An edited initiator that still carries an amino acid could show that editing redirects translation instead of halting it.

## Data sources

### D1. Termite gut RNA-seq

*Reticulitermes flavipes* dissected gut RNA from colonies 16A21, 16A23b, and others, including control guts and guts with removed or reestablished fauna

- [PRJNA715376](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA715376)
- [SRR14212488](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212488)
- [SRR14212501](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212501)
- [SRR14212531](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212531)
- [SRR14212536](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212536)
- [SRR14212499](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212499)
- [SRR14212494](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212494)
- [SRR14212495](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212495)
- [SRR14212503](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212503)
- [SRR14212514](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212514)
- [SRR14212511](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212511)
- [SRR14212504](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14212504)

### D2. Second laboratory gut RNA

*R. flavipes* gut RNA from a second laboratory, NovaSeq, poly(A)+

- [PRJNA1198669](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1198669)
- [SRR33480224](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33480224)

### D3. Whole-body termite RNA

*R. flavipes* whole-body RNA from three populations, no dissection

- [PRJNA379073](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA379073)
- [SRR5341585](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5341585)
- [SRR5341591](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5341591)

### D4. Termite gut DNA

Raw *R. flavipes* gut DNA reads from other colonies

- [PRJNA509211](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA509211)
- [SRR8296335](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296335)
- [SRR8296337](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296337)
- [SRR8296338](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296338)
- [SRR8296339](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296339)
- [SRR8296340](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8296340)

### D5. Pyrsonympha single cells

Single-cell transcriptomes of *Pyrsonympha* oxymonads used to place the affected oxymonad

- [SRR37537400](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37537400)
- [SRR37537401](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37537401)
- [SRR37537402](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37537402)

## References

1. Feng et al. 2024, Nature Communications. “Unveiling the A-to-I mRNA editing machinery and its regulation and evolution in fungi.” In *Fusarium graminearum*, FgTad2-FgTad3 performed transcriptome-wide A-to-I mRNA editing requiring the sexual-stage partner Ame1, with tRNA-like base preferences and hairpin-loop enrichment. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11087585/)
2. Elias et al. 2025, Nucleic Acids Research. “A-to-I mRNA editing recodes hundreds of genes in dozens of species and produces endogenous protein isoforms in bacteria.” Across 64 gammaproteobacterial species, TadA-dependent A-to-I mRNA edits were enriched in a UACG motif within a conserved YUACGAA stem-loop context, confirmed by mutating TadA in *Acinetobacter baylyi*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12255301/)
3. Porath et al. 2017, Genome Biology. “Massive A-to-I RNA editing is common across the Metazoa and correlates with dsRNA abundance.” Screening RNA-seq from 19 animals found abundant repeat-associated hyper-editing, universal upstream G depletion, and downstream G preference in mammals/reptiles versus A in amphibians/invertebrates. [Link](https://doi.org/10.1186/s13059-017-1315-y)
4. Liu et al. 2016, Genome Research. “Genome-wide A-to-I RNA editing in fungi independent of ADAR enzymes.” Profiling perithecium-specific A-to-I editing in *Fusarium graminearum* found +1 preference A≈G>U>C, contrasting with human ADAR (G>C≈A>U) and ADARB1 (G>C>U≈A) +1 preferences. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4817773/)
5. Lehmann & Bass 2000, Biochemistry. “Double-Stranded RNA Adenosine Deaminases ADAR1 and ADAR2 Have Overlapping Specificities.” In vitro, ADAR2, unlike ADAR1, showed a 3′ neighbor preference (U = G > C = A) and favored the triplets UAU, AAG, UAG, and AAU. [Link](https://doi.org/10.1021/bi001383g)
6. Feng et al. 2022, mBio. “Uncovering Cis-Regulatory Elements Important for A-to-I RNA Editing in *Fusarium graminearum*.” In *Fusarium graminearum*, primary sequence influenced A-to-I editing more than secondary structure did, and changing G to U at the −1 position raised editing of one site from 40% to 98%. [Link](https://doi.org/10.1128/mbio.01872-22)
7. Rosani et al. 2019, BMC Evolutionary Biology. “A-to-I editing of Malacoherpesviridae RNAs supports the antiviral role of ADAR1 in mollusks.” In herpesvirus-infected Pacific oysters and abalones, viral RNAs showed extensive low-frequency A-to-I hyper-editing favoring adenosines with 5′ T, A, or C over G, with no strong 3′ preference. [Link](https://doi.org/10.1186/s12862-019-1472-6)
8. Ogata et al. 2026, Scientific Reports. “A-to-I RNA editing remodels 5′-UTR initiation codons to tune translational output.” In vitro, site-directed A-to-I editing of a reporter’s AUG start codon to IUG, at 81.6% efficiency, lowered luminescence by about 80%. [Link](https://doi.org/10.1038/s41598-026-57909-0)
9. Pham et al. 2019, Nucleic Acids Research. “AID–RNA polymerase II transcription-dependent deamination of IgV DNA.” In vitro, AID deaminated both DNA strands at similar frequencies during transcription by human RNA polymerase II, but almost only the non-transcribed strand during transcription by phage T7 RNA polymerase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6846656/)
10. Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” In *Diplonema papillatum*, silencing the single PPR-DYW protein PPRD1 or its partner DAPX1 reduced C-to-U and A-to-I mitochondrial editing at 110 sites; site specificity by sub-stoichiometric partners remained a model. [Link](https://doi.org/10.64898/2026.09.04.749523)
11. Honda et al. 2025, Cell Host & Microbe. “RNA editing of genomic neighbors controls antiviral response in fungi.” In *Neurospora crassa*, OTT_1508-like deaminases (OLD) edit A to I in mRNAs of the neighboring *zao* transcription-factor genes during antiviral defense, favoring hairpin loops and a preceding uridine. [Link](https://doi.org/10.1016/j.chom.2025.02.016)
12. Nikolic et al. 2025, Biology Letters. “A bacterial toxin–antitoxin system as a native defence element against RNA phages.” In *Escherichia coli*, native *mazEF* moderately reduced susceptibility to two RNA phages, and the MazF cleavage site was underrepresented in the genomes of RNA phages infecting this species. [Link](https://doi.org/10.1098/rsbl.2025.0080)
13. Poulain et al. 2020, PLoS Pathogens. “Footprint of the host restriction factors APOBEC3 on the genome of human viruses.” Depletion of APOBEC3-favored motifs among 33,400 human virus genomes indicated selection by these cytidine deaminases on at least 22% of annotated human viral species. [Link](https://doi.org/10.1371/journal.ppat.1008718)
14. Wang et al. 2024, PLoS Pathogens. “Functions and mechanisms of A-to-I RNA editing in filamentous ascomycetes.” In *Fusarium graminearum*, FgTad2 and FgTad3 edited adenosine 34 of tRNA anticodons during vegetative growth and mediated mRNA editing during sexual reproduction. [Link](https://doi.org/10.1371/journal.ppat.1012238)
15. Chattapadhyay et al. 1990, Biochemistry. “Initiation of in vivo protein synthesis with non-methionine amino acids.” In *Escherichia coli*, initiator tRNAs with the anticodon changed from CAU to GAC or GAA carried valine or phenylalanine and initiated protein synthesis at the complementary codons. [Link](https://doi.org/10.1021/bi00470a001)

## Related conjectures

- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)
- [40. RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton](../../04-central-dogma/040-proposed-rna-editing-in-relic-nuclei/conjecture.md)
- [250. Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing](../../03-splicing/250-stop-codon-editing-in-radiolarians/conjecture.md)
- [308. Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines](../../03-splicing/308-densely-altered-sea-floor-rna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/148

---
id: 189
title: "CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Phages", "RNA-guided systems", "CRISPR", "Phages and archaeal viruses", "TnpB and Fanzor", "Guide RNAs", "Microbiology", "Molecular evolution", "CRISPR arrays", "TnpB/Cas12f", "nested genes", "Phages (metagenomic contigs), one TnpB/Cas12f-like family", "Microbes", "Genes and RNA", "Evolution", "Proteins", "Genomes", "Structures"]
related: [108, 282, 78, 82]
version: 3
released_at: "2026-12-17T16:20:52Z"
source: "https://conjectures.claude.com/genome-gazing/189"
---

# 189. CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein

## Teaser

None of 355 spacers inside these genes contains an in-frame stop codon, whereas stops are common in the other two forward frames.

## Significance if true

CRISPR arrays store fragments of foreign DNA, called spacers, between short repeats. The arrays are transcribed into guide RNAs for Cas proteins but are not thought to be translated. However, one family of phage genes contains CRISPR-like arrays. If the conjecture is correct, these arrays would be translated as part of a Cas-like protein. In these genes, each new spacer would lengthen the protein and have to preserve the reading frame. The same nucleotides could thus encode both a protein and the RNAs that guide it.

## Summary

Some protein-coding genes also specify a noncoding RNA [1]. For example, the guide RNA of TnpB, the likely ancestor of Cas12 [2], can overlap the end of the *tnpB* gene [3] or be cut from its mRNA [4]. Likewise, the genes of Cas12n, a TnpB-derived nuclease, overlap much of their tracrRNA [5]. In another RNA-guided system, TIGR-Tas, some phage genes contain whole guide arrays in frame, and coupling of these arrays to translation has been proposed [6]. Metagenomic phage contigs now reveal cassettes of repeats and spacers inside 68 of 191 genes from one TnpB/Cas12f-like family (Fig. 1a). These CRISPR-like cassettes differ in their spacers and often have a predicted guide-like structure, yet nearly all keep the reading frame open. In a wider, overlapping sample, none of 355 spacers has a stop codon in the gene’s frame, whereas many have one in other frames (Fig. 1c). Moreover, the coding sequence around the cassettes remains under purifying selection. Ribosomes may therefore translate these repeats and spacers as part of the protein.

![A typical CRISPR array lies beside its cas gene and yields guide RNAs but is not thought to be translated, whereas a phage array lies inside a TnpB/Cas12f-like gene and may yield both guide RNAs and a stretch of the protein chain, above bars showing that 67 of 72 cassettes are open in the gene’s frame against 2 to 14 in other frames and that none of 355 spacers has an in-frame stop codon against 83 and 99 in other frames.](figures/figure.svg)

**Fig. 1.** CRISPR-like arrays inside one family of phage genes may encode part of a TnpB/Cas12f-like protein. (a) Typical CRISPR arrays (left) yield guide RNAs but are presumed untranslated. Cassettes, inserts of alternating repeats and spacers, lie inside 68 of the 191 genes with both N- and C-terminal halves detected (right) and may encode both guide RNAs (hairpins) and, via mRNA, amino acids (beads). Dashed lines mark proposed steps and products, and shapes and repeat numbers are illustrative. (b) Of 72 cassettes with their flanking sequence, 67 are open in the gene’s reading frame. The five other frames serve as the control, with a highest count of 14 and a lowest of 2. (c) In a wider, overlapping sample, none of 355 spacers has a stop codon in the gene’s frame, whereas 83 and 99 have one in the two other forward frames (control). Bars show these counts as percentages.

## Outcome

_None._

## Evidence

### E1. Metagenomic phage contigs show that CRISPR-like cassettes inside one family of TnpB/Cas12f-like genes nearly always preserve the reading frame.

A search of the contigs recovered 191 genes that encode both the N-terminal and C-terminal halves of the protein. In 68 of these genes, conserved protein blocks (in 63 genes, the two halves) were separated by at least one cassette, an insert in which repeats alternate with distinct spacers (71 cassettes; a 72nd lay in a gene whose N-terminal half was not detected). These halves nevertheless remain under purifying selection (dN/dS 0.25), which argues against the genes being pseudogenes. Although the search did not require an intact reading frame, 67 of the 72 cassettes, with their flanking sequence, were open in the gene’s frame, compared with only 2–14 in each of the other five frames (Fig. 1b). These counts cover the sequence between the conserved protein blocks on either side. Over the repeats and spacers alone, 71 of 72 cassettes were open, compared with 9–47 in the other frames (Fig. 2). The 67 in-frame cassettes included 25 of the 26 strictly defined arrays, which had at least four repeats or were detected by CRISPR-finding programs. Likewise, none of 135 individual spacers had a stop codon in the gene’s frame, whereas on average 29 had one in each of the other frames (*P* = 9 × 10⁻¹⁵). In-frame stops were also absent from a wider, overlapping sample of 355 spacers and from the 41 spacers seen at least three times in RNA from one lineage of the family. Nor did in-frame stops occur in 78 further spacers found through their repeats alone, mostly on assembly fragments too short for gene prediction (15 and 24 of these spacers had stops in the other two forward frames). Together, these results suggest that ribosomes translate the cassettes as part of the protein.

![The frame of a phage gene runs through a cassette of repeats and spacers while five other frames end at stop codons, above bars showing 67 of 72 cassettes open in the gene’s frame against 2 to 14 in the others.](figures/ev-frame-chart.svg)

**Fig. 2.** CRISPR-like cassettes, inserts of alternating repeats and spacers, nearly always preserve the reading frame in one family of phage TnpB/Cas12f-like genes, suggesting that the cassettes are translated. The diagram shows a cassette and its flanks between the gene’s conserved halves, with illustrative repeat number and stop codon positions. The bars show that 67 of 72 cassettes, flanks included, lack stop codons in the gene’s frame. In the five other frames, which serve as the control, the highest count is 14 and the lowest is 2. Without flanks, the counts are 71 in the gene’s frame and 9–47 in the others.

**Limitations.** Translation of the cassettes remains an inference, because the protein has not been observed. Any tolerated in-frame insert under purifying selection would give the same open frame and lack of stop codons.

- **Data:** Metagenomic phage contigs; IMG/M metagenomes (D1); Logan SRA assemblies (D2)
- **Inputs:** A CRISPR-linked cluster from Table S1 of Altae-Tran et al. 2023 [7] served as the seed for the family. Metagenomic phage contigs yielded 238 members, of which 191 had both halves on the contig. The wider sample comprised 355 distinct spacers from inside genes, with 47 spacers from outside genes as a control. RNA reads came from a lineage in iron-rich lake aggregates (iron snow).
- **Method:** To recover genes with or without an intact frame, a custom program searched 560 windows of contig sequence in all six frames, reading stop codons as unknown residues. It located each half separately, without gene prediction, and used profiles of the helix-turn-helix domain, the N-terminal half (WED and RuvC-I), the C-terminal half, and a small downstream partner protein (thresholds, 16–40 bits per profile; a member needed 100 bits for the C-terminal half or a hit to the partner protein). The wider sample was instead identified from predicted proteins of the family. The 78 further spacers (19 lineages) lay between two family repeats on Logan contigs of any length, shared no 16-nt word with the family’s contigs of 900 nt or more, and were read in the frame that their repeat has in its lineage’s gene. A sequence was counted as a cassette if it had two or more 36-nt repeats, repeat-plus-spacer lengths of 54–80 nt, and no ambiguous bases. The CRISPR-finding programs (minced and PILER-CR) used default settings, and dN/dS was estimated from 11 gene pairs that were at least 58% identical. All contig analyses were exploratory, and their rules and cutoffs were chosen after initial observations.
- **Outputs:** Each cassette was scored for repeat number and frame continuity, and each spacer was scored for stop codons in each reading frame.

### E2. Sequence comparisons between related genes suggest that repeats and spacers are renewed after a cassette has entered the gene.

If a cassette had been inactive since its insertion, its repeats would have drifted apart as the gene diverged. Instead, the first two repeats of a cassette shared on average 32.3 of 36 nucleotides, whereas repeats from the most closely related genes shared only 22.1 (Fig. 3). Spacers likewise differed between genes, with none shared among the 68 cassette-bearing genes. Even in one pair of related genes (69% identical, two cassettes each), cassettes at the same positions had different repeats and spacers, which suggests renewal after the pair diverged. The cassettes also resemble CRISPR arrays that acquire spacers at one end, beside a leader sequence. A motif similar to the integration host factor (IHF) site of such leaders ended 10–11 nt before the repeats in 57 of 72 cassettes, compared with about 3 after shuffling. In six lineages from a separate sample, near-identical genes differed close to the leader but shared the spacer farthest from it, and the reverse was not found. In addition, 95 of 237 spacers matched DNA outside their arrays in public sequencing runs, compared with 1 when the spacers were reversed. These features are consistent with CRISPR-like spacer turnover inside the gene.

![Two related phage genes carry cassettes with different repeats and spacers, no spacer is shared among 68 genes, and bars show that repeats share a mean of 32.3 of 36 nucleotides within a cassette against 22.1 between the most closely related genes.](figures/ev-renewal-chart.svg)

**Fig. 3.** Repeat identity suggests that cassettes (arrays of repeats and spacers) are renewed inside phage TnpB/Cas12f-like genes, because an inactive cassette’s repeats would drift apart. Gene maps show the comparisons, with fills and letters marking distinct sequences. No spacer is shared among the 68 cassette-bearing genes. Bars (bottom) give the mean number of identical nucleotides (nt) per repeat. The first two repeats within a cassette share 32.3 of 36 nt (71 cassettes examined), whereas repeats from the most closely related genes (control) share only 22.1 nt.

**Limitations.** Cassettes could have been exchanged between genes rather than renewed in place, because repeat divergence only weakly tracked protein divergence. The spacer acquisition genes *cas1* and *cas2* were not found near the 17 loci examined.

- **Data:** Metagenomic phage contigs
- **Inputs:** The comparisons used the 72 cassettes inside genes and the cassettes that lay outside genes at the same loci. Matches were sought for 237 spacers in public sequencing runs, for 335 in the family’s contigs (about 15 Mb), and for 131 in the full contig set. The search for *cas1* and *cas2* used 17 loci on long contigs.
- **Method:** Between genes, repeats were compared in the closest relatives with the same insertion position, repeat length and spacer length. A Mantel test related repeat divergence to protein divergence. Spacer sharing was assessed in 8,927 pairs of spacers from different loci. The IHF motif WATCAANNNNTTR was sought with up to three mismatches. Spacer targets could have up to three mismatches in the family’s contigs and up to two in the full contig set, where matches beside repeats were excluded and reversed spacers served as controls.
- **Outputs:** Identical nucleotides were counted for each pair of repeats. Each cassette was scored for the position of the IHF-like motif, and each spacer was scored for sharing between loci and for candidate targets.

### E3. Many cassette sequences also contain a hairpin that is predicted to pair with the repeat, as in a guide RNA scaffold.

A hairpin was found upstream of the repeats in 61 of 72 cassettes. In one analysis, 79% of hairpin loops were complementary to the repeat of the same cassette, compared with 9% after shuffling (Fig. 4). Loop and repeat also covaried across cassettes, as expected if selection preserves their pairing. Where this pairing or the hairpin stem was imperfect, G–U wobbles outnumbered A–C mismatches (combined *P* = 0.002). This bias, which would be reversed on the opposite strand, fits pairing on the mRNA strand. As a coding sequence, by contrast, the repeat appears weakly constrained. It can begin at any codon position, and its dN/dS is 0.62, compared with 0.25 for the gene’s conserved halves. These patterns suggest that the repeat is conserved as RNA. Public RNA-seq also revealed a sense-strand RNA from the cassette region in two lineages, one from sludge and one from iron-rich lake aggregates. This RNA had 5′ ends about 100 nt before the first repeat and was far more abundant than RNA from the flanking halves. It continued through the repeats and spacers in one lineage but consisted mostly of the presumed upstream scaffold in the other. This abundant RNA could derive from the mRNA and is proposed to supply guides.

![A hairpin, found in 61 of 72 cassettes, faces the repeat across four predicted base pairs, and bars show 79% of hairpin loops complementary to their own cassette’s repeat against 9% after shuffling, with 31–66% in separate analyses.](figures/ev-pairing-chart.svg)

**Fig. 4.** Hairpins in phage cassettes (arrays of repeats and spacers) may pair with the repeat, as in a guide RNA scaffold. The diagram shows the upstream hairpin, found in 61 of 72 cassettes, with dashed lines joining the bases (circles) of four predicted pairs. Bars (right) give the percentage of hairpin loops complementary to a repeat at all four positions. In one analysis, 79% were complementary to their own cassette’s repeat, compared with 9% in the shuffled control, which combines hairpins and repeats at random. The range below shows less frequent complementarity within cassettes in separate analyses (31–66%).

**Limitations.** Any guides could come from arrays outside the gene [5], where predicted pairing was similarly frequent. A tolerated in-frame insert with its own promoter, suggested in two of three lineages, could explain the open frame and RNA.

- **Data:** Rfam 14.1 (D4); Metagenomic phage contigs; Public RNA and DNA sequencing runs (including ERP124580 and SRP490991)
- **Inputs:** The 72 cassettes inside genes, with their upstream sequences, were compared with cassettes that lie outside genes of the same family. RNA-seq reads came from public sequencing runs labeled as RNA.
- **Method:** A search that ignored the repeat sequence located hairpins with 5-nt loops 55–115 nt upstream of the repeats. A loop was counted as complementary if its nucleotides 2–5 all paired with repeat nucleotides 31–34. The plotted frequency inside genes was compared with 1,000 shuffles, and each separate analysis had its own shuffled control. To assess coding constraint, dN/dS was estimated between neighboring repeats. RNA-seq reads were aligned to family loci by strand, and depth near the first repeat was compared with depth over the halves. For the sludge lineage, DNA runs from the same study served as controls. The criterion for library strandedness was exploratory. The count of arrays elsewhere on the contig was exploratory.
- **Outputs:** Each cassette was scored for hairpin position, loop–repeat pairing and the codon position at which its repeat begins.

### E4. Alignments with TnpB place the cassettes in predicted surface turns of a protein whose RuvC nuclease domain appears inactive.

In genes with a cassette, the sequence between the two conserved halves was up to 627 nt long, compared with a median of 51 nt in genes without repeats. To assess whether the folded protein could accommodate so much extra sequence, the cassettes were mapped by alignment onto a TnpB structure. They occupied four positions, all in predicted surface turns, which fits a protein that tolerates long inserts. Of the 60 in-frame cassettes at the main position, at least 55 mapped to TnpB residues 200–204, just after the first segment of the RuvC domain (Fig. 5a). TnpB needs the active site of this domain for RNA-guided DNA cleavage [8], and one purified TnpB also needs it to cut a guide from its own mRNA [4]. However, only 2 of the 68 cassette-bearing proteins had the site’s usual catalytic glutamate, and the zinc finger of TnpB was not found in any of them (Fig. 5b). The glutamate was also rare in a separate set of lineages (2 of 23), most of which lack arrays. If RuvC is inactive in this family, host RNases could be needed to process any guides.

![A phage protein aligned under TnpB carries a cassette of repeats and spacers at a predicted surface turn just after RuvC-I, and bars show that at least 55 of 60 main-position cassettes map there, that only 2 of 68 proteins have the catalytic glutamate and that the zinc finger was found in none.](figures/ev-ruvc-chart.svg)

**Fig. 5.** Alignments with the TnpB nuclease place cassettes (inserts of repeats and spacers) in predicted surface turns of phage TnpB/Cas12f-like proteins whose RuvC nuclease domain appears inactive. (a) Of 60 in-frame cassettes at the most common of four insertion sites, at least 55 map to TnpB residues 200–204, just after the first RuvC segment (RuvC-I), and at most 5 map to other residues. (b) Of 68 cassette-bearing proteins, only 2 have the catalytic glutamate of the second segment (RuvC-II), and none has a detectable zinc finger.

**Limitations.** Sequence alone does not establish that the RuvC domain is inactive. A TnpB and a Fanzor nuclease that also lack the usual catalytic glutamate use an alternative one to cleave DNA in vitro [9].

- **Data:** PDB 8H1J TnpB structure; Metagenomic phage contigs
- **Inputs:** The analysis used the 68 cassette-bearing proteins, 29 family members without an insert, a separate set of 23 lineages, and the TnpB structure PDB 8H1J.
- **Method:** Each insertion position was mapped onto TnpB through the 29 proteins without an insert (317 alignment columns), and its exposure was estimated from Cα atoms within 10 Å. To assess the active site, residues were counted at and near the position of the RuvC-II glutamate.
- **Outputs:** Each insertion position was assigned a TnpB residue and an estimated exposure. Each protein was scored for its RuvC-II residue and for a zinc finger.

## Validation

_None._

## Follow-ups

*If CRISPR-like arrays inside some phage genes are translated as part of a Cas-like protein…*

### Q1. Do these phages gain spacers mainly in hosts whose Cas1–Cas2 integrase adds whole codons?

Storing CRISPR memory inside a gene could limit the hosts in which a phage learns new targets. The arrays examined seem to lack their own spacer-inserting integrase, so they may borrow one, as suggested for a *Haloferax* provirus [10]. Only repeat–spacer units in multiples of three nucleotides keep the reading frame, and in *Escherichia coli*, the array templates the new repeat [11], whereas the integrase sets spacer length [12]. An answer could show that one-nucleotide differences in insertion length determine where protein-coding arrays evolve.

### Q2. Are some ordinary CRISPR arrays also translated, protecting them from premature transcription termination?

Translating a CRISPR array could benefit immunity even when the resulting peptide does nothing. In bacteria, the factor Rho terminates untranslated transcripts and, unless opposed, can cut array transcription short [13]. Because translation hinders Rho-dependent termination [14] upstream of one *Salmonella* gene, ribosomes might protect any short array that, like most in these phages, stays in frame after a start codon. Finding ordinary arrays that avoid stop codons could show that the genetic code constrains which immune memories cells keep.

## Data sources

### D1. IMG/M metagenomes

Metagenomic contigs containing 19 of the array-bearing TnpB/Cas12f-like genes (ENA supplied 18 and NCBI 5)

### D2. Logan SRA assemblies

Assembled public sequencing runs, source of 25 of the array-bearing genes and of separate counts

### D3. TnpB structure

TnpB structure used to map insert positions

- [8H1J](https://www.rcsb.org/structure/8H1J)

### D4. Rfam 14.1

RNA family models searched against the cassettes

## References

1. Mukai 2021, International Journal of Molecular Sciences. “Bioinformatic Prediction of an tRNASec Gene Nested inside an Elongation Factor SelB Gene in Alphaproteobacteria.” Bioinformatic analysis found complete tRNASec genes nested within *selB* ORFs across Alphaproteobacteria and hypothesized that tRNA processing makes SelB and tRNASec expression mutually alternative. [Link](https://doi.org/10.3390/ijms22094605)
2. Altae-Tran et al. 2021, Science. “The widespread IS200/IS605 transposon family encodes diverse programmable RNA-guided endonucleases.” Showed that TnpB, encoded by IS200/IS605 transposons and the likely ancestor of Cas12, is an RNA-guided nuclease, alongside the Cas9-ancestral IscB. [Link](https://doi.org/10.1126/science.abj6856)
3. Nakagawa et al. 2023, Nature. “Cryo-EM structure of the transposon-associated TnpB enzyme.” In ISDra2, the ωRNA overlapped the *tnpB* 3′ end, but the dispensable ωRNA 5′ region and dispensable TnpB C-terminal domain meant functional regions barely overlapped. [Link](https://doi.org/10.1038/s41586-023-05933-9)
4. Nety et al. 2023, The CRISPR Journal. “The Transposon-Encoded Protein TnpB Processes Its Own mRNA into ωRNA for Guided Nuclease Activity.” Purified AmaTnpB processed its own mRNA into an active 126-nt ωRNA; a RuvC-II point mutant lacked processing, and an mRNA region inhibited DNA cleavage. [Link](https://doi.org/10.1089/crispr.2023.0015)
5. Jin et al. 2025, Cell. “Functional RNA splitting drove the evolutionary emergence of type V CRISPR-Cas systems from transposons.” Identified TnpB-derived TranC nucleases beside CRISPR arrays, several of which used both CRISPR RNAs and transposon-derived RNAs as guides, and showed that splitting the TnpB guide RNA into tracrRNA and crRNA let TnpB use a CRISPR array. [Link](https://doi.org/10.1016/j.cell.2025.09.004)
6. Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” A motif-based pipeline found 6,685 TIGR arrays, and catalytically dead TasR and nuclease-lacking TasA proteins acted as RNA-guided transcriptional repressors. [Link](https://doi.org/10.64898/2026.09.09.750476)
7. Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Table S1 listed the CRISPR-linked cluster used to seed this TnpB/Cas12f-like family. [Link](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10910872/)
8. Karvelis et al. 2021, Nature. “Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease.” *Deinococcus radiodurans* ISDra2 TnpB bound a reRNA of about 150 nt derived from the *tnpB* 3′ end and right-end element, guiding TTGAT-adjacent DNA cleavage. [Link](https://doi.org/10.1038/s41586-021-04058-1)
9. Jiang et al. 2023, Science Advances. “Programmable RNA-guided DNA endonucleases are widespread in eukaryotes and their viruses.” A mimivirus Fanzor and a *Thermoplasma volcanium* TnpB cleaved DNA in vitro using an alternative glutamate. [Link](https://doi.org/10.1126/sciadv.adk0171)
10. Naki and Gophna 2025, microLife. “Evolutionary insights into provirus-encoded CRISPR-Cas systems in halophilic archaea.” A *Haloferax lucentense* provirus encoded a CRISPR-Cas system lacking *cas1*, *cas2*, and *cas4*, suggesting potential reliance on a megaplasmid’s system for new spacers. [Link](https://doi.org/10.1093/femsml/uqaf033)
11. Yosef et al. 2012, Nucleic Acids Research. “Proteins and DNA elements essential for the CRISPR adaptation process in Escherichia coli.” In *Escherichia coli*, the array’s first repeat served as the template for the newly inserted repeat during spacer acquisition. [Link](https://doi.org/10.1093/nar/gks216)
12. Nuñez et al. 2015, Nature. “Foreign DNA capture during CRISPR–Cas adaptive immunity.” Crystal structures of *Escherichia coli* Cas1–Cas2 bound to 33-nucleotide protospacers showed how the complex acts as a molecular ruler that dictates CRISPR locus architecture. [Link](https://doi.org/10.1038/nature15760)
13. Stringer et al. 2020, eLife. “Transcription termination and antitermination of bacterial CRISPR arrays.” Rho could prematurely terminate transcription of bacterial CRISPR arrays, and a widespread antitermination mechanism opposed it. [Link](https://doi.org/10.7554/elife.58182)
14. Ben-Zvi et al. 2019, PLoS Genetics. “mRNA dynamics and alternative conformations adopted under low and high arginine concentrations control polyamine biosynthesis in Salmonella.” In *Salmonella*, translation of a short open reading frame in the *speF* leader interfered with Rho-dependent transcription termination. [Link](https://doi.org/10.1371/journal.pgen.1007646)

## Related conjectures

- [108. Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes](../../02-gene-editors/108-crispr-like-arrays-in-phage-genes/conjecture.md)
- [282. Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain](../../02-gene-editors/282-a-candidate-rna-guided-giy-yig-nuclease/conjecture.md)
- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [82. Some phage and bacterial TIGR-Tas guides may recognize overlapping half-sites, and others may target protein-coding DNA](../../02-gene-editors/082-tigr-tas-guide-rnas/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/189

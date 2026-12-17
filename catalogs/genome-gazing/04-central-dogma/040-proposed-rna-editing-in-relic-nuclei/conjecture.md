---
id: 40
title: "RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "central-dogma"
topics: ["Protists and algae", "RNA editing", "Organelles and symbiosis", "Marine", "RNA editing and modification", "Symbiosis", "Algae", "Marine microbiology", "Metatranscriptomes", "Green dinoflagellates", "Pseudogenes", "Plants and algae", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Protein databases"]
related: [70, 148, 250, 24]
version: 1
released_at: "2026-12-17T16:19:12Z"
source: "https://conjectures.claude.com/genome-gazing/40"
---

# 40. RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton

## Teaser

In seawater RNA, transcripts full of stop codons share the purine/pyrimidine pattern of protein-coding mRNAs and may be their unedited precursors.

## Significance if true

The sequence of a protein can normally be read from its nuclear gene, because RNA editing changes few if any bases. If the conjecture is correct, the relic nucleus of a green-algal endosymbiont in some marine plankton would use extensive editing to turn transcripts full of stop codons into protein-coding mRNAs. The genes themselves would specify little of these mRNAs beyond the order of purines and pyrimidines. Much of the information for a protein could thus lie outside its gene.

## Summary

RNA editing can remove premature stop codons [1] and change almost a quarter of the bases in a plastid mRNA [2]. Far sparser editing has been reported in nuclear transcripts of the dinoflagellate *Symbiodinium* [3] and in the plastids [4] and relic nuclei (nucleomorphs) [5] of green algae living inside certain dinoflagellates [6]. Even in squid nerve tissue, where editing recodes most proteins, the extreme case (α-spectrin) has 247 of its 2,412 amino acids recoded [7]. However, a new search of seawater metatranscriptomes found pairs of transcripts, apparently from algae resembling those green-algal endosymbionts, that largely share their pattern of purines and pyrimidines yet differ at nearly half of aligned positions (Fig. 1a). One transcript is a protein-coding mRNA, whereas its partner is rich in stop codons. For the best-supported pairings, seawater DNA carries the stop-rich sequence far more often than the mRNA sequence (15,916 versus 181 read pairs). Moreover, some RNA molecules switch partway from one sequence to the other, as editing intermediates would (Fig. 1c). Relic green-algal nuclei in uncultured plankton may thus produce many mRNAs by editing nearly half the nucleotides of stop-rich transcripts.

![A typical nucleus makes an mRNA that matches its gene, whereas a relic green-algal nucleus inside a dinoflagellate is proposed to edit nearly half the bases of a stop-rich transcript to make a protein-coding mRNA, above bar charts of stop-rich against mRNA-like DNA reads and of apparently half-edited RNA molecules.](figures/figure.svg)

**Fig. 1.** Relic nuclei of green algae inside uncultured plankton may edit transcripts rich in stop codons into protein-coding mRNAs. (a) Typical nuclear transcripts undergo little or no RNA editing. In contrast, in a subset of 380 confirmed pairings, stop-rich seawater transcripts and mRNAs paired by their shared purine/pyrimidine pattern differ at 46.2% of aligned bases. Base positions are illustrative, gold marks stop codons, and dashed lines mark proposed features. (b) In the 2,869 best-supported pairings, the pattern holds along whole contigs and substitutions run in both directions. For these pairings, 15,916 seawater DNA read pairs match the stop-rich sequence and 181 match the mRNA (mRNA-like). Across all pairings, however, mRNA-like read pairs outnumber stop-rich ones (31,905 vs. 21,744). (c) Some RNA molecules switch partway between the two sequences, as editing intermediates would. In three sequencing runs, 262 molecules have an mRNA-like 5′ part and a stop-rich 3′ part, whereas 4 show the reverse order. This bias did not always recur in other runs.

## Outcome

_None._

## Evidence

### E1. In seawater RNA assemblies, transcripts rich in stop codons share the purine/pyrimidine pattern of protein-coding mRNAs yet differ from them at nearly half of aligned positions.

Metatranscriptome contigs were compared by their pattern of purines and pyrimidines, which would survive even heavy editing by transitions (A↔G and C↔U). This search paired 30 abundant mRNAs with transcripts that had the same pattern, apart from some purine-to-C changes. One such change, A-to-C editing, has been reported in minicircle transcripts of the dinoflagellate *Ceratium horridum* [8]. In the 29 pairings with a recognizable reading frame, the putative precursors contained 146 stops among 2,539 codons, whereas the mRNAs contained only 3 (Fig. 2a). Because a match over a short window can be false, the pattern was then followed along whole contigs, which confirmed 23 of the 30 pairings and thousands more from a wider search. In a subset of 380 confirmed pairings, the two transcripts differed at 46.2% of positions within the aligned windows (Fig. 2b). The closest published parallel to this local density of changes is in the mitochondria of diplonemid protists [9][10], where compact clusters of edits can be similarly dense [11]. Beyond the shared pattern, the stop-rich transcripts appear to specify little of the mRNA sequence. In these transcripts, neighboring nucleotides did not indicate whether a purine would be A or G in the mRNA, and the base at the same position was at best a weak predictor. Editing would thus have to supply the missing information.

![A tall column of 146 stop codons in stop-rich transcripts stands beside 3 in their paired mRNAs, and a bar shows that 46.2% of aligned positions differ, with letters for the kinds of difference: purine for purine, pyrimidine for pyrimidine and, as an exception, C for a purine.](figures/ev-pairs-chart.svg)

**Fig. 2.** Seawater transcripts rich in stop codons largely share the purine/pyrimidine pattern of mRNAs yet differ at nearly half of aligned positions. (a) In 41 windows paired with 29 mRNAs by this pattern, stop-rich transcripts contain 146 stops among 2,539 codons, whereas their paired mRNAs contain 3. (b) Transitions preserve the pattern, whereas purine-to-C changes are exceptions. In 380 pairings confirmed by following the pattern along whole contigs, bases differ at 46.2% of aligned positions and match at 53.8%. False pairings, whose pattern matches only locally, differ to a similar degree (not shown).

**Limitations.** The paired transcripts could arise without editing, from an undetected intact gene and its hypermutated pseudogene. More than 15 predictions failed, including that purine/pyrimidine differences between related stop-rich transcripts would consistently reappear in their mRNAs.

- **Data:** Logan SRA assemblies (D3); Tara Oceans metatranscriptomes (D1)
- **Inputs:** Contigs from Logan assemblies of 1,712 SRA runs that were public by December 2025, comprising 1,382 RNA runs (1,064 from Tara Oceans; about 930 libraries, many sequenced in more than one run) and 330 DNA runs. The 30 abundant mRNAs were found by searching five Tara Oceans poly(A) libraries of PRJEB6609 (ERR1712078, ERR1739848, ERR1740118, ERR1712224, and ERR1711937). They represent at most 28 genes, all from lineages with purine-to-C changes.
- **Method:** Shared purine/pyrimidine seeds of 24–28 nucleotides were extended without gaps by custom programs, under a substitution rule that allowed transitions and purine-to-C changes. The 30 abundant pairings had to span ≥95 nucleotides, with purine identity <66%, U-to-C changes ≥12%, and rule violations ≤1.1%. The wider search also admitted 80-nucleotide windows and one-directional substitutions. A pairing was confirmed if the pattern continued for 60 further nucleotides or was nearly perfect over ≥200, and it was rejected at ≥6% violations. Shuffled sequences, reverse frames, and truncated true pairings served as controls. Lineages were inferred from covarying mRNA abundance, and the choice of A or G was modeled from 25 neighboring nucleotides. Pairing was exploratory and several tests were post hoc, but the unmet predictions had been specified in advance.
- **Outputs:** For each pairing, the aligned window, counts of each substitution type and of in-frame stops, the nearest protein, and the outcome of the whole-contig test.

### E2. Seawater DNA reads for the best-supported pairings carry the stop-rich sequence far more often than the mRNA sequence, as expected if the genes themselves are stop-rich.

To determine which sequence the genes carry, 32 seawater DNA runs were searched for both forms of the 2,869 best-supported pairings. The stop-rich sequences accounted for 15,916 read pairs, whereas the mRNA sequences accounted for only 181 (Figs. 1b, 3a). Because the stop-rich sequences appear to come from algal lineages living inside dinoflagellates, a second test asked whether the host genome could carry even one intact copy of each gene. Such a copy should reach about the same read depth as the host’s presumed single-copy genes. In the only lineage with a securely assigned host, intact copies would thus have given 77 mRNA-like read pairs, yet all 175 read pairs found were stop-rich (Fig. 3b). The same test was also applied across ten candidate hosts, using any pairing whose stop-rich form occurred in a given sample’s DNA. The test ruled out one intact copy per host genome in 46 of 56 nonindependent combinations of sample and host. Overall, any intact genes for the best-supported pairings appear to be much rarer than the stop-rich copies.

![Two bar charts, the second under a drawing of an alga inside its host cell, show 15,916 stop-rich against 181 mRNA-like seawater DNA read pairs for the best-supported pairings, 21,744 against 31,905 for all pairings, and 175 against none in one algal lineage, where one intact gene copy per host genome would give 77 mRNA-like read pairs.](figures/ev-dna-chart.svg)

**Fig. 3.** Seawater DNA is mostly stop-rich for the best-supported pairings, but not overall. Each pairing comprises an mRNA and a partner transcript rich in stop codons. (a) Stop-rich and mRNA-like read pairs number 15,916 and 181 for best-supported pairings (protein-coding, confirmed along whole contigs with at most 1% violations, with substitutions in both directions), versus 21,744 and 31,905 for all pairings. The best-supported set excludes 52 weaker confirmations carrying 1,937 mRNA-like read pairs. (b) The only inferred algal lineage with a securely assigned host, apparently a dinoflagellate, gave 175 stop-rich and no mRNA-like read pairs. One intact copy of each gene per host genome would have given 77 mRNA-like read pairs (dashed bar).

**Limitations.** Intact genes are not excluded, because the search could miss rare copies or short exons. Seawater DNA yielded more mRNA-like than stop-rich read pairs (31,905 versus 21,744) when all pairings, including weaker ones, were counted.

- **Data:** Sea-water metagenomes (D2); Tara Oceans metatranscriptomes (D1); Nanopore sequencing runs
- **Inputs:** The main count used 1,042 Gb of DNA sequence in 32 runs from 28 samples of Tara Oceans and other seawater, including ERR868493, ERR868476, ERR868513 and ERR868475. The reads were searched for both forms of all 5,745 pairings and for genes of 13 candidate hosts, each defined by contigs whose depth covaries. Ten of these hosts were tested sample by sample, in 14 samples that had matching RNA. Further DNA runs, 36 Nanopore runs and DNA assemblies (Logan releases to December 2025, and assemblies made by a custom program from SRA runs released up to November 2026) were searched separately.
- **Method:** Custom programs assigned a read pair to either form if it aligned over ≥60 nucleotides at ≥95% identity and covered ten positions that distinguish the forms. Simulated copies and 2,002 decoy sequences served as controls. Typical expressed host genes provided the read depth expected of one copy per host genome. When the assemblies were searched, two runs filed as DNA (ERR11641946 and SRR5839131) were treated as RNA because of their rRNA content, under an exploratory rule. The expected limits on mRNA-like DNA and the thresholds for the unblinded count across all pairings were specified in advance. The selection of best-supported pairings and the attribution of mRNA-like sequences were exploratory. Most of the 181 mRNA-like read pairs fit a weakly paired mRNA outside the set as well, so this count ranges from about 40 to 440 with the assignment rule.
- **Outputs:** Counts of stop-rich and mRNA-like read pairs for each run, pairing, and sample, and the maximum number of intact copies for each combination of sample and host.

### E3. Raw RNA reads reveal apparent editing intermediates, in which one part matches the mRNA and the other matches the stop-rich transcript.

To distinguish editing from the separate transcription of an intact gene and its hypermutated pseudogene, raw reads were searched for partly edited molecules. In three RNA runs from lineages with purine-to-C changes, 262 molecules matched the mRNA in their 5′ part and the stop-rich transcript in their 3′ part, whereas only 4 showed the reverse orientation (Fig. 4a). In DNA from the same samples, none of 202 stop-rich molecules had an mRNA-like 5′ part (about 11 expected at the RNA rate of 5.6% in the same count, but only 1–2 at the 0.5–1% rate in other counts; a larger count found none of 885). Library preparation could fuse the two forms, but two observations argue against such chimeras. First, the stretch between the parts often contained a base that neither form could supply. At sites with A in the stop-rich transcript and C in the mRNA, 79 of 166 RNA base calls were G, whereas the DNA always had A. Second, both parts carried the sequence variants of a single gene copy or strain in 81 of 86 molecules from light-harvesting genes, compared with 24 expected from chance fusion (Fig. 4b). Matching variants and the orientation bias also appeared in one lineage of the transition-only group. Together, these molecules argue against hypermutated pseudogenes as the source of the stop-rich transcripts.

![Columns show 262 RNAs that match the mRNA in their 5′ part and the stop-rich transcript in their 3′ part, against 4 reversed and 0 of 202 in DNA, and matching variants in 81 of 86 molecules against 24 expected from chance fusion.](figures/ev-molecules-chart.svg)

**Fig. 4.** Seawater RNA reads reveal apparent editing intermediates, which partly match an mRNA and partly match its stop-codon-rich counterpart, although library chimeras remain possible. (a) In three runs, 262 RNAs had mRNA-like 5′ and stop-rich 3′ parts, whereas 4 had the reverse arrangement. In control DNA from the same samples, none of 202 stop-rich molecules had an mRNA-like 5′ part, compared with about 11 expected at the RNA rate of the same count (1–2 at the rates of other counts). (b) In 81 of 86 apparent intermediates from light-harvesting genes, both parts carried variants of one gene copy or strain, compared with 24 expected from chance fusion of transcripts during library preparation.

**Limitations.** The apparent intermediates could be chimeras, because library preparation can fuse transcripts. The bias toward mRNA-like 5′ parts recurred in four runs but was weaker than expected in several others and absent from an independent count.

- **Data:** Tara Oceans metatranscriptomes (D1); Sea-water metagenomes (D2)
- **Inputs:** Raw RNA reads from three Tara Oceans runs containing lineages with purine-to-C changes (ERR1739848, ERR1712224, and ERR1712078), together with DNA reads from the same samples. Runs with transition-only lineages were analyzed separately.
- **Method:** Custom programs assigned reads to either form and placed the boundary between mRNA-like and stop-rich parts, ignoring positions that vary between strains. Purine/pyrimidine variants served to mark gene copies, and their agreement across the boundary was tested against the level expected for chimeras. In the exploratory count of variants in light-harvesting genes, molecules that shared a library, gene and boundary were counted once. Thresholds for the orientation bias were specified in advance.
- **Outputs:** Molecule counts by orientation, the base read at each A-to-C site, and agreement of variants for each molecule.

### E4. Protein similarity searches suggest that the mRNAs come from lineages resembling green algae with relic nuclei and encode typical products of nuclear genes.

Because the cells that make the mRNAs have not been examined, their taxonomic affinity was inferred by comparing proteins predicted from the mRNAs with 978 eukaryote proteomes. Of 15 such proteins, ten had their closest matches in MGD and TGD, two cultured dinoflagellates that each host a green alga with a relic nucleus, or nucleomorph [6] (Fig. 5a). Across 261 RNA runs from small size fractions (155 libraries, among 581 runs of 343 libraries profiled), several seawater lineages also covaried in read depth with wild relatives of MGD, suggesting that these relatives are their hosts. The functions of the proteins indicate where in such a cell the genes might lie. Of 30 abundant mRNAs with stop-rich partners, 13 matched proteins of light-harvesting complex II (Fig. 5b). Other paired mRNAs matched 12 proteins that maintain or express a nuclear genome and, tentatively, histone H3. The genes for such proteins are normally nuclear, which points to either the host nucleus or a nucleomorph. To test for a host origin, the mRNAs were searched for the dinoflagellate spliced leader, which appears to mark host but not nucleomorph transcripts in MGD [12]. This leader was absent from the roughly 100 mRNA 5′ ends examined, which argues against ordinary host genes as the source of these mRNAs.

![Two split bars show that 10 of 15 predicted proteins match best in MGD and TGD, drawn as a dinoflagellate hosting a green alga with a relic nucleus, and that 13 of 30 abundant mRNAs match light-harvesting complex II, drawn as the product of a gene that normally lies in a nucleus.](figures/ev-kinship-chart.svg)

**Fig. 5.** Protein matches suggest that seawater mRNAs come from lineages resembling green algae with relic nuclei and encode typical products of nuclear genes. (a) Of 15 proteins predicted from the mRNAs and compared with 978 eukaryote proteomes, ten match best in MGD or TGD, two cultured dinoflagellates that each host such an alga, and five match best elsewhere. (b) Of 30 abundant mRNAs with stop-rich partners (transcripts that largely share their purine/pyrimidine pattern but contain many stop codons), 13 match light-harvesting complex II proteins, which are normally encoded in a nucleus, and 17 do not.

**Limitations.** Sequences from mixed samples could belong to another compartment or organism rather than a nucleomorph. The 12 proteins maintaining or expressing nuclear genomes, although closer to green algae than to dinoflagellates, matched another group best in 9 of 15 cases.

- **Data:** EukProt (D4); Eukaryote proteomes; Light-harvesting complex structures; North Atlantic metaproteome (D5); Pacific metaproteome
- **Inputs:** The references for the translated mRNAs were 978 eukaryote proteomes, EukProt sequences (including *Chlamydomonas reinhardtii*, EP00198), 287 nucleomorph proteins from MGD and TGD, and 77 protein chains from known light-harvesting complexes. North Atlantic peptides came from 14 files of the metaproteome PXD045395, and RNA came from the same cruise (PRJNA903389). Pacific peptides came from the published identifications of the metaproteome PXD014230.
- **Method:** Similarity searches identified the reference protein nearest to each translated mRNA, and alignment to the reference chains assigned light-harvesting proteins to classes. The nucleomorph proteins were compared with stop-rich transcripts by purine/pyrimidine pattern, and ordinary coding fragments served as controls. Introns were found as insertions in the stop-rich transcripts and placed, through the mRNA’s protein, on a draft of the MGD nucleomorph assembled from public reads (DRR351252, DRR190721) and on a pedinophyte genome (GCA_958009085.1). Sequence motifs identified histone H3 among the 5,745 pairings, and the spliced leader was sought in 11 runs (ten libraries). The threshold for co-occurrence with the lineages (80% of runs) was specified in advance, whereas the searches for nucleomorph proteins and H3 were exploratory.
- **Outputs:** For each mRNA, its nearest protein, taxonomic group, and light-harvesting class, and for each H3 pairing, the outcome of the whole-contig test.

## Validation

_None._

## Follow-ups

*If relic algal nuclei in some plankton edit nearly half the nucleotides of many mRNAs…*

### Q1. Are protein sequences partly inherited outside DNA, through guide RNAs copied from already edited mRNAs?

Information missing from a gene must still be inherited, though not necessarily as DNA. In *Trypanosoma brucei* mitochondria, RNAs that guide editing are encoded in DNA [13], but in *Caenorhabditis elegans*, RNAs that guide heritable gene silencing are copied from transcripts [14]. In the relic nucleus, antisense copies of edited mRNAs could recognize new precursors by their purine/pyrimidine pattern, with G·U and A·C pairs marking most editing sites. An answer could show whether editing errors are passed on and selected like mutations.

### Q2. Does editing trap light-harvesting genes in the relic nucleus, or favor their escape as reverse-transcribed mRNAs?

Endosymbionts become organelles partly by surrendering genes, which works only if the host can read them. DNA is still moving from relic nucleus to host [12] in two cultured dinoflagellates, but light-harvesting genes needing extensive editing would arrive full of stop codons. Selection could instead favor readable DNA copies of the edited mRNAs, a plausible route because some *Symbiodinium* dinoflagellates carry many genes copied from their own mRNAs [15]. The answer might reveal whether editing preserves a relic nucleus or hastens its loss.

## Data sources

### D1. Tara Oceans metatranscriptomes

Poly(A) RNA sequencing runs of size-fractionated seawater from Tara Oceans stations

- [PRJEB6609](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB6609)
- [ERR1712078](https://www.ebi.ac.uk/ena/browser/view/ERR1712078)
- [ERR1739848](https://www.ebi.ac.uk/ena/browser/view/ERR1739848)
- [ERR1740118](https://www.ebi.ac.uk/ena/browser/view/ERR1740118)
- [ERR1712224](https://www.ebi.ac.uk/ena/browser/view/ERR1712224)
- [ERR1711937](https://www.ebi.ac.uk/ena/browser/view/ERR1711937)
- [ERR1719161](https://www.ebi.ac.uk/ena/browser/view/ERR1719161)
- [ERR1711985](https://www.ebi.ac.uk/ena/browser/view/ERR1711985)
- [ERR1712118](https://www.ebi.ac.uk/ena/browser/view/ERR1712118)
- [ERR1712193](https://www.ebi.ac.uk/ena/browser/view/ERR1712193)
- [ERR1719158](https://www.ebi.ac.uk/ena/browser/view/ERR1719158)
- [ERR1719359](https://www.ebi.ac.uk/ena/browser/view/ERR1719359)

### D2. Sea-water metagenomes

Whole DNA sequencing runs of seawater samples, mostly Tara Oceans 0.8–5 µm fractions

- [PRJEB4352](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB4352)
- [ERR868493](https://www.ebi.ac.uk/ena/browser/view/ERR868493)
- [ERR1726584](https://www.ebi.ac.uk/ena/browser/view/ERR1726584)
- [ERR1726771](https://www.ebi.ac.uk/ena/browser/view/ERR1726771)
- [ERR868364](https://www.ebi.ac.uk/ena/browser/view/ERR868364)
- [ERR868438](https://www.ebi.ac.uk/ena/browser/view/ERR868438)
- [ERR868442](https://www.ebi.ac.uk/ena/browser/view/ERR868442)
- [ERR868476](https://www.ebi.ac.uk/ena/browser/view/ERR868476)
- [ERR868513](https://www.ebi.ac.uk/ena/browser/view/ERR868513)
- [ERR868475](https://www.ebi.ac.uk/ena/browser/view/ERR868475)
- [ERR868489](https://www.ebi.ac.uk/ena/browser/view/ERR868489)
- [ERR1726609](https://www.ebi.ac.uk/ena/browser/view/ERR1726609)
- [ERR1726527](https://www.ebi.ac.uk/ena/browser/view/ERR1726527)
- [ERR1726760](https://www.ebi.ac.uk/ena/browser/view/ERR1726760)
- [ERR868492](https://www.ebi.ac.uk/ena/browser/view/ERR868492)
- [ERR868505](https://www.ebi.ac.uk/ena/browser/view/ERR868505)
- [ERR1726884](https://www.ebi.ac.uk/ena/browser/view/ERR1726884)
- [ERR868422](https://www.ebi.ac.uk/ena/browser/view/ERR868422)
- [ERR868441](https://www.ebi.ac.uk/ena/browser/view/ERR868441)
- [ERR868477](https://www.ebi.ac.uk/ena/browser/view/ERR868477)
- [ERR4691821](https://www.ebi.ac.uk/ena/browser/view/ERR4691821)
- [ERR11733636](https://www.ebi.ac.uk/ena/browser/view/ERR11733636)
- [ERR11733641](https://www.ebi.ac.uk/ena/browser/view/ERR11733641)
- [ERR868502](https://www.ebi.ac.uk/ena/browser/view/ERR868502)
- [ERR868347](https://www.ebi.ac.uk/ena/browser/view/ERR868347)
- [ERR868371](https://www.ebi.ac.uk/ena/browser/view/ERR868371)
- [ERR599210](https://www.ebi.ac.uk/ena/browser/view/ERR599210)
- [ERR1740328](https://www.ebi.ac.uk/ena/browser/view/ERR1740328)
- [ERR12071039](https://www.ebi.ac.uk/ena/browser/view/ERR12071039)
- [ERR12071040](https://www.ebi.ac.uk/ena/browser/view/ERR12071040)
- [ERR12071049](https://www.ebi.ac.uk/ena/browser/view/ERR12071049)
- [ERR11733623](https://www.ebi.ac.uk/ena/browser/view/ERR11733623)
- [ERR11733634](https://www.ebi.ac.uk/ena/browser/view/ERR11733634)

### D3. Logan SRA assemblies

Contigs assembled from public SRA sequencing runs, releases to December 2025

### D4. EukProt

Reference proteomes of eukaryotes, including *Chlamydomonas reinhardtii* (EP00198)

### D5. North Atlantic metaproteome

Mass spectra of North Atlantic plankton proteins, with RNA sequencing from the same cruise

- [PXD045395](https://www.ebi.ac.uk/pride/archive/projects/PXD045395)
- [PRJNA903389](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA903389)

## References

1. Liu et al. 2016, Genome Research. “Genome-wide A-to-I RNA editing in fungi independent of ADAR enzymes.” In *Fusarium graminearum* perithecia, A-to-I editing converted in-frame UAG stops to UGG in *PUK1* and 69 pseudogene-like genes, editing being essential for *PUK1* function. [Link](https://doi.org/10.1101/gr.199877.115)
2. Richardson et al. 2014, Molecular Biology and Evolution. “Genome-Wide Transcript Profiling Reveals the Coevolution of Plastid Gene Sequences and Transcript Processing Pathways in the Fucoxanthin Dinoflagellate *Karlodinium veneficum*.” Editing affected about 4.3% of *Karlodinium veneficum* plastid transcript sites, reaching 24% in *petG*, whereas editing was not found in *Lepidodinium chlorophorum* plastid transcripts (later found at 0.3% of coding sites [4]). [Link](https://doi.org/10.1093/molbev/msu189)
3. Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” In *Symbiodinium microadriaticum*, 3,304 nuclear edited sites were found, 2,547 of them in 1.6% of genes, with 979 edits in 15 genes and about one edit per 1,000 bases. [Link](https://doi.org/10.1371/journal.pgen.1006619)
4. Matsuo et al. 2022, Frontiers in Plant Science. “Comparative Plastid Genomics of Green-Colored Dinoflagellates Unveils Parallel Genome Compaction and RNA Editing.” Plastid transcripts of three green dinoflagellates underwent multi-type base conversion editing at about 0.03–0.3% of coding sites, with A-to-G and U-to-C predominating in two strains and A-to-G alone (15 of 18 sites) in strain MGD. [Link](https://doi.org/10.3389/fpls.2022.918543)
5. Fujishiro 2024, Tsukuba Journal of Biology (in Japanese). “光合成関連遺伝子から探る緑色渦鞭毛藻 TGD株の共生藻痕跡核ゲノムの特徴.” All but one examined TGD nucleomorph gene showed RNA editing, mostly U-to-C and A-to-G, at an estimated one site per 100–1,000 coding bases. [Link](https://www.biol.tsukuba.ac.jp/tjb/Vol23No1/tjb202401/202010160.pdf)
6. Nakayama et al. 2020, Communicative & Integrative Biology. “Putative genome features of relic green alga-derived nuclei in dinoflagellates and future perspectives as model organisms.” Nucleomorphs of two green dinoflagellates showed convergent genome trends with cryptophytes and chlorarachniophytes but retained more non-housekeeping genes, indicating less advanced reduction. [Link](https://doi.org/10.1080/19420889.2020.1776568)
7. Alon et al. 2015, eLife. “The majority of transcripts in the squid nervous system are extensively recoded by A-to-I RNA editing.” A-to-I editing in the nervous system of the squid *Doryteuthis pealeii* created 57,108 recoding sites in most proteins studied, up to 247 of the 2,412 amino acids of α-spectrin. [Link](https://doi.org/10.7554/eLife.05198)
8. Zauner et al. 2004, FEBS Letters. “Substitutional editing of transcripts from genes of cyanobacterial origin in the dinoflagellate *Ceratium horridum*.” Minicircle transcripts of the dinoflagellate *Ceratium horridum* were extensively edited, mostly A to G but also by a previously unreported A-to-C transversion, which in one case removed a stop codon. [Link](https://doi.org/10.1016/j.febslet.2004.10.060)
9. Kaur et al. 2020, Nucleic Acids Research. “Gene fragmentation and RNA editing without borders: eccentric mitochondrial genomes of diplonemids.” Across six diplonemids, genes were fragmented into modules, and *Namystynia* showed over 1,000 substitution sites and 12% editing density in coding regions. [Link](https://doi.org/10.1093/nar/gkz1215)
10. Valach et al. 2017, Scientific Reports. “Keeping it complicated: Mitochondrial genome plasticity across diplonemids.” Across four *Diplonema*/*Rhynchopus* species, 78–114 A-to-I and C-to-U editing sites lay in compact clusters whose positions were mostly conserved (five of seven in *D. papillatum*) though individual sites varied. [Link](https://doi.org/10.1038/s41598-017-14286-z)
11. Moreira et al. 2016, Nucleic Acids Research. “Novel modes of RNA editing in mitochondria.” In *Diplonema papillatum* mitochondria, about 220 uridine insertions and 114 C-to-U and A-to-I substitutions occurred, the substitutions amassed into unusually compact clusters. [Link](https://doi.org/10.1093/nar/gkw188)
12. Sarai et al. 2020, Proceedings of the National Academy of Sciences. “Dinoflagellates with relic endosymbiont nuclei as models for elucidating organellogenesis.” Green dinoflagellate MGD apparently carried at least two copies each of *psbO* and *rbcS*: high-GC nucleus-encoded copies with spliced-leader transcripts and low-GC nucleomorph-encoded copies without them. [Link](https://doi.org/10.1073/pnas.1911884117)
13. Cooper et al. 2019, Nucleic Acids Research. “Assembly and annotation of the mitochondrial minicircle genome of a differentiation-competent strain of Trypanosoma brucei.” Mitochondrial DNA minicircles of *Trypanosoma brucei* carried about 930 predicted canonical guide RNA genes, which covered nearly all known editing events. [Link](https://doi.org/10.1093/nar/gkz928)
14. Ouyang et al. 2022, Nature Cell Biology. “The conserved helicase ZNFX-1 memorializes silenced RNAs in perinuclear condensates.” In the *Caenorhabditis elegans* germline, transcripts targeted by small RNAs served as templates for more small RNAs, propagating silencing into the next generation. [Link](https://doi.org/10.1038/s41556-022-00940-w)
15. Song et al. 2017, Genome Biology and Evolution. “Comparative Genomics Reveals Two Major Bouts of Gene Retroposition Coinciding with Crucial Periods of Symbiodinium Evolution.” Retrogenes, copied from the cells’ own nuclear mRNAs, made up about 23% of all genes in the dinoflagellates *Symbiodinium kawagutii* and *S. minutum*. [Link](https://doi.org/10.1093/gbe/evx144)

## Related conjectures

- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)
- [250. Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing](../../03-splicing/250-stop-codon-editing-in-radiolarians/conjecture.md)
- [24. A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes](../../04-central-dogma/024-mrnas-templated-by-guide-rnas/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/40

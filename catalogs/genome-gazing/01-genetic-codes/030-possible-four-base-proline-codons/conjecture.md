---
id: 30
title: "Mitochondria of two marine protists may encode most prolines with four-base codons"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Protists and algae", "Code and translation", "Organelles and symbiosis", "Marine", "Genetic code and translation", "Frameshifting", "Mitochondria", "Codon reassignment", "Protists", "Molecular biology", "Evolutionary genomics", "genetic code", "mitochondrial translation", "ribosomal frameshifting", "Two unnamed marine protists", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Genomes", "Protein databases"]
related: [67, 121, 42, 43]
version: 1
released_at: "2026-12-17T16:19:02Z"
source: "https://conjectures.claude.com/genome-gazing/30"
---

# 30. Mitochondria of two marine protists may encode most prolines with four-base codons

## Teaser

In these mitochondria, the serine codons UCU and UCC are nearly always followed by an extra base, mostly at positions where related proteins have proline.

## Significance if true

Cells almost always read the genetic code three bases at a time, so one extra base normally shifts the rest of a gene out of frame. If the conjecture is correct, an extra base would be a regular part of the code in the mitochondria of two marine protists. There, four-base codons would be the main way to specify proline, largely replacing the standard triplets found in close relatives. Codons could thus evolve in length as well as in meaning.

## Summary

Reported exceptions to triplet reading include frameshifts at particular codons in *Euplotes* ciliates [1] and in the mitochondria of a sponge [2]. Mitochondria of the protist *Perkinsus* even appear to use a five-base proline codon at two sites in one gene [3], but they still encode other prolines with triplets [4]. Public sequencing data from two unnamed marine protists now reveal mitochondrial genes that stay in frame only if nearly every UCU or UCC codon is extended by a fourth base (A, G or U; Fig. 1a). The resulting four-base units remain intact in the RNA of both species (938 of 940 observations, one per fragment and site). Although these units each begin with a serine codon, they mostly align with conserved prolines in related proteins (Fig. 1c) and far outnumber standard proline triplets. The two protists may thus encode about 85% of their mitochondrial prolines with four-base codons.

![In mitochondrial RNA, the triplet CCN encodes proline in related protists while the four bases UCUA may encode it in two marine protists, where triplet reading would shift the frame, and bars show that extra bases cluster near UCU or UCC and that four-base units, unlike serine triplets, mostly align with conserved prolines.](figures/figure.svg)

**Fig. 1.** Two marine protists may encode most mitochondrial prolines (about 85%) with four-base codons. (a) Where mitochondria of related protists mostly have the proline triplet CCN (N is any base), these two protists have four-base units (UCU or UCC plus an extra A, G, or U). Reading each unit as one codon would preserve the frame, whereas triplet reading of the same RNA would insert serine and shift the frame. Dashed lines mark proposed or predicted translation. (b) In an alignment (to reference proteins) that favored no codon, 83 extra bases (+1 frameshifts) in Protist 1 and 76 in Protist 2 lie within two codons of UCU or UCC, compared with 12 and 5 elsewhere. (c) At conserved sites (positions invariant among distant reference proteins), 136 of 142 four-base units from both protists align with proline, compared with 4 of 94 control serine triplets (UCA or UCG) at sites with the same residue in 70% of 15 or more RefSeq references. Sites shared by both protists count twice for units and once for controls.

## Outcome

_None._

## Evidence

### E1. Mitochondrial gene sequences from two marine protists stay in frame only if nearly every UCU or UCC codon is extended by a fourth base.

Mitochondrial contigs of the two unnamed species were aligned to distant reference proteins to locate extra bases, which appear as forward (+1) frameshifts. In the first species, an unbiased alignment (one that did not favor any codon) revealed 95 forward frameshifts but only 2 backward (−1) ones. Of the forward frameshifts, 83 lay within two codons of an in-frame UCU or UCC, and 12 lay elsewhere. The second species showed the same clustering, with 76 forward frameshifts near these codons and 5 elsewhere (Figs. 1b, 2b). The codons themselves were examined in a separate alignment, which allowed each UCU or UCC to form a four-base unit, or quadruplet, with the next base. Of the 188 UCU and UCC codons that were aligned in the two species, 187 maintained the reading frame only as quadruplets (Fig. 2a). Treating these codons as quadruplets also gave open reading frames in two genes that had not been used to find the pattern.

![A gene stays in frame when UCU takes a fourth base but not when UCU is a triplet, and bars show that 187 of 188 UCU and UCC codons keep the reading frame only as quadruplets and that 83 and 76 forward frameshifts in the two protists lie within two codons of UCU or UCC, against 12 and 5 elsewhere.](figures/ev-frame-chart.svg)

**Fig. 2.** Mitochondrial genes of two protists stay in frame only if nearly every UCU or UCC codon takes a fourth base, forming a quadruplet. (a) In an alignment favoring quadruplets, 187 of these 188 codons keep the frame only as quadruplets. Counts pool both protists, which share most sites. (b) Bars count extra bases (+1 frameshifts relative to distant reference proteins) in an unbiased alignment. In protists 1 and 2, respectively, 83 and 76 extra bases lie within two codons of an in-frame UCU or UCC, whereas 12 and 5 lie elsewhere.

**Limitations.** The alignment used to count quadruplets favored them, although an unbiased alignment found largely the same sites. Quadruplet sites were expected to differ between species, but all 89 found in one also occur in the other.

- **Data:** Newly assembled and Logan contigs; Sequence Read Archive; reference protein set
- **Inputs:** Mitochondrial contigs assembled from public Sequence Read Archive runs, and 183 distant reference proteins. First species: ERR13828567_8203, ERR13828567_12891, ERR13828567_10028, ERR13828567_10197 and SRR35862876_5163. Second species (one library deposited twice): SRR12108688_276365 (Logan), SRR41633903_157341, SRR41633903_3143331, SRR41633903_3779399, SRR41633903_4088803 and SRR41633903_4841543.
- **Method:** A custom program aligned the contigs to the proteins by dynamic programming, allowing codons of two, three or four bases (BLOSUM62, standard genetic code, gap opening −12, gap extension −1, stop codon −20, minimum score 160). The alignment that favored quadruplets scored them as proline without a frameshift penalty, whereas the unbiased alignment treated all codons alike. The derivation of the pattern and the inclusion of UCC in it were exploratory, but the test for gains and losses of quadruplets was specified in advance.
- **Outputs:** The position and direction of each frameshift, and the number of quadruplets, in each species.

### E2. Raw DNA and RNA-seq reads from both species nearly always contain this fourth base, arguing against an assembly error or removal by RNA editing.

To test whether the fourth base is an assembly error, raw DNA reads were examined at the quadruplet sites, where this base follows UCU or UCC. These reads spanned an intact quadruplet about 7,500 times in the first species and 927 times in the second, and six of the seven that lacked a base were attributed to a pseudogene fragment (Fig. 3a). Although present in the genome, the fourth base could still be removed by RNA editing before translation. In three RNA-seq runs from the first species, however, all of the roughly 100 fragments that spanned a quadruplet retained its four bases. Contaminating DNA would give the same result, but its reads would not be concentrated on genes. The RNA-seq runs argue against such contamination, because 93% of their mitochondrial reads lay on genes, compared with 41% in DNA runs. A wider analysis of RNA from eight public projects covered 98 quadruplet sites across the two species. Here too, nearly every observation in RNA (938 of 940, one per fragment and site) contained the intact quadruplet (Fig. 3b). Editing therefore does not appear to remove a base at the sites covered in either species. In a separate count, a third species, found in coral RNA, shared 40 of 41 quadruplets.

![Two column charts show the fourth base about 7,500 and 927 times in DNA reads of two protists and in 938 of 940 RNA observations, whereas the columns for reads lacking a base, which an assembly error or RNA editing would fill, are nearly empty.](figures/ev-reads-chart.svg)

**Fig. 3.** Raw mitochondrial reads from two protists nearly always contain a fourth base after UCU or UCC codons (quadruplet sites), arguing against assembly error or removal by RNA editing. (a) DNA reads spanned an intact quadruplet, such as TCTA, about 7,500 times in Protist 1 and 927 times in Protist 2. Six of the seven reads lacking a base were attributed to a pseudogene fragment. (b) At 98 quadruplet sites across both protists, 938 of 940 RNA observations (one per RNA-seq fragment and site) retained the fourth base, whereas one lacked a base and one had an extra base.

**Limitations.** Reads alone do not show that the transcripts are translated, although purifying selection downstream of the quadruplets argues against the genes being pseudogenes. The RNA-seq data do not distinguish mature mRNA from its precursors.

- **Data:** Sequence Read Archive DNA; Sequence Read Archive RNA-seq
- **Inputs:** Eleven whole Sequence Read Archive runs. First species, DNA from three laboratories: SRR35862876, SRR35862950, SRR35862961, ERR13828555, ERR13828567 and SRR22455143. First species, RNA: SRR38479233, SRR38479234 and SRR28959727. Second species, DNA: SRR12108688 and its duplicate SRR41633903. The wider RNA analysis used runs from projects PRJNA1463485, PRJNA805205, PRJNA748687, PRJNA1138483, PRJNA1334536, PRJNA1344283, PRJNA1180108 and PRJNA1141374. Reads from a ninth project (PRJNA809041) were below the 95% identity cutoff of this analysis.
- **Method:** A custom program recruited mitochondrial reads, together with their mates, if they matched two or more 25-mers that each contained at least 12 distinct 3-mers. Each read spanning a quadruplet site was scored as having all four bases or lacking one. To control for contaminating DNA, the share of mitochondrial reads on genes was compared between the RNA and DNA runs of the first species. The wider analysis scored RNA fragments at the quadruplet sites and compared the ratio of nonsynonymous to synonymous substitution rates (dN/dS) downstream and upstream of the quadruplets.
- **Outputs:** Retention or loss of a base for each read and site, the number of sites covered by each run, and the share of RNA and DNA reads on genes.

### E3. Protein alignments place most of these quadruplets at conserved prolines, suggesting that they are the main proline codons in the mitochondria of both species.

The meaning of the quadruplets (UCU or UCC plus the next base) was inferred from sites where distant reference proteins have an invariant amino acid. That amino acid was proline for 74 of 77 quadruplets in the first species and 62 of 65 in the second (Fig. 4). By contrast, the control triplets UCA and UCG mostly aligned with serine and rarely with proline (4 of 94 conserved sites). Moreover, in place of the quadruplet, closely related protists mostly have a standard proline triplet, CCN (175 of 203 codons at 47 sites; Fig. 1a). When counted as proline codons, quadruplets account for 84% of the mitochondrial prolines found in the first species and 86% in the second. Some of these prolines could result from a simple +1 slip of the ribosome, because a quadruplet that begins with UCC ends in the proline triplet CCN. However, about 94% of quadruplets begin with the serine codon UCU and so end in CUN, which encodes leucine in the standard code. CUN could have changed meaning, as other mitochondrial codons have [5], but in-frame CUN aligned with leucine at 12 of 20 conserved sites and never with proline (Fig. 4). This result weighs against a general reassignment of CUN, so most quadruplets appear to encode proline without containing an ordinary proline triplet.

![Columns over three small alignments show proline at 74 of 77 and 62 of 65 conserved quadruplet sites in two protists, against 4 of 94 for UCA and UCG, which mostly align with serine, and 0 of 20 for CUN, which mostly aligns with leucine.](figures/ev-proline-chart.svg)

**Fig. 4.** Most mitochondrial quadruplets (UCU or UCC plus the next base) in two protists align with conserved prolines, suggesting that they encode proline. Bars show the percentage of conserved sites (for quadruplets, positions invariant among distant reference proteins) that have proline. Proline occupies 96% of conserved sites aligned with quadruplets in protist 1 and 95% in protist 2. For the in-frame control triplets, counted at sites with 70% conservation among 15 or more RefSeq references, the values are 4% (UCA and UCG) and 0% (CUN, where N is any base). Below the bars, an example quadruplet and the control triplets are linked to the reference residues with which they usually align.

**Limitations.** Ribosomal slippage [4] onto CUN, rather than four-base decoding, remains the default explanation. A tRNA reading CUN as proline is plausible, since some possibly related slime nets and some yeast mitochondria [6] may do so.

- **Data:** mitochondrial gene sequences; reference protein database
- **Inputs:** The mitochondrial genes of both species and of closely related lineages, including four that form a clade with them. The 183 distant reference proteins included homologs of the products of *cox1*, *cox2*, *cob*, *rps12* and the *nad* genes.
- **Method:** Reference residues were tallied at the invariant sites of local protein alignments (Biopython PairwiseAligner, BLOSUM62, gap opening −11, gap extension −1). The tally was repeated in an unbiased alignment, for which a custom program did not favor any codon and penalized two-base and four-base codons equally (BLOSUM62, gap opening −12, gap extension −1, stop codon −12, alignment score above 140). In-frame CUN, UCA and UCG were the control triplets. The share of prolines encoded by quadruplets was calculated as the number of quadruplets divided by the sum of quadruplets and CCN triplets. The test of the codon before each quadruplet was specified in advance.
- **Outputs:** The number of each quadruplet, aligned or not, in the first and second species: UCUA (56 and 49), UCUG (22 and 17), UCUU (18 and 16), UCCG (4 and 4) and UCCA (1 and 3).

### E4. Mitochondrial contigs encode a proline tRNA with an unexpected base beside its anticodon, but codon counts do not support four-base pairing between this tRNA and the quadruplets.

A search of the contigs did not find any tRNA whose anticodon matches UCU or UCC, although many other mitochondria use these codons without encoding such a tRNA. The search did find a single intact proline tRNA, with a standard anticodon (UGG) in a loop of normal size. Next to the anticodon, however, position 37 is A (A37), whereas a related protist with triplet proline codons has the expected G (G37; Fig. 5a). The proline tRNA also lacked A37 in all 238 scored RefSeq mitochondrial genomes of stramenopiles (no labyrinthulids), the group to which the two protists may belong. Methylation of G37 suppresses +1 frameshifting [7], and without this methylation, an *Escherichia coli* proline tRNA can pair with four or five mRNA bases [8]. By analogy with a proposal for some yeast mitochondria [9], A37 could pair with the first U of a quadruplet such as UCUA, leaving the anticodon to read CUA (Fig. 5b). Such pairing should affect codon use in two ways. First, unlike slippage, this pairing should select against CUN codons that follow a U, because these four bases would spell a quadruplet. CUN codons rarely followed a U in the two protists, but this arrangement was not strictly avoided in a third species with quadruplets. Second, the same pairing should select for UCC over UCU, whose third base would form a G–U mismatch at the anticodon’s middle position, which the ribosome monitors strictly. Yet about 94% of quadruplets begin with UCU (Fig. 5b), and neither codon frequencies nor substitution rates indicated selection for UCC. How the quadruplets are read therefore remains open.

![Two proline tRNA cloverleaves show G37 in a related protist and, in the two protists, A37, which all 238 stramenopile genomes lack, and bars beside pairing diagrams show that about 94% of quadruplets begin with UCU, which would form a G-U mismatch, although four-base pairing should favor UCC.](figures/ev-trna-chart.svg)

**Fig. 5.** The predicted mitochondrial proline tRNA of two protists has an unexpected base, but codon counts do not support four-base pairing with quadruplets (putative four-base proline codons). (a) Position 37, beside the UGG anticodon, is A (A37), whereas a related protist with triplet proline codons has G37. Proline tRNAs lack A37 in all 238 scored reference mitochondrial genomes of stramenopiles, the protists’ possible group. (b) Proposed pairing (dashed lines) should favor UCC over UCU, which would form a G–U mismatch (cross). Yet about 6% of quadruplets begin with UCC and about 94% with UCU. A is an example fourth base.

**Limitations.** An imported tRNA could read the quadruplets instead, because the possibly incomplete contigs appear to lack many tRNA genes. A37 is common in mitochondrial proline tRNAs that read triplets, so it is insufficient for four-base decoding.

- **Data:** Newly assembled and Logan contigs; Sequence Read Archive; RefSeq mitochondrial genomes (D6)
- **Inputs:** Mitochondrial contigs and DNA reads of the protists, including the tRNA-bearing contigs SRR35862876_2222 and SRR35862950_1237 (assembled from the public reads with a custom program). A separate search for A37 covered ERR13828567, SRR22455128, SRR22455129, SRR22455142 and SRR12108688. Comparisons used a related protist with triplet proline codons (SRR24919644) and 18,220 RefSeq mitochondrial records (November 25, 2026), including the earwig *Cordax unidentatus* (NC_087585).
- **Method:** tRNA genes were predicted with ARAGORN (-t -l -gc4, with -ps85 for the protists and -ps95 for relatives). Read pairs linked the intact proline tRNA gene to a gene with quadruplets, and the anticodon loop was identified in raw DNA reads by the flanking sequences. Custom programs tabulated codon use, annotated frameshifts and the base at position 37 in the RefSeq records. In-frame CUN codons that follow U were counted in the two protists and a third species. To assess selection for UCC, the frequency of C at the third base of the first species’ quadruplets was compared with that in twofold degenerate pyrimidine-ending codons, and the substitution rate at this base was compared with a baseline. The tests for G37 in the related protist and for a leucine tRNA gene in the contigs were specified in advance.
- **Outputs:** Predicted tRNA genes for proline (anticodon loop GUUGGAG), serine (anticodons UGA, CGA and GCU), tryptophan, tyrosine, histidine, glutamine, glutamate and methionine. The base at position 37 of the proline tRNA in each read, contig and RefSeq record.

## Validation

_None._

## Follow-ups

*If mitochondria of two marine protists encode most prolines with four-base codons…*

### Q1. Do four-base codons preserve even dispensable prolines by turning base substitutions into frameshifts?

Conserved amino acids are usually presumed important, but some might persist only because of their codons. A substitution, such as UCUA to GCUA, that replaces a four-base proline would leave a stray base and shift the frame. Artificial codes that likewise penalize point mutations are predicted to slow protein evolution [10], and extra bases are conserved in position [4] in *Perkinsus* mitochondria, as in the two protists. Slower loss of prolines than in triplet-using relatives could show that codon length limits how proteins change.

### Q2. Did a serine tRNA stop reading UCU and UCC before they became four-base codons?

A codon can lengthen only by an evolutionary route that avoids breaking the genes using that codon. Freeing a triplet from its old meaning improved four-base decoding [11] in engineered *Escherichia coli*, and the protists apparently freed UCU and UCC while keeping UCA and UCG as serine. One tRNA modification could produce this split, since *Neurospora crassa* mitochondrial tRNAs with a modified wobble uridine appear to read only A- or G-ending codons [12]. Finding relatives that avoid UCU and UCC could show that codons fall vacant before lengthening.

## Data sources

### D1. SRA, first species

DNA sequencing runs containing mitochondrial reads of the first protist

- [SRR35862876](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862876)
- [SRR35862950](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862950)
- [SRR35862961](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862961)
- [ERR13828555](https://www.ebi.ac.uk/ena/browser/view/ERR13828555)
- [ERR13828567](https://www.ebi.ac.uk/ena/browser/view/ERR13828567)
- [SRR22455143](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22455143)

### D2. SRA, second species

One DNA library, deposited twice, containing mitochondrial reads of the second protist

- [SRR12108688](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12108688)
- [SRR41633903](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41633903)

### D3. SRA RNA-seq

Three RNA sequencing runs containing mitochondrial transcripts of the first protist

- [SRR38479233](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38479233)
- [SRR38479234](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38479234)
- [SRR28959727](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28959727)

### D4. Assembled contigs

Contigs assembled from public runs, carrying the protists’ mitochondrial protein-coding and tRNA genes

- [ERR13828567](https://www.ebi.ac.uk/ena/browser/view/ERR13828567)
- [SRR35862876](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862876)
- [SRR35862950](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35862950)
- [SRR12108688](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12108688)
- [SRR41633903](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41633903)

### D5. SRA comparison runs

A relative with triplet proline codons, and another organism’s A37 control contig, in which frameshifts were not detected

- [SRR24919644](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24919644)
- [SRR7121891](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7121891)

### D6. RefSeq mitochondrial genomes

18,220 records surveyed for proline tRNA anticodon loops, including the earwig *Cordax unidentatus*

- [NC_087585](https://www.ncbi.nlm.nih.gov/nuccore/NC_087585)

## References

1. Gaydukova et al. 2022, bioRxiv. “Non-triplet genetic code in *Euplotes* ciliates is a result of neutral evolution.” Transcriptomes of several *Euplotes* species showed internal stop codons specifying ribosomal frameshifting, with frameshift gains exceeding losses about tenfold, consistent with neutral mutation rather than selection. [Link](https://doi.org/10.1101/2022.10.12.511967)
2. Rosengarten et al. 2008, BMC Genomics. “The mitochondrial genome of the hexactinellid sponge *Aphrocallistes vastus*: Evidence for programmed translational frameshifting.” Sequencing the *Aphrocallistes vastus* mitochondrial genome revealed +1 frameshifts in *cox3* and *nad6* at the rare UGG codon, retained in cDNA, suggesting programmed translational frameshifting. [Link](https://doi.org/10.1186/1471-2164-9-33)
3. Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Sequencing of *Perkinsus* mitochondrial genes implied AGGY, UAGGC, and UCGGU encoded glycine and CCCCU proline (twice in *cox1*), with specialized tRNAs tentatively favored over frameshifting. [Link](https://doi.org/10.1371/journal.pone.0019933)
4. Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Found 75 unedited mitochondrial frameshifts across four *Perkinsus* species and no extended-anticodon tRNAs, proposing ribosomal slippage at unused codons; triplets encoded other glycines and prolines. [Link](https://doi.org/10.1093/molbev/msac191)
5. Žihala et al. 2020, Molecular Phylogenetics and Evolution. “Evolution of the genetic code in the mitochondria of Labyrinthulea (Stramenopiles).” Analyzing labyrinthulean mitochondrial genetic codes, the study found UUA acting as a stop codon rather than leucine in all labyrinthuleans studied, alongside other codon reassignments. [Link](https://doi.org/10.1016/j.ympev.2020.106908)
6. Xu 2026, GitHub repository ry-xu/genome-research (not peer-reviewed). Found CUU and CUA, leucine in the standard code, where related proteins have proline in yeast mitochondria (286 of 290 times). [Link](https://github.com/ry-xu/genome-research)
7. Gamper et al. 2015, Nature Communications. “Maintenance of protein synthesis reading frame by EF-P and m1G37-tRNA.” Showed that m1G37 methylation of tRNAPro, together with EF-P, suppressed +1 frameshifting at slippery CC[C/U]-[C/U] motifs, most strongly when placed at the second codon. [Link](https://doi.org/10.1038/ncomms8226)
8. Kimbrough et al. 2025, Nature Communications. “An RNA modification prevents extended codon-anticodon interactions from facilitating +1 frameshifting.” Cryo-EM and smFRET showed that *Escherichia coli* tRNAProL lacking m1G37 formed four or five codon-anticodon base pairs while shifting into the +1 frame. [Link](https://doi.org/10.1038/s41467-025-62342-4)
9. Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” In *Kazachstania sinensis* and related frameshifting yeasts, an A→G change at position 37 of mitochondrial tRNA-Cys was proposed to pair with the skipped C, decoding CTGY quadruplets as cysteine. [Link](https://doi.org/10.1093/femsyr/foy028)
10. Calles et al. 2019, Nucleic Acids Research. “Fail-safe genetic codes designed to intrinsically contain engineered organisms.” Simulations predicted that artificial codes in which point mutations are selected against could slow protein evolution, and four-base codes were designed on the same principle. [Link](https://doi.org/10.1093/nar/gkz745)
11. Chatterjee et al. 2014, ChemBioChem. “A Bacterial Strain with a Unique Quadruplet Codon Specifying Non‐native Amino Acids.” In recoded *Escherichia coli*, deleting release factor 1 removed competing recognition of UAG, and an engineered tRNA read four-base UAGN codons more efficiently. [Link](https://doi.org/10.1002/cbic.201402104)
12. Heckman et al. 1980, Proceedings of the National Academy of Sciences. “Novel features in the genetic code and codon reading patterns in Neurospora crassa mitochondria based on sequences of six mitochondrial tRNAs.” *Neurospora crassa* mitochondrial tRNA sequences suggested that unmodified wobble uridine can read all four codons of a family, and modified uridine only those ending in A or G. [Link](https://doi.org/10.1073/pnas.77.6.3159)

## Related conjectures

- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)
- [121. The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine](../../01-genetic-codes/121-a-possible-two-base-codon-in-wasps/conjecture.md)
- [42. Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate](../../01-genetic-codes/042-a-possible-four-nucleotide-codon-in-phages/conjecture.md)
- [43. A natural glycine tRNA may read four-base codons in an order of gut bacteria](../../01-genetic-codes/043-codon-length-in-gut-bacteria/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Mitochondria of two marine protists may encode most prolines with four-base codons (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/30

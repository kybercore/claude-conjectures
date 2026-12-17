---
id: 165
title: "Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Gene regulation", "Soil", "Genetic code and translation", "tRNA", "Noncoding RNA", "RNA biology", "Microbial genomics", "tRNA-like genes", "antisense small RNA", "Acidobacteriota", "Soil bacteria, mostly Acidobacteriota", "Microbes", "Genes and RNA", "Evolution", "Genomes", "RNA reads"]
related: [284, 63, 81, 200]
version: 1
released_at: "2026-12-17T16:20:37Z"
source: "https://conjectures.claude.com/genome-gazing/165"
---

# 165. Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs

## Teaser

At 1,458 loci, the DNA just downstream of a tRNA-like gene is predicted to encode a small RNA complementary to that gene’s anticodon arm.

## Significance if true

A tRNA that carries the wrong amino acid for its anticodon introduces errors into proteins. Some soil bacteria naturally encode such mistranslating tRNAs, which can be lethal when expressed in *Escherichia coli*. If the conjecture is correct, many similar RNAs would be silenced in their native hosts by a small antisense RNA that is encoded just downstream and pairs with their anticodon arm. A cell could therefore harbor a mistranslating tRNA and still make accurate proteins.

## Summary

Relatives of mistranslating tRNAs have been tentatively linked to toxin–antitoxin systems [1][2], some of which use a base-pairing RNA as the antitoxin [3][4]. RNAs complementary to tRNAs also occur naturally [5][6][7][8], and an RNA engineered to pair with an anticodon loop can inhibit its target tRNA [9]. A search of 198,656 genomes now reveals 1,458 tRNA-like genes, mostly in Acidobacteriota, each followed by an antisense sequence that is complementary to the gene’s own anticodon arm and lies between a predicted promoter and a terminator. In long-read RNA-seq from one soil study, most antisense RNA molecules (78 of 103) begin just after this promoter, as expected for separate transcripts. The tRNA-like genes themselves usually encode RNAs that, unlike ordinary tRNAs, are predicted to carry the wrong amino acid. The antisense RNAs may silence these tRNA-like RNAs by pairing with their anticodon arm, thereby protecting the bacteria from mistranslation (Fig. 1a).

![An ordinary tRNA yields accurate protein, a tRNA-like RNA alone would insert the wrong amino acid, and an antisense RNA from the adjacent gene may cover its anticodon arm and keep protein accurate, above bars showing that antisense genes mostly match the anticodon arm and that most tRNA-like RNAs are predicted to carry the wrong amino acid.](figures/figure.svg)

**Fig. 1.** Antisense RNAs may silence tRNA-like RNAs predicted to cause mistranslation. (a) Unlike an ordinary tRNA (left), a tRNA-like RNA would insert the wrong amino acid into proteins (middle) unless an antisense RNA encoded downstream pairs with its anticodon arm (right). The 1,458 loci are mostly in Acidobacteriota. Separate antisense RNAs were detected in one soil study. Solid lines mark observed features, and dashed lines mark proposed or predicted ones, including the promoter (bent arrow) and terminator (hairpin). (b) In 15,264 genomes, mostly from eight phyla, 629 predicted antisense genes are complementary to the anticodon arm and 9 to other tRNA parts, the control. A broader search found 1,416 and 722, respectively. (c) Isotype models, which classify tRNAs by amino acid, predict an amino acid that conflicts with the anticodon for 517 of 531 tRNA-like RNA genes (97%), compared with 146 of 1,310 ordinary tRNAs (11%), the control. Pairing, mistranslation, and silencing were not measured.

## Outcome

_None._

## Evidence

### E1. Genome sequences reveal 1,458 tRNA-like genes, mostly in Acidobacteriota, that are followed by a predicted antisense gene complementary to their anticodon arm.

In 198,656 genomes, the DNA downstream of each predicted tRNA gene was searched for a sequence complementary to that gene’s anticodon arm. Such an antisense sequence was counted as a complete gene if it lay between a predicted promoter and a terminator (Fig. 2a). Across 27 phyla, the predicted tRNA genes included 1,458 tRNA-like genes with such an antisense partner, 792 of them in Acidobacteriota and all but 47 in eight phyla. The complementarity was largely specific to each tRNA-like gene’s own anticodon arm. When part of the search was repeated to estimate chance matches, the original arms yielded 335 complete antisense genes in 1.41 million trials, whereas arms swapped in from other tRNAs yielded none in 8.25 million trials (Fig. 2b). Likewise, in a search of 15,264 genomes, nine-tenths of them from those eight phyla, 629 complete antisense genes matched the anticodon arm but only 9 matched other tRNA regions (Fig. 1b). The distribution of antisense sequences hints at their function: in a 4,011-genome scan, they followed 347 of 3,889 genes predicted to cause mistranslation but only 54 of 69,137 genes predicted to support accurate translation. Moreover, in the acidobacterium *Sulfotelmatobacter*, about 120 antisense genes but only 6 tRNA-like genes had no adjacent partner, as expected if tRNA-like genes are harmful unless silenced. This excess of solitary antisense genes, also seen outside the genus, fits a protective role like that of Sok antisense RNA, which represses the toxin gene *hok* [4].

![Under a map of a tRNA-like gene followed by its predicted antisense gene, one bar splits 1,458 such genes into 792 in Acidobacteriota and 666 in 26 other phyla, and a second chart shows 335 antisense genes in 1.41 million trials with each gene’s own anticodon arm against none in 8.25 million trials with arms from other tRNAs.](figures/ev-layout-chart.svg)

**Fig. 2.** Predicted antisense genes follow 1,458 tRNA-like genes. (a) Each antisense gene comprises a predicted promoter, a sequence complementary to the tRNA-like gene’s anticodon arm, and a terminator. The bar counts 792 such tRNA-like genes in Acidobacteriota and 666 in 26 other phyla. (b) When part of the search was repeated, the genes’ own anticodon arms yielded 335 predicted antisense genes in 1.41 million trials, each comparing one arm with one downstream region. Arms swapped in from other tRNAs, the control for chance matches, yielded none in 8.25 million trials.

**Limitations.** Complementarity alone does not establish RNA pairing or a protective role. The excess of solitary antisense genes shrank sharply in a wider analysis, might reflect random gene decay, and was reversed in Actinomycetota.

- **Data:** GTDB release 232 (D3); tRNA gene predictions; GenBank genome assemblies
- **Inputs:** The 198,656 genomes of the main search supplied 8,498,194 tRNA predictions. Further searches covered 33,777 representative genomes from GTDB release 232, 4,011 genomes (158,309 tRNA predictions), 300 *Sulfotelmatobacter* genomes and, with different criteria, 111,915 genomes. One example locus lies in OY970281.1 (GCA_963715875.1), at positions 20648 to 20965.
- **Method:** For each tRNA gene predicted by ARAGORN, custom programs searched for an exact antisense match of at least 11 nucleotides that covered tRNA positions 33–37 and began 15–200 nucleotides downstream. An antisense gene was counted as complete if sigma-70 promoter boxes preceded the match and a terminator followed within 95 nucleotides. Arms were swapped in one-sixth of the predictions, and each trial compared one arm with one downstream region. Mistranslation was predicted from a conflict between a gene’s identity determinants and its anticodon. Background matches were subtracted from the count of solitary antisense genes. The divergence of promoter boxes relative to flanking DNA was bootstrapped over 1,382 sequence clusters, and a ratio of at most one-half was expected under selection. This test and the threefold G-U test were specified in advance.
- **Outputs:** Loci with a complete antisense gene were counted per genome and phylum, and separately for original and swapped arms. The promoter divergence ratio was recorded for each phylum and comparison.

### E2. Gene sequences predict that most of the tRNA-like RNAs would be charged with the wrong amino acid for their anticodon.

To test whether the tRNA-like RNAs could cause mistranslation, the amino acid that each would carry was predicted by two methods from its body, the sequence outside the anticodon. Isotype models, which classify tRNAs by amino acid, agreed with the anticodon in 1,164 of 1,310 ordinary tRNAs but in only 14 of 531 tRNA-like genes (Fig. 1c), fewer than the roughly 26 obtained by shuffling anticodons among these genes. Likewise, identity determinants, the nucleotides by which aminoacyl-tRNA synthetases recognize their tRNAs [10], agreed with the anticodon in only 16 of the 1,388 tRNA-like genes that could be assigned an amino acid, compared with 98–99% of ordinary alanine, leucine, and serine tRNAs (Fig. 3). This conflict between body and anticodon, reported earlier for some acidobacterial tRNAs encoded near toxin-antitoxin genes [1], recurred in newly deposited Acidobacteriota genomes, at all 59 loci with a complete antisense gene (Fig. 3). Besides having determinants for the wrong amino acid, the tRNA-like genes largely lacked those for the correct one. The arginine determinant A20, for example, is present in nearly all ordinary arginine tRNAs but in only 5 of 166 tRNA-like genes with arginine anticodons. Despite these anomalies, the acceptor and T stems were intact or nearly so in 818 of 856 tRNA-like genes, which argues against simple decay into pseudogenes.

![Beside a cloverleaf whose predicted amino acid conflicts with its anticodon, bars show the wrong amino acid predicted for 99% of 1,388 tRNA-like genes and all 59 in new genomes, but only 1–2% of ordinary alanine, leucine and serine tRNAs.](figures/ev-bodies-chart.svg)

**Fig. 3.** Most tRNA-like RNAs are predicted to carry the wrong amino acid for their anticodon. The cloverleaf (left) marks examples of identity determinants, the nucleotides by which aminoacyl-tRNA synthetases recognize tRNAs. Bars (right) show the percentage of genes whose determinants predict an amino acid that conflicts with the anticodon. This conflict occurs in 1,372 of the 1,388 tRNA-like genes that could be assigned an amino acid and in all 59 scored in newly deposited Acidobacteriota genomes, compared with 1–2% of ordinary alanine, leucine, and serine tRNA genes, the control. Charging with amino acids was not measured.

**Limitations.** Predicted mischarging does not show that the tRNA-like RNAs need silencing, because they could be inert or harmless. Body–anticodon conflict was equally common at loci with complete antisense genes and those lacking the antisense promoter.

- **Data:** GenBank Acidobacteriota genomes; Example carrier genomes (D4); tRNA gene predictions
- **Inputs:** Identity determinants were scored in 1,458 tRNA-like genes and 150,007 ordinary tRNAs, and isotype models were applied to 531 and 1,310, respectively. The GenBank set comprised 7,996 Acidobacteriota genomes, and newly deposited genomes were those added since September 3, 2025. Genomes of *Sulfotelmatobacter* (GCA_963715875.1), *Koribacter* (GCF_000014005.1), and *Silvibacterium bohemicum* (GCF_001006305.1) were examined individually.
- **Method:** Each body was assigned an amino acid from published identity determinants [10], including G3:U70 for alanine, A20 for arginine, and a long variable arm with A73 for leucine or with G73 for serine. Isotype models provided a separate assignment. Both assignments were compared with the anticodon, and ordinary tRNAs served as controls. The acceptor and T stems were counted as intact or nearly so if at least 11 of their 12 base pairs were retained. A standard anticodon arm required a paired stem, U33, and purine 37. GenBank genomes were searched for tRNAs with nhmmer and then for a downstream antisense sequence, and loci with a complete antisense gene were scored.
- **Outputs:** For each gene, the predicted amino acid was recorded and scored for agreement with the anticodon. Stem base pairs and conserved loop nucleotides were counted in tRNA-like genes and ordinary tRNAs.

### E3. Long-read RNA-seq from one soil study detects separate antisense RNAs, as well as tRNA-like RNAs that are mostly longer than mature tRNAs.

To determine whether the antisense gene is transcribed separately, RNA ends were mapped in a reanalysis of nanopore cDNA reads from a soil metatranscriptome. A short, separate RNA should begin just after the predicted promoter, whereas a read-through transcript should continue from the upstream tRNA-like gene. Of 103 antisense RNA molecules, 78 began at the predicted start site, and most of these came from the acidobacterium *Sulfotelmatobacter*. The starts peaked sharply at this site: in an overlapping count, 40 of 50 reads began there, compared with at most 1 read in any nearby control window (Fig. 4a). Some tRNA-like genes were also transcribed, and their RNAs were usually longer than a mature tRNA (Fig. 4b), as reported for a *Bacillus cereus* pseudo-tRNA [11]. Even so, the tRNA-like reads from *Sulfotelmatobacter* loci ended about 42 nucleotides before the antisense start site, a gap that argues against read-through as the source of the antisense RNAs at these loci.

![Under a map in which the tRNA-like RNA ends about 42 nucleotides before the antisense RNA, 40 of 50 antisense reads start at the predicted site against at most one in each of five control windows, and a second chart shows that 97% of classified tRNA-like RNAs have a 3′ extension against 6% of ordinary tRNAs.](figures/ev-reads-chart.svg)

**Fig. 4.** Long-read RNA-seq from one soil study detects separate antisense RNAs and mostly extended tRNA-like RNAs. (a) Below a *Sulfotelmatobacter* locus map, 40 of 50 antisense reads begin at the predicted start site, compared with at most 1 per control window, shifted upstream or downstream. (b) Among RNAs classified as mature or 3′-extended, 32 of 33 tRNA-like RNAs are extended, compared with 25 of 442 ordinary tRNAs, the control. Six further studies, which could barely capture short RNAs, mostly found antisense sequences within read-through transcripts from tRNA-like genes.

**Limitations.** The seemingly separate antisense RNAs could be library artifacts or fragments of longer transcripts. Most antisense molecules in six further studies (47 of 55) were read-through transcripts, although those libraries could barely capture short RNAs.

- **Data:** Soil long-read metatranscriptome (D1); Second soil RNA study (D2); Other RNA libraries (D5)
- **Inputs:** Nanopore cDNA reads came from soil study SRP493328, and all 39 of its runs were scored for mature and extended tRNA-like RNAs. The overlapping count used four runs (SRR28223358, SRR28223359, SRR28223360, and SRR28223363) of 11 that were searched against 938 loci. Further RNA libraries included those from a second soil (SRP058431), from sand, meadow, and forest soils (SRP622030), and from peat (ERP136567, and 48 stranded runs from Stordalen Mire, such as SRR30280391 and SRR35944367).
- **Method:** Transcription was predicted to start at the seventh nucleotide after the −10 promoter box, and the 78 starts lay within 2 nucleotides of this site. Excluding the 40 molecules that had served as search queries left 42 of 63 starting there. For the overlapping count, reads with an exact 24-nucleotide match to a locus were aligned locally (Biopython PairwiseAligner) and were kept if they were at least 85% identical over at least 40 nucleotides. Starts within 3 nucleotides of the site were compared with starts in control windows shifted by −40, −30, −20, +15, and +25 nucleotides. This test, which was specified in advance, required 20 or more fragments from three or more studies, with at least 30% starting at the site. The decisions to treat the single study as support and to examine the second soil were made post hoc.
- **Outputs:** The strand, start, and end of each read were recorded relative to the predicted start site and terminator, along with the number of reads from each distinct RNA. The 3′ end of each tRNA-like molecule was scored as mature, extended, or neither.

### E4. Cyanophage genomes contain the same kind of antisense gene, in this case complementary to the anticodon arm of a functional host tRNA.

About 10.7 million viral contigs were searched for genes antisense to the tRNAs of *Synechococcus*, a host of cyanophages. The search required the same arrangement as in bacteria: a promoter, a sequence complementary to the anticodon arm, and a terminator. A cyanophage gene antisense to tRNA-Val met these criteria in 291 related genomic contexts, compared with at most 5 contexts for decoy arms, the control for chance matches. In RNA-seq data from one infection, chimeric reads, which can arise when two paired RNAs are ligated together, gave indirect evidence that the RNA from this gene contacts tRNA-Val. Of the five RNAs ligated to the antisense RNA, four were halves of tRNA-Val, even though this tRNA supplied only 3% of all tRNA ligation junctions. Beyond this example, a separate search with different criteria found 34 similar arrangements in phage and plasmid collections, compared with 12 in each of two controls. Together, these findings suggest that genes antisense to anticodon arms are not confined to the bacterial tRNA-like loci.

**Limitations.** Phage and plasmid results do not address the bacterial loci themselves. Transcription initiation signals peaked at the phage gene’s predicted start in one study but missed the expected fivefold enrichment in one host strain.

- **Data:** Viral contigs (IMG/VR 4.1); Phage and plasmid collections; Phage infection RNA sequencing data
- **Inputs:** Viral contigs came from IMG/VR 4.1, anticodon arms came from 40 *Synechococcus* tRNAs, and chimeric reads came from RNA-seq libraries of one phage infection. For the separate search, six phage and plasmid collections supplied 960,638 tRNA predictions.
- **Method:** A viral sequence was counted as an antisense gene if it lay between a promoter and a terminator and was complementary to at least 15 nucleotides of a host or decoy anticodon arm. RNAs ligated to the antisense RNA were identified in chimeric reads, and the share of tRNA-Val among them was compared with its share of all tRNA junctions. Transcription initiation was assessed from RNA 5′ ends enriched by tobacco acid pyrophosphatase.
- **Outputs:** Genomic contexts were counted per host or decoy arm, and junctions were counted per ligated RNA.

## Validation

_None._

## Follow-ups

*If bacterial antisense RNAs silence tRNA-like RNAs that would otherwise cause mistranslation…*

### Q1. Does phage infection free the tRNA-like RNAs and turn mistranslation against the virus?

Viruses rely on their host to translate accurately, so errors made on demand could be a defense. *Escherichia coli* engineered to read two serine codons as leucine resists viruses by mistranslating their proteins [12]. Because phages can deplete a bacterial RNA antitoxin by halting host transcription [13], infection might likewise remove the antisense RNAs, freeing stored tRNA-like RNAs just when most new proteins are viral. An answer could reveal natural immune systems that corrupt translation instead of stopping it.

### Q2. Does escape from solitary antisense genes drive the tRNA-like RNAs to misread new codons?

Conflict between selfish genes could generate new ways to misread the genetic code. If tRNA–antisense pairs spread as toxin–antitoxin systems, the observed solitary antisense genes might disarm incoming pairs, much as a chromosomal *Erwinia* system protects against its plasmid counterpart [14]. Because the antisense RNA covers the anticodon, a pair could escape by changing that triplet in both genes and still work: yeast serine tRNAs mistranslate with several engineered anticodons [15]. Finding such escapes might explain how mistranslating tRNAs diversify without benefiting cells.

## Data sources

### D1. Soil long-read metatranscriptome

Nanopore cDNA reads of soil RNA from a comparison of extraction kits

- [SRP493328](https://www.ncbi.nlm.nih.gov/sra/?term=SRP493328)
- [SRR28223358](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223358)
- [SRR28223359](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223359)
- [SRR28223360](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223360)
- [SRR28223363](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28223363)

### D2. Second soil RNA study

Soil RNA reads showing tRNA-like precursors of two element families

- [SRP058431](https://www.ncbi.nlm.nih.gov/sra/?term=SRP058431)

### D3. GTDB release 232

Representative bacterial and archaeal genomes used for a second element count

### D4. Example carrier genomes

*Sulfotelmatobacter*, *Silvibacterium bohemicum*, *Anaerolinea thermophila*, and Palsa-744 genomes carrying complete or partial elements

- [GCA_963715875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963715875.1/)
- [OY970281.1](https://www.ncbi.nlm.nih.gov/nuccore/OY970281.1)
- [GCF_001006305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001006305.1/)
- [GCF_000199675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000199675.1/)
- [GCA_963695305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963695305.1/)

### D5. Other RNA libraries

Wetland, peat, permafrost, and soil RNA libraries examined as possible replicates

- [ERP126103](https://www.ncbi.nlm.nih.gov/sra/?term=ERP126103)
- [SRP512263](https://www.ncbi.nlm.nih.gov/sra/?term=SRP512263)
- [SRP508967](https://www.ncbi.nlm.nih.gov/sra/?term=SRP508967)
- [SRP622030](https://www.ncbi.nlm.nih.gov/sra/?term=SRP622030)
- [ERP136567](https://www.ncbi.nlm.nih.gov/sra/?term=ERP136567)
- [SRP505385](https://www.ncbi.nlm.nih.gov/sra/?term=SRP505385)

## References

1. Mukai et al. 2016, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Identified 8/4 and 9/3 tRNAs, proposed as suppressors or regulatory RNAs in Acidobacteria, that inserted serine, alanine, or cysteine at stop and sense codons in *Escherichia coli*. [Link](https://doi.org/10.1093/nar/gkw898)
2. Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” Reviewed allo-tRNAs, noting that the abundant UAU group did not function in translation in *E. coli* and was hypothesized to be associated with transposons or toxin-antitoxin systems. The review also noted polycistronic allo-tRNA transcripts in soil. [Link](https://doi.org/10.3389/fmicb.2020.596914)
3. Cheng et al. 2021, Nucleic Acids Research. “Divergent degeneration of creA antitoxin genes from minimal CRISPRs and the convergent strategy of tRNA-sequestering CreT toxins.” [Link](https://doi.org/10.1093/nar/gkab821)
4. Thisted & Gerdes 1992, Journal of Molecular Biology. “Mechanism of post-segregational killing by the hok/sok system of plasmid R1.” Unstable Sok antisense RNA, complementary to the *hok* mRNA leader, repressed *hok* translation indirectly via translational coupling to the overlapping *mok* reading frame. [Link](https://doi.org/10.1016/0022-2836%2892%2990714-u)
5. Sahu et al. 2026, bioRxiv (Cold Spring Harbor Laboratory). “Evidence for a regulatory role of the evolutionarily conserved sequence complementarity between tRNAs.” [Link](https://doi.org/10.64898/2026.09.02.748885)
6. Vitali & Kiss 2019, Genes & Development. “Cooperative 2′-O-methylation of the wobble cytidine of human elongator tRNAMet(CAT) by a nucleolar and a Cajal body-specific box C/D RNP.” Human nucleolar SNORD97 and Cajal-body SCARNA97 were predicted to base-pair with the elongator tRNA-Met(CAT) anticodon arm and cooperatively guided 2′-O-methylation of wobble C34. [Link](https://doi.org/10.1101/gad.326363.119)
7. Leskiw et al. 1993, Journal of Bacteriology. “Accumulation of bldA-specified tRNA is temporally regulated in *Streptomyces coelicolor* A3(2).” Promoter probing and in vitro transcription gave evidence of an antisense RNA starting within *Streptomyces coelicolor* *bldA*, suggested to inhibit processing of the tRNA’s primary transcript. [Link](https://doi.org/10.1128/jb.175.7.1995-2005.1993)
8. Pust et al. 2022, Journal of Bacteriology. “Direct RNA Nanopore Sequencing of *Pseudomonas aeruginosa* Clone C Transcriptomes.” Direct RNA and Illumina sequencing both found 13 antisense tRNAs in *Pseudomonas aeruginosa* clone C, 11 of them with highly expressed sense counterparts. [Link](https://doi.org/10.1128/JB.00418-21)
9. Gandini Attardi & Tocchini-Valentini 2002, RNA. “Trans-acting RNA inhibits tRNA suppressor activity in vivo.” Designed an RNA with a loop complementary to a suppressor tRNA’s anticodon loop, whose coexpression in *Escherichia coli* inhibited that tRNA. [Link](https://rnajournal.cshlp.org/content/8/7/904.short)
10. Giegé & Eriani 2023, Nucleic Acids Research. “The tRNA identity landscape for aminoacylation and beyond.” Compiled experimentally validated tRNA identity determinants and antideterminants across life’s domains, chiefly at discriminator and anticodon positions, noting considerable species-specific variation challenging universal rules. [Link](https://doi.org/10.1093/nar/gkad007)
11. Rogers et al. 2012, PLoS ONE. “A Pseudo-tRNA Modulates Antibiotic Resistance in *Bacillus cereus*.” RACE mapping showed the *Bacillus cereus* pseudo-tRNA tRNA-Other is transcribed within longer, iron-regulated RNAs, suggested to act as a tRNA-like element in a regulatory RNA. [Link](https://doi.org/10.1371/journal.pone.0041248)
12. Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” Recoded *Escherichia coli* cells that translated two of the six serine codons as leucine resisted viral infections by mistranslating viral proteomes. [Link](https://doi.org/10.1038/s41586-023-05824-z)
13. Hsueh et al. 2023, bioRxiv (Cold Spring Harbor Laboratory). “Time to lysis determines phage sensitivity to a cytidine deaminase toxin/antitoxin bacterial defense system.” Phage-induced shutoff of bacterial transcription led to degradation of the labile RNA antitoxin AvcI, activating the toxin AvcD, which protected against phage T5 but not T7. [Link](https://doi.org/10.1101/2023.02.09.527960)
14. Bast et al. 2008, Journal of Bacteriology. “Chromosomal Toxin-Antitoxin Systems May Act as Antiaddiction Modules.” The chromosomal *ccd* system of *Erwinia chrysanthemi* protected cells from killing by its plasmid homolog, and such protection was proposed to select for plasmid toxins that escape recognition. [Link](https://doi.org/10.1128/jb.00357-08)
15. Zimmerman et al. 2018, Nucleic Acids Research. “Conditional accumulation of toxic tRNAs to cause amino acid misincorporation.” In *Saccharomyces cerevisiae*, mass spectrometry identified hundreds of peptides with the expected serine substitutions for five of six serine tRNAs with engineered anticodons. [Link](https://doi.org/10.1093/nar/gky623)

## Related conjectures

- [284. Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs](../../02-gene-editors/284-archaeal-tnpb-relatives-and-trna/conjecture.md)
- [63. Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases](../../01-genetic-codes/063-giant-bacterial-trnas/conjecture.md)
- [81. A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons](../../01-genetic-codes/081-stop-codon-recoding/conjecture.md)
- [200. Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin](../../01-genetic-codes/200-viral-trnas-with-an-extra-hairpin/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/165

---
id: 224
title: "Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Protists and algae", "RNA processing", "Code and translation", "Organelles and symbiosis", "Marine", "Splicing and RNA processing", "Genetic code and translation", "Frameshifting", "Mitochondria", "Ribosomes", "Protists", "Molecular biology", "Evolutionary biology", "translational bypassing", "mitochondrial translation", "foraminifera", "Uncultured foraminifer-like protists from coral, sponge, and sediment samples", "Microbes", "Genes and RNA", "Proteins", "RNA reads", "DNA reads", "Genomes"]
related: [222, 67, 30, 29]
version: 1
released_at: "2026-12-17T16:21:10Z"
source: "https://conjectures.claude.com/genome-gazing/224"
---

# 224. Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene

## Teaser

The inserts remain in the RNA, and most lie between matching codons, where a ribosome could leave one coding piece and resume at the next.

## Significance if true

Inserts that interrupt a gene are normally spliced out of its RNA. In rare cases, known from phages and yeast mitochondria, the ribosome instead skips the insert during translation. This process, called programmed bypassing, is cued by a stop codon or a rare or unused codon. If the conjecture is correct, mitochondrial ribosomes in some foraminifer-like protists would bypass inserts on a far larger scale, mostly without such a cue. Translation itself could take the place of splicing, even in a highly fragmented gene.

## Summary

During programmed translational bypassing, the peptidyl-tRNA leaves a take-off codon, crosses an insert, and re-pairs with a matching landing codon. In mitochondria of the yeast *Magnusiomyces capitatus*, such inserts begin with an unused codon [1], and up to 12 occur in one mRNA (Fig. 1a). Sequences from coral, sponge, and sediment samples now reveal hundreds of inserts in the mitochondrial genes of uncultured foraminifer-like protists, with up to about 50 in *cox1* alone. These inserts remain in the RNA: in nine public RNA-seq runs, fragments crossed an insert’s 5′ end 30,563 times (summed over inserts), whereas only 122 fragments joined adjacent coding pieces, and those were all ascribed to other species or another haplotype (Fig. 1b). Most inserts also lie between matching in-frame codons, as expected for take-off and landing (Fig. 1c), but unlike the yeast inserts, they usually begin with a sense codon in ordinary use. The protists’ mitochondrial ribosomes may thus bypass the retained inserts, mostly without a stop, rare, or unused codon as the cue.

![A typical insert is spliced out, yeast mitochondrial ribosomes bypass up to 12 inserts that begin with an unused codon, and protist ribosomes may bypass up to about 50 in cox1 RNA that usually begin with an ordinary codon, with bars showing 30,563 insert-end crossings against 122 joined fragments and matching codons in 308 of 500 inserts against 111 and 184 in controls.](figures/figure.svg)

**Fig. 1.** Mitochondrial ribosomes of foraminifer-like protists may bypass unspliced inserts, sequences that interrupt genes. (a) Inserts are typically spliced out, but *Magnusiomyces* mitochondrial ribosomes, cued by an unused codon, leave a take-off codon and resume at a matching landing codon. Most protist inserts between matching codons (738 of 811) instead begin with an ordinary sense codon, and the cue is unknown. Insert counts shown are for one yeast mRNA and protist *cox1* RNA. Dashed lines mark proposed steps. (b) In nine runs, the RNA-seq count of insert 5′-end crossings was 30,563 (summed over 519 inserts), indicating retention, possibly in precursor RNA. Only 122 fragments joined adjacent coding pieces as if spliced, and all were ascribed to other species or another haplotype. (c) As expected for bypassing, take-off and landing codons share their first two bases in 308 of 500 protist inserts, compared with 111 and 184 in controls that shift the comparison one base out of frame.

## Outcome

_None._

## Evidence

### E1. RNA-seq reads show that a clade of foraminifer-like protists retains hundreds of inserts in its mitochondrial transcripts, with up to about 50 in *cox1* alone.

Contigs from coral, sponge, and sediment samples contained mitochondrial genes divided by inserts into short coding pieces. Five of the six longest *cox1* contigs had their best RefSeq match in foraminifera, pointing to a foraminifer-like clade as the source. Within this clade, *cox1* ranged from uninterrupted to highly fragmented, with 50 inserts in one coral metatranscriptome. Across nine genes, the same metatranscriptome had 246 inserts (Fig. 2b). This number exceeds the 81 bypass elements in mitochondria of the yeast *Magnusiomyces capitatus* [1] and the 43 predicted in *M. clavatus* [2]. Bypassing would leave the protist inserts in the RNA, whereas splicing would remove them and join adjacent coding pieces. Nine short-read RNA-seq runs covered both ends of all 519 inserts tested. In these runs, fragments crossed an insert’s 5′ end 30,563 times (summed over inserts; at 416 of the inserts, 28,066 crossings came from 17,745 fragments). Only 122 fragments, however, joined two coding pieces, and all 122 were ascribed to other species or to a haplotype without the insert (Fig. 2a). Insert retention recurred in seven additional runs, and strand-specific reads excluded DNA carryover as its cause in the coral metatranscriptome. By contrast, the host coral’s mitochondrial *cox1* intron was 90–98% spliced in three coral libraries that contain inserts (two of the nine runs and SRR7089195; Fig. 2a). Of the 811 protist inserts between matching codons (below), 748 shift the reading frame or contain an in-frame stop codon, so they cannot simply be translated. Together, these results argue against removal of the inserts by ordinary splicing.

![Bars show protist inserts almost always retained in RNA while the host coral intron is 90–98% spliced, and 246 protist inserts, 50 of them in cox1, against 81 and a predicted 43 bypass elements in two yeasts.](figures/ev-retention-chart.svg)

**Fig. 2.** Foraminifer-like protists retain hundreds of gene-interrupting inserts in mitochondrial RNA, which could be unprocessed precursor. (a) RNA-seq fragments from nine runs crossed insert 5′ ends 30,563 times (summed over inserts), whereas only 122 fragments, ascribed to other species or haplotypes, joined adjacent coding pieces. The host coral’s *cox1* intron, a splicing control from three coral runs, two of them among the nine, was at most 10% retained. (b) Nine protist genes from one coral metatranscriptome contain 246 inserts, including about 50 in *cox1*, compared with 81 bypass elements (mRNA segments that ribosomes skip) in the yeast *Magnusiomyces capitatus* and 43 predicted in *M. clavatus*.

**Limitations.** The insert-retaining reads could come from unprocessed precursors rather than mature mRNA. A diverged gene copy without inserts could supply the protein, because insert-free reads exist and the test for such a copy was weak.

- **Data:** Sequence Read Archive RNA runs; RefSeq Cox1 sequences; Foraminiferal mitochondrial genomes (D7)
- **Inputs:** Nine RNA-seq runs with 519 inserts (SRR6256312, ERR9489133, ERR9489140, SRR27167279, SRR14039613, SRR8820976, SRR8491951, SRR15041506, SRR31736927), of which the first is the strand-specific coral metatranscriptome. Seven additional RNA-seq runs with 74 inserts (SRR10604735, SRR39378626, SRR14577708, SRR32559090, SRR18215595, SRR22548868, SRR35786800). Eight RNA-seq runs searched at inserts identified in DNA (SRR6703463, SRR7879353, SRR8386109, SRR18078855, SRR7089189, SRR32559099, SRR18552025, SRR5601457). A set of 2,381 RefSeq Cox1 sequences (all nonanimal entries and every 60th animal entry), including those of the foraminifera *Neorotalia gaimardi* (NC_072674) and *Calcarina hispida* (NC_072675).
- **Method:** Inserts were located with custom aligners, and fragments that cross an insert end or join two coding pieces were counted on contigs assembled from the same reads. Further searches for joined coding pieces covered 54 RNA runs and inserts identified in DNA. Strand specificity was checked on *nad4*, and processed termini were sought in an exploratory comparison of read depth within and beyond each gene. Cox1 sequences were locally aligned (BLOSUM62) to RefSeq (November 2026) and compared in neighbor-joining and maximum-likelihood trees.
- **Outputs:** Numbers of insert-retaining and joined fragments at each insert, sequence identities of joined reads sampled from the seven additional runs, and the best RefSeq match for each *cox1* contig.

### E2. Gene alignments place most inserts between matching in-frame codons, as expected for bypassing, and show that the coding pieces remain conserved.

The take-off codon before each insert was compared with the landing codon at its end, because a bypassing ribosome pairs the same tRNA with both. In one set of RNA and DNA sequencing runs, these codons shared their first two bases in 811 of 842 inserts (the third base often differed; Fig. 3a). This count relies on an aligner that rewards matches, but protein alignment alone also gave an excess of matches. The match recurred in a second set of runs, where it depended on the reading frame. Of 500 inserts whose take-off codon was located from an opening motif near their start, 308 had an in-frame match, compared with 111 and 184 in controls one base out of frame. An in-frame match is favored by bypassing but not by splicing or by separate translation of unspliced pieces, which probably occurs in wasp *cox2* [3]. Where the two codons encoded different amino acids, homologous proteins usually had the residue of the take-off codon (24 of 33 such cases, compared with 4 for the landing codon), as bypassing also predicts. Finally, between two samples of one species, 22 of 47 inserts had a frameshifting difference in length, yet all 47 downstream coding pieces aligned without gaps (Fig. 3b). This conservation argues against decay into pseudogenes.

![Under small gene drawings, one with a dashed arc for the proposed bypass, columns show matching take-off and landing codons in 811 of 842 and 308 of 500 protist inserts in two sets of sequencing runs, against 111 and 184 of 500 in the second set's controls one base out of frame, and a frame-shifting length difference between two samples of one species in 22 of 47 inserts but none of 47 coding pieces.](figures/ev-codon-chart.svg)

**Fig. 3.** Most protist mitochondrial inserts lie between matching in-frame codons, as expected for bypassing. (a) Take-off and landing codons, where ribosomes would leave and resume, shared their first two bases in 811 of 842 inserts placed by a match-rewarding aligner (first set of sequencing runs). Among 500 inserts located by their opening motif (second set), 308 had in-frame matches, compared with 111 and 184 in controls shifted one base out of frame. (b) Between two samples of one species, 22 of 47 inserts had frameshifting length differences, whereas all 47 downstream coding pieces aligned without gaps.

**Limitations.** Matching codons could reflect duplications left by mobile elements rather than bypassing. Each of 50 bypasses would need about 97% efficiency for one-fifth of ribosomes to complete Cox1, whereas phage T4 bypassing reaches only about 50%.

- **Data:** Sequence Read Archive runs; Assembled RNA/DNA contigs (Logan and custom assemblies)
- **Inputs:** A first set of 27 RNA and DNA runs from 21 studies (including SRR6256312, ERR9489140 and SRR27167279), with 842 inserts in ten genes. A second set of 57 runs from 45 studies, with 627 inserts, of which 500 from 51 runs had an opening motif. One of the 57 runs is another deposit of a run in the first set. Forty-seven inserts and their downstream coding pieces from two samples of one species.
- **Method:** In the first set, an insert was counted where two custom aligners agreed, one using protein alignment alone and one also rewarding codon matches. Neither aligner used the motifs. Of 1,133 inserts placed by protein alignment alone, the 989 with an opening motif were scored for matches, with a control shifted by 4–6 nucleotides. For these inserts and those of the second set, the take-off codon was located from the opening motif. Criteria for the first set were fixed after about 100 inserts had been inspected but before any count, and tests on the second set were specified in advance. The residue comparison was post hoc, as was the exclusion of other organisms’ genes.
- **Outputs:** The length and the take-off and landing codons of each insert, match frequencies by position and offset, the homologous residues of relatives at each site, and alignment gaps in each coding piece.

### E3. Codon counts show that, unlike known programmed bypass elements, most inserts between matching codons do not begin with a stop or rare codon.

A cue for bypassing was sought in the first codon of each insert, which directly follows the take-off codon. At this position, yeast bypass elements have an unused codon that blocks translation [1], and homologs of the phage T4 element have a stop or rare codon [4]. By contrast, the protist inserts varied widely, with 62 different first codons among the 811 inserts that lie between matching codons. Only 68 of these inserts began with a stop codon, and 5 began with a rare codon (under 0.2% of codon usage). The other 738 inserts (91%) began with an ordinary sense codon (Fig. 4a), a share that would still be 89% if UGA were read as a stop rather than as tryptophan. Likewise, in a second set of sequencing runs, only 46 of 308 inserts began with a stop or rare codon, compared with baseline counts of 45 and 52 in the other two reading frames (Fig. 4b). This lack of enrichment leaves the cue for most of the proposed bypasses unknown.

![Known bypass elements begin with a stop, rare or unused codon, whereas bars show 738 of 811 protist inserts beginning with an ordinary codon, and stop or rare first codons about as common in frame (46 of 308) as in the other two reading frames (45 and 52).](figures/ev-takeoff-chart.svg)

**Fig. 4.** Unlike known translational bypass elements, most protist mitochondrial inserts between matching codons begin with an ordinary sense codon. (a) The first codon follows the take-off codon, where bypassing would start. Rare codons each account for under 0.2% of codon usage, and other sense codons are ordinary. In the first set of sequencing runs, 738 inserts began with an ordinary codon, 68 with a stop, and 5 with a rare codon. (b) In the second set, 46 inserts began with an in-frame stop or rare codon, compared with 45 and 52 in the other two reading frames (controls).

**Limitations.** Ordinary codons could still cue bypassing if their tRNAs are scarce [5]. Stop codons occurred within the first three codons in 25% of inserts, above baselines of 15–22% from insert interiors and other reading frames.

- **Data:** Sequence Read Archive runs; Contig codon usage
- **Inputs:** The 811 inserts between matching codons from the first set of 27 runs, with boundaries from the aligner that rewards matches, and the 308 inserts with an in-frame match from the second set of 57 runs. Codon usage, pooled over the first set and taken separately for each run of the second.
- **Method:** A custom program classed the first codon of each insert under genetic code 4, in which UAA and UAG are stops. For each run of the second set, the share of stop or rare codons was compared between the three reading frames. Stops within three codons of take-off were counted separately, and editing was examined in an exploratory comparison of RNA and DNA reads.
- **Outputs:** The identity and class of the first codon of each insert, and numbers of stop or rare codons by reading frame and by run.

### E4. Assembled contigs show that most inserts also share two short sequence motifs, one near each end.

The inserts were searched for shared sequences, which are candidates for the unknown bypass cue because mRNA signals often enhance frameshifting and other recoding events [6]. In most inserts, an opening motif (GGC or GGU) lay about nine nucleotides past the take-off codon, and a closing motif (typically UAAGNCC) lay shortly before the landing codon (Fig. 5). The strict pair, GGC with UAAGNCC, was present in 412 of 811 inserts. With variant forms included, both motifs were present in 632 of the 811, compared with 11 in a shuffled control. The 811 inserts came from contigs selected by the closing motif itself, but on contigs selected by coding sequence, both motifs were still present in 940 of 1,402 inserts (67%; Fig. 5). The motifs also helped to locate inserts without protein alignment. A custom program that used only the motifs, the codon match, and stop codons predicted 365 inserts, which included 158 of 258 known inserts outside its training set. In controls, the same program found only 4 of these 258 inserts when given reversed motifs and only 3 when given motifs from the opposite strand. The two motifs thus mark the boundaries of most inserts.

![An insert carries GGC or GGU about nine nucleotides past the take-off codon and typically UAAGNCC shortly before the landing codon, and bars show both motifs in 632 of 811 inserts, against 11 in a shuffled control, and in 940 of 1,402 inserts on contigs selected by coding sequence.](figures/ev-motifs-chart.svg)

**Fig. 5.** Most mitochondrial inserts of foraminifer-like protists share two motifs. The diagram shows approximate motif positions between the take-off and landing codons, where ribosomes may suspend and resume translation (nt, nucleotides; N, any base). Bars show that both motifs, including variants, occur in 632 of 811 inserts on contigs selected by the closing motif, compared with 11 in the shuffled control, and in 940 of 1,402 inserts on contigs selected by coding sequence. A separate count found both motifs in only 48% of inserts when protein alignment alone set insert boundaries (not shown).

**Limitations.** The motifs are unproven as bypass cues and could equally be ends of mobile elements [1]. The strict motif pair was conserved in only 34% of same-position insert comparisons, against at least 80% expected for a cue.

- **Data:** Sequence Read Archive runs; Assembled contigs (Logan and custom assemblies of the public reads)
- **Inputs:** The 811 inserts between matching codons and 1,402 inserts on contigs selected by coding sequence. For the insert-predicting program, a training set of 37 *cox1* inserts and a test set of 258 inserts from other genes and three other species.
- **Method:** An opening GGY and a closing ARRNCC, WAGYCC, or AUBCC were sought at insert ends and in a shuffled control. The choice of these variants was exploratory. In a test specified in advance, conservation of the strict pair was scored in 32 comparisons between inserts that share a gene position and would require bypassing. Nucleotide identity at shared positions was also compared between motifs and insert interiors.
- **Outputs:** The presence and form of the motifs in each insert, the inserts recovered with each motif set, and motif conservation for each pair of inserts at a shared position.

## Validation

_None._

## Follow-ups

*If mitochondrial ribosomes of foraminifer-like protists bypass dozens of unspliced inserts in one gene…*

### Q1. Does a ribosome that bypasses the first insert stay primed to bypass the rest?

Dozens of consecutive bypasses may help show whether ribosomes remember earlier events. Only about half of ribosomes bypass [7] a single phage T4 insert, a rate at which almost none would cross 50 inserts. Yet recoding can improve along an mRNA: where oyster ribosomes read 46 stop codons as selenocysteine, estimated efficiency rises from about 5% to nearly 100% [8]. A similar rise along protist *cox1* could reveal a lasting bypass mode, with only the first insert needing a strong cue.

### Q2. Did the protists’ ribosomes lose parts that normally restrain bypassing, allowing inserts to spread?

Ribosomes that routinely skip may reveal what keeps other ribosomes reading codon by codon. In reconstituted bacterial ribosomes, removing one ribosomal RNA base that contacts mRNA increases frameshifting [9], and in *Escherichia coli*, a mutation in ribosomal protein L9 can increase bypassing [10]. Foraminifera have truncated, divergent mitochondrial ribosomal RNA genes [11], so the foraminifer-like protists may have shed similar restraints. Ribosomal differences between lineages with uninterrupted and fragmented *cox1* could show which loss turned a rare error into an essential step.

## Data sources

### D1. Stranded coral RNA run

Coral metatranscriptome from Mexico (*Siderastrea*); 246 inserts in nine genes, 50 in *cox1*

- [SRR6256312](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256312)

### D2. Nine RNA runs

Public RNA runs in which both ends of 519 inserts were read

- [SRR6256312](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256312)
- [ERR9489140](https://www.ebi.ac.uk/ena/browser/view/ERR9489140)
- [ERR9489133](https://www.ebi.ac.uk/ena/browser/view/ERR9489133)
- [SRR27167279](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27167279)
- [SRR14039613](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039613)
- [SRR8820976](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820976)
- [SRR8491951](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8491951)
- [SRR15041506](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15041506)
- [SRR31736927](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31736927)

### D3. Further RNA runs

Seven public RNA runs containing 74 further inserts tested for joined reads

- [SRR10604735](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10604735)
- [SRR39378626](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39378626)
- [SRR14577708](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14577708)
- [SRR32559090](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32559090)
- [SRR18215595](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215595)
- [SRR22548868](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22548868)
- [SRR35786800](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786800)

### D4. RNA runs for inserts called from DNA

Eight public RNA runs used for inserts called from DNA

- [SRR6703463](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6703463)
- [SRR7879353](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7879353)
- [SRR8386109](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8386109)
- [SRR18078855](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18078855)
- [SRR7089189](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7089189)
- [SRR32559099](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32559099)
- [SRR18552025](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18552025)
- [SRR5601457](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5601457)

### D5. Insert-bearing source runs

Public coral, sponge, seagrass, marsh, sediment, and other marine or coastal runs yielding insert-bearing mitochondrial contigs

- [ERR9489133](https://www.ebi.ac.uk/ena/browser/view/ERR9489133)
- [ERR9489140](https://www.ebi.ac.uk/ena/browser/view/ERR9489140)
- [ERR10921343](https://www.ebi.ac.uk/ena/browser/view/ERR10921343)
- [SRR11829101](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829101)
- [SRR11829143](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829143)
- [SRR12660288](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660288)
- [SRR12660348](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660348)
- [SRR14039613](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039613)
- [SRR15041506](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15041506)
- [SRR20820735](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20820735)
- [SRR20820739](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20820739)
- [SRR25569774](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569774)
- [SRR25569776](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569776)
- [SRR27167279](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27167279)
- [SRR28400122](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28400122)
- [SRR31736927](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31736927)
- [SRR36156618](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36156618)
- [SRR36670644](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36670644)
- [SRR36670645](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36670645)
- [SRR5601455](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5601455)
- [SRR6256312](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256312)
- [SRR6256325](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256325)
- [SRR7089195](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7089195)
- [SRR8491951](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8491951)
- [SRR8820786](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820786)
- [SRR8820895](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820895)
- [SRR8820976](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820976)

### D6. Further test runs

The 51 of 57 further runs whose inserts have the opening motif, separate from the 27-run set (one is a second deposit of a source run), in which the codon match and first codons were tested

- [ERR10921296](https://www.ebi.ac.uk/ena/browser/view/ERR10921296)
- [ERR10921557](https://www.ebi.ac.uk/ena/browser/view/ERR10921557)
- [ERR3624090](https://www.ebi.ac.uk/ena/browser/view/ERR3624090)
- [SRR10604735](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10604735)
- [SRR11828460](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11828460)
- [SRR11828805](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11828805)
- [SRR11829144](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829144)
- [SRR12578067](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12578067)
- [SRR12660294](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660294)
- [SRR12660970](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12660970)
- [SRR13164999](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13164999)
- [SRR13249693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13249693)
- [SRR14039612](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039612)
- [SRR14295596](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14295596)
- [SRR14577708](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14577708)
- [SRR18215584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215584)
- [SRR18215585](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215585)
- [SRR18215595](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18215595)
- [SRR21237622](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21237622)
- [SRR22548868](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22548868)
- [SRR22809411](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22809411)
- [SRR25343838](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343838)
- [SRR25343839](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25343839)
- [SRR25569769](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569769)
- [SRR25569782](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569782)
- [SRR25569790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569790)
- [SRR26423579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26423579)
- [SRR28002489](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28002489)
- [SRR28002506](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28002506)
- [SRR30325048](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30325048)
- [SRR30325050](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30325050)
- [SRR30503370](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30503370)
- [SRR30757754](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30757754)
- [SRR32559090](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32559090)
- [SRR34933918](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34933918)
- [SRR34936172](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34936172)
- [SRR3503429](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3503429)
- [SRR35786800](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35786800)
- [SRR3578778](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3578778)
- [SRR36568117](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36568117)
- [SRR36568121](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36568121)
- [SRR36568122](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36568122)
- [SRR36670656](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36670656)
- [SRR37433722](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37433722)
- [SRR39378623](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39378623)
- [SRR39378626](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39378626)
- [SRR39769053](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39769053)
- [SRR6255879](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6255879)
- [SRR6401741](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6401741)
- [SRR8820899](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8820899)
- [SRR8924817](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8924817)

### D7. Foraminiferal mitochondrial genomes

RefSeq mitochondrial genomes of *Neorotalia gaimardi* and *Calcarina hispida*, used to place the protists

- [NC_072674](https://www.ncbi.nlm.nih.gov/nuccore/NC_072674)
- [NC_072675](https://www.ncbi.nlm.nih.gov/nuccore/NC_072675)

## References

1. Lang et al. 2014, Proceedings of the National Academy of Sciences. “Massive programmed translational jumping in mitochondria.” Reported 81 mitochondrial bypassing elements in *Magnusiomyces capitatus*, retained in mRNAs but untranslated (shown for three), using unused codons for blockage, and inferred byp-like elements are mobile. [Link](https://doi.org/10.1073/pnas.1322190111)
2. Rigano et al. 2026, Frontiers in Cellular and Infection Microbiology. “Genomic epidemiology and phylogenomics of *Magnusiomyces clavatus*: a comparative analysis of novel italian and publicly available genomes.” Comparative analysis of 49 *Magnusiomyces clavatus* mitogenomes identified 43 translational bypass elements in *nad*, *cob*, *cox3*, and *rps3* genes, identical across all strains, versus 81 in *M. capitatus*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13461519/)
3. Szafranski 2023, Scientific Reports. “New *Dielis* species and structural dichotomy of the mitochondrial cox2 gene in Scoliidae wasps.” A new *Dielis* wasp’s mitogenome carried a 2.5-kb unspliced insert dividing *cox2* into *cox2a* and *cox2b*, likely translated as two complementary COXII polypeptides; *Megacampsomeris* appeared split too. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9895450/)
4. Manning & Atkins 2022, bioRxiv. “An RNA sequence that reprograms ribosomes to bypass a 50 nucleotide coding gap is encoded by a mobile element whose sequence conservation illuminates its bypass mechanisms.” Homologs of the T4 50-nucleotide bypass element were found in Myoviridae topoisomerase genes, with a conserved stop or rare 'hungry’ codon at bypass start. [Link](https://doi.org/10.1101/2022.08.31.505936)
5. Gallant & Lindsley 1998, Proceedings of the National Academy of Sciences. “Ribosomes can slide over and beyond “hungry” codons, resuming protein chain elongation many nucleotides downstream.” Under moderate aminoacyl-tRNA limitation, stalled peptidyl-tRNA-ribosome complexes slid past hungry AUA or AAG codons, resuming translation at downstream cognate codons with up to 10–20% efficiency. [Link](https://doi.org/10.1073/pnas.95.23.13771)
6. Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” This review of recoding described ribosomal frameshifting and transcriptional slippage, often enhanced by nascent peptide or mRNA signals such as stem loops and pseudoknots. [Link](https://doi.org/10.1093/nar/gkw530)
7. Chen et al. 2015, Cell. “Coupling of mRNA Structure Rearrangement to Ribosome Movement during Bypassing of Non-coding Regions.” Nearly half of ribosomes bypassed 50 nucleotides of phage T4 gene *60* mRNA, and the *Escherichia coli* ribosomes that did so first paused in an unusual rotated state. [Link](https://doi.org/10.1016/j.cell.2015.10.064)
8. Baclaocos et al. 2019, Journal of Molecular Biology. “Processive Recoding and Metazoan Evolution of Selenoprotein P: Up to 132 UGAs in Molluscs.” Oyster selenoprotein P mRNA, with 46 UGA codons, was fully translated; ribosome profiling indicated about 5% recoding efficiency at the first UGA and nearly 100% at distal ones. [Link](https://doi.org/10.1016/j.jmb.2019.08.007)
9. Smart et al. 2024, Nucleic Acids Research. “Implication of nucleotides near the 3′ end of 16S rRNA in guarding the translational reading frame.” Reconstituted ribosomes lacking A1503, a 16S ribosomal RNA base that intercalates between mRNA bases, remained highly active but showed more spontaneous −1 frameshifting. [Link](https://doi.org/10.1093/nar/gkae143)
10. Herbst et al. 1994, Proceedings of the National Academy of Sciences. “A mutation in ribosomal protein L9 affects ribosomal hopping during translation of gene 60 from bacteriophage T4.” A substitution in *Escherichia coli* ribosomal protein L9 increased bypassing on phage T4 gene *60* constructs with altered hairpins and on a synthetic sequence lacking a hairpin. [Link](https://doi.org/10.1073/pnas.91.26.12525)
11. Macher et al. 2023, mBio. “Single-Cell Genomics Reveals the Divergent Mitochondrial Genomes of Retaria (Foraminifera and Radiolaria).” Mitochondrial genomes of foraminifera and radiolarians contained truncated, divergent ribosomal RNA genes and lacked ribosomal protein and tRNA genes. [Link](https://doi.org/10.1128/mbio.00302-23)

## Related conjectures

- [222. Ribosomes may bypass hairpin inserts that interrupt conserved genes in a few marine SAR11 bacteria](../../01-genetic-codes/222-interrupted-genes-in-ocean-bacteria/conjecture.md)
- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)
- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)
- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/224

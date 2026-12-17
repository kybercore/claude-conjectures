---
id: 192
title: "A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Protists and algae", "Mobile elements", "Mobile genetic elements", "Retroelements", "Ciliates", "Genome biology", "LINE retrotransposons", "reverse transcriptase", "ciliates", "Spirotrich ciliates (Oxytricha, Tetmemena); litostome Chaenea a weaker case", "Microbes", "Genes and RNA", "Evolution", "Proteins", "Genomes", "DNA reads", "RNA reads"]
related: [141, 104, 187, 297]
version: 1
released_at: "2026-12-17T16:20:54Z"
source: "https://conjectures.claude.com/genome-gazing/192"
---

# 192. A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements

## Teaser

Two short DNA elements each encode half of the enzyme and show signs of having inserted separately into the germline genome.

## Significance if true

LINE retrotransposons spread by copying their RNA back into DNA, using a reverse transcriptase that is normally encoded by a single gene. If the conjecture is correct, one such enzyme in the ciliates *Oxytricha* and *Tetmemena* would be assembled from two proteins, encoded on two DNA pieces that insert separately. Both pieces end in the same short sequence, or tail, which the assembled enzyme could use to recognize and copy their RNAs. A retrotransposon would thus not need to be one continuous stretch of DNA.

## Summary

Retroelements are not always self-contained. Some LINEs are missing an entire gene [1][2], and some plant retroelements appear to have two-part genomes [3] or to work in groups [4]. Beyond retroelements, certain fungal RNA viruses split the polymerase gene itself between two genome segments [5][6]. Germline genome assemblies of *Oxytricha* and *Tetmemena* now reveal a similar split in a LINE reverse transcriptase (RT) gene, whose two halves lie on different short elements that bear signs of separate insertion. Consistent with this arrangement, five sequencing runs of *Oxytricha* germline DNA did not contain any read pair joining the halves, whereas 47,904 pairs spanned the equivalent junction in whole, undivided LINEs. Likewise, RNA-seq of mating *Oxytricha* detected transcripts of each half but none that joined the two. In both ciliates, the halves may instead come together as proteins, so that two separately inserting elements supply one working RT (Fig. 1a).

![A typical LINE makes its reverse transcriptase from one gene, whereas in Oxytricha and Tetmemena two separate elements with the same tail each encode one half of an enzyme proposed to assemble and copy both RNAs into DNA, above bar charts showing no DNA read pair joining the halves and far more target-site duplications with real than with shuffled flanks.](figures/figure.svg)

**Fig. 1.** The ciliates *Oxytricha* and *Tetmemena* may assemble a LINE reverse transcriptase (RT) from separately encoded halves. (a) A typical LINE retrotransposon encodes a whole RT that copies its RNA, whereas two separate ciliate elements each encode half. The assembled RT could recognize both RNAs (detected in *Oxytricha*) by their shared terminal sequence, or tail, and may copy both. Dashed lines mark proposed or undetected features. (b) In *Oxytricha* germline DNA, 47,904 read pairs span the equivalent junction in whole LINEs and 40,284 lie within one half (control), but none join the halves. (c) Target-site duplications, short flanking repeats left by insertion (arrow), were counted in one set (element families sharing a tail, including non-RT families) per ciliate. Duplications flank 271 element copies in *Oxytricha* and 29 in *Tetmemena*, compared with 1 each for shuffled flanks, a control that pairs flanks from different copies. This excess suggests that the elements insert separately, although one reanalysis could not confirm the excess.

## Outcome

_None._

## Evidence

### E1. Germline assemblies of *Oxytricha* and *Tetmemena* place the two halves of a reverse transcriptase gene on different short elements and suggest that such elements insert separately.

Searches of germline genomes, which ciliates keep apart from their somatic genomes, revealed sets of short elements (1.2–1.8 kb). Each set comprises about ten families of elements that end in the same tail sequence, with one family encoding the N-terminal half of a LINE reverse transcriptase (RT) and another encoding the C-terminal half. Such sets, sometimes more than one per genome, occurred in *Oxytricha*, *Tetmemena* and their relative *Halteria*, but were not found in the germlines of *Euplotes woodruffi* or *Strombidium*, or outside ciliates. A second *Tetmemena* set, however, yielded N-terminal halves but no matching C-terminal half. If the elements of a set insert separately, individual copies should be flanked by target-site duplications (Fig. 2a). Indeed, duplications flanked 271 copies in one *Oxytricha* set, compared with 1 when flanks were shuffled between copies (Fig. 1c). The excess recurred in a second *Oxytricha* set (82 copies compared with 2) and in *Tetmemena* (29 copies compared with 1; Fig. 2b). Another sign of insertion is an empty site, a sequence that matches the flanks of a copy but lacks the element. Empty sites, mostly in related repeats, were found for 130 of 314 *Oxytricha* copies in germline-limited DNA, compared with 1 of 408 controls with swapped flanks. The 130 copies included 5 N-terminal and 10 C-terminal halves, so both halves show this sign of insertion.

![Each reverse transcriptase half sits on its own element, and paired columns for three element sets show many target-site duplications with real flanks but almost none in the control, which an inset draws with one flank from another copy.](figures/ev-genomes-chart.svg)

**Fig. 2.** Short germline elements of the ciliates *Oxytricha* and *Tetmemena* may insert separately. (a) Within a set, a group of element families sharing a tail sequence, two families each encode half of a LINE reverse transcriptase. Matching shapes mark target-site duplications, sequences repeated on both sides of an insertion. (b) Bars count element copies (of any family) with a duplication in one search. Real flanks yielded 271 copies in *Oxytricha* set 1, 82 in set 2, and 29 in *Tetmemena*, compared with 1, 2, and 1, respectively, for shuffled flanks, a control that pairs flanks from different copies.

**Limitations.** The elements could have been inserted by whole LINEs in the same genomes rather than by the split reverse transcriptase. One reanalysis could not confirm the excess of target-site duplications that two searches found.

- **Data:** GenBank genome assemblies; Transcriptome contig sets
- **Inputs:** 148 ciliate assemblies, including the germline assemblies of *Oxytricha trifallax* (GCA_000711775.1), *Tetmemena* (GCA_027382625.1) and *Halteria* (GCA_047495895.1) and the somatic assembly of *Pseudokeronopsis flava* (GCA_013420745.1). Outside ciliates, 1,524 assemblies and 1,340 collections of RNA contigs.
- **Method:** A set was defined by its shared tail, and families were defined by single-linkage clustering (over 60 shared 11-mers). In the three plotted sets, TTA-repeat tails were located with a custom program, up to 170 bases after each set’s terminal motif. A target-site duplication was counted if the 11–22 bases after a tail recurred 1,200–1,800 bp upstream, excluding low-complexity sequence. A second search did not restrict element length. Loci with an undivided RT were counted with DIAMOND. The tests of DNA cleavage sites, non-RT proteins and similarity to whole LINEs were specified in advance.
- **Outputs:** Sets, families and undivided RT loci per genome. Copies with a target-site duplication per set, for real and shuffled flanks. The tail and duplication length of each copy.

### E2. Raw DNA reads from *Oxytricha* and *Tetmemena* support the split, as they almost always place elements of different families apart and do not show the two halves joined.

To test whether the two halves of the reverse transcriptase (RT) belong to one undivided or misassembled gene, short reads were searched for pairs that join one half to the other. Five runs from four *Oxytricha* germline libraries contained 40,284 pairs within a single half but none that joined the two. By contrast, 47,904 pairs spanned the equivalent junction in the undivided RT genes of whole LINEs (Fig. 1b). Long reads, which capture an element together with its surroundings, broadened the test to the other families in each set. In *Oxytricha*, 2,847 of 2,892 complete elements on these reads lay more than 2 kb from any element of another family. One count in *Tetmemena* gave a similar proportion (693 of 702 elements). Finally, the halves were not found joined into one gene either in a wider search of public reads and assemblies or in more limited data from six other ciliate genera that have both halves. Together, the results support a split in the genome itself rather than an error of assembly.

**Limitations.** Long-read counts overstate the number of independent insertions because several reads can cover one locus. Disrupted fragments of the two halves lay only about 20 codons apart at a locus in another ciliate genus.

- **Data:** SRA sequencing reads; GenBank genome assemblies
- **Inputs:** Short reads from *Oxytricha* germline DNA (the five runs SRR1013485, SRR1013495, SRR1013496, SRR1013497 and SRR1015452, as well as SRR1013484 and SRR1015451) and from whole-cell DNA of *Oxytricha* (SRR6055428, SRR12789869) and *Chaenea* (SRR30947018). Long reads from *Oxytricha* (PacBio, PRJNA194431) and *Tetmemena* (SRR19632827). Germline assemblies of *Oxytricha trifallax* (GCA_000711775.1) and *Tetmemena* (GCA_027382625.1). A *Urosoma* assembly (SRR32489320) and reads from four more genera (PRJNA1189698, 6 Gb inspected per genus).
- **Method:** A custom program assigned a short read to an element family if they shared at least eight 19-mers, and a pair was counted as joining the halves if its two reads matched different halves. The five-run test was specified in advance. A second custom program located elements on long reads from collinear chains of 13-mers. A complete element had to cover at least 1,000 reference bases and have 2 kb of read on each side. The *Tetmemena* count came from another program, with thresholds of 1,100 reference bases for a complete element and 150 for a neighbor.
- **Outputs:** Read pairs within a single half and joining the halves, per DNA library. Fraction of complete elements on long reads without another family within 2 kb, per species.

### E3. RNA-seq of mating *Oxytricha* detects transcripts from both halves of the reverse transcriptase gene but none that join them.

An RNA-seq time course was reanalyzed to follow the short elements through mating, when *Oxytricha* rearranges a copy of its transposon-rich germline genome [7] into a transposon-poor somatic genome [8]. Like LINE genes [9] and many germline-limited genes [9][10], the elements were transcribed at this stage. Their RNA was essentially undetected for the first 12 h but appeared at 18–24 h. It peaked at 48 h for most families and had fallen about 50-fold by 72 h. In a separate count at the 48 h peak, this RNA made up about 2,400 of every 10 million sequenced fragments. If one mRNA encoded both halves of the reverse transcriptase (RT), some of these fragments should extend from one half into the other. However, none did so, whereas a total of 751 fragments lay within a single half. Likewise, a search of nine runs did not find any fragment near the split point that joined the halves. Across all 27 runs, no read pair joined them, compared with about 90–124 pairs expected if the halves were joined (Fig. 3). By contrast, 160 pairs spanned the equivalent junction in whole LINEs. These results argue against a shared transcript for the two halves in the samples examined.

![Bars beside drawings of RNA and read pairs show 160 joining pairs in whole LINEs, about 90 to 124 expected if the split reverse transcriptase halves were joined and 0 observed, although 751 pairs lay within one half at 48 h.](figures/ev-rna-chart.svg)

**Fig. 3.** RNA-seq of mating *Oxytricha* detects transcripts of the N- and C-terminal halves of a split reverse transcriptase (RT) but none joining them. Bars count joining read pairs, which match both halves, across 27 runs. In whole LINEs (control, top), retrotransposons whose RT is undivided, 160 pairs span the equivalent junction. About 90–124 joining pairs would be expected if one mRNA encoded both halves of the split RT (middle, dashed outlines). However, none were observed (bottom, cross), arguing against a shared transcript in these samples. In a separate count at 48 h of mating, 751 pairs lay within one half.

**Limitations.** Timing cannot show which reverse transcriptase copies the elements, because whole LINEs are transcribed simultaneously. The rise in element RNA by 48 h spans two separate sample series, the first still showing little at 36 h.

- **Data:** SRA RNA-seq runs; BioProject PRJNA665991
- **Inputs:** 27 RNA-seq runs from an *Oxytricha* mating time course (PRJNA665991). Ten runs between SRR12730787 and SRR12730810 were used to measure RNA abundance and count joining fragments, and nine of the 27 were searched near the split point.
- **Method:** In the ten runs, a custom program assigned a read to an element family if they shared at least eight 19-mers, and counts at each time point were normalized to sequencing depth. Fragments (read pairs) that matched both halves were counted as joining them and were compared with those within a single half. Timing and joining pairs were analyzed separately across all 27 runs, and the search near the split point was specified in advance.
- **Outputs:** Read counts per time point. Numbers of fragments that lay within a single half or joined the two, at 48 h and near the split point.

### E4. Protein alignments from *Oxytricha* and its relatives show that the split falls between conserved motifs A and B of the reverse transcriptase.

To locate the split, proteins predicted from the short elements were aligned with the undivided reverse transcriptases (RTs) of whole LINEs. In spirotrich ciliates such as *Oxytricha* and *Tetmemena*, the N-terminal half extends through motif A and the C-terminal half starts at motif B. In the litostome ciliate *Chaenea*, by contrast, the split falls before motif A. Phylogenetic tests left open whether these two positions reflect independent origins or one ancestral split that later shifted. Within the spirotrichs, trees built from each half alone agreed on how four sets of elements are related (branch support 99–100, with a fifth set unplaced), even though the halves are encoded separately. This separate encoding differs from the arrangements reported for other ciliate LINEs, which can encode their endonuclease and RT in one gene [1][11] or in adjacent genes [12]. Indeed, a split within the RT itself does not appear to have been described in any LINE, including those cataloged in *Oxytricha* [9]. The spirotrich split does, however, have a counterpart in one fungal virus, whose RNA polymerase is also divided between motifs A and B [13].

**Limitations.** Alignments alone cannot distinguish working enzyme halves from decaying or domesticated fragments. Intact halves were rare in one set of *Oxytricha* elements, and two *Halteria* sets each lacked an intact copy of one half.

- **Data:** RT protein sequences; GenBank genome assemblies
- **Inputs:** 79 split and undivided RT sequences (292 aligned amino acid sites), including one from the *Entodinium longinucleatum* assembly GCA_023807305.1 and two from *Myriokaryon* RNA contigs (SRR26752672, SRR26752675).
- **Method:** MAFFT alignments (local pairwise mode) were trimmed with trimAl (gap threshold 0.7), and a tree was inferred in IQ-TREE 3 (LG+F+G4, 1,000 ultrafast bootstraps). Approximately unbiased tests under two substitution models (LG+F+G4 and LG+C20+F+G4) compared this tree with one that forced spirotrich and litostome split RTs into a single clade. A third test, the only one specified in advance, used a separately compiled alignment of 78 sequences. Trees of each half were inferred separately. Values of dN/dS were estimated from up to ten genomic copies per family by a Nei–Gojobori-style method, with the ciliate genetic code and Jukes–Cantor correction.
- **Outputs:** Position of the split in each lineage, motif C residues in each sequence, trees with branch support, *P* values for a single origin, and dN/dS per family.

## Validation

_None._

## Follow-ups

*If Oxytricha and Tetmemena assemble a LINE reverse transcriptase from two separately encoded halves…*

### Q1. Does the split reverse transcriptase assemble during translation, and so favor RNAs encoding working halves?

Cooperation between genetic elements is fragile when defective copies can use a shared enzyme without contributing. Human LINE-1 proteins mostly copy the RNA that encoded them [14], but a split enzyme comes from two RNAs. In budding yeast, finished proteins can bind partners still being translated [15], so a working half might recruit its partner on the ribosome, giving its own RNA priority. An answer could show whether selfish replication alone can keep both halves intact.

### Q2. Does the enzyme’s N-terminal half select which RNAs are copied, leaving the C-terminal half interchangeable?

A two-part enzyme could change what it copies by exchanging just one part. In two zebrafish LINEs, a region N-terminal to the reverse transcriptase domain recognizes the element’s own RNA tail [16], and similarly placed motifs support RNA binding [17] in animal R2 elements. The ciliate halves seem to evolve together, but a *Tetmemena* N-terminal half with no detected partner might borrow one to copy its own RNA. Such borrowing could reveal retrotransposons that depend on other elements for only half of their reverse transcriptase.

## Data sources

### D1. Ciliate germline assemblies

Germline genome builds of *Oxytricha trifallax*, *Tetmemena*, and *Halteria*, and somatic or whole-cell builds of *Pseudokeronopsis flava* and *Entodinium longinucleatum*

- [GCA_000711775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000711775.1/)
- [GCA_027382625.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027382625.1/)
- [GCA_047495895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047495895.1/)
- [GCA_013420745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013420745.1/)
- [GCA_023807305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023807305.1/)

### D2. Long DNA reads

Long genomic reads of *Tetmemena* and PacBio reads of *Oxytricha trifallax*

- [SRR19632827](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19632827)
- [PRJNA194431](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA194431)

### D3. Short DNA reads

Germline and whole-cell DNA reads of *Oxytricha trifallax*, and whole-cell DNA of *Chaenea*

- [SRR1013484](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1013484)
- [SRR1015451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1015451)
- [SRR6055428](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6055428)
- [SRR12789869](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12789869)
- [SRR30947018](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30947018)

### D4. Mating RNA reads

*Oxytricha trifallax* RNA time course through mating

- [PRJNA665991](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA665991)

## References

1. Guérin et al. 2017, BMC Genomics. “Flow cytometry sorting of nuclei enables the first global characterization of *Paramecium* germline DNA and transposable elements.” Seven *Paramecium tetraurelia* germline solo ORF1 elements lacked ORF2 and were likely mobilized in trans; other non-LTR retrotransposons carried ORF2 with APE and RT domains. [Link](https://doi.org/10.1186/s12864-017-3713-7)
2. Bao & Jurka 2010, Gene. “Origin and evolution of LINE-1 derived “half-L1” retrotransposons (HAL1).” Traced the origin and evolution of "half-L1" (HAL1) retrotransposons derived from LINE-1. [Link](https://doi.org/10.1016/j.gene.2010.06.005)
3. Geering et al. 2014, Nature Communications. “Endogenous florendoviruses are major components of plant genomes and hallmarks of virus evolution.” Endogenous florendoviruses in grapevine, rice and sorghum comprised complementary A and B components, suggesting a putative bipartite genome, unique among viral retroelements, evolving three times independently. [Link](https://doi.org/10.1038/ncomms6269)
4. Wicker et al. 2021, Advanced Genetics. “Transposable Element Populations Shed Light on the Evolutionary History of Wheat and the Complex Co‐Evolution of Autonomous and Non‐Autonomous Retrotransposons.” Population analysis of wheat retrotransposons proposed that autonomous *RLG_Wilma*, encoding GAG, RT and integrase, likely mobilizes GAG-encoding *RLG_Sabrina* and *RLG_WHAM* as a cooperative complex. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9744471/)
5. Sutela et al. 2020, Virus Evolution. “The virome from a collection of endomycorrhizal fungi reveals new viral taxa with unprecedented genome organization.” In ericoid mycorrhizal fungi, a bipartite narnavirus-related virus split its RdRP palm domain into two distinct proteins, each encoded by a separate genome segment. [Link](https://doi.org/10.1093/ve/veaa076)
6. Chiba et al. 2021, Virus Evolution. “Discovery of divided RdRp sequences and a hitherto unknown genomic complexity in fungal viruses.” Narnaviruses from *Aspergillus fumigatus* and *Pyricularia oryzae* carried RdRp split across two segments, one ORF bearing motifs F, A, and B, and another bearing C/D-like GDD motifs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7816673/)
7. Feng et al. 2022, eLife. “Comparative genomics reveals insight into the evolutionary origin of massively scrambled genomes.” *Oxytricha* germlines carried about 10,000 complete plus about 24,000 partial Tc1/*mariner* TBE transposons (15.2% of genome) versus 48 complete in *Tetmemena*, which carried only TBE3; LINEs were listed only as a minor repeat class (1.1% in *Oxytricha*). [Link](https://doi.org/10.7554/elife.82979)
8. Swart et al. 2013, PLoS Biology. “The *Oxytricha trifallax* Macronuclear Genome: A Complex Eukaryotic Genome with 16,000 Tiny Chromosomes.” Apart from telomerase, only one protein with a reverse transcriptase domain was found in the *Oxytricha* macronuclear genome, suggesting it is nearly devoid of transposons. [Link](https://doi.org/10.1371/journal.pbio.1001473)
9. Chen et al. 2014, Cell. “The Architecture of a Scrambled Genome Reveals Massive Levels of Genomic Rearrangement during Development.” The germline genome held over 3,500 scrambled genes and over 800 predicted germline-limited genes expressed, some posttranslationally modified, during genome rearrangement. [Link](https://doi.org/10.1016/j.cell.2014.07.034)
10. Miller et al. 2021, G3: Genes, Genomes, Genetics. “Transcribed germline-limited coding sequences in *Oxytricha trifallax*.” Thousands of germline-limited ORFs in *Oxytricha trifallax* were transcribed during genome rearrangement and then eliminated from the somatic macronucleus; repeat-associated sequences were excluded. [Link](https://doi.org/10.1093/g3journal/jkab092)
11. Seah et al. 2023, Proceedings of the National Academy of Sciences. “MITE infestation accommodated by genome editing in the germline genome of the ciliate *Blepharisma*.” In the *Blepharisma stoltei* somatic assembly, 29 genes encoded full or partial reverse transcriptase domains, and the four longest also encoded an upstream endonuclease domain. [Link](https://doi.org/10.1073/pnas.2213985120)
12. Singh et al. 2023, Proceedings of the National Academy of Sciences. “Origins of genome-editing excisases as illuminated by the somatic genome of the ciliate *Blepharisma*.” The *Blepharisma stoltei* macronuclear genome carried over 30 APE-type non-LTR retrotransposon copies with APE endonuclease and reverse transcriptase domains on adjacent genes, negligibly expressed. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9942806/)
13. Battersby et al. 2024, Journal of Fungi. “The Expanding Mycovirome of Aspergilli.” This review of *Aspergillus* viruses described divided RNA polymerases, one of them split between domains A and B. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11355518/)
14. Wei et al. 2001, Molecular and Cellular Biology. “Human L1 Retrotransposition: cis Preference versus trans Complementation.” In cultured human cells, LINE-1 proteins predominantly mobilized the RNA that encoded them (*cis* preference) and mobilized mutant LINE-1 RNAs at under 1% of the wild-type frequency. [Link](https://doi.org/10.1128/mcb.21.4.1429-1439.2001)
15. Shiber et al. 2018, Nature. “Cotranslational assembly of protein complexes in eukaryotes revealed by ribosome profiling.” Nine of 12 protein complexes examined in *Saccharomyces cerevisiae* assembled during translation, often in one direction, with a fully synthesized subunit engaging its nascent partner. [Link](https://doi.org/10.1038/s41586-018-0462-y)
16. Hayashi et al. 2014, Nucleic Acids Research. “Mechanism by which a LINE protein recognizes its 3′ tail RNA.” Proteins of two zebrafish LINEs strictly recognized their own 3′ tails, binding an RNA stem-loop through the region between the endonuclease and reverse transcriptase domains. [Link](https://doi.org/10.1093/nar/gku753)
17. Jamburuthugoda and Eickbush 2014, Nucleic Acids Research. “Identification of RNA binding motifs in the R2 retrotransposon-encoded reverse transcriptase.” In the animal retrotransposon R2, mutating two motifs N-terminal to the reverse transcriptase domain greatly reduced RNA binding but preserved reverse transcription from an annealed primer. [Link](https://doi.org/10.1093/nar/gku514)

## Related conjectures

- [141. Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription](../../06-mobile-dna/141-chromosome-end-snatching/conjecture.md)
- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)
- [187. A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites](../../03-splicing/187-intron-may-join-distant-exons/conjecture.md)
- [297. Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes](../../03-splicing/297-trans-splicing-between-chromosomes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/192

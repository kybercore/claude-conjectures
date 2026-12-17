---
id: 73
title: "Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Mobile elements", "Mobile genetic elements", "DNA elimination", "Transposons", "Genome biology", "Transposon biology", "programmed DNA excision", "terminal inverted repeats", "reading-frame restoration", "Several tarsonemid mites", "Animals", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Protein databases"]
related: [164, 60, 123, 19]
version: 3
released_at: "2026-12-17T16:19:34Z"
source: "https://conjectures.claude.com/genome-gazing/73"
---

# 73. Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA

## Teaser

In DNA from pooled mites, hundreds of loci occur both with and without a short element, and many of these elements interrupt protein-coding sequence.

## Significance if true

A transposon that inserts into a coding exon usually breaks the gene. Some ciliates nevertheless tolerate many such insertions by excising them precisely from the DNA of their somatic nucleus. Animals are not known to repair many genes in this way. If the conjecture is correct, several tarsonemid mites would be an exception, repairing broken genes anew in each generation. A gene that is broken in an animal’s germline could thus still work in its body.

## Summary

Ciliates can excise tens of thousands of sequences, many from within genes [1][2][3], but programmed deletion of sequences within chromosomes has been described in few animal groups, none of them mites [4]. DNA reads from pooled mites now reveal that hundreds of loci in three tarsonemid lineages occur both with and without a short inverted-repeat element (Fig. 1a). An ordinary polymorphic insertion stays linked to one allele of a nearby variant, but in a fourth lineage each allele usually occurs both with and without the element (Fig. 1b). This pattern, which recurrent excision predicts, appears in 63 of 72 linkage tests of elements, compared with 4 of 327 tests of ordinary insertions. Moreover, about 40% of the elements assessed in two lineages interrupt protein domains, yet mRNA reads from one lineage almost never contain an element. Several tarsonemids may thus inherit these transposon-like elements within coding exons and precisely excise the elements from somatic DNA, restoring the reading frames (Fig. 1a).

![A transposon stays in a typical animal's exon and truncates the protein, whereas tarsonemid mites may excise an element from somatic DNA to make a full-length protein, above bars showing both DNA forms on both alleles in 63 of 72 element tests against 4 of 327 controls, and elements in 48% of DNA copies but 0.07% of mRNA copies.](figures/figure.svg)

**Fig. 1.** Several tarsonemid mites may restore reading frames by precisely excising transposon-like elements from somatic DNA. (a) Typical animals retain exonic transposons, whereas pooled mite DNA shows hundreds of loci both with and without an element. Dashes mark proposed tissues, excision, and repair, and triangles mark inverted repeats. (b) In one lineage, each allele of a nearby variant occurs with and without the element (scored as unlinked) in 63 of 72 linkage tests. Ordinary insertions, a control expected to stay linked to one allele, show this pattern in 4 of 327 tests. This contrast suggests recurrent excision, although rapid germline loss remains possible. (c) In another lineage, at hundreds of loci selected for having both forms, elements remain in 48% of DNA copies but in only 4 of 6,144 mRNA matches (reads matched to a locus flank) from separate populations. The 693 neighboring introns, a control for contamination by spliced RNA, remain in 100% of DNA copies.

## Outcome

_None._

## Evidence

### E1. DNA reads from three tarsonemid lineages show hundreds of loci both with and without a short element, and linkage tests in a fourth lineage suggest recurrent excision.

In mite DNA that contaminates public sequencing libraries, many loci occurred in two forms, with a short inverted-repeat element (unexcised) and without it (excised). Different searches, whose totals are not comparable, found about 350 such loci in one lineage (mite 1), 562 in a second (mite 2), and 282 in a third lineage (Fig. 2a). The excised form is unlikely to derive from spliced RNA, because mite 2 reads retained all 693 neighboring introns (Fig. 1c). It could instead reflect inherited loss, which would deplete the element DNA. However, the DNA of rarer, long elements persisted in one library of mite 1 (1.2 copies per genome copy, compared with 0.11 expected after such loss), although most reads from their loci lacked the element. Moreover, the unexcised share of DNA reads varied from 5% to 36% among four mite 1 libraries with the same genotype (each library was counted at the 169–198 element ends that had been found in another library, out of 208 whose opposite end was also identified). An inherited loss or insertion would also stay linked to one allele of a nearby variant. Yet in a fourth, genetically variable lineage, both forms lay on both alleles (Fig. 2b) in 63 of 72 linkage tests of elements, compared with 4 of 327 tests of ordinary insertions. Most excised sites in this lineage thus cannot reflect insertion polymorphism or a few inherited losses, but they fit recurrent excision. Such excision appears precise, because only 9 of 2,897 read pairs that joined both flanks without an element deviated from the expected length (6 of 2,353 distinct molecules, in 5 of which the difference began at or within 3 nt of the junction), whereas the nematode transposon Tc1 typically leaves footprints [5].

![Bars count about 350, 562 and 282 loci with and without an element in three mite lineages, and under drawings of a stably inherited insertion and of repeated excision, columns show both forms on both alleles in 1.2% of tests of ordinary insertions against 88% of tests of elements in a fourth lineage.](figures/ev-dna-chart.svg)

**Fig. 2.** Hundreds of tarsonemid mite loci occur in two forms, with and without a short element bearing inverted repeats (arrowheads). (a) Different searches, whose totals are not comparable, found about 350, 562, and 282 such loci in three lineages. (b) In a fourth lineage, linkage tests ask whether both forms lie on both alleles of a nearby variant. They do in 63 of 72 tests of elements (88%), compared with 4 of 327 tests (1.2%) of ordinary insertions, a control expected to stay linked to one allele. This contrast suggests recurrent excision (dashed arrows), although rapid germline loss remains possible.

**Limitations.** Rapid, recent germline loss of the elements could produce the same linkage pattern. Simulations, though inconclusive, reproduced the fourth lineage’s counts less often under excision (7–10% of runs) than under one history of inherited loss (12–15%).

- **Data:** SRA sequencing reads; ENA sequencing reads; Logan assembled contigs; GenBank C. elegans assembly
- **Inputs:** Mite 1 came from four fungal-culture libraries (SRR16940210, SRR16940184, SRR16940183, SRR16940196), and mite 2 came from a library of the nematode *Meloidogyne chitwoodi* (ERR1212566; mite depth about 30×). The third lineage came from other fungal cultures (SRR27065982, SRR27066119, SRR27066162, SRR27066130; PRJNA1046380) and from soil (SRR37067689, PRJNA1417514). The fourth came from fermented tobacco (SRR31223593, SRR31223576, SRR31223588, SRR31223594) and from a library described as both tobacco and citrus peel (SRR38119040; PRJNA1453761). Further tarsonemids came from rice (SRR17332505, SRP157861, SRP278329, SRP755164, SRP636911, DRP018626, ERP144157), a plane tree (ERR15282590, ERR15282591; Darwin Tree of Life), whole bees (PRJDB14080), and the egg-derived assembly of *Acarapis woodi* (GCA_023170135.1). The Tc1 control used three *Caenorhabditis elegans* lines (SRR12770908, SRR12770923, SRR12770934) and the reference assembly GCA_000002985.3.
- **Method:** A custom program found mite 2 loci as contig pairs that shared both terminal 30-mers and differed by at least 40 nt, and it kept loci that were about 20–80% unexcised. Mite 2 elements (median 127 nt) were defined by a 4–18-nt direct repeat and, at one or both ends, the first five bases of the terminal inverted repeat (consensus RGAAAWAARTTWTG). Mite 1 loci were found from reads containing this inverted repeat, and elements of 0.6–5 kb were classed as long. In the third lineage, candidates were sought in contigs assembled with a custom program from the public reads of the four fungal-culture libraries (SRR27065982, SRR27066119, SRR27066162, SRR27066130). Candidates that never showed the excised form (770 of 1,057) were set aside, and the 761 of them at single-copy depth were interpreted as chance pairs of repeats. Of the candidates that did show the excised form, 285 showed it in at least four molecules, and the 282 of these that met all criteria were counted. A read was counted as excised if it lacked exactly the element and one direct repeat. Junction length in the fourth lineage was read at 70 elements in the five libraries, in read pairs with an exact 16-nt match to one flank 8 nt from the junction, compared with both forms from the match across the direct repeat and 20 nt beyond it (2,827 matched the excised form with 2 mismatches or fewer; 70 matched neither form there but reached the other flank without element sequence); molecules were told apart by the starts of both mates. Of the six molecules with another length, one had lost 3 nt of a short repeat that spans the junction and one had lost 1 nt 12 nt away. The other four, at two loci, matched one flank exactly and continued, from the third nucleotide of the direct repeat or the third nucleotide beyond it, in a divergent version of the other flank (30 nt shorter or 7 nt longer). One version occurred in three of the five libraries and the other in one, and neither was ever found next to an element, so they may be inherited alleles without the element or products of imprecise repair. A further 35 read pairs (28 molecules) matched neither form beyond the junction and were not resolved. Each linkage test took one locus in one of five libraries (72 tests of 42 elements; 327 tests of 239 ordinary insertions). All 359 listed ordinary insertions were read in one library and 180 of them in each of the four others. Each test used the nearest variant with at least four fragments per form and three per allele, duplicates merged, with controls for recombination, chimeras, and polymerase slippage. The simulations were exploratory.
- **Outputs:** Excised and unexcised reads were counted for each locus and library, and fragments were counted for each combination of form and allele.

### E2. Protein domain searches in two of these lineages show that the elements often interrupt coding sequence but largely spare genes for core cellular machinery.

To identify elements in coding sequence, the loci were mapped onto Pfam protein domains. In both lineages (mite 1 and mite 2), about 40% of the assessed loci lay inside a domain, compared with only 5–7% of random genomic positions (Fig. 3a). Ordinary indels in ten other mite lineages showed the opposite bias, with 3% inside domains, compared with 17% of random positions. Nearly all the mite 2 elements inside domains (200 of 205) introduced a stop codon or frameshift, as almost any comparable insertion would. Only 4 of the 205 could be spliced out as GT-AG introns, but precise excision from DNA would restore the broken reading frames. The interrupted genes include those for ion channels, G protein-coupled receptors, myosin, and the broadly required metabolic enzyme hexokinase. However, few interrupted genes serve core processes such as replication, transcription, and translation (8 of 225 classified mite 2 loci, compared with 100 of 339 random exons; Fig. 3b). Likewise, few *Drosophila* orthologs of the interrupted genes were needed for cell fitness in a CRISPR screen [6] (2 of 95 orthologs, compared with 43 of 199 for random regions). Mite 1 loci were depleted in the same two groups of genes, indicating that core and fitness genes seldom tolerate an element.

![Paired columns, under drawings of an element splitting a protein domain and of three core processes, show about 40% of element loci in two mite lineages inside domains against 5–7% of random positions, but only 4% of mite 2 loci in core genes against 29% of random exons.](figures/ev-domains-chart.svg)

**Fig. 3.** Short transposon-like elements in two tarsonemid lineages (mites 1 and 2) often interrupt coding sequence but largely spare core genes, which serve processes such as replication, transcription, and translation. (a) Pfam protein domains contain 41.4% of element loci in mite 1 and 40.0% in mite 2, compared with 6.7% and 4.8% of random genomic positions, respectively. Arrowheads mark the element’s inverted repeats. (b) In mite 2, core genes contain 3.6% of functionally classified element loci, compared with 29.5% of random exons (random regions of at least 27% GC matching Pfam domains outside transposon and viral families).

**Limitations.** Sparing of core genes does not establish excision, because inherited disruptive insertions or selfish transposition could also explain it. The elements’ enrichment in protein domains fell below twofold against better-matched controls within mite 2 exons.

- **Data:** Pfam-A; BioGRID ORCS; Ensembl Metazoa / FlyBase
- **Inputs:** The inputs were 512 mite 2 loci, 350 mite 1 loci, 1,210 indel loci from ten other mite lineages and Pfam-A 39.0. Fitness scores came from a screen of *Drosophila* S2R+ cells [6] in BioGRID ORCS 2.0.18, and *Drosophila melanogaster* proteins and annotations came from Ensembl Metazoa (BDGP6.54) and FlyBase (fb_2026_03).
- **Method:** A locus was counted as inside a domain if its junction lay at least three residues within a Pfam match of at least 22 bits. Random positions were midpoints of random contig regions. Random exons came from a second draw of regions from the same set of contigs, limited to at least 27% GC (30% in mite 1), and were those with a Pfam match outside transposon and viral families. The comparison within exons used positions found in two mite 2 RNA-seq libraries (SRR1171630, SRR1174792). A language model classified Pfam families as core or other, blind to their source, with metabolic enzymes counted as other. Orthologs were best hits (at least 60 bits and 1.15 times the second hit), and fitness genes had screen Z scores below −3.99. In this comparison each fly gene was counted once, and the random regions were those of both draws with such a hit, with or without a Pfam match. Proportions were compared with Fisher exact tests.
- **Outputs:** For each lineage, element loci and random controls were counted in Pfam domains, core genes, and orthologs of fitness genes.

### E3. RNA-seq reads from one of these lineages show that mRNAs from the interrupted loci nearly always lack the element.

Reads from this lineage (mite 2) in two public RNA-seq libraries were matched to the excised and unexcised DNA forms of each locus, because only mRNAs that lack a frame-breaking element can encode the full-length protein. The element was retained in just 0.07% of mRNA copies, compared with 48% of DNA copies (junction reads, mean of both ends) from a different mite 2 population (Fig. 4). The mRNA reads without the element came from many loci, 181 in one library and 103 in the other. In nearly all sampled transcripts, the sequences that flank an element are thus joined at the same point as in the excised form of the DNA.

![Two stacked bars under drawings of a locus with and without its element show the element in 48% of mite 2 DNA copies, from a different population, but in only 0.07% of mRNA copies from two RNA-seq libraries.](figures/ev-mrna-chart.svg)

**Fig. 4.** In one tarsonemid lineage (mite 2), mRNAs from loci interrupted by a transposon-like element nearly always lack that element. Diagrams show the unexcised and excised forms of a locus, with the junction-spanning reads that distinguish them. Arrowheads mark inverted repeats. In control DNA from a different mite 2 population, 48% of copies retain the element (upper bar), compared with 0.07% of mRNA copies in two RNA-seq libraries (lower bar, 4 of 6,144 read matches at element flanks). The other 6,140 matches lack the element and come from 181 loci in one library and 103 in the other.

**Limitations.** Element-free mRNA could reflect RNA splicing, as with transposon-derived introns [7][8], rather than DNA excision. Elements were retained in mRNA as rarely as ordinary introns, so unexcised copies could be either silent or transcribed and spliced.

- **Data:** SRA RNA-seq libraries; ENA DNA library
- **Inputs:** Mite 2 transcripts came from two public RNA-seq libraries (SRR1171630, SRR1174792), and element loci came from DNA library ERR1212566.
- **Method:** mRNA reads were matched at each flank of a mite 2 element locus, in scans that covered 45% and 30% of the reads of the two libraries, and each match was assigned to the excised form, the unexcised form or neither. A read that spans both flanks of an excised junction was counted at each (3,086 and 3,054 matches, against 2 and 2 to the unexcised form). For comparison, retention was counted at 693 ordinary introns.
- **Outputs:** For each library, excised and unexcised matches were counted, as were the loci with each form.

### E4. Genome comparisons among related mites show that the elements co-occur with two transposases of the Tc1 family.

Relatives of mites 1 and 2 were searched for the elements and for transposase genes, because the ciliates *Paramecium* [1] and *Oxytricha* [9] use transposases to rearrange their DNA. The genome assembly of the honeybee tracheal mite *Acarapis woodi* included 41 contigs of long elements. By contrast, the more distantly related broad mite (*Polyphagotarsonemus latus*, also a tarsonemid) and *Pyemotes* showed little sign of elements. Loose read ends, a possible sign of elements, numbered 370 at mite 1 loci but only 5 across 205 orthologous exons of the broad mite, and *Pyemotes* reads gave just one candidate element end. Two Tc1-family transposase genes followed the same pattern: both were present in the mites with elements, but orthologs above 40% identity were not found in the assemblies of *Pyemotes* or the broad mite, which has other Tc1 relatives. Each gene encodes an intact DD41E catalytic triad, is under purifying selection (dN/dS 0.01–0.20) and is transcribed in at least one species. The element ends also suggest a link to Tc1, because the start of their inverted repeat matched a 9-nt subterminal motif at 12 of 29 ends of ordinary Tc1-family transposons in mite 1. Together, these features identify the two transposases as candidate enzymes for the proposed excision.

**Limitations.** Co-occurrence alone does not show that the transposases cut the elements. The transposases might act unregulated in all cells, only mimicking programmed excision, with germline repair restoring the elements.

- **Data:** GenBank genome assemblies; SRA sequencing reads
- **Inputs:** The assemblies were those of *Acarapis woodi* (GCA_023170135.1), the broad mite (GCA_040055235.1, GCA_056881665.1), and *Pyemotes zhonghuajia* (GCA_025170145.1). Reads came from the broad mite (SRR19264175, short reads deposited as *Cucumis sativus*, 30× depth), *Pyemotes* (65× depth), and the four mite 1 libraries. *Pyemotes* contigs (SRR12261230) and long reads (SRR12261228) were searched separately.
- **Method:** Relatedness was assessed from 20 single-copy proteins, by their identity to mite 2 and with an IQ-TREE phylogeny (LG+G4, ultrafast bootstrap). Elements were sought as joined inverted repeats in the *Acarapis* assembly, as element ends in broad mite and *Pyemotes* reads, and as *Pyemotes* contig pairs that differ by one insertion. Transposase genes were identified with tblastn, and dN/dS was estimated for 14 pairs of sequences.
- **Outputs:** For each species, protein identity to mite 2 and the detection of elements and transposases were recorded, as was dN/dS for each transposase pair.

## Validation

_None._

## Follow-ups

*If several tarsonemid mites repair broken genes by excising transposon-like elements from somatic DNA…*

### Q1. Do mite cells repair their genes only when they stop dividing and differentiate?

Animal cells usually specialize by changing which genes are expressed, but mite cells might also change which are intact. Some cyanobacteria do this, excising gene-interrupting elements as cells differentiate [10], whereas the nematode *Ascaris* eliminates DNA in early embryos [11]. The mites may excise elements late: in one sample, long elements were mostly absent from their sites, yet their DNA persisted, as if undiluted by cell division. The timing of excision could show whether repairing broken ion channel and myosin genes is part of nerve and muscle differentiation.

### Q2. Do small RNAs that silence transposons also keep mite genes broken in the germline?

Silencing transposons stops them from spreading but may also trap them inside the genes they have broken. Although small RNAs mark DNA for removal [12] in some ciliates, RNA interference in the nematode *Caenorhabditis elegans* keeps germline Tc1 transposons in place [13], whereas somatic copies jump. The mites’ candidate excision enzymes are Tc1-family transposases, so a lapse in similar germline silencing might let offspring inherit many repaired genes. An answer could show whether somatic gene repair can evolve from ordinary transposon control.

## Data sources

### D1. Mite 1 DNA libraries

Fungal-culture genome runs carrying an unnamed mite near *Acarapis*

- [SRR16940210](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940210)
- [SRR16940184](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940184)
- [SRR16940183](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940183)
- [SRR16940196](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16940196)

### D2. Mite 2 DNA library

Nematode genome run, filed as *Meloidogyne chitwoodi*, carrying mite 2 at about 30× depth

- [ERR1212566](https://www.ebi.ac.uk/ena/browser/view/ERR1212566)

### D3. Polymorphic relative DNA libraries

Fermented-tobacco runs carrying a polymorphic relative

- [SRR31223593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223593)
- [SRR31223576](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223576)
- [SRR31223588](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223588)
- [SRR31223594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31223594)
- [SRR38119040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38119040)

### D4. Plane-tree mite DNA libraries

PacBio HiFi runs of a plane tree (Darwin Tree of Life) carrying a further tarsonemid mite

- [ERR15282590](https://www.ebi.ac.uk/ena/browser/view/ERR15282590)
- [ERR15282591](https://www.ebi.ac.uk/ena/browser/view/ERR15282591)

### D5. Third mite DNA libraries

Fungal-culture genome runs and soil metagenome runs carrying a third unnamed mite

- [SRR27065982](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27065982)
- [SRR27066119](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27066119)
- [SRR27066162](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27066162)
- [SRR27066130](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27066130)
- [SRR37067689](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37067689)
- [PRJNA1417514](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1417514)

### D6. Mite 2 RNA libraries

RNA-seq runs containing mite 2 mRNA at element loci

- [SRR1171630](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1171630)
- [SRR1174792](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1174792)

### D7. *C. elegans* Tc1 control

Genome runs of N2-derived *Caenorhabditis elegans* mutation-accumulation lines, and reference assembly

- [SRR12770908](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12770908)
- [SRR12770923](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12770923)
- [SRR12770934](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12770934)
- [GCA_000002985.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000002985.3/)

### D8. Related mite genomes

Assemblies and reads of *Acarapis woodi*, the broad mite, and *Pyemotes zhonghuajia*

- [GCA_023170135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023170135.1/)
- [PRJDB14080](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB14080)
- [GCA_040055235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040055235.1/)
- [GCA_056881665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056881665.1/)
- [GCA_025170145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025170145.1/)
- [SRR19264175](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19264175)
- [SRR12261228](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12261228)

### D9. Fly essential genes

Genome-wide CRISPR screen of cell-essential genes in *Drosophila* S2R+ cells, with the fly proteome

## References

1. Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in *Paramecium* germline genomes.” Across nine *Paramecium* germline genomes, tens of thousands of IESs, mostly in protein-coding exons and largely transposon-derived, were precisely excised by domesticated PiggyBac transposase during macronuclear development. [Link](https://doi.org/10.1371/journal.pbio.3001309)
2. Seah et al. 2023, Proceedings of the National Academy of Sciences. “MITE infestation accommodated by genome editing in the germline genome of the ciliate *Blepharisma*.” In *Blepharisma stoltei*, short intragenic IESs showed about 10-bp length periodicity, while abundant MITE-derived IESs (BogoMITEs, about 389 bp) fell in the nonperiodic range. [Link](https://doi.org/10.1073/pnas.2213985120)
3. Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Of about 45,000 *Paramecium tetraurelia* IESs, most lay in exons; excision was imperfect, and IES density and 3n stopless IESs were depleted in highly expressed genes. [Link](https://doi.org/10.1371/journal.pgen.1002984)
4. Hanlon et al. 2025, Nature Genetics. “How and when organisms edit their own genomes.” This review of programmed genome editing listed deletion systems in few animal groups, none of them mites, and noted that the ends are nearly always joined by a non-homologous repair pathway. [Link](https://doi.org/10.1038/s41588-025-02230-1)
5. Chang et al. 2026, G3: Genes, Genomes, Genetics. “Tissue-specific DNA repair strategies underlie apparent high transposon activity in the *Caenorhabditis elegans* soma.” Citing earlier work, it noted somatic Tc1 excision in *C. elegans* mostly leaves +4 footprints, and showed NHEJ end joining generating over 99.9% of somatic empty sites. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13148408/)
6. Viswanatha et al. 2018, eLife. “Pooled genome-wide CRISPR screening for basal and context-specific fitness gene essentiality in *Drosophila* cells.” A pooled genome-wide CRISPR knockout screen in *Drosophila* S2R+ cells identified 1235 cell fitness genes at 5% false-discovery rate. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6063728/)
7. Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” Short nonautonomous DNA transposons generated hundreds to thousands of introns in *Micromonas pusilla* and *Aureococcus anophagefferens*, carrying one splice site and co-opting the other from target duplication. [Link](https://doi.org/10.1038/nature20110)
8. Gozashti et al. 2022, Proceedings of the National Academy of Sciences. “Transposable elements drive intron gain in diverse eukaryotes.” Intron-generating transposable elements (Introners) created spliceable introns by exon insertion in 5.2% of eukaryotic genomes, evolving convergently from diverse mostly DNA transposons, especially in aquatic lineages. [Link](https://doi.org/10.1073/pnas.2209766119)
9. Nowacki et al. 2009, Science. “A Functional Role for Transposases in a Large Eukaryotic Genome.” Germline-limited transposase genes in *Oxytricha trifallax* were expressed during development, and their RNAi silencing caused abnormal genome-wide DNA rearrangement in offspring. [Link](https://doi.org/10.1126/science.1170023)
10. Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Many heterocyst-forming cyanobacteria carried gene-interrupting elements that were excised as these nitrogen-fixing cells differentiated, and most newly identified interrupted genes encoded proteins with heterocyst-specific activity. [Link](https://doi.org/10.1371/journal.pone.0156034)
11. Wang et al. 2012, Developmental Cell. “Silencing of Germline-Expressed Genes by DNA Elimination in Somatic Cells.” In the nematode *Ascaris suum*, specific DNA sequences were eliminated during early embryonic cleavages, leaving somatic cells with a distinct genome. [Link](https://doi.org/10.1016/j.devcel.2012.09.020)
12. Stefanov and Nowacki 2025, Biochemical Society Transactions. “Functions and mechanisms of eukaryotic RNA-guided programmed DNA elimination.” This review described how complementary small RNAs in some ciliates marked specific DNA sequences for elimination by a transposase-based cleavage complex. [Link](https://doi.org/10.1042/bst20253006)
13. Sijen and Plasterk 2003, Nature. “Transposon silencing in the Caenorhabditis elegans germ line by natural RNAi.” In *Caenorhabditis elegans*, Tc1 transposons jumped in somatic cells but were silenced in the germline, where RNA interference repressed the transposase gene. [Link](https://doi.org/10.1038/nature02107)

## Related conjectures

- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells](../../05-genome-rearrangement/060-rotifer-dna-in-two-forms/conjecture.md)
- [123. Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm](../../05-genome-rearrangement/123-transposon-loss-in-pigeon-lice/conjecture.md)
- [19. A freshwater myxobacterium may restore dozens of interrupted kinase genes by precisely excising DNA elements](../../05-genome-rearrangement/019-dna-excision-in-a-myxobacterium/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/73

---
id: 67
title: "Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Fungi", "Code and translation", "Organelles and symbiosis", "Freshwater", "Genetic code and translation", "Frameshifting", "Stop codons", "Mitochondria", "Translation", "Mitochondrial genetics", "Ribosomal frameshifting", "Genetic code", "Uncultured probable fungi from fresh water", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [86, 74, 30, 121]
version: 3
released_at: "2026-12-17T16:19:29Z"
source: "https://conjectures.claude.com/genome-gazing/67"
---

# 67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria

## Teaser

Hundreds of stop codons interrupt the genes of three mitochondrial genomes, and at these sites ribosomes would translate five nucleotides as a single valine.

## Significance if true

Ribosomes normally read mRNA in triplets and release the protein at the first stop codon. If the conjecture is correct, a stop that follows valine in the mitochondria of some probable fungi would not end the protein. Instead, the valine tRNA would hop forward, and translation would resume in a new reading frame. Nearly every protein that these mitochondria encode would depend on such hops. The tRNA that reads one codon could thus decide the meaning of the next.

## Summary

Frameshifting at stop codons is known in *Euplotes* ciliates [1], where it sometimes follows valine [2], and in bacteria with mutant valine tRNAs [3]. The normal *Escherichia coli* valine tRNA reads GUGUA as one valine at a low level [4]. Mitochondrial frameshifts have also been inferred in the protist *Perkinsus* [5][6], including a +2 shift at an in-frame UAG in *cob* [5][7], and proposed in a bivalve [8]. Three draft mitochondrial genomes of probable fungi from freshwater metagenomes now reveal hundreds of in-frame UAA or UAG stops directly after valine codons. The annotated genes continue only if the UA of each stop is skipped. Many of these sites read GUGUA, in which two valine codons, GUG and GUA, overlap. The valine peptidyl-tRNA may therefore hop two nucleotides forward and re-pair with the mRNA, so that five nucleotides encode one valine (Fig. 1a).

![A typical ribosome ends the protein at a UAA stop after the valine codon GUG, whereas in mitochondria of probable fungi the valine tRNA may hop two nucleotides to GUA so that the protein continues, with bars showing UA skipped at 454 of 463 stops after valine but none of 56 sense codons, and GUG at 73% of valines before a stop against 47% of ordinary valines.](figures/figure.svg)

**Fig. 1.** Mitochondrial ribosomes of probable fungi may hop past stop codons that follow valine. (a) A stop typically ends translation, but annotated genes in three mitochondrial genomes continue in a new frame if UA is skipped at 509 stops after valine (mRNA inferred from DNA). In the proposed hop (dashed), the valine tRNA would release GUG and re-pair on the overlapping valine codon GUA, so that five nucleotides encode one valine (Val). (b) DNA-to-protein alignments with frameshift penalties learned for each sequence context skipped UA at 454 of 463 stops (UAA, UAG) after valine (eight counted twice). The alignments skipped UA at none of 56 control sites, where valine precedes a sense codon that also begins with UA (UAU, UAC). (c) In two of the genomes, GUG encodes 73% of the 328 valines before skipped stops, compared with 47% of ordinary valines (control), which are read as triplets without a skip. This excess fits a hop onto GUA.

## Outcome

_None._

## Evidence

### E1. Metagenome assemblies reveal two probably fungal mitochondrial genomes whose annotated genes are interrupted by 328 stops after valine but resume two nucleotides later.

Stream biofilms in Utah and Massachusetts yielded two draft (unclosed) mitochondrial genomes, whose genes contain in-frame UAA or UAG stops after valine codons and continue only if the UA is skipped. Both genomes were annotated with a rule that always makes this skip, treats other stops as gene ends, and skips single nucleotides at certain triplets. Under this annotation rule, skipped stops interrupted 22 of the 23 genes (Fig. 2a) and followed about a quarter of all valines. Of the valines before a stop, 73% were encoded by GUG, compared with 47% of valines read as ordinary triplets (Figs. 1c, 2b). This excess fits a hop in which the peptidyl-tRNA would release GUG and re-pair on GUA, a second valine codon formed by the last G and the skipped UA (Fig. 2b). *Euplotes* shifts by +2 at stops after AUA and other codons ending in UA, and re-pairing on the overlapping codon was proposed for AUA [1][2]. Although an expanded anticodon can enhance such hops [4], the one valine tRNA found in each genome has an anticodon loop of ordinary size. One alternative to hopping is readthrough, but searches did not detect a UAA or UAG suppressor tRNA. Another is RNA editing that removes the UA, but the genes contain 170 out-of-frame copies of the valine-stop motif, where removal would disrupt the protein. These copies argue against editing that recognizes the motif alone.

![A gene resumes two nucleotides later when the UA of a stop after valine is skipped, and bars show that 328 such stops interrupt 22 of 23 genes and that GUG encodes 73% of valines before a stop against 47% of ordinary valines.](figures/ev-genomes-chart.svg)

**Fig. 2.** Annotated genes in two probably fungal mitochondrial genomes resume if two nucleotides (UA) are skipped at stop codons after valine. (a) Under this annotation rule, 328 stops (UAA or UAG) interrupt 22 of 23 genes. N denotes any nucleotide. (b) GUG encodes 73% of valines before these stops (238 of 328), compared with 47% of ordinary valines (control), which are read as triplets without a skip. This excess fits a proposed hop (dashed), in which the peptidyl-tRNA would release GUG and re-pair on the overlapping valine codon GUA.

**Limitations.** The apparent skipping could reflect context-guided RNA editing rather than ribosome hopping. Alignments penalizing frameshifts equally found only about half as many stops as the annotation rule, which was built on these same genomes.

- **Data:** JGI IMG metagenome assemblies; NEON stream metagenomes; NCBI SRA sequencing runs
- **Inputs:** Mitochondrial contigs from JGI NEON metagenome assemblies 3300081962 (Red Butte Creek, Utah; three contigs, 23 kb) and 3300081626 (Lower Hop Brook, Massachusetts; five contigs, 26 kb). Genomes of relatives that do not skip stops, from Puerto Rico (3300078831, contig Ga0654417_0003628) and the Han River, Korea (SRR31616053).
- **Method:** The analysis was exploratory. A custom program annotated genes by skipping UA at stops after valine and UG where UGG followed GUG. It also skipped one nucleotide after GUU (unless UUA, GUA, or GUG followed) and at nearly unused triplets (ACU, ACC, UCU, UCC, AUU, AUC, CUU, CUC, GUC, AGC, CGG). UGA was translated as tryptophan and CUN as proline. Further custom programs counted out-of-frame valine-stop motifs (GUN-UAR) and identified tRNA genes, and suppressor tRNAs were sought with tRNAscan-SE 2 in organelle mode.
- **Outputs:** Skipped stops per gene and genome, the triplet on which a hop would land at each stop, counts of out-of-frame motifs, and tRNA anticodon loops.

### E2. DNA from independent samples shows the same pattern in a third genome, with 181 annotated stops after valine, and in further mitochondrial fragments.

The annotation rule, which skips the UA of stops after valine, was tested on a mitochondrial genome that had not been used to build it. This draft genome came from the inlet water of a Bulgarian fish farm and represents a third species, whose proteins are 75–94% identical to those of the stream-biofilm species from Massachusetts. Applied unchanged, the rule translated 3,100 codons in 11 coding sequences and needed only six exceptions. Moreover, at 157 of the 181 stops that it skipped, the match to reference proteins continued with the frame shifted by two nucleotides (Fig. 3). The pattern recurred in nine other public sequencing runs, in which related fragments contained 97 stops after valine, many of them (42–62) shared with the three genomes. Raw DNA reads agreed with the assemblies, spanning 71 of the fish-farm stops without a gap and matching all 22 stops examined in three of the other runs (Fig. 3). Together, this read support and the recurrence in independent samples argue against sequencing or assembly error.

![Bars show 181 annotated stops after valine in the fish-farm genome, 157 with a protein match that continues in the +2 frame and 71 spanned by raw reads, and 97 stops in fragments from nine other runs, with reads matching all 22 examined in three of those runs.](figures/ev-reads-chart.svg)

**Fig. 3.** Stop codons after valine recur in independent samples, arguing against sequencing or assembly error. The diagram shows the annotation rule, which skips each stop’s UA, shifting the frame two nucleotides (+2). N denotes any nucleotide. Upper bars count 181 such stops in a third mitochondrial genome, which was not used to build the rule. The match to reference proteins continues in the +2 frame at 157 of them, and raw DNA reads span 71. Lower bars count 97 stops in related fragments from nine other sequencing runs. Raw reads match all 22 stops examined in three of those runs.

**Limitations.** The restriction to valine is built into the annotation rule and, even if real, could reflect natural selection rather than a valine-specific mechanism [2]. A separate analysis found five possibly skipped stops after non-valine codons.

- **Data:** NCBI SRA sequencing runs; ENA sequencing runs; NCBI GenBank genome assemblies
- **Inputs:** Reads from the fish farm (SRR40322291) and contigs assembled from them with a custom program. Assemblies of the nine other runs (ERR14374222, ERR14374262, ERR14374417, SRR18067265, SRR18067288, SRR36525828, SRR34066069, SRR27558848, SRR35182501), which supply the 97 stops. Sequence from a fourth species (SRR24999990) and assemblies of four relatives (GCA_060697205.1, GCA_059628475.1, GCA_061234795.1, GCA_062043716.1).
- **Method:** For the fish-farm genome, the annotation rule was specified in advance. Reads that spanned stops after valine were counted and examined for gaps. An expected count of skipped stops after other amino acids (about 29) was calculated from the share of *E. octocarinatus* frameshift genes whose motif is not AAA followed by a stop [9]. In an exploratory count, a stop in the other runs was scored as shared with the three genomes if the sequences had at most one mismatch in 28 nucleotides.
- **Outputs:** Stops after valine per genome or run, exceptions to the annotation rule, read coverage across the stops, and the amino acid before each in-frame stop.

### E3. Sequence alignments partly reproduce the two-nucleotide skips without the annotation rule, and protein profiles favor a single valine at these sites.

Because the annotation rule imposes a skip at every stop after valine, the three genomes were also aligned to homologous proteins without it. Such alignments shift frame only where the improved match outweighs a penalty. With penalties learned for each amino acid and following triplet, the alignments skipped two nucleotides at 454 of 463 stops after valine (eight counted twice; Fig. 1b). By contrast, they did not introduce this +2 frameshift at any of 56 sites where valine precedes UAU or UAC, sense codons that also begin with UA. An independent alignment without the rule found +2 frameshifts at 84 positions in the fish-farm genome and fragments from three other sequencing runs, but none in a sister genome used as a control (Fig. 4a). Most stops covered by a skip in this alignment followed valine (57 of 67), and those after other amino acids were no more common than expected by chance. Finally, the number of residues at each stop after valine can distinguish skipping from stop codon readthrough. Skipping UA would leave only the valine, whereas readthrough or a −1 frameshift would add a second residue. When such sites were scored against profiles of about 175 reference mitochondrial proteins per gene, most fit one valine better than zero residues (173 sites compared with 2; Fig. 4b). Most also fit one valine better than two residues (Fig. 4b), which argues against readthrough.

![Bars show 84 two-nucleotide frameshifts in the fish-farm genome and fragments, 56 of them at stops after valine, against none in a control sister genome, and that one valine (UA skipped) fits protein profiles better than two residues (readthrough) at 166 sites against 8, and better than zero residues at 173 sites against 2.](figures/ev-alignment-chart.svg)

**Fig. 4.** Alignments partly reproduce two-nucleotide skips (+2 frameshifts) without the annotation rule, which imposes them at stops after valine codons (GUN, where N is any nucleotide). (a) In alignments to homologous proteins, 56 of 84 frameshifts lie at such stops, below the expected 90%, and 28 lie elsewhere. The control, a sister mitochondrial genome, has none. (b) Skipping UA would leave one valine, whereas readthrough would add a second residue (X). Protein profiles from 168–179 reference proteins per gene favor one valine over two residues (166 sites compared with 8) and over zero residues (173 compared with 2).

**Limitations.** Frameshifts inferred from sequence alignments alone do not show that ribosomes hop. The independent alignment placed only 56 of 84 two-nucleotide skips at stops after valine, well below the expected 90% or more.

- **Data:** JGI IMG metagenome assemblies; NCBI SRA sequencing runs; Reference mitochondrial proteins
- **Inputs:** The two stream-biofilm genomes (3300081962, 3300081626), the fish-farm genome (SRR40322291), and fragments from further public DNA runs. Proteins of reference mitochondria (about 175 per gene) and of relatives that do not skip stops, from the Han River (SRR31616053) and Puerto Rico (3300078831).
- **Method:** Custom codon-aware programs aligned the DNA without the annotation rule, using equal or learned frameshift penalties. For the independent alignment, the 90% threshold and the UA-deletion test were specified in advance. The blinded alignment was made without knowledge of the expected result. Its thresholds (at least 200 stops and 90% for support, and fewer than 164 stops for weakening) were set with the annotated counts known. A custom program built protein profiles with Henikoff weights and BLOSUM62 pseudocounts (Biopython), and the alternative readings of each site were scored in bits. The count of skipped stops after valine in the independent alignment was exploratory.
- **Outputs:** Counts of +2 frameshifts per genome and sequence context, and the better-scoring reading at each site.

### E4. Public RNA-seq data are too sparse to show whether the two nucleotides are skipped by the ribosome or removed by RNA editing.

RNA editing would remove the UA from each stop after valine, whereas a ribosomal hop would leave the mRNA unchanged, as frameshifting and translational bypassing do in some other mitochondria [7][10]. Transcripts were therefore sought in four public RNA-seq runs with rRNA assigned to the lineage of these probable fungi. However, this search did not find any coding read from a genome with stops after valine. Wider searches, which included about three terabases of public RNA reads, recovered only six sense-strand molecules that span the position of such a stop. All six molecules, five from a single plant metagenome study and one from a river, retained the UA. A related fungus, detected in RNA from phantom midge (*Chaoborus*) larvae, allowed the same test for single-nucleotide skips, which are also annotated in the three genomes. The genes of this fungus require an A to be skipped at five positions, and this A was present in all 17 reads from the four positions examined. One of these reads came from spliced *cox1* RNA, which suggests that the skipped nucleotide persists in the mature *cox1* mRNA of this relative.

**Limitations.** RNA editing remains possible because the few UA-retaining molecules could be trace DNA. One *cob* molecule lacked a stop after valine, possibly through editing, although it probably comes from a relative that does not skip stops.

- **Data:** NCBI SRA RNA-seq runs; Environmental metatranscriptomes; Insect poly(A) transcriptomes
- **Inputs:** Two RNA-seq runs from river water and two from biting midges, totaling 105 million SRA spots (SRR30127189, SRR30127183, SRR26915085, SRR26915094). One creek run (SRR7109024), about 595 runs mostly from rivers, streams, and biofilms, and assemblies of public runs. Six RNA libraries (SRR7276844, SRR7276846, SRR7276858, SRR7276861, SRR7276862, SRR7276863) of a plant metagenome study (PRJNA475012). Poly(A) RNA (SRR28378164, SRR28378175) and DNA (SRR1738213) from *Chaoborus*.
- **Method:** Reads and contigs were searched for mitochondrial coding sequence of the lineage and for sense-strand molecules that retain or lack the UA. Of these runs, 585 were searched to a mean depth of 3.6 Gb (at most 9.4 Gb). Assemblies were searched with 445 short sequences that span stops after valine, and the plant metagenome libraries were searched with 26-nucleotide sequences that span the 181 fish-farm stops, in each case with and without the UA. For the relative from phantom midges, raw reads of SRR28378164 were scored for the A at four single-nucleotide skips.
- **Outputs:** Coding reads or contigs per run, matches with and without the UA, and reads that retain the skipped A at each position in the relative.

## Validation

_None._

## Follow-ups

*If mitochondrial ribosomes of some probable fungi hop past stop codons that follow valine…*

### Q1. Do skipped stops lock valines in place, causing these mitochondrial proteins to accumulate valine?

Some amino acids may be conserved for translation rather than for protein function. In two genomes, about a quarter of valines precede stops annotated as skipped, where valine replacements that prevent hopping should truncate the protein. Similar frameshift sites are accumulating by drift [1] in *Euplotes* ciliates, and the same trend could trap ever more valines, much as RNA editing apparently ratcheted up protein hydrophobicity [11] in kinetoplastid mitochondria. Excess valine at normally variable positions could show that decoding rules reshape proteins without improving them.

### Q2. Do the skipped nucleotides shield mitochondrial genes from the homing endonucleases that spread introns?

A seemingly wasteful quirk of translation could double as a defense against parasitic DNA. Homing endonucleases can cut intron-free alleles despite minor sequence changes [12], but a hop’s two extra nucleotides could push the recognized bases apart without altering the protein. In phage T4, a longer insert that ribosomes hop over protects against the phage’s own homing endonuclease [13]. An excess of hops where introns usually invade fungal mitochondrial genes could show that genetic conflict helps maintain nontriplet decoding.

## Data sources

### D1. Stream-biofilm metagenome assemblies

Two mitochondrial genomes from stream-rock biofilms, Utah and Massachusetts (NEON samples) (Ga0673016_0005553 (scaffold of IMG metagenome 3300081962), Ga0673016_0010294 (scaffold of IMG metagenome 3300081962), Ga0673016_0022083 (scaffold of IMG metagenome 3300081962), Ga0671647_0002295 (scaffold of IMG metagenome 3300081626), Ga0671647_0002912 (scaffold of IMG metagenome 3300081626), Ga0671647_0009010 (scaffold of IMG metagenome 3300081626), Ga0671647_0013545 (scaffold of IMG metagenome 3300081626), Ga0671647_0019041 (scaffold of IMG metagenome 3300081626))

- [3300081962](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300081962)
- [3300081626](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300081626)

### D2. Fish-farm inlet run

DNA from inlet water of a Bulgarian fish farm containing the third genome

- [SRR40322291](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40322291)

### D3. Further public DNA runs

River biofilm, surface water, sediment, and air-filter runs containing mitochondrial fragments of the lineage

- [ERR14374222](https://www.ebi.ac.uk/ena/browser/view/ERR14374222)
- [ERR14374262](https://www.ebi.ac.uk/ena/browser/view/ERR14374262)
- [ERR14374417](https://www.ebi.ac.uk/ena/browser/view/ERR14374417)
- [SRR18067265](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18067265)
- [SRR18067288](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18067288)
- [SRR36525828](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36525828)
- [SRR34066069](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34066069)
- [SRR27558848](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27558848)
- [SRR35182501](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35182501)

### D4. Non-skipping relatives

Mitochondrial DNA of related fungi without stop skips, Puerto Rico stream biofilm and Han River (Ga0654417_0003628 (scaffold of IMG metagenome 3300078831))

- [3300078831](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300078831)
- [SRR31616053](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31616053)
- [SRR31616082](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31616082)

### D5. Phantom-midge RNA and DNA

Poly(A) RNA of *Chaoborus* larvae and DNA of male *Chaoborus*, each containing a related fungus

- [SRR28378164](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28378164)
- [SRR28378175](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28378175)
- [SRR1738213](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1738213)

### D6. RNA runs searched

River-water, biting-midge, and creek RNA runs containing rRNA assigned to the lineage but no coding reads

- [SRR26915085](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26915085)
- [SRR26915094](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26915094)
- [SRR30127189](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127189)
- [SRR30127183](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30127183)
- [SRR7109024](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7109024)

### D7. Plant-metagenome RNA libraries

Six RNA libraries of one study (PRJNA475012) containing coding reads of the fish-farm species

- [SRR7276844](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276844)
- [SRR7276846](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276846)
- [SRR7276858](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276858)
- [SRR7276861](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276861)
- [SRR7276862](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276862)
- [SRR7276863](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7276863)

## References

1. Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in *Euplotes* ciliates is a result of neutral evolution.” Transcriptomes of nine *Euplotes* species revealed 197 +1 and 16 +2 frameshift sites at internal stops, citing earlier work that AUA preceding UAR stops gives +2 shifts, presumably via tRNA re-pairing. [Link](https://doi.org/10.1073/pnas.2221683120)
2. Lobanov et al. 2016, Nature Structural & Molecular Biology. “Position-dependent termination and widespread obligatory frameshifting in *Euplotes* translation.” Found widespread stop-codon frameshifting in *Euplotes crassus* and *Euplotes focardii*, with 47 different preceding codons yielding +1 or +2 frameshifts, and position-dependent termination. [Link](https://doi.org/10.1038/nsmb.3330)
3. Atkins & Björk 2009, Microbiology and Molecular Biology Reviews. “A Gripping Tale of Ribosomal Frameshifting: Extragenic Suppressors of Frameshift Mutations Spotlight P-Site Realignment.” This review describes mutant valine tRNAs that hop two nucleotides where GUG precedes a UGA stop, and suggests that slow reading of UGA lets the normal tRNA do so. [Link](https://doi.org/10.1128/MMBR.00010-08)
4. O’Connor et al. 1989, The EMBO Journal. “tRNA hopping: enhancement by an expanded anticodon.” The study reported that wild-type valine tRNA reads GUGUA as one valine at a low level, and that tRNA hopping during translation was enhanced by valine tRNAs carrying an expanded anticodon, one of which hopped over the UAA stop in GUG-UAA-GUU and inserted a single valine. [Link](https://doi.org/10.1002/j.1460-2075.1989.tb08618.x)
5. Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Sequencing mitochondrial genomes of four *Perkinsus* species revealed 75 conserved frameshifts in *cox1*, *cob*, and *cox3*, each at otherwise unused codons, apparently advancing translation +1 or +2 frames. [Link](https://doi.org/10.1093/molbev/msac191)
6. Wú et al. 2024, bioRxiv. “Structure of the II2-III2-IV2 mitochondrial supercomplex from the parasite *Perkinsus marinus*.” Comparing the proteins modeled in a cryo-EM structure of the *Perkinsus marinus* mitochondrial respiratory supercomplex with the genome sequence indicated three +2 frameshifts, two in COX1 and one in cytochrome *b*. [Link](https://doi.org/10.1101/2024.05.25.595893)
7. Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Mitochondrial *cob* and *cox1* transcripts of *Perkinsus marinus* and *P. chesapeaki* were unedited and readable only with AGGY glycine quadruplets plus CCCCU proline and UAGGC or UCGGU glycine quintuplets. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3101222/)
8. Lin et al. 2026, bioRxiv (Cold Spring Harbor Laboratory). “Life finds a way: Integrative phylogenomics resolves an overlooked bivalve order with chromosome fusion and mitochondrial translational-code evolution.” [Link](https://doi.org/10.64898/2026.08.14.744788)
9. Wang et al. 2016, Scientific Reports. “High frequency of +1 programmed ribosomal frameshifting in *Euplotes octocarinatus*.” A transcriptome survey of *Euplotes octocarinatus* predicted 3,700 +1 frameshift genes, 3,489 with AAA-TAR slippery sites and 211 with other motifs such as TTT-TAR and AAG-TAR. [Link](https://doi.org/10.1038/srep21139)
10. Lang et al. 2014, Proceedings of the National Academy of Sciences. “Massive programmed translational jumping in mitochondria.” Identified 81 translational bypassing elements in *Magnusiomyces capitatus* mitochondrial genes, showing in three cases that they were transcribed but skipped during translation. [Link](https://doi.org/10.1073/pnas.1322190111)
11. Rusman et al. 2023, Molecular Biology and Evolution. “Hydrophobicity-Driven Increases in Editing in Mitochondrial mRNAs during the Evolution of Kinetoplastids.” Sequence comparisons suggested that uridine-inserting RNA editing raised the hydrophobicity of kinetoplastid mitochondrial proteins to extreme values, and that a neutral ratchet entrenched the increase. [Link](https://doi.org/10.1093/molbev/msad081)
12. Chevalier 2001, Nucleic Acids Research. “Homing endonucleases: structural and functional insight into the catalysts of intron/intein mobility.” A review described homing endonucleases as enzymes that spread introns or inteins by cutting alleles that lack them, and that tolerate minor changes in their long DNA targets. [Link](https://doi.org/10.1093/nar/29.18.3757)
13. Bonocora et al. 2011, Proceedings of the National Academy of Sciences. “A homing endonuclease and the 50-nt ribosomal bypass sequence of phage T4 constitute a mobile DNA cassette.” In phage T4, the 50-nucleotide sequence that ribosomes bypass in gene *60* formed a mobile cassette with the homing endonuclease gene *mobA* and protected against self-cleavage. [Link](https://doi.org/10.1073/pnas.1107633108)

## Related conjectures

- [86. *Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide](../../01-genetic-codes/086-uag-as-alanine-with-a-1-shift/conjecture.md)
- [74. Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons](../../01-genetic-codes/074-stepping-back-at-stop-codons/conjecture.md)
- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)
- [121. The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine](../../01-genetic-codes/121-a-possible-two-base-codon-in-wasps/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/67

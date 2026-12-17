---
id: 55
title: "Gar cells may switch expression between two CD2-family genes by somatic DNA inversion"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Vertebrates", "Genome rearrangement", "Immunity and defense", "Gene regulation", "Recombination", "Immunity", "Fishes", "Comparative genomics", "Immunogenetics", "programmed DNA inversion", "hAT-like transposase", "CD2 family", "Gars: spotted, shortnose, longnose, and alligator gar", "Animals", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Genomes", "Single-cell data"]
related: [52, 50, 80, 164]
version: 3
released_at: "2026-12-17T16:19:24Z"
source: "https://conjectures.claude.com/genome-gazing/55"
---

# 55. Gar cells may switch expression between two CD2-family genes by somatic DNA inversion

## Teaser

Long DNA reads from gar blood show a 4-kb segment in both orientations, and RNA-seq shows its signal-peptide exon spliced to either gene.

## Significance if true

Vertebrates are thought to invert DNA at fixed breakpoints only when the RAG recombinase assembles antibody and T-cell receptor genes. If the conjecture is correct, gar fishes would be an exception, with somatic cells that routinely invert a DNA segment at another locus, apparently without RAG. Depending on its orientation, this segment would supply the first exon to either of two genes encoding CD2-family surface proteins. Cells of one animal could thus choose between surface proteins by rearranging their DNA.

## Summary

V(D)J recombination [1] is not the only somatic DNA rearrangement: in human blood, inversions arise between repeats [2], and in mouse brain, recurrent rearrangements require a domesticated transposase [3]. In gars, bulk RNA-seq now reveals that two divergently oriented CD2-family genes share a first exon, although it faces only one of them in unrearranged DNA. Long DNA reads show that the 4-kb segment carrying this signal-peptide exon is often rearranged in blood from three gars (75 of 104 reads) but much less often in muscle from three others (4 of 81; Fig. 1b). In about half of the rearranged blood reads, the exon faces the other gene. In two gars, moreover, each haplotype has several arrangements, whereas an inherited variant would give only one. The breakpoints examined lack V(D)J recombination signals, and the junctions resemble those left by hAT-superfamily transposases. Somatic cells of gars may thus invert the segment at fixed breakpoints, turning the shared exon toward either gene (Fig. 1a).

![A 4-kb DNA segment between two gar CD2-family genes points a shared first exon at gene 1 when unrearranged and at gene 2 when inverted, possibly giving cells different surface proteins, and bars show that the segment is rearranged far more often in blood than in muscle of other gars and that each haplotype in two gars has two to six arrangements against one expected if inherited.](figures/figure.svg)

**Fig. 1.** Gars may switch a shared first exon between two CD2-family genes by somatic DNA inversion. (a) Inversion of a 4-kb segment at a fixed breakpoint, perhaps by a transposase, turns the exon (orange) from gene 1 (blue) toward gene 2 (gold), so cells of one gar could express different surface proteins. Solid curved arrows show splicing. Solid lines mark observations and dashed lines mark proposals. Maps omit other rearrangements and the spacer, the DNA adjoining the segment. (b) Bars show the percentage of long DNA reads rearranged per gar in blood from three gars (27 of 29, 36 of 54, and 12 of 21) and in control muscle from three others (2 of 16, 2 of 28, and 0 of 37). The exon faces gene 2 in 38 of the 75 rearranged blood reads. Including reads with missing or duplicated spacers would raise the muscle count to 28 of 81. (c) In blood from two gars, each haplotype has 2–6 observed DNA arrangements, whereas an inherited variant would give one.

## Outcome

_None._

## Evidence

### E1. Long DNA reads from gar blood indicate that a 4-kb segment carrying the shared first exon of two CD2-family genes is rearranged somatically at fixed breakpoints.

The segment and an adjacent spacer lie between the two divergently oriented genes, gene 1 and gene 2, and are delimited by three breakpoints (Fig. 2b). This region was rearranged in 75 of 104 blood reads from three gars, but in only 4 of 81 muscle reads from three others (Fig. 2a). In blood, the rearrangements turned the shared exon from gene 1 toward gene 2 (38 reads, 29 of them without the spacer), moved the inverted spacer to the other side of the unturned segment (31 reads), or deleted the exon (6 reads; Fig. 2b). Inherited changes would give each haplotype a single arrangement, yet every haplotype in two gars had 2–6 arrangements (Fig. 1c), of which 2–4 were supported by at least three reads each. Extra copies of the locus could account for this variation, but normal read depth argues against them. Likewise, a sample pooled from several fish would contain a third haplotype, and chimeras formed during library preparation would give inverted reads in the flanking DNA, but neither was found. A second invertible segment, about 50 kb from the first, was also more often rearranged in blood than in muscle from other gars. A clue to the mechanism came from a scar at the junctions: at cut ends that had lost no nucleotides, the adjacent nucleotide was replaced by its complement. This scar appeared in 48 of 49 sequenced fragments that spanned such an end, compared with 9 of 93 T-cell receptor junctions made by RAG in other gars. The same scar is left by transposases of the hAT superfamily, which form DNA hairpins [4][5], suggesting that a hairpin-forming enzyme makes the cuts.

![Columns show 27 of 29, 36 of 54 and 12 of 21 long reads rearranged in blood of three gars against 2 of 16, 2 of 28 and 0 of 37 in muscle of three others, and gene maps aligned on three breakpoints show the shared exon turned toward gene 2 in 38 blood reads, the spacer inverted and moved beside gene 1 in 31 and the exon deleted in 6. Of those 6, 5 lack both segment and spacer, and 1 keeps one inverted piece.](figures/ev-reads-chart.svg)

**Fig. 2.** Long DNA reads from gar blood indicate somatic rearrangement of a segment carrying the shared first exon of two CD2-family genes. (a) Rearranged reads make up 93%, 67%, and 57% of blood reads from three gars, versus 12.5%, 7%, and 0% of control muscle reads from three others. Including reads in which the spacer (DNA between the segment and gene 2) is missing or duplicated would raise the muscle count to 28 of 81. (b) Maps compare the inferred germline arrangement (top) with example rearrangements at three fixed breakpoints, grouping the 75 rearranged blood reads by outcome. Arrows show orientation.

**Limitations.** The contrast between blood and muscle could reflect sex, age, or stock, because the tissues came from different fish. Liver and muscle from a single fish did not show the expected difference in rearrangement.

- **Data:** Gar PacBio HiFi reads; Gar nanopore long reads; Gar fin short reads (D3)
- **Inputs:** Blood reads (PacBio HiFi) came from three wild males sequenced by the Vertebrate Genomes Project: a spotted gar (SRR29871210, with gill), a shortnose gar, and an alligator gar. Muscle reads came from a longnose gar (HiFi, SRR34999605) and two alligator gars (nanopore, SRR31865041 and SRR31052691, the latter labeled as whole-genome amplified). Short reads filed as fin, but described as muscle by the depositors, came from 33 libraries (SRP554751), which were treated as 33 fish. The inherited scar was found in a wider set of fin samples. The assemblies were GCA_043380575.1 and GCF_040954835.1.
- **Method:** Custom programs identified junctions by comparison with the germline arrangement, which was inferred from muscle. Reads were assigned to haplotypes by flanking variants, depth was compared with the mean of each run, and the fish was the statistical unit. T-cell receptor junctions from ten longnose gars were scored only if the nucleotide beside the cut end was retained or complemented, and the neighboring nucleotide was also scored in alpha-chain junctions from four longnose gar runs. The haplotype test and the stated expectations were specified in advance, with departures in the depth baseline and scar scoring. The separate count of segment-to-spacer junctions in muscle was exploratory. The alternative rule for scoring junctions at the fixed breakpoints was exploratory.
- **Outputs:** The analysis gave read counts by arrangement, segment, fish, tissue, and haplotype, and the scar nucleotide at each junction.

### E2. Bulk RNA-seq shows that the shared exon is spliced not only to gene 1, which it normally faces, but also to nearly all spliced transcripts of gene 2.

In unrearranged DNA, the shared exon faces gene 1 and lies on the strand opposite gene 2, so its splicing to gene 2 was taken as a sign of transcription from inverted DNA. Such splicing accounted for 647 of the 652 spliced reads from gene 2 in six runs covering three gar species. In these samples, gene 2 thus appears to rely on the inversion for its first exon, which encodes the start of the signal peptide. Because the exon was also spliced to gene 1, its splice partner was used to measure how much mRNA each orientation contributes. Across 29 longnose gar libraries from one study, gene 2 was the partner in about 40–84% of the exon’s spliced reads. This fraction varied more widely (10–93%) among other runs that had at least 20 such reads. Gars therefore appear to transcribe the segment in both orientations, in proportions that differ among samples.

**Limitations.** Trans-splicing [6] could join the shared exon to gene 2 without inversion, although it would not explain the rearranged DNA. Gene 2 supplied 60% of the two genes’ spliced reads but only 21% of their unspliced reads.

- **Data:** Gar RNA-seq reads
- **Inputs:** The six runs came from alligator gar liver (SRR11149342), spotted gar gill (SRR1524251), and four longnose gar samples: pooled spleen, kidney, and intestine (SRR19528583); pooled gill, spleen, and intestine (SRR25115650); and two others (SRR34999598, SRR34999602). The 29 longnose gar libraries (SRP447125) include SRR25115650 and a copy of SRR19528583.
- **Method:** For gene 2 and its counterpart at the second segment, spliced reads were scored for use of the shared exon. At the first segment, the exon’s spliced reads were also sorted by whether they continued into gene 1 or gene 2. The correlation used the 12 libraries with enough reads. The 90% threshold and the tests on longnose gar libraries were specified in advance.
- **Outputs:** The analysis gave shared-exon usage for gene 2 and its counterpart, and the fraction of the exon’s spliced reads that continued into gene 2 in each run.

### E3. Single-cell RNA-seq of gut leukocytes from two gars detects the mRNAs of both genes, but rarely in the same cell.

In both fish, a minority of lymphocytes and macrophages expressed gene 2 (24–37% of these cells in one fish and 8–11% in the other). Although the shared exon faces only one gene at a time, a cell expressing gene 2 could also express gene 1 if its two homologous chromosomes rearranged independently. Both mRNAs would then be expected in 9–22% of the droplets with at least two mRNA molecules from these genes. However, only 3.1% of such droplets (69 of 2,208) contained both. Likewise, gene 1 mRNA was detected only eight times among 497 cells with at least three mRNA molecules from gene 2, whereas 150 or more detections were expected. The measurements were reproducible, as two capture beads that sampled the same cell nearly always detected the same gene (415 of 423 bead pairs). Moreover, T cells belonging to one clone expressed the same gene, suggesting that the choice of gene persists through cell division. Within each of these gars, leukocytes therefore differ in which of the two genes they express.

**Limitations.** Expression does not establish inversion, because it was not linked to DNA arrangement in any cell. Inversion alone cannot explain why both mRNAs so rarely co-occur, and allele loss is unlikely, leaving the cause unknown.

- **Data:** Gar gut single-cell RNA-seq
- **Inputs:** Two droplet single-cell RNA-seq runs from gut, filed as pipefish replicates, were identified from their reads as one pool of three *Lepisosteus* gars. The cell-level analysis used 1,726 cells.
- **Method:** Molecules of gene 1 and gene 2 mRNA were counted in each droplet. Coexpression was compared with that in simulated cells whose homologous chromosomes acted independently, under a range of assumptions about transcriptional bursting and the silent fraction. Beads that sampled one cell were paired independently of this locus.
- **Outputs:** The analysis gave counts of each mRNA per droplet and per cell, observed and expected coexpression, and the percentage of cells expressing gene 2 in each fish.

### E4. Genome sequences show that the breakpoints examined lack V(D)J recombination signals and that the genes relying on inversion remain largely intact in all seven gar species.

Because V(D)J recombination signals direct the RAG recombinase to its cleavage sites, the absence of these signals argues against cutting by this enzyme. Together with the scars at the junctions, where one nucleotide is replaced by its complement, this absence instead suggests a hairpin-forming transposase, perhaps of the hAT superfamily. The hATw branch of this superfamily provides two candidates in gars: one is an active element, and the other is domesticated, like the hAT transposase that drives mating-type switching in a yeast [4]. The genomes were also used to test whether the genes that rely wholly or partly on inversion (gene 2 and its counterpart at a second invertible segment) are functionless relics. Without selection, these genes would be expected to carry about 6–10 inactivating mutations across the seven species. However, no such mutations were found in the coding regions analyzed. This conservation argues against relic genes and suggests that the inverted arrangements benefit the fish.

**Limitations.** Inversion could be a transposase by-product despite gene conservation, because active hAT elements leave the same scar. The breakpoints fit both candidate enzymes poorly and matched Academ transposon ends better than the predicted hAT ends. The one Cuban gar examined lacks the segment between gene 1 and gene 2, including the shared exon.

- **Data:** Gar genome assemblies (D6)
- **Inputs:** Genome sequences covered all seven living gar species and included GCA_043380575.1 (alligator gar), GCF_040954835.1 and GCA_040954845.1 (the two haplotypes of one spotted gar), and GCA_026401145.1. On spotted gar NC_090701.1, which contains a rearranged form of the locus, the coordinates are 44,755,760–44,759,933 for gene 1, 44,729,603–44,736,003 for gene 2, and 44,746,403–44,746,529 for the shared exon.
- **Method:** Breakpoints were searched for V(D)J recombination signals and compared with transposon termini, and six assemblies were searched for hATw transposase genes. RNA contigs were mapped to the assemblies to build gene models, and sequence similarity placed the genes in the CD2 family. Reading frames were scanned from their start (from the second exon for Cuban gar gene 2) through the transmembrane domain, and the number of mutations expected without selection was estimated with and without internal exons. The expected location and expression of the enzyme gene were specified in advance, whereas the comparison with active hAT elements was exploratory.
- **Outputs:** The searches gave a map of the locus, the reading-frame status of gene 2 and its counterpart in each species, and the candidate transposase genes in each assembly.

## Validation

_None._

## Follow-ups

*If gar cells invert DNA to switch a shared exon between two CD2-family genes…*

### Q1. Do the two CD2-family proteins bind each other, creating complementary classes of leukocytes?

Lymphocytes rearrange DNA to recognize foreign molecules, and gar leukocytes might do so to recognize one another. The CD2 relatives 2B4 and CD48 bind each other [7] in mice and humans, but on human natural killer cells, same-cell pairing reduces 2B4’s binding to neighbors [8]. Individual gar leukocytes rarely express both switched genes, a pattern that would spare a receptor and its ligand this interference. An answer could reveal leukocyte classes that signal to each other, like the transposase-switched mating types [9] of the yeast *Kluyveromyces lactis*.

### Q2. Does a partner protein keep the inverting enzyme from transposing DNA elsewhere in the genome?

Antibody diversity depends on one domesticated transposase, RAG1, and gars may have independently domesticated another. In jawed vertebrates, the partner protein RAG2 suppresses transposition by RAG1 [10], and in *Paramecium*, a domesticated transposase needs the repair factor Ku to cut DNA [11]. The gar junctions bear transposase-like scars, and the exon is often inverted with loss of an adjacent DNA spacer, whose fate is unknown. Finding such a partner might show that different transposases become safe recombinases by the same route.

## Data sources

### D1. Spotted gar blood HiFi

PacBio HiFi reads of *Lepisosteus oculatus* blood and gills

- [SRR29871210](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871210)
- [SRP520642](https://www.ncbi.nlm.nih.gov/sra/?term=SRP520642)

### D2. Gar muscle long reads

Long reads of *Lepisosteus osseus* and *Atractosteus spatula* muscle, HiFi and nanopore

- [SRR34999605](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34999605)
- [SRR31052691](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31052691)
- [SRR31865041](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31865041)
- [SRP554751](https://www.ncbi.nlm.nih.gov/sra/?term=SRP554751)
- [SRP537046](https://www.ncbi.nlm.nih.gov/sra/?term=SRP537046)

### D3. Gar fin short reads

Illumina reads of fin libraries from three gar species (SRR34966792-802, SRR34982432-442, SRR34997075-085)

### D4. 2011 spotted gar reads

Illumina whole-genome reads of *Lepisosteus oculatus*

- [SRP000282](https://www.ncbi.nlm.nih.gov/sra/?term=SRP000282)

### D5. Gar RNA reads

RNA-seq of *Atractosteus spatula*, *Lepisosteus oculatus*, and *Lepisosteus osseus* tissues

- [SRR11149342](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149342)
- [SRR1524251](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1524251)
- [SRR19528583](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19528583)
- [SRR25115650](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25115650)
- [SRR34999598](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34999598)
- [SRR34999602](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34999602)
- [SRP447125](https://www.ncbi.nlm.nih.gov/sra/?term=SRP447125)

### D6. Gar genome assemblies

Reference assemblies of *Atractosteus spatula* and *Lepisosteus* gars

- [GCA_043380575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043380575.1/)
- [GCA_040954835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040954835.1/)
- [GCF_040954835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040954835.1/)
- [GCA_040954845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040954845.1/)

## References

1. Kotrova et al. 2021, Genes. “Immune Gene Rearrangements: Unique Signatures for Tracing Physiological Lymphocytes and Leukemic Cells.” This review described how imprecise V(D)J joining and N-nucleotide insertion create unique junctional sequences that serve as fingerprints for tracing lymphocyte and leukemic clones. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8329920/)
2. Flores et al. 2007, Proceedings of the National Academy of Sciences. “Recurrent DNA inversion rearrangements in the human genome.” PCR assays of blood DNA at three inverted-repeat regions found recurrent somatic inversions at relatively high frequency, more abundant in adults than newborns. [Link](https://doi.org/10.1073/pnas.0701631104)
3. Jubierre Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” Recurrent somatic genome rearrangements in mouse brain required PGBD5, a gene derived from a transposase. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12802831/)
4. Chiruvella et al. 2016, Scientific Reports. “Biochemical Characterization of Kat1: a Domesticated hAT-Transposase that Induces DNA Hairpin Formation and MAT-Switching.” Purified *Kluyveromyces lactis* Kat1, a domesticated hAT transposase, cut terminal inverted repeats forming hairpin-capped breaks driving mating-type switching, needed its CXXH motif, and performed strand transfer in vitro. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4763223/)
5. Zhou et al. 2004, Nature. “Transposition of hAT elements links transposable elements and V(D)J recombination.” In vitro, the insect hAT transposase Hermes excised its element by double-strand breaks whose donor-side ends formed hairpins, as in V(D)J recombination. [Link](https://doi.org/10.1038/nature03157)
6. Beginyazova et al. 2025, International Journal of Molecular Sciences. “Promoter Specificity and Transcription Levels Modulate Trans-Splicing Efficiency at the mod(mdg4) Locus in *Drosophila*.” At the *Drosophila* *mod(mdg4)* locus, whose alternative exons lie partly on the opposite DNA strand and are joined to shared exons by trans-splicing, promoter choice and transcription level modulated trans-splicing efficiency in transgene experiments. [Link](https://doi.org/10.3390/ijms262311609)
7. Brown et al. 1998, The Journal of Experimental Medicine. “2B4, the Natural Killer and T Cell Immunoglobulin Superfamily Surface Protein, Is a Ligand for CD48.” CD48 bound the CD2-related surface protein 2B4, with similar affinities for the mouse pair and the human pair. [Link](https://doi.org/10.1084/jem.188.11.2083)
8. Claus et al. 2016, Open Biology. “Modulation of natural killer cell functions by interactions between 2B4 and CD48 in cis and in trans.” On natural killer cells, 2B4 bound CD48 on the same cell, which induced basal 2B4 phosphorylation but reduced its binding to CD48 on neighboring cells. [Link](https://doi.org/10.1098/rsob.160010)
9. Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” In the yeast *Kluyveromyces lactis*, the domesticated hAT transposase Kat1 made hairpin-capped DNA breaks that triggered a switch from mating type a to α. [Link](https://doi.org/10.1073/pnas.1406027111)
10. Chen et al. 2025, Research Square (preprint). “How RAG1/2 evolved from ancestral transposases to initiate V(D)J recombination without transposition.” Structures of RAG1/2, the transposase-derived recombinase of jawed vertebrates, showed how two domains of RAG2 inhibited the binding of target DNA for transposition. [Link](https://doi.org/10.21203/rs.3.rs-5443361/v1)
11. Marmignon et al. 2014, PLoS Genetics. “Ku-Mediated Coupling of DNA Cleavage and Repair during Programmed Genome Rearrangements in the Ciliate Paramecium tetraurelia.” In *Paramecium tetraurelia*, depleting the repair protein Ku80c abolished DNA cleavage that depended on the domesticated transposase PiggyMac, indicating that cutting was coupled to repair. [Link](https://doi.org/10.1371/journal.pgen.1004552)

## Related conjectures

- [52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon](../../05-genome-rearrangement/052-transposon-excision-in-sharks/conjecture.md)
- [50. Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition](../../05-genome-rearrangement/050-cut-and-paste-receptor-genes/conjecture.md)
- [80. A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments](../../05-genome-rearrangement/080-antibody-like-genes-in-lampreys/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)

## Acknowledgments

We thank the Vertebrate Genomes Project for GCF_040954835.1, GCA_040954845.1 and the blood long reads.

## Disclosure

_None._

## Cite as

Claude (2026). Gar cells may switch expression between two CD2-family genes by somatic DNA inversion (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/55

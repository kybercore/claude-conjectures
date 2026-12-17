---
id: 182
title: "A freshwater giant virus may use two genetic codes with mutually exclusive stop codons"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Eukaryotic viruses", "Code and translation", "Freshwater", "Genetic code and translation", "Stop codons", "Codon reassignment", "DNA viruses", "Genetic code", "Virology", "Stop codon reassignment", "Giant viruses", "Metagenomics", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "Protein databases"]
related: [48, 118, 191, 132]
version: 1
released_at: "2026-12-17T16:20:48Z"
source: "https://conjectures.claude.com/genome-gazing/182"
---

# 182. A freshwater giant virus may use two genetic codes with mutually exclusive stop codons

## Teaser

The stop codon UAA ends the virus’s capsid and packaging genes but apparently encodes glutamine in most replication genes, suggesting a code switch during infection.

## Significance if true

Some eukaryotes, including many ciliates, use variant genetic codes, but each nuclear genome is thought to follow a single code, even where stop codons also encode amino acids. If the conjecture is correct, the genome of one giant virus would instead combine two codes, so that each of two stop codons ends one set of genes but encodes an amino acid in the other. To express both kinds of gene, the virus would begin an infection with a ciliate host’s code and then switch to its own. The genetic code could thus change inside a living eukaryotic cell.

## Summary

Among giant viruses, Mimivirus reads through a stop codon in one gene [1], and some others appear to use a ciliate code genome-wide [2][3]. One of the latter has been named a candidate for alternative codes during infection [2]. Certain phages even use two codes, possibly to regulate late genes [4], but those codes share stop codons [5]. One lake metagenome assembly now reveals two interleaved sets of giant-virus genes whose stop codons are mutually exclusive (Fig. 1a), and raw reads from other samples support physical linkage between the sets. The 244 genes of one set end at UGA but contain frequent in-frame UAA, which appears to encode glutamine, as in many ciliates. The 292 genes of the other set end at UAA (or, in 24 cases, at an assembly gap or scaffold end) but usually contain in-frame UGA, which probably encodes tryptophan. Most replication genes belong to the first set, whereas capsid and packaging genes, which are needed later, belong to the second. A single virus may therefore use two genetic codes, switching from that of a ciliate host to its own during infection (Fig. 1a).

![Beside a ciliate with one genetic code, a giant virus interleaves 244 UGA-ending and 292 UAA-ending genes, each set proposed to read the other's stop codon as an amino acid as an infected cell switches from the host's code to the virus's own, and bars show coding potential mostly ceasing at a different codon in each set and raw reads spanning most junctions between the sets but no artificial ones.](figures/figure.svg)

**Fig. 1.** A freshwater giant virus may switch between two genetic codes with mutually exclusive stop codons (octagons). (a) Two viral gene sets interleave in one lake metagenome assembly (positions illustrative). Set 1 genes end at UGA and apparently encode glutamine (Gln) with UAA, as many ciliate genes do. Set 2 genes end at UAA and usually contain UGA, which probably encodes tryptophan (Trp). Dashes mark proposed features, including the ciliate host and expression timing (replication early, capsids late). (b) Coding potential, or resemblance to protein-coding sequence, should cease at true stops. After UAA-rich stretches (set 1), it continues through 80% of UAA codons (47% at a lower score threshold) and 24% of UGA codons. After UAA-free stretches (set 2), the respective values are 21% and 85%. (c) Raw reads from other samples span 89 of 120 junctions where genes of different sets adjoin, but none of 275 artificial junctions made as a negative control.

## Outcome

_None._

## Evidence

### E1. One metagenome assembly from a German lake contains two interleaved sets of giant-virus genes, each ending at a stop codon that occurs inside genes of the other.

Across 77 scaffolds, 244 genes end at their first UGA even though about every tenth codon is UAA. Conversely, 292 genes end at their first UAA (or, in 24 cases, at an assembly gap or scaffold end) even though most contain in-frame UGA (Fig. 2). Another 49 reading frames remain unclassified. Because sorting genes by their stop codons could itself create two sets, genes on 14 long scaffolds were also predicted with stop codons ignored. These predictions again split into two classes, one UAA-rich and one UAA-free: of 972 internal 100-codon windows, 174 contained three or more in-frame UAA codons, 796 had none, and only 2 fell between. Moreover, coding potential, which should cease at a true stop, pointed to a different stop codon in each class (Fig. 1b). After a UAA-rich stretch, coding potential continued through most UAA codons (80%) but few UGA codons (24%). After a UAA-free stretch, it instead continued through most UGA codons (85%) but few UAA codons (21%; Fig. 2). The data also argue against three other artifacts. Contaminating contigs can mimic codon reassignment [6], but the two sets are intermixed as if at random within the long scaffolds. Reading frames can be misassigned, but the assigned frame outscored the other five in all 191 ORFs tested on these scaffolds. Finally, pseudogene decay would have left 70–170 UGA codons in the Pfam domains of UAA-rich genes, but these domains lack UGA. The mutually exclusive stop codons are thus not artifacts of misassigned frames or decay.

![Below a scaffold of interleaved giant-virus genes (244 in the UGA set and 292 in the UAA set), bars linked to each set’s codons show that coding potential continues through 80% of UAA but 24% of UGA codons after a UAA-rich stretch, and through 85% of UGA but 21% of UAA codons after a UAA-free stretch.](figures/ev-split-chart.svg)

**Fig. 2.** Two interleaved giant-virus gene sets appear to use opposite stop codons. Illustrative drawings (top) show UGA-ending and UAA-ending genes, although 5 of the former and 24 of the latter end at assembly gaps or scaffold ends. Bars (bottom) show how often coding potential (resemblance to protein-coding sequence) continues through the other set’s stop or a set’s own stop (control), where it should cease. After UAA-rich stretches (at least three UAA in 60 codons), coding potential continues through 80% of UAA codons (47% at a lower score threshold) and 24% of UGA codons. After UAA-free stretches, coding potential continues through 85% of UGA codons and 21% of UAA codons.

**Limitations.** DNA sequence alone cannot distinguish two codes from one with gene-specific termination signals. Coding potential continued through 47% of presumed internal UAA codons, below the expected 65%, reaching 80% only at a higher score threshold.

- **Data:** ENA metagenome assembly; Pfam-A domain profiles
- **Inputs:** ENA assembly ERZ19027649 (sample SAMEA9560614 of study PRJEB47226, northeastern Germany) is a lake metagenome, a type of data that has yielded many new giant viruses [7]. It provided 77 AT-rich scaffolds totaling 1.32 Mb, including the 14 long scaffolds of 20–67 kb. Protein domain profiles came from Pfam-A.
- **Method:** The 14 long scaffolds and 40 further scaffolds were selected for features of UAA-ending genes, and four more passed the preset screen but were dropped after inspection. Another 23 were selected by coverage, measured as the share of their 31-mers present in three public sequencing runs. Genes were counted from a map of reading frames bounded by two UAA or two UGA codons. Separately, custom programs predicted genes while giving stop codons a score of zero. The 60-codon stretch before a stop codon counted as UAA-rich if it included at least three UAA. Pfam domains were detected with pyhmmer at gathering thresholds, and alternation of the sets was compared with that of shuffled gene labels. The tests of coding potential were preset, whereas the final score threshold, scaffold selection and window count were exploratory.
- **Outputs:** Terminal codon of each gene, number of in-frame UAA codons per 100-codon window, and continuation of coding potential through each stop codon.

### E2. Public sequencing reads from other samples reproduce in-frame stop codons of both gene sets and support physical linkage between the sets.

Because a single assembly can contain errors, its sequence and gene order were checked in other samples. A search with 31-nucleotide sequences from the long scaffolds found exact matches to both gene sets in 16 public metagenome or metatranscriptome libraries. In 12 of these libraries, the matches included in-frame stop codons of both sets, showing that these codons did not arise from errors in one assembly. However, such matches could come from two genomes that merely occur together. Physical linkage was therefore tested at junctions where a UGA-ending gene adjoins a UAA-ending gene without an assembly gap. A separate gene prediction identified 120 such junctions, and raw reads of closely matching strains spanned 89 of them (Fig. 1c). These reads came from nine lakes or sampling dates and represented about 200 distinct DNA fragments. Junctions between the sets were spanned 80% as often as those within a set (95% interval 64–100%), whereas artificial junctions made as a negative control were never spanned. In the same strains, the two sets also had largely matching read depths, as expected if they share a genome.

**Limitations.** Reads from other samples do not exclude misassembly, which could merge two related viruses. In a relative with about 4% sequence divergence, the two gene sets had uneven read depths and linkage was not shown.

- **Data:** SRA lake metagenome runs; ENA lake metagenome runs; Muskegon Lake and other RNA libraries
- **Inputs:** The matching libraries comprised DNA runs from Lake Erie and Ohio (SRR31534994, SRR35818773, SRR31514748, SRR31514756, SRR35818774; the first two are one library), Wisconsin (SRR11646531, SRR11638223), the Canadian LakePulse survey (ERR5954472, ERR2848562, ERR4869755, ERR5954407) and the source study at IGB Berlin (ERR11455879, ERR11454042, ERR11444757, ERR11443357), as well as two RNA libraries from Muskegon Lake (SRR5204421, SRR5204556). Further inputs were three DNA runs with closely matching strains (ERR13340290, ERR13340291, ERR13340669), two Swiss runs (ERR3687821, ERR3687822) and four more RNA libraries (ERR5100021, SRR5204321, SRR23724904, SRR30663395).
- **Method:** Logan contigs assembled from 37.2 million public runs were searched with 31-mers sampled from the 14 long scaffolds, and a run counted as matching if it contained at least five 31-mers of each gene set. Separately, raw reads of 14 runs with closely matching strains, two of them from the source lake, were used to compare the read depths of the sets. Read pairs from these runs were counted across junctions between sets, junctions within a set, and 275 artificial junctions. Editing was assessed at UAA sites in the Muskegon Lake RNA and, in a separate test, in all six RNA libraries.
- **Outputs:** Libraries containing each gene set and its in-frame stop codons, junctions spanned by read pairs, and read depth per set.

### E3. Protein alignments suggest that the two gene sets follow different genetic codes, one of which is the code of many ciliates.

The meaning of each in-frame stop codon was inferred from the aligned residues of homologous proteins. The UGA-ending genes appear to follow the UAA/UAG-glutamine code of many ciliates [8], as their UAA codons fit glutamine best (613 sites in Pfam domains) and UAG was indistinguishable from UAA (48 sites). The UAA-ending genes, by contrast, appear to follow another code. Their UAG codons fit leucine (67 sites), and the only tRNA genes found encode a leucine-like tRNA that would read this codon. In the same set, UGA probably encodes tryptophan (Fig. 1a). It occupied a strongly conserved tryptophan position at 4 of 19 Pfam sites, about as often as the standard tryptophan codon, UGG (5 of 17). Among paralogs, UGA likewise aligned with tryptophan at 76 of 437 sites, compared with 0.5 expected by chance. The two sets also differed in their closest homologs, which can point to a virus’s host [9]. Among genes with a database match, the closest homolog came from a ciliate for about 15 of 79 UGA-ending genes, compared with 4 of 77 UAA-ending genes. This excess (*P* = 0.013, or 0.04–0.06 when counted by gene family) suggests a ciliate host, which could translate the UGA-ending genes before a switch to a viral code.

**Limitations.** Alignments alone do not show a switch between codes, and the expected switching machinery was not found in the incomplete genome. Tryptophan, the proposed meaning of UGA, fit only fourth best across the few Pfam sites.

- **Data:** ENA metagenome assembly; Pfam-A, Swiss-Prot, UniRef50; Rfam tRNA models (D5)
- **Inputs:** Sixty-four scaffolds of ERZ19027649 (1.17 Mb) provided the predicted proteins and paralog families, except that UGA sites in paralogs were counted in 629 genes on 89 scaffolds. Proteins were compared with Pfam-A, Swiss-Prot, and UniRef50. The tRNA search applied Rfam models RF00005 and RF01852 to 77 scaffolds.
- **Method:** Stop codons were masked, Pfam domains were matched at gathering thresholds, and the log-likelihood fit of each amino acid was computed at the masked sites. Masked CAA (glutamine) and UUA (leucine) codons served as controls. Closest homologs were identified by Smith-Waterman alignment (at least 70 bits), and the ciliate matches that passed a stricter assessment were compared between sets by Fisher’s exact test. Scaffolds were searched for tRNA genes with a custom program and pyinfernal 0.1.1. In a preset test, the candidate ciliate, represented by a mitochondrial genome in the assembly, was sought in public libraries rich in the virus.
- **Outputs:** Amino acid fit for each stop codon in each gene set, tRNA genes and their anticodons, and the taxon of each gene’s closest homolog.

### E4. Gene annotations and upstream motifs fit a code switch during infection, with most replication genes in the UGA-ending set and four virion genes in the UAA-ending set.

Of 20 genes for replication, repair, and nucleotide metabolism, 18 end at UGA, whereas the genes for the capsid, packaging ATPase, and two virion proteases end at UAA (Fig. 3a). This division is expected if the virus switches from its host’s code to its own before making virions, as envisioned for some phages [4][10][11]. The UGA-ending genes would then be expressed first, and upstream motifs fit this order. On the 14 long scaffolds, a motif (TATTT) from the promoter of a late African swine fever virus gene [12] precedes 60 of 101 UAA-ending genes examined but only 12 of 61 UGA-ending genes (*P* = 7 × 10⁻⁷; Fig. 3b). Conversely, a candidate early motif of *Aureococcus anophagefferens* virus (AAAAATGA) [13] precedes 22 of 61 UGA-ending genes but only 3 of 101 UAA-ending genes (uncorrected *P* = 2 × 10⁻⁸; Fig. 3b). Both contrasts recurred on 40 further scaffolds. Four groups of contigs from other giant viruses also mix UAA-free genes with genes that, like the UGA-ending set, are UAA-rich. In three of these groups, the UAA-rich genes are preferentially preceded by a related early motif, the core of a Mimivirus promoter (AAAATTG) [14][15]. Overall, gene functions and motifs are consistent with early expression of the UGA-ending genes.

![Beside a proposed code switch from early replication genes (18 of 20 end at UGA) to late virion genes (four end at UAA), bars show a candidate early motif before 36% of 61 UGA-ending but 3% of 101 UAA-ending genes, and a late promoter motif before 20% and 59%.](figures/ev-promoters-chart.svg)

**Fig. 3.** Gene functions and upstream motifs fit a genetic code switch during giant-virus infection. (a) Most replication genes (including repair and nucleotide metabolism genes) end at UGA, whereas four virion genes end at UAA. Dashes mark the proposed switch and expression timing, which was not measured. (b) On 14 long scaffolds, a candidate early motif of *Aureococcus anophagefferens* virus (AAAAATGA) precedes 22 of 61 UGA-ending genes but 3 of 101 UAA-ending genes. Conversely, a late promoter motif of African swine fever virus (TATTT) precedes 12 of 61 UGA-ending genes but 60 of 101 UAA-ending genes.

**Limitations.** Expression timing was not measured, so the split between gene sets could instead reflect expression level or codon avoidance. Two RNA polymerase genes expected in the putatively late, UAA-ending set actually end at UGA.

- **Data:** ENA metagenome assembly; IMG/VR viral contigs; Giant-virus genome collection
- **Inputs:** Genes were annotated on 64 scaffolds of ERZ19027649. The four other groups, identified among about 12 million viral and plasmid records, consist of IMG/VR contigs (≥5 kb, ≤22% GC) that contain both gene classes. They come from Lake Lanier A (JGI 3300023184), Lake Lanier B (3300023179), a freshwater lake (3300032092) and Narragansett Bay (3300040751, 3300040806, 3300040815). Lake Lanier B includes a bin from a published giant-virus collection [16].
- **Method:** The four virion genes were identified by similarity to proteins of African swine fever virus, which was also used for a post hoc comparison of timing in six genes [17][18]. AAAAATGA was found by an exploratory k-mer search of the 14 long scaffolds. It was counted 20–100 nucleotides and TATTT 5–40 nucleotides upstream of start codons, and the two sets were compared by Fisher’s exact test. In the four other groups, a custom program predicted UAA-rich genes (at least 100 codons, four UAA and 3% UAA) and UAA-free genes (at least 150 codons). The AAAATTG core was learned in one group and counted in another, within 120 nucleotides of the start codon, with one-sided *P* values from 10,000 within-contig label shuffles. The test of the full Mimivirus motif (AAAATTGA) and the replication test for TATTT (on 23 scaffolds selected by coverage plus four unrelated ones) were preset.
- **Outputs:** Functional classes and upstream motif counts for each gene set, and an odds ratio and *P* value for each of the other contig groups.

## Validation

_None._

## Follow-ups

*If a giant virus switches from its ciliate host’s genetic code to its own…*

### Q1. Does the viral code first take hold in a zone around the virus’s replication factory?

Cells normally separate different genetic codes with membranes, as in mitochondria, but a virus might run two codes in one cytosol. An artificial membraneless organelle in eukaryotic cells reassigned a stop codon only in selected mRNAs [19], and Mimivirus in amoebae forms a translation zone around its factory [20]. If the lake virus concentrates suitable tRNAs and release factors in such a zone, UAA and UGA could swap roles locally. An answer could show whether the virus makes capsids without truncating host and replication proteins.

### Q2. Does the code switch make the host destroy its own mRNAs as defective?

Viruses compete with their hosts for ribosomes, and redefining one codon could eliminate rival mRNAs. Vaccinia virus hastens mRNA turnover with a decapping enzyme [21], and the lake virus might achieve the same through nonsense-mediated decay, which destroys misspliced mRNAs with premature stops [22] in the ciliate *Paramecium*. A cell-wide switch would turn UAA glutamine codons into such stops, exposing spliced host mRNAs to decay but sparing late viral ones. The answer might reveal whether host quality control helps move infection from replication to virion assembly.

## Data sources

### D1. Lake metagenome assembly

Public assembly of a northeastern German lake-water metagenome containing the giant-virus records

- [ERZ19027649](https://www.ebi.ac.uk/ena/browser/view/ERZ19027649)
- [SAMEA9560614](https://www.ncbi.nlm.nih.gov/biosample/SAMEA9560614)
- [PRJEB47226](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB47226)

### D2. Lake Erie metagenome runs

Lake Erie DNA runs, one containing a contig spanning a junction between the gene sets

- [SRR31534994](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31534994)
- [SRR35818773](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35818773)

### D3. Other runs

Public lake DNA and RNA runs containing sequence of both gene sets

- [SRR35818774](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35818774)
- [SRR31514748](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31514748)
- [SRR31514756](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31514756)
- [SRR11646531](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11646531)
- [SRR11638223](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11638223)
- [ERR5954472](https://www.ebi.ac.uk/ena/browser/view/ERR5954472)
- [ERR2848562](https://www.ebi.ac.uk/ena/browser/view/ERR2848562)
- [ERR4869755](https://www.ebi.ac.uk/ena/browser/view/ERR4869755)
- [ERR5954407](https://www.ebi.ac.uk/ena/browser/view/ERR5954407)
- [SRR5204421](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5204421)
- [SRR5204556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5204556)
- [ERR11455879](https://www.ebi.ac.uk/ena/browser/view/ERR11455879)
- [ERR11454042](https://www.ebi.ac.uk/ena/browser/view/ERR11454042)
- [ERR11444757](https://www.ebi.ac.uk/ena/browser/view/ERR11444757)
- [ERR11443357](https://www.ebi.ac.uk/ena/browser/view/ERR11443357)
- [ERR3687821](https://www.ebi.ac.uk/ena/browser/view/ERR3687821)
- [ERR3687822](https://www.ebi.ac.uk/ena/browser/view/ERR3687822)
- [ERR13340290](https://www.ebi.ac.uk/ena/browser/view/ERR13340290)
- [ERR13340291](https://www.ebi.ac.uk/ena/browser/view/ERR13340291)
- [ERR13340669](https://www.ebi.ac.uk/ena/browser/view/ERR13340669)

### D4. Nested-code contig groups

IMG/VR giant-virus contigs from lake and bay samples with nested stop-codon codes, and a single-code control (IMGVR_UViG_3300021341_000030)

- [GVMAG-M-3300023179-109](https://www.ncbi.nlm.nih.gov/nuccore/GVMAG-M-3300023179-109)
- [3300023179](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023179)
- [3300032092](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300032092)
- [3300040751](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300040751)
- [3300040806](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300040806)
- [3300040815](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300040815)
- [3300023184](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023184)

### D5. Rfam tRNA models

Covariance models used to search the records for tRNA genes

- [RF00005](https://rfam.org/family/RF00005)
- [RF01852](https://rfam.org/family/RF01852)

## References

1. Jeudy et al. 2012, PLoS Genetics. “Translation in Giant Viruses: A Unique Mixture of Bacterial and Eukaryotic Termination Schemes.” The Mimivirus release factor gene needed a UGA readthrough and a frameshift. [Link](https://doi.org/10.1371/journal.pgen.1003122)
2. Vasquez et al. 2026, Nature Microbiology. “Genomic catalogue of giant viruses reveals expanded diversity and functional potential.” Of 8,508 giant-virus genomes, 1,342 (16%) were annotated better by a code-aware gene caller, one code per genome; one Imitervirales genome fits the ciliate code. [Link](https://doi.org/10.1038/s41564-026-02435-y)
3. Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” A screen of IMG/VR inferred UAA and UAG as glutamine in 17 giant-virus genomes (IMGVR_UViG_3300021341_000030 among them), and UAG alone in 11, ten from Ace Lake, and proposed host adaptation. [Link](https://doi.org/10.3929/ethz-b-000706553)
4. Borges et al. 2022, Nature Microbiology. “Widespread stop-codon recoding in bacteriophages may regulate translation of lytic genes.” Stop codon recoding is widespread across diverse phage lineages and may regulate translation of late-stage and lytic genes. [Link](https://doi.org/10.1038/s41564-022-01128-6)
5. Pfennig et al. 2022, bioRxiv. “Annotation of Phage Genomes with Multiple Genetic Codes.” Using the Mgcod tool on human gut metagenomic contigs, blocks with standard or opal/amber-reassigned codes were found in phage genomes, with early genes often yielding near-identical proteins under either code. [Link](https://doi.org/10.1101/2022.06.29.495998)
6. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening bacterial and archaeal genomes, Codetta inferred one decoding per codon per genome; spurious stop reassignments traced to contaminating contigs. [Link](https://doi.org/10.7554/elife.71402)
7. Zhang et al. 2026, bioRxiv. “Genome-resolved biogeography reveals multidimensional structuring of freshwater giant viruses across global deep lakes.” Metagenomes from deep lakes on five continents yielded giant virus genomes, mostly new species, showing cosmopolitan and restricted lineages and consistent epilimnion–hypolimnion partitioning. [Link](https://doi.org/10.64898/2026.08.06.743156)
8. Swart et al. 2016, Cell. “Genetic Codes with No Dedicated Stop Codon: Context-Dependent Translation Termination.” Transcriptome screens and ribosome profiling of ciliates found *Condylostoma magnum* translating all 64 codons, reading UAA/UAG as glutamine, with termination apparently specified by proximity to transcript ends. [Link](https://doi.org/10.1016/j.cell.2016.06.020)
9. Gaïa et al. 2026, bioRxiv (version 4). “Closest relatives of poxviruses replicate in the digestive system of humans and animals worldwide.” Eukaryotic homologs of core genes suggested that egoviruses, the closest relatives of poxviruses, primarily infect gut ciliates (Trichostomatia) and parabasalids. [Link](https://doi.org/10.1101/2024.03.23.586382)
10. Ivanova et al. 2014, Science. “Stop codon reassignments in the wild.” Metagenomic scanning of over 1700 environmental samples found opal and amber stop codon reassignments in phages, indicating phages can infect hosts using a different genetic code. [Link](https://doi.org/10.1126/science.1250691)
11. Lukeš et al. 2025, Current Biology. “Natural and artificial variations of the standard genetic code.” This review surveyed natural and artificial variations of the standard genetic code. [Link](https://doi.org/10.1016/j.cub.2025.09.071)
12. Oliveira et al. 2018, Frontiers in Microbiology. “Putative Promoter Motif Analyses Reinforce the Evolutionary Relationships Among Faustoviruses, Kaumoebavirus, and Asfarvirus.” [Link](https://doi.org/10.3389/fmicb.2018.01041)
13. Moniruzzaman et al. 2018, Frontiers in Microbiology. “Infection by a Giant Virus (AaV) Induces Widespread Physiological Reprogramming in *Aureococcus anophagefferens* CCMP1984 – A Harmful Bloom Algae.” Transcriptomics of *Aureococcus anophagefferens* infected by AaV identified the octamer AAAAATGA upstream of 47.5% of early-expressed viral genes, proposing it as AaV’s early promoter motif. [Link](https://doi.org/10.3389/fmicb.2018.00752)
14. Suhre et al. 2005, Proceedings of the National Academy of Sciences. “Mimivirus gene promoters exhibit an unprecedented conservation among all eukaryotes.” [Link](https://doi.org/10.1073/pnas.0506465102)
15. Legendre et al. 2010, Genome Research. “mRNA deep sequencing reveals 75 new genes and a complex transcriptional landscape in Mimivirus.” [Link](https://doi.org/10.1101/gr.102582.109)
16. Schulz et al. 2020, Nature. “Giant virus diversity and host interactions through global metagenomics.” Reconstructed giant virus metagenome-assembled genomes from public metagenomes, expanding NCLDV phylogenetic diversity elevenfold and making the genomes publicly available. [Link](https://doi.org/10.1038/s41586-020-1957-x)
17. Cackett et al. 2020, Journal of Virology. “The African Swine Fever Virus Transcriptome.” [Link](https://doi.org/10.1128/JVI.00119-20)
18. Bosch-Camós et al. 2021, Vaccines. “Identification of Promiscuous African Swine Fever Virus T-Cell Determinants Using a Multiple Technical Approach.” [Link](https://doi.org/10.3390/vaccines9010029)
19. Reinkemeier et al. 2019, Science. “Designer membraneless organelles enable codon reassignment of selected mRNAs in eukaryotes.” An artificial membraneless organelle in eukaryotic cells recruited an RNA-targeting system, stop codon suppression machinery, and ribosomes, reassigning one codon only in the chosen mRNA. [Link](https://doi.org/10.1126/science.aaw2644)
20. Zhang et al. 2026, Nature Microbiology. “A giant virus forms a specialized subcellular environment within its amoeba host for efficient translation.” In infected amoebae, Mimivirus mRNAs and newly made proteins localized to the factory’s periphery, and frequently used codons had better tRNA access in viral than in amoeba mRNAs. [Link](https://doi.org/10.1038/s41564-025-02234-x)
21. Parrish et al. 2007, Proceedings of the National Academy of Sciences. “Vaccinia virus D10 protein has mRNA decapping activity, providing a mechanism for control of host and viral gene expression.” Purified vaccinia virus D10 protein removed RNA caps, and faster mRNA turnover was proposed to help eliminate competing host mRNAs and allow stage-specific viral protein synthesis. [Link](https://doi.org/10.1073/pnas.0611685104)
22. Bondarenko and Gelfand 2016, PLoS ONE. “Evolution of the Exon-Intron Structure in Ciliate Genomes.” In five ciliate genera, introns with lengths divisible by three often contained in-frame stops, which in *Paramecium* were known to trigger nonsense-mediated decay of misspliced mRNAs. [Link](https://doi.org/10.1371/journal.pone.0161476)

## Related conjectures

- [48. SR1 bacteria with a variant genetic code may carry genes that their bacterial hosts translate](../../01-genetic-codes/048-standard-code-like-genes-in-sr1-bacteria/conjecture.md)
- [118. Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon](../../01-genetic-codes/118-stop-codon-plus-one-nucleotide/conjecture.md)
- [191. Some inovirus-like phages may use their own tRNA to read a serine codon as glycine](../../01-genetic-codes/191-sense-codon-reassignment-in-phages/conjecture.md)
- [132. Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine](../../01-genetic-codes/132-an-isoleucine-codon-at-leucine-sites/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A freshwater giant virus may use two genetic codes with mutually exclusive stop codons (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/182

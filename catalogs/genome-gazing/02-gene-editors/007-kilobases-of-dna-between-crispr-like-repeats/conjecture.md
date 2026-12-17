---
id: 7
title: "CRISPR-like arrays in diverse microbes may capture whole foreign genes"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "RNA-guided systems", "Horizontal transfer", "Soil", "CRISPR", "Horizontal gene transfer", "Gene transfer", "Microbial genomics", "Mobile genetic elements", "CRISPR arrays", "Candidate phyla radiation", "One Patescibacteria (CPR) genome bin from a decaying-wood metagenome", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [140, 77, 110, 108]
version: 8
released_at: "2026-12-17T16:18:43Z"
source: "https://conjectures.claude.com/genome-gazing/7"
---

# 7. CRISPR-like arrays in diverse microbes may capture whole foreign genes

## Teaser

The array contains five DNA segments long enough to carry whole genes, and one segment is identical to part of another bacterium’s mobile element.

## Significance if true

Many bacteria defend themselves against foreign DNA by storing fragments of it between the repeats of a CRISPR array. These fragments, called spacers, are normally far too short to contain a gene. If the conjecture is correct, a CRISPR-like array in a bacterium from decaying wood would instead hold foreign fragments long enough to carry whole genes. Other bacteria and methanogens (methane-producing archaea) also have arrays with long inserts, although they may not all capture genes by the same route. Loci that resemble defense systems could thus be entry points for horizontal gene transfer. If Cas1 and Cas2 prove to insert these long pieces, they could serve as a tool for adding whole genes to a genome.

## Summary

A typical CRISPR spacer is 30–40 bp of viral or plasmid DNA [1][2]. Once integrated at one end of an array [2] by the proteins Cas1 and Cas2 [3][4][5][6], the spacer directs immunity against matching DNA or RNA [7]. Most Patescibacteria (bacteria of the candidate phyla radiation) lack this defense [8], although some use it against phages [9]. Long reads from a decaying-wood metagenome now show an unusual array on one contig assigned to a small Patescibacteria genome. The array resembles a CRISPR locus, with six identical repeats beside *cas1* and a putative *cas2*. In place of spacers, however, it has five DNA segments of 1.4–10.9 kb, long enough to carry whole genes. One segment is identical at all 2,180 nucleotides to part of another bacterium’s mobile element. Sequence assemblies from other bacteria and methanogens reveal a second system, with long spacers beside three clades of *cas1-cas2* genes. In this system’s arrays with at least four repeats, 770 of 772 spacers exceed 100 nucleotides. Such long spacers often contain whole genes, including one predicted to protect cells from a viral toxin. These arrays show signs of growth at one end, as expected if Cas1-Cas2 builds them. In the decaying-wood array, by contrast, the segment that should be oldest is still identical to the copy in the other bacterium, which fits either entry by recombination or a young array. CRISPR-like arrays may thus capture whole foreign genes, possibly by more than one route.

![A typical CRISPR array with short viral spacers is compared with a Patescibacteria array of five long segments that may hold foreign genes, one identical to part of another bacterium’s mobile element, above bars showing that segment genes have nearest hits outside Patescibacteria more often than flanking genes do and that long reads support only the assembled order.](figures/figure.svg)

**Fig. 1.** A CRISPR-like array in a Patescibacteria genome may contain foreign genes. (a) A typical array stores short spacers (30–40 bp) that direct antiviral immunity, whereas the Patescibacteria array carries five long segments (DNA between identical repeats, 1.4–10.9 kb). Segment 5 exactly matches part of another bacterium’s mobile element in the same sample, although the direction of transfer is unresolved. Solid lines mark observed features, and dashed lines mark proposed ones. Segment sizes and genes (orange) are illustrative. (b) Among genes with a database hit, the nearest hit lies outside Patescibacteria for 15 of 17 segment genes, compared with 1 of 20 control genes flanking the array. This contrast is weak evidence of foreign origin. (c) At each of the six repeats, 25–37 spanning long reads support the assembled order, whereas none support the 30 other pairings of sequences bordering the repeats. These other pairings control for misassembly.

## Outcome

**Being tested**

## Evidence

### E1. The sequence of one contig assigned to Patescibacteria shows a CRISPR-like array with kilobase-scale DNA segments in place of spacers.

The contig, binned from a decaying-wood metagenome, carries six identical 36-bp direct repeats beside *cas1* and a putative *cas2*. This arrangement resembles a CRISPR locus, and the encoded Cas1 retains its catalytic residues. However, the five segments between the repeats are far longer than spacers: they measure 1.4–10.9 kb (Fig. 1a), whereas an ordinary CRISPR array on the same contig, near a second annotated *cas1*, has spacers of 31–32 bp. Long inserts of about 2 kb [10] and 899 bp [11] are known from CRISPR arrays of the archaeon *Sulfolobus*, but each occurs alone, unlike the five consecutive segments of the Patescibacteria array. Other genomes were searched both for the repeat itself and for the same layout of repeats and long segments. The exact repeat was not found in any other array among 2,382 genomes from the same order of Patescibacteria. The layout, however, did recur, with segments of about 0.14–12 kb. Depending on the search method, it was found in 12 genomes of this order or in 9 genomes from two phyla, the decaying-wood genome included. Outside Patescibacteria, multiple long inserts occurred at 54 of 91 loci in one Cas1 clade, compared with 0 of 140 in its sister clade. Related arrays thus exist beyond this one genome.

**Limitations.** The segments could have entered by recombination rather than through Cas1–Cas2. The array is not a confirmed CRISPR locus (weak Cas2 assignment, no leader shown, Cas1 untested), so its repeats could instead be attachment sites.

- **Data:** Binned CPR genome (D1); GTDB release R232 (D4); Pfam and TIGRFAM profiles
- **Inputs:** The Patescibacteria contig JBBCGK010000001.1 (GCA_037200965.1) and the corresponding contig in a co-assembly of four decaying-wood samples (JBBCBH010010897.1, 960,259 bp, GCA_037975565.1). Genome Taxonomy Database (GTDB) release R232, including 2,382 representative genomes of the order Phycocordibacterales. Pfam profiles Cas_Cas1 and Cas2, and TIGRFAM profile TIGR00287.
- **Method:** The array was found in an exploratory search of genomes. Its repeats were sought on both strands of a 64-kb window, with eight mismatches allowed. Predicted proteins were scored against the Pfam and TIGRFAM profiles, and the catalytic residues of Cas1 (E181, H241, D253, and E256) were compared across 28 Cas1 sequences. The 2,382 genomes were searched with a 23-bp repeat pattern. Related arrays were sought by two methods, one based on a shared repeat pattern and the other on proximity to genes for similar Cas1 proteins.
- **Outputs:** Number of repeats, lengths and order of the segments, neighboring *cas* genes, and spacer lengths in the ordinary array. Number of genomes with related arrays.

### E2. Long reads from the decaying-wood metagenome confirm that the repeats and segments lie in the assembled order.

To test whether the Patescibacteria array is an assembly artifact, which can arise when an assembler joins unrelated sequences that share a repeat, long reads were mapped across all six repeats. Each read comes from a single DNA molecule and so shows which two sequences actually border a repeat. At each repeat, 25–37 reads supported the assembled order, whereas none supported a different pairing of segments (Fig. 1c). Each of the five segments was also spanned from end to end by 9–29 reads. Misassembly at the repeats is therefore unlikely.

**Limitations.** Correct assembly of one contig does not show that Cas1–Cas2 integrated the segments. The segment that should be oldest, because CRISPR arrays grow from one end [3], remains identical to a copy in another bacterium.

- **Data:** Metagenome sequencing run (D3); Binned CPR genome (D1)
- **Inputs:** Long reads from the decaying-wood metagenome (sequencing run SRR28211700) and the Patescibacteria contig JBBCGK010000001.1. For the survey, 9,257 Patescibacteria genomes.
- **Method:** A read was counted as supporting the assembled order if it exactly matched the 84 bp covering a repeat and the sequences on either side. The reads were also searched for alternative structures, namely all 30 other pairings of these sequences, junctions lacking a repeat, and missing segments.
- **Outputs:** Numbers of reads that support the assembled order or a different pairing at each repeat, span a whole segment, or show gain or loss of a segment.

### E3. Sequence searches match one segment exactly to part of another bacterium’s mobile element and give weak evidence that other segments are foreign.

One segment of the Patescibacteria array was identical at all 2,180 nucleotides to part of a mobile element in another bacterium from the same sample (Figs. 1a, 2a). Long reads supported both copies, so the match is unlikely to be an assembly error. Five reads from a close relative of that bacterium lack the element and the segment, so the element’s insertion site is variable and the bacterium itself need not be the source. Nevertheless, the borders of this shared segment are consistent with its having come from the element. In the array, a repeat truncates a gene at each border, whereas in the element both genes continue uninterrupted by a repeat, as do their homologs in a third genome (Bacteroidota, GCA_040384965.1; Fig. 2a). The segment thus matches only a fragment of the element, and this fragment lacks terminal inverted repeats, so the array is less likely to have formed by insertion of whole elements, such as tandem casposons (Cas1-encoding transposons) [12][13][14]. More broadly, many genes in the segments appeared foreign in database searches: of the 17 with a hit, 15 had their nearest hit outside Patescibacteria, compared with 1 of 20 genes flanking the array (Fig. 1b). This contrast narrowed but persisted in a second count, which used the Genome Taxonomy Database alone. The contrast also held across five arrays with long segments (54 of 62 segment genes vs. 4 of 101 flanking genes; Fig. 2b). Foreign DNA may therefore extend beyond the shared segment.

![A band joins 2,180 identical nucleotides in a Patescibacteria array and a mobile element, in which both border genes run past the match like their Bacteroidota homologs, beside bars where 87% of segment genes and 4% of flanking genes appear foreign.](figures/ev-origin-chart.svg)

**Fig. 2.** One segment (DNA between repeats) of a CRISPR-like Patescibacteria array exactly matches part of another bacterium’s mobile element, and weak evidence suggests that other segments are foreign. (a) Repeats truncate the segment’s border genes, whereas the element’s copies and their Bacteroidota homologs continue, suggesting but not proving transfer from the element. Gene sizes and orientations are arbitrary. (b) Across five arrays, among genes with a database hit, the nearest hit lies outside Patescibacteria for 54 of 62 segment genes and 4 of 101 genes flanking the arrays. The flanking genes partly control for poor database sampling of Patescibacteria.

**Limitations.** The shared segment could instead have moved from the Patescibacteria genome into the other bacterium. Sequence composition did not indicate a foreign origin, with all five segments falling within the Patescibacteria genome’s GC range.

- **Data:** Co-assembly contigs (D2); IMG/VR (D5); GTDB release R232 (D4)
- **Inputs:** Contig JBBCBH010010880.1 of the other bacterium (4,003,360 bp, co-assembly GCA_037975565.1). For the first count, the 17 segment genes and 20 flanking genes with a hit to another genome in GTDB R232 or IMG/VR. For the second count, 19 segment proteins and 24 flanking proteins, searched against GTDB R232 alone (all 199,923 representative genomes). For the separate search, 10,944 representative Patescibacteria genomes and one genome from each family outside Patescibacteria.
- **Method:** Possible sources were identified by exact matches to proteins encoded in the segments. The nucleotide sequence of the shared segment was then aligned with the other bacterium’s contig, and its borders there were inspected for the array’s repeat and for terminal inverted repeats. For each gene, the nearest database hit of its protein was scored as inside or outside Patescibacteria. The test of the direction of transfer was specified in advance, whereas the comparison with the Bacteroidota genome was exploratory.
- **Outputs:** Location and borders of the shared segment in the other bacterium. Fraction of nearest hits that lie outside Patescibacteria, for segment genes and for flanking genes.

### E4. Sequence assemblies from other bacteria and methanogens reveal a second system, whose arrays have unusually long spacers and show signs of growth at one end.

A search of selected public sequence assemblies found 166 CRISPR-like arrays beside three clades of *cas1-cas2* genes, two from bacteria and one from methanogens. In arrays with at least four repeats, 770 of 772 spacers exceeded 100 nucleotides, a length reached by under 1% of spacers in the clades’ closest relatives (Fig. 3a). Ordinary arrays grow at one end, beside a sequence called the leader, so repeats far from the leader should be older and carry more mutations. Among long-spacer arrays with at least five repeats, 56 showed this pattern and only 3 showed the reverse (ties excluded; Fig. 3b). The repeats had also diverged in step with the neighboring Cas1, a finding that links the two. No genes for effectors (proteins that recognize invaders) were detected near *cas1-cas2* at any of 102 loci, yet both *cas1* and *cas2* remained under purifying selection, which removes harmful mutations. Together, these findings suggest that Cas1-Cas2 may build the arrays by adding long DNA at the leader end. In the decaying-wood Patescibacteria array, by contrast, the segment that should be oldest is still identical to a copy in another bacterium, and the reads revealed no gain or loss of segments. This array’s segments could therefore have entered by recombination, although a young or recently transferred array would look the same. The two systems may thus capture genes differently, but neither route has been tested experimentally.

![Bars set between repeats show median spacer lengths of 367 to 685 nucleotides in three clades against 60 or less for nearly all spacers of their closest relatives, and two columns under a drawn array show 56 arrays with more mutated repeats in the half far from the leader against 3 with the reverse.](figures/ev-spacers-chart.svg)

**Fig. 3.** CRISPR-like arrays beside three *cas1-cas2* clades have unusually long spacers and appear to grow at the end adjoining the leader sequence. (a) The clades’ median spacer lengths range from 367 to 685 nucleotides (nt), whereas 1,992 of 2,007 spacers in their closest relatives by Cas1 sequence (control) measure 60 nt or less. (b) Spacer insertion beside the leader would leave distant repeats older and more mutated, as the illustrative array shows. Among arrays with at least five repeats, 56 have more mutated repeats in the half far from the leader, and 3 have more mutated repeats in the near half.

**Limitations.** Recombination or another enzyme, rather than Cas1-Cas2, could have inserted the long spacers: a tyrosine integrase gene lay near 39 of 56 methanogen arrays. Some arrays could be inactive relics, because *cas1* or *cas2* was disrupted beside 40 of 90 long-spacer arrays in two methanogen species.

- **Data:** Long-spacer arrays (D6)
- **Inputs:** The 166 arrays came from 157 samples in ENA, NCBI, and JGI, at loci drawn from a published protein survey [15]. Effector genes were sought at 102 loci, and disrupted *cas* genes beside 90 arrays of *Methanocatella smithii* and *M. intestini*. The closest relatives were the 60 groups of Cas1 sequences nearest to each clade. Raw reads came from 1,091 sequencing runs and from a held-out set of 1,624 short-read and 455 long-read runs.
- **Method:** Effector genes were sought within 4.5 kb of *cas1-cas2*, and dN/dS was estimated for each gene and clade. A custom program searched 1,920 selected sequence windows for three or more direct repeats that had at most two mismatches and began within 600 nt of *cas1-cas2*. An array beside a control gene was counted as long if every spacer reached 90 nt. Repeat decay was compared between the two halves of each array. Raw reads were searched for rare inserts in a separate catalog of long-spacer arrays from 85 Cas1 groups.
- **Outputs:** Spacer lengths and the half with more repeat decay were recorded for each array, and the sequence identity of repeats and of Cas1 proteins was recorded between loci.

### E5. DNA and RNA sequences show that long inserts in CRISPR arrays often contain whole genes and that some of these genes are transcribed.

Long CRISPR inserts often contain whole genes. Among gut bacterial inserts traced to other genomes, 37 of 62 contained at least one whole gene, compared with 15 for random fragments of the same length, although fewer than a third of these inserts lay in arrays found beside *cas1*. For example, an immunity gene was captured whole from two viruses that infect methane-producing microbes (in other viruses, it was occasionally cut). This gene is predicted to protect cells from a toxin that the virus carries. A repressor gene, predicted to keep a bacterial virus dormant, was also captured whole several times, but all of these inserts came from one study. An insert of 13.5 kb lay first behind the leader of a soil Patescibacteria array, as expected if Cas1-Cas2 added it, and contained seven whole genes, most of them predicted to encode cell-surface proteins or sugar-processing enzymes. Some inserted genes are also transcribed: in the cultured microbe *Methanocatella smithii*, 7 of 11 matched or exceeded a typical gene’s RNA level.

**Limitations.** These data do not show that the CRISPR proteins Cas1-Cas2 inserted the genes, or that the genes yield proteins or protect cells. Most stored immunity genes were intact, but they were disrupted about as often as the toxin gene fragments beside them and showed little sign of being maintained by selection.

- **Data:** Metagenomes and RNA for whole-gene inserts (D7); GTDB release R232 (D4)
- **Inputs:** Inserts came from genome assemblies and raw reads, including 116 primate gut metagenomes (PRJNA1158499) and 132 Patescibacteria repeat loci (80 beside *cas1*), mostly from soil (ERP194922). Source DNA included viral genomes (the repressor’s phage from SRR31068200) and GTDB genomes. RNA (SRP004631) came from four cultured *M. smithii* strains, including the deeply sequenced type strain ATCC 35061.
- **Method:** Inserts were aligned to source DNA, and those traced end to end were compared with length-matched random fragments for whole genes. Distinct insert ends were mapped onto viral genomes and scored as inside or beside genes. Controls were neighboring windows for the immunity gene and the rest of the phage for the repressor, which was identified by position and protein family (Pfam). Patescibacteria inserts were measured in assemblies and nanopore reads. RNA levels of inserted genes were compared with that of the median gene.
- **Outputs:** Lengths, sources, and whole genes were recorded for inserts, and insert ends were counted inside and beside viral genes. Relative RNA levels were recorded for 11 inserted genes.

## Validation

_None._

## Follow-ups

*If a CRISPR-like array in a Patescibacteria genome contains foreign genes in place of spacers…*

### Q1. Does the array’s Cas1 escape the spacer length limit by handling DNA like a transposase?

CRISPR memory is thought to have evolved from transposition, and that transition may be reversible. In *Escherichia coli*, Cas1–Cas2 forms a ruler that sets spacer length [16], whereas a Cas1-related *Methanosarcina mazei* transposase binds and inserts transposon ends [17] in vitro. If the array’s Cas1 inserted the segments, altered Cas2 contacts may let it grip both ends of each segment while the middle loops out. Outside Patescibacteria, sister Cas1 clades with and without similar arrays could reveal what turns immune memory into gene capture.

### Q2. Do such arrays collect DNA from host cells, recording the microbes that Patescibacteria live on?

Patescibacteria are a vast group thought to depend on other microbes, yet few of their hosts are known. One member, *Vampirococcus lugosii*, absorbs its host’s cytoplasm [18], and others, cultivated Saccharibacteria, naturally take up DNA [19]. The arrays may therefore mainly collect DNA from hosts and their mobile elements, much as symbiotic DPANN archaea appear to have exchanged genes with their hosts [20]. If segments accumulate in order, as spacers do, their sources could reveal a lineage’s present and past hosts.

## Data sources

### D1. Binned CPR genome

Patescibacteria genome bin from a decaying-wood metagenome carrying the repeat-segment locus

- [GCA_037200965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037200965.1/)
- [JBBCGK010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/JBBCGK010000001.1)

### D2. Co-assembly contigs

Co-assembly of four deadwood samples holding the locus contig and the co-occurring bacterium’s 4.0-Mb contig with the shared segment

- [GCA_037975565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037975565.1/)
- [JBBCBH010010897.1](https://www.ncbi.nlm.nih.gov/nuccore/JBBCBH010010897.1)
- [JBBCBH010010880.1](https://www.ncbi.nlm.nih.gov/nuccore/JBBCBH010010880.1)

### D3. Metagenome sequencing run

Reads of the source metagenome spanning each repeat of the locus (Richy et al. 2024, Environmental Microbiome, doi:10.1186/s40793-024-00639-5)

- [SRR28211700](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28211700)

### D4. GTDB release R232

Genome Taxonomy Database representatives used for nearest-hit taxonomy and repeat searches

### D5. IMG/VR

Viral genome database searched for segment gene hits

### D6. Long-spacer arrays

Arrays drawn from 157 samples in ENA, NCBI, and JGI

### D7. Metagenomes and RNA for whole-gene inserts

Primate gut and soil metagenomes and RNA of cultured *Methanocatella smithii*

- [PRJNA1158499](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1158499)
- [ERP194922](https://www.ebi.ac.uk/ena/browser/view/ERP194922)
- [SRP004631](https://www.ncbi.nlm.nih.gov/sra/?term=SRP004631)

## References

1. Makarova et al. 2011, Biology Direct. “Unification of Cas protein families and a simple scenario for the origin and evolution of CRISPR-Cas systems.” Described CRISPR-Cas adaptation as integration of roughly 30-bp protospacers from viruses or plasmids, selected via 3–4-nt adjacent PAMs, within a Cas protein family reclassification. [Link](https://doi.org/10.1186/1745-6150-6-38)
2. Koonin & Makarova 2019, Philosophical Transactions of the Royal Society B. “Origins and evolution of CRISPR-Cas systems.” Spacers were described as typically 30–40 bp, and ancestral CRISPR repeats and leaders were proposed to derive from casposon terminal inverted repeats or duplicated target sites. [Link](https://doi.org/10.1098/rstb.2018.0087)
3. Hickman & Dyda 2014, Mobile DNA. “CRISPR-Cas immunity and mobile DNA: a new superfamily of DNA transposons encoding a Cas1 endonuclease.” Argued that casposon Cas1 likely acts as a transposase with relaxed target specificity, contrasting site-specific integration of typically 32–38-bp CRISPR spacers; family 2 TSDs converged on 14 bp. [Link](https://doi.org/10.1186/1759-8753-5-23)
4. Hille et al. 2026, Nucleic Acids Research. “Insights into spacer acquisition of the type V-A CRISPR–Cas system of *Francisella novicida* U112.” In *Francisella novicida* type V-A, Cas2 D7N nearly abolished full-site spacer integration in vitro, in contrast to substitutions at E9 of *E. coli* Cas2, which had no effect in other studies. [Link](https://doi.org/10.1093/nar/gkag276)
5. Wang et al. 2015, Cell. “Structural and Mechanistic Basis of PAM-Dependent Spacer Acquisition in CRISPR-Cas Systems.” Cas1-Cas2 structures with dual-forked DNA showed a 23-bp duplex ruler and PAM-specific cleavage 5 nt from the boundary, generating a 33-nt spacer intermediate. [Link](https://doi.org/10.1016/j.cell.2015.10.008)
6. Xiao et al. 2017, Nature. “How type II CRISPR–Cas establish immunity through Cas1–Cas2-mediated spacer integration.” The study examined how type II CRISPR–Cas systems establish immunity through spacer integration mediated by the Cas1-Cas2 complex. [Link](https://doi.org/10.1038/nature24020)
7. Garrett et al. 2011, Biochemical Society Transactions. “CRISPR-based immune systems of the Sulfolobales: complexity and diversity.” Reviewed the complexity and diversity of DNA- and RNA-targeting CRISPR immune systems in *Sulfolobus*, including spacer transcription signals and protospacer targeting stringency. [Link](https://doi.org/10.1042/bst0390051)
8. Burstein et al. 2016, Nature Communications. “Major bacterial lineages are essentially devoid of CRISPR-Cas viral defence systems.” CRISPR-Cas occurred in only 1.4% of high-quality genomes from CPR-dominated lineages, and two of nine arrays found there carried self-targeting spacers, including one matching 16S rRNA. [Link](https://doi.org/10.1038/ncomms10613)
9. Chen et al. 2019, Frontiers in Microbiology. “Candidate Phyla Radiation Roizmanbacteria From Hot Springs Have Novel and Unexpectedly Abundant CRISPR-Cas Systems.” Hot-spring *Roizmanbacteria* genomes frequently encoded CasY, type I-B, and III-A CRISPR-Cas systems whose spacers targeted newly identified phage, including a fragmented CasY with self-targeting spacers. [Link](https://doi.org/10.3389/fmicb.2019.00928)
10. Jaubert et al. 2013, Open Biology. “Genomics and genetics of *Sulfolobus islandicus* LAL14/1, a model hyperthermophilic archaeon.” In *Sulfolobus islandicus* LAL14/1, an approximately 2-kb pING1-like plasmid segment sat between two identical CRISPR_2 repeats, resembling an unusually large spacer. [Link](https://doi.org/10.1098/rsob.130010)
11. Garrett et al. 2015, Life. “CRISPR-Cas Adaptive Immune Systems of the Sulfolobales: Unravelling Their Complexity and Diversity.” Reviewed CRISPR-Cas adaptive immune systems of the Sulfolobales and noted an 899-bp fragment partially matching a pNOB8-like conjugative plasmid between two repeats of locus F in *S. solfataricus*. [Link](https://doi.org/10.3390/life5010783)
12. Krupovic et al. 2014, BMC Biology. “Casposons: a new superfamily of self-synthesizing DNA transposons at the origin of prokaryotic CRISPR-Cas immunity.” Identified casposons, kilobase-scale (about 6–20 kb) archaeal and bacterial self-synthesizing transposons encoding Cas1 and PolB, with Cas1 predicted to mediate integration. [Link](https://doi.org/10.1186/1741-7007-12-36)
13. Krupovic et al. 2016, Genome Biology and Evolution. “Recent Mobility of Casposons, Self-Synthesizing Transposons at the Origin of the CRISPR-Cas Immunity.” In several *Methanosarcina* genomes, two casposons lay in tandem, separated only by a shared target-site duplication. [Link](https://doi.org/10.1093/gbe/evw006)
14. Béguin et al. 2016, Nucleic Acids Research. “Casposon integration shows strong target site preference and recapitulates protospacer integration by CRISPR-Cas systems.” Casposon integration showed strong target-site preference, would in principle allow tandem insertion with target-site repeats between copies, and was likened to CRISPR spacer insertion. [Link](https://doi.org/10.1093/nar/gkw821)
15. Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Deep clustering of 8 billion proteins found about 130,000 clusters associated with CRISPR-like repeats and adaptation modules linked to RNaseH, DNA polymerases, and transmembrane proteins. [Link](https://doi.org/10.1126/science.adi1910)
16. Nuñez et al. 2015, Nature. “Foreign DNA capture during CRISPR–Cas adaptive immunity.” Crystal structures showed *Escherichia coli* Cas1–Cas2 spanning the length of a 33-nucleotide DNA and acting as a molecular ruler. [Link](https://doi.org/10.1038/nature15760)
17. Hickman et al. 2020, eLife. “Casposase structure and the mechanistic link between DNA transposition and spacer acquisition by CRISPR-Cas.” A *Methanosarcina mazei* transposase integrated transposon ends in vitro, and its structure suggested that evolving to bind Cas2 led Cas1 to prefer single spacers over two ends. [Link](https://doi.org/10.7554/elife.50004)
18. Moreira et al. 2021, Nature Communications. “Reductive evolution and unique predatory mode in the CPR bacterium Vampirococcus lugosii.” *Vampirococcus lugosii*, a member of the candidate phyla radiation (Patescibacteria), fed on photosynthetic gammaproteobacteria and fully absorbed their cytoplasmic content. [Link](https://doi.org/10.1038/s41467-021-22762-4)
19. Wang et al. 2023, Cell. “Genetic manipulation of Patescibacteria provides mechanistic insights into microbial dark matter and the epibiotic lifestyle.” Cultivated Saccharibacteria, which are Patescibacteria that grow on host Actinobacteria, showed natural competence. [Link](https://doi.org/10.1016/j.cell.2023.08.017)
20. Dombrowski et al. 2020, Nature Communications. “Undinarchaeota illuminate DPANN phylogeny and the impact of gene transfer on archaeal evolution.” Phylogenomic analyses suggested that DPANN archaea had exchanged core genes with their hosts, sometimes enough for routes of transfer to identify known symbiont–host clades. [Link](https://doi.org/10.1038/s41467-020-17408-w)

## Related conjectures

- [140. Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites](../../02-gene-editors/140-rare-reverse-transcriptasecas1-module/conjecture.md)
- [77. Polintons, DNA viruses of a tunicate, may store antisense gene fragments in CRISPR-like arrays](../../02-gene-editors/077-spacer-arrays-in-tunicate-viruses/conjecture.md)
- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)
- [108. Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes](../../02-gene-editors/108-crispr-like-arrays-in-phage-genes/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). CRISPR-like arrays in diverse microbes may capture whole foreign genes (Version 8). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/7

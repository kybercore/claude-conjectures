---
id: 308
title: "Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Bacteria", "Archaea", "Protists and algae", "RNA editing", "Marine", "RNA editing and modification", "Deaminases", "Ribosomes", "Environmental microbiology", "deamination", "marine sediment", "metatranscriptomics", "Microbes of marine sediments, sewage, and sludge", "Microbes", "Genes and RNA", "RNA reads", "Genomes"]
related: [157, 148, 171, 70]
version: 1
released_at: "2026-12-17T16:22:05Z"
source: "https://conjectures.claude.com/genome-gazing/308"
---

# 308. Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines

## Teaser

Sequencing data from three laboratories contain ribosomal RNA fragments in which most cytidines read as U and 29–46% of adenosines read as G.

## Significance if true

Cells edit their own RNA by deamination, which converts cytidine to uridine or adenosine to inosine, usually at selected sites. If the conjecture is correct, rare RNA fragments in marine sediment would undergo both conversions, at so many sites that the affected part of an mRNA would lose much of its coding information. The same process would act on RNA from bacteria, archaea, and eukaryotes. If this process is enzymatic, RNA editing could cross species boundaries.

## Summary

Among known deaminases, APOBEC3A edits cytidines and TadA edits adenosines, each mainly within specific RNA stem-loops [1][2]. Denser editing occurs at adenosines in animals [3] and at both bases in some protist mitochondria [4][5][6]. Sequencing detects such editing because deaminated cytidines read as U and deaminated adenosines read as G. Reanalysis of marine sediment metatranscriptomes from three laboratories now reveals rare rRNA fragments in which most cytidines read as U. In some of these fragments, 29–46% of adenosines also read as G, compared with a background of 0.4–1.1% in unaffected rRNA (Fig. 1a, b). The two changes are strongly coupled in the five most affected sequencing runs from one Baltic station, where they occur in bacterial, archaeal, and eukaryotic rRNA. Both changes also appear in mRNA from one deep-sea seep and from that Baltic station, and in rRNA from other sediments, sewage, and sludge. One or two unidentified agents may thus deaminate rare RNA fragments from many microbial species in marine sediment, converting most cytidines and sometimes many adenosines (Fig. 1a).

![APOBEC3A and TadA each change one selected base, whereas unidentified agents may turn RNA of marine sediment microbes into a rare fragment in which most C read as U and many A read as G, with bar charts below that show the density and coupling of the changes.](figures/figure.svg)

**Fig. 1.** Rare RNA fragments from marine sediment microbes may be densely deaminated at cytidine and adenosine. (a) Whereas APOBEC3A and TadA deaminate selected sites, mainly in stem-loops, one or two unidentified enzymes or chemicals may deaminate many sites per fragment. Most C read as U, and sometimes many A read as G. Solid lines mark observations, dashed lines mark proposals, and sequences are illustrative. Inosine reads as G but was not assayed. (b) In rRNA reads selected by a short stretch carrying both changes, 81–91% of cytidines outside that stretch read as U and 29–46% of adenosines read as G. In unaffected rRNA (control reads with an unchanged stretch), 0.4–1.1% of adenosines read as G. Lighter bar ends span ranges across four sediment projects. (c) In the five most affected sequencing runs from one Baltic station, multiple A-to-G changes occur in 23% of conserved 16S rRNA stretches in which all six cytidines read as U, compared with 0.01% of control stretches, which retain all six.

## Outcome

_None._

## Evidence

### E1. An assembled metatranscriptome of Barbados seep sediment contains microbial RNA fragments that carry both C-to-U and A-to-G changes.

Some RNA fragments assembled from this deep-sea sediment contained almost no cytidine. The sediment yielded 742 of these C-less fragments after incubation with oxygen but far fewer after anoxic incubation (31) or before incubation (23). Of the 742 fragments, 259 matched bacterial or archaeal RNAs from the same sample but had U in place of C. Most of the matched fragments (212), including pieces of mRNA, also carried frequent A-to-G changes. In this selected subset, 51% of adenosines read as G, close to the 47% found in a separate comparison with reference genomes. By contrast, G and U were almost unchanged (G-to-A and U-to-C rates were about 0.2%), which argues against a mapping artifact. Adenosines in the subset were changed about twice as often after another A as after other bases, and the same neighbor bias appeared in rRNA from other laboratories. The frequent changes at A distinguish these fragments from bisulfite-treated bacterial rRNA, in which C is converted to U but only about 0.2–2% of adenosines read as G (Fig. 2). Bisulfite-like chemistry alone would therefore not explain RNA so densely changed at both bases.

![Beside a fragment drawn under its microbial source RNA, bars show that in 212 selected seep RNA fragments 99% of C reads as U and 51% of A as G, against about 0.2% for G-to-A and U-to-C and about 0.2–2% A-to-G in bisulfite-treated bacterial rRNA.](figures/ev-barbados-chart.svg)

**Fig. 2.** Some microbial RNA fragments from Barbados seep sediment carry both C-to-U and A-to-G changes. Of 259 nearly cytidine-free fragments matching bacterial or archaeal source RNA, 212 were selected for both changes (top). In these, 99% of source cytidines read as U and 51% of adenosines as G. Both rates reflect this selection, and only 7–15% of adenosines read as G across the sample’s cytidine-free 16S rRNA. The reverse changes (about 0.2% each) control for mapping artifacts. In bisulfite-treated bacterial rRNA (bottom), a control for chemical C-to-U conversion, about 0.2–2% of adenosines read as G.

**Limitations.** Both changes could be purely chemical [7], for example from deamination by nitrous acid [8]. The 51% A-to-G rate reflects fragment selection; across all C-less 16S rRNA, only 7–15% of adenosines read as G.

- **Data:** Barbados seep metatranscriptomes (D1); GTDB (D5)
- **Inputs:** RNA reads and assembled contigs came from Barbados seep and Santa Barbara Basin sediment (PRJNA278788 and PRJNA257349). The two oxic incubations were sequenced in runs SRR2163479 (Barbados) and SRR2163473 (Santa Barbara Basin). Further runs were SRR1822317, SRR2163470, SRR2163118, SRR2163481, SRR2163477, and SRR1822316. The reference set comprised 12,701 GTDB genomes. Neighbor bias was also scored in other laboratories’ rRNA reads and in published nitrite-treated RNA (PRJNA1226107).
- **Method:** Custom programs recoded sequences as purines and pyrimidines and matched C-less contigs to source contigs in the same library. A source needed at least 10-fold coverage and at least 12% each of C and G. A match had to span at least 70 nucleotides and place at least 90% of the fragment’s adenosines on source adenosines, with at most 7% mismatches. Fragments were selected if they covered at least ten adenosines and 25% or more of these read as G. Separately, 335 fragments were compared with the reference genomes. The threshold for neighbor bias, specified in advance, was a 1.5-fold difference between the most and least favored preceding nucleotides in each of three laboratories. Statistical tests were not applied.
- **Outputs:** The analysis gave counts of C-less fragments per sample, substitutions at each contig position, and A-to-G rates by preceding nucleotide.

### E2. Raw RNA reads from one Baltic sediment station show that the two changes are coupled and affect bacterial, archaeal, and eukaryotic rRNA.

A second laboratory’s reads from Baltic shore sediment were scored for C-to-U and A-to-G changes in two short, conserved 16S rRNA sequences, each with six cytidines. A stretch that matched either sequence was counted as C-less if all six cytidines read as U, and as doubly changed if two or more adenosines also read as G. Doubly changed stretches were rare but appeared in 24 of 51 sequencing runs. They reached 9–29 per 100,000 stretches in deep sediment (30–42 cm) at one station but were nearly absent (about 0.2 per 100,000) in seven runs of deep sediment from the neighboring station. If the two changes are coupled, A-to-G changes should be concentrated in C-less stretches. In the five most affected runs, all from the first station, 23% of C-less stretches carried multiple A-to-G changes, compared with only 0.01% of stretches that kept all six cytidines (Figs. 1c, 3a). This enrichment of about 2,400-fold far exceeded the expected minimum of 20-fold. In the same runs, archaeal 16S and eukaryotic 18S rRNA also carried both changes and were affected about as often as bacterial rRNA (at 0.46–1.6 times its rate; Fig. 3b). The cause at this station is therefore unlikely to be an enzyme confined to the cells of one lineage.

![Columns show two or more A-to-G changes in 23% of C-less 16S rRNA stretches against 0.01% of stretches that keep all six cytidines, an enrichment of about 2,400-fold, and one range shows archaeal 16S and eukaryotic 18S rRNA affected at 0.46 to 1.6 times the bacterial rate.](figures/ev-baltic-chart.svg)

**Fig. 3.** C-to-U and A-to-G changes are coupled and affect all three domains of life in the five most affected sequencing runs from one Baltic sediment station. (a) Stretches are matches to either of two conserved 16S rRNA sequences. Multiple A-to-G changes occur in 269 of 1,160 C-less stretches (23%), in which all six cytidines read as U, compared with 100 of 1,020,104 control stretches (0.01%), which keep all six. Only cytidine positions are drawn. (b) The bar spans the rates of changes in archaeal 16S and eukaryotic 18S rRNA, which are 0.46–1.6 times the rate in bacterial 16S rRNA.

**Limitations.** The changes could be a storage artifact caused by chemicals concentrated in frozen sediment. Coupling was incomplete: for one sequence, only 49% of stretches with multiple A-to-G changes were nearly C-less, versus at least 70% expected.

- **Data:** Baltic sediment metatranscriptomes (D2)
- **Inputs:** RNA reads came from 51 runs of Baltic shore sediment (PRJNA1005461). The five most affected runs, from station 11, were SRR25689485, SRR25689533, SRR25689522, SRR25689521, and SRR25689532, and the deep runs from neighboring station 14 were SRR25689512, SRR25689501, SRR25689511, SRR25689500, SRR25689510, SRR25689499, and SRR25689488. The sewage run was SRR19414378, and the published protocol describes the surface samples of PRJNA541422. The candidate source, an Erginobacterales lineage, was also sought in PRJDB43156, PRJNA1309581, and PRJNA1333622.
- **Method:** A custom program searched raw reads for the two sequences, allowing C to read as U and A to read as G but requiring exact matches at G and U. A doubly changed stretch also had to retain at least one A, and a nearly C-less stretch could retain at most one C. Coupling was measured separately, in a larger sample of reads from the five runs. Bacterial, archaeal, and eukaryotic rRNA were compared over two sequences and both read mates, for C-to-U changes alone and for both changes. The 20-fold and 70% thresholds were specified in advance, whereas the five runs were chosen post hoc. Statistical tests were not applied.
- **Outputs:** The analysis gave the retained cytidines, A-to-G changes, and strand of each stretch, and the number of doubly changed stretches per 100,000 in each run.

### E3. Sediment metatranscriptomes from three laboratories show that both changes are dense, affecting most cytidines and many adenosines in rare rRNA reads.

To limit selection bias, rRNA reads from Barbados, the Baltic, and a third laboratory’s sediment were identified by one short stretch that carried both changes (a doubly changed stretch) and were then scored only outside it. At these unselected positions, 82–93% of cytidines read as U and 33–41% of adenosines read as G (Fig. 4a, b), with both changes on the rRNA strand rather than its complement. Similarly, in an independent analysis of four sediment projects, 81–91% of cytidines read as U and 29–46% of adenosines read as G beside doubly changed stretches, compared with 0.4–1.1% of adenosines beside unchanged stretches. The A-to-G rate was lower (7–17%) when all reads with C-to-U changes were included (Fig. 4b), and in Baltic 16S rRNA the C-to-U changes usually occurred alone. One possible cause of these changes is nitrous acid, which deaminates 5-methylcytosine faster than cytosine in DNA [9] and so should not spare the methylated base. However, the changes spared C967 of 16S rRNA, a cytidine that is 5-methylated in *Escherichia coli* although not in every microbe [10]. Where C967 is 5-methylated, its protection therefore argues against nitrous acid as the cause of the C-to-U changes.

![Two column charts with a drawing of two rRNA reads show that, outside doubly changed stretches, 93%, 82% and 88% of cytidines read as U in three laboratories and 33–41% of adenosines read as G (29–46% in an independent analysis), against 0.4–1.1% of adenosines beside unchanged stretches and 7–17% in all reads with C-to-U changes.](figures/ev-recount-chart.svg)

**Fig. 4.** C-to-U and A-to-G changes are dense in rare sediment rRNA reads, which were selected by one stretch carrying both changes (doubly changed) and scored outside that stretch. (a) Of scored cytidines, 93% (Barbados), 82% (five most affected Baltic runs), and 88% (third laboratory) read as U. (b) Of scored adenosines, 33–41% read as G across the three laboratories. An independent analysis of four projects found 29–46% beside doubly changed stretches, compared with 0.4–1.1% beside unchanged stretches (control). Across all reads with C-to-U changes, 7–17% of adenosines read as G. Upper bar segments span these ranges.

**Limitations.** Both changes could reflect sample-processing damage rather than events in living cells. Control RNA spiked into one laboratory’s extractions reportedly acquired C-to-U changes as often as sediment RNA in the runs compared, but no A-to-G changes.

- **Data:** Baltic sediment metatranscriptomes (D2); Barbados seep metatranscriptomes (D1); Third laboratory sediment (D3)
- **Inputs:** The main analysis used the five most affected Baltic runs (PRJNA1005461), Barbados run SRR2163479 (PRJNA278788), and 12 runs attributed to a third laboratory from their project record (PRJNA293548). The independent analysis used 11 runs of PRJNA1005461, PRJNA257349, PRJNA278788, and PRJNA293548, and an amplified dataset (PRJNA347538) was also searched. Encapsidated RNA of pepper mild mottle virus was counted in sewage runs SRR19607191, SRR19607089, and SRR19607172 (PRJNA729801).
- **Method:** A custom program searched raw reads for ten 16S and five 23S rRNA sequences, with positions numbered as in *E. coli*. It scored positions up to 300 nucleotides from a doubly changed stretch, counting overlapping mates twice. Reads with an unchanged stretch or with C-to-U changes alone served as comparisons. A distant stretch was counted as nearly C-less if it retained at most one C. The independent analysis used separate code and scored positions within 31 nucleotides of the selected stretch. Spiked RNA was compared with sediment RNA in four runs. The sequences and the 80% threshold were specified in advance. Statistical tests were not applied.
- **Outputs:** The analysis gave substitution rates by rRNA position and laboratory, together with the strand of each read and the state of any second stretch on it.

### E4. Raw rRNA reads reveal both changes in six further sediment, sewage, and sludge projects, although assembled RNA libraries do not show wide recurrence.

To test whether the C-to-U and A-to-G changes recur together elsewhere, assemblies of 4,410 public RNA libraries were searched for fragments that carry both (doubly changed fragments). The pattern seen in sediment was expected in at least five samples from three laboratories, but the assemblies did not show it that widely. For example, an anaerobic ammonium oxidation (anammox) reactor contained many C-less fragments, but only 25 of the 4,364 scored also carried A-to-G changes. By contrast, a search of raw rRNA reads found both changes in three further sediment projects, two sludge projects, and one sewage project. Each project yielded 138–752 doubly changed reads but only 0–5 control reads, which carry the complementary changes (G-to-A and U-to-C). The affected rRNA positions also tended to match those in Barbados and Baltic sediment (Spearman correlation 0.50–0.81). Doubly changed fragments likewise far outnumbered control fragments (1,989 versus 33 in total) in reads from 12 recently released studies of marine and freshwater sediment, reactors, and soil.

**Limitations.** The paired changes could have multiple causes, because some RNA carried them at positions unlike those in sediment. Other raw-read searches found less recurrence than expected, with most runs negative or too sparse to judge.

- **Data:** Anammox reactor metatranscriptome (D4); Public RNA libraries
- **Inputs:** Assembled contigs came from 4,410 public RNA libraries, including the anammox reactor (PRJNA1002968). The six further projects sampled sediment (PRJEB91375, PRJNA1253322, and PRJNA787061), sewage (PRJNA842541), and sludge (PRJNA941021, with samples described as “*Geobacter* soil” or *Methanothrix soehngenii*, and PRJNA857508, filed as DNA). Other reads came from 12 studies released since September 2025 (including PRJNA1286155), sewage (SRR19414360), *M. xanthus* (PRJNA1028607), a diatom culture (PRJNA690824), a *Methylomirabilis* enrichment, a membrane bioreactor (PRJNA831879), and Baltic Sea water (PRJNA320636). DNA was examined in PRJEB91375, and presumed DNA in sewage run SRR19414378.
- **Method:** In the assemblies, custom programs matched C-less contigs to source contigs containing all four nucleotides. A library was counted as positive if it had at least eight matched contigs and at most one reverse match, with at least 20% A-to-G and less than 2% G-to-A on the mRNA strand. The six projects were identified by searching an index of public runs for doubly changed rRNA sequences. Their doubly changed and control reads were then summed over stretches, so a read pair covering two stretches counted twice. In SRR19414378, molecules antisense to bacterial genes were presumed to be DNA. Thresholds for recurrence and for the read counts were specified in advance, whereas filters on source contigs were chosen post hoc.
- **Outputs:** The analysis gave counts of C-less and doubly changed fragments, A-to-G and G-to-A rates, and strand for each library.

## Validation

_None._

## Follow-ups

*If rare RNA fragments in marine sediment are densely deaminated at both cytidine and adenosine…*

### Q1. Do sediment microbes deaminate the RNA of dead cells to unfold it for digestion?

Deamination is known for changing what RNA encodes, but it may also help turn RNA into food. Deaminating adenosine weakens A:U pairs [11] in mammalian RNA, and deaminating cytidine would weaken G:C pairs, so together they could open tightly folded RNA to nucleases. Some marine sediment bacteria feed on extracellular DNA [12], and a similar scavenger secreting deaminases could explain why bacterial, archaeal, and eukaryotic RNAs are all affected. An answer might reveal the rare fragments as short-lived intermediates in seafloor nutrient recycling.

### Q2. Does the process that deaminates RNA also make sediment DNA look older than it is?

Ancient DNA is recognized partly by deaminated cytosines, so another source of them could distort records of past life. In DNA from Pleistocene mammals, cytosine changes cluster at fragment ends, and other substitutions are rare [13]. Whatever deaminates sediment RNA may also attack single-stranded DNA ends during long burial, much as an amphioxus tRNA-editing enzyme can deaminate cytosine and adenine in DNA [14]. Excess adenine changes at those ends could show that some damage reflects this process rather than age alone.

## Data sources

### D1. Barbados seep metatranscriptomes

RNA reads of deep-sea seep sediment off Barbados and of Santa Barbara Basin sediment, incubated with and without oxygen

- [PRJNA278788](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA278788)
- [PRJNA257349](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA257349)
- [SRR2163479](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163479)
- [SRR2163473](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163473)
- [SRR2163470](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163470)
- [SRR2163118](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163118)
- [SRR2163481](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163481)
- [SRR2163477](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2163477)
- [SRR1822316](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1822316)
- [SRR1822317](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1822317)

### D2. Baltic sediment metatranscriptomes

RNA reads of Baltic shore sediment, including cores from two stations, 0–42 cm

- [PRJNA1005461](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1005461)
- [PRJNA1045471](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1045471)
- [PRJNA541422](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA541422)
- [SRR25689485](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689485)
- [SRR25689533](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689533)
- [SRR25689522](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689522)
- [SRR25689521](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689521)
- [SRR25689532](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689532)
- [SRR25689484](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689484)
- [SRR25689489](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689489)
- [SRR25689490](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689490)

### D3. Third laboratory sediment

RNA reads of sediment microcosms from a third laboratory

- [PRJNA293548](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA293548)

### D4. Anammox reactor metatranscriptome

RNA reads of a nitrite-rich anammox reactor

- [PRJNA1002968](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1002968)

### D5. GTDB

Bacterial and archaeal reference genomes, 12,701 used as outside reference

## References

1. Sharma et al. 2015, Nature Communications 6:6881. “APOBEC3A cytidine deaminase induces RNA editing in monocytes and macrophages.” APOBEC3A induced C>U editing at hundreds of transcript sites in hypoxic or interferon-treated monocytes and M1 macrophages, yet RNA targeting remained highly selective for stem-loop CAUC-type motifs. [Link](https://doi.org/10.1038/ncomms7881)
2. Elias et al. 2025, Nucleic Acids Research. “A-to-I mRNA editing recodes hundreds of genes in dozens of species and produces endogenous protein isoforms in bacteria.” Bacterial A-to-I mRNA editing across 64 gammaproteobacteria was TadA-dependent and concentrated at a conserved YTACGAA motif within stem-loops, though overexpression broadened targets. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12255301/)
3. Porath et al. 2014, Nature Communications. “A genome-wide map of hyper-edited RNA reveals numerous new sites.” Recovering unmapped hyper-edited RNA-seq reads revealed 327,096 new human A-to-I editing sites, plus thousands in mouse, rat, opossum, and fly, showing hyper-editing dominates. [Link](https://doi.org/10.1038/ncomms5726)
4. Moreira et al. 2016, Nucleic Acids Research. “Novel modes of RNA editing in mitochondria.” *Diplonema papillatum* mitochondrial transcripts carried about 220 uridine insertions and 114 clustered C-to-U and A-to-I substitutions, the latter diverging markedly among diplonemids. [Link](https://doi.org/10.1093/nar/gkw188)
5. Yabuki et al. 2025, Microbes Environ 40. “Massive RNA Editing in Ascetosporean Mitochondria.” In two cultured paradinid strains, mitochondrial transcripts carried A-to-I and C-to-U edits at about 2% of genome sites, those in protein-coding genes all nonsynonymous and apparently restorative. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11946409/)
6. Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” Silencing the single *Diplonema papillatum* PPR-DYW deaminase PPRD1, or its partner DAPX1, reduced both C-to-U and A-to-I mitochondrial editing across 110 sites. [Link](https://doi.org/10.64898/2026.09.04.749523)
7. Fleming et al. 2026, RSC Chemical Biology 7:1766. “Ribosomal RNA tentacles are targets of free radical damage in mammalian cells during oxidative and inflammatory stress.” One hour after TNF-α treatment, nanopore reads of human rRNA showed average calls rising by 1–2.5 percentage points for inosine at A and about 0.3 points for U at C, with the most changed sites generally in loops or bulges and nitrosating chemistry proposed. [Link](https://doi.org/10.1039/d6cb00068a)
8. Werner et al. 2020, Nucleic Acids Research. “NOseq: amplicon sequencing evaluation method for RNA m6A sites after chemical deamination.” Nitrous acid deaminated guanosine to xanthosine more slowly than A or C, and xanthosine slowed and partially blocked reverse transcription, so G positions mostly read as G. [Link](https://doi.org/10.1093/nar/gkaa1173)
9. Li et al. 2022, Genome Biology. “NT-seq: a chemical-based sequencing method for genomic methylome profiling.” Nitrite deaminated adenine, cytosine, and guanine in DNA, whereas 5mC deaminated faster than cytosine (about 40% higher C-to-T ratio) and 6mA/4mC resisted, enabling genome-wide methylome sequencing. [Link](https://doi.org/10.1186/s13059-022-02689-9)
10. Fluke et al. 2024, PNAS 121:e2405999121. “A novel N4,N4-dimethylcytidine in the archaeal ribosome enhances hyperthermophily.” *Thermococcus kodakarensis* 16S rRNA carries N4,N4-dimethylcytidine at C918, retained about 60% of the time after harsh bisulfite, and 2.6% of cataloged bacterial and 21% of archaeal genomes encode orthologs of its synthase. [Link](https://doi.org/10.1073/pnas.2405999121)
11. Samuel 2011, Virology. “Adenosine deaminases acting on RNA (ADARs) are both antiviral and proviral.” A review of mammalian ADAR enzymes noted that adenosine-to-inosine editing can alter the stability of RNA structure because I:U mismatches are less stable than A:U pairs. [Link](https://doi.org/10.1016/j.virol.2010.12.004)
12. Wasmund et al. 2021, Nature Microbiology. “Genomic insights into diverse bacterial taxa that degrade extracellular DNA in marine sediments.” Labeled DNA added to marine sediment microcosms was largely degraded within ten days, and diverse bacteria incorporated its carbon. [Link](https://doi.org/10.1038/s41564-021-00917-9)
13. Briggs et al. 2007, Proceedings of the National Academy of Sciences. “Patterns of damage in genomic DNA sequences from a Neandertal.” In Neandertal, mammoth, and cave bear DNA, substitutions from miscoding cytosines were vastly overrepresented and clustered at the ends of molecules, whereas other substitutions were rare. [Link](https://doi.org/10.1073/pnas.0704665104)
14. Gao et al. 2023, Communications Biology. “Amphioxus adenosine-to-inosine tRNA-editing enzyme that can perform C-to-U and A-to-I deamination of DNA.” In biochemical analyses, the amphioxus tRNA-editing enzyme ADAT2, with its partner ADAT3, also deaminated cytidines and adenosines in DNA, and ADAT2 preferred those in hairpin loops. [Link](https://doi.org/10.1038/s42003-023-05134-0)

## Related conjectures

- [157. A deaminase secreted by some *Colletotrichum* fungi may edit the mRNA of walnut and other hosts](../../03-splicing/157-fungal-enzyme-may-edit-plant-mrna/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)
- [171. A deaminase from the fungal pathogen *Beauveria* may edit fat-body mRNAs in infected fruit flies](../../03-splicing/171-rna-editing-in-fungal-infection/conjecture.md)
- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/308

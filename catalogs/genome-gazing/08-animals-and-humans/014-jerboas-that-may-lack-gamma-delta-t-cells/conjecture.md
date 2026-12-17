---
id: 14
title: "Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Gene evolution", "Immunity and defense", "Gene gain and loss", "Immunity", "Gene loss", "Mammals", "Immunology", "Evolutionary genomics", "gamma-delta T cells", "gene loss", "jerboas", "Three-toed and five-toed jerboas (Dipodinae, Allactaginae)", "Animals", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [252, 38, 79, 207]
version: 7
released_at: "2026-12-17T16:18:50Z"
source: "https://conjectures.claude.com/genome-gazing/14"
---

# 14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes

## Teaser

Genes needed to build the gamma-delta T-cell receptor occur across mammals but were not found in four species of these hopping desert rodents.

## Significance if true

T cells form two ancient lineages, alpha-beta and gamma-delta, named for the paired chains of their antigen receptors. Gamma-delta T cells are common in skin and gut epithelia and are thought to occur in all mammals. If the conjecture is correct, loss of gamma and delta receptor genes in some jerboas would make these desert rodents the first known natural exception. An entire T-cell lineage would then be dispensable for a mammal living in the wild.

## Summary

Although gamma-delta T cells are conserved across most jawed vertebrates [1], lizards and snakes lost them, apparently through deletion of the T-cell receptor gamma and delta genes [2], and the axolotl lacks the gamma genes [3]. A draft jerboa genome also appeared to lack gamma and delta variable-region genes [4], but its constant-region genes were not examined. New searches of seven genome assemblies from three jerboa genera (*Jaculus*, *Dipus*, and *Orientallactaga*) did not find the delta constant gene or any gamma gene (Fig. 1a, b). The gamma and delta constant genes were also undetectable in raw DNA reads and in bulk RNA-seq data from all three genera. By contrast, the related pygmy jerboa retains these genes, and a genome survey found gamma variable genes in all 156 other mammals examined. Like lizards and snakes, the three jerboa genera may therefore lack gamma-delta T cells, having lost genes for both receptor chains (Fig. 1a).

![Other mammals have alpha, beta, gamma and delta receptor genes and both kinds of T cell, whereas in three jerboa genera the gamma and delta genes are not found and the gamma-delta T cell may be absent, above bar charts with zero gamma and delta counts in jerboa genome assemblies and spleen RNA.](figures/figure.svg)

**Fig. 1.** Three jerboa genera may lack gamma-delta T cells. (a) Other mammals have receptor genes for both T-cell lineages, whereas gamma and delta constant genes were not found in these jerboas. Dashed outlines mark undetected genes and cells whose absence is only inferred. (b) Bars show the percentage of genome assemblies containing either indicated gene. Other mammals have gamma variable genes (156 of 156) and the delta constant gene (155 of 155 assessable). The jerboas showed neither (0 of 7, from three genera) but retain the control alpha and beta constant genes (6 of 6). (c) Bars count constant-gene RNA reads. Gerbil spleen, the positive control, yielded 748 gamma and 439 delta reads, whereas spleen of the jerboa *Orientallactaga sibirica* yielded none. Dashed ranges mark the expected jerboa reads, given the ratios in gerbil and mouse spleens.

## Outcome

_None._

## Evidence

### E1. Genome assemblies of four jerboa species did not contain any detectable T-cell receptor gamma gene or delta constant gene.

Six assemblies from the genera *Jaculus*, *Dipus*, and *Orientallactaga* were translated and compared with reference proteins. This search found the alpha and beta constant genes in all six, but it did not find gamma variable, gamma constant, or delta constant genes at the chosen score cutoff of 40 bits. A separate search did not find these genes in a seventh assembly either (Fig. 1b). By contrast, the same genes scored 94–160 bits in the related pygmy jerboa and were also found in a jumping mouse, a more distant relative. Alignment to the pygmy jerboa genome revealed deletions at the site of the missing gamma genes and, in *Jaculus* and *Orientallactaga sibirica*, at the delta locus, although remnants of delta-like variable genes survive and both *Orientallactaga* species retain a disabled delta joining segment. In principle, the deletion of the delta locus could be somatic, because T cells excise this locus when they rearrange the alpha locus that surrounds it. However, the alpha locus in the reference assembly of the lesser Egyptian jerboa (*Jaculus jaculus*) is gapless and unrearranged, with intact recombination signals, which argues against such excision. Together, these results point to germline gene loss, whether in a common ancestor or in separate events.

**Limitations.** The genes could have escaped detection if they are highly diverged or relocated. Searches with sequence profiles did find gamma and delta matches, which were dismissed as false only after unblinded inspection.

- **Data:** Jerboa genome assemblies (D1); Relatives’ genome assemblies (D2); Swiss-Prot reviewed proteins
- **Inputs:** The seven assemblies came from two three-toed species, the lesser Egyptian jerboa (haplotypes GCF_020740685.1 and GCA_020740715.1, draft GCA_000280705.1) and *Dipus sagitta* (GCA_036346955.1, also classified as *D. sowerbyi*), and from two five-toed species, *Orientallactaga sibirica* (GCA_036365145.1, GCA_041429955.1) and *O. bullata* (GCA_004027895.1). The relatives were the pygmy jerboa *Salpingotus crassicauda* (GCA_040869305.1), the jumping mouse *Zapus hudsonius* (GCA_004024765.1, GCA_057945955.1), and the birch mouse *Sicista trizona* (GCA_982266845.1). Mouse, pocket mouse, and beaver were positive controls, and 256 reviewed Swiss-Prot entries were the reference proteins. Long reads came from the assembled lesser Egyptian jerboa (PRJNA1008662), *Dipus* (SRR13341561), and *O. sibirica* (SRR13319721–SRR13319723) and from a second *O. sibirica* (SRR31372792).
- **Method:** Six assemblies were searched with DIAMOND blastx, and a gene was counted if it was a region’s best match and scored at least 40 bits. Six-frame translations were also searched with 93 sequence profiles in pyhmmer (cutoffs of 30 bits for constant genes and 40 bits for gamma variable genes) and with a custom profile program. The seventh assembly was searched by tblastn with 33 exons and 16 variable genes. Recombination signals were examined at all 15 complete variable genes of the reference alpha locus, and deletion breakpoints were placed by alignment to pygmy jerboa contigs. The long-read test required at least five reads to span each interval of the alpha/delta region at the assembled spacing, and it counted insertions of 1,000 or more bases as evidence against the conjecture. Both criteria were specified in advance, as were the cutoffs and positive controls for the six assemblies. The rejection of false matches and the search for the joining segment were exploratory.
- **Outputs:** Gene class, position, and bit score were recorded for each match, and deletion ends were recorded for three species.

### E2. Raw DNA reads from the four jerboa species did not yield the missing gamma or delta constant genes, which argues against assembly error.

Because an assembly can omit a gene, raw reads from one animal per species were searched, using the constant exons of other species as sequence probes. In each of five short-read runs from these four animals (two runs from the lesser Egyptian jerboa), the probes detected the two constant genes known to be present, alpha (37–63 read pairs per run) and beta (70–127 per run; Fig. 2). The probes also recovered 50 gamma and 68 delta read pairs from the pygmy jerboa, a relative that retains both genes. In the four test animals, by contrast, the only strong gamma or delta matches were 16 read pairs from the lesser Egyptian jerboa, all of which were assigned to mouse or bat contamination (Fig. 2). Two separate searches widened the test. The first extended it to the variable and joining segments of the gamma locus but did not find these segments in five animals from the three jerboa genera, even though it did find single-copy control exons. The second covered 113 public sequencing runs from at least 84 *Dipus* jerboas, and it likewise did not find the gamma variable exon or the first exons of the gamma and delta constant genes. In *Dipus*, the absence therefore extends beyond the one animal whose genome was assembled.

![In this bar chart, the pygmy jerboa control has 50 gamma and 68 delta read pairs, whereas four other jerboa species, whose assemblies did not show these genes, have no strong match once contaminants are excluded, despite 37 to 63 alpha and 70 to 127 beta pairs per run.](figures/ev-reads-chart.svg)

**Fig. 2.** Raw DNA reads from four jerboa species did not yield the T-cell receptor gamma or delta constant genes, arguing against assembly error. Bars count read pairs strongly matching constant exons of other species. The pygmy jerboa (top), a positive control retaining both genes, gave 50 gamma and 68 delta pairs. The four species (bottom) gave none after 16 mouse or bat contaminant pairs were excluded. Their control genes, known to be present, gave 37–63 (alpha) and 70–127 (beta) pairs. Dots mark these ranges across the five runs (two from one animal), and bars end at the lowest count.

**Limitations.** Genes that differ from the probes by more than about 20% could have been missed. Sequencing depth fell short of the detection threshold in two animals and only narrowly met it in a third.

- **Data:** Raw jerboa DNA reads (D5); Mouse GRCm39 reference genome; Logan assembled contigs
- **Inputs:** Reads came from the lesser Egyptian jerboa (SRR25748130, SRR25748129, SRR25748135, SRR25748138, and 23 runs from a second animal), *O. bullata* (SRR7704802), *O. sibirica* (SRR13319726, SRR31372792), a wild *Dipus* (DRR1023513), and the *Dipus* whose genome was assembled (the deeper run, SRR13341556). The 113 short-read runs of *Dipus* (PRJNA931436, PRJDB41154 and two runs of the assembled animal) come from 84 to 112 animals according to their sample labels. The search for gamma variable genes also used SRR13319725, SRR353546, SRR363734, SRR363735, SRR11434656, and SRR26062166. The pygmy jerboa (SRR29313576) was the positive control. Contaminants were traced with the mouse genome (GRCm39) and with contigs and an assembly (GCF_036850995.1) of the sac-winged bat *Saccopteryx leptura*.
- **Method:** Reads from the four animals were screened against 37 probes and aligned, and a strong match required at least 60 aligned positions and a score of at least 60. Sensitivity was simulated at 21-fold coverage. A read was counted as a contaminant if it scored closer to gerbil, mouse, rat, or human than to the pygmy jerboa, or if its sequence occurred at less than one-tenth of the single-copy depth. This rule and the depth threshold, required of one animal per genus, were specified in advance, whereas the unit of depth and the assignment of contaminants to species were exploratory. The deeper *Dipus* run was searched with a different program. The searches of the five animals and of the 113 runs (each read to four- to fivefold coverage) shared one tool and a set of pygmy jerboa probes. A further analysis searched translated raw reads and contigs, using an exploratory panel of exon probes for the reads.
- **Outputs:** Single-copy depth and the number of reads matching each constant gene were recorded for each animal, and a source species was recorded for each contaminant pair.

### E3. Bulk RNA-seq data from three jerboa species did not show gamma or delta constant transcripts, even in tissues that contained T cells.

Published RNA-seq data [5] were searched for gamma and delta constant transcripts, because finding either in these jerboas would refute the gene loss. The search recovered 748 gamma and 439 delta reads from gerbil spleen, the positive control (Fig. 1c). From the spleen of one five-toed jerboa (*Orientallactaga sibirica*), it recovered 6,197 beta constant reads, showing that T cells were present (Fig. 3). At the ratios of gamma and delta to beta reads seen in gerbil and mouse spleens, this sample should also have yielded 340–640 gamma reads and 140–380 delta reads (Fig. 1c). However, it yielded none, apart from one read that has two short probe matches and lies elsewhere in this jerboa’s genome. Pooled tissues from one *Dipus* jerboa, including spleen, likewise yielded beta reads but not gamma or delta reads, apart from about 600 reads with only short matches to one gamma probe, which remain unidentified. Beta but not gamma or delta reads were also found in a separate analysis of six lung pools from 24 further *O. sibirica*, once matches to other transcripts had been set aside. In further counts, RNA from tail-vertebra growth cartilage of 16-day-old lesser Egyptian jerboas likewise gave 261 alpha and 256 beta reads but no gamma or delta reads. By comparison, the same tissue of 7-day-old mice from the same study gave 92 gamma and 422 delta reads beside 257 alpha and 401 beta. The V(D)J junctions of rearranged receptor transcripts were also sought, in a way that did not rely on known gamma or delta sequences. A rat spleen control had 521 beta junctions and 66 gamma or delta junctions. By contrast, the *Dipus* sample had 192 beta junctions but did not have any gamma or delta junctions (Fig. 3). The RNA data thus agree with the gene loss indicated by the genomes.

![Bars show beta RNA in all six samples, and gamma or delta RNA in the gerbil, mouse and rat controls but none in the five-toed, lesser Egyptian or Dipus jerboa.](figures/ev-rna-chart.svg)

**Fig. 3.** RNA-seq from three jerboa species showed T-cell receptor beta but no gamma or delta transcripts. Bars count constant-gene reads or, for rat and *Dipus*, V(D)J junctions, where rearranged gene segments join. Beta counts (left), indicating T cells, were 7,240, 401, and 521 in the gerbil, mouse, and rat positive controls, and 6,197, 256, and 192 in five-toed, lesser Egyptian, and *Dipus* jerboas. Summed gamma and delta counts (right) were 1,187 in gerbil, 514 in mouse and 66 in rat. Jerboa zeros exclude reads with only short matches to the search sequences, and n counts animals.

**Limitations.** Bulk RNA-seq could miss gamma-delta T cells that are rare or confined to unsampled tissues. Delta reads and gamma or delta junctions were scarce even in a pygmy jerboa that retains the genes.

- **Data:** Jerboa RNA reads (D3); Control rodent RNA (D4); Logan assembled contigs
- **Inputs:** The test libraries were *O. sibirica* spleen (SRR13319724) and lung (SRR13319717) and a pool of *Dipus* heart, kidney, liver, lung, muscle, and spleen (SRR13341558, Iso-Seq SRR13341559). The six *O. sibirica* lung pools, of four animals each, came from PRJNA1233673 (SRR32623870, SRR32623873, SRR32623876, SRR32623880, SRR32623883, SRR32623887). The controls were pygmy jerboa spleen and lung (SRR29313569, SRR29313571), spleens of the gerbil *Meriones meridianus* (SRR13341586) and of mice (SRR11080309, SRR11080312), and lungs of voles (SRR29286230, SRR30995207) and zokors (SRR31258660, SRR31258678, SRR31258698). Junction counts also used rat spleen and six pygmy jerboa tissues. Kidney libraries came from the lesser Egyptian jerboa and a jumping mouse (PRJNA656179, PRJNA935758), tail-vertebra cartilage libraries of the lesser Egyptian jerboa and mouse came from GSE299515, and contigs came from Logan v1.2.
- **Method:** Reads were retained if they had two consistently spaced 13-nucleotide matches to one of 37 constant-exon probes, and a subset was aligned. Gerbil and mouse controls were processed identically, and gerbil reads were counted without gerbil probes. The lung pools and control lungs were counted in a separate analysis, and the tail-cartilage libraries were counted in another, by a different rule. The *O. sibirica* runs that are filed as gerbil or mouse were identified by their match to the genome of this jerboa, and the *Dipus* tissue assignments follow the publication [5]. Two searches for rearranged transcripts used the same jerboa runs, and junctions were counted by one rule in *Dipus* and rat and by another in the pygmy jerboa. The probe cutoffs and the rule that counted flagged groups of reads against the conjecture were specified in advance.
- **Outputs:** Read counts and contig depths were recorded for each constant gene and run, and gamma and delta counts were also expressed per 100 beta reads.

### E4. A survey of 157 mammal genomes detected gamma variable genes in all but the one jerboa included.

The genome of the lesser Egyptian jerboa (*Jaculus jaculus*) did not show any complete gamma variable gene, whereas each of the other 156 genomes contained 2–48 such genes (Fig. 4a). The delta constant gene was likewise found in all 155 other genomes that could be assessed, but not in the jerboa (Fig. 1b). Because an assembly gap could conceal the gamma locus, its usual site between the genes *AMPH* and *STARD3NL* was examined. In the jerboa, this interval is gapless and spans only 18,764 bp, compared with a median of 149,615 bp across the mammals measured (Fig. 4b). It still contains a relic of the locus, a stretch of about 350 bp that matches DNA downstream of the gamma constant gene in the related pygmy jerboa. To look for similar losses in other mammals, a second survey searched 833 assemblies for gamma variable genes. It found them in all but three assemblies, and for these exceptions, reads from the same species showed gamma genes. Even a putative loss reported in elk affects only one gamma constant gene, whereas another is still transcribed [6]. The loss seen in the jerboa is therefore rare among mammals.

![Each of 156 other mammal genomes has 2 to 48 complete gamma variable genes, but none was found in the lesser Egyptian jerboa, whose short interval between AMPH and STARD3NL has no assembly gap and contains a relic of the locus.](figures/ev-census-chart.svg)

**Fig. 4.** Complete T-cell receptor gamma variable genes were detected in all 157 mammal genomes surveyed except the lesser Egyptian jerboa’s. (a) Each other genome contains 2–48 such genes. (b) The gamma locus usually lies between *AMPH* and *STARD3NL*. In the jerboa, this interval has no assembly gap and spans 18,764 bp, compared with a median of 149,615 bp in 113 mammals, although length alone does not show gene loss. The interval retains a locus relic, about 350 bp matching DNA downstream of the related pygmy jerboa’s gamma constant gene.

**Limitations.** The jerboa’s short interval does not itself show gene loss, because most of the shortening predates the loss. The first survey included only one jerboa, so it cannot show how common the loss is among jerboas.

- **Data:** Mammal reference genomes (D6); Swiss-Prot reviewed proteins; RefSeq annotations
- **Inputs:** The 157 RefSeq assemblies included the lesser Egyptian jerboa (GCF_020740685.1), the bottlenose dolphin *Tursiops truncatus* (GCF_011762595.2), and the bat *Rhinolophus sinicus* (GCF_036562045.2). The second survey, limited to variable genes, used 833 assemblies of other mammals. Reference constant regions came from Swiss-Prot and RefSeq, with immunoglobulin constant regions, PTCRA, and B2M as competing matches.
- **Method:** Constant genes were sought in overlapping 100 kb windows with DIAMOND blastx. A match had to cover at least 40 amino acids, score at least 60 bits and exceed other gene classes by 10 bits. Complete gamma variable genes were counted in a separate search, only between *AMPH* and *STARD3NL* or within annotated gamma loci. For the comparison with the pygmy jerboa, the interval was measured between the last coding exons of these two genes. The criterion of the second survey was specified in advance, whereas the read searches for its three exceptions were exploratory.
- **Outputs:** The number of complete gamma variable genes and the status of the gamma and delta constant genes were recorded for each genome. Interval length was recorded for the 113 genomes that have both flanking genes on one sequence.

## Validation

_None._

## Follow-ups

*If three jerboa genera have lost gamma-delta T cells and their receptor genes…*

### Q1. Did these jerboas also lose ligands of gamma-delta T cells, including ligands not yet identified?

Much of what gamma-delta T cells recognize is unknown, and genes lost with them could supply clues. Receptors and ligands can disappear together, as mammals that lost the alpha-chain gene *TRAV1* also lack the matching ligand, MR1 [7]. These jerboas may likewise have lost butyrophilin-like proteins that select epithelial gamma-delta cells in mice [8], although related genes outlasted gamma-delta cells in lizards and snakes [9]. Losses not shared with the pygmy jerboa, which retains the receptor genes, could uncover other surface proteins dedicated to engaging these cells.

### Q2. Do these jerboas still make gamma-delta-like cells by assembling alpha-beta receptors earlier in T-cell development?

Evolution might preserve an ancient cell type while replacing the receptor that defines it. Lampreys have gamma-delta-like lymphocytes despite lacking T-cell receptors [10], and mouse T-cell precursors made to express an alpha-beta receptor early can mature with gamma-delta properties [11]. Assembling an alpha gene deletes the delta genes nested in its locus, so these jerboas, with no delta chain to lose, might have evolved earlier assembly. Cells arising this way could show which gamma-delta functions depend on lineage rather than receptor.

## Data sources

### D1. Jerboa genome assemblies

Three *Jaculus jaculus* assemblies, *Dipus sagitta*, two *Orientallactaga sibirica*, and *O. bullata*

- [GCF_020740685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020740685.1/)
- [GCA_020740715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020740715.1/)
- [GCA_000280705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000280705.1/)
- [GCA_036346955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036346955.1/)
- [GCA_036365145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036365145.1/)
- [GCA_041429955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041429955.1/)
- [GCA_004027895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004027895.1/)

### D2. Relatives’ genome assemblies

Pygmy jerboa *Salpingotus crassicauda*, jumping mice *Zapus hudsonius*, and birch mouse *Sicista trizona*

- [GCA_040869305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040869305.1/)
- [GCA_004024765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004024765.1/)
- [GCA_057945955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057945955.1/)
- [GCA_982266845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_982266845.1/)

### D3. Jerboa RNA reads

Spleen, lung, six-tissue, and kidney RNA of *O. sibirica*, *Dipus sagitta*, the pygmy jerboa, and *Jaculus jaculus*

- [SRR13319724](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319724)
- [SRR13319717](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319717)
- [SRR13341558](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341558)
- [SRR13341559](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341559)
- [SRR29313569](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313569)
- [SRR29313571](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313571)
- [PRJNA656179](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA656179)
- [PRJNA935758](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA935758)
- [PRJNA1233673](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1233673)

### D4. Control rodent RNA

Spleen RNA of a gerbil, *Meriones meridianus*, of laboratory mice, and of a rat, and lung RNA of two voles and three zokors

- [SRR13341586](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341586)
- [SRR11080309](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080309)
- [SRR11080312](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080312)
- [SRR25512209](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25512209)
- [SRR29286230](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29286230)
- [SRR30995207](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30995207)
- [SRR31258660](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31258660)
- [SRR31258678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31258678)
- [SRR31258698](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31258698)

### D5. Raw jerboa DNA reads

Whole-genome reads of *Jaculus jaculus*, *O. bullata*, *O. sibirica*, wild and assembled *Dipus*, and the pygmy jerboa

- [SRR25748130](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748130)
- [SRR25748129](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748129)
- [SRR25748135](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748135)
- [SRR25748138](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25748138)
- [SRR7704802](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7704802)
- [SRR13319726](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319726)
- [SRR31372792](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31372792)
- [DRR1023513](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1023513)
- [SRR13341556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341556)
- [PRJNA931436](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA931436)
- [PRJDB41154](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41154)
- [PRJNA1008662](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008662)
- [SRR13341561](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341561)
- [SRR13319721](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319721)
- [SRR13319722](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319722)
- [SRR13319723](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319723)
- [SRR29313576](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313576)

### D6. Mammal reference genomes

RefSeq and GenBank assemblies used for the gamma-locus survey and contamination checks, incl. dolphin and *Saccopteryx leptura*

- [GCF_011762595.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011762595.2/)
- [GCF_036562045.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036562045.2/)
- [GCF_036850995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036850995.1/)

## References

1. Sanchez Sanchez et al. 2024, Nature Communications. “Invariant γδTCR natural killer-like effector T cells in the naked mole-rat.” The long-lived rodent *Heterocephalus glaber* retained γδ T cells dominated by an invariant Vγ4-2/Vδ1-4 TCR with NK-like cytotoxic programs, lineages conserved across jawed vertebrates except squamates. [Link](https://doi.org/10.1038/s41467-024-48652-z)
2. Morrissey et al. 2022, The Journal of Immunology. “Comparison of Reptilian Genomes Reveals Deletions Associated with the Natural Loss of γδ T Cells in Squamates.” Loss of γδ T cells in the skink *Tiliqua rugosa* stemmed from large genomic deletions of TCRγ and TCRδ loci, apparently conserved across squamates, unlike tuatara. [Link](https://doi.org/10.4049/jimmunol.2101158)
3. Pacheco-Olvera et al. 2025, Frontiers in Immunology. “Genomic characterization of the T-cell receptor loci in *Ambystoma mexicanum*.” The axolotl genome lacked any TRG locus within a conserved syntenic block on chr5p, yet retained a minimal TRD locus with one functional TRDV, two TRDJ, no TRDD. [Link](https://doi.org/10.3389/fimmu.2025.1656386)
4. Olivieri et al. 2014, bioRxiv. “V genes in rodents from whole genome sequencing data.” Surveyed immunoglobulin and T-cell receptor V genes in 14 rodent genome assemblies, listing zero V-gamma and zero V-delta genes only for *Jaculus jaculus*. [Link](https://doi.org/10.1101/011387)
5. Cheng et al. 2023, Communications Biology. “Similar adaptative mechanism but divergent demographic history of four sympatric desert rodents in Eurasian inland.” Genomes and six-tissue RNA-seq were generated from the same single female individuals of *Dipus sagitta*, *Orientallactaga sibirica*, *Meriones meridianus*, and *Phodopus roborovskii*. [Link](https://doi.org/10.1038/s42003-023-04415-y)
6. Masonbrink et al. 2021, PLoS ONE. “A pseudomolecule assembly of the Rocky Mountain elk genome.” Comparison with cattle IMGT genes listed *TRGC4* among nine immune genes absent from the elk genome, while *TRGC3* and *TRDC* loci aligned RNA-seq reads. [Link](https://doi.org/10.1371/journal.pone.0249899)
7. Boudinot et al. 2016, Proceedings of the National Academy of Sciences. “Restricting nonclassical MHC genes coevolve with TRAV genes used by innate-like T cells in mammals.” *TRAV1*, a receptor gene of mucosal-associated invariant T cells, was absent only from mammals lacking the antigen-presenting protein MR1, suggesting that its loss released MR1 from purifying selection. [Link](https://doi.org/10.1073/pnas.1600674113)
8. Jandke et al. 2020, Nature Communications. “Butyrophilin-like proteins display combinatorial diversity in selecting and maintaining signature intraepithelial γδ T cell compartments.” In mice, normal development of the signature epithelial gamma-delta T cells required the butyrophilin-like genes *Btnl1* and *Btnl6* for gut, and *Skint1* and *Skint2* for skin. [Link](https://doi.org/10.1038/s41467-020-17557-y)
9. Marenco et al. 2026, International Journal of Molecular Sciences. “The Phylogenomic Approach Suggests That Butyrophilins Have Ligands Beyond Gamma–Delta Receptors.” Butyrophilin genes were found across jawed vertebrates, including squamate reptiles reported to have lost gamma-delta T cells, suggesting that the proteins may have another function. [Link](https://doi.org/10.3390/ijms27020741)
10. Sutoh et al. 2018, Frontiers in Immunology. “Origin and Evolution of Dendritic Epidermal T Cells.” Lampreys, which lack T-cell receptors, were reported to have gamma-delta-like lymphocytes resembling the dendritic epidermal T cells of mice. [Link](https://doi.org/10.3389/fimmu.2018.01059)
11. Terrence et al. 2000, The Journal of Experimental Medicine. “Premature Expression of T Cell Receptor (Tcr)αβ Suppresses Tcrγδ Gene Rearrangement but Permits Development of γδ Lineage T Cells.” In transgenic mice expressing an alpha-beta receptor early in T-cell development, precursors matured both in the alpha-beta pathway and as CD4-negative, CD8-negative cells with gamma-delta lineage properties. [Link](https://doi.org/10.1084/jem.192.4.537)

## Related conjectures

- [252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1](../../08-animals-and-humans/252-pd-1-loss-in-wild-mammals/conjecture.md)
- [38. Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells](../../08-animals-and-humans/038-disrupted-immune-genes-in-hummingbirds/conjecture.md)
- [79. Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled](../../08-animals-and-humans/079-joined-antibody-genes-in-bristlemouths/conjecture.md)
- [207. An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain](../../08-animals-and-humans/207-extra-v-d-j-locus-in-sharks/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/14

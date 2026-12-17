---
id: 252
title: "Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Gene evolution", "Immunity and defense", "Signaling and physiology", "Gene gain and loss", "Immunity", "Gene loss", "Mammals", "Immunology", "Evolution", "PD-1", "PD-L1", "Dipus and Jaculus jerboas; Sunda pangolin and Temminck’s ground pangolin", "Animals", "Genes and RNA", "Genomes", "DNA reads", "RNA reads"]
related: [14, 38, 229, 273]
version: 3
released_at: "2026-12-17T16:21:29Z"
source: "https://conjectures.claude.com/genome-gazing/252"
---

# 252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1

## Teaser

Loss of *PD-1* can cause fatal autoimmunity in mice, yet the gene is disrupted in all 124 genotyped Sunda pangolins and in three jerboa species.

## Significance if true

The inhibitory receptor PD-1 is an immune checkpoint that keeps T cells from attacking healthy tissue, and cancer drugs that block it can cause autoimmunity. PD-1 is conserved from sharks to humans [1]. If the conjecture is correct, some pangolins and some rodents of the jerboa family would nevertheless spend their whole lives without this receptor. These distantly related mammals would have lost the checkpoint independently and tolerated its absence in the wild. Their T cells could reveal other ways in which mammals prevent autoimmunity.

## Summary

PD-1 is conserved from sharks to humans [1], and BALB/c mice that lack it develop fatal autoimmune cardiomyopathy [2]. Nevertheless, an automated genome screen [3] gave weak evidence that the Sunda pangolin has lost the gene. Population genomes now show that *PD-1* exon 1, including the start codon, is deleted in all 124 genotyped Sunda pangolins but retained in Chinese pangolins. In Temminck’s ground pangolin, the gene is disrupted by a separate mutation, a frameshift. Among jerboas, *PD-1* is frameshifted in all three sampled species of *Dipus* and was not detected in two individuals of the related genus *Jaculus*. Consistent with gene loss, RNA-seq did not detect spliced *PD-1* mRNA in Sunda pangolins or in the one *Dipus* examined. Two pangolin lineages and two jerboa genera may thus live without a working PD-1 checkpoint, after at least three separate losses of the gene (Fig. 1a, c).

![An intact PD-1 gene gives a typical mammal’s T cells a checkpoint against autoimmunity, whereas the gene is partly deleted, frameshifted or undetected in two pangolin lineages and two jerboa genera, whose T cells may lack PD-1, and bar charts show exon 1 in Chinese but not Sunda pangolins and no PD-1 RNA reads in the one Dipus jerboa examined.](figures/figure.svg)

**Fig. 1.** Two pangolin lineages and two jerboa genera may lack PD-1, an inhibitory receptor that prevents autoimmunity by keeping T cells from attacking healthy tissue. (a) The main *PD-1* mutations (crosses, positions not to scale) and the gene’s apparent absence in *Jaculus* suggest at least three separate losses, counting jerboas once. The *Dipus* animals span three species. Whether another checkpoint compensates is unknown. Solid outlines mark observations, whereas dashed outlines mark what is proposed, expected, or undetected. (b) *PD-1* exon 1, including the start codon, is present in all 69 control samples from Chinese pangolins, which retain the gene, but in none of 124 Sunda pangolins. (c) RNA-seq of pooled tissues from one *Dipus* yielded no *PD-1* reads, although the pool contained T cells. The expected minimum of 56 reads is the lowest count predicted from ratios of *PD-1* to T-cell marker genes in five spleens of other rodents.

## Outcome

_None._

## Evidence

### E1. Genome sequences show that *PD-1* is disrupted by a deletion in every genotyped Sunda pangolin and by a frameshift in Temminck’s ground pangolin.

Population genomes [4] and other public sequencing runs were reanalyzed to genotype *PD-1* in pangolins. All 124 Sunda pangolins (*Manis javanica*) with sufficient data carried the same deletion, which was absent from all 69 Chinese pangolin samples (Fig. 1b). This 5,163-bp deletion removes exon 1, including the start codon and signal peptide, and probably also the promoter. It was homozygous in all 29 Sunda pangolins genotyped from raw reads. The deletion also occurred in samples labeled as two close relatives, the Palawan pangolin and *Manis mysteria*, and is therefore older than the Sunda pangolin as a species. In Sunda pangolins, both *PD-1* and the ligand gene *PD-L1* carried further mutations. Wherever the rest of *PD-1* could be examined, it was disrupted either by a second deletion or by three frameshifts and a stop codon. *PD-L1*, which the automated screen also listed as lost [3], was frameshifted in nearly all animals and remained intact on only about 2–4% of sampled chromosomes. *PD-1* is also disrupted in an African species, Temminck’s ground pangolin, but by a different mutation, a 1-bp frameshift (Fig. 1a). This frameshift was present in the genome assembly and in all three sequencing runs, which did not contain any reads of the intact allele. These results point to separate losses of *PD-1* in two pangolin lineages.

**Limitations.** Mutations in sampled pangolins do not rule out undetected intact *PD-1* copies. The loss in Temminck’s ground pangolin rests on at most three animals, so up to about 45% of alleles could be intact.

- **Data:** Pangolin genome data (D4)
- **Inputs:** For Sunda pangolins, three assemblies (GCF_040802235.1, GCA_014570535.1, GCA_001685135.1), contigs of 78 animals (PRJNA529540, PRJNA1332899, PRJNA256023, PRJNA512907, PRJNA529512, PRJNA1114675) and of 17 further animals (PRJNA1491543, PRJNA1289811), and raw reads of 30 animals (PRJNA1240953), of which 29 could be genotyped. For Chinese pangolins, contigs of 69 samples, of which 16 (PRJNA529540, PRJNA1332899, PRJNA529513) belong to the closely related *Manis aurita* [5] or carry its *PD-L1*. Further data filed as Chinese pangolin, comprising raw reads (including PRJNA1144830, SRR9018607, and SRR9018603) and assemblies (including GCF_030020395.1, GCA_014570555.1, and GCA_024244205.1). Eight Palawan pangolins (PRJNA1289811), 38 *M. mysteria* runs, 20 Indian pangolin runs (PRJNA962256), and three runs and one assembly of Temminck’s ground pangolin. Gene-loss calls from an automated screen [3] that used the annotation program TOGA [6].
- **Method:** A custom program aligned coding exons of related species to the assemblies. The 78 Sunda animals and 69 Chinese samples were assigned to species by sequence, whereas the other DNA runs kept their submitters’ labels. A genotype call required three read pairs or, in contigs, at least two allele-specific k-mers without a conflicting one. Binomial 95% upper bounds were calculated for the frequency of undeleted *PD-1*, and the frequency of intact *PD-L1* was estimated by likelihood. The interpretation of each outcome was specified in advance. Analyses of the second deletion and of Chinese and Indian *PD-L1* were exploratory, and the further Sunda, Palawan, *M. mysteria*, and Indian runs were chosen post hoc.
- **Outputs:** The genotype of each animal, with its supporting read pairs or k-mers. Upper bounds on the frequencies of undeleted *PD-1* and intact *PD-L1*.

### E2. Genome contigs and raw DNA reads show that *PD-1* is also disrupted in three species of *Dipus* jerboas.

In the *Dipus* genome assembly, *PD-1* carries four mutations: two frameshifts in the ligand-binding V domain, a stop codon at Arg231, and a cysteine in place of the signaling residue Tyr248 (Fig. 1a). Each was confirmed in contigs from 44–66 of the 76 genomes searched, in all three *Dipus* species, and intact versions were not found. Because contigs can hide a second allele, raw reads from 28 further animals were also examined. One frameshift was present in 438 read pairs and the other in 395, whereas intact *Dipus* sequence was not found at either site. Two lone intact read pairs in these animals match a five-toed jerboa and a gerbil better than *Dipus*, suggesting contamination. Extending the k-mer count to 112 animals added no further intact read pairs. By contrast, three other jerboa species and a jumping mouse retain an open *PD-1* reading frame through the transmembrane segment, although different mutations might disable the PD-1 pathway in two of these jerboas. *Dipus* also has mutations in the genes for both PD-1 ligands, PD-L1 and PD-L2 [7]. Most *Dipus* animals share a *PD-L1* stop codon with the two sequenced individuals of a related jerboa, *Jaculus*, and *PD-L2* is frameshifted in both genera; an automated screen had listed both ligand genes as lost in *Jaculus* [3]. Like the Sunda pangolin, *Dipus* may thus lack a working PD-1 checkpoint.

**Limitations.** Intact *PD-1* could still persist on up to about 5.4–5.8% of *Dipus* chromosomes, possibly more given kinship or population structure.

- **Data:** *Dipus* genome runs (D1); *Jaculus* assemblies and runs (D2); Jerboa relative assemblies (D3)
- **Inputs:** The *Dipus* assembly (GCA_036346955.1) and Logan contigs of 76 genomes of *D. deasyi*, *D. sowerbyi*, and *D. sagitta* (PRJNA931436, SRR13341556). Raw reads of 28 wild *Dipus* from one project (PRJCA039847) and, for the extended count, of 112 *Dipus* (these 28, SRR13341556, and all 83 runs of PRJNA931436). Assemblies of *Jaculus* (GCF_020740685.1, GCA_020740715.1), two five-toed jerboas (GCA_036365145.1, GCA_004027895.1), a pygmy jerboa (GCA_040869305.1), and a meadow jumping mouse (GCA_004024765.1).
- **Method:** Coding exons of related species were aligned to the assemblies with a custom program. Contigs and raw reads were searched for exact k-mers (24–31 nucleotides) of the mutant and intact sequences. In the extended count, 26 runs were searched in part. The comparative tests comprised a screen of 62 T-cell genes for compensating changes, a genome-wide screen, dN/dS estimates, and counts of lost genes. The interpretation of each outcome for the contigs and the 28 animals was specified in advance, whereas contig counts by species were exploratory. The comparison of *Jaculus* *PD-L1* exons was also exploratory.
- **Outputs:** Counts of mutant and intact read pairs for each animal and site. Upper bounds (95%) on the frequency of intact alleles.

### E3. Genome assemblies and raw DNA reads of two *Jaculus* jerboas did not reveal *PD-1*, and in one animal the chromosome ends where the gene should lie.

*PD-1* exons were not found in any of the three public genome assemblies of the lesser Egyptian jerboa (*Jaculus jaculus*), a relative of *Dipus*. Because assemblies can omit genes, *PD-1* was also sought in raw reads from the two animals sequenced for these assemblies. In the animal that supplied the reference genome, the control genes *CTLA4* and *CD28* were readily detected, each with 137–171 read pairs per short-read library. By contrast, only seven read pairs in total resembled *PD-1*, and all were assigned to contaminating DNA or an unrelated locus. Sequencing can underrepresent GC-rich DNA, so in the other animal *PD-1* was compared with control exons of similar GC content. These controls predicted 2,279 read alignments to *PD-1*, but only 65 short alignments were found. The gene was thus not detected in either animal (Fig. 1a), and the reference genome suggests why. The usual position of *PD-1*, beside *NEU4*, is occupied by an array of tandem repeats that ends in a telomere. At least 24 long reads ran from this array directly into telomeric sequence, all in the orientation of a chromosome end. *PD-1* was therefore probably lost at a break that became the end of the chromosome.

**Limitations.** *PD-1* could persist undetected if it has diverged substantially or lies in unsampled DNA. The searches were not cleanly negative, as reads from one jerboa passed the detection cutoff but were judged a repeated motif.

- **Data:** *Jaculus* assemblies and runs (D2); *Dipus* genome runs (D1); Jerboa relative assemblies (D3)
- **Inputs:** The three *J. jaculus* assemblies public by December 2026 (GCF_020740685.1, GCA_020740715.1, GCA_000280705.1) and contigs of 33 DNA runs (PRJNA1008662, PRJNA72445). For the reference animal, 835 million short reads (SRR25748129, SRR25748130) and two long-read runs (SRR25748135, SRR25748138), with all 15 long-read runs (SRR25748123–SRR25748127, SRR25748131–SRR25748140) for the chromosome end (NC_059105.1). For the nonreference animal, 23 short-read runs (PRJNA72445, 412 Gb). Control runs of *Dipus* (SRR13341556) and the five-toed jerboa *Orientallactaga bullata* (SRR7704802).
- **Method:** In the read-by-read search, custom programs compared the reads of four reference-animal runs (3 of the 33 and one other) with the *PD-1* of other species. For the nonreference animal, alignments of at least 40 nucleotides and 80% identity were counted, with T-cell receptor beta constant exons as the control. The expected count was calculated from the ratio of *PD-1* to control reads in *O. bullata*. The detection cutoff was three reads, from at least two runs, that matched jerboa or jumping mouse *PD-1* better than mouse or rat *PD-1*. Long reads were assigned to the array by exact sequence matches, and those that left it without telomeric repeats were aligned to the assembled chromosomes (including NC_059103.1 and NC_059106.1). Thresholds, controls, and the 33-run search were specified in advance, whereas the identification of contaminants and the repeated-motif interpretation were exploratory.
- **Outputs:** Candidate *PD-1* reads, their assigned sources, and control-gene counts for each run. The number, position, and length of alignments for each animal.

### E4. RNA-seq did not detect spliced *PD-1* mRNA in Sunda pangolins or in the one *Dipus* examined, whereas relatives of both express the gene.

Spliced *PD-1* mRNA was sought in contigs from RNA-seq libraries of two pangolin species. It was found in 4 of 18 libraries from the Chinese pangolin, which retains the gene, but in none of the 277 libraries from the Sunda pangolin (Fig. 2a). A separate count of raw reads showed the same difference, as did a comparison restricted to projects that sampled both species. This absence of spliced mRNA in Sunda pangolins is consistent with the exon 1 deletion described in evidence 1, which probably also removes the promoter. Sunda pangolins do transcribe the ligand gene *PD-L1*, as reported earlier [8], but most libraries with its spliced mRNA showed only the frameshifted allele. In *Dipus*, mRNA from both genes was sought in bulk RNA-seq of spleen and five other tissues pooled from one animal. This pool contained T cells, as shown by 1,545 reads of the marker *CD3E* (Fig. 2b). Judging from five spleens of other rodents, the levels of two immune-cell markers in this pool predict 108–860 *PD-1* reads and 97–430 *PD-L1* reads. However, the pool did not yield any reads of either gene.

![Two bar charts above animal silhouettes show spliced PD-1 mRNA in 4 of 18 Chinese pangolin libraries but 0 of 277 Sunda pangolin libraries, and PD-1 reads in five rodent spleens but none in one Dipus jerboa, where 108 to 860 were expected.](figures/ev-rna-chart.svg)

**Fig. 2.** RNA-seq detected no spliced *PD-1* mRNA in Sunda pangolins or one *Dipus* jerboa, whereas relatives express the gene. (a) Spliced *PD-1* occurred in 4 of 18 libraries from control Chinese pangolins, which retain the gene, but in none of 277 Sunda libraries. (b) The controls are five spleen libraries from other rodents, which yielded 0.56, 0.14, 0.089, 0.083, and 0.070 *PD-1* reads per read of the T-cell marker *CD3E*. The *Dipus* library, which combines six tissues from one animal, yielded 1,545 *CD3E* reads but no *PD-1* reads. The control ratios predict 108–860 *PD-1* reads in this pool, although ratios to other T-cell markers predict as few as 56.

**Limitations.** Missing mRNA could reflect low immune activation or limited detection rather than gene loss. Unspliced *PD-1* sequence, from RNA or possibly DNA, did appear in 54 of the 277 Sunda pangolin libraries. In both pangolins and jerboas, checkpoint loss is inferred from DNA and RNA sequences alone, with proteins and phenotypes untested.

- **Data:** Rodent RNA runs (D6); Pangolin RNA libraries (D5)
- **Inputs:** Contigs of 277 Sunda pangolin libraries from 20 projects (including PRJNA845961, PRJNA901878, and PRJNA939083) and of 18 Chinese pangolin libraries from five projects. Raw reads of 243 Sunda libraries, with Chinese pangolin controls. Short-read (SRR13341558, 355.4 million reads) and long-read (SRR13341559) RNA-seq of the same *Dipus* individual. Spleen RNA-seq of *O. sibirica* (SRR13319724), a pygmy jerboa (SRR29313569), a gerbil (SRR13341586), and mice (SRR11080309, SRR11080312).
- **Method:** Pangolin contigs were searched with 31-mers spanning five *PD-1* splice junctions, and a library was included if it contained at least two splice-junction k-mers from *PTPRC*, *CD74*, *GAPDH*, or *CD3E*. In the raw-read count, seven libraries filed as Sunda pangolin, four of them with spliced *PD-1* (three across exons 2–5), were assigned to the Chinese pangolin by sequence. *Dipus* reads were retained and aligned if they had two collinear 13-nucleotide matches to a coding-exon probe. Expected counts were calculated from the ratios of *PD-1* and *PD-L1* to the immune-cell markers *CD3E* and *CD74* in the five spleens. The interpretation of each outcome was specified in advance. The rules for counting libraries, spliced *PD-L1* and unspliced RNA were exploratory, as was the comparison within projects.
- **Outputs:** *PD-1* splice junctions, unspliced exon sequence, T-cell marker depth, and *PD-L1* allele for each pangolin library. Observed and expected reads for each gene in *Dipus*.

## Validation

_None._

## Follow-ups

*If some pangolins and jerboas live without the PD-1 immune checkpoint…*

### Q1. Can losing the virus sensors MDA5 and cGAS, as pangolins have, make PD-1 deficiency tolerable?

Innate and adaptive immunity may evolve together, with fewer triggers of inflammation permitting fewer restraints on T cells. In humans, sensing of a cell’s own double-stranded RNA is implicated in inflammatory diseases [9]. Pangolins lack MDA5 [10], which detects such RNA, and have lost the DNA sensor cGAS [11], so their self-reactive T cells might stay dormant, leaving each pangolin lineage free to keep or lose PD-1. An answer could show whether these sensors help provoke autoimmunity in other mammals deprived of PD-1.

### Q2. Have some jerboas compensated for losing PD-1 by turning down T-cell receptor signaling?

Because PD-1 protects not only tissues but T cells themselves, its loss could change how animals endure long infections. In chronically infected mice, PD-1 shielded antiviral T cells from overstimulation [12]. Without it, the stem-like T cells that sustain such responses adapted by weakening T-cell receptor signaling [13] instead of raising other inhibitory receptors, but regenerated less well on restimulation. Jerboas lacking PD-1, compared with relatives that keep the gene, could show whether evolution took the same route and overcame its cost.

### Q3. Do other checkpoints, such as CTLA-4 and LAG-3, compensate to maintain immune tolerance in these animals?

Species that lack a major brake on T cells offer a natural test of whether one safeguard against autoimmunity can replace another. In mice, CTLA-4 prevents fatal tissue destruction [14], and LAG-3 can avert lethal autoimmunity when PD-1 is absent [15]. Similarly, regulatory T cells lacking PD-1 become more suppressive through a compensatory network of inhibitory receptors [16]. Comparing pangolins with jerboas could show whether separate losses of PD-1 led to the same backup checkpoint or to different routes to tolerance.

## Data sources

### D1. *Dipus* genome runs

Whole-genome DNA of wild *Dipus* of three species and the assembled animal

- [PRJNA931436](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA931436)
- [SRR13341556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341556)
- [GCA_036346955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036346955.1/)
- [PRJCA039847](https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA039847)

### D2. *Jaculus* assemblies and runs

Lesser Egyptian jerboa genome assemblies and DNA sequencing runs of two animals

- [GCF_020740685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020740685.1/)
- [GCA_020740715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020740715.1/)
- [GCA_000280705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000280705.1/)
- [PRJNA1008662](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008662)
- [PRJNA72445](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA72445)

### D3. Jerboa relative assemblies

Genomes of *Orientallactaga sibirica*, *O. bullata*, a pygmy jerboa, and a meadow jumping mouse

- [GCA_036365145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036365145.1/)
- [GCA_004027895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004027895.1/)
- [GCA_040869305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040869305.1/)
- [GCA_004024765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004024765.1/)

### D4. Pangolin genome data

Assemblies, resequenced genomes, and reads of Sunda, Chinese, Palawan, Indian, Temminck’s ground, and tree pangolins (PRJEB38078 is a gut metagenome study with one ground pangolin sample)

- [PRJNA529540](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA529540)
- [PRJNA1332899](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1332899)
- [PRJNA1240953](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1240953)
- [PRJNA1144830](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1144830)
- [PRJNA1289811](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1289811)
- [PRJNA1491543](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1491543)
- [PRJNA962256](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA962256)
- [PRJNA298142](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA298142)
- [PRJNA512907](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA512907)
- [PRJNA795390](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA795390)
- [PRJNA1284350](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1284350)
- [PRJNA490788](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA490788)
- [PRJNA399460](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA399460)
- [PRJNA1129867](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1129867)
- [PRJNA1014914](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1014914)
- [PRJEB38078](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB38078)
- [GCF_040802235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040802235.1/)
- [GCA_014570535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014570535.1/)
- [GCA_001685135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001685135.1/)
- [GCF_030020395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030020395.1/)
- [GCA_032201145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032201145.1/)
- [PRJNA1114675](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1114675)

### D5. Pangolin RNA libraries

RNA of Sunda and Chinese pangolin organs, mostly from virus studies

- [PRJNA845961](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA845961)
- [PRJNA901878](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA901878)
- [PRJNA939083](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA939083)
- [PRJNA610466](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA610466)
- [PRJDB38666](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB38666)
- [PRJNA793740](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA793740)
- [PRJNA1114675](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1114675)

### D6. Rodent RNA runs

Pooled six-tissue *Dipus* RNA and spleen RNA of five other rodents

- [SRR13341558](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341558)
- [SRR13319724](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13319724)
- [SRR29313569](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29313569)
- [SRR13341586](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13341586)
- [SRR11080309](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080309)
- [SRR11080312](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11080312)

## References

1. Kondo et al. 2025, Frontiers in Immunology. “PD-1 is conserved from sharks to humans: new insights into PD-1, PD-L1, PD-L2, and SHP-2 evolution.” *PD-1* was found in sharks and bony fish with conserved ITIM/ITSM regions, though ectodomain motifs deteriorated in ray-finned fish and the ITSM threonine was absent basally. [Link](https://doi.org/10.3389/fimmu.2025.1573492)
2. Nishimura et al. 2001, Science. “Autoimmune Dilated Cardiomyopathy in PD-1 Receptor-Deficient Mice.” PD-1 deficiency in BALB/c mice, but not RAG-2-deficient mice, caused autoantibody-associated dilated cardiomyopathy and sudden death from congestive heart failure. [Link](https://doi.org/10.1126/science.291.5502.319)
3. Kontopoulos et al. 2026, Genome Biology and Evolution. “Lack of Evidence for Gene-Level Convergence Linked to Evolutionary Shifts in Torpor Among Placental Mammals.” Screened gene loss, selection, and rate shifts across 190 placental genomes, finding clade-specific gene–torpor associations and no single gene explaining most torpor shifts. [Link](https://doi.org/10.1093/gbe/evag216)
4. Hu et al. 2020, National Science Review. “Genomic consequences of population decline in critically endangered pangolins and their demographic histories.” Genomes of 74 Malayan pangolins (*Manis javanica*) were resequenced at about 15-fold coverage and deposited under NCBI project PRJNA529540, alongside 23 Chinese pangolins. [Link](https://doi.org/10.1093/nsr/nwaa031)
5. Koju et al. 2026, Communications Biology. “Revalidation of *Manis aurita* based on integrative genomic and morphological evidence.” Revalidates *Manis aurita*, the Himalayan pangolin, as a species distinct from *M. pentadactyla*, from genomic and morphological evidence. [Link](https://doi.org/10.1038/s42003-026-10314-9)
6. Kirilenko et al. 2023, Science. “Integrating gene annotation with orthology inference at scale.” Introduced TOGA, which combined gene annotation and orthology inference from genome alignments, detected gene losses, and was applied to 488 mammal and 501 bird assemblies. [Link](https://doi.org/10.1126/science.abn3107)
7. Philips et al. 2019, Journal of Biological Chemistry. “The structural features that distinguish PD-L2 from PD-L1 emerged in placental mammals.” Phylogenetic and binding analyses showed PD-L2’s W110 ‘elbow’ and C–D ‘latch’, underlying its threefold PD-1 affinity advantage over PD-L1, arose together in placental mammals. [Link](https://doi.org/10.1074/jbc.ac119.011747)
8. Ahmad et al. 2020, Aging. “Adaptive selection in the evolution of programmed cell death-1 and its ligands in vertebrates.” Tissue qRT-PCR across five vertebrates, by its text, showed *PD1* transcripts only in chicken, while *PD-L1* was expressed in most tissues of nearly all species, including Sunda pangolin. [Link](https://doi.org/10.18632/aging.102827)
9. Li et al. 2022, Nature. “RNA editing underlies genetic risk of common inflammatory diseases.” Human risk variants for inflammatory diseases were associated, in aggregate, with reduced editing of nearby double-stranded RNAs and with interferon responses, consistent with unedited RNA activating MDA5. [Link](https://doi.org/10.1038/s41586-022-05052-x)
10. Fischer et al. 2020, Frontiers in Immunology. “Pangolins Lack IFIH1/MDA5, a Cytoplasmic RNA Sensor That Initiates Innate Immune Defense Upon Coronavirus Infection.” A comparison of three pangolin species found the MDA5 gene, *IFIH1*, inactivated and the sensor ZBP1 lost, whereas three RNA-sensing Toll-like receptors were conserved, as was RIG-I except in the tree pangolin. [Link](https://doi.org/10.3389/fimmu.2020.00939)
11. Deng et al. 2024, Scientific Reports. “An RNA-Seq analysis of coronavirus in the skin of the Pangolin.” In the virus-infected skin of one pangolin, pathways downstream of previously reported pseudogenes, including *IFIH1*, *cGAS*, and *STING*, were not upregulated. [Link](https://doi.org/10.1038/s41598-024-51261-x)
12. Odorizzi et al. 2015, The Journal of Experimental Medicine. “Genetic absence of PD-1 promotes accumulation of terminally differentiated exhausted CD8+ T cells.” In mice with chronic viral infection, CD8 T cells lacking PD-1 proliferated more in the second week but later survived less well, and terminally differentiated cells accumulated. [Link](https://doi.org/10.1084/jem.20142237)
13. Charmoy et al. 2026, Frontiers in Immunology. “Memory-like CD8+ T cells lacking PD-1 adapt to persistent stimulation by reducing TCR signal transduction rather than increasing exhaustion.” During chronic viral infection, stem-like CD8 T cells lacking PD-1 persisted and reduced T-cell receptor signaling rather than raising other inhibitory receptors, but regenerated less well on restimulation. [Link](https://doi.org/10.3389/fimmu.2026.1743170)
14. Tivol et al. 1995, Immunity. “Loss of CTLA-4 leads to massive lymphoproliferation and fatal multiorgan tissue destruction, revealing a critical negative regulatory role of CTLA-4.” Mice lacking CTLA-4 developed lymphoproliferative disease with multiorgan tissue destruction, including severe myocarditis and pancreatitis, and died by three to four weeks of age. [Link](https://doi.org/10.1016/1074-7613%2895%2990125-6)
15. Woo et al. 2011, Cancer Research. “Immune Inhibitory Molecules LAG-3 and PD-1 Synergistically Regulate T-cell Function to Promote Tumoral Immune Escape.” Mice lacking either PD-1 or LAG-3 showed minimal immunopathology, whereas mice lacking both lost self-tolerance and developed ultimately lethal autoimmune infiltrates in multiple organs. [Link](https://doi.org/10.1158/0008-5472.can-11-1620)
16. Lim et al. 2025, Nature Immunology. “PD-1 receptor deficiency enhances CD30+ Treg cell function in melanoma.” PD-1 deficiency enhanced regulatory T cell function through a compensatory network of coinhibitory receptors, in which CD30 drove suppression within the tumor microenvironment. [Link](https://doi.org/10.1038/s41590-025-02172-0)

## Related conjectures

- [14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes](../../08-animals-and-humans/014-jerboas-that-may-lack-gamma-delta-t-cells/conjecture.md)
- [38. Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells](../../08-animals-and-humans/038-disrupted-immune-genes-in-hummingbirds/conjecture.md)
- [229. Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice](../../08-animals-and-humans/229-frogs-that-may-lack-brca1/conjecture.md)
- [273. Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals](../../08-animals-and-humans/273-hair-cell-gene-loss-in-mammals/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1 (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/252

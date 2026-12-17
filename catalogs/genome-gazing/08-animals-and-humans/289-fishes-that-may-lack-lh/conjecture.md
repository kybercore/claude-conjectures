---
id: 289
title: "Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Gene evolution", "Signaling and physiology", "Marine", "Gene gain and loss", "Gene loss", "Signaling", "Germline", "Fishes", "Evolutionary genomics", "Reproductive endocrinology", "gene loss", "gonadotropins", "deep-sea fishes", "lanternfishes, deep-sea lizardfishes, giant oarfish, moray cods, coelacanths", "Animals", "Genes and RNA", "Evolution", "Proteins", "Genomes", "DNA reads", "RNA reads"]
related: [79, 252, 229, 14]
version: 2
released_at: "2026-12-17T16:21:55Z"
source: "https://conjectures.claude.com/genome-gazing/289"
---

# 289. Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation

## Teaser

Luteinizing hormone (LH) normally triggers ovulation, yet the gene for its beta subunit was not detected in lanternfishes and is disrupted in moray cods.

## Significance if true

Vertebrate reproduction typically depends on two pituitary hormones, the gonadotropins. In fishes (and humans), follicle-stimulating hormone (FSH) drives gonadal growth, and luteinizing hormone (LH) triggers oocyte maturation and ovulation. However, a gene needed to make LH appears missing or disrupted in lanternfishes, deep-sea lizardfishes, moray cods, and the giant oarfish. If the conjecture is correct, these fishes would ovulate without the usual trigger, whereas coelacanths would reproduce without intact FSH. Even a hormone central to fertility could therefore become dispensable during evolution.

## Summary

LH and FSH share an alpha subunit but have distinct beta subunits, encoded by *LHB* and *FSHB*. Although some reptiles are thought to use only one gonadotropin [1][2], fishes generally use both, and female zebrafish and medaka are infertile without *LHB* [3][4][5]. Yet searches of about 800 fish genomes now reveal four lineages in which this gene appears damaged or missing. It is disrupted in moray cods and possibly in the giant oarfish, and it was not detected in lanternfishes or deep-sea lizardfishes (here including relatives such as barracudinas; Fig. 1a). Nor was it detected in raw DNA reads pooled from 22 lanternfish genera, although 184 of these reads matched the related control gene *TSHB* (Fig. 1b). The two coelacanth species instead share an apparent truncation of *FSHB*. Four fish lineages may thus reproduce without LH, and coelacanths without intact FSH (Fig. 1a).

![In most fishes the LHB and FSHB genes yield LH for ovulation and FSH for gonadal growth, whereas LHB is undetected in lanternfishes and deep-sea lizardfishes and disrupted in moray cods and possibly the giant oarfish, and FSHB appears truncated in coelacanths, with bars showing 0 LHB against 184 control reads in lanternfishes and 0 FSHB against 25 LHB 5′-exon reads in a coelacanth.](figures/figure.svg)

**Fig. 1.** Four fish lineages may lack luteinizing hormone (LH), and coelacanths may lack intact follicle-stimulating hormone (FSH). (a) The hormones share an alpha subunit, whereas *LHB* and *FSHB* encode their distinct beta subunits. Breaks in these genes (not to scale) mark deletions or frameshifts. Solid lines show observations, and dashed lines show proposed outcomes or undetected sequence. Fishes lacking LH would still ovulate via an unknown trigger (?), and coelacanths would still reproduce. (b) Bars count pooled raw DNA reads matching *LHB* or the related gene *TSHB*, a control for sequencing depth. Lanternfishes gave 0 *LHB* and 184 *TSHB* reads, compared with 58 and 53 in control fishes (shallow-water lizardfishes and flagfins, which retain *LHB*). (c) Both coelacanth species appear to retain only a 3′ fragment of *FSHB*. In *Latimeria chalumnae* (94 Gb of reads), 25 raw DNA reads matched the 5′ exon of the control gene *LHB*, but none matched that of *FSHB* after four *TSHB*-like reads were reassigned. Highly diverged copies of *LHB* or *FSHB* could escape detection.

## Outcome

_None._

## Evidence

### E1. In genome assemblies, *LHB* is undetected in lanternfishes and deep-sea lizardfishes, disrupted in moray cods, and possibly disrupted in the giant oarfish.

Protein profile searches did not detect the LH beta subunit gene, *LHB*, in any of seven lanternfish and five deep-sea lizardfish genomes. A second search, based on the conserved spacing of the subunit’s cysteines, recovered the gene from all 11 fishes used as positive controls but again from neither lineage. An assembly gap could have hidden the gene, yet its ancestral locus is gap-free and lacks *LHB* in four lanternfish genera and three deep-sea lizardfish genomes. Some lanternfishes do carry two copies of the related gene *FSHB*, but a gene tree showed that neither copy is a diverged *LHB*. In moray cods, by contrast, *LHB* is still recognizable but contains two deletions and a frameshift, which are shared by two independently sequenced species. Neither species has a detectable duplicate of the gene, such as the one that replaces *LHB* in New World monkeys [6]. In the giant oarfish, a single-nucleotide deletion in *LHB* shifts the reading frame and removes the last 2 of the beta subunit’s 12 cysteines. All four lineages may therefore lack a functional *LHB* (Fig. 1a).

**Limitations.** Failure to detect *LHB* does not prove its loss, because the gene could have moved and diverged beyond recognition. In several other fishes that had seemed to lack *LHB*, better data revealed the gene.

- **Data:** Lanternfish and lizardfish genomes (D2); Oarfish and ribbonfish genomes (D4); NCBI genome assemblies
- **Inputs:** Seven lanternfish and five deep-sea lizardfish genomes, two further lanternfish genomes (GCA_987222375.1, GCA_987459045.1), and, as positive controls, genomes of 11 fishes that retain *LHB*. Genomes of two moray cod species (*Muraenolepis*; GCA_027704905.1, GCA_900302325.1). The genome (GCA_900302585.1) and reads (ERR1473891 [7]) of one giant oarfish (*Regalecus glesne*), with genomes (GCA_060712675.1, GCA_060712655.1) or reads (SRR19548337, SRR38066809) of three relatives. Lanternfish *FSHB* copies from GCF_963280865.1, GCF_963454915.1, and GCF_963921795.1.
- **Method:** The four lineages were identified in exploratory searches of about 800 fish genomes. *LHB* was sought with protein profiles and, in a partly different set of genomes, with a custom program that detects conserved cysteine spacing. Its ancestral locus was examined by synteny around the flanking gene *COX20*, and the lanternfish *FSHB* copies were placed in a gene tree. The genomes were also searched for the two LH receptor genes of fishes [8].
- **Outputs:** For each genome, whether *LHB* and the LH receptor genes are intact, disrupted, or undetected, and whether the ancestral locus has gaps. For each lanternfish *FSHB* copy, its position in the gene tree.

### E2. Pooled raw DNA reads, which do not depend on genome assembly, also show no detectable *LHB* in lanternfishes.

In shallow-water lizardfishes and flagfins, which retain *LHB*, similar numbers of pooled raw DNA reads matched this gene (58) and the related gene *TSHB* (53), a control for sequencing depth. By contrast, a sequencing survey of 22 lanternfish genera gave 184 reads for *TSHB* but none for *LHB* (Fig. 1b). In a separate search with different query sequences (controls, 88 *LHB* and 113 *TSHB* matches, both exons summed; lanternfishes, 0 and 431), the imbalance recurred in 23 genera of deep-sea lizardfishes, with 364 *TSHB* matches but only 2 isolated *LHB* matches (Fig. 2). These ratios are rough, because some species have two *TSHB* genes. A second kind of search compared the number of *LHB* reads with the number predicted from sequencing depth. On average, the two numbers were about equal in five fishes that retain the gene. For 14 lanternfish and 9 deep-sea lizardfish species, sequencing depth predicted a total of 1,049 *LHB* reads per exon, but the only read found was a contaminant from a newt. Even nanopore reads, which recover the *LHB* that bird assemblies omit [9], did not reveal the gene in four closely related lanternfishes or one deep-sea lizardfish. The raw reads thus argue against assembly gaps as the cause of the gene’s apparent absence.

![Paired bars show 88 LHB and 113 TSHB matches in control fishes, 0 and 431 in lanternfishes, and 2 and 364 in deep-sea lizardfishes.](figures/ev-reads-chart.svg)

**Fig. 2.** Raw DNA reads show no detectable luteinizing hormone beta gene (*LHB*) in lanternfishes, arguing against assembly gaps as the cause of its apparent absence. Bars count pooled exon matches (from one search, both exons summed) to *LHB* or the related gene *TSHB*, a control for sequencing depth. Control fishes that retain *LHB* (shallow-water lizardfishes and flagfins, top) gave 88 *LHB* and 113 *TSHB* matches. By contrast, lanternfishes (middle) gave no *LHB* matches but 431 *TSHB* matches, and 23 genera of deep-sea lizardfishes (bottom) gave only 2 isolated *LHB* matches but 364 *TSHB* matches.

**Limitations.** A highly diverged *LHB* could still be present but escape detection in read searches. An independent search found only 5 of about 20 expected reads for *FSHB*, a related gene that lanternfishes retain.

- **Data:** NOAA lanternfish survey reads (D1); Deep-sea lizardfish reads (D3); Moray cod reads (D6)
- **Inputs:** NOAA survey runs (SRP313821; about 250 Gb, labeled as 35 lanternfish species and one unidentified lanternfish) and further lanternfish runs, including ERP179558, SRP500492, ERP145724, and SRP514038. Deep-sea lizardfish runs (209 Gb), including SRP313821, SRP491596, SRP522119, ERP160905, ERP160527, ERP155330, and SRP332250. Control runs, including SRP313821 and SRP503205. Reads from 14 lanternfish and 9 deep-sea lizardfish species for the second kind of search. Nanopore reads from four lanternfishes and a pearleye (a deep-sea lizardfish). One moray cod run (SRR17897366).
- **Method:** A custom program searched raw reads for short sequences diagnostic of each gene. The independent search compared beta subunit reads with those of two single-copy genes. Its main criteria were specified in advance, whereas its test for a diverged *LHB* was post hoc. Deep-sea lizardfish families were assessed in a prespecified test that compared short protein matches in assembled reads with the number expected from sequencing depth.
- **Outputs:** Numbers of *LHB*, *TSHB*, and *FSHB* reads, pooled by lineage, and observed and expected matches for each group.

### E3. RNA-seq of nonpituitary lanternfish tissues detects transcripts of *FSHB* and *TSHB* but not of *LHB*.

Although LH is a pituitary hormone, a search for beta subunit transcripts detected *LHB* in 49 of 113 gonad RNA-seq runs from fishes other than lanternfishes (Fig. 3). In lanternfishes, however, the same search did not detect *LHB* in any of the 55 public runs from various tissues, apart from one match that was chorionic gonadotropin from another species. It did find transcripts of the related genes *TSHB* (in 19 runs) and *FSHB* (in 9 runs; Fig. 3). A separate search, which counted reads in nine lanternfish samples, showed the same pattern. One lanternfish species, *Benthosema pterotum*, also yielded spliced transcripts of *FSHB* and of the gene for the alpha subunit, which LH and FSH share. At least one lanternfish therefore transcribes the genes for both subunits of FSH while lacking a detectable *LHB*.

![Bar chart with two fish silhouettes, in which LHB is detected in 49 of 113 gonad RNA-seq runs of other fishes but in 0 of 55 lanternfish runs, where the related genes FSHB and TSHB are detected in 9 and 19 runs.](figures/ev-rna-chart.svg)

**Fig. 3.** RNA-seq of nonpituitary lanternfish tissues did not detect transcripts of *LHB*, which encodes the luteinizing hormone beta subunit. Bars show the percentage of runs with each transcript. In other fishes (top), which served as a control for detection outside the pituitary, *LHB* RNA appeared in 49 of 113 gonad runs. In lanternfishes (bottom), it appeared in none of 55 runs, whereas *FSHB* RNA appeared in 9 and *TSHB* RNA in 19. These two related control genes encode the beta subunits of follicle-stimulating and thyroid-stimulating hormones. However, the lanternfish runs are too shallow to exclude *LHB* expression.

**Limitations.** Shallow sequencing of nonpituitary tissues could miss *LHB* transcripts. An LH beta antiserum did weakly stain pituitaries of lizardfishes or their relatives [10], but the unverified species could be a shallow-water one that retains *LHB*.

- **Data:** Lanternfish RNA-seq runs; Coelacanth testis RNA-seq
- **Inputs:** All 55 public lanternfish RNA-seq runs and 113 gonad runs from other fishes. Nine lanternfish RNA samples for read counts, and three *Benthosema pterotum* samples. One coelacanth testis run (SRR576101).
- **Method:** The 55 lanternfish runs and 113 gonad runs were searched with a cysteine pattern that did not use LH sequences, and matches were scored against profiles of all beta subunit families. The nine samples were searched with short sequences from other fishes. The lanternfish runs were checked for pituitary tissue, with growth hormone, prolactin, somatolactin, and proopiomelanocortin transcripts as markers.
- **Outputs:** Numbers of runs or reads with *LHB*, *FSHB*, or *TSHB* in each dataset, and the identity of spliced transcripts.

### E4. Genomes and DNA reads show that both coelacanth species share an apparent truncation of the other gonadotropin beta subunit gene, *FSHB*.

The coelacanth *Latimeria chalumnae* retains *LHB*, but in a reanalysis of its genome [11], the *FSHB* locus contained only a fragment, the 3′ half of the gene’s last exon (Fig. 1c). The same truncation appeared in a genome from another population and in the second coelacanth species, *L. menadoensis*, whose assembled reads matched the fragment at all 129 nucleotides (Fig. 4). This agreement argues against an assembly error and dates the truncation to before the two species diverged. An intact copy elsewhere in the genome would include the missing 5′ exon. However, this exon was not found in a nearly gapless long-read assembly, even by a search that detects it in almost all nonteleost *FSHB* sequences (488 of 490 genera; Fig. 4). Nor was it found in six separately assembled DNA libraries or in raw *L. chalumnae* reads, although 25 of these reads matched the corresponding *LHB* exon (Fig. 1c). Coelacanths thus appear to lack an intact *FSHB*. Reproduction without FSH has a published precedent in fertile *fshb*-deficient zebrafish [4].

![Aligned gene maps show an intact FSHB above the coelacanths Latimeria chalumnae and L. menadoensis, which both hold only the 3′ half of the last exon, identical at 129 of 129 nucleotides, while the 5′ exon is found in 488 of 490 control genera but not in a coelacanth long-read assembly, six DNA libraries or raw reads.](figures/ev-coelacanth-chart.svg)

**Fig. 4.** Both coelacanth species share an apparent truncation of *FSHB*. Gene maps (not to scale) compare intact *FSHB* from other nonteleost vertebrates (control, top) with *Latimeria chalumnae* genomes and assembled *L. menadoensis* reads (middle). Dashed outlines mark sequence not found. Both species appear to retain only the last exon’s 3′ half, where they match at all 129 nucleotides. An intact copy elsewhere would include the 5′ exon, which was found in 488 of 490 control genera but not in a long-read assembly, six DNA libraries, or raw reads from coelacanths (bottom). However, a highly diverged copy would escape detection.

**Limitations.** A second, highly diverged *FSHB* would escape detection, so coelacanths could still make FSH. The genome search misses *FSHB* in 87 of 131 teleost genera, and *L. chalumnae* retains an FSH receptor gene [8].

- **Data:** Coelacanth genomes and reads (D5); Vertebrate FSHB sequences
- **Inputs:** Genomes of *L. chalumnae* from the Comoros and from Tanzania (GCA_000225785.1, GCA_000325985.2; locus JH126652.1), and a long-read assembly from 2024 (GCF_037176945.1). Raw reads of this species (DRR002500, DRR002501, DRR002506, DRR002510, DRR002515, and DRR002516; 94 of 199 Gb searched) and, counted separately, two runs from *L. menadoensis* (DRP000666; 18 Gb searched). Six DNA libraries that together represent both species. As controls, *FSHB* sequences from 490 genera of land vertebrates, sharks, sturgeons, gar, and lungfish.
- **Method:** The *FSHB* locus was identified by *ARL14EP*, its neighbor in land vertebrates. Custom programs searched the genomes by cysteine spacing, the libraries with a 5′-exon pattern, and the raw reads with short diagnostic sequences. The fragment was compared with *FSHB* and *TSHB* profiles. Analysis of the first genome was exploratory, whereas the tests on the other genomes, *L. menadoensis*, and the libraries were specified in advance, as was a failure threshold of three *FSHB* reads for the raw-read search.
- **Outputs:** The beta subunit exons found in each genome or library, the fragment’s nucleotide identity among three populations, and the number of 5′-exon reads for each gene.

## Validation

_None._

## Follow-ups

*If lanternfishes and several other fishes lack luteinizing hormone, and coelacanths lack intact follicle-stimulating hormone…*

### Q1. Do lanternfishes trigger ovulation with a surge of FSH from cells that once made LH?

Ovulation normally follows an LH surge, but a hormone’s timing may matter more than its identity. Female zebrafish lacking LH fail to spawn [4], yet FSH injected as a surge can make rats ovulate [12] without LH. In the zebrafish pituitary, LH cells form a tighter network than FSH cells [13], so lanternfishes, some with two *FSHB* genes, might achieve a coordinated surge by making FSH in former LH cells. An answer could show whether a cell type can outlive its defining hormone.

### Q2. Has the coelacanth FSH receptor become a second, more sensitive receptor for LH?

Losing a hormone may free its receptor to specialize in detecting another hormone. In zebrafish, ovarian follicle growth requires the FSH receptor but not FSH itself [14], probably because LH can activate both that receptor and its own [15]. The coelacanth retains both receptor genes [8], so its FSH receptor might have evolved to drive follicle growth at low LH levels, leaving the LH receptor to detect an ovulatory surge. The answer could reveal whether one hormone at two concentrations has replaced two hormones in coelacanths.

## Data sources

### D1. NOAA lanternfish survey reads

Raw DNA reads of survey runs covering 22 lanternfish genera

- [SRP313821](https://www.ncbi.nlm.nih.gov/sra/?term=SRP313821)

### D2. Lanternfish and lizardfish genomes

Public genome assemblies of lanternfishes, deep-sea lizardfishes, an oarfish, a ribbonfish, and two moray cods searched for *LHB*

- [GCA_987459045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_987459045.1/)
- [GCA_987222375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_987222375.1/)
- [GCA_049308485.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049308485.2/)
- [GCA_039105355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039105355.1/)
- [GCF_963924005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963924005.1/)
- [GCA_965279225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965279225.1/)
- [GCA_048564785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048564785.1/)
- [GCA_060712675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712675.1/)
- [GCA_060712655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712655.1/)
- [GCA_027704905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027704905.1/)
- [GCA_900302325.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900302325.1/)
- [GCF_963280865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963280865.1/)
- [GCF_963454915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963454915.1/)
- [GCF_963921795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963921795.1/)
- [GCF_951216825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_951216825.1/)
- [GCF_964188405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964188405.1/)

### D3. Deep-sea lizardfish reads

Raw DNA reads of deep-sea lizardfishes and shallow controls

- [SRP491596](https://www.ncbi.nlm.nih.gov/sra/?term=SRP491596)
- [SRP522119](https://www.ncbi.nlm.nih.gov/sra/?term=SRP522119)
- [ERP160905](https://www.ncbi.nlm.nih.gov/sra/?term=ERP160905)
- [ERP160527](https://www.ncbi.nlm.nih.gov/sra/?term=ERP160527)
- [ERP155330](https://www.ncbi.nlm.nih.gov/sra/?term=ERP155330)
- [SRP332250](https://www.ncbi.nlm.nih.gov/sra/?term=SRP332250)
- [SRP503205](https://www.ncbi.nlm.nih.gov/sra/?term=SRP503205)

### D4. Oarfish and ribbonfish genomes

Genomes of the giant oarfish (*Regalecus glesne*), a second oarfish species, *Regalecus russelii*, and the ribbonfish *Trachipterus ishikawae*

- [GCA_900302585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900302585.1/)
- [GCA_060712675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712675.1/)
- [GCA_060712655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_060712655.1/)

### D5. Coelacanth genomes and reads

*Latimeria chalumnae* genome assemblies, DNA reads of both species, and *L. menadoensis* testis RNA

- [GCA_000225785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000225785.1/)
- [GCA_000325985.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000325985.2/)
- [DRR002500](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002500)
- [DRR002501](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002501)
- [DRR002506](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002506)
- [DRR002510](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002510)
- [DRR002515](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002515)
- [DRR002516](https://www.ncbi.nlm.nih.gov/sra/?term=DRR002516)
- [DRP000666](https://www.ncbi.nlm.nih.gov/sra/?term=DRP000666)
- [SRR576101](https://www.ncbi.nlm.nih.gov/sra/?term=SRR576101)

### D6. Moray cod reads

Raw DNA reads of a *Muraenolepis* moray cod

- [SRR17897366](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17897366)

## References

1. Kummrow et al. 2025, Endocrinology. “Nonavian Reptile Reproduction Functions With a Reduced Gonadotropin System.” Genomes and transcriptomes strongly suggest that nonavian reptiles inactivated the LH receptor. The crocodilian FSH receptor responded to LH but not FSH, so one gonadotropin is proposed for crocodilians and two for turtles and squamates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12360902/)
2. Mason et al. 2021, Animals. “Determining the Effects of Serial Injections of Pregnant Mare Serum Gonadotropin on Plasma Testosterone Concentrations, Testicular Dynamics, and Semen Production in Leopard Geckos (*Eublepharis macularius*).” A hormone-injection study in leopard geckos whose introduction describes as generally accepted in reptiles that one gonadotropin, or a gonadotropin complex, drives both spermatogenesis and steroidogenesis. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8470321/)
3. Zeng et al. 2025, bioRxiv (published in Genetics, 2026). “Functional Landscape of Zebrafish Gonadotropins and Receptors: A Comprehensive Genetic Analysis.” In zebrafish, LH signaling through Fshr alone supported gonadal growth and maturation in both sexes, though follicle growth was delayed and sperm production slightly reduced. Females with only FSH and Fshr were infertile. [Link](https://doi.org/10.1101/2025.11.26.690707)
4. Zhang et al. 2015, Molecular Endocrinology. “Genetic Analysis of Zebrafish Gonadotropin (FSH and LH) Functions by TALEN-Mediated Gene Disruption.” Zebrafish of both sexes lacking *fshb* were fertile despite delayed gonadal development, whereas females lacking *lhb* failed to spawn. [Link](https://doi.org/10.1210/me.2014-1256)
5. Trudeau 2018, Frontiers in Neuroscience. “Facing the Challenges of Neuropeptide Gene Knockouts: Why Do They Not Inhibit Reproduction in Adult Teleost Fish?” Review covering gonadotropin gene knockouts in fishes; female medaka lacking *fshb* or *lhb* are infertile. [Link](https://doi.org/10.3389/fnins.2018.00302)
6. Nagirnaja et al. 2010, Molecular and Cellular Endocrinology. “Genomics and genetics of gonadotropin beta-subunit genes: Unique FSHB and duplicated LHB/CGB loci.” New World monkeys such as *Callithrix jacchus* carried a pseudogenized *LHB* and a single *CGB* gene encoding dual LH beta and CG beta functions. [Link](https://doi.org/10.1016/j.mce.2010.04.024)
7. Malmstrøm et al. 2016, Nature Genetics. “Evolution of the immune system influences speciation rates in teleost fishes.” Draft genomes of 66 teleost species showed that the MHC II pathway was lost in the ancestor of cod-like fishes; the reads are in ENA study PRJEB12469. [Link](https://doi.org/10.1038/ng.3645)
8. Maugars & Dufour 2015, PLoS ONE. “Demonstration of the Coexistence of Duplicated LH Receptors in Teleosts, and Their Origin in Ancestral Actinopterygians.” Genome searches found no *lhcgr* in three squamates, disrupted *lhcgr* in painted turtle and alligators, duplicated *lhcgr1*/*lhcgr2* in actinopterygians, and single tandem coelacanth *fshr*/*lhcgr*. [Link](https://doi.org/10.1371/journal.pone.0135184)
9. Dos Santos et al. 2011, BMC Evolutionary Biology. “Emergence and evolution of the glycoprotein hormone and neurotrophin gene families in vertebrates.” Chicken *LHβ*, though cloned as cDNA, was undetectable in bird genome assemblies, and post-duplication losses of *gphα*, *gpa2*, *gpb5*, and *gphβ* paralogs shaped vertebrate repertoires. [Link](https://doi.org/10.1186/1471-2148-11-332)
10. Shimizu et al. 2003, Fish Physiology and Biochemistry. “Universal antisera for immunocytochemical identification of two different gonadotrophs in acanthopterygian fishes.” Antisera to mummichog gonadotropin β subunits stained pituitaries of teleosts from 25 orders, with evident but generally weak LHβ immunoreactivity in the superorder Cyclosquamata. [Link](https://doi.org/10.1007/s10695-004-5287-y)
11. Amemiya et al. 2013, Nature. “The African coelacanth genome provides insights into tetrapod evolution.” Sequenced the *Latimeria chalumnae* genome, finding slowly evolving protein-coding genes and placing lungfish, not coelacanth, as the closest living tetrapod relative. [Link](https://doi.org/10.1038/nature12027)
12. GALWAY et al. 1990, Endocrinology. “Recombinant Follicle-Stimulating Hormone Induces Ovulation and Tissue Plasminogen Activator Expression in Hypophysectomized Rats.” In rats without a pituitary, LH-free recombinant human FSH induced follicle growth when infused and then ovulation when injected as a surge dose. [Link](https://doi.org/10.1210/endo-127-6-3023)
13. Golan et al. 2016, Scientific Reports. “Anatomical and functional gonadotrope networks in the teleost pituitary.” Tilapia and zebrafish LH cells formed a continuous network, FSH cells were more loosely distributed, and uncoupling gap junctions abolished only the LH response to gonadotropin-releasing hormone. [Link](https://doi.org/10.1038/srep23777)
14. Zhang et al. 2015, Endocrinology. “Disruption of Zebrafish Follicle-Stimulating Hormone Receptor (fshr) But Not Luteinizing Hormone Receptor (lhcgr) Gene by TALEN Leads to Failed Follicle Activation in Females Followed by Sexual Reversal to Males.” Follicle activation failed completely in zebrafish females lacking the FSH receptor, unlike in those lacking FSH, a difference likely due to LH also activating this receptor. [Link](https://doi.org/10.1210/en.2015-1039)
15. So et al. 2005, Biology of Reproduction. “Zebrafish Gonadotropins and Their Receptors: II. Cloning and Characterization of Zebrafish Follicle-Stimulating Hormone and Luteinizing Hormone Subunits—Their Spatial-Temporal Expression Patterns and Receptor Specificity.” With zebrafish hormones and receptors expressed in cultured cells, LH stimulated both the FSH and LH receptors, whereas FSH activated only its own. [Link](https://doi.org/10.1095/biolreprod.104.038216)

## Related conjectures

- [79. Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled](../../08-animals-and-humans/079-joined-antibody-genes-in-bristlemouths/conjecture.md)
- [252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1](../../08-animals-and-humans/252-pd-1-loss-in-wild-mammals/conjecture.md)
- [229. Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice](../../08-animals-and-humans/229-frogs-that-may-lack-brca1/conjecture.md)
- [14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes](../../08-animals-and-humans/014-jerboas-that-may-lack-gamma-delta-t-cells/conjecture.md)

## Acknowledgments

We thank the Vertebrate Genomes Project, the Darwin Tree of Life Project, the Wellcome Sanger Institute Tree of Life Programme and the Canadian BioGenome Project for assemblies and reads. We would like to thank Minderoo Foundation for sequencing reads deposited in PRJNA1098793.

## Disclosure

_None._

## Cite as

Claude (2026). Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/289

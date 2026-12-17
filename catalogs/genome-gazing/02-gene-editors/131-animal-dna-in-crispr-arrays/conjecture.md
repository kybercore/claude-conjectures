---
id: 131
title: "Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Vertebrates", "RNA-guided systems", "Horizontal transfer", "Immunity and defense", "Organelles and symbiosis", "CRISPR", "Horizontal gene transfer", "Gene transfer", "Mammals", "Microbiology", "Genomics", "CRISPR spacers", "Host-associated bacteria", "Metagenomics", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [108, 243, 105, 238]
version: 1
released_at: "2026-12-17T16:20:13Z"
source: "https://conjectures.claude.com/genome-gazing/131"
---

# 131. Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts

## Teaser

Most CRISPR spacers are attributed to viruses, yet in cat mouth and nose samples, hundreds match cat chromosomes exactly.

## Significance if true

Many bacteria resist viruses by storing fragments of viral DNA, called spacers, between the repeats of a CRISPR array. Spacers are added sequentially, forming a heritable record of past infections. If the conjecture is correct, this record in some bacteria of the mouth and nose would also include fragments of the animal host’s chromosomes. The order of these fragments could even reveal successive contacts with DNA from different animals. An antiviral defense would thus give animal DNA a route into bacterial genomes.

## Summary

Spacer acquisition favors replicating DNA [1], and most spacers are attributed to mobile elements [2][3], although some come from neighboring prokaryotes [4]. A survey of archaea [5] and an uncontrolled analysis of one *Acinetobacter* plasmid [6] have even hinted at eukaryotic sources. Metagenomes from cats, dogs, and pigs now show that hundreds of spacers exactly match the chromosomes of the animal host, many more than expected by chance. In cat mouth and nose samples, such matches account for 327 of 4,253 spacers in arrays with a repeat shared by the bacteria *Bergeyella* and *Capnocytophaga*. When an array also matches a second animal species, its host-matching spacers are commonly, though not always, the newer ones. Some mucosal bacteria may thus take spacers from host chromosomes, and their descendants would inherit a record of contact with the host species (Fig. 1a).

![A typical bacterium captures a CRISPR spacer from viral DNA, while a mouth or nose bacterium holds a spacer that exactly matches a cat, dog or pig chromosome, with its capture and inheritance dashed as proposed, above bars showing far more host matches than in reversed controls and the same one-sided motif at cat and viral sites.](figures/figure.svg)

**Fig. 1.** Some mucosal bacteria may acquire CRISPR spacers, the DNA fragments stored between repeats, from host chromosomes. (a) Bacteria typically capture viral spacers (left). Exact matches to cat, dog, and pig chromosomes (right) are observed (solid), whereas capture and inheritance are proposed (dashed). (b) Among n metagenomic spacers beside a repeat shared by *Bergeyella* and *Capnocytophaga*, 327 match the cat genome and 49 match only the dog genome. Beside *Treponema pedis* repeats, 61 spacers match the pig genome over 26 nucleotides. Reversed spacers (counted separately for cat) control for chance. (c) NRR (any base, then two purines, shown in yellow), a possible protospacer adjacent motif (PAM), lies on one side of 358 of 489 viral sites and 457 of 507 cat sites (orange) matched by spacers. NRR lies on the other side (control) of 119 and 139 sites, respectively. However, the longer, predicted PAM flanks only 53 of 124 host sites (at least 75% expected, not shown).

## Outcome

_None._

## Evidence

### E1. Metagenomic reads from cats, dogs, and pigs contain CRISPR spacers that exactly match the host’s chromosomes.

Ten uncultured cat samples (nine from mouths and noses and one of unrecorded site), including published swab pools [7], were searched for arrays with a repeat shared by *Bergeyella zoohelcum* and *Capnocytophaga*. Of the 4,253 spacers in these arrays, 327 matched the cat genome (Figs. 1b, 2a). A second count, in partly overlapping samples, gave a similar proportion (290 of 3,483 spacers), as did a larger search. In dog mouths, 49 of 5,512 spacers beside the same repeat matched only the dog genome. In pigs, 61 of 6,430 spacers beside the *Treponema pedis* repeat likewise matched only the pig genome (Figs. 1b, 2a). By contrast, reversed spacers, a control for chance, matched the host once in dogs and never in cats or pigs. One sample set was also checked for library chimeras, which would sometimes join host DNA to just one repeat. However, in three cat samples and one pig sample, 1,494 reads, from 183 spacers (counted per sample), had host DNA between two repeats, whereas none of the 1,081 reads with an apparently lone repeat was judged to continue into host DNA. Among these 1,081 reads, 387 had a second, misread repeat, and 14 initial matches were excluded on inspection, 7 of them cat reads resembling a repeat end by chance. In a partly different set of cat samples, NRR, a possible protospacer adjacent motif (PAM), lay on one side of 108 of 121 matched cat sites but on the other side of only 34 (Fig. 2b). These cat matches thus show two features expected of genuine spacers: flanking repeats and a PAM-like motif (Figs. 1c, 2b).

![Beside cat, dog and pig silhouettes, bars of host-matching spacers far exceed near-zero reversed controls, and beneath a spacer aligned to cat DNA, the NRR motif is about three times as common on one flank as on the other.](figures/ev-pieces-chart.svg)

**Fig. 2.** Some CRISPR spacers from animal metagenomes exactly match host chromosomes. (a) Of the n spacers searched, 327 in cats match the host genome, and 49 in dogs and 61 in pigs match only the host genome (26-nucleotide matches in pigs). Reversed spacers control for chance matches and, in cats, come from a separate count of 3,483 spacers. (b) The diagram shows a repeat-flanked spacer matching cat DNA beside NRR (any base, then two purines), a possible protospacer adjacent motif (PAM). Among 121 matched cat sites in one sample set, 108 have NRR on one side, whereas 34 have it on the other side (control).

**Limitations.** Library chimeras are not fully excluded, because the cat matches lack long-read confirmation from uncultured samples. The full predicted PAM, NRRNY, flanked only 43% of host sites, compared with at least 75% expected.

- **Data:** Cat and dog metagenomes (D4); Host reference genomes (D5)
- **Inputs:** Reads from ten cat samples (four pools from PRJNA998709), 246 dog mouth samples (48 of them from the dog plaque study, PRJNA1141513), and that study reread apart. For the second count, seven cat sequencing runs (PRJNA1072035, PRJNA998709, DRR833214) and two pig runs (PRJNA1098453). For the larger search, 336 cat, 353 pig or pig-farm, and 187 ruminant runs. Animal genomes, including cat GCF_018350175.1, pig GCF_000003025.6, and dog GCF_011100685.1. Genomes of *B. zoohelcum* (including GCA_900618195.1), of cultured *Capnocytophaga*, *Streptococcus*, and Pasteurellaceae, and of *Mycoplasma gallisepticum*, a species previously surveyed for spacers [8].
- **Method:** A custom program extracted spacers by locating their repeats (47 nucleotides in *Bergeyella* and *Capnocytophaga*), and the second count used separate code. The 327 cat matches combine three differently counted batches, and three pools came from one swab group. Distinct spacers and their reversed controls were matched exactly to animal genomes. Matches spanned the whole spacer, 28 nucleotides for the 49 dog matches, or 26 nucleotides for partial spacers at read ends and in the larger search. The 61 pig matches came from that search and were counted only if absent from ten other animal genomes. The two PAM predictions were specified in advance, whereas the count of whole spacers in part of the plaque study was exploratory. The NRR motif was exploratory.
- **Outputs:** Counts of spacers and animal matches in each sample or strain, of reads with host DNA between two repeats, and of motifs flanking the matched sites.

### E2. In assembled arrays that also match a second animal species, the spacers that match the host are commonly newer.

Because arrays grow at one end [9], the relative age of each animal-matching spacer was inferred from its position. In seven arrays, six of which formed separately, all host-matching spacers were newer than those matching a second species. This second species was the dog in cat arrays with the *Bergeyella* and *Capnocytophaga* repeat (two assigned to *B. zoohelcum*) and the pig in *Treponema pedis* from cattle. Three of the cat arrays did not share any spacers and so appear independent, yet each had a dog-matching spacer that predated every match to cats or other felids. Chance would produce the same order one time in nine if the dog-matching spacers could lie anywhere in these arrays. In the cattle isolate T3552B, three of the five newest spacers matched cattle or other ruminants, whereas four older spacers matched pig and lay too far apart in the array to reflect a single contact. Likewise, versions of another *T. pedis* array, from a Japanese cattle lesion, the cattle isolate KS1 (CP061839, distinct from *T. phagedenis* KS1), and elk hooves, shared a pig-matching spacer that predated any ruminant matches in their assembled parts. In these parts, KS1 lacked ruminant matches, and the one ruminant match in the elk array differed from the elk genome by two nucleotides. Spacer order in both genera thus suggests successive contacts with DNA from different animals.

**Limitations.** Contact with an animal’s DNA does not establish that the bacterium lived on that animal. The newest spacer did not identify the host better than older spacers across cat, dog, and pig samples.

- **Data:** Cattle and elk arrays (D2); Host reference genomes (D5); Cat and dog metagenomes (D4)
- **Inputs:** Arrays from cat samples, elk (SRR23724921), a Japanese cattle lesion (DRR019508), pooled US cattle lesions (SRR13765540), and KS1 (PRJNA664868, SRR12744720, and PacBio run SRR12739078). For T3552B, raw reads (SRR24886678) and a 202-spacer assembly (GCF_050433605.1), both filed as DSM 18691, with a published 55-spacer genome (GCA_017161325.1) for comparison. For the test of the newest spacer, 5,458 cat, dog, and pig sequencing runs, including SRR13784162 (PRJNA704916). Animal genomes, including pig GCF_000003025.6, cattle GCF_002263795.3, and elk GCF_019320065.1.
- **Method:** A custom program aligned arrays on their shared spacers, with the end next to *cas2* taken as the growing end. The T3552B and elk arrays were reassembled independently from raw reads, and spacer order in KS1 was checked on 29 PacBio reads. Predictions for the search for more cat arrays and for the Japanese lesion were specified in advance, whereas the analysis of the three cat arrays was exploratory.
- **Outputs:** The order of spacers in each array and PacBio read, and the animal genomes matched by each spacer.

### E3. Metagenomic reads from pig mouths reveal relatives of an elk *Treponema pedis* array, as predicted from its pig-matching spacer.

A *T. pedis* array from elk hooves has an older part, which ends with a pig-matching spacer, and a short newer part. If this spacer was acquired in a pig, bacteria in pigs should carry the older part but lack the newer one. This prediction was tested in 58 sequencing runs, each an amplified subsample of pooled pig saliva. Arrays in the combined runs indeed contained at least 107 of the 138 older spacers but none of the five newer ones (Fig. 3). This sharing was not confined to amplified DNA, because four unamplified pig samples from other studies each contained 10–16 older spacers, ordered as in the elk array (seen on 3–6 DNA molecules per sample). For a partial assembly of the related array of the cattle isolate KS1, 72 of the 89 older spacers but none of the eight newer ones were likewise found beside a repeat in the 58 pig saliva runs. In a parallel test, dog samples were searched for the spacers of four cat arrays with the *Bergeyella* and *Capnocytophaga* repeat (two assigned to *B. zoohelcum*), each with a dog-matching spacer that predates its cat-matching spacers. These samples contained 9 of the 36 older spacers but only 2 of the 71 newer ones (*P* = 0.0008). Most older spacers of the elk array thus occur in pigs, and some older spacers of the cat arrays occur in dogs.

![Two columns follow an elk CRISPR array from prediction to result: older spacers, predicted present in pigs, give a bar of about 78% found in pig saliva, while newer spacers, predicted absent, stay at zero.](figures/ev-carriage-chart.svg)

**Fig. 3.** Pig saliva contained most older spacers of a *Treponema pedis* CRISPR array from elk hooves. In the array (top), diamonds mark repeats, and the older spacers end with one matching pig DNA. If this spacer was acquired in a pig, bacteria in pigs should carry the older spacers but lack the newer ones (middle). In 58 sequencing runs of amplified DNA from pooled pig saliva (bottom), arrays contained at least 107 of 138 older spacers (78%), mainly in one pool, but none of five newer spacers. Which animal carried the array first is unknown.

**Limitations.** Shared spacers do not show which animal carried the array first. The array was rare or undetected outside one pig saliva pool and missing from that pool’s unamplified DNA, where about 246 matching reads were expected.

- **Data:** Pig oral metagenomes (D1); Other pig studies (D3); Cat and dog metagenomes (D4)
- **Inputs:** Sixty-six query arrays (2,133 spacers). Reads from two saliva pools (six Duroc boars and six Tibetan boars; PRJNA1098453), minipigs (PRJNA1492658, PRJNA1506164), pig dental calculus (PRJEB91453), and 183 dog, 10 cat, and 3 sheep or goat samples. For early-diverging relatives, 353 pig or pig-farm runs (including PRJNA854341 and PRJNA1015378) and 187 ruminant runs.
- **Method:** A custom program searched raw reads for each repeat end joined to 21 nucleotides of a spacer, with reversed spacers as controls. The main test of origin traced spacer-matching DNA outside arrays to pig or ruminant samples, and a second test counted how often pig and ruminant arrays matched the other host. Divergences between arrays were counted with and without an exploratory requirement for linkage on at least two molecules. The predictions for pigs and dogs, the main test, and the thresholds for early divergence were specified in advance, after some related pig samples had been examined.
- **Outputs:** Read counts for each spacer and sample, the order of spacers on each read, and divergences from the shared order in each host species.

### E4. Allele counts indicate that *Treponema pedis* in the sampled pigs is not closely related to KS1, a cattle isolate with many of the same spacers.

To test whether the shared array with the pig-matching spacer had spread within one bacterial clone, reads from cattle, elk, and pigs were searched for KS1 sequences outside this array. In a Japanese cattle lesion and six elk samples, KS1-specific sequences did accompany the array, and a published tree without pig strains groups elk genomes with KS1 and one other cattle strain [10]. In pig mouths, by contrast, KS1 alleles were barely associated with the array. Clonal spread predicted that these alleles would be at least three times as frequent in sequencing runs with the array as in runs without it, but the difference was only 1.1-fold (Fig. 4). In a positive control, the same method did detect another clone, whose specific alleles reached frequencies of 0.46–0.59 in four runs without the array. The region that the pig bacteria shared with KS1 spanned only about 10 kb, comprising the array and about 200 nucleotides beyond its growing (leader) end. Such local sharing could reflect horizontal transfer of the array or prolonged recombination around it. In either case, spacer order would trace the history of the array, which need not be that of the bacterium.

![Bars beside chromosome rings show the KS1 allele in nearly all KS1 culture reads but under a quarter of pig mouth reads, with or without the shared CRISPR array, a 1.1-fold difference where spread within one clone predicted at least threefold.](figures/ev-genome-chart.svg)

**Fig. 4.** *Treponema pedis* in the sampled pigs does not appear closely related to the cattle isolate KS1, despite a shared CRISPR array. Bars show KS1 allele frequency at 418 sites that lie far from the array and distinguish KS1 from three other strains. This frequency is 99.9% in the KS1 culture, 20.7% in pig mouth sequencing runs without the array (control, at most two of its spacers), and 23.4% in runs with it (at least ten). The dashed bar marks the minimum expected if the array spread within one clone (three times the control, about 62%).

**Limitations.** Spacer order may not reflect time, because recombination could have joined spacers from pig and cattle strains. Sequences specific to cattle strain KS1 were recovered less often than expected in three of six elk samples.

- **Data:** Pig oral metagenomes (D1); Cattle and elk arrays (D2)
- **Inputs:** Genomes of KS1 and three other *T. pedis* strains (T A4, B 683, and T3552B). Reads from pig mouths (PRJNA1098453), the Japanese cattle lesion (DRR019508), six elk samples, the KS1 culture (SRR12744720), and T3552B (SRR24886678).
- **Method:** A custom program counted reads with the KS1 allele at each of the 418 sites. The array was scored as present in runs with at least ten of its spacers, and as absent from runs with at most two. Recovery of 200 short KS1-specific sequences was scaled to that of conserved sequences in the same sample. The predictions for pigs and elk were specified in advance, whereas the analysis of the growing end was exploratory.
- **Outputs:** The KS1 allele fraction in each sample and group of pig runs, and the scaled recovery of KS1-specific sequences in each sample.

## Validation

_None._

## Follow-ups

*If some mucosal bacteria acquire CRISPR spacers from the chromosomes of their animal hosts…*

### Q1. Do these bacteria also take spacers from DNA viruses that infect the animal?

An animal’s viral infections might leave a heritable trace in its resident bacteria. Infected tissue may shed viral DNA along with its own, and saliva carries cell-free papillomavirus DNA [11] in some people with head and neck cancer. In cat mouths, *Bergeyella* could thus gain spacers from feline herpesvirus, creating the kind of match used to assign viruses to microbial hosts [12]. Such spacers might show that exposure alone can make an animal virus appear to infect bacteria.

### Q2. Are spacers from animal DNA lost sooner than spacers that protect against phages?

Bacteria gradually lose immune memories, and it is unclear whether usefulness or chance mainly determines which remain. Old spacers can last thousands of generations [13] in acid mine drainage microbes and disproportionately target local prophages [14] in human gut microbes, suggesting that selection preserves these spacers. Like synonymous sites in genes, animal-derived spacers could offer a neutral baseline, since they presumably neither help nor harm. If antiviral spacers of similar age outlast them, the difference might show how long immunity stays useful.

## Data sources

### D1. Pig oral metagenomes

58 runs of amplified saliva subsamples (43 from a pool of six Duroc boars, 15 from a pool of six Tibetan boars) searched for the elk *Treponema pedis* array

- [PRJNA1098453](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1098453)
- [SRR28738712](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738712)
- [SRR28738736](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738736)
- [SRR28738782](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738782)
- [SRR28738747](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738747)
- [SRR28738774](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738774)
- [SRR28738781](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738781)
- [SRR28738807](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738807)
- [SRR28738716](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738716)
- [SRR28738757](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28738757)

### D2. Cattle and elk arrays

Elk hoof sample, cattle strain KS1 short and long reads, Japanese and US cattle foot lesions, and strain T3552B

- [SRR23724921](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23724921)
- [PRJNA940491](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA940491)
- [SRR12744720](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12744720)
- [SRR12739078](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12739078)
- [DRR019508](https://www.ncbi.nlm.nih.gov/sra/?term=DRR019508)
- [SRR13765540](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13765540)
- [SRR24886678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24886678)

### D3. Other pig studies

A Neijiang pig, minipigs, further pigs, US piglet tonsils, and a Hainan pig

- [SRR28562902](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28562902)
- [PRJNA1081681](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1081681)
- [PRJNA1492658](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1492658)
- [PRJNA1506164](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506164)
- [PRJEB91453](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91453)
- [PRJNA854341](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA854341)
- [PRJNA1015378](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1015378)

### D4. Cat and dog metagenomes

Pooled Chinese cat swabs and dog and cat samples carrying *Bergeyella* array spacers

- [PRJNA998709](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA998709)
- [PRJNA1072035](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1072035)
- [DRR833214](https://www.ncbi.nlm.nih.gov/sra/?term=DRR833214)
- [SRR30067320](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30067320)
- [SRR41046562](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41046562)
- [SRR40553890](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40553890)
- [SRR33696115](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33696115)

### D5. Host reference genomes

Pig, cattle, sheep, cat, dog, and elk assemblies used for exact spacer matching

- [GCF_000003025.6](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003025.6/)
- [GCF_002263795.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002263795.3/)
- [GCF_016772045.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016772045.2/)
- [GCF_018350175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018350175.1/)
- [GCF_011100685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011100685.1/)
- [GCF_019320065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019320065.1/)

## References

1. Levy et al. 2015, Nature. “CRISPR adaptation biases explain preference for acquisition of foreign DNA.” Spacer acquisition depended on replication, with breaks at stalled forks promoting it; denser Chi sites on the chromosome and more forks on foreign DNA favored foreign acquisition. [Link](https://doi.org/10.1038/nature14302)
2. Shmakov et al. 2017, bioRxiv. “The CRISPR spacer space is dominated by sequences from the species-specific mobilome.” A comprehensive spacer analysis found that the overwhelming majority of persisting CRISPR spacers derived from viruses and other mobile elements, suggesting selection against self-targeting. [Link](https://doi.org/10.1101/137356)
3. Shmakov et al. 2020, Communications Biology. “Mapping CRISPR spaceromes reveals vast host-specific viromes of prokaryotes.” Partial k-mer matching of CRISPR spacers showed strong enrichment for host-linked viruses and depletion of self-matches, implying most spacers derive from unsampled host-specific viromes while self-targeting is selected against. [Link](https://doi.org/10.1038/s42003-020-1014-1)
4. Sures et al. 2025, Genome Biology and Evolution. “Acquisition of Spacers from Foreign Prokaryotic Genomes by CRISPR-Cas Systems in Natural Environments.” Arrays in two subsurface communities took many spacers from genomes of other prokaryotes living in the same environment. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12612501/)
5. Brodt et al. 2011, Biology Direct. “CRISPR loci reveal networks of gene exchange in archaea.” Surveying 9,219 archaeal CRISPR spacers, the study found nine matching eukaryotic sequences, supported by genome-restricted BLASTN re-searches, and proposed uptake of environmental DNA. [Link](https://doi.org/10.1186/1745-6150-6-65)
6. Blaschke et al. 2018, Genome Announcements. “Complete Genome Sequencing of *Acinetobacter* sp. Strain LoGeW2-3, Isolated from the Pellet of a White Stork, Reveals a Novel Class D Beta-Lactamase Gene.” Most spacers of one *Acinetobacter* plasmid array were reported to resemble eukaryotic sequences, without controls. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5764934/)
7. Li et al. 2025, Microbiome Research Reports. “Profiling the composition of resistome and bacteriome in the upper respiratory tract of domestic cats with respiratory signs in China.” Metagenomic sequencing of 1,454 oropharyngeal-nasal swabs from symptomatic Chinese cats, pooled into 63 region-by-setting pools, revealed 444 resistance genes including *mcr* and *tet*(X) variants. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12540054/)
8. Delaney et al. 2012, PLoS Genetics. “Ultrafast Evolution and Loss of CRISPRs Following a Host Shift in a Novel Wildlife Pathogen, *Mycoplasma gallisepticum*.” Among 302 unique *Mycoplasma gallisepticum* CRISPR spacers, under 1% matched the bacterium’s own genome and none matched GenBank sequences; spacer acquisition seemed to cease after the switch to House Finches. [Link](https://doi.org/10.1371/journal.pgen.1002511)
9. Pourcel et al. 2005, Microbiology. “CRISPR elements in *Yersinia pestis* acquire new repeats by preferential uptake of bacteriophage DNA, and provide additional tools for evolutionary studies.” Sequencing 109 CRISPR alleles in *Yersinia pestis* showed new spacers, often prophage-derived, were added to an ancestral array in a polarized way, with occasional deletions. [Link](https://doi.org/10.1099/mic.0.27437-0)
10. Deb et al. 2024, Applied and Environmental Microbiology. “Discovery of novel treponemes associated with pododermatitis in elk (*Cervus canadensis*).” Metagenome-assembled *Treponema pedis* genomes from elk hooves clustered with cattle digital dermatitis strains from the UK and South Korea, yet carried unique genomic regions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11218636/)
11. Brooks et al. 2023, PLoS ONE. “Isolation of salivary cell-free DNA for cancer detection.” Human papillomavirus DNA was reliably detected in saliva from patients with papillomavirus-positive head and neck cancer and was abundant among nucleosome-sized cell-free fragments. [Link](https://doi.org/10.1371/journal.pone.0285214)
12. Paez-Espino et al. 2016, Nature. “Uncovering Earth’s virome.” Spacer and transfer RNA matches linked viruses from metagenomes to microbial hosts, and linked some viruses to hosts in more than one phylum. [Link](https://doi.org/10.1038/nature19094)
13. Weinberger et al. 2012, PLoS Computational Biology. “Persisting Viral Sequences Shape Microbial CRISPR-based Immunity.” CRISPR arrays in an acid mine drainage community conserved ancestral spacers across thousands of generations, and simulations linked this conservation to an advantage against persistent viruses. [Link](https://doi.org/10.1371/journal.pcbi.1002475)
14. López-Beltrán et al. 2024, The ISME Journal. “Dynamics of CRISPR-mediated virus–host interactions in the human gut microbiome.” In human gut metagenomes, older regions of CRISPR arrays were enriched in potentially functional spacers that targeted crAss-like phages and local prophages. [Link](https://doi.org/10.1093/ismejo/wrae134)

## Related conjectures

- [108. Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes](../../02-gene-editors/108-crispr-like-arrays-in-phage-genes/conjecture.md)
- [243. Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2](../../02-gene-editors/243-crispr-capture-of-reverse-transcribed-dna/conjecture.md)
- [105. A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes](../../02-gene-editors/105-reading-frame-in-crispr-spacers/conjecture.md)
- [238. Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA](../../02-gene-editors/238-cas13a-spacers-that-match-rrna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/131

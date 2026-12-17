---
id: 171
title: "A deaminase from the fungal pathogen *Beauveria* may edit fat-body mRNAs in infected fruit flies"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Fungi", "Invertebrates", "RNA editing", "Immunity and defense", "Organelles and symbiosis", "RNA editing and modification", "Deaminases", "Insects", "Insect-fungus interactions", "C-to-U changes", "entomopathogenic fungi", "Drosophila fat body", "Animals", "Genes and RNA", "RNA reads", "Genomes"]
related: [157, 308, 70, 148]
version: 3
released_at: "2026-12-17T16:20:41Z"
source: "https://conjectures.claude.com/genome-gazing/171"
---

# 171. A deaminase from the fungal pathogen *Beauveria* may edit fat-body mRNAs in infected fruit flies

## Teaser

Within a day of *Beauveria* infection, C-to-U changes appear in the fly’s fat-body mRNAs and cluster on single molecules.

## Significance if true

Animal cells can edit their own mRNAs with deaminases that convert cytosine to uracil. If the conjecture is correct, such an enzyme in fruit flies infected with the fungus *Beauveria* would come from the pathogen and would edit many mRNAs of the fat body, the organ that controls immunity and metabolism. Because some of these mRNAs encode immune regulators, the edits could weaken the fly’s defenses. A pathogen would thus edit the mRNAs of its host.

## Summary

Deaminases catalyze C-to-U editing of human mRNAs [1], and some bacteria have been proposed to direct such enzymes against host nucleic acids [2]. Host RNA is already a known target of *Legionella*, which oxidizes mRNAs [3], and of *Beauveria*, which silences a mosquito immune gene with a small RNA [4]. A reanalysis of RNA-seq data from whole fruit flies now shows that fat-body and immune mRNAs acquire C-to-U changes within 24 h of *Beauveria* infection (Fig. 1a). In selected fat-body mRNAs, these changes affected 0.5–1.3% of cytosines and clustered on single molecules (Fig. 1b, c). By contrast, in a separate study of flies infected with another fungus, *Entomophthora muscae*, the changes stayed at background levels even though these infections were heavier. *Beauveria*, which is predicted to secrete a deaminase, may thus use such an enzyme to edit the fly’s fat-body mRNAs, including those of immune regulators (Fig. 1a).

![A human cell edits its mRNAs with its own deaminase, whereas the fungus Beauveria infects a fruit fly and may secrete a deaminase, drawn dashed, into a fat-body cell whose mRNAs gain clustered C-to-U changes that could weaken immune defenses, above bars showing these changes in flies with Beauveria but not in uninfected flies or flies more heavily infected with Entomophthora.](figures/figure.svg)

**Fig. 1.** A *Beauveria* deaminase may edit fat-body mRNAs, including those of immune regulators, in infected fruit flies. (a) Human cells edit their mRNAs with their own deaminases, whereas fly fat-body cells may receive the enzyme by secretion from the fungus, possibly weakening immune defenses. Solid lines mark observations, dashed lines mark proposals, and bases are illustrative. (b) Net C-to-U is the percentage of cytosines read as U in whole-fly RNA-seq minus the G-to-A background. In selected fat-body mRNAs, it reached 0.51–1.33% in three fly pools after 24 h of *Beauveria* infection. It was at most 0.003% in *Entomophthora* controls (flies from a separate study that were more heavily infected with the fungus *E. muscae*) and at most 0.029% in uninfected controls. (c) Clusters, defined as at least three C-to-U changes with at most two other changes on one sequenced fragment, occurred on 253 of 3,925 fat-body mRNA fragments (6.4%) from *Beauveria*-infected flies but on none of 11,222 from *Entomophthora* controls.

## Outcome

_None._

## Evidence

### E1. Whole-fly RNA-seq shows C-to-U changes in fat-body and immune mRNAs after 24 h of *Beauveria* infection, but not after heavier *Entomophthora muscae* infection in a separate study.

Public bulk RNA-seq data were scored for the net C-to-U rate, the percentage of cytosines read as U after background subtraction. In selected fat-body marker mRNAs, this rate reached 0.51–1.33% in three pools of *Beauveria*-infected flies at 24 h, compared with at most 0.029% in uninfected flies (Fig. 2a). A survey of 3,000 genes showed that the changes favor fat-body mRNAs but are not confined to them. In the same pools, the median rate was 0.34–1.01% for genes expressed mainly in the fat body, compared with 0.10–0.29% for expressed genes overall. In a second *Beauveria* study, the majority of expressed mRNAs were affected by 72 h in flies of the *w1118* strain. To test whether the changes are a general effect of heavy fungal infection, the same markers were scored in reanalyzed data from nine live *E. muscae*-infected flies [5]. All nine had higher fungal loads than the 24 h *Beauveria* pools (Fig. 2b), yet their rates stayed near zero (at most 0.003%; Fig. 2a). An exploratory set of 11 further mRNAs, including that of the immune regulator *Relish*, showed the same contrast between the two fungi. Thus, although rates tended to rise with the load of *Beauveria*, the data argue against heavy infection alone as the cause.

![Two bar charts beside three fruit fly silhouettes show 0.51 to 1.33% net C-to-U in three Beauveria-infected pools, against at most 0.029% in uninfected flies and at most 0.003% in nine Entomophthora muscae-infected flies, although all nine carry a higher fungal load.](figures/ev-fatbody-chart.svg)

**Fig. 2.** Whole-fly RNA-seq shows C-to-U changes in selected fat-body marker mRNAs after *Beauveria* infection but not after heavier *Entomophthora muscae* infection in a separate study. (a) Net C-to-U is the percentage of cytosines read as U minus the G-to-A background. From top to bottom, three pools of *Beauveria*-infected flies reach 0.83%, 0.51%, and 1.33% at 24 h. The other bars give the highest rates among uninfected controls and nine live *E. muscae*-infected flies. (b) The same pools contain 1.25, 1.54, and 2.70 fungal reads per 1,000 host reads, compared with at least 4.1 in *E. muscae*-infected flies.

**Limitations.** The contrast between fungi could reflect methodological differences between separate studies. Selected fat-body mRNAs showed no higher C-to-U rate than mRNAs overall at 72 h, so the fat-body preference at 72 h depends on which genes are chosen.

- **Data:** Fungus-infected fly RNA-seq; Fat-body marker genes; Fly and fungal genomes
- **Inputs:** *Beauveria* data came from PRJNA1284553 (six infected and six uninfected pools), PRJNA1207217 (six infected pools and Tween controls), SRP565966, SRP360738, and SRP056436. *E. muscae* data came from nine live infected and five unexposed Canton-S females (SRP133370) [5]. The selected markers comprised a standard subset (a transferrin gene, *Adh*, *apolpp*, and *Yp1–3*) and genes chosen using the 72 h data (*Tps1*, *Pepck1*, *Hn*, *Pfas*, *cact*, and *GNBP3*). The exploratory comparison used *Relish*, *Dif*, *dl*, *Baramicin A*, *SPE*, *GNBP1*, *GILT1*, *Nplp2*, *per*, *Gart*, and *Paics*. The genomes were GCA_003401745.1 (fly) and GCA_000280675.1, GCF_000187425.2, and GCA_014839935.2 (fungi).
- **Method:** Reads were aligned to coding sequences with a custom program (≥80% identity over ≥40 nucleotides), and blastn matches to fungal genomes were excluded. Variants were masked if they reached 0.5% in uninfected controls or 30% within a run, and the G-to-A rate, an opposite-strand control, was subtracted as background. Each run was required to have 20,000 counted cytosines and a bootstrap standard error of ≤0.05% (300 resamples). Fungal load was estimated from species-specific 31-mers in conserved genes. Survey genes were drawn at random and grouped by fat-body expression, with an exploratory choice of expression data. The live-fly and positive-control tests were specified in advance.
- **Outputs:** For each pool or single fly, the fungal load and the net C-to-U rate of each gene set, with its standard error.

### E2. Individual RNA-seq fragments show that C-to-U changes cluster on single fat-body mRNA molecules during *Beauveria* infection.

Because each sequenced fragment derives from one mRNA molecule, it reveals whether changes occur together on that molecule. In bulk RNA-seq data from whole flies, fragments from seven fat-body genes were scored for clusters of three or more C-to-U changes, allowing at most two other changes. After 24 h of *Beauveria* infection, 253 of 3,925 fragments carried such a cluster (Fig. 3a), and all three pools of flies contributed. By contrast, in a separate study of another fungus, *Entomophthora muscae*, none of the 11,222 fragments from live infected flies carried a cluster (Fig. 3a). Nor were clusters found in cadavers from that study or in flies infected with a third fungus, *Metarhizium robertsii*. The clustering was strand-specific, as the three 24 h *Beauveria* pools contained no clusters of the complementary change, G-to-A. The clustering was also selective, largely sparing mitochondrial and fungal mRNAs across six *Beauveria* pools. In these pools, only 7 of 67,592 fragments from mitochondrial mRNAs carried a cluster, compared with 735 of 20,581 from nuclear-encoded respiratory-chain mRNAs (Fig. 3b). The strand-specific clustering argues against an artifact of library preparation, and the selectivity argues against nonspecific RNA damage.

![Two column charts on the same scale and a drawn mRNA fragment show C-to-U clusters on 6.4% of fat-body mRNA fragments from Beauveria-infected flies and on none from flies with Entomophthora muscae or Metarhizium robertsii, and on 3.6% of nuclear-encoded respiratory-chain fragments against 0.01% of mitochondrial fragments.](figures/ev-clusters-chart.svg)

**Fig. 3.** C-to-U changes cluster on single fat-body mRNAs in *Beauveria*-infected flies. Bars show the percentage of RNA-seq fragments carrying a cluster, defined as at least three C-to-U changes with at most two other changes. (a) Clusters occurred on 253 of 3,925 fat-body mRNA fragments after 24 h of *Beauveria* infection, but on none from flies infected with the control fungi, *Entomophthora muscae* or *Metarhizium robertsii*, in separate studies. (b) In an exploratory comparison across six pools of *Beauveria*-infected flies, clusters occurred on 735 of 20,581 fragments from nuclear-encoded respiratory-chain mRNAs, compared with 7 of 67,592 from mitochondrial mRNAs.

**Limitations.** Clustering does not show whether the fungus or the fly makes the changes. Net C-to-U rates confirmed sparing of mitochondrial mRNAs at 72 h but not at 24 h, when uninfected controls also gave unexpected results.

- **Data:** Beauveria-infected fly RNA-seq; E. muscae fly RNA-seq; Metarhizium-infected fly RNA-seq
- **Inputs:** Fragments came from *Beauveria* pools at 24 h (PRJNA1284553) and 72 h (PRJNA1207217), nine live *E. muscae*-infected flies and three cadavers (SRP133370) [5], three *M. robertsii* pools (SRP555857), and uninfected controls.
- **Method:** A custom program counted C-to-U, G-to-A and other changes in randomly drawn fragments. The limit of two other changes excluded fragments that end in adapter sequence. Clusters were also counted without this limit, with the main aligner and with a second one. The net-rate test of mitochondrial and fungal mRNAs was specified in advance. The limit of two other changes was exploratory. The cluster comparison of mitochondrial and fungal mRNAs was exploratory.
- **Outputs:** For each sample and counting method, the number of fragments examined and the numbers with C-to-U or G-to-A clusters.

### E3. In separate RNA-seq studies, flies infected with *Metarhizium robertsii* or killed by *E. muscae* lack the C-to-U changes, but so do mosquitoes and ants carrying *Beauveria*.

In bulk RNA-seq of three pools of *Bombardier* mutant flies infected with *M. robertsii*, the net C-to-U rate in fat-body marker mRNAs was at most 0.005% of cytosines, compared with 0.51% in a *Beauveria* pool of similar fungal load (Fig. 4). The rate was also near zero in reanalyzed data from three flies killed by *E. muscae* [5]. In these fly datasets, the changes therefore accompanied only *Beauveria*. They also occurred in several other hosts of this fungus, but not in all. In infected ants and in six *Culex* mosquito pools with *Beauveria* reads, rates were at most 0.022% despite fungal loads comparable to those of *Beauveria*-infected flies (Fig. 4). Similarly, silkworm fat bodies containing the fungus had no more C-to-U clusters (13 of 23,128 fragments) than G-to-A clusters (23). Where the changes do occur, one possible cause is a deaminase that *Beauveria* is predicted to secrete. At least one of the candidate deaminase genes of *Beauveria* was expressed in infected *w1118* flies at 72 h and, across hosts, in 13 of 15 samples with abundant changes. By contrast, the ants and five of the six mosquito pools lacked reads from these genes, which could be silent, missing or diverged in those samples.

![Bars beside fly, mosquito and ant silhouettes show net C-to-U of 0.51% in a pool of Beauveria-infected fruit flies, against at most 0.005% in flies with Metarhizium robertsii, near zero in flies killed by Entomophthora muscae and at most 0.022% in mosquitoes and ants carrying Beauveria.](figures/ev-controls-chart.svg)

**Fig. 4.** In separate RNA-seq studies, C-to-U changes accompanied *Beauveria* in fruit flies but not in mosquitoes or ants. Bars show net C-to-U, the percentage of cytosines read as U minus the G-to-A background, in host mRNAs (fat-body markers in flies). Rates were 0.51% in *Beauveria*-infected reference flies (top), but at most 0.005% in *Bombardier* mutants infected with *Metarhizium robertsii* and near zero in flies killed by *Entomophthora muscae* (middle). Mosquitoes and ants (bottom) share one upper limit, 0.022%. Their fungal loads (fungal reads per 1,000 host reads), and those of two of three *Metarhizium* pools, resembled loads in *Beauveria*-infected flies.

**Limitations.** The changes could arise in dying cells, because the *Beauveria* pools may include nearly dead flies. Candidate deaminase mRNA was scarce or absent in several fly pools with changes, yet present in some armyworms with few or no changes.

- **Data:** Fungus-infected fly RNA-seq; Fungus-infected ant RNA-seq
- **Inputs:** Fruit-fly data came from three pools of *Bombardier* mutant females 60 h after *M. robertsii* infection (SRP555857), three *E. muscae* cadavers at 96 h (SRP133370) [5], six uninfected pools (PRJNA1284553), and aged flies (SRR22463502–SRR22463504, PRJNA906973). Other *Beauveria* hosts included silkworms, *Culex* mosquitoes (SRP510360), and the ants *Formica fusca* (SRP665905) and *Lasius platythorax* (SRP740107). Other *Metarhizium* hosts included fall armyworm (PRJNA884429), spongy moth (PRJNA1402041), and cockroach (PRJNA763326). Further comparisons used *E. muscae*-infected house flies (SRP334401, ERP129116) and the *Ophiocordyceps*-infected ants *Camponotus castaneus* (SRP057573) [6] and *C. floridanus* (SRP244439) [7]. The two *M. robertsii* genomes were GCF_000187425.2 and GCA_037177765.1.
- **Method:** Net rates and fungal loads were calculated as for *Beauveria*-infected fruit flies, except that house flies and mosquitoes were scored separately. Rates in *Beauveria*-infected ants (eight heads and eight bodies) covered orthologs of all gene sets, with a post hoc load cutoff of 1.25 fungal reads per 1,000 host reads. Further insect datasets were screened for *Beauveria* reads and C-to-U clusters. Reads were counted for the three candidate deaminase genes of *B. bassiana* ARSEF 2860. The cadaver and deaminase-expression tests were specified in advance, and the latter required five of six fly pools with the changes to reach 20 candidate deaminase reads per 10,000 *Beauveria* housekeeping reads.
- **Outputs:** Net C-to-U rate and fungal load for each pool, cadaver or ant sample, and counts of candidate deaminase reads.

### E4. In RNA-seq from several insect hosts, the sequence context of C-to-U clusters differs between *Beauveria* infections but does not reveal whether a fungal enzyme is responsible.

The nucleotides flanking clustered C-to-U changes were compared across 31 public samples of *Beauveria*-infected insects, because the sequence preference of a fungal enzyme could follow the fungal clade from host to host. For each sample, this sequence context was summarized as the preference for A-C-A divided by that for U-C-C, where the middle C is the one changed. The ratio was higher in all 10 samples from the clade of *Beauveria* strain ARSEF 2860 (1.01–1.62) than in any of the 21 assigned to other clades (0.57–0.89). A permutation test supported a difference between these groups, even allowing for the choice of the two trinucleotides. However, samples from the ARSEF 2860 clade also had higher C-to-U rates. Because clade was thus confounded with rate, the difference in context does not provide evidence for or against a fungal enzyme.

**Limitations.** Differences in sequence context could reflect timing, fungal load, host tissue, or laboratory rather than different enzymes. The C-to-U changes did not show the expected preference for fat-body mRNAs in either caterpillar host tested.

- **Data:** Beauveria-infected insect RNA-seq
- **Inputs:** The 31 samples included fruit flies (PRJNA1284553, PRJNA1207217), armyworms (SRR22517535, SRR22517536), wax moths (SRR11218244, SRR24631613), a plant bug (SRR13441670), a bark beetle (SRR16970620), and thrips (SRR40903452–SRR40903454). The exploratory analysis drew on 90 public RNA-seq runs, and its correlation used the 27 samples (two from *Beauveria* cultures) with at least six read pairs from the two candidate genes.
- **Method:** A custom program identified fragments with three or more C-to-U changes, with G-to-A changes as the control, and trinucleotide preferences were calculated from these fragments (200 bootstrap resamples). Fungal clades were assigned from diagnostic k-mers where these were scored, and the permutation test used a different set of data points. The exploratory analysis scored context in host coding-sequence reads with two C-to-U changes within 22 nucleotides, and counted candidate-gene read pairs in the same runs. Rank correlations were calculated across 20 combinations of study and time point. The choice of the two trinucleotides was exploratory.
- **Outputs:** Fungal clade and ratio of A-C-A to U-C-C preference for each sample, and *P* values for the difference between the groups.

## Validation

_None._

## Follow-ups

*If a deaminase from the fungus Beauveria edits fat-body mRNAs in infected fruit flies…*

### Q1. Does the fat body take up the deaminase, and other *Beauveria* proteins, by endocytosis?

A fungus that sends proteins into distant cells could manipulate an animal’s organs without invading them. Some effector proteins of the fungus *Magnaporthe oryzae* appear to enter rice cells by clathrin-mediated endocytosis [8], and *Beauveria bassiana* encodes many effector-type proteins [9]. In flies, the edits seem to favor fat-body mRNAs but are not confined to them, so the deaminase may circulate and be absorbed from the blood. An answer could reveal an entry route into insect cells that other fungal proteins share.

### Q2. Does a surge of premature stop codons warn the fly that its mRNAs are being edited?

Sensing errors in its own mRNAs would give an animal a backup defense when pathogens sabotage immune signaling. The nematode *Caenorhabditis elegans* does something comparable, mounting immune responses when translation is inhibited [10]. In fruit flies, C-to-U edits might turn enough glutamine codons into stops to saturate nonsense-mediated decay, the pathway that clears faulty mRNAs and also restrains the cell-death gene *Gadd45* [11]. An answer could show whether such an overload mobilizes antifungal defenses or instead lets Gadd45 kill fat-body cells.

## Data sources

### D1. Beauveria flies, 24 h

Whole-fly RNA-seq of *Drosophila melanogaster* pools recorded as male, *Beauveria*-infected at 12 and 24 h, with uninfected pools

- [PRJNA1284553](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1284553)
- [SRR34313394](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34313394)
- [SRR34313391](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34313391)
- [SRR34313389](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34313389)

### D2. Beauveria flies, 72 h

Whole-fly RNA-seq of female *w1118* and *Cyp1* *Drosophila* pools, *Beauveria*-infected at 72 h, with controls

- [PRJNA1207217](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207217)
- [SRR31908749](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908749)
- [SRR31908750](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908750)
- [SRR31908751](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908751)
- [SRR31908748](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908748)
- [SRR31908756](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908756)
- [SRR31908757](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908757)

### D3. E. muscae single flies

RNA-seq of single female flies exposed to *Entomophthora muscae*, live, cadavers, and unexposed

- [SRP133370](https://www.ncbi.nlm.nih.gov/sra/?term=SRP133370)
- [PRJNA435715](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA435715)

### D4. Metarhizium flies, 60 h

Whole-fly RNA-seq of female *Bombardier* mutant and *w1118* *Drosophila* pools infected by *Metarhizium robertsii*

- [SRP555857](https://www.ncbi.nlm.nih.gov/sra/?term=SRP555857)
- [SRR31918127](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31918127)
- [SRR31918135](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31918135)
- [SRR31918136](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31918136)

### D5. Ant head RNA-seq

Head and body RNA-seq of ants infected by *Beauveria* or *Ophiocordyceps*

- [SRP665905](https://www.ncbi.nlm.nih.gov/sra/?term=SRP665905)
- [SRP740107](https://www.ncbi.nlm.nih.gov/sra/?term=SRP740107)
- [SRP244439](https://www.ncbi.nlm.nih.gov/sra/?term=SRP244439)
- [SRP057573](https://www.ncbi.nlm.nih.gov/sra/?term=SRP057573)

### D6. Mosquito pools and house flies

RNA-seq of *Culex* pools containing *Beauveria* reads, and of house flies infected by *E. muscae*

- [SRP510360](https://www.ncbi.nlm.nih.gov/sra/?term=SRP510360)
- [SRP334401](https://www.ncbi.nlm.nih.gov/sra/?term=SRP334401)
- [ERP129116](https://www.ncbi.nlm.nih.gov/sra/?term=ERP129116)

### D7. Reference genomes

Genome builds of *D. melanogaster*, *D. simulans*, *B. bassiana* ARSEF 2860, *M. robertsii*, and *E. muscae*

- [GCA_003401745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003401745.1/)
- [GCF_016746395.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016746395.2/)
- [GCA_000280675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000280675.1/)
- [GCF_000187425.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000187425.2/)
- [GCA_014839935.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014839935.2/)

## References

1. Sharma et al. 2015, Nature Communications. “APOBEC3A cytidine deaminase induces RNA editing in monocytes and macrophages.” Human monocytes and macrophages underwent APOBEC3A-mediated site-specific C-to-U editing of hundreds of mRNAs, induced by hypoxia, interferons, and M1 but not M2 polarization. [Link](https://doi.org/10.1038/ncomms7881)
2. Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Sequence and structural comparisons found many new deaminase clades, and genome context suggested most are bacterial toxin domains; the authors proposed that some act as effectors targeting host-cell nucleic acids. [Link](https://doi.org/10.1093/nar/gkr691)
3. McCaffrey et al. 2026, Cell Host & Microbe. “Bacterial effector modifies host messenger RNA to promote virulence.” A secreted *Legionella pneumophila* enzyme, FadA, adds 8-oxoguanine to host mRNAs, suppressing cytokine responses and promoting bacterial persistence. [Link](https://doi.org/10.1016/j.chom.2026.07.018)
4. Cui et al. 2019, Nature Communications. “A fungal pathogen deploys a small silencing RNA that attenuates mosquito immunity and facilitates infection.” *Beauveria bassiana* silences the mosquito immune gene *Spätzle 4* with a small RNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6754459/)
5. Elya et al. 2018, eLife. “Robust manipulation of the behavior of *Drosophila melanogaster* by a fungal pathogen in the laboratory.” Individual *Entomophthora muscae*-exposed, mock-exposed, and killed *Drosophila melanogaster* were RNA-sequenced over 120 hours, revealing fungal expression clusters, host immune induction, and minimal brain expression changes. [Link](https://doi.org/10.7554/elife.34414)
6. de Bekker et al. 2015, BMC Genomics. “Gene expression during zombie ant biting behavior reflects the complexity underlying fungal parasitic behavioral manipulation.” Mixed RNA-Seq of heads of *Ophiocordyceps unilateralis*-infected *Camponotus castaneus* during and after manipulated biting identified fungal secondary-metabolite and secreted-protein genes and suppressed host immune genes. [Link](https://doi.org/10.1186/s12864-015-1812-x)
7. Will et al. 2020, G3: Genes, Genomes, Genetics. “Genetic Underpinnings of Host Manipulation by *Ophiocordyceps* as Revealed by Comparative Transcriptomics.” Heads of healthy control *Camponotus floridanus* and of laboratory-infected ants during and after *Ophiocordyceps camponoti-floridani* manipulation were RNA-sequenced, yielding 1431 ant and 2977 fungal differentially expressed genes. [Link](https://doi.org/10.1534/g3.120.401290)
8. Oliveira-Garcia et al. 2023, The Plant Cell. “Clathrin-mediated endocytosis facilitates the internalization of Magnaporthe oryzae effectors into rice cells.” Imaging, gene silencing, and chemical inhibition provided evidence that cytoplasmic effectors of the blast fungus *Magnaporthe oryzae* entered rice cells by clathrin-mediated endocytosis. [Link](https://doi.org/10.1093/plcell/koad094)
9. Xiao et al. 2012, Scientific Reports. “Genomic perspectives on the evolution of fungal entomopathogenicity in Beauveria bassiana.” Genome sequencing showed that *Beauveria bassiana*, a pathogen of hundreds of insect species, encoded many effector-type proteins. [Link](https://doi.org/10.1038/srep00483)
10. Ghosh and Singh 2024, mBio. “Translation initiation or elongation inhibition triggers contrasting effects on Caenorhabditis elegans survival during pathogen infection.” In *Caenorhabditis elegans*, inhibiting translation initiation activated immune responses that protected against bacterial infection, whereas inhibiting elongation induced immune responses that harmed the host. [Link](https://doi.org/10.1128/mbio.02485-24)
11. Saveanu and Jacquier 2016, eLife. “How cells kill a ‘killer’ messenger.” A commentary reported that nonsense-mediated decay degraded *Gadd45* mRNA and that, in fruit flies, removing Gadd45 could prevent the cell death caused by defects in this pathway. [Link](https://doi.org/10.7554/elife.16076)

## Related conjectures

- [157. A deaminase secreted by some *Colletotrichum* fungi may edit the mRNA of walnut and other hosts](../../03-splicing/157-fungal-enzyme-may-edit-plant-mrna/conjecture.md)
- [308. Some microbial RNAs from marine sediment may be densely deaminated at both cytidines and adenosines](../../03-splicing/308-densely-altered-sea-floor-rna/conjecture.md)
- [70. A sea-floor euglenid may edit cytidine to uridine at about 90 conserved positions in nuclear rRNA](../../03-splicing/070-euglenid-ribosomal-rna/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A deaminase from the fungal pathogen *Beauveria* may edit fat-body mRNAs in infected fruit flies (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/171

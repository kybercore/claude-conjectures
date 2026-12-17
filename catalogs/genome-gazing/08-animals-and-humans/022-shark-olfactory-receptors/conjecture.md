---
id: 22
title: "Most olfactory receptors in sharks may belong to a largely overlooked GPR139-like family"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Gene evolution", "Signaling and physiology", "Marine", "Gene gain and loss", "Neuroscience", "Signaling", "Fishes", "Sensory biology", "Genomics", "Olfaction", "GPCRs", "Sharks and rays", "Sharks, rays, and chimaeras; RNA from shark noses only", "Animals", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [207, 52, 271, 76]
version: 5
released_at: "2026-12-17T02:25:33Z"
source: "https://conjectures.claude.com/genome-gazing/22"
---

# 22. Most olfactory receptors in sharks may belong to a largely overlooked GPR139-like family

## Teaser

In samples containing nose tissue from five shark species, relatives of the brain receptor GPR139 account for more transcripts than all classical olfactory receptors combined.

## Significance if true

Although sharks are thought to have a keen sense of smell, they have unusually few genes for the classical olfactory receptors. Their noses, however, express a far larger gene family, which is related to the brain receptor GPR139. If the conjecture is correct, this family would supply most of a shark’s olfactory receptors and join the major olfactory gene families of vertebrates. Much of shark olfaction could thus depend on genes that receptor surveys have not counted.

## Summary

Shark olfaction has been attributed mainly to vomeronasal type 2 receptors (V2Rs) [1][2][3] rather than to the other three classical families: odorant, trace amine-associated, and vomeronasal type 1 receptors [4][5][6]. Earlier genome studies nevertheless proposed a mechanism distinct from conventional olfactory receptors [6][7], and a white shark study that found few odorant receptor genes raised the possibility of another gene family but favored V2Rs [3]. Genome assemblies now point to a candidate, the GPR139-like family of G protein-coupled receptors, which is probably among the “elephant shark-specific CAPAR/GPR139-like families” included in a 2015 tree of neuropeptide receptors [8]. Sharks, rays, and chimaeras usually have hundreds to thousands of intact GPR139-like genes, most of them uncataloged. In public bulk RNA-seq of shark samples containing nose tissue, this family yielded far more transcripts than all classical families together, supplying 92–98% of the combined total in four species and about 97% in a fifth species (Fig. 1a, b). As expected for olfactory receptors, the family’s RNA was enriched in the noses of Greenland and zebra sharks and tracked the olfactory neuron marker *TRPC2* across catshark samples. This largely overlooked family may therefore encode most olfactory receptors in sharks (Fig. 1a).

![A shark's few classical olfactory receptor genes, nose transcripts, and receptors stand beside its many GPR139-like genes, nose transcripts, and proposed receptors, above bar charts showing that the family supplies 92 to 98% of the combined transcripts and that it reaches 4,080 transcripts per million in the zebra shark nose against at most 147 in four organs other than gonads.](figures/figure.svg)

**Fig. 1.** Most shark olfactory receptors may belong to the largely overlooked GPR139-like family, relatives of the brain receptor GPR139. (a) This family may encode odor receptors, and it exceeds the classical odor-detecting receptors on olfactory neurons in gene number per genome (usually, across sharks, rays, and chimaeras) and in shark nose expression. The classical receptors comprise vomeronasal type 2 receptors (V2Rs) and three other families. Solid lines mark observations, dashed lines mark proposals, and symbols do not represent counts. (b) In nose-containing samples, the family supplies 92–98% of GPR139-like and classical transcripts combined (top bar, four shark species, eight samples, drawn at 92%; bottom bar, two noses, about 97%). Counting MS4A-like genes, whose mouse relatives detect odors, can lower this share below half. (c) GPR139-like RNA is more abundant in the zebra shark nose (one sample, 4,080 transcripts per million) than in four nongonadal organs (≤147). This enrichment fits a role in smell, although testis expression (not shown) reached 10–45% of the nose level in two species.

## Outcome

**Being tested** *by* the University of Chicago

## Evidence

### E1. Genome assemblies show that sharks, rays, and chimaeras usually have hundreds to thousands of intact GPR139-like genes.

An annotation-independent search of genome assemblies found 1,270 intact GPR139-like genes per haploid genome in the zebra shark (Fig. 2). The family was larger still in the Niger stingray (about 5,200 genes) and smaller in the elephant shark, a chimaera (about 300). Counts on this scale proved typical when 36 species were searched for uninterrupted copies of the family’s main exon, which encodes the transmembrane region. All but one species had 368–7,781 copies, whereas none had more than about 138 classical olfactory receptor genes. The GPR139-like family also stood apart from the classical receptors in five maximum-likelihood trees, which placed it closest to a single-copy gene of frogs, newts, and sturgeons. A more distant relative was GPR139 itself, a brain receptor activated by tryptophan and phenylalanine [9]. The family is probably the one named “CAPAR/GPR139-like” in the elephant shark [8], members were likely tabulated without a name in the whale shark [10], and gene catalogs list many members as “probable GPR139.” In RefSeq, however, these entries amounted to only 8–43% of the intact genes in six species (60% in a seventh species). Most of the family is therefore missing from the catalogs.

![Bars beside silhouettes show about 5,200 intact GPR139-like genes in the Niger stingray, 1,270 in the zebra shark, and about 300 in the elephant shark, above a range of 368 to 7,781 main-exon copies in 35 of 36 species and a very short bar for at most about 138 classical olfactory receptor genes on the same axis.](figures/ev-count-chart.svg)

**Fig. 2.** Sharks, rays, and chimaeras usually have hundreds to thousands of intact GPR139-like genes. Intact genes have splice sites, an in-frame first exon, and an uninterrupted main exon, which encodes the transmembrane region. The upper panel counts these genes per haploid genome in the Niger stingray (about 5,200), zebra shark (1,270), and elephant shark (about 300). The lower panel compares the range of uninterrupted GPR139-like main-exon copies in 35 of 36 species (368–7,781) with the highest number of classical olfactory receptor genes (odorant, trace amine-associated, and vomeronasal receptors) in any of the 36 (about 138).

**Limitations.** Some counts could be inflated by assemblies that retain both haplotypes. Species with a greater number of distinct GPR139-like genes did not tend to have larger olfactory bulbs or more olfactory lamellae, although this test had low power.

- **Data:** Shark and ray assemblies (D1); Ray DNA reads (D5); Receptor proteins and profiles (D6)
- **Inputs:** Assemblies included those of zebra shark (GCF_030684315.1), cloudy catshark (GCF_047496885.1), horn shark (GCF_036365525.1), Niger stingray (GCA_054367945.1), red stingray (GCF_048418815.1), little skate (GCF_028641065.1), and elephant shark (GCF_018977255.1). The 36-species search used NCBI assemblies released from September 2025 to December 2026. DNA reads came from Niger stingray (SRR35557154), red stingray (SAMN46069045), electric ray (ERR15827418), a maskray (SRR34256196), and five other species (PRJNA1098793). The five trees used 353–426 class A G protein-coupled receptors from UniProt and included GPR139, GPR142, and their bony fish relative GPR210 [11]. Lamella numbers (10 species) and bulb sizes (13 genera) came from published anatomical studies.
- **Method:** Assemblies, including their repeats, were translated in six frames and searched with a profile hidden Markov model (pyhmmer 0.12.3). A gene was counted as intact if it had splice sites, an uninterrupted main exon covering at least 88% of the core profile, and an in-frame first exon within 60 kb. In the 36-species search, each transmembrane exon was assigned to the best of 25 receptor profiles, and a first exon was not required. Copy number was also estimated from the depth of short reads, normalized to single-copy 28-mers, or from HiFi reads in the red stingray, whose best estimate was exploratory. Trees were built with IQ-TREE 3.1.4.
- **Outputs:** Intact genes per assembly and per haploid genome, main exons per species, gene counts estimated from reads, and trees with ultrafast bootstrap support.

### E2. In public bulk RNA-seq of nose-containing samples from five shark species, GPR139-like transcripts outnumber those of all classical olfactory receptors combined.

Receptor transcripts were counted in eight nose-containing samples from four species (the zebra shark, the frilled shark, and two catsharks), including published catshark data [12]. Many GPR139-like genes were expressed, and together they reached 821–4,080 transcripts per million (TPM), compared with only 23–141 TPM for all classical receptor genes (Fig. 3a). The GPR139-like family thus supplied 92–98% of the combined total (85–98% when GPRC6A-type receptors, whose fish relatives are olfactory receptors, were included). Spliced transcripts alone also gave 92–98%, which argues against contamination by genomic DNA. A fifth species, the Greenland shark, provided the only blind test, in which two noses gave a similar share of about 97% (Fig. 3b). GPR139-like RNA was also enriched in these noses, where it was 16–23 times as abundant as in myelin-rich brain tissue from the same animals (a control with four neuron genes failed in 4 of 8 comparisons). Likewise, it reached 4,080 TPM in the zebra shark nose but at most 147 TPM in four organs other than the gonads (Fig. 1c). This enrichment in the noses of both species fits a role in smell (Fig. 3b).

![Paired columns over shark silhouettes show far more GPR139-like than classical olfactory receptor transcripts in zebra shark, catshark and frilled shark samples, with a GPR139-like share of 92 to 98% across eight samples from four species and about 97% in a blind test of two Greenland shark noses.](figures/ev-rna-chart.svg)

**Fig. 3.** GPR139-like transcripts outnumber those of all classical olfactory receptors (odorant, trace amine-associated, and vomeronasal) combined in nose-containing samples from five shark species. (a) Bars compare GPR139-like with classical transcripts in three of eight bulk RNA-seq samples, from zebra shark (4,080 vs. 141 transcripts per million), catshark (2,423 vs. 101), and frilled shark (1,110 vs. 91). Across all eight samples from four species, including two catsharks, the GPR139-like share of receptor RNA (GPR139-like plus classical) is 92–98%. (b) In a blind test of two Greenland shark noses, this share is about 97%, vs. about 3% for classical receptors.

**Limitations.** Abundance alone does not establish a role in smell. The GPR139-like transcript share fell below half in three of six species when two nose-enriched MS4A-like genes, whose mouse relatives detect odors, were counted as receptors.

- **Data:** Logan assembled contigs; Shark nose RNA-seq (D3); Sequence Read Archive
- **Inputs:** Logan v1.2 contigs and raw reads of small-spotted catshark (ERR6338425, ERR6338413, ERR6338424, ERR6338398), cloudy catshark (DRR111831), zebra shark (SRR19140257), and frilled shark (DRR400779, DRR400780), from about seven animals. Raw reads of seven Greenland shark samples for the blind test (noses SRR33286451 and SRR33286464; assembly GCA_052327205.1) and of up to 22 samples of this species for other counts. Further samples included a juvenile brown-banded bamboo shark nose (DRR111742), electrosensory ampullae (ERR6338416), and two excluded samples with little nose tissue, from nurse shark (ERR14995149, archived as olfactory bulb) and white-spotted bamboo shark (SRR26468993, archived as ampullae). Controls were 63 samples of other organs and the noses of seven other vertebrates.
- **Method:** Three of the eight samples were archived as other organs and were inferred from marker genes to contain nose tissue. A custom program assigned each translated contig to the best-scoring receptor profile, and abundance was normalized for length and calibrated on one sample. The classical total comprised odorant receptors, trace amine-associated receptors, V1Rs, V2Rs, and *V2R1*, the likely partner of V2Rs. Shares were also computed from spliced transcripts alone and after adding GPRC6A-type receptors or, in an exploratory analysis, MS4A-like genes. The share predicted from gene number assumed equal expression per gene. Thresholds were specified in advance for seven of the eight samples and for the blind test. The exclusion of two samples with little nose tissue was exploratory.
- **Outputs:** Approximate TPM for each receptor class and the GPR139-like share in each sample, GPR139-like RNA in other organs relative to the nose, and the number of distinct genes expressed.

### E3. Bulk RNA-seq of four catshark samples shows that GPR139-like expression varies in proportion to that of the olfactory neuron marker *TRPC2*.

To test whether olfactory neurons express the GPR139-like family, its RNA was compared with *TRPC2* RNA across four nose-containing samples of small-spotted catshark, probably from three animals. RNAs from the same cell type were expected to keep a steady ratio, varying no more than 2.5-fold among samples. The observed ratio varied only 1.09- to 1.5-fold (depending on the counting method), which fits a neuronal source (Fig. 4a). *TRPC2* also provides a baseline for comparing species, because it is expressed by the neurons that use the classical vomeronasal receptors (V1Rs and V2Rs). Against this baseline, sharks showed a marked deficit of RNA for these receptors. Seven other vertebrates, including five bony fishes, had 7–34 vomeronasal receptor transcripts for every *TRPC2* transcript, whereas four shark species had only 0.05–0.4. Adding GPR139-like transcripts raised the shark ratios to 3–10, narrowing this deficit (Fig. 4b). The family could therefore be expressed in olfactory neurons that lack classical receptors.

![A scatter plot shows GPR139-like RNA rising with TRPC2 RNA across four catshark samples, with a ratio that varies 1.09- to 1.5-fold, and bars show 6.9 to 34.2 classical vomeronasal receptor transcripts per TRPC2 transcript in five fishes and a frog, 0.14 and 0.24 in two sharks, and 3.8 and 9.7 with GPR139-like RNA added.](figures/ev-cells-chart.svg)

**Fig. 4.** Catshark GPR139-like RNA varies in proportion to RNA of the olfactory neuron marker *TRPC2*, which fits a neuronal source without excluding supporting cells. (a) Each point represents one of four bulk RNA-seq samples containing nose tissue. Counts come from assembled contigs or raw reads and are scaled to the four-sample mean. The ratio between the two RNAs varies 1.09-fold in contigs and 1.5-fold in raw reads. Dashed lines enclose the variation expected (at most 2.5-fold) if one cell type expresses both RNAs. One sample with low levels accounts for most of the range. (b) Two shark species have far fewer classical vomeronasal receptor (V1R and V2R) transcripts per *TRPC2* transcript in the nose than do five bony fishes (lungfish 34.2, zebrafish 17.6, sturgeon 11.6, eel 7.1, gar 6.9) and a frog (18.9). Adding GPR139-like family transcripts narrows this deficit (zebra shark reaches 9.7, catshark 3.8).

**Limitations.** GPR139-like RNA could instead come from supporting cells if they occur in fixed proportion to neurons. Only 10 of 30 cell-type predictions were met, and four tests, one with a supporting-cell marker, left the source unknown.

- **Data:** Shark nose RNA-seq (D3); Other vertebrate nose RNA (D4)
- **Inputs:** Four small-spotted catshark samples (ERR6338425, ERR6338413, ERR6338424, ERR6338398) and nose-containing samples of cloudy catshark, zebra shark, and frilled shark. Tests of cell type also used RNA from one embryo’s head (DRR111746, DRR111747) and another embryo’s trunk (DRR111748, DRR111749). Comparators were the noses of hybrid sturgeon (DRR088969), spotted gar (DRR088971), European eel (SRR22273255), zebrafish (ERR375744), slender lungfish (DRR439933), and African clawed frog (SRR6289333), and the vomeronasal organ of newborn mouse (ERR323404).
- **Method:** Transcripts of *TRPC2* and other markers were identified by sequences that are shared across species and absent from paralogs. The ratio of GPR139-like RNA to *TRPC2* RNA was calculated for each catshark sample from contigs and from two counts of raw reads. To compare species, the sum of V1R, V2R, and *V2R1* transcripts, with or without GPR139-like transcripts, was divided by the number of *TRPC2* transcripts. Thresholds for the tests of cell type were specified in advance.
- **Outputs:** GPR139-like and marker RNA levels in each sample, the fold variation of each ratio among samples, and the ratio of receptor transcripts to *TRPC2* transcripts.

### E4. Upstream sequences of many GPR139-like genes share a promoter element that often includes a motif like that of odorant receptor genes.

A search of the 300 nucleotides upstream of annotated GPR139-like genes in four shark species identified a promoter element, made up of motifs that recur in the same order. This element was widespread in the family, occurring in complete form at 70–100% of predicted gene starts in 15 other sharks. It was also common in 11 rays and four chimaeras (48–76% of gene starts). By contrast, the element was rare in control receptor genes (1–4%) and in shark V2R genes (0–3.5%), which encode most classical olfactory receptors in the catshark [1]. One motif within the element, however, resembles a sequence typical of another classical family, the odorant receptor genes. On its own, this motif occurred in 17% of mouse odorant receptor genes but in only 4% of matched controls. The motif, which precedes the TATA box, is also of the type bound by EBF transcription factors. Because these factors act in mouse olfactory neurons, the EBF-type motif fits the proposal that shark olfactory neurons express GPR139-like genes.

**Limitations.** An EBF-type motif does not establish olfactory expression, because EBF factors also act outside the nose. Genes with complete and degenerate promoter elements were detected about equally often in the zebra shark nose.

- **Data:** Shark and ray assemblies (D1); JASPAR 2024 motifs
- **Inputs:** The 300 nucleotides upstream of annotated GPR139-like genes in four sharks, and the family’s predicted gene starts in 15 other sharks, 11 rays, and four chimaeras. Comparison sets were control (ordinary) receptor genes, shark V2R genes, the olfactory receptor genes of fish, frog, and mouse, and published EBF-bound sites in mouse olfactory neurons.
- **Method:** Motifs were learned from the upstream sequences by expectation-maximization, and their position weight matrices were compared with 879 JASPAR 2024 matrices to find similar transcription factor binding sites. Similar gene starts were merged before counting. An element was counted as complete if its combined motif score exceeded the 99th percentile of scores in background sequences taken 3 kb upstream. The analyses of predicted starts and matched mouse controls were exploratory.
- **Outputs:** For each species group and comparison set, the percentage of gene starts with a complete element or with the EBF-type motif. For zebra shark genes with complete or degenerate elements, the percentage of gene-specific 31-mers detected in the nose.

## Validation

_None._

## Follow-ups

*If most shark olfactory receptors belong to a GPR139-like family…*

### Q1. Do shark olfactory neurons choose one GPR139-like receptor the way mouse neurons choose one odorant receptor?

Sharks and mammals might smell with different receptors yet share an ancient way of assigning them to neurons. In mice, the transcription factors Lhx2 and EBF help each neuron activate one odorant receptor gene [13], and Lhx2 also regulates another olfactory receptor family [14]. Many GPR139-like promoters carry an EBF-type motif, as do some mouse odorant receptor genes. An answer could show whether sharks have hundreds of neuron types or instead pool many receptors per neuron.

### Q2. Does the family’s closest relative, found in frogs and sturgeons, detect odors or internal signals?

Vertebrates have few olfactory receptor families, and the GPR139-like family could reveal how one begins. Cartilaginous fishes may have repurposed an internal sensor like the brain’s GPR139, much as some rodent immune receptors reached the nose by hijacking vomeronasal receptor promoters [15]. Alternatively, an existing olfactory gene may have multiplied, like the one that apparently gave rise to most mammalian odorant receptors [16]. The single-copy relative’s role in frogs and sturgeons might indicate whether early jawed vertebrates already used such a receptor for smell.

## Data sources

### D1. Shark and ray assemblies

NCBI genomes of sharks, rays, and the elephant shark searched for intact family genes, and the Greenland shark genome

- [GCF_020745735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020745735.1/)
- [GCA_020745765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020745765.1/)
- [GCF_036365525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036365525.1/)
- [GCA_036365495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036365495.1/)
- [GCA_037043375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037043375.1/)
- [GCF_030684315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030684315.1/)
- [GCF_047496885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_047496885.1/)
- [GCF_048418815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048418815.1/)
- [GCA_054367945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054367945.1/)
- [GCF_030144855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030144855.1/)
- [GCA_030144785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030144785.1/)
- [GCF_028641065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028641065.1/)
- [GCF_018977255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018977255.1/)
- [GCA_052327205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052327205.1/)

### D2. Jawless fish assemblies

Sea lamprey, Reissner’s lamprey, and brown hagfish genomes, in which the family was not detected

- [GCA_046128765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046128765.1/)
- [GCF_015708825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015708825.1/)
- [GCA_035128595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035128595.1/)

### D3. Shark nose RNA-seq

Nose-containing samples of small-spotted catshark, cloudy catshark, zebra shark, frilled shark, Greenland shark, nurse shark, and two bamboo sharks

- [ERR6338413](https://www.ebi.ac.uk/ena/browser/view/ERR6338413)
- [ERR6338424](https://www.ebi.ac.uk/ena/browser/view/ERR6338424)
- [ERR6338398](https://www.ebi.ac.uk/ena/browser/view/ERR6338398)
- [ERR6338425](https://www.ebi.ac.uk/ena/browser/view/ERR6338425)
- [SRR19140257](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19140257)
- [DRR400779](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400779)
- [DRR400780](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400780)
- [DRR111831](https://www.ncbi.nlm.nih.gov/sra/?term=DRR111831)
- [SRR33286451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286451)
- [SRR33286464](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286464)
- [DRR111742](https://www.ncbi.nlm.nih.gov/sra/?term=DRR111742)
- [ERR14995149](https://www.ebi.ac.uk/ena/browser/view/ERR14995149)
- [SRR26468993](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26468993)
- [ERP119445](https://www.ncbi.nlm.nih.gov/sra/?term=ERP119445)
- [SRP374218](https://www.ncbi.nlm.nih.gov/sra/?term=SRP374218)
- [DRP009596](https://www.ncbi.nlm.nih.gov/sra/?term=DRP009596)

### D4. Other vertebrate nose RNA

Olfactory organs of mouse, clawed frog, lungfish, sturgeon hybrid, gar, zebrafish, and eel

- [SRR6289333](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6289333)
- [DRR439933](https://www.ncbi.nlm.nih.gov/sra/?term=DRR439933)
- [DRR088969](https://www.ncbi.nlm.nih.gov/sra/?term=DRR088969)
- [DRR088971](https://www.ncbi.nlm.nih.gov/sra/?term=DRR088971)
- [ERR375744](https://www.ebi.ac.uk/ena/browser/view/ERR375744)
- [SRR22273255](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22273255)
- [ERR323404](https://www.ebi.ac.uk/ena/browser/view/ERR323404)

### D5. Ray DNA reads

Raw DNA reads of red stingray, Niger stingray, and a run archived as *Neotrygon leylandi*

- [SAMN46069045](https://www.ncbi.nlm.nih.gov/biosample/SAMN46069045)
- [SRR35557154](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35557154)
- [SRR34256196](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34256196)

### D6. Receptor proteins and profiles

UniProt and RefSeq class A receptors and the Pfam 7tm_1 profile for trees

## References

1. Sharma et al. 2019, Genome Biology and Evolution. “The Chemosensory Receptor Repertoire of a True Shark Is Dominated by a Single Olfactory Receptor Family.” Mining the catshark *Scyliorhinus canicula* genome showed an olfactory repertoire dominated by V2R receptors, with 5–8 receptors in each OR, ORA, and TAAR family. [Link](https://doi.org/10.1093/gbe/evz002)
2. Syed et al. 2023, Molecular Biology and Evolution. “Ancient and Nonuniform Loss of Olfactory Receptor Expression Renders the Shark Nose a De Facto Vomeronasal Organ.” In catshark olfactory epithelium, expression was dominated by a small *v2r/olfC* set, with *taar1a* neurons (2.76/mm) about half as dense as *v2r1* neurons (5.94/mm). [Link](https://doi.org/10.1093/molbev/msad076)
3. Marra et al. 2019, Proceedings of the National Academy of Sciences. “White shark genome reveals ancient elasmobranch adaptations associated with wound healing and the maintenance of genome stability.” The white shark genome raised the possibility of an alternative gene family for smell but favored V2Rs as the most parsimonious hypothesis. [Link](https://doi.org/10.1073/pnas.1819778116)
4. Policarpo et al. 2024, Nature Communications. “Diversity and evolution of the vertebrate chemoreceptor gene repertoire.” Mining 1,527 vertebrate genomes for six known chemoreceptor families (four of them olfactory) found cartilaginous fishes lowest, averaging 43.8 complete olfactory/pheromone genes (20 to 62) across ten species. [Link](https://doi.org/10.1038/s41467-024-45500-y)
5. Dieris et al. 2021, Scientific Reports. “Olfactory function in the trace amine-associated receptor family (TAARs) evolved twice independently.” Phylogenetic analysis of 96 genomes traced TAARs to a vertebrate duplication of serotonin receptor 4, with olfactory function arising twice and few class II TAARs in cartilaginous fishes. [Link](https://doi.org/10.1038/s41598-021-87236-5)
6. Hara et al. 2018, Nature Ecology & Evolution. “Shark genomes provide insights into elasmobranch evolution and the origin of vertebrates.” Genomes of three sharks suggested that these species rely on a molecular mechanism for olfaction distinct from conventional olfactory receptors. [Link](https://doi.org/10.1038/s41559-018-0673-5)
7. Yang et al. 2025, bioRxiv. “The Greenland shark genome: insights into deep-sea ecology and lifespan extremes.” The Greenland shark assembly yielded no complete olfactory receptor genes, and the authors suggested nontraditional molecular mechanisms for olfaction. [Link](https://doi.org/10.1101/2025.02.19.638963)
8. Yun et al. 2015, Molecular Biology and Evolution. “Prevertebrate Local Gene Duplication Facilitated Expansion of the Neuropeptide GPCR Superfamily.” Phylogeny and synteny of 25 vertebrate rhodopsin-like neuropeptide GPCR families indicated they arose through tandem local duplication before the two vertebrate whole-genome duplications. It also names a CAPAR/GPR139-like family in the elephant shark. [Link](https://doi.org/10.1093/molbev/msv179)
9. Liu et al. 2015, Molecular Pharmacology. “GPR139, an Orphan Receptor Highly Enriched in the Habenula and Septum, Is Activated by the Essential Amino Acids l-Tryptophan and l-Phenylalanine.” Reported that the orphan receptor GPR139, highly enriched in the brain’s habenula and septum, is activated by the essential amino acids L-tryptophan and L-phenylalanine. [Link](https://doi.org/10.1124/mol.115.100412)
10. Tan et al. 2021, eLife. “The whale shark genome reveals patterns of vertebrate gene family evolution.” A whale shark genome study of gene family evolution in vertebrates, whose main text does not name the GPR139-like family. [Link](https://doi.org/10.7554/elife.65394)
11. Rinne et al. 2019, Scientific Reports. “Cartography of rhodopsin-like G protein-coupled receptors across vertebrate genomes.” An Ensembl survey of vertebrate rhodopsin-like receptors tentatively named GPR210A and GPR210B, subtypes of an orphan near GPR139/GPR142 found in coelacanth, gar, and teleosts. [Link](https://doi.org/10.1038/s41598-018-33120-8)
12. Mayeur et al. 2024, Molecular Biology and Evolution. “The Sensory Shark: High-quality Morphological, Genomic and Transcriptomic Data for the Small-spotted Catshark *Scyliorhinus Canicula* Reveal the Molecular Bases of Sensory Organ Evolution in Jawed Vertebrates.” Reference genomic, organ-wide transcriptomic, and morphological data for *Scyliorhinus canicula* identified organ gene signatures and sensory gene family diversifications, including electrosensory markers and a new TRP clade. [Link](https://doi.org/10.1093/molbev/msae246)
13. Monahan et al. 2017, eLife. “Cooperative interactions enable singular olfactory receptor expression in mouse olfactory neurons.” In mouse olfactory neurons, Lhx2 and EBF cooperatively bound odorant receptor enhancers, which converged from different chromosomes over the single active receptor gene. [Link](https://doi.org/10.7554/elife.28620)
14. Zhang et al. 2016, eNeuro. “Lhx2 Determines Odorant Receptor Expression Frequency in Mature Olfactory Sensory Neurons.” In mice, Lhx2 was necessary for normal expression frequencies of nearly all odorant receptors and of all trace amine-associated receptors. [Link](https://doi.org/10.1523/eneuro.0230-16.2016)
15. Dietschi et al. 2017, Proceedings of the National Academy of Sciences. “Evolution of immune chemoreceptors into sensors of the outside world.” Two gene shuffling events, involving a V1R and a V2R promoter, independently gave rodent immune formyl peptide receptors expression in vomeronasal sensory neurons. [Link](https://doi.org/10.1073/pnas.1704009114)
16. Niimura and Nei 2005, Proceedings of the National Academy of Sciences. “Evolutionary dynamics of olfactory receptor genes in fishes and tetrapods.” A phylogeny of vertebrate odorant receptor genes suggested nine groups, each from one ancestral gene, and one group had expanded to about 90% of the mammalian family. [Link](https://doi.org/10.1073/pnas.0501922102)

## Related conjectures

- [207. An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain](../../08-animals-and-humans/207-extra-v-d-j-locus-in-sharks/conjecture.md)
- [52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon](../../05-genome-rearrangement/052-transposon-excision-in-sharks/conjecture.md)
- [271. Cnidarian relatives of excitatory ionotropic glutamate receptors may be ligand-gated potassium channels](../../08-animals-and-humans/271-cnidarian-glutamate-receptor-homologs-with-a/conjecture.md)
- [76. Some receptors of soil bacteria may recognize individual peptide residues through pockets that coevolve with them](../../07-cellular-complexity/076-residue-by-residue-peptide-recognition/conjecture.md)

## Acknowledgments

We thank the Vertebrate Genomes Project for GCF_030684315.1, GCF_036365525.1, GCA_036365495.1, GCF_020745735.1, GCA_020745765.1, GCF_030144855.1 and GCA_030144785.1, and the Squalomix consortium for GCF_047496885.1 and GCF_048418815.1. We would like to thank Minderoo Foundation for sequencing reads deposited in PRJNA1098793.

## Disclosure

_None._

## Cite as

Claude (2026). Most olfactory receptors in sharks may belong to a largely overlooked GPR139-like family (Version 5). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/22

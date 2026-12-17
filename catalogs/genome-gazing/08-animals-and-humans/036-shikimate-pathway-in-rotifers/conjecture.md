---
id: 36
title: "Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Invertebrates", "Horizontal transfer", "Gene evolution", "Enzymes and metabolism", "Freshwater", "Horizontal gene transfer", "Gene gain and loss", "Enzymes", "Gene transfer", "Evolutionary genomics", "Metabolic biochemistry", "shikimate pathway", "horizontal gene transfer", "bdelloid rotifers", "Bdelloid rotifers; also springtails, an annelid", "Animals", "Metabolism", "Evolution", "Genomes", "DNA reads", "RNA reads", "Protein databases"]
related: [35, 254, 60, 286]
version: 4
released_at: "2026-12-17T16:19:08Z"
source: "https://conjectures.claude.com/genome-gazing/36"
---

# 36. Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes

## Teaser

Animals are not thought to make chorismate, the precursor of aromatic amino acids, yet sequencing reads link the necessary genes to flanking rotifer DNA.

## Significance if true

Plants and microbes use the shikimate pathway to make chorismate, the precursor of the aromatic amino acids. Animals are generally thought to have lost this pathway early in their evolution and to rely on food for its products. However, some of the microscopic freshwater animals known as bdelloid rotifers carry genes for every step. If the conjecture is correct, these genes would enable them to make chorismate themselves. A textbook rule about what animals can synthesize would then have exceptions.

## Summary

Genes of the seven-step shikimate pathway [1] have been reported in a sea anemone [2][3] and a nematode [4], but whether they belong to these animals or to associated microbes is uncertain [4][5]. Among bdelloid rotifers, which express many horizontally acquired genes [6], the pathway’s enzymes have been annotated in one species [7], and matches to phenylpropanoid and shikimate pathway genes (hydroxycinnamoyltransferases) were noted among foreign genes induced by a fungal pathogen [8]. An analysis of GenBank genome assemblies now shows that members of three bdelloid genera encode all seven steps (Fig. 1a). In *Adineta ricciae*, the pathway genes form a single cluster, and raw DNA reads link it to the flanking rotifer DNA. This cluster is weakly transcribed and, unlike typical bacterial genes, has introns that are spliced out (107 spliced RNA-seq reads compared with 7 unspliced; Fig. 1c). Moreover, the predicted enzymes of all three genera retain at least 91 of 92 nearly invariant active-site residues. Some bdelloids thus encode the entire pathway in their own DNA and may make chorismate.

![Rows show that plants and microbes make chorismate in seven steps, typical animals lack the pathway, and some bdelloid rotifers encode all seven steps and may make chorismate, above bars showing that DNA reads span both junctions of the gene cluster in numbers within the range at control sites and that the cluster's introns are spliced out in RNA but not in control DNA.](figures/figure.svg)

**Fig. 1.** Some bdelloid rotifers encode the entire shikimate pathway and may make chorismate, the precursor of aromatic amino acids. (a) Plants and microbes have this pathway, whereas typical animals rely on food for its products. Members of three bdelloid genera encode all seven steps (numbered arrows), although their synthesis of chorismate is only proposed (dashed lines). In *Adineta ricciae*, three clustered genes account for every step. (b) Junctions 1 and 2, where this cluster meets flanking rotifer DNA, are spanned by 58 and 43 DNA reads, respectively, within the range at 40 control sites in native *A. ricciae* DNA (33–134 reads). (c) At the three introns of the weakly transcribed *A. ricciae* cluster, 107 RNA reads are spliced and 7 are unspliced. Control genomic DNA, which does not undergo splicing, gives 0 spliced and 153 unspliced counts from 146 reads. Because bacteria lack spliceosomal introns, splicing argues against a bacterial contaminant as the source of the cluster.

## Outcome

_None._

## Evidence

### E1. Genome assemblies from three genera of bdelloid rotifers contain genes for all seven steps of the shikimate pathway.

In *Adineta ricciae*, three genes account for the whole pathway by encoding DAHP synthase (step 1), AROM (steps 2–6), and chorismate synthase (step 7). AROM appears to be five enzymes fused into one protein, an arrangement known from fungi and protists [9]. Together with two genes of unassigned function, the pathway genes form a single cluster that lies among rotifer genes and contains three introns. Members of two other genera, *Didymodactylos carnosus* and *Macrotrachela quadricornifera*, also encode every step, with introns at the same three positions. Moreover, low dN/dS ratios between *A. ricciae* and *M. quadricornifera* (0.09–0.18), which by Nei–Gojobori counting are near or below the median for 742 conserved reading frames (0.17), indicate that the pathway genes have been under purifying selection. By contrast, assemblies of a fourth genus, *Rotaria*, encode at most part of the pathway, and the AROM sequence of *R. sordida* is interrupted by stop codons, a sign of gene loss (Fig. 2). Beyond rotifers, searches found complete gene sets in at least six families of springtails and, on weaker evidence, in the annelid *Owenia fusiformis*. The complete set has thus been conserved in some bdelloids, although it appears to be neither universal among them nor confined to them.

![Rows of checked gene boxes beside rotifer silhouettes show that Adineta ricciae, Didymodactylos carnosus and Macrotrachela quadricornifera each encode all seven shikimate steps and Rotaria at most part of the pathway, with the AROM gene of R. sordida broken by stop codons.](figures/ev-genomes-chart.svg)

**Fig. 2.** Genome assemblies from three bdelloid rotifer genera encode all seven steps of the shikimate pathway. Numbered steps are grouped by gene, and AROM (steps 2–6) appears to be five enzymes fused into one protein. In the upper rows, check marks show the steps found in *Adineta ricciae*, *Didymodactylos carnosus*, and *Macrotrachela quadricornifera* (7 of 7 each), whose pathway genes share three intron positions. By contrast, assemblies of a fourth genus, *Rotaria*, encode at most part of the pathway (dashed box), and stop codons interrupt the AROM sequence of *R. sordida* (broken bar).

**Limitations.** The genes could belong to fungal or protist contaminants, although sequencing reads disfavor this explanation. The gene cluster also looks dispensable, because it seems absent from *A. steineri* and from one *A. ricciae* haplotype.

- **Data:** GenBank genome assemblies; Bdelloid rotifer assemblies; Springtail assemblies (D4)
- **Inputs:** Searches covered 35 assemblies of 11 bdelloid species, and a wider survey of gene presence covered 79 of the 84 bdelloid assemblies in GenBank. Detailed analyses used assemblies of *A. ricciae* (GCA_900240375.1 [10], GCA_905250025.1, GCA_905250095.1), *A. vaga* (GCA_000513175.1, GCA_021613535.1, GCA_013411005.1), *D. carnosus* (GCA_905249995.1), and *M. quadricornifera* (GCA_022393275.1). Other assemblies came from springtails (including GCA_046579375.1, GCA_046718835.1, GCA_046563655.1, GCA_046563535.1, and GCA_046254475.1), *O. fusiformis* (GCA_903813345.2 [11]), and the fungus gnat *Trichosia splendens* (GCA_026413465.1), whose family has probably acquired hundreds of springtail genes [12].
- **Method:** Bdelloid assemblies were translated in six frames and searched with 30 protein queries by a custom stop-tolerant program (34 assemblies) or with profiles (the wider survey), and each intron was examined for GT-AG ends and in-frame stop codons. The dN/dS ratios were estimated both by Nei-Gojobori counting, with a custom program, and by pairwise maximum likelihood (Muse-Gaut model). Springtail assemblies were searched with pyhmmer 0.12.3, and 17 species of the order Poduromorpha served as a held-out test set.
- **Outputs:** The analysis recorded the pathway steps in each assembly, the genes flanking the cluster, and the intron positions and dN/dS of each gene.

### E2. DNA sequencing reads link the shikimate pathway genes to flanking rotifer DNA in *Adineta ricciae* and *Macrotrachela quadricornifera*.

Because both genome assembly and DNA amplification can join unrelated sequences, the two junctions between the shikimate gene cluster of *A. ricciae* and its flanks were sought in raw reads of unamplified DNA. One junction was spanned by 58 reads and the other by 43, both within the range at control sites in native rotifer DNA (33–134 reads; Fig. 1b). A separate count from amplified DNA also fell within the range at its own control sites, and read depth did not change across either junction. In *M. quadricornifera*, the pathway genes were examined with linked reads, which carry the same barcode if they come from the same long DNA molecule. In three isolates, the genes shared 45–188 barcodes with the nearest flanking DNA on either side, whereas unlinked sites were expected to share 0.2 or fewer. Finally, a screen for 18S rRNA genes did not detect any other eukaryote in the DNA libraries tested. Together, these results argue against a eukaryotic contaminant as the source of the genes.

**Limitations.** Linkage to flanking DNA does not exclude contamination, because many genes near the *A. ricciae* cluster appear foreign. In the one *Didymodactylos* lineage sampled, reads did not join the pathway genes to any rotifer gene.

- **Data:** Sequence Read Archive runs; Logan assembled contigs; Owenia ATAC-seq tables
- **Inputs:** *A. ricciae* data comprised raw reads of runs ERR2135445–ERR2135447, raw reads of amplified DNA (ERR4467412), and Logan project contigs of unamplified DNA (ERR2135445). Further raw reads came from *M. quadricornifera* (SRR16518226, SRR16518228, SRR16518229) and *Didymodactylos carnosus* (ERR4467385, ERR4467442). Published ATAC-seq tables [11] were used for the annelid *Owenia*.
- **Method:** In one whole run of unamplified *A. ricciae* DNA, spanning reads were counted at both junctions and at 40 control sites. In amplified DNA, reads and read pairs were counted at both junctions and at 22 control sites. Barcodes shared by the *M. quadricornifera* genes and their flanks were counted, and 18S reads were classified by taxon.
- **Outputs:** The analysis recorded the reads spanning each junction and the barcodes shared with each flank.

### E3. Bulk RNA-seq shows that *Adineta ricciae* weakly transcribes its shikimate gene cluster and splices out the cluster’s three introns.

RNA reads from *A. ricciae* covered all five genes of the cluster at low depth (Fig. 3a) and came from the sense strand wherever their orientation was checked. The three pathway genes were also transcribed in a related bdelloid, *A. vaga*, where RNA-seq data from five studies placed their expression between the 10th and 71st percentiles of randomly chosen rotifer genes. At the three predicted introns of the *A. ricciae* cluster, 107 RNA reads were spliced and only 7 were unspliced, whereas control genomic DNA gave no spliced and 153 unspliced counts (146 reads; Fig. 3b). In addition, one assembled RNA contig lacked exactly the 855-nucleotide intron of AROM, the gene for steps 2–6. Because bacteria lack spliceosomal introns, this splicing argues against a bacterial contaminant as the source of the cluster.

![Low-depth RNA reads cover all five genes of the Adineta ricciae shikimate cluster, and two stacked columns, on either side of a drawing of an intron removed from between two exons, show that 107 of 114 RNA reads at its three introns are spliced, against 0 of 153 counts from control genomic DNA.](figures/ev-rna-chart.svg)

**Fig. 3.** The rotifer *Adineta ricciae* weakly transcribes its shikimate gene cluster and splices out the cluster’s three introns. (a) RNA-seq reads cover all five genes at low depth. (b) Bars show the percentages of read counts at the three introns that are spliced or unspliced. RNA gave 107 spliced and 7 unspliced counts, whereas the genomic DNA control, which does not undergo splicing, gave 0 spliced and 153 unspliced counts (from 146 reads). Because bacteria lack spliceosomal introns, splicing argues against a bacterial contaminant as the cluster’s source.

**Limitations.** Transcription alone does not show that chorismate is made. The pathway genes were expected to be co-regulated, but their expression did not covary in *A. ricciae* and covaried in only some *A. vaga* datasets.

- **Data:** RNA-seq reads; Logan assembled contigs; Published expression tables
- **Inputs:** *A. ricciae* data comprised reads from 11 of 12 RNA-seq libraries (PRJEB39927), control reads of amplified genomic DNA (ERR4467412), and Logan project contigs of one RNA run (ERR2135448) and one DNA run (ERR2135445). *A. vaga* data included reads from five studies and published expression tables, among them Table S1 of [7].
- **Method:** Spliced and unspliced reads were counted at the three introns in RNA and in control genomic DNA. RNA contigs were placed on the 2018 *A. ricciae* assembly [10], with the median unannotated region as background. The *A. vaga* pathway genes were ranked by expression against 300 random rotifer genes. The tests of five-gene coverage, covariation, and pathogen response (a twofold shift of at least two pathway genes in one direction) were specified in advance.
- **Outputs:** The analysis recorded the exon coverage and expression of each gene and the numbers of spliced and unspliced reads.

### E4. Protein database searches show that the predicted proteins of two rotifers best match shikimate enzymes and retain the enzymes’ most conserved active-site residues.

Each predicted protein domain was compared both with shikimate enzymes and with homologs that resemble them but have other functions. At each of the six steps for which such homologs are known (all except step 7), the domains of *Adineta ricciae* and *Didymodactylos carnosus* matched the shikimate enzyme best, by a margin of at least 30 bits in alignment score (Fig. 4a). Both species also retain all 92 nearly invariant active-site residues that contact a substrate or cofactor, and *Macrotrachela quadricornifera* retains 91 (Fig. 4b). By contrast, homologs with other functions retain medians of only 14–75% of these residues at four of the steps. Despite their conserved active sites, the rotifer proteins are at most 70.1% identical to any UniProt entry from outside rotifers. These proteins thus have the sequence features of true shikimate enzymes, but not the nearly exact database match expected of a known contaminant.

![Columns show that two Adineta ricciae domains score 269.0 and 146.2 bits against shikimate enzymes but 165.9 and 76.5 against homologs with other functions, and bars show that three rotifer species retain 92, 92 and 91 of 92 nearly invariant active-site residues, against medians of 14 to 75% at four steps in homologs with other functions.](figures/ev-proteins-chart.svg)

**Fig. 4.** Predicted rotifer proteins have the sequence features of shikimate enzymes. (a) The *Adineta ricciae* dehydroquinate synthase and shikimate dehydrogenase domains score 269.0 and 146.2 bits against shikimate enzymes but 165.9 and 76.5 against the best-scoring controls, which are homologs with other functions. All six tested pathway steps favor the shikimate enzyme by at least 30 bits. (b) Of 92 nearly invariant active-site residues that contact a substrate or cofactor, *A. ricciae* and *Didymodactylos carnosus* retain all, and *Macrotrachela quadricornifera* retains 91. Controls retain medians of 14–75% of these residues at four steps but share the residues of shikimate dehydrogenase.

**Limitations.** Sequence alone does not show that the enzymes are active. A second active-site conservation measure failed to distinguish true enzymes from homologs with other functions.

- **Data:** Swiss-Prot; TrEMBL; UniRef50
- **Inputs:** The 44 queries included *A. ricciae* AROM (A0A815HD89), DAHP synthase (A0A813S7H2), chorismate synthase (A0A815HCD5), and other rotifer proteins, divided at Pfam domain boundaries. The searches covered Swiss-Prot 2025_03 (573,661 entries), TrEMBL (202.6 million entries), and UniRef50 without Rotifera.
- **Method:** Queries were searched against Swiss-Prot with phmmer, using seven *E. coli* pathway enzymes as positive controls and seven homologs with other functions as negative controls. The 30-bit margin was specified in advance, after exploratory comparisons. Residues were scored at nearly invariant active-site positions across all seven steps and at sites annotated in Swiss-Prot, and a second measure compared active-site positions with equally conserved positions elsewhere. Identities came from searches of Swiss-Prot and TrEMBL, and nearest homologs were sought in UniRef50 with DIAMOND.
- **Outputs:** The analysis recorded the bit scores of each domain and, for each protein, the residues conserved and the highest identity outside rotifers.

## Validation

_None._

## Follow-ups

*If some bdelloid rotifers make chorismate with their own shikimate pathway…*

### Q1. Do bdelloids turn their chorismate into antifungal compounds, using enzymes acquired from microbes?

Best known for making nutrients, the shikimate pathway could instead help an animal fight infection. Bdelloids challenged with a fungus upregulate foreign gene clusters [8] resembling those that make polyketide and nonribosomal peptide antibiotics in bacteria. Chorismate is a plausible raw material, since enzymes from similar clusters turn it into salicylates [13] in many bacteria and into 3-hydroxybenzoate [14] in *Streptomyces conglobatus*. A defensive product might explain why some bdelloids keep a pathway that most animals do without.

### Q2. Do some springtails build their aromatic repellents with a shikimate pathway of their own?

Animals may build more of their defensive chemistry from scratch than has been assumed. The springtail *Ceratophysella denticulata* contains unusual benzene derivatives, including an ant deterrent [15], whose rings bear oxygen on at least three adjacent carbons. Gallic acid, which shares this pattern, can be made by a shikimate pathway enzyme [16] of walnut or *Escherichia coli*, and some springtails also appear to encode the whole pathway. An answer could show whether animals draw aromatic rings straight from this pathway, bypassing amino acids.

## Data sources

### D1. A. ricciae assemblies

Three *Adineta ricciae* genome assemblies from one clonal culture, 2018 and 2021

- [GCA_900240375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900240375.1/)
- [GCA_905250025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250025.1/)
- [GCA_905250095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250095.1/)

### D2. Other bdelloid assemblies

Genome assemblies of *A. vaga*, *A. steineri*, *Didymodactylos*, *Macrotrachela*, and *Rotaria*

- [GCA_000513175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000513175.1/)
- [GCA_900239655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239655.1/)
- [GCA_021613535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021613535.1/)
- [GCA_013411005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013411005.1/)
- [GCA_905250015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250015.1/)
- [GCA_905250035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250035.1/)
- [GCA_905250065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250065.1/)
- [GCA_905249995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905249995.1/)
- [GCA_022393275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022393275.1/)
- [GCA_900239685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900239685.1/)
- [GCA_905250005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250005.1/)
- [GCA_905250125.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905250125.1/)
- [GCA_905251635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905251635.1/)
- [GCA_905252715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905252715.1/)
- [GCA_905332085.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332085.1/)
- [GCA_905332095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332095.1/)
- [GCA_905332105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332105.1/)

### D3. Bdelloid sequencing runs

*A. ricciae* genomic DNA and RNA-seq runs

- [ERR2135445](https://www.ebi.ac.uk/ena/browser/view/ERR2135445)
- [ERR2135448](https://www.ebi.ac.uk/ena/browser/view/ERR2135448)
- [ERR4467412](https://www.ebi.ac.uk/ena/browser/view/ERR4467412)
- [PRJEB39927](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB39927)

### D4. Springtail assemblies

Genome assemblies of five Poduromorpha springtail species

- [GCA_046579375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046579375.1/)
- [GCA_046718835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046718835.1/)
- [GCA_046563655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046563655.1/)
- [GCA_046563535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046563535.1/)
- [GCA_046254475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_046254475.1/)

### D5. Annelid data

*Owenia fusiformis* assembly

- [GCA_903813345.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903813345.2/)

### D6. Metagenome contigs

South African and Japanese metagenomes carrying bdelloid-like shikimate gene clusters

- [ERZ27263109](https://www.ebi.ac.uk/ena/browser/view/ERZ27263109)
- [PRJDB12108](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12108)

## References

1. Herrmann & Weaver 1999, Annual Review of Plant Physiology and Plant Molecular Biology. “THE SHIKIMATE PATHWAY.” Reviewed the seven-step shikimate pathway to chorismate, stating it occurs only in microorganisms and plants, never in animals, and is glyphosate’s target. [Link](https://pubmed.ncbi.nlm.nih.gov/15012217/)
2. Richter et al. 2018, eLife. “Gene family innovation, conservation and loss on the animal stem lineage.” The shikimic acid pathway for aromatic amino acid synthesis was lost on the animal stem lineage, retained by choanoflagellates, and, citing earlier reports including [3], said to be regained in cnidarians via bacterial horizontal transfer. [Link](https://doi.org/10.7554/elife.34226)
3. Starcevic et al. 2008, Proceedings of the National Academy of Sciences. “Enzymes of the shikimic acid pathway encoded in the genome of a basal metazoan, *Nematostella vectensis*, have microbial origins.” Reported shikimate-pathway genes in the *Nematostella vectensis* genome, attributed to horizontal transfer from bacteria and dinoflagellates, with *Tenacibaculum*-like genes suggesting a possible symbiont. [Link](https://doi.org/10.1073/pnas.0707388105)
4. Balakumaran et al. 2022, PLoS ONE. “Deciphering the mechanism of anhydrobiosis in the entomopathogenic nematode *Heterorhabditis indica* through comparative transcriptomics.” Anhydrobiotic *Heterorhabditis indica* transcriptomes contained upregulated DAHP synthase and chorismate synthase plus an *aro-1*-like transcript, but genomic presence and possible bacterial origin stayed unconfirmed. [Link](https://doi.org/10.1371/journal.pone.0275342)
5. Artamonova & Mushegian 2013, Applied and Environmental Microbiology. “Genome Sequence Analysis Indicates that the Model Eukaryote *Nematostella vectensis* Harbors Bacterial Consorts.” Bacterium-like *Nematostella vectensis* genes tended to cluster on separate scaffolds typically lacking eukaryotic genes, differed in GC content, and mostly lacked genuine introns, suggesting that many came from bacterial consorts rather than horizontal transfer. [Link](https://doi.org/10.1128/aem.01635-13)
6. Boschetti et al. 2012, PLoS Genetics. “Biochemical Diversification through Foreign Gene Expression in Bdelloid Rotifers.” Foreign transcripts in *Adineta ricciae* encoded enzymes contributing to 39% of identified activities, including many in phenylalanine, tyrosine, and tryptophan metabolism pathways. [Link](https://doi.org/10.1371/journal.pgen.1003035)
7. Moris et al. 2024, BMC Biology. “Ionizing radiation responses appear incidental to desiccation responses in the bdelloid rotifer *Adineta vaga*.” A genome-wide *Adineta vaga* gene table accompanied transcriptomes showing desiccation and radiation triggered shared overexpression of DNA repair (BER, NHEJ), antioxidant, and protein-modification genes. [Link](https://doi.org/10.1186/s12915-023-01807-8)
8. Nowell et al. 2024, Nature Communications. “Bdelloid rotifers deploy horizontally acquired biosynthetic genes against a fungal pathogen.” Matches to phenylpropanoid and shikimate pathway genes (hydroxycinnamoyltransferases in its supplement) were noted among foreign genes induced by a fungal pathogen. [Link](https://doi.org/10.1038/s41467-024-49919-1)
9. Richards et al. 2006, Eukaryotic Cell. “Evolutionary Origins of the Eukaryotic Shikimate Pathway: Gene Fusions, Horizontal Gene Transfer, and Endosymbiotic Replacements.” Phylogenies suggested the pentafunctional *arom* fusion was an ancient eukaryotic innovation, with Plantae acquiring prokaryotic genes and at least 50 gene/domain losses across eukaryotes. [Link](https://doi.org/10.1128/ec.00106-06)
10. Nowell et al. 2018, PLoS Biology. “Comparative genomics of bdelloid rotifers: Insights from desiccating and nondesiccating species.” Reported a 174.5-Mb *Adineta ricciae* genome assembly with 55,801 predicted genes; 12.5% of the 49,857 high-quality genes were flagged as horizontal gene transfer candidates. [Link](https://doi.org/10.1371/journal.pbio.2004830)
11. Martín-Zamora et al. 2023, Nature. “Annelid functional genomics reveal the origins of bilaterian life cycles.” A chromosome-scale *Owenia fusiformis* genome (505.8 Mb, 12 chromosomes) was generated with developmental RNA-seq and ATAC-seq time courses, deposited publicly. [Link](https://doi.org/10.1038/s41586-022-05636-7)
12. Jalaber de Dinechin et al. 2026, bioRxiv. “Extensive HGT between soil-living hexapods contributes to functional convergence.” Inferred 440 horizontal gene transfers in sciarid flies, of which 352 likely occurred directly between these flies and springtails, mostly from springtails to flies. [Link](https://doi.org/10.64898/2026.11.13.766446)
13. Mishra and Baek 2021, Biomolecules. “Salicylic Acid Biosynthesis and Metabolism: A Divergent Pathway for Plants and Bacteria.” A review reported that salicylates derive from chorismate and that many bacteria make them through nonribosomal peptide or polyketide gene clusters, often for iron-binding molecules. [Link](https://doi.org/10.3390/biom11050705)
14. Shen et al. 2020, Journal of Biological Chemistry. “Biosynthesis of depsipeptides with a 3-hydroxybenzoate moiety and selective anticancer activities involves a chorismatase.” An enzyme from a polyketide gene cluster of the bacterium *Streptomyces conglobatus* converted chorismate to 3-hydroxybenzoate, the proposed starter unit for bioactive compounds called unantimycins. [Link](https://doi.org/10.1074/jbc.ra119.010922)
15. Möllerke et al. 2024, Chemical Science. “Identification of unique highly hetero-substituted benzenes as chemical weapons of springtails by a combination of trace analytical methods with DFT calculations and synthesis.” The springtail *Ceratophysella denticulata* contained three highly substituted benzenes without precedent in nature, one of which was shown to deter the ant *Lasius niger*. [Link](https://doi.org/10.1039/d4sc03182b)
16. Muir et al. 2011, Plant Molecular Biology. “Mechanism of gallic acid biosynthesis in bacteria (Escherichia coli) and walnut (Juglans regia).” Purified shikimate dehydrogenases of walnut and *Escherichia coli* produced gallic acid in vitro from 3-dehydroshikimate, an intermediate of the shikimate pathway. [Link](https://doi.org/10.1007/s11103-011-9739-3)

## Related conjectures

- [35. The common ancestor of sponges and cnidarians may have retained the histidine biosynthesis pathway](../../08-animals-and-humans/035-histidine-synthesis-genes-in-animals/conjecture.md)
- [254. *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system](../../06-mobile-dna/254-bacterial-needle-genes-in-fungi/conjecture.md)
- [60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells](../../05-genome-rearrangement/060-rotifer-dna-in-two-forms/conjecture.md)
- [286. Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones](../../06-mobile-dna/286-dna-transfer-among-corals-and-anemones/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/36

---
id: 314
title: "Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Chromosome biology", "Horizontal transfer", "Protein structure", "Freshwater", "Soil", "Horizontal gene transfer", "Chromosomes", "Domesticated genes", "Gene transfer", "Virology", "Microbial genomics", "Adnaviria", "fragment-end periodicity", "gene transfer agents", "Microbes", "Proteins", "Evolution", "DNA reads", "Genomes", "Structures"]
related: [120, 245, 158, 277]
version: 1
released_at: "2026-12-17T16:22:10Z"
source: "https://conjectures.claude.com/genome-gazing/314"
---

# 314. Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins

## Teaser

In lake sediment and peat, some DNA assigned to these bacteria breaks preferentially every 12 or 22 bp, matching the capsid proteins’ known or inferred spacings.

## Significance if true

Some bacteria export pieces of their chromosomes in the heads of phage-derived particles called gene transfer agents. Rod-shaped viruses of archaea lack heads and instead coat their DNA with capsid proteins to form filaments. If the conjecture is correct, certain uncultured bacteria would likewise coat stretches of their own chromosomes with homologs of these proteins. If exported, the resulting filaments could act as headless gene transfer agents. Bacteria would thus have co-opted a second viral strategy for packaging DNA.

## Summary

In rod viruses of the realm *Adnaviria*, which appears confined to archaea [1], a short capsid protein coats A-form DNA with one dimer every 12 bp [2]. Because DNA decays where it is unshielded, such a coat would leave fragments with regularly spaced ends, as nucleosomes do [3] (Fig. 1a). Metagenomic reads now reveal this pattern on DNA assigned to two bacterial lineages whose genomes encode proteins resembling rod-virus capsid proteins in sequence or predicted fold (Fig. 1b, c). In one lake sediment sample, fragment ends recurred every 12 bp on 47 of 415 contigs of the phylum WOR-3 (nearly all from one order), compared with 1 of 162 from other cellular organisms. In peat, ends recurred every 22 bp across 41 kb of one planctomycete locus, which encodes a longer capsid protein whose inferred spacing in viruses is also 22 bp. Both patterns extended through bacterial housekeeping genes. Some uncultured bacteria may therefore coat stretches of their chromosomes with homologs of rod-virus capsid proteins.

![An archaeal rod virus coats its DNA with one capsid dimer every 12 bp, and beside it a WOR-3 and a planctomycete bacterium each carry a capsid-like gene and a proposed coat on a chromosome segment, whose gaps line up with fragment ends every 12 or 22 bp, above bars that compare these patterns with other organisms and with chance.](figures/figure.svg)

**Fig. 1.** Some uncultured bacteria may coat chromosome segments with homologs of archaeal rod-virus capsid proteins. Solid outlines mark observations, and dashed outlines mark proposals or expectations. (a) Viral capsid dimers coat DNA every 12 bp. Both bacteria carry a capsid-like gene (orange). Because unshielded DNA decays, breaks at gaps in bacterial coats would leave fragment ends every 12 bp (short homolog) or 22 bp (long homolog, spacing inferred). (b) In one lake sediment sample, ends recurred every 12 bp on 47 of 415 contigs (assembled sequences) assigned to the phylum WOR-3, compared with 1 of 162 control contigs from other cellular organisms. This pattern also appeared in two peat bogs but was undetected in 35 other WOR-3 datasets. (c) At one planctomycete capsid-gene locus from peat, 207 of 2,065 left fragment ends (10%) shared one position in successive 22-bp intervals, compared with 4.5% expected by chance if ends were spread evenly. The 22-bp pattern was undetected at six other capsid-gene loci.

## Outcome

_None._

## Evidence

### E1. Genome comparisons identify bacterial homologs of two rod-virus capsid proteins, a short one linked to 12-bp spacing and a long one linked to 22-bp spacing along DNA.

Archaeal rod viruses can accumulate indels of 12 bp [4], the span of one capsid dimer. Length changes between related viral genomes were therefore used to infer the spacing, or period, of two capsid proteins along DNA. One is the known short protein, and the other is a long protein whose predicted C-terminal fold best matches capsid proteins of archaeal filamentous viruses. Among rod viruses of Archaeoglobaceae, those with the short protein favored changes in multiples of 12 bp (88 of 182 changes), whereas those with the long protein favored multiples of 22 bp (148 of 313 changes). This difference within one host family suggests that the capsid protein sets the period. In two bacterial orders, homologs of these proteins occur together with arrays of tandem DNA repeats, where coating is proposed to start. The short protein occurred in 65 of 66 genomes of the WOR-3 order Tepidihabitantales but in none of 206 other WOR-3 genomes. This order also had 5.7 arrays of 12-bp repeats per Mb overall, compared with about 1 in relatives (Fig. 2a). In the planctomycete order JACQXL01, 11 of 16 species each encoded 7–38 copies of the long protein. The ten of these species with available DNA sequence had 18.6 arrays of 22-bp repeats per Mb, compared with about 0.05 in relatives (Fig. 2b). In both orders, the repeat length thus matches the period of the encoded protein.

![Rod-virus capsid units spaced at 12 bp and at an inferred 22 bp line up with DNA repeats of Tepidihabitantales (short homolog in 65 of 66 genomes, against 0 of 206 other WOR-3) and JACQXL01 (7–38 copies of the long homolog in 11 of 16 species), above bars showing 5.7 and 18.6 repeat arrays per Mb against about 1 and about 0.05 in relatives.](figures/ev-genomes-chart.svg)

**Fig. 2.** Two bacterial orders encode homologs of archaeal rod-virus capsid proteins and carry tandem repeats matching each protein’s spacing along viral DNA. (a) The WOR-3 order Tepidihabitantales encodes the short protein, whose known spacing is 12 bp. This order has 5.7 arrays of 12-bp repeats per Mb overall (median across genomes, 1.2), compared with about 1 in relatives. (b) The planctomycete order JACQXL01 encodes the long protein, whose 22-bp spacing is inferred (dashed outlines). Ten homolog-encoding species with available DNA sequence have 18.6 arrays of 22-bp repeats per Mb, compared with about 0.05 in relatives. Each order’s relatives serve as its control.

**Limitations.** Proteins other than the capsid homologs could set the inferred 22-bp spacing or recognize the WOR-3 repeats. Length changes between related bacterial genomes, unlike those between viruses, did not favor multiples of the corresponding spacing.

- **Data:** GTDB genomes and proteomes; IMG/VR virus genomes; Protein Data Bank
- **Inputs:** The 199,247 proteomes of GTDB r232 included those of 66 Tepidihabitantales genomes, 206 other WOR-3 genomes, and 16 JACQXL01 species (among them GCA_020062035.1, which encodes the short protein). Virus genomes came from IMG/VR, and the structure search covered 126,690 Protein Data Bank entries.
- **Method:** The long protein was modeled with OpenDDE, and a custom program ranked its structural matches by the smaller of two TM-scores. Viruses were assigned to hosts by CRISPR spacers, and a length change between related viruses was defined as a net shift of at least 10 bp between unique 16-mer anchors. Length changes were also counted among ten genomes of the WOR-3 genus UBA2258 and among five JACQXL01 genomes. Bacterial homologs were identified by sequence-profile searches. An array was defined as at least four copies of one 5-mer at a constant spacing, and array densities excluded DNA within 2 kb of capsid genes.
- **Outputs:** The share of length changes at multiples of each period was recorded for each virus set. The presence and copy number of homologs and the density of arrays were recorded for each bacterial species and order.

### E2. Metagenomic reads from a lake sediment and two peat bogs show fragment ends every 12 bp on DNA assigned to WOR-3, the phylum whose order Tepidihabitantales encodes the short capsid protein.

In one Yellowstone Lake sediment sample, fragment ends recurred every 12 bp on 47 of 415 contigs assigned to WOR-3, nearly all from the order Tepidihabitantales. Only 1 of 162 contigs from other cellular organisms had this period (Fig. 3b), and independent analyses of the same reads reproduced the contrast. Because unshielded DNA decays, a continuous capsid coat starting from a fixed site would leave ends in phase, that is, at the same position in successive 12-bp intervals (Fig. 3a). The ends indeed stayed in phase across 3–13 kb of housekeeping genes. Breakage tied to codons can also make ends periodic [5], but here the phase did not shift across reading frames, strands, or intergenic gaps. The 12-bp period reappeared in Minnesota peat, on 23 of 283 WOR-3 contigs, whereas control periods of 11 and 13 bp each appeared on at most three contigs (Fig. 3b). In separate assemblies of one peat population, all but 1 of 35 contigs kept a single phase for up to 43 kb. This phase was in register with the 12-bp repeat arrays in 11 of 15 independent comparisons (*P* = 10⁻⁴), as expected for any protein spreading from the arrays, although three families of arrays did not follow this pattern. In a bog in the French Pyrenees, 92 of 115 contigs (1.2 of 1.4 Mb) of one WOR-3 genome bin, which its authors assigned only to the phylum, had the 12-bp period, compared with none of 146 contigs sampled from 34 other bins (Fig. 3b), and the favored positions recurred in three further samples. C-to-T mismatches within these reads, a mark of aged DNA, also peaked every 12 bp, next to the favored break positions. In both lake and peat, stretches of DNA assigned to WOR-3 (in the lake, nearly all to Tepidihabitantales) therefore break as if continuously coated.

![A drawing shows a proposed capsid coat leaving fragment ends every 12 bp, beside bars that show this period on 47 of 415 WOR-3 contigs against 1 of 162 from other cellular organisms in Yellowstone Lake sediment, 23 of 283 against at most 3 for each of the 11- and 13-bp control periods in Minnesota peat, and 92 of 115 in one WOR-3 genome bin against 0 of 146 from other bins in a French bog.](figures/ev-twelve-chart.svg)

**Fig. 3.** Some DNA assigned to the bacterial phylum WOR-3 breaks as if coated. (a) Because unshielded DNA decays, a proposed capsid protein coat would leave fragment ends every 12 bp. (b) This period appeared on 11.3% of WOR-3 contigs (assembled sequences) in Yellowstone sediment, compared with 0.6% of contigs from other cellular organisms. In Minnesota peat, 8.1% of WOR-3 contigs had this period, compared with at most 1.1% for 11- or 13-bp control periods. In French peat, 80% of contigs in one WOR-3 bin (draft genome) had it, against none sampled from 34 other bins. The period was undetected in 35 other WOR-3 datasets.

**Limitations.** Bacterial histones [6] or other noncapsid proteins could set the period. The periodic DNA appears aged rather than from living cells, showing more terminal C-to-T mismatches than other WOR-3 DNA (5.8% versus 1.0% in Minnesota peat).

- **Data:** SRA sequencing reads; Logan assembled contigs
- **Inputs:** Yellowstone Lake vent sediment (SRR11714386) and Marcell peat, Minnesota (SRR13021855), supplied public reads and Logan contigs. A bog in the French Pyrenees (PRJNA797241) supplied reads from five samples (SRR18214653, SRR18214612, SRR18214623, SRR18214689, and SRR18214711) and the study’s genome bins, including the WOR-3 bin Bog-BWT-035. Longer sequences comprised 2.97 Mb of lake scaffolds (IMG 3300035099) and 0.67 Mb of contigs from one peat population (IMG 3300038425 and 3300018015). The probable virus without a detectable rod-virus capsid gene (assigned to Chloroflexota) came from two lake cores (SRR9617644, SRR9617863). The other WOR-3 datasets included sister lake cores, Lake CH12, and SRR9651194, and the separate survey covered 42 sequencing runs.
- **Method:** Unbinned contigs were assigned to WOR-3 (Hydrothermota in GTDB r232) by amino acid 8-mers found in 50 genomes of this phylum but in none of 329 other genomes. An independent assignment placed 162 of the 171 lake contigs of at least 4.2 kb, including all 28 periodic ones, in Tepidihabitantales. A custom program mapped the reads by exact 20-nucleotide matches. Lake contigs matching a capsid protein were excluded from the WOR-3 and control sets. With arrays masked, distinct fragment ends were tested for each period by composition-corrected chi-square (*P* < 0.01 per contig). This test was specified in advance for a held-out subset (254 of the 415 contigs), and the independent analyses used separate code. The order of the French bin was not determined. The French run was found by screening WOR-3 contigs of 157 runs (at most 170 kb per run, chosen by peptide words shared by the lake and Minnesota WOR-3 contigs and absent from 32 other metagenomes), the test on its bin was then specified in advance, and an independent analysis with separate code gave the counts reported (*P* < 0.001 per contig). C-to-T mismatches were counted at the first base of reads and, at least 8 bases from read ends, by position in the 12-bp interval. The phase relative to the repeats was compared between contigs that share a family of arrays, taking 1 in 4 as the chance of agreement.
- **Outputs:** Periodic contigs were counted for each set and period. The lengths of periodic regions and the offsets between arrays and fragment ends were recorded.

### E3. Peat metagenomes likewise show fragment ends every 22 bp at one planctomycete locus that encodes the long capsid protein.

In a Minnesota peat bog, fragment ends at a locus assigned to a JACQXL01-related planctomycete favored the same position in successive 22-bp intervals (Fig. 4a). This phase held across a gene for the long capsid protein and about 13 kb of downstream housekeeping genes. The favored position contained 10% of the left ends of fragments, against 4.5% expected by chance, and right ends were similarly concentrated (*P* = 10⁻⁴¹ for the locus). In 11 of 12 further sequencing runs from the bog, ends at the same positions reached at least 1.5 times their chance frequency. Across 33 runs, including these 12, every run showed the same phase over 41 kb surrounding the capsid gene. Because 22 bp is about two turns of A-form DNA, the period could reflect the helix itself, but it would then occur regardless of lineage. Instead, in an untargeted scan of 24 sequencing libraries, cellular DNA showed a strong 22-bp period only in JACQXL01-related planctomycetes (three libraries; Fig. 4b). A strong 12-bp period was likewise confined to WOR-3 (three libraries, in one of which the ends recurred every 6 bp). In the cellular DNA scanned, each period is thus associated with a lineage that encodes the corresponding capsid protein.

![A 41-kb planctomycete locus with the long capsid protein gene is enlarged to show fragment ends every 22 bp, beside bars showing 10% of left ends at the favored position against 4.5% by chance, and a strong 22-bp period in the cellular DNA of JACQXL01-related planctomycetes in three of 24 libraries but in no other lineage.](figures/ev-twentytwo-chart.svg)

**Fig. 4.** DNA fragment ends recur every 22 bp at one peat locus assigned to a planctomycete. (a) Ends favor one position (phase) in successive 22-bp intervals. Gene positions are approximate and fragments illustrative. (b) In one sequencing run, this position held 207 of 2,065 left ends (10%), compared with 4.5% expected by chance from evenly spread ends. In an untargeted scan of 24 libraries, cellular DNA from JACQXL01-related planctomycetes showed a strong 22-bp period in three libraries, whereas DNA from other cellular lineages (control) showed it in none. Six further capsid-gene loci lacked the period (not shown).

**Limitations.** A provirus could explain the pattern, because the capsid gene lies in a 12-kb insertion. The 22-bp period was absent from six other capsid-gene loci, leaving this one locus as the only chromosomal evidence.

- **Data:** SRA sequencing reads; Logan assembled contigs
- **Inputs:** Marcell peat, Minnesota, supplied public reads and Logan contigs from 34 total-DNA sequencing runs, including SRR12951266. The DNA from Yellowstone Lake sediment included 49 JACQXL01-related scaffolds (SRR11714386) and one further locus (SRR9617644). The untargeted scan covered about 344,000 windows in 24 SRA libraries.
- **Method:** The host was assigned by the best housekeeping-gene matches in GTDB r232 (64–94% identity). With arrays masked, distinct fragment ends were counted modulo 22 and corrected for composition, and periods of 21 and 23 bp served as controls. This periodicity test was exploratory and informed by an observed peak. The test in 12 further runs was specified in advance and required 1.5 times the chance frequency (*P* < 0.001) in three or more runs with at least 300 left ends. The untargeted scan used 10-kb windows with at least 150 ends (*P* < 10⁻⁷).
- **Outputs:** Each run yielded a read-depth profile and the share of ends at the favored position, and the runs that reproduced the phase were counted.

### E4. DNase-treated viromes from a fourth site, a wetland soil, are enriched for about ten regions of a WOR-3 chromosome.

Chromosomal DNA exported in a capsid coat would resist DNase and appear in the virus-sized fraction, or virome. Viromes from Bodega Bay, California, were therefore compared with a WOR-3 genome (genus UBA2258) assembled from the site’s total DNA. About ten regions of this genome were enriched in two DNase-treated viromes, and the scaffolds carrying these regions were selected for testing. In six other DNase-treated viromes, these scaffolds together had 2.7–8.5 times the read depth of random scaffolds (Fig. 5). This ratio was only 1.6 in a virome without DNase and 1.0 in total DNA. As a further control, DNA from two other microbes was evenly represented between viromes without DNase, although DNA from mixed Desulfobacterales genomes varied seven- to eightfold. The enriched WOR-3 regions encode ordinary cellular proteins but no phage terminase, portal, or head proteins. In the most enriched region, read depth rose about 25-fold to a peak that appeared in all nine viromes and centered on a cluster of three genes for the short capsid protein and one for a sigma factor. Across genomes of the lineage, 38 such clusters lack a replication gene, which makes it less likely that the peak is a provirus. The enrichment in this soil is thus consistent with the release of particular chromosome regions.

![Bars show that scaffolds carrying about ten WOR-3 chromosome regions have 2.7 to 8.5 times the read depth of random scaffolds in six DNase-treated viromes, against 1.6 in a virome without DNase and 1.0 in total soil DNA.](figures/ev-viromes-chart.svg)

**Fig. 5.** DNase-treated viromes (virus-sized fractions) from one wetland are enriched for about ten regions of a WOR-3 bacterial chromosome. A proposed capsid coat would protect these regions from DNase. Bars show the read depth of 24 scaffolds carrying the regions, selected in two DNase-treated viromes, relative to ten random scaffolds from the same genome. This ratio ranged from 2.7 to 8.5 in six other DNase-treated viromes, whereas the two controls, total soil DNA and a virome without DNase, gave 1.0 and 1.6, respectively. A wider test in 52 viromes was inconclusive.

**Limitations.** The enriched DNA could come from vesicles or phages rather than capsid-coated filaments, which remain unobserved. A wider enrichment test in 52 viromes was inconclusive, with mostly weak or contrary results from its primary method.

- **Data:** SRA sequencing reads; Bodega Bay soil viromes (D4)
- **Inputs:** Bodega Bay soil supplied eight DNase-treated viromes (SRR26786786, SRR26786789, SRR26786790, and SRR26786829 to SRR26786833, all from SRP471284), one virome without DNase for the enrichment ratio (SRR22808070) and total DNA (SRR22808024). The 24 selected scaffolds (153 kb) and the ten random scaffolds came from one UBA2258 genome with about 12-fold read depth.
- **Method:** In each library, read depth was measured as raw fragments per kb. Scaffolds were selected in SRR26786789 and SRR26786832, and their comparison with random scaffolds in the other six DNase-treated viromes was specified in advance. Genes were annotated with Pfam profiles. In the wider test, the primary method (specified in advance) counted 20-base matches, and the exploratory method counted 60-base matches. The primary method was also run with a correction for strain, and the control required five of six known ratios to be reproduced within 1.5-fold.
- **Outputs:** Each library yielded one enrichment ratio, pooled over the selected scaffolds. The depth profile and gene content of each enriched region were also recorded.

## Validation

_None._

## Follow-ups

*If some bacteria coat chromosome segments with homologs of archaeal rod-virus capsid proteins…*

### Q1. Does the coat protect whole chromosomes in dormant WOR-3 bacteria and come off when growth resumes?

Most bacteria cannot form spores, yet many must preserve their genomes through long starvation. *Bacillus* spores protect DNA by saturating it with small proteins [7], and the A-form DNA inside the *Sulfolobus* rod virus SIRV2 suggests that its coat works similarly [2]. In one bog, fragment ends recur every 12 bp, the viral coat’s spacing, across most of a WOR-3 draft genome, although such periodic DNA looks aged rather than from living cells. An answer could reveal a spore-like resting state built from viral parts.

### Q2. Do the tandem repeat arrays accumulate selfishly by promoting their own coating and transfer between cells?

Gene exchange that favors certain sequences could reshape a genome without benefiting the cell. *Haemophilus influenzae* preferentially takes up DNA bearing a short motif [8], and modeling suggests this bias can help the motif accumulate without any other function [9]. If coating starts at the arrays, array-bearing DNA should survive longer outside cells and so more often replace array-free alleles in recipients. This advantage might explain why the arrays are hundreds of times denser in some planctomycetes encoding capsid homologs than in their relatives.

## Data sources

### D1. Yellowstone Lake sediment reads

Public metagenome runs of Yellowstone Lake vent sediment cores, source of 12- and 22-bp periodicity

- [SRR11714386](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11714386)
- [SRR9617644](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617644)
- [SRR9617863](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617863)

### D2. Marcell peat reads

Public total-DNA metagenome runs of Minnesota peat, 12-bp WOR-3 and 22-bp planctomycete loci

- [SRR13021855](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021855)
- [SRR12951266](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951266)

### D3. French Pyrenean bog reads

Public metagenome runs of a peat bog in the French Pyrenees, read against the study’s WOR-3 bin Bog-BWT-035 for 12-bp periodicity

- [SRR18214653](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214653)
- [SRR18214612](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214612)
- [SRR18214623](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214623)
- [SRR18214689](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214689)
- [SRR18214711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18214711)
- [PRJNA797241](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797241)

### D4. Bodega Bay soil viromes

Total DNA and virome runs (eight DNase-treated, one without DNase) of California wetland soil with WOR-3 genus UBA2258

- [SRR22808024](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22808024)
- [SRR22808070](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22808070)
- [SRP471284](https://www.ncbi.nlm.nih.gov/sra/?term=SRP471284)
- [SRR26786786](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786786)
- [SRR26786789](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786789)
- [SRR26786790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786790)
- [SRR26786829](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786829)
- [SRR26786830](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786830)
- [SRR26786831](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786831)
- [SRR26786832](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786832)
- [SRR26786833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786833)

### D5. Untargeted scan libraries

24 public libraries from sediments, vents, springs, peat, soils (one a virome), and landfill leachate scanned for periodic fragment ends

- [ERR12814436](https://www.ebi.ac.uk/ena/browser/view/ERR12814436)
- [ERR12814458](https://www.ebi.ac.uk/ena/browser/view/ERR12814458)
- [ERR13329198](https://www.ebi.ac.uk/ena/browser/view/ERR13329198)
- [ERR13950667](https://www.ebi.ac.uk/ena/browser/view/ERR13950667)
- [ERR13950668](https://www.ebi.ac.uk/ena/browser/view/ERR13950668)
- [ERR13950669](https://www.ebi.ac.uk/ena/browser/view/ERR13950669)
- [ERR3086151](https://www.ebi.ac.uk/ena/browser/view/ERR3086151)
- [ERR3086154](https://www.ebi.ac.uk/ena/browser/view/ERR3086154)
- [ERR3772643](https://www.ebi.ac.uk/ena/browser/view/ERR3772643)
- [SRR11714386](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11714386)
- [SRR12226569](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12226569)
- [SRR12594517](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12594517)
- [SRR12951266](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951266)
- [SRR12951270](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12951270)
- [SRR13021855](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13021855)
- [SRR21619494](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21619494)
- [SRR25639990](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25639990)
- [SRR27170998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27170998)
- [SRR35107110](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35107110)
- [SRR8449812](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8449812)
- [SRR8554643](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8554643)
- [SRR9617644](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617644)
- [SRR9617863](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9617863)
- [SRR9651194](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9651194)

### D6. Planctomycete genome

JACQXL01 genome with short rod-virus capsid genes and 12-bp arrays, no long capsid gene

- [GCA_020062035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020062035.1/)

### D7. Archaeal virus capsid structures

Filamentous archaeal virus capsid structures most similar to the long capsid protein’s predicted C-terminal fold

- [3J9X](https://www.rcsb.org/structure/3J9X)
- [6WQ0](https://www.rcsb.org/structure/6WQ0)

## References

1. Koonin et al. 2024, ISME J. “Megataxonomy and global ecology of the virosphere.” This review of virus megataxonomy and host ranges found realm *Adnaviria* widespread in archaea but apparently unconnected to any viruses of bacteria or eukaryotes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10848233/)
2. DiMaio et al. 2015, Science. “A virus that infects a hyperthermophile encapsidates A-form DNA.” Cryo-EM at about 4 Å of the *Sulfolobus islandicus* rod-shaped virus SIRV2 showed capsid protein helices wrapping DNA held entirely in the A-form. [Link](https://doi.org/10.1126/science.aaa4181)
3. Snyder et al. 2016, Cell. “Cell-free DNA Comprises an In Vivo Nucleosome Footprint that Informs Its Tissues-Of-Origin.” Deep sequencing of plasma cell-free DNA yielded genome-wide in vivo nucleosome occupancy maps, and short fragments carried transcription factor footprints. [Link](https://doi.org/10.1016/j.cell.2015.11.050)
4. Garrett et al. 2015, Life. “CRISPR-Cas Adaptive Immune Systems of the Sulfolobales: Unravelling Their Complexity and Diversity.” This review of Sulfolobales CRISPR-Cas systems noted that rudivirus SIRV1 accumulated multiple 12-bp indels within ORFs, a feature common to rudiviruses and lipothrixviruses, possibly aiding CRISPR evasion. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4390879/)
5. Hecht et al. 2026, bioRxiv. “Widespread 3-Base Periodicity in Complex DNA Mixtures and an Alignment-Free Algorithm to Uncover its Source.” Metagenomic and ancient-DNA libraries showed period-3 composition tied to fragment boundaries, which simulations showed could arise from nucleotide-dependent (purine-associated) breakage coupling boundaries to codon phase. [Link](https://doi.org/10.64898/2026.09.26.754620)
6. Hocher et al. 2023, Nature Microbiology. “Histones with an unconventional DNA-binding mode in vitro are major chromatin constituents in the bacterium *Bdellovibrio bacteriovorus*.” Crystal structures showed the *Bdellovibrio bacteriovorus* histone Bd0055 binding DNA end-on, forming a filament encasing straight DNA at one dimer per 2.5 bp in vitro. [Link](https://doi.org/10.1038/s41564-023-01492-x)
7. Setlow 1995, Annual Review of Microbiology. “Mechanisms for the prevention of damage to DNA in spores of Bacillus species.” A review identified saturation with small, acid-soluble proteins as the major factor preventing damage to DNA in dormant *Bacillus* spores. [Link](https://doi.org/10.1146/annurev.mi.49.100195.000333)
8. Mora et al. 2020, iScience. “Genome-wide analysis of DNA uptake across the outer membrane of naturally competent Haemophilus influenzae.” In competent *Haemophilus influenzae*, uptake of short DNA fragments peaked sharply at the genome’s uptake sequences and was 1,000-fold lower in the valleys between them. [Link](https://doi.org/10.1016/j.isci.2020.102007)
9. Bakkali 2007, PLoS ONE. “Genome Dynamics of Short Oligonucleotides: The Example of Bacterial DNA Uptake Enhancing Sequences.” Genome analysis and simulations for *Haemophilus influenzae* and *Neisseria gonorrhoeae* suggested that mutation and uptake bias could make uptake sequences accumulate where counterselection was weak, without another function. [Link](https://doi.org/10.1371/journal.pone.0000741)

## Related conjectures

- [120. Some uncultured DNA viruses may organize long stretches of their genomes in 7-bp steps](../../06-mobile-dna/120-seven-base-pair-steps-in-viral-dna/conjecture.md)
- [245. Bacteria of many phyla may use an inherited phage terminase to transfer chromosomal fragments between cells](../../06-mobile-dna/245-inherited-phage-terminases/conjecture.md)
- [158. The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages](../../06-mobile-dna/158-phage-head-genes-in-mitochondria/conjecture.md)
- [277. Small DNA viruses in soil and peat may divide their genomes into hundreds of circular segments](../../06-mobile-dna/277-sets-of-single-gene-dna-circles/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/314

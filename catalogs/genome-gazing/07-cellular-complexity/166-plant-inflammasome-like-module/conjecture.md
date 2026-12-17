---
id: 166
title: "Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Plants", "Gene evolution", "Immunity and defense", "Land plants", "Gene gain and loss", "Immunity", "Signaling", "Membrane proteins", "Plant immunity", "Comparative genomics", "gasdermin", "caspase", "NLR receptor", "Mosses, hornworts, and perhaps quillworts", "Plants and algae", "Proteins", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [217, 317, 65, 208]
version: 3
released_at: "2026-12-17T16:20:38Z"
source: "https://conjectures.claude.com/genome-gazing/166"
---

# 166. Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin

## Teaser

Neighboring caspase and gasdermin genes may give most mosses an inflammasome-like module for a cell death pathway thought to be absent from plants.

## Significance if true

Animals kill infected cells through the inflammasome pathway, in which an immune receptor activates a caspase. This protease cleaves the protein gasdermin, which then opens pores in the cell membrane. Plants are thought to lack this pathway. If the conjecture is correct, most mosses and some hornworts would have a version of it, with the receptor and the caspase joined in one protein. Pyroptosis, the cell death driven by gasdermin pores, would thus extend to some plants.

## Summary

Caspases cut proteins after aspartate, and some mammalian caspases activate gasdermin D by cleaving the linker between its domains [1]. Proteases also cleave gasdermins in bacteria [2] and in fungi, where most gasdermin genes cluster with protease genes [3]. Plants have immune receptors of the NLR family [4], related to those of animals and bacteria [5]. However, plants were thought to lack caspases and had no known gasdermins [6], although a survey annotated a few integrated domains of moss NLRs as caspases [4]. Genomes of 193 moss species now show that most of these species encode an animal-type caspase fused to an NLR. A gasdermin gene neighbors 82% of moss caspase loci but only 0.1% of other moss NLR loci (Fig. 1a, b). This gasdermin has a conserved aspartate in its linker, and both the gene pair and the aspartate recur in two of five hornwort families. Most mosses and some hornworts may therefore have an inflammasome-like module in which the fused caspase cleaves gasdermin after this aspartate, opening membrane pores that kill infected cells (Fig. 1a, c).

![In mammals an immune receptor activates a separate caspase that cleaves gasdermin to open pores and kill the cell, and in mosses and hornworts one fused receptor and caspase may do the same, with bars showing that a gasdermin gene usually neighbors this caspase and that the gasdermin's linker aspartate is conserved.](figures/figure.svg)

**Fig. 1.** A caspase fused to an NLR immune receptor (caspase–NLR) may cleave gasdermin in most mosses and some hornworts. (a) In mammals, an NLR activates a caspase, which cleaves gasdermin after aspartate (Asp), opening lethal membrane pores. Neighboring plant genes may encode a similar pathway (dashed steps are proposed). In 147 of 193 moss species and 2 of 5 hornwort families, the fused caspase retains its catalytic and substrate-pocket residues. (b) A gasdermin gene lies within 30 kb of 138 of 168 moss caspase loci and all 5 hornwort caspase–NLR genes. Among control NLR loci, which lack a caspase, 19 of 17,037 in mosses and 0 of 45 in hornworts have a gasdermin neighbor. (c) In moss gasdermin, all 8 codon changes (9 of 10 in a separate count) keep the interdomain linker aspartate, the candidate cleavage site. By contrast, about 70 of 302 changes keep the control aspartates, pooled from elsewhere in the C-terminal tail (positions illustrative).

## Outcome

_None._

## Evidence

### E1. Genome assemblies show that most mosses encode a caspase fused to an NLR immune receptor, usually beside a gasdermin gene.

Among the genomes of 193 moss species, 147 encoded an intact caspase, with the catalytic histidine and cysteine and both substrate-pocket arginines of animal caspases. In all 147 species, the caspase preceded NB-ARC, the nucleotide-binding domain of plant NLRs, forming a caspase–NLR fusion (Fig. 2a). Moss genomes also encoded gasdermins, which resembled those of bacteria but had no comparable match among those of animals. When gene positions were compared, 138 of 168 caspase loci (82%), intact or not, had a gasdermin gene within 30 kb. By contrast, only 19 of 17,037 other NLR loci (0.1%) had such a neighbor (Fig. 2b). Across species, the caspase and the gasdermin subfamily found beside it also tended to be present or absent together. In a count restricted to near-complete genes, 136 species had both and 44 had neither, whereas only 13 had one without the other (at least two of the 44 have both: *Grimmia pulvinata* in a more complete assembly and *Pleurozium schreberi* in DNA reads). By analogy with the clustered gasdermin and protease genes of fungi [3], this close association makes the neighboring gasdermin a candidate substrate of the moss caspase.

![Two bar charts under gene maps show that 147 of 193 moss species have an intact caspase fused to an NLR immune receptor and that a gasdermin gene lies within 30 kb of 82% of 168 caspase loci but only 0.1% of 17,037 other NLR loci.](figures/ev-linkage-chart.svg)

**Fig. 2.** Most mosses encode a caspase fused to an NLR immune receptor, usually beside a gasdermin gene. (a) Of 193 moss species, 147 encode an intact fusion, which has the catalytic residues and substrate-pocket arginines of animal caspases. No intact fusion was found in the remaining 46. (b) A gasdermin gene lies within 30 kb of 138 of 168 caspase loci (82%), intact or not, compared with 19 of 17,037 other NLR loci (0.1%), which lack a caspase within 50 kb and serve as the control.

**Limitations.** The two genes could be neighbors through inherited gene order alone, because the moss loci descend from one ancestral locus. An unrelated ARF-GAP gene neighbored the caspase about as often as the gasdermin did.

- **Data:** GenBank genome assemblies; Moss genome assemblies (D1); Seed-plant genomes
- **Inputs:** GenBank assemblies of 193 moss species from 31 orders, among them *Ceratodon purpureus* GCA_014871845.1 and *Entodon concinnus* GCA_050083955.1, as part of a set of 360 assemblies. Loci were counted in the best assembly of each species outside Ditrichaceae, the family in which the gene pair was identified. Other inputs were genomes of 183 seed-plant genera, 227 gasdermin-containing bacterial proteomes, and eight sets of RNA samples from six moss species.
- **Method:** A custom program translated each assembly in six frames for searches with HMMER 3.4 (E ≤ 0.01), using profiles from MAFFT alignments of MMseqs2 clusters. Hits within 50 kb of each other formed one locus, which was counted if it had 30 kb of sequence on each side. Species were scored for Asp-type gasdermins (named for their linker aspartate), which had to reach 40 bits and exceed their score on an arginine-type profile by 10 bits. Near-complete genes had to cover 85% of a profile. The bacterial proteomes were searched with a gasdermin profile built only from plant sequences. The linkage, gene-order and co-occurrence tests were specified in advance, the last without a coverage cutoff.
- **Outputs:** Presence of a nearby gasdermin gene at each locus, and presence of each gene in each species.

### E2. Sequence comparisons show that the neighboring moss gasdermin has a conserved aspartate in its linker, at a site that often resembles those cleaved by mammalian caspases.

Moss gasdermins were examined for a conserved aspartate, because the moss caspase retains both arginines with which animal caspases bind this residue in their substrates. In all 147 species scored, at least one gasdermin had an aspartate at the same linker position, usually followed by a small residue (glycine, alanine, or serine). Across 136 of these species, all eight substitutions in the aspartate codon were synonymous, as were nine of ten in a separate count. By contrast, other aspartates in the surrounding C-terminal tail were often replaced, with about 70 synonymous and 232 nonsynonymous substitutions (Fig. 3a). The linker site was then scored for its resemblance to the sites cleaved by mammalian caspases. High scores occurred in 21 of 39 sequence clusters of Asp-type gasdermins, the plant and algal subfamily that includes these moss proteins. High scores were rarer in a control subfamily of plant gasdermins (7 of 118 clusters) and in bacterial gasdermins (9 of 138 clusters; Fig. 3b). Moreover, arginine and lysine, the residues after which plant metacaspases cleave [6], were not well conserved at any nearby position. Both conservation and sequence context thus mark the linker aspartate as a candidate cleavage site.

![Two bar charts, under a map of moss gasdermin and its linker aligned with a mammalian caspase site, show that codon substitutions nearly always keep the linker aspartate but mostly replace other tail aspartates, and that the linker resembles mammalian caspase sites in 54% of sequence clusters of moss gasdermins and their plant and algal relatives, against 6% of plant controls and 7% of bacterial controls.](figures/ev-aspartate-chart.svg)

**Fig. 3.** Moss gasdermin has a conserved linker aspartate (Asp) whose context often resembles mammalian caspase cleavage sites. (a) Codon substitutions kept this Asp in 100% of cases (90% in a separate count), compared with about 23% for control aspartates pooled across the C-terminal tail (positions illustrative). (b) Linkers scored highly for resemblance to caspase sites in 54% of sequence clusters from moss gasdermins and their plant and algal relatives. High scores were rarer in two controls: other plant gasdermins from a separate subfamily (6%) and bacterial gasdermins (7%). Plant control linkers lacking Asp count as negative, which weakens the comparison.

**Limitations.** A conserved aspartate alone does not establish gasdermin cleavage. Structure models placed this aspartate in the caspase active site in only 4 of 11 caspase–gasdermin pairs, although such modeling often failed with proven mammalian pairs too.

- **Data:** Moss gasdermin sequences; Swiss-Prot caspase sites; Bacterial proteomes
- **Inputs:** Asp-type gasdermins from 147 moss species other than *Ceratodon* and *Lepyrodon*. Other inputs were linker clusters from Asp-type, control, and bacterial gasdermins; mammalian caspase sites from Swiss-Prot; and 12 protein pairs for structure modeling (11 scored).
- **Method:** Conservation and substitutions were counted for each alignment column. Linker sites were scored with a weight matrix of mammalian caspase sites (positions P4 to P2′). The caspase and gasdermin of each pair were co-folded in two scored setups, and the aspartate counted as docked if its carboxylate came within 4 Å of a pocket arginine while its carbonyl carbon was within 5 Å of the catalytic sulfur. Two human pairs served as positive controls, and proven mammalian pairs were also modeled in a separate check. The conservation and docking tests were specified in advance, whereas the reported site ranking and one co-folding setup were not.
- **Outputs:** Conservation and substitution counts for each aspartate, a cleavage-site score for each sequence cluster, the substrate-pocket residues of each caspase, and the docking outcome for each protein pair.

### E3. Assembled DNA reads extend the gene pair and the linker aspartate beyond mosses, to two of five hornwort families.

Hornworts were searched for the caspase–NLR and gasdermin genes, because linkage in a second plant lineage would be harder to explain by inherited gene order alone. The pair was present in the genome assemblies of two of four species, on contigs that resembled sequences of the hornwort *Nothoceros* more than those of mosses, which argues against moss contamination. In a wider survey of assembled reads from 11 species, five members of the families Notothyladaceae and Phymatocerotaceae had an intact caspase–NLR gene, always within 6 kb of a gasdermin gene (Fig. 4a). By contrast, none of the 45 other NLR genes or 21 other complete caspase genes had a gasdermin neighbor (6 of 160 caspase genes when incomplete ones were included; Fig. 4b). Moreover, the pair occupied three different genomic locations among these species, yet its two genes remained neighbors at each, a pattern shared by only 0.5% of 2,248 ordinary pairs of neighboring genes. Each linked gasdermin also had the aspartate motif, in which glycine, serine, alanine, or threonine follows the linker aspartate. The proposed cleavage could therefore occur in these hornworts as well as in mosses.

![Gene maps for mosses and two of five hornwort families show a caspase–NLR beside a gasdermin with the linker aspartate, and columns show a gasdermin neighbor for all 5 intact hornwort caspase–NLR genes but for none of 45 other NLR genes or 21 other complete caspase genes.](figures/ev-reads-chart.svg)

**Fig. 4.** Two of five hornwort families share the moss gene pair, which encodes gasdermin and a caspase fused to an NLR immune receptor (caspase–NLR). (a) Gene maps show the pair, found in 5 of 11 hornwort species, and mark the aspartate in the gasdermin interdomain linker. The gasdermin lies ahead of the caspase in four of these five species. (b) Bars give the percentage of hornwort genes with a gasdermin neighbor. All five intact caspase–NLR genes have such a neighbor, whereas the controls, 45 other NLR genes and 21 other complete caspase genes, have none. When incomplete caspase genes are included, 6 of 160 have a gasdermin neighbor.

**Limitations.** Linkage is weak evidence for cleavage, because most ordinary gene pairs also stayed linked across hornwort genera. Four of six hornworts without an intact caspase–NLR retain the linker aspartate, so other proteases might cleave gasdermin.

- **Data:** SRA sequencing runs; Hornwort genome assemblies (D3); Algal sequencing runs
- **Inputs:** Contigs assembled from SRA DNA runs, together with nanopore reads and RNA, for 11 hornwort species in five families. Runs SRR25426782, SRR25420528, SRR25421998, SRR25425404, and SRR25405056 contained the gene pair, and *Entodon concinnus* (SRR34000584) served as the moss control. Genome assemblies, including GCA_049999925.1 and GCA_049999785.1, covered four hornwort species.
- **Method:** HMMER was used to search reading frames of 40 codons or more. For the 11 species, gasdermins had to reach 35 bits, and caspases had to reach 50 bits and exceed their score on the Peptidase_C14 profile. A caspase counted as a caspase–NLR if it had both catalytic residues, both pocket arginines and an NB-ARC match (30 bits) within 10 kb downstream on the same strand. Each gene pair was checked against long reads (19–45 supporting reads). The aspartate motif was scored 11–15 residues after a conserved glycine. The linkage and motif tests in the 11 species were specified in advance, although gasdermin search scores had been seen for nine of them. The search of the four genome assemblies was exploratory, as was the tighter gene-order control.
- **Outputs:** Presence of the caspase–NLR and the gene pair in each species, the distance and supporting long reads for each pair, and linkage counts for the control genes.

### E4. Genome and RNA sequences suggest that the gene pair may also extend to one group of vascular plants, the quillworts.

The genomes of two quillworts, *Isoetes taiwanensis* and *I. baodongii*, each had a caspase–NLR gene linked to a gasdermin gene of the Asp-type subfamily, which neighbors the caspase in mosses. Contigs from one quillwort were most similar to sequences of *Selaginella*, a fellow lycophyte, which argues against moss contamination. RNA-seq data revealed the caspase–NLR fusion in four further species, in which a single reading frame joined an intact caspase to the nucleotide-binding (NB-ARC) domain of the NLR. A caspase and an Asp-type gasdermin were both transcribed in five of seven deeply sequenced species, four of them with the fusion. The quillwort proteins also resembled their moss counterparts in two ways. First, 7 of 9 linkers from Asp-type gasdermins had the aspartate motif that marks the candidate cleavage site, compared with 3 of 40 linkers from a control subfamily. Second, in at least 149 of 150 moss genomes, the best match to one quillwort’s NB-ARC domain was the caspase–NLR rather than another NLR, as expected if the caspase and NLR fused only once.

**Limitations.** Loose linkage does not show that the genes work together, and several quillwort gasdermins lack the candidate cleavage motif. The quillwort caspase, unlike its moss counterpart, did not clearly show purifying selection (dN/dS 0.90).

- **Data:** Quillwort genome assemblies (D4); Quillwort RNA-seq and DNA runs
- **Inputs:** Genome assemblies of *Isoetes taiwanensis* (GCA_021234155.1), *I. baodongii* (GCA_062104752.1, chromosome CM211034.1), and *I. engelmannii* (GCA_011763485.2), and quillwort RNA-seq data that reached at least 10 Gb in seven species. The fusion transcripts were from *I. drummondii*, *I. hypsophila*, *I. lacustris*, and *I. yunguiensis*.
- **Method:** The HMMER profiles from the moss search were applied to each assembly. The quillwort NB-ARC domain was matched against every NB-ARC reading frame in each of 150 moss genomes. The control subfamily comprised gasdermins of the type associated with CHAT proteases. The caspase dN/dS was estimated from 13 sequences, alongside a neutral control. The tests of NB-ARC match and selection were specified in advance, whereas the *I. taiwanensis* analysis was exploratory.
- **Outputs:** Gene positions in each assembly, transcription of each gene in each species, presence of the aspartate motif in each linker, and the caspase dN/dS.

## Validation

_None._

## Follow-ups

*If a caspase fused to an immune receptor cleaves gasdermin in mosses and some hornworts…*

### Q1. Do moss TIR immune receptors switch on the fused caspase with a nucleotide signal?

One caspase–gasdermin pair could counter diverse pathogens if a moss’s other immune receptors feed into it. Plant receptors with TIR enzyme domains make nucleotide signals that EDS1 proteins relay [7], yet TIR domains persist in species lacking EDS1 [8], hinting at other relays. In bacteria, a TIR-made nucleotide activates a caspase-like protease [9], so the moss caspase–receptor fusion might be one such relay, detecting host signals rather than pathogens. That link could show that some plants trigger defensive cell death much as bacteria do.

### Q2. Does the moss caspase also generate an alarm peptide that exits through gasdermin pores?

Gasdermin pores could let an infected plant cell warn its neighbors before it dies. In mouse macrophages, caspase-1 cleaves both the cytokine interleukin-1β and gasdermin D, which promotes the cytokine’s release [1]. In wounded *Arabidopsis*, a metacaspase frees an immune peptide [10], and the moss caspase might likewise cut a peptide from its precursor while opening pores for the peptide’s exit. Because moss gasdermins resemble bacterial rather than animal ones, finding a caspase-cleaved alarm that exits this way could mean that signaling through these pores evolved twice.

## Data sources

### D1. Moss genome assemblies

GenBank genome assemblies of 193 moss species in 31 orders

- [GCA_014871845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014871845.1/)
- [GCF_000002425.5](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002425.5/)
- [GCA_965113285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965113285.1/)
- [GCA_050083955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050083955.1/)
- [GCA_050002785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050002785.1/)
- [GCA_965231225.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965231225.2/)
- [GCA_016097705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097705.1/)
- [GCA_950295325.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_950295325.2/)

### D2. Hornwort sequencing runs

SRA DNA runs of 11 hornwort species in five families, assembled into contigs, with a moss control

- [SRR25387689](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25387689)
- [SRR10250248](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10250248)
- [SRR10191048](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10191048)
- [SRR25384202](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25384202)
- [SRR25426782](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25426782)
- [SRR25397413](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25397413)
- [SRR25430414](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25430414)
- [SRR25420528](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25420528)
- [SRR25421998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25421998)
- [SRR25425404](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25425404)
- [SRR25405056](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25405056)
- [SRR34000584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34000584)

### D3. Hornwort genome assemblies

Genome assemblies of *Phaeoceros laevis* and *Notothylas yunnanensis*

- [GCA_049999765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049999765.1/)
- [GCA_049999925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049999925.1/)
- [GCA_049999785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049999785.1/)

### D4. Quillwort genome assemblies

Genome assemblies of *Isoetes taiwanensis*, *Isoetes baodongii*, and *Isoetes engelmannii*

- [GCA_021234155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021234155.1/)
- [GCA_062104752.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062104752.1/)
- [GCA_011763485.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011763485.2/)

## References

1. Shi et al. 2015, Nature. “Cleavage of GSDMD by inflammatory caspases determines pyroptotic cell death.” Mouse macrophage CRISPR screens identified gasdermin D, whose interdomain linker was specifically cleaved by caspase-1 and caspase-4/5/11, releasing the pyroptosis-inducing N-terminal domain. [Link](https://doi.org/10.1038/nature15514)
2. Johnson et al. 2022, Science. “Bacterial gasdermins reveal an ancient mechanism of cell death.” Bacterial gasdermin homologs defended against phages and were activated by dedicated caspase-like proteases that cleaved off an inhibitory C-terminal peptide, triggering membrane pore formation. [Link](https://doi.org/10.1126/science.abj8432)
3. Clavé et al. 2022, Proceedings of the National Academy of Sciences. “Fungal gasdermin-like proteins are controlled by proteolytic cleavage.” In *Podospora anserina*, the HET-Q1 gasdermin was cleaved by the protease HET-Q2, and most fungal gasdermin genes clustered with subtilisin- or caspase-related protease genes, some NLR effector domains. [Link](https://doi.org/10.1073/pnas.2109418119)
4. Chia et al. 2024, The Plant Cell. “The N-terminal domains of NLR immune receptors exhibit structural and functional similarities across divergent plant lineages.” Annotated NLRs across 33 green-plant genomes, finding large moss repertoires with expanded TIR-NLRs and integrated domains, and showed diverse N-terminal domains triggered cell death in *Nicotiana benthamiana*. [Link](https://doi.org/10.1093/plcell/koae113)
5. Kibby et al. 2023, Cell. “Bacterial NLR-related proteins protect against phage.” The study reported that bacterial NLR-related proteins protect bacteria against phage infection. [Link](https://doi.org/10.1016/j.cell.2023.04.015)
6. Maekawa et al. 2022, Cell Death & Differentiation. “Dying in self-defence: a comparative overview of immunogenic cell death signalling in animals and plants.” This comparative review of immune cell death stated that plants lack caspases, with metacaspases cleaving after lysine/arginine, and that no gasdermin-like proteins had yet been identified in plants. [Link](https://doi.org/10.1038/s41418-022-01060-6)
7. Jia et al. 2022, Science. “TIR-catalyzed ADP-ribosylation reactions produce signaling molecules for plant immunity.” Plant TIR proteins made ADP-ribosylated nucleotides whose binding promoted the interaction of an EDS1 complex with the helper immune receptor NRG1A. [Link](https://doi.org/10.1126/science.abq8180)
8. Johanndrees et al. 2022, Plant Physiology. “Variation in plant Toll/Interleukin-1 receptor domain protein dependence on ENHANCED DISEASE SUSCEPTIBILITY 1.” In a survey of 39 algal and land plant species, one TIR group occurred even in species without EDS1, and a maize member induced *EDS1*-independent cell death. [Link](https://doi.org/10.1093/plphys/kiac480)
9. Rousset et al. 2025, Science. “TIR signaling activates caspase-like immunity in bacteria.” On recognizing phage invasion, a bacterial TIR protein produced a form of cyclic ADP-ribose that activated a caspase-like protease, which degraded cellular proteins and halted phage replication. [Link](https://doi.org/10.1126/science.adu2262)
10. Hander et al. 2019, Science. “Damage on plants activates Ca2+-dependent metacaspases for release of immunomodulatory peptides.” In damaged *Arabidopsis thaliana*, a burst of calcium activated a metacaspase that released an immunomodulatory peptide from its precursor within 30 seconds. [Link](https://doi.org/10.1126/science.aar7486)

## Related conjectures

- [217. Some land-plant proteins induced by microbes may be related to bacterial SLATT anti-phage proteins](../../07-cellular-complexity/217-candidate-slatt-relatives-in-plants/conjecture.md)
- [317. Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET](../../07-cellular-complexity/317-het-domains-in-bacteria/conjecture.md)
- [65. Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of *Omnitrophales* bacteria](../../07-cellular-complexity/065-motif-in-large-bacterial-proteins/conjecture.md)
- [208. Some bacteria may encode distant homologs of Orai, the calcium channel that activates T cells](../../07-cellular-complexity/208-candidate-bacterial-homologs-of-orai/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Most mosses and some hornworts may have an inflammasome-like module in which an NLR-fused caspase cleaves gasdermin (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/166

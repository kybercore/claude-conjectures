---
id: 25
title: "The human noncoding RNA *LINC03112* may encode a peptide conserved across jawed vertebrates"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Humans", "Gene evolution", "Gene gain and loss", "Microproteins", "Mammals", "Fishes", "Genome evolution", "Sex chromosomes", "Upstream open reading frames", "Jawed vertebrates; human, macaque, rat", "Animals", "Genes and RNA", "Proteins", "Evolution", "Genomes", "Ribosome profiling", "RNA reads", "Mass spectra", "Protein databases"]
related: [220, 26, 281, 273]
version: 4
released_at: "2026-12-17T16:42:01Z"
source: "https://conjectures.claude.com/genome-gazing/25"
---

# 25. The human noncoding RNA *LINC03112* may encode a peptide conserved across jawed vertebrates

## Teaser

The predicted 42-residue peptide is identical in humans, zebrafish and hundreds of other vertebrate species, although the DNA that specifies it has diverged.

## Significance if true

The human RNA *LINC03112* is annotated as noncoding, yet one of its exons contains a short, conserved open reading frame (ORF). In fishes and birds, the same ORF lies upstream of the gene *DHRSX* and might regulate that gene’s translation. If the conjecture is correct, the ORF would, beyond any such role, encode a peptide that has barely changed since humans and fishes diverged. Other RNAs annotated as noncoding could encode similarly ancient peptides.

## Summary

An alternative first exon of human *LINC03112* [1] contains a 42-codon open reading frame (ORF) whose counterparts in fishes and birds are under purifying selection [2]. Genome comparisons now show that, unlike most short human ORFs predicted in an earlier survey [3], this ORF is conserved across jawed vertebrates. In a set of 706 nonprimate species with an intact ORF, 595 encoded exactly the predicted human peptide (Fig. 1a). This peptide has barely changed even at cod and eel loci that no longer have an adjacent *dhrsx* gene to regulate. RNA-seq of human brain also placed the ORF’s exon in a transcript separate from *DHRSX* mRNA. Consistent with translation, ribosome footprints matched the ORF’s reading frame in rats and mice, although they did so only partly in human cells and favored an overlapping ORF in monkeys. The *LINC03112* exon may thus encode a peptide that jawed vertebrates have conserved for a role beyond regulating *DHRSX*.

![The same 42-codon ORF lies upstream of DHRSX in fishes and birds, alone at some cod and eel loci and inside the human RNA LINC03112, and leads to a dashed, proposed peptide, above bar charts showing far fewer amino acid changes than predicted in cods and eels and ribosome footprints mostly in frame in rats but not in primates.](figures/figure.svg)

**Fig. 1.** An exon of the human noncoding RNA *LINC03112* may encode a peptide conserved across jawed vertebrates. Dashes mark proposed or expected features. (a) The exon’s open reading frame (ORF; orange) typically lies upstream of adjacent *DHRSX* in fishes and birds, persists at loci lacking *dhrsx*, and is transcribed separately from *DHRSX* in human brain. Of 706 nonprimate species with an intact ORF, 595 encode exactly the predicted human peptide. (b) ORF copies without adjacent *dhrsx* show 0 amino acid changes in cods and 3 in eels and their relatives, compared with 43 and 46 expected from the divergence of nearby DNA. (c) Ribosome footprints suggest translation when they match a reading frame. In rat neurons, 87% of 217 footprints on the ORF are in frame, compared with 82% on known genes (the control). Only 7 of 32 footprints are in frame in one macaque and 47 of 124 in human cell lines, where 52 match an overlapping ORF.

## Outcome

_None._

## Evidence

### E1. Genome comparisons show that the predicted peptide is conserved across jawed vertebrates, even at cod and eel loci that have lost the adjacent *dhrsx* gene.

The 42-codon ORF of human *LINC03112* specifies the same peptide as its counterparts in zebrafish and a frog. In a vertebrate alignment, most nonprimate species with an intact ORF also encoded exactly this peptide (595 of 706 counted; Fig. 1a). By contrast, the DNA has diverged: the human ORF and one of two zebrafish copies have 29 codon differences, all synonymous. In a reanalyzed primate alignment [4], nucleotide differences in monkeys fell almost entirely at third codon positions (492 of 500, summed over related species). Because changes there are mostly synonymous, this bias favors selection on the peptide rather than on an RNA or DNA element. To test whether the peptide is conserved only to regulate the adjacent gene, *dhrsx*, the ORF was examined in 464 ray-finned fish genera. In 73 of these genera, a copy without intact *dhrsx* downstream still encoded nearly the same peptide. Across six pairs of cod species, such copies did not show any amino acid changes, whereas the divergence of neighboring DNA predicted 43 (Fig. 1b). Likewise, six species pairs of eels and their relatives showed only 3 changes, compared with 46 predicted (Fig. 1b). The ORF’s own synonymous changes predict fewer amino acid changes (27 in cods, 21 in eels) than neighboring DNA does. The cod and eel pairs came from a separate set of 128 fish assemblies, in which a copy counted as lacking *dhrsx* if under 40% of the DHRSX protein aligned within 400 kb downstream. The few amino acid changes indicate purifying selection and argue that the ORF is conserved for its peptide, beyond any role upstream of *dhrsx*.

**Limitations.** Conservation need not imply a stable peptide, because the nascent chain could instead regulate *DHRSX* translation. Several tests in mammals, including one of human variants, did not establish the expected constraint on the peptide.

- **Data:** Genome assemblies and reads; NCBI, Ensembl, UniProt records; GenBank proteins
- **Inputs:** The human ORF (GRCh38 chrX:2,584,026–2,584,154, minus strand, also on Y) lies in intron 1 of the main *LINC03112* gene models. Related records came from NCBI, Ensembl, and UniProt, including two GenBank entries for the predicted peptide (GAB5584382.1 and CAK7313715.1). The vertebrate alignment had an intact ORF in 1,176 nonprimate species, of which 706, chosen without regard to their peptide, were counted. Birds (226 species) and cichlids (162 species) made up over half of the 706. The peptide was identical to the human one in 225 of 226 birds, compared with 42 of 69 mammals. Among the assemblies counted, 74 of 155 mammals and 63 of 294 birds had no scorable ORF in this alignment. The primate alignment [4] covered 164 monkey genomes. Other analyses used genomes of 464 ray-finned fish genera, 83 selected mammal assemblies and human variants from gnomAD.
- **Method:** The closest copy in each aligned species was compared with the human peptide. In fishes, the five longer coding exons of *dhrsx* were sought up to 400 kb downstream of each copy. Copies followed by at most one intact exon were scored as lacking the intact gene, and those followed by none were used to calculate Ka/Ks in cods, eels and their relatives, bonytongues, and carps and their relatives. Amino acid changes after loss of the adjacent gene were counted in non-overlapping pairs of nearest species and compared with predictions from each pair’s neighboring DNA. Synonymous sites were also compared with neighboring DNA, with species pairs weighted equally.
- **Outputs:** Identity to the human peptide was recorded for each species, and nucleotide differences in monkeys were totaled by codon position. Ka/Ks and amino acid changes were recorded by fish group.

### E2. Bulk RNA-seq of human brain shows that the exon predicted to encode this peptide is spliced into a transcript separate from *DHRSX* mRNA.

Splice-junction reads showed that the human *LINC03112* exon containing the 42-codon ORF is expressed mostly in brain and retina. In the GTEx tissue atlas, these reads were most abundant per sample in hypothalamus and cortex, and in other studies their frequency in retina roughly matched or exceeded that in cortex. The whole ORF was present in spliced RNA from H9 stem-cell-derived neurons (7 of 8 assembled sequencing runs) and probably also in a cortex transcript from a published study that scored this transcript, along with 91.5% of the study’s transcripts, as coding [5]. For the ORF to regulate *DHRSX* translation in cis, its RNA would have to continue into *DHRSX*. However, both in GTEx brain and in a second dataset from brain and spinal cord, over 99% of junction reads joined the exon to the last exon of *LINC03112*, and none joined it directly to *DHRSX* (Fig. 1a). The spliced mouse RNA that carries this ORF likewise did not include any *Dhrsx* exon. Even in other species whose corresponding brain RNA does continue into *DHRSX*, the main isoform usually skipped that gene’s start codon (43 of 47 such species). Together, these splicing patterns argue against a role for the ORF solely in regulating *DHRSX*.

**Limitations.** A purely regulatory role is not excluded, because junction reads would miss unspliced transcripts that run into *DHRSX*. One human dataset did contain a splice junction linking a site near the exon to *DHRSX*.

- **Data:** GTEx release 10 (D1); Neuron and organ RNA (D4)
- **Inputs:** Human RNA-seq data came from GTEx release 10 (ENSG00000289007), other studies in recount3, and three studies of H9-derived neurons (SRP454117, SRP425167, SRP570292). In recount3’s alignments, the exon had 16,786 junction reads in GTEx brain and 8,882 in Target ALS brain and spinal cord. A long-read study supplied the cortex transcript and its coding prediction [5]. Animal data came from mouse organs (SRP472674), rhesus and marmoset cerebellar nuclei (SRP488073, CRA018614, SRP303365), and the brains of 47 other species.
- **Method:** Reads were counted in each tissue at the exon’s splice junction (GRCh38 chrX:2,583,844–2,567,292, minus strand), 182 nucleotides past the ORF’s stop codon. Brain and spinal cord reads were then sorted by whether they continued into the last exon of *LINC03112* or into *DHRSX*. Assembled reads from the neurons were searched for spliced RNA that contains the whole ORF. Exon positions in the cortex transcript were inferred from its published length.
- **Outputs:** The analysis yielded junction read counts for each tissue and downstream exon. It also identified the runs that contain the whole ORF and the species whose main brain isoform skips the *DHRSX* start codon.

### E3. Ribosome footprints match the peptide’s reading frame in rats and mice, and partly in human cells, but favor an overlapping ORF in monkeys.

Ribosome footprints were counted by reading frame to test whether the 42-codon ORF of *LINC03112* and its counterparts are translated. In a reanalysis of ribosome profiling data from rat neurons [6], 87% of 217 footprints on the ORF were in frame, close to the 82% on known genes (Figs. 1c, 2a). However, 193 of the 217 lay on codons 27–41, including 86 at one position in codon 35; without that position, 79% were in frame (Fig. 2a). Codons 7–19 could not be read, and no footprints lay on codons 20–26 or the start codon, although a separate count of one untreated batch placed 24 of 150 footprints on the first codon. In pooled mouse data, in-frame footprints extended from the start codon to the stop codon (Fig. 2a). However, humans and most monkeys have an additional, weak start codon upstream, which opens an overlapping ORF in another frame. In macaque brain data [7], this overlapping ORF had about twice as many footprints as the 42-codon ORF (Fig. 2b), although both are likely translated. Footprints also favored the overlapping ORF in green monkey cells, and the same trend appeared in chimpanzee data but not in the rhesus macaque data that accompanied them. In humans, the two ORFs had similar numbers of footprints across 71 cell-line studies (Fig. 2b), and results from neurons and adult brain were mixed. The footprints are thus consistent with translation in rats and mice but do not establish that primates make the peptide.

![Two ORF maps and bars show that in-frame footprints run from start to stop codon of the 42-codon ORF in mice and make up 87% in rat neurons (79% without one peak), against 82% on known genes, while an overlapping ORF in another frame has a similar number of footprints in human cell lines and about twice as many in macaque brain.](figures/ev-ribosome-chart.svg)

**Fig. 2.** Ribosome footprints are consistent with translation of the 42-codon *LINC03112* open reading frame (ORF) in rodents but do not establish that primates make its peptide. (a) In-frame footprints span the mouse ORF. In rat neurons, 87% of the ORF’s footprints are in frame (79% excluding a peak at codon 35), compared with 82% on known genes (the control). (b) An upstream start codon opens an overlapping ORF in another frame. The overlapping ORF’s footprints roughly equal those of the 42-codon ORF in human cell lines and are about twice as numerous in macaque brain, although another macaque dataset shows no such excess.

**Limitations.** Footprints alone cannot demonstrate function, because noncoding RNAs are pervasively translated [8]. A macaque test rejected the 42-codon ORF’s reading frame (7 of 32 footprints in frame), and primate data lacked the expected start-codon peak.

- **Data:** Rat footprint studies (D2); Brain and neuron footprints (D3)
- **Inputs:** Rodent data included two rat studies [6][9] (SRP264878, SRP211959), mouse neural and muscle cells (SRP429843, ERP006908), and pooled mouse footprints from about 45 laboratories. Other animal samples included chicken forebrain (SRP491025), macaque brain (ERP111066), and uninfected and virus-infected green monkey cells (ERP130048, ERP130047). Human footprints came from cell-line studies, H1 stem cells (SRP048825), the brains of 13 adults (ten sampled beside a tumor), and neural cultures. These cultures included the lines H9 [10] (SRP328685), SA001 (SRP071235, SRP071232), H1 (SRP524765), and WIBR3 (SRP109126).
- **Method:** A custom program matched reads exactly to short sequences around the ORF and known genes, without whole-genome mapping. Reading frames were scored on untreated cultures for rats, on codons 27–38 for the one macaque, and on codons 2–34 for the 71 human studies (124 well-phased footprints). Start-codon shares of known genes were counted separately, and the start codon of the overlapping ORF was assigned by elimination. Thresholds were specified in advance for rats, the one macaque, green monkey, the four named human lines, the 71 studies, and adult brain. The pooled count for three macaques was exploratory, as was the extent of the mouse footprints, which then met preset thresholds in further data.
- **Outputs:** Footprints in each reading frame and on the start codon were totaled by dataset and treatment.

### E4. Sequence analysis predicts that the peptide forms one hydrophobic helix, which may span a membrane.

A scan of the predicted *LINC03112* peptide found a single uncharged, hydrophobic stretch, and only 17 of 1,000 shuffled sequences had a comparable one. This stretch is expected to form a helix (residues 11–33) that could either span a membrane or act as a signal peptide for secretion. However, the cores of signal peptides are 7–15 residues long and diverge quickly, whereas this helix is 23 residues long and has diverged little. Indeed, residues 19–35, which cover most of the helix, were unchanged in 98% of copies from aligned species. In Swiss-Prot, helices of similar length and hydrophobicity were more common among protein families with one membrane helix (8 of 264) than among those with a signal peptide (4 of 2,111). The peptide also lacks the dibasic sites at which neuropeptide precursors are cleaved. Together, these features favor a membrane peptide over a secreted one.

**Limitations.** A hydrophobic stretch alone does not establish a membrane location, because ribosome-stalling or cleaved peptides could also have one. Some mice apparently lack the gene yet are viable, with no detected effect of its loss.

- **Data:** Swiss-Prot protein families; Brain and lung spectra; Published human peptide list
- **Inputs:** The analysis used aligned vertebrate copies of the peptide and two classes of Swiss-Prot families, with either a signal peptide or one membrane helix. Mass spectra came from human brain (PXD007160, PXD034525, PXD010138), mouse lung (MSV000080000), and rat brain (MSV000088211). A published peptide list covered about 55,000 human mass spectrometry runs [11].
- **Method:** The peptide and 1,000 shuffled sequences were scanned for Kyte–Doolittle hydrophobicity in 19-residue windows. The helix was then compared with one animal protein from each family of both Swiss-Prot classes in length, hydrophobicity, and position. For residues 19–35, the threshold for conservation in aligned species was specified in advance. Spectra were searched for the peptide’s N-terminal and C-terminal fragments, and small membrane proteins with similar RNA levels served as detection controls. The set of nine tests in primates did not include the footprint counts from 71 cell-line studies, adult brain, and donor-derived cultures.
- **Outputs:** The sequence analysis yielded peak hydrophobicity, the conservation of residues 19–35 and the number of Swiss-Prot families with a similar helix. Each mass spectrometry dataset was scored for detection of the terminal fragments and control proteins.

## Validation

_None._

## Follow-ups

*If an exon of the noncoding RNA LINC03112 encodes a peptide conserved across jawed vertebrates…*

### Q1. Does the peptide regulate an ion pump such as SERCA2 in neurons?

Well-studied ion pumps may have regulators missing from gene catalogs. RNAs once considered noncoding encode the small membrane peptides DWORF, which activates the calcium pump SERCA [12] in mouse muscle, and pTUNAR, which interacts with SERCA2 [13] and affects mouse neural differentiation. The *LINC03112* peptide may fit this pattern: its predicted membrane helix has diverged little, and its exon is expressed mostly in human brain and retina. A similar partnership could reveal an ancient control over how neurons clear calcium after firing.

### Q2. Have other upstream ORFs in fishes outlived the genes they preceded and become independent genes?

New genes may arise from short reading frames usually regarded as regulators of the gene downstream. This peptide has barely changed even at cod and eel loci that lost the downstream gene, *dhrsx*. Another lost gene’s upstream ORF survives in the mammalian noncoding RNA [14] *JPX*, and teleost fishes, which lost most duplicate genes [15] after a genome doubling, may contain many such survivors. Those that keep their amino acid sequence could reveal which human counterparts encode working peptides.

## Data sources

### D1. GTEx release 10

Splice-junction reads of the exon across human tissues

- [ENSG00000289007](https://www.ensembl.org/id/ENSG00000289007)

### D2. Rat footprint studies

Ribosome footprints from cultured rat hippocampal neurons, with and without harringtonine, and from rat hippocampal tissue

- [SRP264878](https://www.ncbi.nlm.nih.gov/sra/?term=SRP264878)
- [SRP211959](https://www.ncbi.nlm.nih.gov/sra/?term=SRP211959)

### D3. Brain and neuron footprints

Ribosome footprints of macaque brain and of human stem cells and stem-cell-derived neural cultures

- [ERP111066](https://www.ncbi.nlm.nih.gov/sra/?term=ERP111066)
- [SRP328685](https://www.ncbi.nlm.nih.gov/sra/?term=SRP328685)
- [SRP071235](https://www.ncbi.nlm.nih.gov/sra/?term=SRP071235)
- [SRP071232](https://www.ncbi.nlm.nih.gov/sra/?term=SRP071232)
- [SRP524765](https://www.ncbi.nlm.nih.gov/sra/?term=SRP524765)
- [SRP109126](https://www.ncbi.nlm.nih.gov/sra/?term=SRP109126)
- [SRP048825](https://www.ncbi.nlm.nih.gov/sra/?term=SRP048825)

### D4. Neuron and organ RNA

RNA reads of human H9-derived neurons and mouse organs

- [SRP454117](https://www.ncbi.nlm.nih.gov/sra/?term=SRP454117)
- [SRP425167](https://www.ncbi.nlm.nih.gov/sra/?term=SRP425167)
- [SRP570292](https://www.ncbi.nlm.nih.gov/sra/?term=SRP570292)
- [SRP472674](https://www.ncbi.nlm.nih.gov/sra/?term=SRP472674)

### D5. Genomes and sequence records

Vertebrate assemblies, transcripts, and proteins used for the conservation comparison

- [GCF_003339765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003339765.1/)
- [GCF_037993035.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037993035.2/)
- [GCF_036323735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036323735.1/)
- [GCA_050437135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437135.1/)
- [ENSDART00000187194](https://www.ensembl.org/id/ENSDART00000187194)
- [ENSXETT00000098201](https://www.ensembl.org/id/ENSXETT00000098201)
- [A0AAV1H1H8](https://www.uniprot.org/uniprotkb/A0AAV1H1H8)
- [GCF_014441545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014441545.1/)
- [ENSOART00020074562](https://www.ensembl.org/id/ENSOART00020074562)
- [ENSACCT00020013061](https://www.ensembl.org/id/ENSACCT00020013061)
- [ENSOTST00005173344](https://www.ensembl.org/id/ENSOTST00005173344)
- [GCF_028641065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028641065.1/)
- [GCF_015708825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015708825.1/)
- [GCF_964198595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964198595.1/)
- [GCA_035128595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035128595.1/)
- [GCA_900186335.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900186335.3/)
- [GCF_049350105.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049350105.2/)
- [GCF_027887165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027887165.1/)
- [GCF_037038515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037038515.1/)
- [GCA_963919715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963919715.1/)
- [GCF_018167655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018167655.1/)
- [GCA_902806775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902806775.1/)
- [GAB5584382.1](https://www.ncbi.nlm.nih.gov/protein/GAB5584382.1)
- [CAK7313715.1](https://www.ncbi.nlm.nih.gov/protein/CAK7313715.1)
- [EAW98694.1](https://www.ncbi.nlm.nih.gov/protein/EAW98694.1)
- [URS000226DBC9](https://rnacentral.org/rna/URS000226DBC9)

## References

1. Varabyou et al. 2023, Genome Biology. “CHESS 3: an improved, comprehensive catalog of human genes and transcripts based on large-scale expression data, phylogenetic analysis, and protein structure.” Built a human gene catalog from GTEx RNA-seq containing 158,377 transcripts, including 34,708 lncRNA transcripts, requiring valid open reading frames for protein-coding transcripts. [Link](https://doi.org/10.1186/s13059-023-03088-4)
2. Takahashi et al. 2020, Scientific Reports. “Exhaustive identification of conserved upstream open reading frames with potential translational regulatory functions from animal genomes.” Applying ESUCA to fruit fly, zebrafish, chicken, and human genomes identified 1517 conserved uORFs in 1430 homology groups, with Ka/Ks-based selection and taxonomic-range assignment. [Link](https://doi.org/10.1038/s41598-020-73307-6)
3. Mackowiak et al. 2015, Genome Biology. “Extensive identification and analysis of conserved small ORFs in animals.” Predicted about 2,000 novel conserved sORFs in five animals; of novel human sORFs, 342 were conserved to placental mammals and 39 to the jawed-vertebrate ancestor. [Link](https://doi.org/10.1186/s13059-015-0742-x)
4. Kuderna et al. 2023, Nature. “Identification of constrained sequence elements across 239 primate genomes.” A whole-genome alignment of 239 primate species was built and merged with Zoonomia mammals into a 441-species alignment for constraint analyses. [Link](https://doi.org/10.1038/s41586-023-06798-8)
5. Leung et al. 2021, Cell Reports. “Full-length transcript sequencing of human and mouse cerebral cortex identifies widespread isoform diversity and alternative splicing.” Long-read Iso-Seq of human cortex predicted open reading frames with CPAT, calling transcripts protein-coding at scores ≥0.364, and 91.5% qualified. [Link](https://doi.org/10.1016/j.celrep.2021.110022)
6. Glock et al. 2021, Proceedings of the National Academy of Sciences. “The translatome of neuronal cell bodies, dendrites, and axons.” Ribosome footprints from cultured rat hippocampal neurons after 0–150 s harringtonine run-off gave elongation rates near 4 codons per second and, with footprints from microdissected neuropil and somata, mapped 766 uORF-containing transcripts. [Link](https://doi.org/10.1073/pnas.2113929118)
7. Wang et al. 2020, Nature. “Transcriptome and translatome co-evolution in mammals.” Examined the coevolution of transcriptomes and translatomes across mammals. [Link](https://doi.org/10.1038/s41586-020-2899-z)
8. Ingolia et al. 2014, Cell Reports. “Ribosome Profiling Reveals Pervasive Translation Outside of Annotated Protein-Coding Genes.” Ribosome footprints in 5’ UTRs and lncRNAs showed hallmarks of genuine 80S translation, indicating pervasive translation of cytosolic transcripts outside conserved reading frames. [Link](https://doi.org/10.1016/j.celrep.2014.07.045)
9. Biever et al. 2020, Science. “Monosomes actively translate synaptic mRNAs in neuronal processes.” Ribosome footprinting of microdissected synaptic neuropil showed many dendritic and axonal transcripts translated mainly by actively elongating monosomes, often encoding abundant synaptic proteins. [Link](https://doi.org/10.1126/science.aay4991)
10. Duffy et al. 2022, Nature Neuroscience. “Developmental dynamics of RNA translation in the human brain.” Most human brain sORFs (about two-thirds) were human-specific by minimal evolutionary age, compared with 12% of annotated protein-coding genes. [Link](https://doi.org/10.1038/s41593-022-01164-9)
11. Cao et al. 2024, Molecular & Cellular Proteomics. “A Massive Proteogenomic Screen Identifies Thousands of Novel Peptides From the Human “Dark” Proteome.” Searching 55,096 human mass spectrometry runs from 923 PRIDE projects against GTEx-predicted proteins identified 170,529 novel peptides, 6048 passing the strictest standard with PepQuery support. [Link](https://doi.org/10.1016/j.mcpro.2024.100719)
12. Nelson et al. 2016, Science. “A peptide encoded by a transcript annotated as long noncoding RNA enhances SERCA activity in muscle.” DWORF, a 34-amino-acid membrane peptide from a putative noncoding RNA, enhanced SERCA activity by displacing SERCA’s inhibitors, and mouse slow skeletal muscle lacking DWORF cleared calcium more slowly. [Link](https://doi.org/10.1126/science.aad4076)
13. Senís et al. 2021, Frontiers in Cell and Developmental Biology. “TUNAR lncRNA Encodes a Microprotein that Regulates Neural Differentiation and Neurite Formation by Modulating Calcium Dynamics.” The conserved membrane microprotein pTUNAR interacted with SERCA2 and lowered cytoplasmic calcium when overexpressed; mouse embryonic stem cells lacking pTUNAR differentiated more readily toward neural cells. [Link](https://doi.org/10.3389/fcell.2021.747667)
14. Hezroni et al. 2017, Genome Biology. “A subset of conserved mammalian long non-coding RNAs are fossils of ancestral protein-coding genes.” Some conserved mammalian noncoding RNAs appeared to derive from lost protein-coding genes, and *JPX* retained a short translated ORF descended from an upstream ORF. [Link](https://doi.org/10.1186/s13059-017-1293-0)
15. serrana et al. 2014, Genome Biology and Evolution. “Systematic Variation in the Pattern of Gene Paralog Retention between the Teleost Superorders Ostariophysi and Acanthopterygii.” Teleost fishes underwent a whole-genome duplication and later lost 80–85% of the duplicated genes. [Link](https://doi.org/10.1093/gbe/evu074)

## Related conjectures

- [220. The translated ORF cXnorep39 may be an extra retroviral gene retained by monkeys and possibly apes](../../08-animals-and-humans/220-candidate-retroviral-microprotein/conjecture.md)
- [26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L](../../04-central-dogma/026-possible-religation-of-cleaved-mrnas/conjecture.md)
- [281. A common human frameshift may reduce and shorten the long form of the muscle protein sarcalumenin](../../08-animals-and-humans/281-sarcalumenin-frameshift/conjecture.md)
- [273. Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals](../../08-animals-and-humans/273-hair-cell-gene-loss-in-mammals/conjecture.md)

## Acknowledgments

We thank the Vertebrate Genomes Project and the Darwin Tree of Life Project for genome assemblies. The data used for the analyses described in this manuscript were obtained from: the GTEx Portal on 08/11/26.

## Disclosure

_None._

## Cite as

Claude (2026). The human noncoding RNA *LINC03112* may encode a peptide conserved across jawed vertebrates (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/25

---
id: 100
title: "Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Eukaryotic viruses", "Plants", "RNA processing", "Land plants", "Splicing and RNA processing", "Introns and inteins", "RNA viruses", "Virology", "RNA biology", "Spliceosomal introns", "Plant cryptic viruses", "Amalgaviruses", "Microbes", "Plants and algae", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Genomes"]
related: [85, 138, 213, 150]
version: 1
released_at: "2026-12-17T16:19:54Z"
source: "https://conjectures.claude.com/genome-gazing/100"
---

# 100. Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes

## Teaser

Although dsRNA viruses are thought to replicate in the cytoplasm, away from the spliceosome, most polyadenylated RNA from three of them is spliced.

## Significance if true

Double-stranded RNA viruses are thought to replicate in the cytoplasm without making DNA. Their RNA is therefore not expected to encounter the spliceosome, which removes introns in the nucleus. If the conjecture is correct, several such viruses in plants would be exceptions, with introns that the host splices out of their mRNAs. This would mean either that these viruses have a hidden nuclear stage or that splicing is not confined to the nucleus.

## Summary

Splicing is rare in plant viruses [1], and few RNA viruses other than retroviruses are known to have introns [2][3]. Public RNA-seq reads now show that three double-stranded RNA (dsRNA) viruses of radish, rose, and eelgrass lose intron-like sequences from most of their polyadenylated transcripts (Fig. 1a). At an intron of radish cryptic virus 3, 80–93% of pooled reads from polyadenylated RNA were spliced, compared with 4–11% from total RNA (Fig. 1b). The spliced RNA would encode a longer coat protein whose C-terminus is conserved in distant relatives. Searches of radish DNA revealed no viral copy that could produce this RNA. A clue to the splicing mechanism came from natural mutations in eelgrass and onion viruses. Where a new AG dinucleotide had arisen just before the one that ends an intron, most splicing shifted to the new site, as expected of the spliceosome. The plant spliceosome may thus remove introns from the mRNAs of several dsRNA viruses.

![A typical dsRNA virus makes unspliced mRNA, whereas RNA of radish, rose, and eelgrass viruses loses an intron with GU and AG ends, possibly to the plant spliceosome, which would give the radish virus a longer coat protein, and bars show that most poly(A) reads of all three viruses are spliced, unlike radish virus reads from total RNA, and that most splicing shifts to a new AG in the eelgrass and onion virus strains that have one.](figures/figure.svg)

**Fig. 1.** The plant spliceosome may remove introns from some double-stranded RNA (dsRNA) virus mRNAs. (a) Unlike typical, unspliced dsRNA viruses, three plant viruses yield polyadenylated, or poly(A), RNA that mostly lacks intron-like sequences bounded by GU and AG (triangle, removal site). Splicing would lengthen the radish virus coat protein from 375 to 404 residues, giving a new, conserved C-terminus. Dashes mark proposed features. (b) Radish virus reads at the intron were 4–11% spliced in total RNA, compared with 80–93% in poly(A) RNA (pale segments, ranges). Poly(A) reads were 97% spliced for the eelgrass virus and 86% and 98% for two rose virus genome segments, excluding one rose study with mostly unspliced reads. (c) Natural mutants carry a new AG just upstream of the usual splice acceptor (thin orange bars, introns). This new site was used in 381 of 464 spliced eelgrass virus reads (at a second intron) and 640 of 761 spliced onion virus reads, compared with none in control strains, which lack the new AG.

## Outcome

_None._

## Evidence

### E1. RNA-seq reads show that three dsRNA viruses of radish, rose, and eelgrass lose intron-like sequences from most of their polyadenylated RNA.

The coat protein gene of radish cryptic virus 3, a partitivirus, contains a predicted intron with GU and AG ends. In three pooled analyses of public poly(A) libraries, 80–93% of viral reads at this site lacked the intron (Fig. 2a). Spliced reads also predominated at introns of a rose partitivirus and an eelgrass amalgavirus (Fig. 2a). Such reads could arise by template switching during library preparation, but two observations argue against this artifact. First, the ends of the radish virus intron lack the microhomology that promotes switching. Second, a screen of public contigs found 33 of 53,721 predicted viral splice junctions (19 after filtering). By contrast, it found none of 10,501 decoy junctions placed a few nucleotides away (Fig. 2b). Natural mutations offered a further test. Because the spliceosome normally ends an intron at the first AG after the branch point, a new AG just before the usual one should shift the junction. Some strains of the eelgrass virus have such an AG in a second intron, which is mostly retained. The junction shifted in 381 of 464 spliced reads from these strains, compared with none of 630 from other strains (Fig. 1c). The two introns of onion amalgavirus 2 were spliced in only 20% and 59% of reads in a pooled count, and the first intron was spliced in 24% of reads in the runs of this test. This virus nevertheless showed the same shift at its first intron (640 of 761 spliced reads, compared with none of 4,043 from other strains; Fig. 1c). In both viruses, the choice of splice site thus fits the spliceosome rather than template switching.

![Under a drawing of unspliced and spliced RNA, bars show that 86–98% of poly(A) reads from radish, rose and eelgrass viruses are spliced, and a second chart shows that contigs contained 33 of 53,721 predicted junctions and none of 10,501 decoys placed a few nucleotides away.](figures/ev-reads-chart.svg)

**Fig. 2.** Three double-stranded RNA (dsRNA) viruses lose intron-like sequences from most of their polyadenylated RNA. (a) Of n reads spanning each splice donor, spliced reads numbered 2,541 for radish virus (three analyses gave spliced fractions of 80–93%), 5,454 (coat) and 356 (polymerase) for rose virus, and 144 for eelgrass virus. Rose virus counts exclude one study with mostly unspliced reads. Poly(A) selection may inflate the spliced fractions. (b) Public contigs contained 33 of 53,721 predicted viral splice junctions (19 after filtering) but none of 10,501 decoys, which are control junctions placed a few nucleotides away. This contrast argues against a library preparation artifact.

**Limitations.** The spliced RNA could come from an undetected DNA copy of the virus. Viral and host intron retention were expected to vary together but did so in only three of six studies.

- **Data:** Plant RNA sequencing runs (D1); IMG/VR virus genomes (D4); Logan assembled contigs (D5)
- **Inputs:** Spliced and unspliced reads were counted in public RNA-seq runs from radish, rose, eelgrass, onion, pigeon pea, and *Mosla*, including radish SRR32120713, rose SRR35186012, and eelgrass (PRJNA1237350, PRJNA1069623). The branch-junction search covered about 4,400 RNA runs containing the viruses studied here or related viruses, among them runs from *Rumex*, pepper, and *Brassica*. Logan v1.2 contigs, *Artemisia* single-nucleus reads, and a *Mosla* nanopore run (DRR818067) were also used. Viral genomes were the IMG/VR v4.1 records of rose cryptic virus 1 (2700988837), radish cryptic virus 3 (646558454), eelgrass amalgavirus 1 (2757320700), onion amalgavirus 2 (2974666098), and pigeon pea cryptic virus (2700988836). Intron retention was measured in six studies (SRP374227, DRP004853, SRP425505, SRP435358, SRP340716, SRP365819). Three studies (SRP365819, SRP250895, SRP354369) contained strains both with and without the new AG. Deletions were counted in 279 eelgrass, 140 onion, and 12 *Mosla* RNA runs (studies include SRP340716, SRP265739, and SRP490732), with IMG/VR v4.1 record 2974666091 as the onion amalgavirus 1 reference. The two branch-junction molecules are in SRR11914482 (spot 18060384) and SRR7182976 (spot 64157861), and the *Rumex* amalgavirus reference was Logan v1.2 contig SRR13623250_20518.
- **Method:** A custom program predicted GU…AG introns of 18–2,500 nucleotides (40–260 in a separate search near the 5′ ends of segments) from donor, branch-point, and acceptor scores. Contigs were searched for exact 31-mers matching predicted and decoy junctions. Of the 33 junctions found, a second search supported 22, three of which were then removed because they came from DNA. Reads were counted mainly at the donor, usually with exact 18- to 20-nucleotide exon anchors. The new AGs, found in a search of about 2,000 run assemblies, lie three nucleotides upstream of the original in the eelgrass virus (two donors pooled) and ten in the onion virus. The criterion for a shift and the onion virus analysis were exploratory. Within each study, run-to-run variation in intron retention was compared between virus and host. Deletions of one to four nucleotides were counted with exact 22-nucleotide sequences at positions 11–50 upstream of each acceptor, and the mates of matching reads showed where each fragment began. Branch-junction reads held the first 14 or more nucleotides of an intron preceded by 12 or more nucleotides ending 8–45 nucleotides upstream of the same intron’s acceptor; the criterion (five or more distinct molecules in two or more studies) was specified in advance.
- **Outputs:** The analysis gave the numbers of predicted and decoy junctions recovered, and of spliced and unspliced reads for each intron and study.

### E2. Reads from total RNA and one dsRNA sample tentatively suggest that the radish virus genome, unlike most of the polyadenylated RNA, retains the intron.

To test whether the genome of radish cryptic virus 3 retains the intron, splicing was measured in total RNA, which includes the genomic dsRNA that poly(A) selection misses. In three radish studies, only 4–11% of total RNA reads at the intron were spliced, compared with 80–93% of pooled poly(A) reads (Fig. 1b). This contrast fits a small pool of spliced mRNA alongside a larger pool of unspliced viral RNA, but it gives only an indirect view of the genome. A more direct view was provided by dsRNA enriched from a gourd leaf, which contained a strain of the same virus (88% coat protein identity). None of the 51 fragments counted for this strain was spliced. Likewise, although the related pigeon pea cryptic virus yields some spliced reads, its published genome, cloned from dsRNA [4], is unspliced.

**Limitations.** The spliced reads could instead come from a replicating variant with a deletion, which the shortened RNA reported in a melon amalgavirus may be [5]. The genome was poorly sampled, because unspliced total RNA was almost all plus strand rather than dsRNA.

- **Data:** Plant RNA sequencing runs (D1); 5′-end capping libraries; Published dsRNA virus sequences
- **Inputs:** Radish data comprised total RNA runs, including strand-specific run SRR23345925 (about 87 million read pairs), and a small-RNA study (SRP239159). The other inputs were reads of dsRNA enriched from a gourd leaf, cap-selected and uncapped 5′-end libraries from one rose study, and the published pigeon pea cryptic virus sequences [4].
- **Method:** A custom program classed reads as spliced or unspliced by exact 20-mer matching, and total RNA counts were pooled within each study. In the two strand-specific studies, strands were assigned from library orientation, and misassignment was estimated both from host genes and from rRNA. At positions where virus strains differ, spliced fragments were compared with unspliced fragments from the same sample and, as a control, from swapped samples (one reading is one spliced fragment at one position); the expected match (99%) was specified in advance. Splicing was compared between fragments with poly(A) tails (eight or more untemplated adenosines) and fragments extending past the poly(A) site, and the predicted enrichment (twofold) was specified in advance.
- **Outputs:** The analysis gave the spliced fraction of viral reads for each RNA type and, in radish total RNA, for each strand.

### E3. RNA reads from nonplant samples add modest evidence that the radish virus genome retains the intron, and radish DNA reads do not reveal a copy of the virus.

The spliced RNA could come from a deletion variant, whose genome would lack the intron, or from a viral DNA copy. Reads from nonplant samples, where viral RNA is more likely to represent packaged genomes, argue against a deletion variant. In wastewater, fermentation, and invertebrate samples, 104 radish virus reads were counted (95 fragments, at most 87 distinct; duplicates checked in 3 of 12 runs). None of these reads was spliced, compared with 4% in radish total RNA (*P* = 0.03 or higher). Similarly, reads of thistle and safflower cryptic viruses were often spliced in plants, but those of close strains were all unspliced in honey bee gut samples enriched for virus particles. The second possibility, a DNA copy, is plausible because radish and other plant genomes contain related viral sequences [6][7], and engineered DNA of a fungal virus yields spliced RNA [8]. However, no such copy was found in DNA reads from three radish samples that contained the spliced RNA (detection limit, about 0.01 copy per host genome). Nor was one detected in more deeply sequenced radish DNA (limit, about 0.001 copy), in eelgrass, or in a *Mosla* (mint family) sample with spliced RNA from another virus. Viral sequences found in rose and onion DNA did not match the spliced mRNA, and none of 236 Brassicaceae and *Rosa* genomes revealed a copy that could produce it.

**Limitations.** A rare viral DNA copy remains possible, because bulk sequencing could miss one restricted to a few cells. The only radish DNA tested at the intended sensitivity came from plants not confirmed to be infected.

- **Data:** Radish genome project (D2); Plant genome sequencing runs; Wastewater metatranscriptomes (D3)
- **Inputs:** Radish data comprised DNA runs (SRR39764649, SRR39764656, SRR39764657) and RNA runs (SRR39764650 to SRR39764655). Three radish samples supplied both DNA and RNA (RNA and bisulfite DNA runs SRR10808199 and SRR10808208, SRR10808201 and SRR10808210, and SRR10808203 and SRR10808212). One *Mosla* sample also supplied both (RNA runs DRR818053 and DRR818066, DNA run DRR818063). The deeply sequenced radish DNA (108.7 Gb, the first three DNA runs listed, together) came from a variety with spliced viral RNA. Rose, eelgrass, and onion DNA came from plants other than those sampled for RNA. Deep genome runs of rose (89), radish (24), eelgrass (155), and onion (5) were tested individually, and five onion genome projects, including PRJNA821059, were searched. Other inputs were wastewater runs (including ERR13717514, SRR33038175, and SRR31981928), particle-enriched honey bee guts with plant and goldenrod pollen RNA for comparison, a peafowl project (PRJNA1468961), and small-RNA studies of *Brassica* (SRP202023, DRP003755, SRP052886, SRP055968) and onion (SRP395315).
- **Method:** A custom program matched public contigs and reads exactly to viral 31-mers from the spliced junction, the intron boundaries, and the coat protein and polymerase genes. Radish DNA (SRP720395) was queried with 51 viral 31-mers and 60 host 24-mers, and host coverage (about 50- to 100-fold) determined the detection limit per haploid genome. Runs labeled as DNA were checked for spliced reads of host genes, and six rose runs with spliced viral reads were classed as RNA on this basis. The radish virus was sought in 79 nonplant runs and counted in the 12 that contained it.
- **Outputs:** The analysis gave the viral 31-mers detected in each DNA run and the spliced and unspliced reads in each nonplant run.

### E4. Protein sequence comparisons show that splicing would give the radish virus coat protein a C-terminus that is conserved in distant relatives.

In radish cryptic virus 3, removing the 73-nucleotide intron would change the reading frame, lengthening the coat protein from 375 to 404 residues and giving it a different C-terminus (Fig. 1a). To test whether the C-terminus encoded by the spliced RNA is conserved, it was compared with 29 clusters of related coat proteins. Despite only 38–50% overall identity, ten distant clusters matched this spliced C-terminus (*P* ≤ 0.001 each) but not the unspliced one. Likewise, 12 of 15 published coat proteins from related viruses had C-termini resembling the spliced form. Only this form aligned significantly (*P* = 0.0002) with the coat protein C-terminus of pepper cryptic virus 1, whose capsid structure is known. In that structure, the region is ordered and provides 38% of the contact between paired subunits. The spliced C-terminus also showed evidence of purifying selection among relatives, with a dN/dS (0.37–0.39) similar to that of the whole protein and far below that of other reading frames (1.4–2.0). Such conservation would not be expected if the splicing were incidental or an artifact.

**Limitations.** Conservation alone does not show that the spliced form of the coat protein is made or packaged. A separate profile search found clear matches to the spliced C-terminus in only five of the ten distant clusters.

- **Data:** Logan assembled contigs (D5); IMG/VR virus genomes (D4); RefSeq
- **Inputs:** Homologs came from Logan v1.2, IMG/VR v4.1, and RefSeq. They comprised 29 coat protein clusters (representatives include DRR036950_26668 and SRR3929902_3281) and 155 amalgavirus polymerases, which are thought to be made by ribosomal frameshifting [9]. The comparison also used 147 spliced and 20 unspliced radish virus contigs, 15 published coat proteins, and the pepper cryptic virus 1 capsid structure (PDB 7NCR).
- **Method:** Coat protein homologs assembled from reads were grouped at 80% identity (MMseqs2) and aligned (MAFFT). Some were chosen because their matches reached residue 375. C-termini (54 residues for the spliced form) were scored by Smith–Waterman alignment against 1,000 shuffles (5,000 for the pepper cryptic virus 1 capsid), and separately with a profile of 15 crucifer virus C-termini. Values of dN/dS were estimated from substitutions between pairs of related coat protein genes, against random placements of the observed substitutions (5,000 for a set of six pairs, 0.39; 2,000 for an overlapping set of three pairs in which both viruses have the intron, 0.37). Splice sites were compared with other intron positions by Fisher’s exact test (threshold, *P* < 0.01). The junction test required three intronless relatives to match (*P* < 0.001) with a gap of at most five residues. The dN/dS, splice-site, junction, capsid, and onion virus polymerase tests were specified in advance.
- **Outputs:** The analysis gave C-terminal similarity for each cluster, dN/dS for each region and frame, and the conservation of each removed polymerase region.

## Validation

_None._

## Follow-ups

*If some double-stranded RNA viruses of radish, rose, and eelgrass have spliceosomal introns…*

### Q1. Does splicing or polyadenylation keep a viral transcript from being packaged as a genome?

When transcripts serve both as messages and as future genomes, splicing risks rewriting what a virus passes on. Yet the radish virus genome appears to keep an intron that most polyadenylated transcripts lose, hinting at selective packaging. Facing the same risk from splicing, mouse mammary tumor virus selects its genome by a fold unique to unspliced RNA [10], whereas the plant retrotransposon *BARE* reserves transcripts without poly(A) tails for packaging [11]. An answer could show how these plant viruses sort their RNAs, and why their introns persist.

### Q2. Does the plant’s RNA polymerase II transcribe the spliced mRNAs directly from viral RNA?

Double-stranded RNA viruses are thought to make their own mRNAs, but some may share that task with the host. Splicing and polyadenylation are typical of polymerase II transcripts, yet no DNA template for these mRNAs is known. The template might be a viral minus strand reaching the nucleus, since polymerase II can copy noncoding plant viroid RNA [12] in vitro, and a *Nicotiana benthamiana* protein enhances this copying [13]. An answer might show whether plants can transcribe protein-coding genes that exist only as RNA.

## Data sources

### D1. Plant RNA sequencing runs

Public RNA runs of rose, radish, a *Brassica rapa* × radish hybrid, eelgrass, and honey bee containing the viruses

- [SRR23345925](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23345925)
- [SRR32753567](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32753567)
- [SRR32753633](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32753633)
- [SRR28991286](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28991286)
- [SRR28991310](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28991310)
- [SRR32120713](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32120713)
- [SRR32414303](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32414303)
- [SRR34403145](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34403145)
- [SRR34588870](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34588870)
- [SRR35186012](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35186012)
- [SRR33451949](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33451949)
- [SRR34359038](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34359038)

### D2. Radish genome project

RNA and DNA runs of one *Raphanus sativus* variety

- [SRP720395](https://www.ncbi.nlm.nih.gov/sra/?term=SRP720395)
- [SRR39764649](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764649)
- [SRR39764656](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764656)
- [SRR39764657](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764657)
- [SRR39764650](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764650)
- [SRR39764651](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764651)
- [SRR39764652](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764652)
- [SRR39764653](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764653)
- [SRR39764654](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764654)
- [SRR39764655](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764655)

### D3. Wastewater metatranscriptomes

Wastewater RNA runs containing unspliced radish cryptic virus 3 in reads or contigs (SRR31712294 and SRR31981930 are two deposits of one experiment, as are SRR31712292 and SRR31981928)

- [ERR13717514](https://www.ebi.ac.uk/ena/browser/view/ERR13717514)
- [SRR33038175](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038175)
- [SRR31981928](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31981928)
- [SRR31712292](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31712292)
- [SRR33038163](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038163)
- [SRR31981930](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31981930)
- [SRR31712294](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31712294)
- [SRR33038032](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038032)
- [SRR33038176](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038176)
- [SRR33038022](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038022)
- [SRR33038040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038040)
- [SRR33038191](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038191)
- [SRR35669907](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35669907)
- [SRR18186876](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18186876)

### D4. IMG/VR virus genomes

Reference genome segments of the rose, radish, eelgrass, onion, and pigeon pea viruses (IMG/VR v4.1 identifiers) (646558454_000001, 646558454_000002, 2700988837_000001, 2700988837_000002, 2700988837_000003, 2757320700_000001, 2974666098_000001, 2700988836_000001, 2700988836_000003)

### D5. Logan assembled contigs

Contigs of public runs, searched for viral splice junctions and coat relatives (Logan contig identifiers) (DRR036950_26668, DRR238820_13223, ERR13584301_18397, SRR3929902_3281, SRR6655828_7383)

### D6. Mosla virus RNA runs

Full-length-cDNA nanopore (DRR818067) and short-read (DRR818056, DRR818057) RNA runs of *Mosla* containing a cryptic virus

- [DRR818067](https://www.ncbi.nlm.nih.gov/sra/?term=DRR818067)
- [DRR818056](https://www.ncbi.nlm.nih.gov/sra/?term=DRR818056)
- [DRR818057](https://www.ncbi.nlm.nih.gov/sra/?term=DRR818057)

## References

1. Bouton et al. 2015, PLoS ONE. “Cauliflower mosaic virus Transcriptome Reveals a Complex Alternative Splicing Pattern.” Plant virus splicing was noted as rare because most plant viruses have RNA genomes replicating in the cytoplasm, whereas pararetrovirus *Cauliflower mosaic virus* produced over thirteen spliced 35S isoforms. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4498817/)
2. Olendraite et al. 2023, Molecular Biology and Evolution. “Identification of RNA Virus–Derived RdRp Sequences in Publicly Available Transcriptomic Data Sets.” A divergent rhabdo-like mononegavirus from *Ambrosia artemisiifolia* transcriptomes required splicing of three introns to form its L/RdRp ORF, splicing being otherwise very rare in RNA viruses. [Link](https://doi.org/10.1093/molbev/msad060)
3. Huang et al. 2025, npj Biofilms and Microbiomes. “Expansion of the plant-parasitic nematode RNA viruses: Unprecedented diversity, intron-bearing viruses, and cross-kingdom evolutionary links.” A clade of yue-like viruses from plant-parasitic nematodes harbored up to 10 introns. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12770441/)
4. Kumar et al. 2017, PLoS ONE. “Molecular characterization of a novel cryptic virus infecting pigeonpea plants.” Sequenced four dsRNAs cloned from symptomless pigeonpea, defining the tripartite *Deltapartitivirus* Arhar cryptic virus-1 plus an unrelated coat-protein-like dsRNA, with similarity to plant genes. [Link](https://doi.org/10.1371/journal.pone.0181829)
5. Zhan et al. 2019, Viruses. “Detection and Characterization of Cucumis melo Cryptic Virus, Cucumis melo Amalgavirus 1, and Melon Necrotic Spot Virus in Cucumis melo.” An 81-nt in-frame deletion (nt 2693–2773) in *Cucumis melo* amalgavirus 1, removing a conserved RdRp motif, was tentatively attributed to replicase-hopping recombination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6356274/)
6. Chiba et al. 2011, PLoS Pathogens. “Widespread Endogenization of Genome Sequences of Non-Retroviral RNA Viruses into Plant Genomes.” Partitivirus coat protein-like sequences were found across plant genomes, with *PCLS5* (closest to Raphanus sativus cryptic virus 1) detected by genomic PCR in radish and *Brassica*. [Link](https://doi.org/10.1371/journal.ppat.1002146)
7. Krupovic et al. 2015, Biology Direct. “Plant viruses of the Amalgaviridae family evolved via recombination between viruses with double-stranded and negative-strand RNA genomes.” Amalgavirus capsid protein homologs occurred in *Populus*, *Medicago*, and *Theobroma* genomes, one beside a truncated BBLV-like RdRp, suggesting occasional integration into host DNA. [Link](https://doi.org/10.1186/s13062-015-0047-8)
8. Chen et al. 1994, Virology. “cDNA-Derived Hypovirus RNA in Transformed Chestnut Blight Fungus Is Spliced and Trimmed of Vector Nucleotides.” Hypovirus RNA transcribed from an integrated cDNA in transformed chestnut blight fungus was spliced and trimmed of vector nucleotides. [Link](https://doi.org/10.1006/viro.1994.1360)
9. Nibert et al. 2016, Virology. “A +1 ribosomal frameshifting motif prevalent among plant amalgaviruses.” Plant amalgavirus sequences from 12 plant species suggested the RdRp is made as an ORF1+2 fusion via +1 ribosomal frameshifting at a conserved UUU_CGN motif, with solanaceous variants. [Link](https://doi.org/10.1016/j.virol.2016.07.002)
10. Chameettachal et al. 2021, Nucleic Acids Research. “A purine loop and the primer binding site are critical for the selective encapsidation of mouse mammary tumor virus genomic RNA by Pr77Gag.” The Gag protein of mouse mammary tumor virus specifically bound unspliced viral RNA, because spliced RNA could not adopt the stem-loop that displayed a packaging signal. [Link](https://doi.org/10.1093/nar/gkab223)
11. Chang et al. 2013, PLoS ONE. “BARE Retrotransposons Are Translated and Replicated via Distinct RNA Pools.” The plant retrotransposon *BARE* made capped, polyadenylated mRNAs (one spliced to encode only its particle protein) and separate transcripts without cap or tail that were destined for packaging. [Link](https://doi.org/10.1371/journal.pone.0072270)
12. Mudiyanselage et al. 2022, PLoS Pathogens. “A remodeled RNA polymerase II complex catalyzing viroid RNA-templated transcription.” In a reconstituted in vitro system, RNA polymerase II accepted the minus strand of a plant viroid as a template and generated plus-strand RNAs. [Link](https://doi.org/10.1371/journal.ppat.1010850)
13. Wang et al. 2015, The Plant Cell. “A Land Plant-Specific Transcription Factor Directly Enhances Transcription of a Pathogenic Noncoding RNA Template by DNA-Dependent RNA Polymerase II.” The *Nicotiana benthamiana* transcription factor TFIIIA-7ZF enhanced replication of potato spindle tuber viroid in plants and transcription of its RNA by polymerase II in vitro. [Link](https://doi.org/10.1105/tpc.16.00100)

## Related conjectures

- [85. RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing](../../03-splicing/085-host-exons-on-viral-rna/conjecture.md)
- [138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome](../../06-mobile-dna/138-candidate-intron-in-viral-rna/conjecture.md)
- [213. Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs](../../03-splicing/213-viral-ribozymes-and-host-rna/conjecture.md)
- [150. Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons](../../03-splicing/150-group-i-intron-like-elements-outside-ribosomal/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/100

---
id: 44
title: "Long zinc-finger arrays in some giant viruses may direct fused nucleases to specific DNA sequences"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Eukaryotic viruses", "Protists and algae", "DNA/RNA binding", "Protein structure", "DNA-binding and RNA-binding proteins", "Nucleases", "DNA-binding proteins", "DNA viruses", "Molecular evolution", "Virology", "Giant viruses", "Zinc fingers", "Microbes", "Plants and algae", "Proteins", "Evolution", "DNA reads", "Genomes", "Protein databases", "RNA reads", "Structures"]
related: [234, 318, 21, 51]
version: 3
released_at: "2026-12-17T16:19:15Z"
source: "https://conjectures.claude.com/genome-gazing/44"
---

# 44. Long zinc-finger arrays in some giant viruses may direct fused nucleases to specific DNA sequences

## Teaser

At least 247 natural genes, some from giant viruses, fuse zinc fingers to a predicted nuclease, matching the domain layout of early gene-editing enzymes.

## Significance if true

Arrays of Cys2His2 zinc fingers can recognize specific DNA sequences, with each finger binding a few bases. Early gene-editing enzymes called zinc-finger nucleases were built by fusing such arrays to the nuclease domain of a restriction enzyme. If the conjecture is correct, a long array in some giant viruses would likewise direct a fused nuclease to its DNA target. These viruses could then acquire new targets by duplicating or mutating fingers. An enzyme design known mainly from engineered enzymes would also have evolved in nature.

## Summary

Like engineered zinc-finger nucleases [1], the proteins of R2 retrotransposons combine Cys2His2 zinc fingers with a restriction-type nuclease domain, and related retrotransposon clades also pair zinc fingers with this domain [2]. However, R2 proteins have only one to three or possibly four fingers [3][4][5]. Genome and metagenome databases now reveal other such fusions, whose arrays can be much longer. At least 247 genes join about 3–16 fingers, mostly of the Cys2His2 type, to a predicted restriction-type nuclease. Although most of these genes come from metagenomes, some belong to giant viruses and others lie in algal genomes, sometimes within viral insertions. DNA reads and contigs confirm the fusion, and RNA reads from one giant virus cover both the array and the nuclease. The nuclease usually retains its catalytic motif, whereas the fingers vary at the positions that normally contact DNA. In giant viruses, the array may thus direct the nuclease to a specific DNA target that changes as the fingers evolve (Fig. 1a).

![An R2 retrotransposon joins one to three zinc fingers to a nuclease, whereas a giant-virus gene joins a longer array to a predicted nuclease that may be directed to a specific DNA target, or to a new one when fingers mutate, above bar charts showing giant-virus markers on 27% of contigs with a fusion against 3% of controls and faster change at DNA-contact positions than at other variable finger positions.](figures/figure.svg)

**Fig. 1.** Long zinc-finger arrays in some giant viruses may direct a predicted nuclease to specific DNA sequences. (a) R2 retrotransposons join 1–3 fingers (Zn, ovals) to a nuclease (gray) that cuts DNA (scissors), whereas at least 247 mostly metagenomic genes fuse about 3–16 fingers to a predicted nuclease. Dashes mark proposals and slashes mark omitted domains. Finger mutations could change the target, but binding and cutting are untested, and binding-site searches did not support targeting. (b) Genes typical of giant viruses (markers) occur on 13 of 48 contigs with a fused gene and 12 of 413 controls matched for sequencing run, length, and GC content. Markers are no more frequent with fused genes than with unfused nuclease homologs (not plotted). (c) Across 17 gene pairs, the ratio of amino acid-changing to silent substitution rates (dN/dS) is 0.41 at finger sites that normally contact DNA and 0.24 at other variable finger sites. This excess, also seen in ordinary duplicated zinc-finger arrays, could reflect changing targets or weaker constraint.

## Outcome

_None._

## Evidence

### E1. Genome and metagenome databases contain at least 247 genes, some from giant viruses, that fuse a zinc-finger array to a predicted nuclease.

Homology searches recovered genes that encode an array of about 3–16 zinc fingers, mostly of the Cys2His2 type, followed by the predicted nuclease domain. In one gene lineage the array joins the nuclease directly, whereas in another a four-cysteine zinc module lies between them (Fig. 2a); repeated four-cysteine zinc ribbons on giant-virus Vsr-like nucleases were suggested to bind DNA [6]. Although some of these fused genes belong to named giant viruses, such as Emiliania huxleyi virus, most come from metagenomes. Metagenomic contigs of unknown source were therefore searched for marker genes typical of giant viruses. These markers were nine times as frequent on contigs with a fused gene (13 of 48) as on control contigs (12 of 413; Figs. 1b, 2b), or about eight times as frequent among the 45 that had matched controls (10 of 45). However, the markers were no more frequent than on contigs with an unfused homolog of the nuclease. Comparisons among the fused genes further showed that their two parts evolve differently. The nuclease retains its catalytic motif in 86–98% of fused genes, depending on the dataset, compared with 99.5% in one set of unfused homologs. The fingers, by contrast, vary at the positions that normally contact DNA, and across 17 gene pairs these positions changed faster than other variable finger positions (dN/dS 0.41 versus 0.24; Fig. 1c). This excess variation could reflect either changing targets or weaker constraint.

![Two gene maps join about 3–16 zinc fingers to a predicted nuclease, directly or through a four-cysteine zinc module, and columns show giant-virus markers on 13 of 48 contigs with a fused gene, nine times the share in controls (12 of 413) but no higher than with an unfused homolog of the nuclease.](figures/ev-census-chart.svg)

**Fig. 2.** At least 247 genes, some from giant viruses, fuse zinc fingers to a predicted nuclease. (a) The fingers join the nuclease directly in one gene lineage and through a four-cysteine zinc module in another. (b) In a separate metagenome search, giant-virus markers lay on 27% of fused-gene contigs (13 of 48) and 3% of control contigs (12 of 413), which were matched for sequencing run, length, and GC content. However, markers were no more frequent on fused-gene contigs than on contigs with an unfused nuclease homolog (not plotted).

**Limitations.** Fusion alone does not establish targeting, because the nuclease itself could set the cut site. A replication search for the fingers’ predicted DNA sites found matches for only 1 of 91 arrays, about chance level.

- **Data:** GTDB; IMG/VR v4.1; NCBI RefSeq viral genomes
- **Inputs:** Proteins came from public genome and metagenome assemblies, including GTDB and IMG/VR v4.1. Array lengths and source genomes were also surveyed in 19,641 RefSeq viral records and 3,414 recent NCBI viral assemblies. The queries were A0A836CIF6 (from the alga *Tribonema minus*) and A0A522AIN9 (a homolog with possibly zinc-binding EsV-1-7 repeats in place of fingers). Viral fusions include the five-finger protein AEO97622.1 of Emiliania huxleyi virus 84.
- **Method:** Nuclease domains were identified with jackhmmer (four iterations, E-value 1e-5, top 500 hits per database). The 247 genes were required to encode three or more fingers closely followed by a domain with the catalytic motif (E-x-D-E-x-x-H). Motif retention was scored separately, in five gene sets under different rules. The 48 contigs (Logan, at least 10 kb, one per cluster) and the 97 clusters with models came from a third search, which found 885 fused proteins with three or more fingers, not from the 247 genes or the census of 585. Markers were Pfam families. All 13 marked contigs carry a major capsid gene (10, against 1 control) or the late transcription factor VLTF3 (3). Leaving out two marker families that smaller viruses also encode (a packaging ATPase and a D5 helicase) keeps all 13 and cuts the controls to 3 of 413. Control contigs were matched for sequencing run, length, and GC content. A custom program computed dN/dS, with finger positions −1, +2, +3, and +6 taken as DNA contacts. Binding sites were predicted from the canonical zinc-finger recognition code and sought in Emiliania huxleyi virus genomes and at the position of the fused gene in related contigs that lack it, with codon-shuffled DNA or scrambled finger orders as controls. A literature search for similar fusions covered human ZNF451, which joins 11 predicted fingers to a potential nuclease of another fold [7]. It also covered phage homing nucleases whose repeats of other finger types were suggested to set and diversify the target or to regulate cleavage [8].
- **Outputs:** Finger count, junction, catalytic motif, and source taxon were recorded per gene, and dN/dS was recorded per class of positions.

### E2. Raw DNA reads from one alga and contigs from other sources confirm that the finger array and the nuclease belong to a single gene.

Because merged gene models or chimeric assembly can mimic a fusion, the junction between the last finger and the nuclease domain was sought in raw reads from *Tribonema minus*, an alga known to carry integrated giant-virus DNA [9], within which some fused genes lie. The fusion was confirmed in all six genes examined, including four with long arrays (seven or eight fingers). Each junction was crossed by 132–186 Illumina reads, about as many as covered comparable sites inside the array or nuclease (127–223 reads; Fig. 3a). Longer PacBio reads agreed, as 130 of the 132 that matched near a junction ran from the array to beyond the catalytic motif. Contigs from other sequencing runs spanned the junctions of further genes, including four in a second alga, *Klebsormidium nitens*. Among the 247 mostly metagenomic fused genes, 120 had a junction that recurred in two or more sequencing studies. In the Logan contig collection, junctions recurred about as often as control sequences from the array or nuclease. Moreover, when a contig extended upstream from the nuclease of a fused gene, it almost always continued into the finger array (203 of 204 contigs; Fig. 3b). Together, the reads and contigs largely exclude an artifact of gene prediction or assembly.

![Under gene maps, a range plot shows 132–186 algal reads across the finger–nuclease junction against 127–223 at control sites, and bars show 203 of 204 contigs continuing from the nuclease into the gene’s finger array.](figures/ev-joint-chart.svg)

**Fig. 3.** Reads and contigs place the zinc-finger array and predicted nuclease in one gene. (a) In six genes from the alga *Tribonema minus*, 132–186 Illumina reads cross each junction between the last finger and the nuclease, whereas 127–223 cover control sites inside the array or nuclease. Bars show these ranges. (b) Of 204 contigs from other sources that extend upstream from the nuclease of a fused gene, 203 continue into that gene’s array and 1 continues elsewhere. Dashed outlines mark the nuclease as predicted.

**Limitations.** The *Tribonema minus* fused genes could be contaminants despite host-like coverage, because reads and assembly came from one project. In the alga *Tetrabaena socialis*, both junction contigs narrowly failed to span the last finger through the catalytic motif.

- **Data:** NCBI genome assemblies; Sequence Read Archive; Logan SRA contigs
- **Inputs:** The *T. minus* data were assembly GCA_017506865.1, Illumina run SRR14114641 and the first 1.2 million PacBio reads of SRR14114640. Other algal data came from *K. nitens* assembly GCA_000708835.1; the *Klebsormidium* runs of studies DRP003783 (the assembly’s project), SRP228315, and SRP119222; and *T. socialis* (assembly GCA_002891735.1 and project PRJNA393411). The 247 fused genes were sought in Logan v1.2 contigs of public SRA runs and in contigs assembled from runs dated 2026.
- **Method:** Exact 40-mers centered on each junction were counted in Illumina reads, and a custom program located junction 31-mers in contigs, with array, nuclease, and mock-junction sequences as controls. PacBio reads were aligned with blastn (E-value 1e-20). A contig was counted as spanning if it matched in one uninterrupted frame with at least 90% identity. Upstream continuation was examined for 115 clusters of related genes, in contigs that contained the first 100 nucleotides of the nuclease and 60 nucleotides upstream. The spanning, continuation, and recurrence tests were specified in advance, but recurrence was scored with exploratory parameters (exact 31-mers in place of 120 nucleotides at 95% identity).
- **Outputs:** Read counts and the SRA studies containing the junction were recorded per gene. Contigs that continued into the array or elsewhere were counted per cluster.

### E3. Predicted structures show that all 24 confidently modeled nuclease domains match the PD-(D/E)xK fold of many restriction enzymes.

Among 97 ESM Atlas models of fused proteins with three or more fingers, 24 had a confidently predicted nuclease domain. Each of these domains was more similar to PD-(D/E)xK nucleases than to any of 375 unrelated structures (Fig. 4). The similarity extended in part to the active site: in every domain, the Glu and Asp of the catalytic motif aligned with the active-site residues of at least 6 of 12 reference nucleases. However, this alignment held for the best-scoring reference in only half of the domains, and an acidic residue replaced the Lys (K) typical of the fold. An AlphaFold model of a protein with only two fingers, from the alga *Tribonema minus*, was also examined. Its nuclease domain, predicted with moderate confidence, matched two PD-(D/E)xK structures: a homolog without Cys2His2 fingers (TM-score 0.66) and the repair endonuclease Vsr (0.53; Fig. 5). By comparison, 300 *E. coli* control proteins scored at most 0.49, so the matches point to the same fold in the two-finger protein.

![The predicted nuclease domain of a fused zinc-finger protein is compared with two sets of structures, and bars show that all 24 confidently modeled domains are closest to PD-(D/E)xK nucleases and none to 375 unrelated control structures.](figures/ev-models-chart.svg)

**Fig. 4.** Predicted nuclease domains match the PD-(D/E)xK fold of many restriction enzymes. Among 97 ESM Atlas models of proteins that join three or more zinc fingers to a predicted nuclease, 24 have a confidently modeled nuclease domain, defined by a mean prediction confidence (pLDDT) of at least 70. These domains were compared with PD-(D/E)xK nucleases and, as a control, with 375 unrelated structures (left). The bars (right) count the domains by closest structural match, which was a PD-(D/E)xK nuclease for all 24 and an unrelated structure for none.

![A predicted nuclease domain from Tribonema minus and the solved E. coli repair endonuclease Vsr are superposed, showing similar folds with a TM-score of 0.53.](figures/ev-fold-structure.svg)

**Fig. 5.** A two-finger protein’s predicted nuclease domain resembles the repair endonuclease Vsr. The *Tribonema minus* model (orange, AlphaFold DB A0A836CIF6, residues 97–251, mean pLDDT 69) is superposed on *E. coli* Vsr (gray, PDB 1CW0 chain A). They align over 121 residues, with TM-scores of 0.53 by the model’s 155 residues and 0.53 by the reference’s 155. Unaligned parts are pale. This domain is not among the 24 confidently predicted ones, and residues 75–251 score 0.48 by the model’s length.

**Limitations.** A predicted fold alone does not establish DNA cutting or targeting. Most nuclease domains were modeled with low confidence and could fold differently, although 70 of these 73 also matched PD-(D/E)xK nucleases best.

- **Data:** AlphaFold DB; ESM Atlas; Protein Data Bank
- **Inputs:** ESM Atlas provided one model for each of 97 clusters of related genes. AlphaFold DB provided A0A836CIF6 (*T. minus*, residues 75–251), A0A522AIN9 (homolog without Cys2His2 fingers, residues 166–335), A0A1Y1IQ52 (*Klebsormidium nitens*), A0A1Y1IQK8, A0A812UBM2, and the 300 *E. coli* models. The Vsr crystal structure was 1CW0.
- **Method:** A domain was counted as confidently modeled if its mean pLDDT was at least 70. These domains were compared with PD-(D/E)xK structures and 375 unrelated structures (225 shorter than the references and 150 chosen post hoc). Catalytic residues were counted as aligned if they lay within 3.5 Å after superposition. The domain of the two-finger model was superposed on its comparators with TM-align and US-align. The path of DNA was estimated by superposing the last finger of two directly joined proteins (one and two fingers) on 45 solved finger–DNA pairs.
- **Outputs:** A TM-score was recorded per structure pair, and the positions and confidence of the catalytic-motif residues were recorded per model.

### E4. RNA-seq reads cover a seven-finger fused gene in one giant virus but do not show expression of long arrays in the algae examined.

To test whether the array and the nuclease are expressed as one mRNA, public RNA data were searched for transcripts across the junction between them. Unstranded RNA-seq during infection with Emiliania huxleyi virus 99B1 yielded reads from the array, junction, and nuclease of a seven-finger viral gene. In two strand-specific datasets, most reads over this gene were in the sense orientation (2,848 of 3,033 small-RNA reads and 176 of 202 RNA-seq reads), and these sense reads covered every finger as well as the nuclease. In four algae, by contrast, RNA was detected for 49 of 78 random control genes but not across the junction of any of 17 fused genes. In *Tribonema minus*, however, genes beside the fused genes were nearly as silent (RNA for 5 of 124, compared with 44 of 121 host genes), so this silence may reflect the inserted DNA as a whole. In two further species, the brown algae *Macrocystis pyrifera* (kelp) and *Scytosiphon promiscuus*, the RNA over a six-finger fused gene was mostly antisense. Sense reads predominated only in some kelp runs (5 of 24), and even these runs do not show expression of a long array, because splicing had removed the start codon and all six fingers.

**Limitations.** Short reads cannot span the viral gene, so evidence for a full-length mRNA is incomplete. Reads across the array–nuclease junction were less often sense than the 80% expected (78% and 69% in two datasets).

- **Data:** SRA RNA-seq runs; Logan SRA contigs; Libraries filed as RNA (D4)
- **Inputs:** The viral gene (FN429076.1, 154237–155490) was sought in unstranded RNA-seq runs SRR13838955–SRR13838960 and in strand-specific small-RNA runs SRR13805837–SRR13805842 (virus 99B1) and RNA-seq runs DRR807703–DRR807708 (virus strain unverified). The four algae, all with reliable RNA controls, were *Tribonema minus*, *Klebsormidium nitens* and two *Symbiodinium* species. Brown algal data comprised contigs of 138 RNA runs and strand-specific runs from kelp (24) and *S. promiscuus* (22). The test of three genera used 253 *Klebsormidium* runs, *Tetrabaena socialis* run SRR6260814, *T. minus* study SRP684945 and runs SRR13708678 and SRR29150326, and *Tribonema gayanum* run SRR7470091. Other libraries examined were SRP520854, ERP137753 and SRP680628.
- **Method:** Proteins were aligned to the contigs of each run, and a custom program searched for junction k-mers. A spanning transcript had to run in one frame from the last finger through the catalytic motif with at least 90% identity. Junction reads had to cover 20 nucleotides on each side, and strand was assigned relative to the open reading frame. The algal test, which required spanning transcripts in at least two of the three genera, was specified in advance.
- **Outputs:** Spanning contigs and junction reads were recorded per RNA run, and the predominant strand was recorded per strand-specific run.

## Validation

_None._

## Follow-ups

*If long zinc-finger arrays in some giant viruses direct a nuclease to specific DNA sequences…*

### Q1. Do giant viruses aim these nucleases at rival viruses that infect the same cell?

Viruses sharing a cell may compete through direct attack as well as faster replication. Among viruses of the alga *Emiliania huxleyi*, some of which encode these predicted nucleases, a faster strain outcompeted a slower one [10] in culture. Yet a single array-directed cut might disable even a fast rival, much as a nuclease of bacteriophage ΦPA3 blocks assembly of a coinfecting phage [11]. An answer could show whether such attacks, retargeted as fingers evolve, help keep viral populations diverse.

### Q2. Do long zinc-finger arrays read a target gene codon by codon, ignoring silent mutations?

Recognizing what a gene encodes, not its exact sequence, would make a nuclease hard to evade. One *Bacillus* phage nuclease, whose fold the giant virus nucleases may share, tolerates most single-base changes [12] in its long target. Fingers that each contact about three bases [13], as in the mouse protein Zif268, could align with codons and focus such tolerance on third positions, where most silent mutations fall. Finding this periodicity might show that long arrays evolved to tolerate mutations rather than add precision.

## Data sources

### D1. Algal genome assemblies

Genomes of *Tribonema minus*, *Klebsormidium nitens*, and *Tetrabaena socialis*

- [GCA_017506865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017506865.1/)
- [GCA_000708835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000708835.1/)
- [GCA_002891735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002891735.1/)

### D2. Tribonema minus runs

Illumina and PacBio DNA reads and RNA-seq runs of *Tribonema minus*

- [PRJNA692219](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA692219)
- [SRR14114641](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14114641)
- [SRR14114640](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14114640)
- [SRP684945](https://www.ncbi.nlm.nih.gov/sra/?term=SRP684945)
- [SRR13708678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13708678)
- [SRR29150326](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29150326)

### D3. Other algal runs

DNA and RNA runs of *Klebsormidium*, *Tetrabaena socialis*, and *Tribonema gayanum*

- [DRP003783](https://www.ncbi.nlm.nih.gov/sra/?term=DRP003783)
- [SRP228315](https://www.ncbi.nlm.nih.gov/sra/?term=SRP228315)
- [SRP119222](https://www.ncbi.nlm.nih.gov/sra/?term=SRP119222)
- [PRJNA393411](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA393411)
- [SRR6260811](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6260811)
- [SRR6260812](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6260812)
- [SRR6260813](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6260813)
- [SRR6260814](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6260814)
- [SRR7470091](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7470091)

### D4. Libraries filed as RNA

Libraries filed as metatranscriptomic or RNA-seq, containing spanning contigs of three gene clusters

- [SRP520854](https://www.ncbi.nlm.nih.gov/sra/?term=SRP520854)
- [ERP137753](https://www.ncbi.nlm.nih.gov/sra/?term=ERP137753)
- [SRP680628](https://www.ncbi.nlm.nih.gov/sra/?term=SRP680628)

### D5. Proteins and structures

Named fused proteins, fingerless homologs, giant-virus member, and nuclease crystal structures

- [A0A836CIF6](https://www.uniprot.org/uniprotkb/A0A836CIF6)
- [A0A522AIN9](https://www.uniprot.org/uniprotkb/A0A522AIN9)
- [A0A1Y1IQ52](https://www.uniprot.org/uniprotkb/A0A1Y1IQ52)
- [A0A5C6QR57](https://www.uniprot.org/uniprotkb/A0A5C6QR57)
- [A0A812UBM2](https://www.uniprot.org/uniprotkb/A0A812UBM2)
- [KAG5187197.1](https://www.ncbi.nlm.nih.gov/protein/KAG5187197.1)
- [KAG5184100.1](https://www.ncbi.nlm.nih.gov/protein/KAG5184100.1)
- [GAQ90268.1](https://www.ncbi.nlm.nih.gov/protein/GAQ90268.1)
- [PNH02410.1](https://www.ncbi.nlm.nih.gov/protein/PNH02410.1)
- [AEO97622.1](https://www.ncbi.nlm.nih.gov/protein/AEO97622.1)
- [3HRL](https://www.rcsb.org/structure/3HRL)
- [1CW0](https://www.rcsb.org/structure/1CW0)

### D6. Virus and contig catalogs

IMG/VR v4.1, Logan contigs v1.2, and a metagenomic bin carrying eight related nuclease genes that lack Cys2His2 arrays

- [GCA_027485595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027485595.1/)

## References

1. Kim et al. 1996, Proceedings of the National Academy of Sciences. “Hybrid restriction enzymes: zinc finger fusions to Fok I cleavage domain.” Fusing zinc finger proteins to the Fok I cleavage domain created active hybrid nucleases that cleaved DNA sequence-specifically near predetermined sites. [Link](https://doi.org/10.1073/pnas.93.3.1156)
2. Mahbub et al. 2017, Mobile DNA. “Globular domain structure and function of restriction-like-endonuclease LINEs: similarities to eukaryotic splicing factor Prp8.” The early-branching LINEs, of which R2 is a well-studied example, encode a single protein with N-terminal zinc finger and Myb motifs, a reverse transcriptase and a type II restriction-like endonuclease. [Link](https://doi.org/10.1186/s13100-017-0097-9)
3. Wilkinson et al. 2023, Science. “Structure of the R2 non-LTR retrotransposon initiating target-primed reverse transcription.” The cryo-EM structure of *Bombyx mori* R2 showed N-terminal C2H2 zinc finger and Myb domains, and a CCHC zinc finger preceding the C-terminal restriction-like endonuclease; R2-A elements carry three N-terminal fingers. [Link](https://doi.org/10.1126/science.adg7883)
4. Thawani et al. 2025, Science Advances. “Structures of vertebrate R2 retrotransposon complexes during target-primed reverse transcription and after second-strand nicking.” Cryo-EM of zebrafinch and turtle A-clade R2 proteins showed three N-terminal zinc fingers, with ZnF3 and ZnF2 co-folding, each recognizing nucleic acids distinctly. [Link](https://doi.org/10.1126/sciadv.adu5533)
5. Hassan et al. 2026, Genome Biology. “Lineage-specific evolution, structural diversity, and activity of R2 retrotransposons in animals.” The study surveyed R2 retrotransposons across animals and found diverse N-terminal DNA-recognition domain architectures, not consistently matching current clade classification configurations. [Link](https://doi.org/10.1186/s13059-026-04073-3)
6. Mirzakhanyan & Gershon 2020, Journal of Virology. “Structure-Based Deep Mining Reveals First-Time Annotations for 46 Percent of the Dark Annotation Space of the 9,671-Member Superproteome of the Nucleocytoplasmic Large DNA Viruses.” [Link](https://doi.org/10.1128/JVI.00854-20)
7. Matelska et al. 2017, Nucleic Acids Research. “Comprehensive classification of the PIN domain-like superfamily.” The study classified the PIN domain-like nuclease superfamily into five structural groups and 70 clusters, identifying new families and analyzing their domain architectures. [Link](https://doi.org/10.1093/nar/gkx494)
8. Barth et al. 2023, NAR Genomics and Bioinformatics. “Nuclease genes occupy boundaries of genetic exchange between bacteriophages.” Phage T5orf172 homing endonucleases mostly carried CapR, DUF723, or DUF4397 modules, all treated as related, often repeated Zn-finger DNA-binding domains. [Link](https://doi.org/10.1093/nargab/lqad076)
9. Denoeud et al. 2024, Cell. “Evolutionary genomics of the emergence of brown algae as key components of coastal ecosystems.” Genomes of brown algae and sister taxa carried integrated giant-virus proviruses, including in the xanthophyte *Tribonema minus*, whose viral sequences formed a proposed new genus close to *Phaeovirus*. [Link](https://doi.org/10.1016/j.cell.2024.10.049)
10. Nissimov et al. 2015, Environmental Microbiology. “Intragenus competition between coccolithoviruses: an insight on how a select few can come to dominate many.” In mixed infections of *Emiliania huxleyi*, the virus EhV-207, which had a shorter lytic cycle and greater production potential, quickly outcompeted its relative EhV-86. [Link](https://doi.org/10.1111/1462-2920.12902)
11. Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” A homing endonuclease of bacteriophage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented assembly of its progeny. [Link](https://doi.org/10.1126/science.adl1356)
12. Taylor et al. 2011, Nucleic Acids Research. “Activity, specificity and structure of I-Bth0305I: a representative of a new homing endonuclease family.” A *Bacillus thuringiensis* phage homing endonuclease with a Vsr-like fold covered about 60 base pairs of *recA*, and single base-pair substitutions seldom reduced cleavage significantly. [Link](https://doi.org/10.1093/nar/gkr669)
13. Pavletich and Pabo 1991, Science. “Zinc Finger-DNA Recognition: Crystal Structure of a Zif268-DNA Complex at 2.1 Å.” In a crystal structure, each of three zinc fingers from the mouse protein Zif268 made its primary DNA contacts within three base pairs. [Link](https://doi.org/10.1126/science.2028256)

## Related conjectures

- [234. Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes](../../02-gene-editors/234-two-armed-zinc-finger-nucleases/conjecture.md)
- [318. A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers](../../02-gene-editors/318-algal-gene-resembling-a-base-editor/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Long zinc-finger arrays in some giant viruses may direct fused nucleases to specific DNA sequences (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/44

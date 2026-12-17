---
id: 256
title: "A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Invertebrates", "Code and translation", "DNA/RNA binding", "Organelles and symbiosis", "Genetic code and translation", "DNA-binding and RNA-binding proteins", "Frameshifting", "Repeat proteins", "Mitochondria", "Insects", "Mitochondrial translation", "Molecular evolution", "OPR-like repeat proteins", "Ribosomal frameshifting", "Gene copy number", "Animals", "Genes and RNA", "Evolution", "Proteins", "Genomes", "RNA reads", "DNA reads", "Mass spectra"]
related: [121, 30, 224, 67]
version: 1
released_at: "2026-12-17T16:21:32Z"
source: "https://conjectures.claude.com/genome-gazing/256"
---

# 256. A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations

## Teaser

Mealybug species with more mitochondrial frameshift mutations generally have more *T3ef* genes, which encode repeats like those of algal RNA-binding proteins.

## Significance if true

A frameshift mutation normally inactivates a gene, because ribosomes read all later codons out of frame. Yet many mealybugs, a group of scale insects, tolerate multiple such mutations in their mitochondrial genes. If the conjecture is correct, a family of nuclear-encoded proteins called T3ef would help mitochondrial ribosomes in these insects shift back into frame. The mutated genes would then yield full-length proteins without repair of the DNA or mRNA. One genome could thus help set the reading frame of genes in another.

## Summary

Four mitochondrial genes of the citrus mealybug were recently found to contain frameshift mutations (frame breaks) that persist in their mRNAs [1]. Factors that help mitochondria overcome such breaks have been reported in a yeast mutant [2] and proposed in the protist *Perkinsus* [3][4]. A survey of scale insect genomes now points to a candidate factor in mealybugs, the previously described *T3ef* gene family [5], which encodes repeats like those of algal RNA-binding proteins. Among scale insects examined in the same way, all 22 species with three or more *T3ef* genes had multiple breaks, compared with only 2 of 91 samples without the family. Species with more of these genes also tended to have more breaks. Published mass spectrometry data [1] further show that the citrus mealybug produces nearly all of its predicted T3ef proteins. Together, these findings suggest that T3ef proteins may help ribosomes cross the breaks in mealybug mitochondria (Fig. 1a, c).

![A ribosome normally reads out of frame after a frameshift mutation and makes an inactive protein, whereas in a mealybug nuclear-encoded T3ef proteins may enter the mitochondrion and help the ribosome shift back into frame to make a full-length protein, above bars showing multiple mitochondrial frameshifts in all 22 scale insect species with three or more T3ef genes against 2 of 91 samples with none, and only 4.09% of RNA reads corrected at short homopolymer runs against 3.51% expected.](figures/figure.svg)

**Fig. 1.** Nuclear-encoded T3ef proteins may help mealybug mitochondrial ribosomes cross frameshift mutations. Dashes mark proposed or expected features. (a) An insertion (+) typically shifts ribosomes out of frame (boxes mark codons; digits mark original codon positions). In the citrus mealybug, where mass spectrometry detected 32 of 33 predicted T3ef proteins, these proteins may enter mitochondria and help ribosomes regain the frame. (b) Among scale insects, multiple frameshifts occur in the mitochondrial DNA (mtDNA) of all 22 species with at least three *T3ef* genes, compared with 2 of 91 control samples lacking these genes. This association largely reflects one evolutionary event. (c) At frameshifts in U/A homopolymer runs of up to nine nucleotides, 95.91% of citrus mealybug RNA reads keep the frameshift, whereas 4.09% are corrected by a change in run length that restores the frame. The corrected share is near the 3.51% expected by chance from length variation in runs without frameshifts, although longer runs may be corrected more often.

## Outcome

_None._

## Evidence

### E1. RNA reads from five mealybug species show that mitochondrial frame breaks in shorter homopolymer runs remain largely uncorrected in the mRNA.

Alignment to intact homologs revealed 18–25 frameshift mutations (frame breaks) in the mitochondrial genes of the citrus mealybug (*Planococcus citri*), depending on the method. The preprint of a recent study [1] reports breaks in four genes of this species and lists ribosomal frameshifting and transcriptional slippage among possible explanations. In this and eight other species, four of every five breaks lay in a homopolymer run of at least six U or A nucleotides, extending a report [1] of several *P. citri* breaks at A or T runs. Raw DNA reads from 11 further species supported 51 of 54 breaks in such runs, which argues against assembly errors. Even so, two mechanisms could spare ribosomes from crossing the breaks. First, the mRNA could be corrected by a change in run length that restores the frame. At runs of up to nine nucleotides, however, such changes appeared in only 4.09% of *P. citri* long RNA reads (Iso-Seq), close to the 3.51% expected from length variation in unbroken runs (Fig. 2). In four other species, nearly all RNA reads likewise contained the breaks in runs of up to ten nucleotides. Second, a separate polypeptide could begin at a known start codon downstream, leaving the intervening codons untranslated and free to evolve. Yet at 20 break sites, these codons retained 93% of the usual constraint on protein sequence (95% interval 76–106%). These results argue against mRNA correction at the shorter runs and against separate polypeptides of this kind.

![With drawings of an uncorrected and a corrected mRNA, bars show about 96% of citrus mealybug reads uncorrected and 4.09% corrected, close to the 3.51% expected from unbroken runs, while nearly all reads are also uncorrected in four other species.](figures/ev-breaks-chart.svg)

**Fig. 2.** Mitochondrial frameshift mutations (frame breaks) in shorter homopolymer runs remain largely uncorrected in mealybug mRNA. The drawings illustrate correction, a change in run length that restores the reading frame. Bars show that about 96% of citrus mealybug (*Planococcus citri*) long RNA reads are uncorrected and 4.09% are corrected at runs of up to nine nucleotides. The control (dashed bar, 3.51%) is the percentage of corrected reads expected from length variation in unbroken runs. In four other mealybug species (bottom), nearly all RNA reads retain the breaks in runs of up to ten nucleotides.

**Limitations.** Ribosomes could cross the breaks without a helper protein, as may occur in chloroplasts [6]. Some breaks need a forward shift in one mealybug stock but backward in another, favoring run-driven slippage over protein-directed shifting.

- **Data:** Mitochondrial genome sequences; Iso-Seq and RNA-seq reads; Genomic sequencing reads
- **Inputs:** For *P. citri*, Iso-Seq reads (SRR36195839 to SRR36195842), short RNA-seq reads (PRJNA1033425), and the mitochondrial genome (OX465514.1, rather than the published sequence that was later attributed to a parasitic wasp [7]). For other mealybugs, mitochondrial sequences of eight species, RNA reads of four, and genomic reads of 11 (PRJNA1129605). For the longest homopolymer runs, RNA reads of hybrids with *P. citri* mitochondria (ERR4352826 to ERR4352849) and, as the control, U runs in nuclear mRNAs (GCF_950023065.1). For *Pseudococcus longispinus*, bacteriome RNA reads (SRR37991605 to SRR37991607) and mass spectra (PXD074041).
- **Method:** Custom frameshift-aware programs aligned each gene to intact homologs, and run lengths were counted in DNA and RNA reads. Protein constraint was measured on the codons between a break and the first possible new start, with randomized codons as the control. This test used 20 of 54 aligned break sites: at 31, the new frame did not contain a start codon before the break in at least one sample, but at 11 of these a possible start followed the break at once, which left no codon to score.
- **Outputs:** Frame breaks per species, run-length distributions in DNA and RNA reads, and the share of usual constraint retained downstream of breaks.

### E2. Genome comparisons link the mitochondrial frame breaks to the nuclear *T3ef* gene family, which tends to be larger in species with more breaks.

The citrus mealybug has 33 *T3ef* genes, whereas many other scale insects have none. Among species examined in the same way for mitochondrial frame breaks (Fig. 1b), all 22 with three or more *T3ef* genes had multiple breaks, compared with only 2 of 91 samples without the family. One of these two samples had 2 candidate breaks and the other had 28 in degenerate gene copies; 12 others of the 91 had a single candidate break, and a few of these calls are unsettled. As predicted, this pattern extended to two root mealybugs, which lie outside the main mealybug lineage. One had 31 *T3ef* genes and 15 breaks, whereas the other (*Rhizoecus amorphophalli*) had neither. A second prediction was that species with more *T3ef* genes would have more breaks. In the 13 species used for this test, gene number and break number indeed rose together (Spearman correlation 0.96), and they did so even after phylogenetic correction (0.93–0.95). Of all 7,319 gene families examined in these species, *T3ef* followed break number most closely. The correlation remained high (0.90) across 31 species with two or more *T3ef* genes, a set that omitted the mealybugs *Trionymus*, *Planococcus minor*, and *Hypogeococcus*. It was lower (0.77) in a different set of 29 species that included *Trionymus*. Together, these associations make T3ef proteins candidates for a role at the breaks.

**Limitations.** Correlation cannot show whether T3ef proteins act at the breaks or aid mitochondrial translation generally. Species are not independent: the *T3ef*–break co-occurrence largely reflects one evolutionary event, on a branch that also gained other genes [5].

- **Data:** Insect genome assemblies; Predicted protein sequences
- **Inputs:** Genomes and predicted proteins of scale insects, including 31 species with two or more *T3ef* genes and 91 samples without the family (16 of them mealybugs). The assemblies included GCF_950023065.1 (*P. citri*), GCA_959613365.1, GCA_052327235.1, GCA_900064475.1, GCA_900060175.1, GCA_900065295.1, GCA_033439095.1, GCA_038380155.1, and GCA_018107765.1. Species with intact mitochondrial genes included *Maconellicoccus hirsutus* (GCA_003261595.1, GCA_900064465.1), in which the family had not been detected [5].
- **Method:** Two independent custom programs identified T3ef repeats. To count breaks, the main mitochondrial sequence of each species was aligned to intact homologs, allowing for frameshifts. Gene and break numbers were compared by Spearman correlation (with breaks scaled to the codons read in the sets of 31 and 17 species, unscaled in the sets of 13 and 29) and, for phylogenetic correction, by the correlation of phylogenetic contrasts. Gene families were ranked by their correlation with break number. Predictions for the two root mealybugs and the 13 test species were specified in advance, with rough counts known for 2 of the 13. The 31-species test was specified after most of its counts were known, and the phylogenetic correction and the *Trionymus* recount, which found at least six breaks in place of two, were post hoc.
- **Outputs:** Numbers of *T3ef* genes and frame breaks per species, and correlations and gene family ranks per species set.

### E3. Published mass spectrometry data show that the citrus mealybug produces nearly all of its predicted T3ef proteins.

The preprint of a recent study [1] reports the proteins detected by mass spectrometry in a mitochondrial fraction of the citrus mealybug. On reanalysis, those annotated as uncharacterized proved to include 32 of the insect’s 33 predicted T3ef proteins (Fig. 1a), each identified by 5–36 unique peptides.

**Limitations.** Detection alone does not show that T3ef proteins enter mitochondria or act at frame breaks. The mitochondrial fraction was impure, with twice as many spectra per residue from cytosolic ribosomal proteins as from T3ef.

- **Data:** Preprint supplementary peptide table; Genome protein annotations
- **Inputs:** The supplementary peptide table of the bioRxiv preprint by Warren et al. (doi 10.1101/2025.11.12.688142), and the 33 T3ef proteins annotated in *P. citri* assembly GCF_950023065.1. For mRNA levels, *P. citri* RNA-seq reads of the symbiont-housing organ (SRR34956229 to SRR34956232, SRR34956240), gut (SRR34956234 to SRR34956238) and remaining body (SRR34956225 to SRR34956228, SRR34956239). For the classifier, Swiss-Prot proteins.
- **Method:** The table was searched for *T3ef* gene identifiers and for peptides from the four broken mitochondrial genes. T3ef proteins were compared with cytosolic ribosomal proteins by spectra per residue. mRNA levels were counted in the RNA-seq reads from 31-nucleotide words unique to each gene and normalized on about 500 random nuclear genes. The classifier scored the first 60 residues of each protein. It was trained on Swiss-Prot animal proteins other than those of insects, and on held-out insect proteins it passed 95% of mitochondrial proteins at a threshold that passed 5% of others. The tests of mRNA levels and import signals were specified in advance.
- **Outputs:** Unique peptides per T3ef protein, and peptides and spectra from the broken mitochondrial genes.

### E4. Sequence-based predictions place possible RNA binding sites for a few T3ef proteins just downstream of frame breaks.

T3ef proteins contain arrays of repeats similar to the octotricopeptide repeats [8] through which algal regulators bind RNA. The arrays could bind the mRNA just downstream of a break, much as frameshift-stimulating proteins bind downstream of a viral slippery sequence [9]. Because each algal repeat is thought to recognize about one nucleotide, the RNA targets of the arrays were predicted with a code that assigns one nucleotide to each repeat. This code was fitted to the known breaks of nine training species and then tested in other species. In five held-out species, 9 of 53 arrays had their best-matching RNA site just downstream of a break, compared with about 1 expected by chance (Fig. 3). This excess recurred in 11 further species (6 of 122 arrays, compared with 0.74 expected). When not limited to their best match, the arrays of these 11 species, in their natural (forward) repeat order, gave 10 array–site pairs (counted once per lineage of related arrays) downstream of breaks, compared with 1 in reversed order (backward control). In the shuffled control, 200 repeat shuffles that preserved relatedness among arrays gave a mean of 1.7 pairs and never more than 5 (*P* = 0.005). However, all nine matches in the held-out species came from arrays with close homologs in the training species, whereas the 17 arrays without such homologs gave none (Fig. 3). Likewise, 7 of the 10 pairs in the 11 further species were already known from other species. The excess over chance thus rests mainly on a few array–site pairs that recur across species.

![Under a T3ef repeat array on its predicted mRNA site 2–11 nucleotides downstream of a frame break, bars show 9 arrays against about 1 expected by chance in five held-out species, 6 against 0.74 in 11 further species, and none among the 17 held-out arrays without close homologs in the training species.](figures/ev-matches-chart.svg)

**Fig. 3.** A few T3ef proteins may bind mealybug mitochondrial mRNA downstream of frame breaks (frameshift mutations), although binding is untested. The diagram shows a repeat array’s binding site, predicted by a code assigning one nucleotide per repeat. Bars count arrays whose best predicted site lies 2–11 nucleotides downstream of a break, in species not used to fit the code. Such matches occurred for 9 of 53 arrays in held-out species (about 1 expected by chance), 6 of 122 in further species (0.74 expected), and none of 17 held-out arrays lacking close homologs in the training species used for fitting.

**Limitations.** Related species could simply have inherited the recurring array–site pairs without any RNA recognition. Most tests controlling for shared descent did not support the code, and at least nine predictions tested across the study failed.

- **Data:** Genomic sequencing reads; Insect genome assemblies
- **Inputs:** Nine training species (126 arrays, 36 break sites), five held-out species (53 arrays; SRR41053369, SRR41053370, SRR41053373, SRR41053375, SRR41053376) and 11 further species (122 scored arrays, 52 broken runs; PRJNA1129605). Native mitochondrial RNA fragments of *P. citri* (SRR36220373 to SRR36220375).
- **Method:** Reads of the 11 species were assembled with SPAdes. Custom programs converted one residue of each repeat to a nucleotide (Glu = U, Asp = G, Gly/Ala/Ser/Thr = A, Asn/Gln/His = C or U) and scored each trimmed array at about 10,000 positions in the mitochondrial genes. An array was counted if its best match lay 2–11 nucleotides downstream of a broken run. To count as an array–site pair, a match had to start at the first position of a codon, at least 13 nucleotides downstream of the start of the run. It also had to score above 1 bit, with at most 1% of 300 shuffles scoring as high. The code and the position rules were fitted to known breaks, and the chance expectation for the held-out species allowed for the fitting of the code. Related arrays were grouped by single-linkage clustering (DIAMOND, at least 70% identity), and structures were modeled with ESMFold2. The tests of new pairs, strongly matched sites, conservation at synonymous positions and RNA fragment coverage were specified in advance.
- **Outputs:** The best-matching position per array, and the numbers of new and known pairs per species set for forward, backward and shuffled arrays.

## Validation

_None._

## Follow-ups

*If T3ef proteins help mealybug mitochondrial ribosomes translate across frameshift mutations…*

### Q1. Does RNA polymerase slippage keep newly frameshifted genes working until a T3ef protein takes over?

Where no suitable helper already exists, dependence on one seems hard to evolve, because a harmful mutation and its remedy rarely arise together. In bacterial symbionts of aphids and ants, polymerase slippage on runs of A restores the frame in some transcripts [10], and mealybugs show signs of this at long runs. A T3ef protein could later evolve to recognize such a site, much as two similar *Chlamydomonas* proteins gained new mRNA targets through single substitutions [11]. An answer might show that transcription errors open the way to protein-guided frameshifting.

### Q2. Do T3ef proteins lock frameshifts in place by making reversion to the intact gene harmful?

A protein that compensates for a mutation may end up making that mutation necessary. In *Euplotes* ciliates, frameshift sites accumulate by drift despite weak selection against them [12], but in mealybugs selection might preserve them. Reversion may leave a slippery run where T3ef keeps shifting ribosomes, now out of frame, much as an encephalomyocarditis virus protein drives frameshifting at up to 70% efficiency [13]. A reverted gene that yields less protein than the mutant could show how dependence between genomes becomes permanent.

## Data sources

### D1. Citrus mealybug genome

*Planococcus citri* nuclear assembly and mitochondrial genome from the same specimen

- [GCF_950023065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_950023065.1/)
- [OX465514.1](https://www.ncbi.nlm.nih.gov/nuccore/OX465514.1)

### D2. Training species assemblies

Genome assemblies of the eight mealybug species used with *P. citri* to fit the code

- [GCA_959613365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_959613365.1/)
- [GCA_052327235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052327235.1/)
- [GCA_900064475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900064475.1/)
- [GCA_900060175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900060175.1/)
- [GCA_900065295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900065295.1/)
- [GCA_033439095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033439095.1/)
- [GCA_038380155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038380155.1/)
- [GCA_018107765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018107765.1/)

### D3. Held-out species reads

Genome sequencing runs of five held-out mealybug species

- [SRR41053376](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053376)
- [SRR41053373](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053373)
- [SRR41053370](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053370)
- [SRR41053375](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053375)
- [SRR41053369](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41053369)

### D4. Eleven further species

Genome reads of eleven mealybug species, released November 18, 2026

- [PRJNA1129605](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1129605)
- [SRR35211574](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211574)
- [SRR35211575](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211575)
- [SRR35211576](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211576)
- [SRR35211577](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211577)
- [SRR31840221](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31840221)
- [SRR35211581](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211581)
- [SRR35578028](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35578028)
- [SRR35578029](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35578029)
- [SRR35211603](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211603)
- [SRR35211604](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211604)
- [SRR35578048](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35578048)

### D5. Citrus mealybug RNA reads

Iso-Seq long reads, RNA-seq, and native mitochondrial RNA fragments of *P. citri*

- [SRR36195839](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195839)
- [SRR36195840](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195840)
- [SRR36195841](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195841)
- [SRR36195842](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36195842)
- [PRJNA1033425](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1033425)
- [SRR36220373](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220373)
- [SRR36220374](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220374)
- [SRR36220375](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220375)

### D6. Mitochondrial peptide table

Supplementary peptide table from an impure *P. citri* mitochondrial fraction in the Warren et al. preprint

## References

1. Warren et al. 2026, Proceedings of the National Academy of Sciences. “Expression of four mitochondrial tRNAs from only two loci.” Four mitochondrial tRNAs were expressed as overlapping pairs from opposite strands of two loci, aminoacylated, found in mitoribosomes, and showed strand-specific modification and editing. [Link](https://doi.org/10.1073/pnas.2534946123)
2. Weiss-Brummer et al. 1987, Current Genetics. “At least two nuclear-encoded factors are involved together with a mitochondrial factor (MR1) in spontaneous mitochondrial frameshift-suppression of the yeast *S. cerevisiae*.” Spontaneous mitochondrial frameshift suppression in *Saccharomyces cerevisiae* involved at least two nuclear-encoded factors together with a mitochondrial factor, MR1. [Link](https://doi.org/10.1007/BF00405761)
3. Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Across four *Perkinsus* species, 75 conserved mitochondrial frameshifts coincided with otherwise unused codons, implying tRNA absence drives slippage; recruitment of proteins by flanking motifs was only speculated. [Link](https://doi.org/10.1093/molbev/msac191)
4. Maclean et al. 2026, PLoS Pathogens. “Complexome profiling of mitochondria in the myzozoan parasite of oysters, *Perkinsus marinus*.” Proposed that mitochondrial frameshifting and UGA reassignment could drive recruitment of *Perkinsus*-specific mitoribosomal proteins; uncharacterized co-migrating proteins were observed but none confirmed. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13623125/)
5. Husnik & McCutcheon 2016, Proceedings of the National Academy of Sciences. “Repeated replacement of an intrabacterial symbiont in the tripartite nested mealybug symbiosis.” Across five mealybug species, gamma-proteobacterial symbionts inside *Tremblaya* were repeatedly replaced, whereas horizontally transferred bacterial genes in host genomes stayed stable. [Link](https://doi.org/10.1073/pnas.1603910113)
6. Malinova et al. 2021, The Plant Cell. “Correction of frameshift mutations in the atpB gene by translational recoding in chloroplasts of *Oenothera* and tobacco.” A frameshifting insertion in an *atpB* oligoA run still yielded full-length AtpB in *Oenothera* and tobacco chloroplasts, requiring the homopolymeric run and attributed to ribosomal frameshifting. [Link](https://doi.org/10.1093/plcell/koab050)
7. Xu et al. 2023, Insects. “Phylogenetic Implications of Mitogenomic Sequences and Gene Rearrangements of Scale Insects (Hemiptera, Coccoidea).” The putative *Planococcus citri* mitogenome of Liu et al. 2020 (PeerJ) was reported as lately considered to come from a parasitic wasp (Chalcidoidea). [Link](https://doi.org/10.3390/insects14030257)
8. Oberleitner et al. 2020, Frontiers in Microbiology. “The Puzzle of Metabolite Exchange and Identification of Putative Octotrico Peptide Repeat Expression Regulators in the Nascent Photosynthetic Organelles of *Paulinella chromatophora*.” OPR-like proteins targeted to the *Paulinella chromatophora* chromatophore resembled algal OPR regulators and bacterial type III effectors with 42-residue SKWP repeats. [Link](https://doi.org/10.3389/fmicb.2020.607182)
9. Napthine et al. 2016, Nucleic Acids Research. “A novel role for poly(C) binding proteins in programmed ribosomal frameshifting.” A complex of viral nsp1β and cellular poly(C) binding protein bound a C-rich sequence downstream of the PRRSV nsp2 slippery site, stimulating −2 and −1 frameshifting. [Link](https://doi.org/10.1093/nar/gkw480)
10. Tamas et al. 2008, Proceedings of the National Academy of Sciences. “Endosymbiont gene functions impaired and rescued by polymerase infidelity at poly(A) tracts.” In the insect symbionts *Buchnera* and *Blochmannia*, transcriptional slippage at poly(A) tracts corrected the reading frame in 12–50% of transcripts from several frameshifted genes. [Link](https://doi.org/10.1073/pnas.0806554105)
11. Boulouis et al. 2015, The Plant Cell. “Spontaneous Dominant Mutations in Chlamydomonas Highlight Ongoing Evolution by Gene Diversification.” In the alga *Chlamydomonas reinhardtii*, single amino acid substitutions made two octotricopeptide repeat proteins recognize new targets in chloroplast coding sequences, leading to transcript degradation. [Link](https://doi.org/10.1105/tpc.15.00010)
12. Gaydukova et al. 2023, Proceedings of the National Academy of Sciences. “Nontriplet feature of genetic code in Euplotes ciliates is a result of neutral evolution.” Transcriptomes of eight *Euplotes* species showed that frameshift sites were accumulating by genetic drift faster than weak selection removed them. [Link](https://doi.org/10.1073/pnas.2221683120)
13. Napthine et al. 2017, Nature Communications. “Protein-directed ribosomal frameshifting temporally regulates gene expression.” Protein 2A of encephalomyocarditis virus activated ribosomal frameshifting, whose efficiency rose from 0% to 70% over the course of infection. [Link](https://doi.org/10.1038/ncomms15582)

## Related conjectures

- [121. The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine](../../01-genetic-codes/121-a-possible-two-base-codon-in-wasps/conjecture.md)
- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)
- [224. Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene](../../01-genetic-codes/224-unspliced-mitochondrial-inserts/conjecture.md)
- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/256

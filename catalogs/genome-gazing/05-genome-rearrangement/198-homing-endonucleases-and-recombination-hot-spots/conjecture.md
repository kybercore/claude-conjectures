---
id: 198
title: "Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Fungi", "Chromosome biology", "Mobile elements", "DNA/RNA binding", "Protein structure", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "Recombination", "Nucleases", "Protein folds", "Germline", "Fungal genetics", "Meiotic recombination", "GIY-YIG homing endonucleases", "recombination hot spots", "zinc-finger tails", "Neurospora crassa and wild Neurospora relatives", "Proteins", "Genes and RNA", "Evolution", "Structures", "DNA reads", "Genomes", "RNA reads"]
related: [53, 274, 282, 228]
version: 1
released_at: "2026-12-17T16:20:57Z"
source: "https://conjectures.claude.com/genome-gazing/198"
---

# 198. Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases

## Teaser

Two homologs of *rec-2*, a gene that controls recombination hot spots, lie within the approximate map intervals of the uncloned genes *rec-1* and *rec-3*.

## Significance if true

Meiotic recombination begins at hot spots, which in most mammals are selected by one protein, PRDM9, and cut by another, Spo11. In the fungus *Neurospora*, three *rec* genes, previously likened to PRDM9, control particular hot spots by an unknown mechanism. If the conjecture is correct, the products of one of these genes and of candidates for the other two would resemble homing endonucleases, which spread selfish genes by recognizing and cutting specific DNA sequences, so a single protein could both select and cut a hot spot. Relatives of selfish genes would thus help determine where chromosomes recombine.

## Summary

Programmed recombination does not always begin with Spo11. In yeast, a domesticated homing endonuclease starts mating-type switching [1], and in *Neurospora crassa*, a locus controlled by *rec-2* [2] still recombines without Spo11 [3]. The three *rec* genes were once proposed to protect hot spots from an endonuclease [4], but active *rec-2* instead raises recombination [2], and the *rec* genes have been suggested to initiate recombination themselves [5]. Genome reads of seven laboratory stocks now reveal just two complete homologs of *rec-2* that, like it, are absent from the reference strain. Their positions, in introns within the map intervals of *rec-1* and *rec-3*, make them candidates for these genes (Fig. 1a). REC-2 and both candidate proteins retain most catalytic residues of the GIY-YIG homing endonuclease I-TevI (Fig. 1c). Moreover, AlphaFold models of 14 other homologs have a median structural similarity (TM-score) of 0.76 to this enzyme but score 0.26–0.48 against unrelated folds (Fig. 1b). REC-2 and the two candidates may thus form one family with the fold of GIY-YIG homing endonucleases.

![The phage homing endonuclease I-TevI cuts DNA to spread its gene, and the protein of Neurospora rec-2 or of either candidate gene is drawn dashed in the same shape on a meiotic recombination hot spot, above bars showing that predicted structures score about 0.76 against I-TevI and under 0.5 against controls, and an alignment in which four or five of five catalytic residues match, with one predicted structure superposed on a solved one.](figures/figure.svg)

**Fig. 1.** *Neurospora* REC-2 and two candidate recombination regulators may fold like the GIY-YIG homing endonuclease I-TevI. Dashes mark proposals or predictions. (a) I-TevI spreads copies of its selfish gene by cutting a specific DNA site selected by its tail. Fungal REC-2 and the candidates, homologs encoded in introns within the *rec-1* and *rec-3* map intervals, may each similarly select and cut meiotic recombination hot spots, although both activities are untested. (b) Bars show structural similarity (TM-score), with values above 0.5 indicating a shared fold. Pale segments mark ranges. ESMFold2 models of the three proteins’ predicted nuclease domains score 0.75–0.77 against I-TevI but a median of 0.34 against 150 random proteins of similar length (control). AlphaFold models of 14 other REC-2 homologs score a median of 0.76 against I-TevI but 0.26–0.48 against five unrelated folds (control). One example of these 14 (orange, AlphaFold DB A0A072PFY4) is superposed on I-TevI (gray, PDB 1MK0, E75A mutant), with a TM-score of 0.77 normalized by the solved structure’s length. (c) Filled boxes mark matches to I-TevI’s five catalytic residues, of which the *rec-1* candidate retains all and the other two proteins retain four.

## Outcome

_None._

## Evidence

### E1. Genome reads of *N. crassa* stocks reveal two *rec-2* homologs in the map intervals of *rec-1* and *rec-3*, making them candidates for these genes.

Because the reference strain [6] is inferred to lack all three active *rec* genes [2], homologs of *rec-2* were sought in DNA absent from its genome. Across seven laboratory stocks, this nonreference DNA contained *rec-2* itself and only two homologs with a complete predicted nuclease domain (at least one other of the 28 stocks examined, Mauriceville, carries a further homolog outside both intervals). One lies in an intron, absent from the reference, of the aconitase gene NCU04280, within the 216-kb interval to which *rec-1* maps. The other lies in an intron of the pyruvate carboxylase gene NCU02505, within the 1.27-Mb interval for *rec-3*. If two genes were placed at random, one would fall in each interval only about 0.03% of the time. Widening the search to 149 wild *N. crassa* genomes revealed complete nonreference genes of this family at eight loci: *rec-2* itself, the two candidates, and five others. Even so, the two candidates remained the only such homologs in the *rec-1* and *rec-3* intervals, and with all eight loci counted, the probability of a chance match was 0.8% (for the *rec-3* interval alone, 3% for one gene and 20% for any of seven). In addition, genetic crosses predict which parental strains should carry active *rec-1* or *rec-3*, and the corresponding candidate was present in stocks of these strains. The *rec-1* candidate is almost certainly the 4.7-kb *rec-2*-like insertion that an earlier report named, without a position, as one of three candidates [7], so that report has priority and is not an independent confirmation.

**Limitations.** Map position alone cannot distinguish the true *rec* genes from nearby selfish homing genes. Any nonreference gene in a 1.3-Mb block around the *rec-3* candidate would also fit the strain distribution predicted from crosses.

- **Data:** Laboratory stock reads (D4); Neurospora genome assemblies (D3); SRA RNA-seq
- **Inputs:** Genome reads came from 28 *N. crassa* laboratory stocks, including SRR4063853, SRR4069225, SRR1799222, SRR1799232, SRR31100579, and SRR1587466. FGSC 626 and 352 represented the Emerson parental strains, and FGSC 853, FGSC 353, RL3-8, and RL21 represented the Lindegren lineage, the reported origin of cloned *rec-2*. Other inputs were the OR74A reference genome (GCF_000182925.2), long reads of strain T1 [8] containing the *rec-1* candidate, an assembly containing the *rec-3* candidate (GCA_000786625.1), 149 wild *N. crassa* genomes, 157 assemblies of *Neurospora* and relatives, and SRA RNA-seq of strains carrying either candidate.
- **Method:** Contigs from each stock were aligned to OR74A with minimap2, and unmatched regions longer than 150 nucleotides were counted as nonreference DNA. Homologs were detected with 5,072 eight-residue peptides from 216 complete copies of the predicted nuclease domain and were confirmed with its sequence profile. Insertion junctions were counted in raw reads as exact 16-nucleotide extensions. The probability of a chance match was calculated for 2, 5, or 20 uniformly placed genes, with the two intervals covering 0.53% and 3.1% of the 41-Mb genome. For the eight loci in wild genomes, the same calculation was used (intervals of these lengths placed at random gave 1.1%). The published *rec-3* interval [9], which already contains the candidate, was widened to run from *un-16* to *arg-3* after the candidate’s position was known.
- **Outputs:** The search gave the position and host gene of each candidate, its presence or absence in each stock, and the probability of a chance match for the pair.

### E2. Most AlphaFold models of 14 REC-2 homologs resemble the GIY-YIG homing endonuclease I-TevI, whose catalytic residues are largely conserved in REC-2 and both candidates.

REC-2 and both candidate proteins consist of a shared domain and a tail, which contains C2H2 zinc fingers in the candidates but eight 15-residue helices in REC-2. Because AlphaFold DB does not include these three proteins, the fold of the shared domain was assessed from models of 14 other homologs, two of which UniProt already names GIY-YIG domain-containing proteins. Each model was compared with the catalytic domain of the phage enzyme I-TevI, the prototype of GIY-YIG homing endonucleases [10] (Fig. 2a). The models had a median TM-score of 0.76 against I-TevI but scored 0.26–0.48 against five unrelated folds and a median of 0.63 against the repair nuclease UvrC, the closest of four other GIY-YIG domains. Most of the models were closer to I-TevI than were four experimentally solved GIY-YIG domains, which scored 0.47–0.61. The similarity extends to the active site, as the sequences of REC-2 and both candidates retain four of the five catalytic residues of I-TevI (Tyr6, Tyr17, Arg27, and Glu75). The *rec-1* candidate also retains the fifth, Asn90, where the other two proteins have cysteine (Fig. 2c). Together, the predicted fold and conserved residues suggest that this protein family has a GIY-YIG nuclease domain, which in *Neurospora* is joined to a tail proposed to act like the DNA-binding domain of I-TevI [11] (Figs. 1a, 2b).

![A superposition shows that one REC-2 homolog’s predicted fold resembles I-TevI’s solved catalytic domain. Bars show that AlphaFold models of 14 REC-2 homologs have a median TM-score of 0.76 against I-TevI, above their median against UvrC (0.63), their highest score against five unrelated folds (0.48) and the highest score of four solved GIY-YIG domains against I-TevI (0.61), and an alignment shows that REC-2 and the rec-3 candidate keep four of I-TevI’s five catalytic residues and the rec-1 candidate keeps all five.](figures/ev-fold-chart.svg)

**Fig. 2.** Most AlphaFold models of 14 REC-2 homologs resemble the GIY-YIG endonuclease I-TevI. (a) One of the 14 homologs (orange, AlphaFold DB A0A072PFY4, residues 95–246, mean pLDDT 90) is superposed on I-TevI’s catalytic domain (gray, PDB 1MK0 chain A, E75A mutant). With 93 residues aligned, the TM-score is 0.53 by the model’s 152 residues and 0.77 by the reference’s 97. Unaligned parts are pale. AlphaFold DB had no model of REC-2 itself or the two candidates. (b) TM-scores measure structural similarity and indicate a shared fold above 0.5. The models (dashed bars) have median scores of 0.76 against I-TevI and 0.63 against UvrC, another GIY-YIG nuclease, but reach at most 0.48 against five unrelated folds (negative control). Four experimentally solved GIY-YIG domains reach at most 0.61 against I-TevI (positive control). (c) *Neurospora* REC-2 and the *rec-1* and *rec-3* candidate proteins are aligned at the five catalytic positions of I-TevI. Filled boxes mark residues matching I-TevI.

**Limitations.** A predicted fold does not show that REC-2 binds or cuts DNA. Scores against unrelated folds reached the range of solved GIY-YIG domains, so the controls failed to separate cleanly.

- **Data:** AlphaFold DB models (D1); Protein Data Bank structures (D2); Neurospora genome assemblies (D3)
- **Inputs:** The 14 AlphaFold DB models were A0AAE0JA40, A0AAE0MPJ5, A0AAE0J7K9, A0AAE0JMW0, A0AAE0JN61, F8MIJ6, A0A9P4NED9, A0A2G5HMD3, A0A9P4TY34, A0A072PFY4, G2YDQ2, A0A8H4PMH9, A0A7U2I2J0, and A0A1V8TNW7. The PDB supplied structures of I-TevI (1MK0), four other GIY-YIG domains (1YCZ, 4XM5, 3MX4, 3OQG), and five unrelated folds (2TRX, 3CHY, 2ACY, 1POH, 1RIS). Sequences of the shared domain came from 157 assemblies of *Neurospora*, *Sordaria*, and relatives.
- **Method:** TM-align (tmtools) was used to superpose Cα traces. The TM-score threshold for a shared fold (0.5, with unrelated folds below 0.4) was specified in advance. A 190-column sequence profile of the shared domain was built from three seed domains with phmmer and refined in five rounds of jackhmmer (pyhmmer). Catalytic positions were located by superposing the homologs on I-TevI and were mapped to REC-2 and the candidates through this profile. The level of glycine conservation that would indicate a dispensable nuclease was specified in advance and was reached among the 186 homologs, whereas the three other sets were counted post hoc.
- **Outputs:** The comparisons gave the TM-score of each model against I-TevI and, for REC-2 and each candidate, the conserved catalytic residues and type of tail.

### E3. Allele sequences show that in both candidates the proposed DNA-binding tail varies more than the predicted nuclease domain.

The nuclease domain and zinc-finger tail of each candidate were compared across alleles from genome assemblies and laboratory stocks. The comparison used 6 distinct sequences of the *rec-3* candidate and 12 of the *rec-1* candidate, the latter from four species. In the *rec-3* candidate, the ratio of nonsynonymous to synonymous polymorphism (pN/pS) was 0.49 in the tail but only 0.10 in the nuclease domain (Fig. 3a). The *rec-1* candidate showed a similar contrast, with a ratio of 1.37 in the tail and 0.42 in the nuclease domain. Variation was also uneven within the zinc fingers of the *rec-3* candidate: in a separate analysis of 29 alleles, amino acid diversity was greatest at the positions predicted to contact DNA (permutation test, *P* = 0.0001). These positions had 1.35 alternative amino acids per site, compared with 0.67 at adjacent positions and 0.31 elsewhere in the fingers (Fig. 3b). Overall, the nuclease domain of each candidate is more constrained than its tail, which is proposed to choose the DNA targets.

![Columns standing over the two parts of each protein show pN/pS of 1.37 in the tail against 0.42 in the nuclease domain of the rec-1 candidate (12 sequences) and 0.49 against 0.10 in the rec-3 candidate (6 sequences), and three more columns show 1.35 alternative amino acids per site at predicted DNA contacts, 0.67 at adjacent positions and 0.31 elsewhere in the zinc fingers of 29 rec-3 candidate alleles.](figures/ev-tails-chart.svg)

**Fig. 3.** In both *Neurospora* candidate recombination regulators, the proposed DNA-binding tail varies more than the predicted nuclease domain. (a) The ratio of per-site rates of nonsynonymous to synonymous polymorphism (pN/pS) is 1.37 in the tail versus 0.42 in the nuclease domain for the *rec-1* candidate, and 0.49 versus 0.10 for the *rec-3* candidate. (b) In the *rec-3* candidate’s zinc fingers, predicted DNA contacts have 1.35 alternative amino acids per site, compared with 0.67 at adjacent positions and 0.31 elsewhere (*P*, permutation test). Relative to synonymous diversity, however, these contacts vary no more than adjacent positions.

**Limitations.** Zinc-finger variation without demonstrated positive selection could reflect relaxed constraint or homing rather than target choice. Nuclease-domain constraint in wild isolates was significant for only one candidate (*rec-3*), shared by five non-*rec* loci, and undetected in REC-2.

- **Data:** Neurospora genome assemblies (D3); Laboratory stock reads (D4); Published rec-2 sequence (D6)
- **Inputs:** Open reading frames with at least 80% identity to a candidate over more than 300 residues were taken from the laboratory stocks and from 157 assemblies of *Neurospora* and relatives. Ten closely related REC-2 alleles came from assembled public reads.
- **Method:** After codon alignment of distinct sequences with parasail, a custom program pooled Nei–Gojobori estimates of nonsynonymous and synonymous differences per site over the pairs that had at least one difference of each kind. The 190 residues around the Tyr-x-Gly motif were counted as the nuclease domain, and the remainder was counted as the tail. Links to hot spots were sought at published target loci, which for *rec-3* are *am-1* and *his-2* [9][12]. The test of constraint on the nuclease domain in wild isolates was exploratory.
- **Outputs:** The analysis gave separate pN/pS values for the nuclease domain and the tail of each candidate.

### E4. Genome reads of wild *Neurospora* isolates show possible traces of DNA cutting by a homolog of the *rec-1* candidate during ordinary homing.

A homolog of the *rec-1* candidate occurs in relatives of *N. crassa*, where its insertion site was examined for traces of DNA cutting in 55 wild isolates (*Neurospora* sp. CHS-2018a, b, and c). The ancestral 33-nucleotide sequence at this site was altered in every isolate (Fig. 4a), whereas it was intact in all 49 isolates of two control species that lack the gene (*N. tetraspora* and *N. cerealis*). The alterations included substitutions, apparent deletions, telomere-repeat inserts, and insertion of the intron that hosts the gene. Of 18 isolates that clearly carry this intron (a 19th is uncertain), only 2 were found to have the core sequence of the nuclease. Other alterations involved the flanking exon, a recoded version of which accompanies the gene. Ten isolates had this recoded exon without the gene, and five more had just a short tract of the recoded sequence, from 6 to about 38 nucleotides long (Fig. 4a). These short tracts are consistent with the cutting and repair that occur during homing, when gene conversion copies flanking DNA from a chromosome that carries the gene (Fig. 4b).

![Bars show the insertion site altered in all 55 isolates of Neurospora sp. CHS-2018a, b, and c and in none of 49 control isolates, with 18 carrying the intron, 10 the recoded exon without the gene and 5 a short recoded tract, beside gene maps of how cutting and repair may leave that tract.](figures/ev-scars-chart.svg)

**Fig. 4.** Wild *Neurospora* isolates show possible traces of DNA cutting by a *rec-1* candidate homolog. (a) This gene’s insertion site is altered in all 55 CHS-2018a–c isolates but in none of 49 from control species lacking the gene. Of the 55 isolates, 18 clearly carry the gene’s intron, 10 have the recoded exon (the gene’s flanking exon variant) without the gene, and 5 have short recoded tracts. Two other species lacking the gene also have alterations (not shown). (b) During homing (spread to noncarrier chromosomes), the gene’s protein may cut intact sites, and repair may copy short recoded tracts.

**Limitations.** Insertion-site traces could reflect ordinary selfish homing [10] or excision rather than a *rec* function. The telomere-repeat inserts and most apparent deletions represent only about four independent events, which could have arisen without DNA cutting.

- **Data:** Wild isolate reads (D5); Fungal genome assemblies; Laboratory stock reads (D4)
- **Inputs:** Genome reads (PRJNA487060, 116 runs) came from *Neurospora* sp. CHS-2018a (10 isolates), CHS-2018b (13), CHS-2018c (32), *N. tetraspora* (35), and *N. cerealis* (14). The site of the *rec-3* candidate was examined in 1,367 sequencing runs of *N. crassa* laboratory strains. Searches of other genera used 10,989 fungal genome assemblies, reads of *Parastagonospora nodorum* (PRJNA612761), and assemblies of the parents and products of two *Trichoderma reesei* asci (PRJNA386077, PRJNA433292).
- **Method:** Reads from each isolate were compared with the ancestral 33-nucleotide sequence to classify the insertion site, and one allele was scored per isolate. The two control species served as outgroups. In nine other genera, noncarrier chromosomes were searched for carrier-type tracts at 23 insertion sites of homologs.
- **Outputs:** The analysis gave the state of the insertion site in each isolate and the number of copying events among noncarrier chromosomes outside *Neurospora*.

## Validation

_None._

## Follow-ups

*If Neurospora REC-2 and two candidate recombination regulators fold like GIY-YIG homing endonucleases…*

### Q1. Do hot spots controlled by *rec-1* and *rec-3* resemble the sites where their candidates are inserted?

Some recombination hot spots may be side effects of selfish genes rather than adaptations. Because *Neurospora crassa* silences unpaired genes during meiosis [13], a candidate *rec* gene would act mainly when it already fills its insertion site on both chromosomes. Its protein might instead start recombination at sequences similar to that site, since one homing endonuclease can cut off-target sites in the human genome [14] and another can initiate meiotic crossovers in budding yeast [15]. Such resemblance could explain each candidate’s choice of hot spots and predict undiscovered ones.

### Q2. Have *rec*-like genes spread nuclear introns that remain after the genes themselves are lost?

Introns interrupt most eukaryotic genes, yet how new ones spread is only partly understood. Transposons created many introns in two algae [16], but homing could also contribute, since a yeast mitochondrial nuclease gene appears to spread with its self-splicing intron and then degenerate [17]. The *rec-1* candidate occupies an optional nuclear intron, and in related species, a homolog’s intron usually lacks a detectable nuclease core, perhaps through similar decay. An answer might identify some ordinary fungal introns as remnants of homing elements.

## Data sources

### D1. AlphaFold DB models

Predicted structures of 14 fungal homologs of REC-2

- [A0AAE0JA40](https://www.uniprot.org/uniprotkb/A0AAE0JA40)
- [A0AAE0MPJ5](https://www.uniprot.org/uniprotkb/A0AAE0MPJ5)
- [A0AAE0J7K9](https://www.uniprot.org/uniprotkb/A0AAE0J7K9)
- [A0AAE0JMW0](https://www.uniprot.org/uniprotkb/A0AAE0JMW0)
- [A0AAE0JN61](https://www.uniprot.org/uniprotkb/A0AAE0JN61)
- [F8MIJ6](https://www.uniprot.org/uniprotkb/F8MIJ6)
- [A0A9P4NED9](https://www.uniprot.org/uniprotkb/A0A9P4NED9)
- [A0A2G5HMD3](https://www.uniprot.org/uniprotkb/A0A2G5HMD3)
- [A0A9P4TY34](https://www.uniprot.org/uniprotkb/A0A9P4TY34)
- [A0A072PFY4](https://www.uniprot.org/uniprotkb/A0A072PFY4)
- [G2YDQ2](https://www.uniprot.org/uniprotkb/G2YDQ2)
- [A0A8H4PMH9](https://www.uniprot.org/uniprotkb/A0A8H4PMH9)
- [A0A7U2I2J0](https://www.uniprot.org/uniprotkb/A0A7U2I2J0)
- [A0A1V8TNW7](https://www.uniprot.org/uniprotkb/A0A1V8TNW7)

### D2. Protein Data Bank structures

I-TevI and other GIY-YIG nuclease domains, plus unrelated folds as controls

- [1MK0](https://www.rcsb.org/structure/1MK0)
- [1YCZ](https://www.rcsb.org/structure/1YCZ)
- [4XM5](https://www.rcsb.org/structure/4XM5)
- [3MX4](https://www.rcsb.org/structure/3MX4)
- [3OQG](https://www.rcsb.org/structure/3OQG)
- [2TRX](https://www.rcsb.org/structure/2TRX)
- [3CHY](https://www.rcsb.org/structure/3CHY)
- [2ACY](https://www.rcsb.org/structure/2ACY)
- [1POH](https://www.rcsb.org/structure/1POH)
- [1RIS](https://www.rcsb.org/structure/1RIS)

### D3. Neurospora genome assemblies

*N. crassa* OR74A reference and an assembly carrying the *rec-3* candidate

- [GCF_000182925.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000182925.2/)
- [GCA_000786625.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000786625.1/)

### D4. Laboratory stock reads

Genome reads of *N. crassa* Emerson, TM429, Lindegren, Mauriceville, and other stocks

- [SRR4063853](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4063853)
- [SRR4069225](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4069225)
- [SRR1799222](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1799222)
- [SRR1799232](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1799232)
- [SRR31100579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31100579)
- [SRR1587466](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1587466)

### D5. Wild isolate reads

Genome reads of wild isolates of *Neurospora* species related to *N. crassa*

- [PRJNA487060](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA487060)

### D6. Published rec-2 sequence

Coding sequence and protein of cloned *rec-2*

- [OP763471](https://www.ncbi.nlm.nih.gov/nuccore/OP763471)
- [WGW06475.1](https://www.ncbi.nlm.nih.gov/protein/WGW06475.1)

## References

1. Coughlan et al. 2020, eLife. “The yeast mating-type switching endonuclease HO is a domesticated member of an unorthodox homing genetic element family.” HO, which starts mating-type switching in yeast, was shown to be a domesticated member of the WHO family of homing elements. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7282813/)
2. Yeadon et al. 2024, Genetics. “Recombination hotspots in *Neurospora crassa* controlled by idiomorphic sequences and meiotic silencing.” The *rec-2* alleles proved to be idiomorphs, with dominance at all three *rec* genes due to meiotic silencing, and the predicted REC-2 sequence suggested a recombination mechanism unlike any known. [Link](https://doi.org/10.1093/genetics/iyad213)
3. Bowring et al. 2013, Molecular Genetics and Genomics. “Residual recombination in *Neurospora crassa* spo11 deletion homozygotes occurs during meiosis.” Allelic recombination occurred during meiosis in *Neurospora crassa* *spo11* deletion homozygotes, indicating a *spo11*-independent mechanism for initiating recombination. [Link](https://doi.org/10.1007/s00438-013-0761-9)
4. Catcheside 1986, Genetics Research. “A restriction and modification model for the initiation and control of recombination in *Neurospora*.” Proposed that *Neurospora* *rec*+ products modify and mask recombinators like *cog*, while a separate type I restriction-like endonuclease recognizes unmodified sites and cuts at a variable distance, initiating conversion. [Link](https://doi.org/10.1017/s0016672300023077)
5. Yeadon et al. 2010, in Cellular and Molecular Biology of Filamentous Fungi (ASM Press), pages 96–112. “DNA Repair and Recombination.” A review of DNA repair and recombination in filamentous fungi that, from normal recombination near *his-3* in *spo11* mutants, suggested that the *rec* genes may initiate recombination. [Link](https://doi.org/10.1128/9781555816636.ch8)
6. Galagan et al. 2003, Nature. “The genome sequence of the filamentous fungus *Neurospora crassa*.” A high-quality draft *Neurospora crassa* genome of about 40 Mb encoding roughly 10,000 protein-coding genes was reported, with repeat-induced point mutation shaping its evolution. [Link](https://doi.org/10.1038/nature01554)
7. Bowring et al. 2014, Neurospora 2014 meeting, poster 51. “A homology based search for Neurospora rec genes.” Of three candidate indels, a 4.7-kb insertion unique to a *rec-1* strain has homology to the predicted *rec-2* gene. [Link](https://www.fgsc.net/asil2014/Neurospora2014program.pdf)
8. Kim et al. 2014, Scientific Data. “Long-read, whole-genome shotgun sequence data for five model organisms.” PacBio whole-genome reads of five model organisms, including *N. crassa* strain T1 (SRX533606). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4365909/)
9. Catcheside & Austin 1971, Australian Journal of Biological Sciences. “Common Regulation of Recombination at the Amination-1 and Histidine-2 Loci In *Neurospora Crassa*.” In *Neurospora crassa*, *rec-3+* reduced allelic recombination at *am-1* and apparently also *his-2*, mapping on linkage group I between *acr-3* and *arg-3*. [Link](https://doi.org/10.1071/bi9710107)
10. Stoddard 2014, Mobile DNA. “Homing endonucleases from mobile group I introns: discovery to genome engineering.” Reviewed GIY-YIG among six homing endonuclease families, typified by phage I-TevI, and framed these enzymes as selfish DNA driving their own mobility without obvious host benefit. [Link](https://doi.org/10.1186/1759-8753-5-7)
11. Van Roey et al. 2001, The EMBO Journal. “Intertwined structure of the DNA‐binding domain of intron endonuclease I‐TevI with its substrate.” Determined an intertwined structure of the DNA-binding domain of intron endonuclease I-TevI in complex with its DNA substrate. [Link](https://doi.org/10.1093/emboj/20.14.3631)
12. Catcheside 1975, Australian Journal of Biological Sciences. “Occurrence in Wild Strains of *Neurospora crassa* of Genes Controlling Genetic Recombination.” The *rec-3L* allele from Lindegren A gave intermediate *am-1* recombination (1:8:25) but matched *rec-3+* at *his-2*, attributed to differing *con* sites. [Link](https://doi.org/10.1071/bi9750213)
13. Wang et al. 2015, G3: Genes, Genomes, Genetics. “Endogenous Small RNA Mediates Meiotic Silencing of a Novel DNA Transposon.” In *Neurospora crassa*, a natural transposon left unpaired in a cross triggered the small RNAs of meiotic silencing, a defense that prevents expression of unpaired DNA. [Link](https://doi.org/10.1534/g3.115.017921)
14. Petek et al. 2010, Molecular Therapy. “Frequent Endonuclease Cleavage at Off-target Locations In Vivo.” The rare-cutting endonuclease I-SceI frequently cut noncanonical sites in the human genome. [Link](https://doi.org/10.1038/mt.2010.35)
15. Medhi et al. 2016, eLife. “Local chromosome context is a major determinant of crossover pathway biochemistry during budding yeast meiosis.” In budding yeast meiosis, the sequence-specific endonuclease VDE initiated crossovers, and local chromosome structure helped determine which pathway formed them. [Link](https://doi.org/10.7554/elife.19669)
16. Huff et al. 2016, Nature. “Mechanism for DNA transposons to generate introns on genomic scales.” Short DNA transposons independently generated hundreds to thousands of introns in the algae *Micromonas pusilla* and *Aureococcus anophagefferens*. [Link](https://doi.org/10.1038/nature20110)
17. Goddard and Burt 1999, Proceedings of the National Academy of Sciences. “Recurrent invasion and extinction of a selfish gene.” A survey of 20 yeast species for a homing endonuclease gene and its group I intron supported a cycle of invasion, degeneration, loss, and reinvasion. [Link](https://doi.org/10.1073/pnas.96.24.13880)

## Related conjectures

- [53. In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences](../../02-gene-editors/053-meiotic-crossovers-in-brown-algae/conjecture.md)
- [274. *Eremothecium* fungi may have domesticated the mobile-element nuclease Fanzor2 together with its guide RNA](../../02-gene-editors/274-a-fanzor-nuclease-retained-by-fungi/conjecture.md)
- [282. Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain](../../02-gene-editors/282-a-candidate-rna-guided-giy-yig-nuclease/conjecture.md)
- [228. A GIY-YIG nuclease with a sigma-54-like domain may promote length changes in bacterial simple sequence repeats](../../02-gene-editors/228-a-predicted-nuclease-beside-dna-repeats/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/198

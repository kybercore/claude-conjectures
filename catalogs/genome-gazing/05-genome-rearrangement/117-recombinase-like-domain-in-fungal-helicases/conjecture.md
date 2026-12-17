---
id: 117
title: "Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Fungi", "Chromosome biology", "Mobile elements", "DNA/RNA binding", "Protein structure", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "Protein folds", "Recombination", "Chromosomes", "Transposons", "Structural biology", "Fungal genomics", "telomeres", "tyrosine recombinase", "subtelomeric helicase", "Molds, mushrooms, fission yeast, and budding yeasts (Y')", "Proteins", "Evolution", "Genes and RNA", "Structures", "Protein databases", "Genomes", "DNA reads"]
related: [239, 206, 12, 198]
version: 3
released_at: "2026-12-17T16:20:04Z"
source: "https://conjectures.claude.com/genome-gazing/117"
---

# 117. Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases

## Teaser

Some DNA repeats at the ends of fungal chromosomes could move themselves to new places in the genome.

## Significance if true

Many fungi carry helicase genes near their chromosome ends, in DNA repeats that can be spread passively by homologous recombination. If the conjecture is correct, the helicase proteins would also contain a domain with the fold of tyrosine recombinases and topoisomerase IB, enzymes that cut and rejoin DNA. If active, this domain would give the repeats a DNA-recombining enzyme alongside their helicase. Some repeats at chromosome ends could therefore move themselves to new sites.

## Summary

The subtelomeric Y′ elements of budding yeast encode a helicase [1] and were proposed to descend from mobile DNA [2]. Similar repeats in molds, classified in *Colletotrichum* as telomere-associated transposable elements [3], encode telomere-linked helicases (TLHs) [4]. A chapter on *Magnaporthe oryzae* suggested that TLH genes are perhaps carried to chromosome ends by some kind of transposon activity [5]. In TLHs, the helicase region is preceded by a partly described domain of unknown function [4][6]. AlphaFold models now show that this TLH domain, which also occurs in long Y′ proteins, resembles tyrosine recombinases, which were the best match among known structures for 32 of 34 models (Fig. 1a, b). These enzymes share five catalytic residues with topoisomerase IB, and the domain usually retains all five (in 551 of 602 domain copies scored in proteins annotated as helicases; Fig. 1c). Across fungal genomes, the domain is encoded mostly near chromosome ends, in repeats that become joined to new DNA in some mushroom lines. Given its predicted structure and conserved residues, the TLH domain may adopt the fold with which tyrosine recombinases and topoisomerase IB cut and rejoin DNA.

![The DNA-cutting fold of tyrosine recombinases and topoisomerase IB stands beside the dashed, predicted fold of a fungal telomere-linked helicase, which has the same five catalytic residues and may join its chromosome-end repeat to new DNA, above bars showing that 32 of 34 models but no controls best match a recombinase and that 551 of 602 copies keep all five residues, although none of 30 models places the tyrosine, with one predicted structure superposed on a solved one.](figures/figure.svg)

**Fig. 1.** Fungal telomere-linked helicases (TLHs) may contain the fold with which tyrosine recombinases and topoisomerase IB cut and rejoin DNA. (a) The TLH domain precedes the helicase region (gray oval) and is encoded in repeats (yellow) mostly near chromosome ends. It is predicted to resemble the catalytic fold (blue) of these DNA-cutting enzymes and usually retains their five catalytic residues. If active, the domain may cut and rejoin DNA, which could explain how the repeats become joined to new DNA in some mushroom lines. Solid strokes mark observations, and dashed strokes mark proposals. (b) A tyrosine recombinase was the best match among known structures for 32 of 34 AlphaFold models of the TLH domain, compared with 0 of 240 control segments from unrelated proteins. In one example, AlphaFold model A0A0C3S111 (orange) superposed on Cre recombinase (gray, PDB 1CRX) shows weak similarity (TM-score 0.51, normalized by the model segment’s 229 residues). (c) Of 602 TLH domain sequences scored, 551 retain all five catalytic residues. However, none of 30 3D models of helicase-bearing proteins confidently places the tyrosine (ringed) at the position of the catalytic tyrosine in Cre recombinase.

## Outcome

_None._

## Evidence

### E1. AlphaFold models of the TLH domain resemble the fold shared by tyrosine recombinases and topoisomerase IB.

In searches of the whole Protein Data Bank (PDB), a tyrosine recombinase was the best match for 32 of 34 models of the TLH domain, but not for any of 240 segments of unrelated proteins (Fig. 1b). Models from molds, basidiomycetes, and yeasts were also aligned directly with structures of recombinases and topoisomerase IB. Against recombinases, selected models reached similarity scores (TM-scores) of 0.45–0.58, compared with at most 0.39 against a panel of unrelated chains. Against topoisomerase IB, the same models had intermediate scores (0.37–0.53). To compare active sites, eight of these models, all from short proteins that lack the helicase, were superposed on Cre recombinase, and in every one, both catalytic arginine positions lay within 2.4 Å of those in Cre (Fig. 2a). The overall resemblance was also seen in 37 longer models, including those of Y′ and other helicases, and all but one of the 37 scored slightly higher against recombinases than against topoisomerase IB. In a separate set of 81 clusters of helicase-bearing models, scores were 0.45–0.58 against recombinases, 0.41–0.53 against topoisomerase IB, and 0.35–0.45 against the best of 1,998 unrelated domains (Fig. 2b), and every cluster scored higher against recombinases than against topoisomerase IB. Together, these comparisons support the shared fold and slightly favor the recombinases as the closer match.

![(a) One example of a predicted TLH domain is superposed on Cre recombinase’s solved catalytic domain, with dots marking two catalytic arginines. (b) Range plot in which 81 clusters of TLH domain AlphaFold models reach TM-scores of 0.45 to 0.58 against tyrosine recombinases, 0.41 to 0.53 against topoisomerase IB and 0.35 to 0.45 against the best of 1,998 unrelated domains, a control range that overlaps the topoisomerase IB range.](figures/ev-structure-chart.svg)

**Fig. 2.** AlphaFold models of the telomere-linked helicase (TLH) domain resemble the fold shared by tyrosine recombinases and topoisomerase IB. (a) One example (orange, AlphaFold DB A0A0C3S111, residues 113–341, mean pLDDT 79) is superposed on Cre recombinase’s catalytic domain (gray, PDB 1CRX chain A, residues 130–341). With 147 residues aligned, the TM-score is 0.51 by the model’s 229 residues and 0.54 by the reference’s 212. Unaligned parts are pale, and dots mark two catalytic arginines. The likeness is weak, and the catalytic tyrosines do not superpose. (b) Each bar spans the lowest to highest TM-score (structural similarity, from 0 to 1) for 81 clusters of helicase-bearing models compared with one set of reference structures. The clusters score 0.45–0.58 against tyrosine recombinases (top) and 0.41–0.53 against topoisomerase IB (middle). Their scores against the best match among 1,998 unrelated domains (bottom) define the control range of 0.35–0.45 (shaded band), which overlaps the range for topoisomerase IB.

**Limitations.** The resemblance could reflect chance or convergence, because it mainly covers half of a largely helical domain. None of 312 TLH models confidently placed the catalytic tyrosine, whereas 75 of 306 fungal recombinase models did.

- **Data:** AlphaFold DB models (D2); PDB reference chains (D3); UniProtKB Y’ proteins (D4)
- **Inputs:** Eight short, helicase-free mold and basidiomycete models from AlphaFold DB v4 (A0A0C3S111, A0A066X8E0, A0A2H3SK62, B8LZQ1, Q4WL60, A0A4U0WIM7, A0A4U7KWP1, and A0A0D7A647). A set of 37 longer models (14 clusters at 60% identity), including backbone-only v6 models of 11 helicase-bearing proteins and nine nearly identical *Saccharomyces cerevisiae* Y′ proteins. Backbone-only v6 models of 30 helicase-bearing proteins for tyrosine placement. PDB structures of 17 recombinases (including Cre, 1CRX) and six topoisomerase IB chains. Control sets of unrelated proteins (106 randomly drawn chains and 1,998 domains).
- **Method:** The domain, which Pfam DUF18545 partly covers, was taken from 30 residues before the first catalytic arginine to 30 residues after the tyrosine (45 residues on each side for the 30 models scored for tyrosine placement). Domains were searched against pdb100 with Foldseek and aligned with reference structures by TM-align, with scores normalized by query length. The selected models were the eight short models and three others. A separate analysis, of 81 model clusters, included Ndc10 among the reference structures. The active site was counted as placed if both arginines and the tyrosine lay within 4 Å of those in Cre, with a model confidence (pLDDT) of at least 70. As controls, the same test was applied to AlphaFold DB v6 models of 327 TLH domain proteins, 3,500 Phage_integrase (PF00589) proteins, and 3,041 captain (DUF3435) proteins, comparing models whose catalytic arginines had a pLDDT below 85. Fold and active-site criteria were specified in advance for the eight short models, seven of which were chosen afterward.
- **Outputs:** Best TM-score against each set, search rank, and E-value for each model. Cα distance from the equivalent Cre residue and pLDDT for each catalytic position.

### E2. Sequence alignments identify all five catalytic residues of this fold in most of the TLH domains scored.

The resemblance to tyrosine recombinases was also detectable by sequence, as a profile of the whole TLH domain family matched these enzymes in two searches of the Pfam database (probability scores of 92.7% and 95.5%). The recombinases share five catalytic residues with topoisomerase IB (two arginines, a lysine, a histidine, and a tyrosine; Fig. 3a), and the corresponding positions of the TLH domain could be scored in 602 domain copies from 586 of 819 clusters of sequences annotated as helicases. Of these copies, 551 (92%) retained all five residues (538 of the 586 clusters; Fig. 3b). A stricter census, which counted unexplained alignment gaps as losses, found all five in 77% of proteins (Fig. 3b). The exceptions include most Tilletiales and some Dothideomycetes (21 of 55 domain copies; 18 of 52 clusters), which have lost the histidine (Fig. 3a). If the domain were decaying, such losses would be widespread. Instead, all five residues ranked in the most conserved tenth of domain positions among diverged mold and basidiomycete proteins. This degree of conservation was rare for random positions with the same amino acids (*P* about 0.001) and argues against decay in these fungi.

![Three chains show the same five catalytic residues in known enzymes and most TLH domains and histidine loss in some fungi, beside columns with all five in 92% of domain copies and 77% of proteins in a stricter census.](figures/ev-residues-chart.svg)

**Fig. 3.** Most telomere-linked helicase (TLH) domains scored retain the five catalytic residues shared by tyrosine recombinases and topoisomerase IB. (a) These residues are aligned with the corresponding TLH positions. The exceptions include most Tilletiales and some Dothideomycetes, which have lost the histidine. (b) Bars show the percentages of TLH domains with all five residues or fewer. The main count, which covered sequences annotated as helicases, found all five in 551 of 602 domain copies (92%). A stricter census, which counted unexplained alignment gaps as losses, found all five in 77% of proteins.

**Limitations.** Conservation does not establish recombinase activity, because noncatalytic DNA-binding proteins could retain the same residues. Only three of five residues ranked as highly conserved in yeast Y′ proteins, an inconclusive result below the expected four or more.

- **Data:** UniRef100 and NCBI NR (D6); Pfam-A families (D5); UniProtKB protein entries
- **Inputs:** Representative sequences of 819 UniRef50 clusters that match the domain profile and are named as helicases. For the stricter census, fungal UniRef100 entries and NCBI NR proteins clustered at 90% identity. For conservation ranking, proteins from another search, with A6RG18 (incomplete) or an *Aspergillus chevalieri* protein as the mold query. For profile searches, Pfam seed alignments or, in the third search, 601 families rebuilt from Pfam-A 38.2.
- **Method:** Census proteins were identified with HMMER 3.4 (E below 0.00001), using domain profiles seeded by eight proteins, among them A6R331 (TLH), A0A0C3S111 (basidiomycete), and P53819 (Y′), and excluding known recombinase and topoisomerase families. Positions were ranked by Jensen–Shannon divergence, with one protein from each cluster at 60% identity, and compared with 10,000 random draws of five positions. The third profile search used HHalign and Pfam profiles rebuilt by a custom program. The criteria for the ranking and for this search were specified in advance, and the *A. chevalieri* query was chosen post hoc.
- **Outputs:** Amino acids at the five catalytic positions for each protein and cluster. Conservation percentile for each position, and match probability and rank for each Pfam family.

### E3. Fungal genome assemblies show that most genes encoding the TLH domain lie near chromosome ends and point toward them.

A search of 536 chromosome-level assemblies found 3,509 loci that encode the TLH domain. Of these loci, 2,485 lay within 50 kb of the end of an assembled sequence, compared with 139 expected by chance (Fig. 4a). This bias toward sequence ends extended to loci that also encode a helicase, although it was weaker in the mushroom-forming Agaricomycetes (190 of 375 such loci near ends) and absent from some yeast assemblies. Overall, 91% of the loci near an end pointed outward, toward that end (Fig. 4b). The loci form part of longer repeat units, whose inner (centromere-facing) borders can indicate how the units spread. Exchange by a site-specific recombinase would fix these borders at a short shared site, whereas copying by homologous recombination could scatter them. In one *Aspergillus chevalieri* genome, about half of the units had a sharp border at one of two telomere-like motifs, and a separate count found 20 motif sites joined to 17 different flanking sequences. These varied flanks suggest that homologous recombination, which requires matching sequences, is not the only source of the junctions in this genome.

![Two bar charts, under a fungal chromosome and two ends with genes in opposite orientations, show that 71% of 3,509 TLH domain loci lie within 50 kb of a sequence end, against 4% expected by chance, and that 91% of those point toward the end and 9% away.](figures/ev-ends-chart.svg)

**Fig. 4.** Most fungal genes encoding the telomere-linked helicase (TLH) domain lie near chromosome ends and point toward them. (a) In 536 chromosome-level assemblies, 2,485 of 3,509 TLH domain loci (71%) lie within 50 kb of a sequence end, compared with 139 (4%) expected by chance (dashed outline). Sequence ends are the ends of assembled sequences and are not necessarily chromosome ends. (b) Of the 2,485 loci near a sequence end, 91% point toward that end and 9% point away. Arrows show gene orientation.

**Limitations.** The repeat units could have spread without the domain, because homologous recombination remains a strong explanation for their outward orientation. Undisrupted TLH domains favored sequence ends little more than control domains from retrotransposons did.

- **Data:** Chromosome-level fungal assemblies; Aspergillus chevalieri M1 genome (D1)
- **Inputs:** The 536 chromosome-level fungal assemblies, in which 2,106 of the 3,509 loci have a helicase just downstream. Sets of 540 assemblies for the test of fixed borders across genera and 1,150 assemblies for the 122 copies (domain-encoding segments) present in only some strains. The *A. chevalieri* M1 assembly (GCA_016861735.1, GCF_016861735.1), with eight chromosomes (AP024416 to AP024423).
- **Method:** Loci were counted by their distance from a sequence end and by their orientation. In *A. chevalieri*, gene copies were located with tblastn, and the terminal 100 kb of the 16 chromosome ends, all assembled through to telomere repeats, were compared with blastn. In this genome, a border was defined as the innermost nucleotide of sequence at least 85% identical to another end, and borders within 20 bp were counted as shared. This test and the test across genera were specified in advance. Exploratory analyses identified the two motifs, ACTAGGGTATAG and a CTC[T]GGGTTAGG-like sequence, and aligned 3-kb flanks with blastn.
- **Outputs:** Distance from a sequence end and orientation for each locus. Border position for each chromosome end, and number of distinct flanks for each motif.

### E4. Sequence data from living mushroom lines show that repeats encoding the domain can become joined to new DNA at a fixed border.

In *Pleurotus pulmonarius* and *Pisolithus*, the repeat unit starts at a fixed inner border, so reads that span this border reveal whether the unit has been joined to different DNA. PacBio HiFi long reads from one *Pleurotus* strain contained 131 rare junctions at the border, most of them new, compared with 1–6 at control positions inside the unit (Fig. 5a). Almost all junction reads from this strain were nonreciprocal (223, compared with 2 reciprocal reads), which argues against an exchange of chromosome tips. In *Pisolithus*, junction formation was followed through one cross, in which only some siblings inherited a 400-kb chromosome tip that carries the unit. An unlinked copy of the unit formed new junctions in 9 of 11 siblings with this tip, compared with 0 of 9 without it (Fig. 5b). This cosegregation implicates the tip as a whole in forming junctions at a separate locus. The TLH domain, which the unit encodes, may make such junctions by cutting and rejoining DNA at the border (Fig. 1a).

![Two column charts above a DNA map and small chromosomes show 131 rare junctions at the repeat's fixed border against 1–6 at control positions in one Pleurotus strain, and new junctions at an unlinked repeat in 9 of 11 Pisolithus siblings with a 400-kb chromosome tip against 0 of 9 without it.](figures/ev-joints-chart.svg)

**Fig. 5.** Repeats encoding the telomere-linked helicase (TLH) domain can become joined to new DNA at their fixed start (border). (a) Long reads from one *Pleurotus* strain contained 131 rare junctions at the border, most of them new, compared with 1–6 at control positions inside the repeat (maximum plotted). (b) In one *Pisolithus* cross, an unlinked repeat, carried at a separate locus by all 20 siblings shown, formed new junctions in 9 of 11 siblings (82%) that inherited a repeat-bearing 400-kb chromosome tip, compared with 0 of 9 control siblings without this tip.

**Limitations.** The junctions could come from host DNA repair rather than the TLH domain. Most fungal cultures with intact TLH genes showed no such junctions, and even *Pisolithus* siblings without new junctions carried the domain.

- **Data:** PacBio HiFi sequencing reads; Pisolithus sibling genomes; Fungal culture sequencing data
- **Inputs:** PacBio HiFi sequencing runs from one *Pleurotus* strain (PRJNA1285080). Sequence data from a set of *Pleurotus* spore lines and from 40 *Pisolithus microcarpus* siblings (PRJNA1274373). Separate sets of 60,263 unit borders from cultures with intact genes and 157 scorable junctions between tandem units from 42 genera.
- **Method:** Junctions in long reads were counted at the inner border of the unit and at control positions inside it, and junction reads were classified as reciprocal or nonreciprocal. The second count used raw reads, and one of its sets of control positions was exploratory. Junction formation was compared with genotype in the *Pleurotus* spore lines and in the 20 *Pisolithus* siblings that carry the unlinked copy. Junctions between tandem units were scored for a fixed DNA end and, in an exploratory analysis, for microhomology.
- **Outputs:** Junction count for each position in the unit, and reciprocity for each junction. Inheritance of the chromosome tip and junction formation at the unlinked copy for each sibling.

## Validation

_None._

## Follow-ups

*If fungal telomere-linked helicases contain the catalytic fold of tyrosine recombinases and topoisomerase IB…*

### Q1. Do fungal subtelomeric repeats move as single strands, peeled off the chromosome by their own helicase?

Chromosome tips may harbor a distinct kind of transposon, released by one cut. The recombinase-like domain could nick a repeat’s inner border, hold the 3′ end while the helicase unwinds to the telomere, and then attach the freed strand elsewhere. Some plant Helitron transposons also encode a helicase and a DNA-cutting enzyme [7], and a bacterial conjugation protein nicks and unwinds one strand for transfer [8]. Similar one-way transfer might explain why the repeats favor chromosome ends and show nonreciprocal junctions in one *Pleurotus* strain.

### Q2. Can the recombinase-like domain heal broken chromosomes by attaching a repeat that already carries a telomere?

Seemingly selfish DNA may persist by rescuing chromosomes that have lost an end. Telomere-associated repeats can heal broken ends [9] in *Drosophila*, and budding yeast lacking telomerase copy Y′ repeats onto short telomeres through sequence pairing [10]. A repeat with its own joining enzyme could cap breaks that lack matching sequence, leaving varied junctions like those in one *Aspergillus* genome. An answer might show that fungi rebuild chromosome ends with a relative of the enzyme that makes hairpin telomeres [11] in the bacterium *Agrobacterium*.

## Data sources

### D1. Aspergillus chevalieri M1 genome

Finished *Aspergillus chevalieri* M1 assembly, eight chromosomes with all 16 ends reaching telomere repeats (AP024416-AP024423)

- [GCA_016861735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016861735.1/)
- [GCF_016861735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016861735.1/)

### D2. AlphaFold DB models

Predicted structures of mold, basidiomycete, fission-yeast, and Y’ family members

- [A0A0C3S111](https://www.uniprot.org/uniprotkb/A0A0C3S111)
- [A0A066X8E0](https://www.uniprot.org/uniprotkb/A0A066X8E0)
- [AF-A0A2H3SK62-F1](https://alphafold.ebi.ac.uk/entry/A0A2H3SK62)
- [B8LZQ1](https://www.uniprot.org/uniprotkb/B8LZQ1)
- [Q4WL60](https://www.uniprot.org/uniprotkb/Q4WL60)
- [A0A4U0WIM7](https://www.uniprot.org/uniprotkb/A0A4U0WIM7)
- [A0A4U7KWP1](https://www.uniprot.org/uniprotkb/A0A4U7KWP1)
- [A0A0D7A647](https://www.uniprot.org/uniprotkb/A0A0D7A647)
- [A0A7H9HTH1](https://www.uniprot.org/uniprotkb/A0A7H9HTH1)
- [AF-A6R331-F1](https://alphafold.ebi.ac.uk/entry/A6R331)
- [Q1RKN3](https://www.uniprot.org/uniprotkb/Q1RKN3)
- [P0CT33](https://www.uniprot.org/uniprotkb/P0CT33)
- [E3RMS3](https://www.uniprot.org/uniprotkb/E3RMS3)
- [A0A4U0WJA0](https://www.uniprot.org/uniprotkb/A0A4U0WJA0)
- [A0A4Q4PW43](https://www.uniprot.org/uniprotkb/A0A4Q4PW43)
- [A0A9P8JU72](https://www.uniprot.org/uniprotkb/A0A9P8JU72)
- [P0CX20](https://www.uniprot.org/uniprotkb/P0CX20)
- [AF-A6ZPL6-F1](https://alphafold.ebi.ac.uk/entry/A6ZPL6)

### D3. PDB reference chains

Tyrosine recombinase and topoisomerase IB structures used as comparison panels

- [1CRX](https://www.rcsb.org/structure/1CRX)
- [1P7D](https://www.rcsb.org/structure/1P7D)
- [1A0P](https://www.rcsb.org/structure/1A0P)
- [1AIH](https://www.rcsb.org/structure/1AIH)
- [1FLO](https://www.rcsb.org/structure/1FLO)
- [2A3V](https://www.rcsb.org/structure/2A3V)
- [6EMZ](https://www.rcsb.org/structure/6EMZ)
- [2V6E](https://www.rcsb.org/structure/2V6E)
- [5JK0](https://www.rcsb.org/structure/5JK0)
- [5HXY](https://www.rcsb.org/structure/5HXY)
- [4E0G](https://www.rcsb.org/structure/4E0G)
- [1AE9](https://www.rcsb.org/structure/1AE9)
- [3NKH](https://www.rcsb.org/structure/3NKH)
- [5VFZ](https://www.rcsb.org/structure/5VFZ)
- [3UXU](https://www.rcsb.org/structure/3UXU)
- [5C6K](https://www.rcsb.org/structure/5C6K)
- [4A8E](https://www.rcsb.org/structure/4A8E)
- [1A31](https://www.rcsb.org/structure/1A31)
- [1K4T](https://www.rcsb.org/structure/1K4T)
- [2H7F](https://www.rcsb.org/structure/2H7F)
- [2F4Q](https://www.rcsb.org/structure/2F4Q)
- [1A41](https://www.rcsb.org/structure/1A41)
- [3IGC](https://www.rcsb.org/structure/3IGC)

### D4. UniProtKB Y’ proteins

*Saccharomyces cerevisiae* S288C Y’ helicase proteins checked for catalytic residues

- [P0CX20](https://www.uniprot.org/uniprotkb/P0CX20)
- [P40105](https://www.uniprot.org/uniprotkb/P40105)
- [P0CX14](https://www.uniprot.org/uniprotkb/P0CX14)
- [O13559](https://www.uniprot.org/uniprotkb/O13559)
- [P0CX21](https://www.uniprot.org/uniprotkb/P0CX21)
- [P53819](https://www.uniprot.org/uniprotkb/P53819)
- [P0CX15](https://www.uniprot.org/uniprotkb/P0CX15)
- [P0CX22](https://www.uniprot.org/uniprotkb/P0CX22)
- [P40434](https://www.uniprot.org/uniprotkb/P40434)
- [P40889](https://www.uniprot.org/uniprotkb/P40889)

### D5. Pfam-A families

Protein family profiles for tyrosine recombinases and helicase domains

- [PF00589](https://www.ebi.ac.uk/interpro/entry/pfam/PF00589/)
- [PF00270](https://www.ebi.ac.uk/interpro/entry/pfam/PF00270/)
- [PF00271](https://www.ebi.ac.uk/interpro/entry/pfam/PF00271/)

### D6. UniRef100 and NCBI NR

Fungal protein sequences searched for family members and residue counts

## References

1. Yamada et al. 1998, Journal of Biological Chemistry. “Y′-Help1, a DNA Helicase Encoded by the Yeast Subtelomeric Y′ Element, Is Induced in Survivors Defective for Telomerase.” Telomerase-deficient *tlc1* yeast survivors expressed Y’ elements and produced Y'-Help1, a Y'-encoded protein demonstrated to possess DNA helicase activity. [Link](https://doi.org/10.1074/jbc.273.50.33360)
2. Louis & Haber 1992, Genetics. “The structure and evolution of subtelomeric Y' repeats in *Saccharomyces cerevisiae*.” *Saccharomyces cerevisiae* Y’ repeats carried two ORFs with only RNA-helicase-like homology; the elements’ structure and distribution suggested a mobile-element origin, though they now apparently move by recombination. [Link](https://doi.org/10.1093/genetics/131.3.559)
3. Dallery et al. 2017, BMC Genomics. “Gapless genome assembly of *Colletotrichum higginsianum* reveals chromosome structure and association of transposable elements with secondary metabolite gene clusters.” Three conserved repeat families carrying helicase and DUF3505 domains occupied all 24 *Colletotrichum higginsianum* subtelomeres and were classified as telomere-associated transposable elements. [Link](https://doi.org/10.1186/s12864-017-4083-x)
4. Rehmeyer et al. 2009, Current Genetics. “The telomere-linked helicase (TLH) gene family in *Magnaporthe oryzae*: revised gene structure reveals a novel TLH-specific protein motif.” Revising the gene structure of the telomere-linked helicase family in *Magnaporthe oryzae* revealed a novel TLH-specific protein motif. [Link](https://doi.org/10.1007/s00294-009-0240-3)
5. Farman et al. 2014, Subtelomeres (Springer). “Subtelomere Organization, Evolution, and Dynamics in the Rice Blast Fungus *Magnaporthe oryzae*.” A chapter on *Magnaporthe oryzae* subtelomeres that proposed, as one of two alternatives, that fungal telomere-linked helicase genes are perhaps carried to chromosome ends by some kind of transposon activity. [Link](https://doi.org/10.1007/978-3-642-41566-1_4)
6. Salimi et al. 2024, bioRxiv. “Characterization and Organization of Telomeric-Linked Helicase (TLH) Gene Families in *Fusarium oxysporum*.” In four *Fusarium oxysporum* strains, telomere-linked RecQ helicase genes carried a TLH domain, C2H2 and RecQ helicase motifs, clustering phylogenetically with known TLHs. [Link](https://doi.org/10.1101/2024.02.27.582403)
7. Kapitonov and Jurka 2001, Proceedings of the National Academy of Sciences. “Rolling-circle transposons in eukaryotes.” Helitrons were identified in *Arabidopsis*, rice, and *Caenorhabditis elegans*, and autonomous copies encoded a 5′-to-3′ helicase and a nuclease/ligase resembling those of rolling-circle replicons. [Link](https://doi.org/10.1073/pnas.151269298)
8. Ilangovan et al. 2017, Cell. “Cryo-EM Structure of a Relaxase Reveals the Molecular Basis of DNA Unwinding during Bacterial Conjugation.” A bacterial conjugative relaxase used two conformations, one to nick the transferred strand and attach to its 5′ end and one to unwind the DNA. [Link](https://doi.org/10.1016/j.cell.2017.04.010)
9. Biessmann et al. 1990, Cell. “Addition of telomere-associated HeT DNA sequences ‘heals’ broken chromosome ends in Drosophila.” Two *Drosophila melanogaster* chromosomes broken at different places were healed by the same telomere-associated HeT sequence, apparently without homologous recombination. [Link](https://doi.org/10.1016/0092-8674%2890%2990478-w)
10. Churikov et al. 2014, PLoS Genetics. “Rad59-Facilitated Acquisition of Y′ Elements by Short Telomeres Delays the Onset of Senescence.” In telomerase-negative yeast, short telomeres paired with internal telomere-like tracts and acquired Y′ elements and terminal repeats by nonreciprocal translocation, which delayed senescence. [Link](https://doi.org/10.1371/journal.pgen.1004736)
11. Huang et al. 2025, PLoS ONE. “Conversion of a telomere resolvase into a Cre-like site-specific recombinase.” Mutations converted the *Agrobacterium tumefaciens* hairpin telomere resolvase TelA, whose catalytic domain is related to those of tyrosine recombinases and topoisomerase IB, into a site-specific recombinase. [Link](https://doi.org/10.1371/journal.pone.0328478)

## Related conjectures

- [239. Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature](../../06-mobile-dna/239-telomere-tipped-t-dnas-in-root-bacteria/conjecture.md)
- [206. A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes](../../06-mobile-dna/206-mobile-element-with-two-integrases/conjecture.md)
- [12. A gut phage recombinase may shuffle nonidentical repeats within a gene](../../05-genome-rearrangement/012-shuffling-within-a-phage-gene/conjecture.md)
- [198. Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases](../../05-genome-rearrangement/198-homing-endonucleases-and-recombination-hot-spots/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/117

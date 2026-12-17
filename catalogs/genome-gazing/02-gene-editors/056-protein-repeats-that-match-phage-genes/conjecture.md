---
id: 56
title: "Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Phages", "DNA/RNA binding", "Immunity and defense", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Repeat proteins", "Antiviral defense", "DNA-binding proteins", "Phage biology", "Microbiology", "Anti-phage defense", "DNA recognition code", "Tandem repeats", "Planctomycete bacteria and their phages", "Microbes", "Proteins", "Genes and RNA", "Genomes", "Protein databases", "Structures", "DNA reads"]
related: [59, 234, 51, 276]
version: 3
released_at: "2026-12-17T16:19:23Z"
source: "https://conjectures.claude.com/genome-gazing/56"
---

# 56. Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons

## Teaser

Bacterial immune systems could target specific viral genes without the guide RNAs used by CRISPR.

## Significance if true

To recognize a phage, bacteria with CRISPR systems store fragments of its DNA and transcribe them into guide RNAs. If the conjecture is correct, some bacterial proteins would recognize a phage gene without any guide, using an array of repeats that each match a few codons. This array could defend the cell by directing a nuclease or methyltransferase to that gene. Some cells would thus carry viral sequence information in protein as well as in nucleic acid.

## Summary

Sequence-specific antiphage nucleases are classed as either guided by nucleic acids or, like restriction enzymes, dependent on DNA modification [1]. Bacterial genomes and metagenomes now reveal nuclease-fused translocases that resemble type ISP restriction enzymes [2] but carry an array of DUF17194 (Pfam PF42280) repeats in place of the methyltransferase and target-recognition domains (Fig. 1a). Target sequences were predicted from the amino acids of these and other translocase-borne arrays, using a trained code analogous to that of TAL effectors [3]. Of 170 families of related arrays not used in training, 12 loosely matched a phage gene, compared with about 1 for scrambled arrays, whose repeats were shuffled or swapped between arrays (Fig. 1b). Ten of the 12 matches lay in phage head genes, and prediction accuracy exceeded chance most clearly at the first two bases of codons. A minority of the arrays may thus recognize phage genes, often head genes, through repeats that match the first two bases in each of three consecutive codons.

![A restriction enzyme that cuts phage DNA is drawn above a planctomycete enzyme whose DUF17194 repeats may each match the first two bases of three codons in a phage gene, with bars showing 12 of 170 array families matching against about 1 when scrambled, and 52% of hidden bases predicted against 27% by chance.](figures/figure.svg)

**Fig. 1.** Some arrays of the protein repeat DUF17194 may recognize phage genes. (a) In a planctomycete enzyme, an array replaces the methyltransferase and target-recognition domains of type ISP restriction enzymes, which cut DNA. Each repeat is proposed (dashed lines) to match the first two bases (gold) of three consecutive codons, often in a head gene, although binding and cleavage are untested. (b) A trained code predicted targets from the repeats’ amino acids. Of 170 families of related arrays excluded from training, 12 matched phage genes (10 in head genes), compared with about 1 for scrambled arrays, whose repeats were shuffled or swapped between arrays. Matches were loose, with 68% of bases as predicted, versus 63% at the best sites of similarly long unmatched arrays. (c) In another search, each codon was hidden in turn. For the 20 families that still matched, the code correctly predicted 52% of 488 hidden first and second codon bases, compared with 27% expected by chance from base frequencies.

## Outcome

_None._

## Evidence

### E1. Phage gene sequences contain loose matches, often in head genes, to the targets predicted for a minority of DUF17194 arrays.

Possible targets of translocase-borne DUF17194 arrays were sought in phage genes of any function [4], using a code that predicts bases from the amino acids of each repeat. The code was trained on inferred, rather than measured, target sites and then applied to 170 families of related arrays, in three sets held out from training. Of these families, 12 scored above the cutoff for a match, compared with about 1 when the arrays were scrambled (Fig. 2a). Because scrambled arrays retain natural repeats, this control argues against base composition as the cause of the excess. The excess recurred when the same arrays were used to search unannotated phage DNA, so it does not depend on gene annotation or an assumed reading frame. The 12 matches to phage genes were loose, with 68% of bases as predicted, only slightly more than at the best sites of unmatched arrays of similar length (63%; Fig. 2a). Nevertheless, 10 of the 12 lay in head genes, compared with 4 of the 50 best sites of scrambled arrays (Fig. 2b). A further search with long arrays also favored head genes, although fewer than half of its matches lay in them. The possible targets are therefore often, but not always, head genes.

![Under drawings of a loose match (68% of bases as predicted, against 63% for unmatched arrays) and of a phage head gene, bars show 12 of 170 array families with a match against about 1 when scrambled, and 10 of 12 matches in head genes against 4 of 50 control sites.](figures/ev-heldout-chart.svg)

**Fig. 2.** Targets predicted for a minority of DUF17194 arrays loosely match phage genes, often head genes. (a) A trained code predicts target bases from each protein repeat (letters). Of 170 families of related arrays excluded from training, 12 matched (scored above the cutoff), compared with about 1 for scrambled arrays, whose repeats were shuffled or swapped between arrays. Matches had 68% of bases as predicted, versus 63% at the best sites of similarly long unmatched arrays. (b) Head genes contained 10 of the 12 matches (83%), compared with 4 of the 50 best sites of scrambled arrays (8%).

**Limitations.** The matches could reflect small biases in the code, which works mainly on arrays resembling its training set. The intended decisive test, a separate head-gene search, found fewer matches than predicted in all three array sets.

- **Data:** GTDB release 232; IMG/VR v4 phages; public metagenome assemblies
- **Inputs:** Arrays of the 74-residue DUF17194 repeat, from GTDB release 232 genomes and public metagenome assemblies, formed 47 training families (348 repeats) and 170 held-out families (274 arrays). The main search covered 4.1 billion codons from IMG/VR v4 phages [4] and planctomycete integrated elements. Further searches covered head genes, gene sets of equal size (60.9 million codons each), bacterial genes, and unannotated phage DNA (10.2 or 21.4 Gb).
- **Method:** The code, a custom kernel logistic model that predicts nine bases from 12 residues of each repeat, was trained by alternately locating sites and refitting. A match on either strand required a corrected score above 4 natural-log units. Head genes (major capsid, portal, or head protease) were identified with Pfam and HH-suite. The code, cutoff, gene collections, controls, and decisive test were specified in advance, whereas pooling of the three sets and the focus on head genes were exploratory. The reading frame was taken from an observed match.
- **Outputs:** Each array family and each scrambled array was assigned a score, a best site, a strand, and a target gene family.

### E2. In phage genes, held-out DUF17194 arrays predict first and second codon bases better than chance, even when these bases are hidden from the search.

To test the DUF17194 code on bases that could not influence the search, each codon of a phage site was hidden in turn, and the site was located from the remaining codons. In the 20 held-out families that still gave a match without the hidden codon, the code correctly predicted 52% of the 488 bases hidden at first and second codon positions, compared with 27% by chance (Figs. 1c, 3). The code assigns three codons, and thus six such positions, to each repeat, and accuracy exceeded chance at all six. In a separate analysis, accuracy at these positions was lower (35–46%) but still exceeded chance more clearly than did accuracy at third positions. As a further control, the reading frame and the spacing (bases per repeat) were varied in the first held-out set. Eight families matched head genes in the proposed frame at nine bases per repeat, whereas no other combination tested gave a match. Predicted structures of protein–DNA complexes had the same spacing, with a median of 9.0 base pairs per repeat. Together, these results fit a model in which a repeat matches the first two bases in each of three consecutive codons, a gapped pattern like that of RNA-guided VIPR systems [5] (Fig. 1a).

![Under a drawing of a DUF17194 repeat array predicting two bases of a hidden codon in a phage gene, two bars show that held-out arrays correctly predict 52% of 488 hidden first and second codon bases, against 27% expected by chance.](figures/ev-hidden-chart.svg)

**Fig. 3.** Arrays of DUF17194 protein repeats predict hidden bases in phage genes better than chance. At top, each codon (bases 1–3) of a matched site is hidden in turn, and the site is located from the remaining codons. A trained code then predicts the hidden codon’s first and second bases from the repeat’s amino acids. Below, bars show that the code correctly predicted 52% of 488 hidden bases, compared with 27% expected by chance from base frequencies. Only the 20 held-out array families that still matched without the hidden codon are included.

**Limitations.** The arrays could detect phage proteins rather than genes, because a codon’s first two bases nearly determine its amino acid. A test of silent (synonymous) bases favored protein over DNA as the target.

- **Data:** IMG/VR v4 phages; public metagenome assemblies; predicted protein-DNA complexes
- **Inputs:** The 170 held-out families were compared with phage capsid and portal genes from IMG/VR v4 [4] and public metagenome assemblies. The strand test also used the training sites (39 sense and 8 antisense), and spacing was measured in 57 predicted complexes of 14 repeat proteins with DNA.
- **Method:** Scores were recomputed without each codon, and hidden bases were weighted over the alleles of each site. Accuracy at each position was compared by permutation with the base frequency at that position. The separate analysis used a second program, which scored third bases in the 16 best-scoring families of the first set. Nine combinations of frame and spacing (8, 9, or 10 bases) were tested in the first set by shifting the scoring matrix. A custom program retrained the code on one strand and scored the other, and ESMFold2 predicted the complexes. The silent-base test located sites in synonymously recoded head genes and then scored the natural silent bases. The silent-base test was exploratory.
- **Outputs:** Accuracy was recorded for each hidden position, matching families were counted for each frame, spacing, and strand, and base pairs per repeat were measured in each complex.

### E3. In planctomycete genomes, translocase-borne DUF17194 arrays accompany a nuclease or a predicted methyltransferase, and the two forms appear to match different classes of capsid gene.

In a survey of genomes and metagenomes, a minority of DUF17194 arrays lay on translocases. These array-bearing enzymes occur mostly in planctomycetes and take two forms. The nuclease-fused form (297 of 2,378 DUF17194 genes) joins the translocase to an Mrr nuclease, as type ISP restriction enzymes do [2], but carries the array in place of their methyltransferase and target-recognition domains. The methyltransferase-linked form lacks the nuclease and is usually encoded beside a predicted methyltransferase (30 of 41 loci, compared with 0 of 59 nuclease-fused loci). Arrays of both forms were compared with two classes of capsid gene: those of prophages and those of resident operons, which are chromosomal clusters of head genes that lie among housekeeping genes and mostly lack tail genes. Eight families of nuclease-fused arrays gave a match, all to prophages. By contrast, 15 methyltransferase-linked families matched resident operons and only 3 matched prophages (*P* = 0.0001 between forms; Fig. 4). However, methyltransferase-linked arrays also matched free phages, with scores similar to or higher than those for resident operons. One untested explanation for the difference between forms is that a methyltransferase, unlike a nuclease, can target phage genes that have relatives in a resident operon without cleaving the host chromosome.

![Bars in a grid of two enzyme forms by two capsid gene classes show that 8 nuclease-fused array families match prophages and none match resident operons, whereas 3 methyltransferase-linked families match prophages and 15 match resident operons, and none of 127 scrambled arrays matches either class.](figures/ev-loci-chart.svg)

**Fig. 4.** Two forms of translocase-borne DUF17194 repeat array appear to match different capsid-gene classes. Bars count families of related arrays (including those used to train target prediction) whose predicted targets match capsid genes. Eight nuclease-fused and 3 methyltransferase-linked families matched prophages (left), whereas 0 and 15, respectively, matched resident operons (right), which are chromosomal head-gene clusters mostly lacking tail genes. Fisher’s exact test compares the forms. Scrambled arrays, which are methyltransferase-linked arrays with rearranged repeats (letters), matched neither class. Natural methyltransferase-linked arrays lie beside a predicted methyltransferase at 30 of 41 loci and also matched free phages (not plotted).

**Limitations.** The difference between forms could reflect host range, because most methyltransferase-linked loci come from two bacterial families. A defense role is uncertain: neither avoidance of self-targeting nor co-occurrence with matching phages exceeded chance.

- **Data:** GTDB release 232; IMG/VR v4 phages; NCBI SRA long reads (D5)
- **Inputs:** The 2,378 DUF17194 genes came from GTDB release 232 and public metagenomes, and head operons were surveyed in 2,629 planctomycete genomes. Arrays were compared with 2,549 capsid genes from 1,373 genomes and with IMG/VR v4 phages [4]. One PacBio HiFi metagenome run (SRR29483437) and soil nanopore runs supplied the long reads.
- **Method:** Domains were identified with Pfam, and the methyltransferase was identified by its fold. A capsid gene family was assigned to prophages if tail or replication genes usually lay nearby, and to resident operons if they rarely did and the family occurred in at least 10 genomes. Capsid scores were not corrected for database size, and the cutoff of 18 natural-log units was lowered for the comparison without training arrays. Counts were compared by Fisher’s exact test.
- **Outputs:** The analysis recorded the domains and neighbors of each gene, the class of each capsid family, and the best score for each array and capsid gene.

### E4. Phage gene sequences also contain loose matches for about 3% of array families of the unrelated helicase-associated (HA) repeat.

HA arrays lie at the end of the same kind of translocase as DUF17194 arrays, with or without a recognizable nuclease domain. A code trained for these arrays, again with three codons per repeat, was used to search conserved segments of phage genes (Fig. 5a). Of 979 held-out families, 32 gave a match, compared with 2.2 on average for scrambled arrays (Fig. 5b). The HA matches were loose, with about 60% of bases as predicted, compared with about 50% for the best scrambled arrays. Nevertheless, with one repeat hidden from the search, three of its residues faced the base expected from known protein–DNA chemistry in over half of cases (second follow-up sample included), compared with under a quarter for scrambled arrays. Three separately built codes also gave modest excesses of matches in phage but not bacterial DNA, further arguing against chance as the source of matches for a small minority of HA arrays. If these arrays bound mRNA or protein, they should match only one strand, but 25 of the 32 matches were antisense and 7 were sense (Fig. 5b). Both counts exceeded those for scrambled arrays (1.8 and 0.4, respectively), and a code trained on one strand predicted bases on the other. Double-stranded DNA is thus more clearly favored as the target of HA arrays than of DUF17194 arrays.

![Beside a drawing of an HA array and a scrambled control, whose predicted targets are sought on both strands of a phage gene, bars show that 32 of 979 array families match against 2.2 for scrambled arrays, 25 against 1.8 on the antisense strand and 7 against 0.4 on the sense strand.](figures/ev-ha-chart.svg)

**Fig. 5.** Phage genes loosely match the predicted targets of about 3% of helicase-associated (HA) repeat array families. (a) Targets predicted from HA arrays and from scrambled controls, whose repeats (letters) were rearranged, were sought on both strands of phage genes. (b) Of 979 families not used to train the prediction, 32 matched, compared with a mean of 2.2 for scrambled controls. Of these matches, 25 were antisense and 7 were sense, compared with means of 1.8 and 0.4, respectively, for scrambled controls. The excess on both strands favors double-stranded DNA as the target.

**Limitations.** Sequence matches alone do not establish phage immunity, of which three tests found no sign. Follow-up samples fell short: one gave 2 matches where 8 were expected, and the other failed four of seven tests.

- **Data:** Pfam (D4); GTDB release 232; IMG/VR v4 phages
- **Inputs:** GTDB release 232, JGI metagenome assemblies, and Logan supplied the HA arrays (Pfam PF03457), including 979 held-out families and two follow-up samples (171 and 230 families). The main search covered 1.1 million conserved segments from 2.28 million phage records in IMG/VR v4 [4]. The three separately built codes were tested on 1,206 arrays, 360 phage records and 5.8 Mb of bacterial DNA.
- **Method:** In a custom program, neural models predicted bases from 10 residues of each repeat. This code was fixed before the held-out families were scored, and a match required a corrected score above 4 natural-log units. Pooling of the held-out sets was exploratory, and one set on its own matched less often than expected. The three separately built codes were trained on sites inferred by the main search and were applied in all six frames to records selected with scrambled arrays, with a cutoff at the 99.9th percentile of scrambled scores.
- **Outputs:** Each HA array family and each control was assigned a score, a best site, a strand, and a target gene family.

## Validation

_None._

## Follow-ups

*If some arrays of the bacterial protein repeat DUF17194 recognize phage genes…*

### Q1. Do arrays acquire phage targets three codons at a time, by borrowing repeats from other arrays?

Some bacteria may have protein-based immune memories that, unlike CRISPR spacers, cannot be copied from the invader. Most DUF17194 arrays lack a translocase and could supply spare repeats, letting selection extend a weakly protective match by three codons per repeat. Sea lampreys likewise build immune receptors from a bank of repeats [6], and recombination between two *Salmonella* genes created a new restriction specificity [7]. Tracing repeats to their donors could show whether bacteria keep a library of parts for recognizing new viruses.

### Q2. Do methyltransferase-linked arrays regulate the phage-like head operons found in planctomycete chromosomes?

Proteins that recognize viruses could also let a cell control viral genes it has kept. Some arrays encoded beside a predicted methyltransferase appear to match both phages and these operons, and the arrays’ nuclease-free translocase might spread methylation nearby. In *Escherichia coli*, methylation can set heritable expression states [8], and in mammalian embryonic stem cells, zinc-finger proteins recognizing retroviral sequences help direct methylation to a neighboring promoter [9]. An answer could show whether bacteria, like mammals, use repeat proteins to place epigenetic marks.

## Data sources

### D1. IMG/VR v4 phage records

Phage records searched; records holding the 12 matched sites (one, IMGVR_UViG_2936177252_000001, holds a head-gene cluster from the genome of the cultured bacterium *Posidoniimonas corsicana*) and the temperate phage matched by a *Zavarzinella* array (IMGVR_UViG_3300047160_008438, IMGVR_UViG_2936177252_000001, IMGVR_UViG_3300033571_018003, IMGVR_UViG_3300004481_000270, IMGVR_UViG_3300017991_000506, IMGVR_UViG_3300025848_000582, IMGVR_UViG_3300029267_001685, IMGVR_UViG_3300037308_000041, IMGVR_UViG_3300028399_000037, IMGVR_UViG_3300036785_000111, IMGVR_UViG_3300005530_000814, IMGVR_UViG_3300047160_020815, IMGVR_UViG_3300045107_000301)

### D2. GTDB and GenBank genomes

Bacterial genomes searched for DUF17194 arrays; *Zavarzinella* genome and reads; *Methylobacter psychrophilus* genome with HA repeats

- [GCA_043744795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043744795.1/)
- [PRJNA781406](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA781406)
- [GCF_025583945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025583945.1/)

### D3. UniProt

One DUF17194 repeat protein and one example of the linked methyltransferase

- [A0A225D3W0](https://www.uniprot.org/uniprotkb/A0A225D3W0)
- [A0A354GYH7](https://www.uniprot.org/uniprotkb/A0A354GYH7)

### D4. Pfam

Protein family profiles for repeats and enzymes, including helicase-associated (HA) repeats

- [PF03457](https://www.ebi.ac.uk/interpro/entry/pfam/PF03457/)

### D5. NCBI SRA long reads

PacBio HiFi metagenome reads that include array-carrying bacteria

- [SRR29483437](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29483437)

## References

1. Hong & Bondy-Denomy 2026, PLoS Pathogens. “It’s not me, it’s you: Anti-phage nuclease specificity inside a bacterium.” Reviewed how anti-phage DNA-targeting systems distinguish self from invader, dividing sequence specificity into RNA/DNA-guided (CRISPR-Cas, argonautes) and modification-dependent classes (restriction-modification, phosphorothioation, BREX). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12904381/)
2. van Aelst et al. 2015, Nucleic Acids Research. “Mapping DNA cleavage by the Type ISP restriction-modification enzymes following long-range communication between DNA sites in different orientations.” Mapping of cleavage by single-chain LlaGI and LlaBIII, which combine Mrr nuclease, helicase-like translocase, and methyltransferase-recognition domains, showed nucleases activated distantly after collision without dimerizing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4666363/)
3. Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Showed that in *Xanthomonas* TAL effectors two hypervariable residues per tandem repeat recognize one DNA base pair, enabling predicted targets and designed artificial specificities. [Link](https://doi.org/10.1126/science.1178811)
4. Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a fourth database release of over 15 million uncultivated virus genomes and fragments in 8.7 million vOTUs, searchable by features or sequence similarity, with host predictions. [Link](https://doi.org/10.1093/nar/gkac1037)
5. Yoon et al. 2026, Science. “A noncontiguous code for RNA-guided DNA recognition at the origin of CRISPR-Cas.” Reported VIPR systems whose RNAs, built from alternating GGY/NN motifs, recognized double-stranded DNA through a noncontiguous gapped code and apparently targeted competing phages. [Link](https://doi.org/10.1126/science.aei0498)
6. Pancer et al. 2004, Nature. “Somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey.” In sea lampreys, a large bank of diverse leucine-rich repeat cassettes was available for insertion into an incomplete receptor gene, and individual lymphocytes expressed uniquely rearranged versions. [Link](https://doi.org/10.1038/nature02740)
7. Fuller-Pace et al. 1984, Proceedings of the National Academy of Sciences. “Genetic recombination can generate altered restriction specificity.” A recombinant of two *Salmonella* specificity genes (*hsdS*), isolated in *Escherichia coli*, took one variable region from each parent and conferred a restriction specificity unlike that of either parent. [Link](https://doi.org/10.1073/pnas.81.19.6095)
8. Casadesús and Low 2006, Microbiology and Molecular Biology Reviews. “Epigenetic Gene Regulation in the Bacterial World.” A review reported that inherited patterns of DNA adenine methylation could create distinct epigenetic states in *Escherichia coli* and governed phase variation at several loci. [Link](https://doi.org/10.1128/mmbr.00016-06)
9. Rowe et al. 2013, Development. “De novo DNA methylation of endogenous retroviruses is shaped by KRAB-ZFPs/KAP1 and ESET.” In mammalian embryonic stem cells, introduced endogenous retrovirus sequences directed methylation of a neighboring promoter. This methylation required a KRAB zinc-finger protein that recognized the sequences, plus two cofactors. [Link](https://doi.org/10.1242/dev.087585)

## Related conjectures

- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)
- [234. Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes](../../02-gene-editors/234-two-armed-zinc-finger-nucleases/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [276. A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps](../../02-gene-editors/276-gap-free-vipr-guides/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/56

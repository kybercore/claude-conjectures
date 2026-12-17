---
id: 282
title: "Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Phages", "RNA-guided systems", "Protein structure", "CRISPR", "Phages and archaeal viruses", "TnpB and Fanzor", "Nucleases", "Guide RNAs", "CRISPR biology", "Protein evolution", "Cas12f", "GIY-YIG nuclease", "RuvC loss", "Phages and integrated mobile elements of bacteria; hosts unassigned", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures"]
related: [189, 51, 283, 284]
version: 2
released_at: "2026-12-17T16:21:51Z"
source: "https://conjectures.claude.com/genome-gazing/282"
---

# 282. Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain

## Teaser

In all 33 full-length fusion proteins, the usual Cas12 nuclease domain (RuvC) lacks its first catalytic aspartate, whereas the GIY-YIG domain retains its active-site motif.

## Significance if true

CRISPR–Cas12 proteins find DNA targets with a guide RNA and cut them with a RuvC nuclease domain. In many lineages, RuvC has degenerated, leaving a protein that binds DNA without cutting it. However, some Cas12f-like phage proteins with a degenerate RuvC carry a fused GIY-YIG nuclease domain. If the conjecture is correct, this domain would instead cut their targets. These proteins would be the first natural CRISPR effectors known to use this type of nuclease. A protein could thus regain a lost activity by fusing with an unrelated enzyme.

## Summary

CRISPR effectors can acquire new nuclease domains: several have gained an HNH domain during evolution [1], and Cas9 has been fused to a GIY-YIG domain in the laboratory [2][3]. Sequences from phages and integrated mobile elements now reveal natural fusions of a GIY-YIG domain to a Cas12f-like core (Fig. 1a). In protein alignments, the first catalytic aspartate of RuvC is present in 22 of 25 active Cas12f1 proteins but missing from all 33 full-length fusions (Fig. 1b). By contrast, all 33 retain six residues of the GIY-YIG active-site motif, even though this domain as a whole has diverged widely. The fusion loci also have features of an RNA-guided system: most encode a predicted scaffold (the folded part of a guide RNA; Fig. 1c), and some carry CRISPR arrays with spacers that match candidate targets. These phage proteins may therefore use a guide RNA to find DNA but cut it with GIY-YIG instead of RuvC (Fig. 1a).

![Cas12f1 holds a guide RNA on DNA and cuts with RuvC, whereas a phage Cas12f-like protein with a degenerate RuvC is proposed to cut with its fused GIY-YIG domain, above bars showing that all 33 fusions lack the RuvC aspartate but keep the GIY-YIG motif and that most fusion loci have a predicted guide RNA scaffold.](figures/figure.svg)

**Fig. 1.** A Cas12f-like phage protein may cut DNA with a fused GIY-YIG nuclease domain, although cleavage has not been measured. (a) Active Cas12f1 (top) finds DNA with a guide RNA and cuts it with the RuvC nuclease (blue), whereas the fusion protein (bottom) has a degenerate RuvC (gray) and may use GIY-YIG (orange) instead. Dashed outlines mark proposed features. (b) In alignments, RuvC’s first catalytic aspartate (D) is present in 22 of 25 active Cas12f1 proteins (control) but in none of 33 full-length fusions. All 33 retain six GIY-YIG active-site motif residues (circles). (c) RNA structure searches predict a shared scaffold (the folded part of a guide RNA) at 55 of 68 fusion loci and 372 of 558 loci of unfused relatives, which lack GIY-YIG. This scaffold matches none of 969 other Cas12 loci (control), which encode Cas12f and Cas12m-like proteins. Counts include loci used to build the scaffold model.

## Outcome

_None._

## Evidence

### E1. Protein alignments show that RuvC is degenerate in all 33 full-length Cas12f-like fusions, whereas the GIY-YIG active-site motif is intact.

In profile alignments, the core of a representative fusion matched Cas12f1 (HHsearch probability 99.8%), which needs a zinc finger and three acidic RuvC residues to cut DNA. The first of these residues, the RuvC-I aspartate, was present in 22 of 25 active Cas12f1 proteins but missing from all 33 fusions, which also lacked the zinc finger and the RuvC-III catalytic motif (Fig. 2b). In some inactive relatives of Cas12f1, an HTH-like domain is predicted to replace these two parts [4]. The aspartate was likewise missing from all 40 unfused relatives (which lack GIY-YIG), so loss of the aspartate is not specific to the fusions. A lost acidic residue can be replaced by another, as in some related TnpB nucleases with rearranged catalytic sites [4], but the fusions did not conserve a substitute at the position where one would be expected. Beyond the core, the representative fusion had a C-terminal domain matching the GIY-YIG family T5orf172 (probability 98.2%). This domain appears to have been gained once, because 32 of the 33 fusions fall in one clade (branch support 0.999) and the domain has diverged together with the core (Mantel r = 0.48). The 33 domains now share only 39% identity on average, yet all retain six residues of the GIY-YIG active-site motif. According to one AlphaFold model of a homolog, two of these six residues (R395 and E423) correspond to residues critical for catalysis in the GIY-YIG nuclease I-TevI [5] (Fig. 2a). Conservation of the motif in such divergent domains argues against a loss of function.

![(a) A homolog’s predicted GIY-YIG domain is superposed on the solved I-TevI domain, with a TM-score of 0.50. (b) Three aligned proteins show the RuvC-I aspartate (22 of 25), zinc finger (74 of 77) and RuvC-III motif in active Cas12f1 but in none of 33 fusions, all of which keep six GIY-YIG active-site residues, while unfused relatives also lack the aspartate and zinc finger.](figures/ev-residues-chart.svg)

**Fig. 2.** Protein alignments show that fusions of a Cas12f-like core to a GIY-YIG domain have a degenerate RuvC nuclease domain. (a) A homolog’s predicted GIY-YIG domain (orange, AlphaFold DB A0A6N7XIU3) is superposed on the solved catalytic domain of the I-TevI R27A mutant (gray, PDB 1LN0). The TM-score is 0.50, normalized by the solved structure’s length. Unaligned parts are pale, and dots mark Arg152 and Glu177 and their counterparts in I-TevI. The homolog is 30.4% identical over 13% of the fusion. (b) Numbers count proteins with each site, using larger comparison sets for the zinc finger. Active Cas12f1 (top), the control, needs the three marked sites to cut DNA. All 33 full-length fusions (middle) lack these sites but retain six residues of the GIY-YIG active-site motif (circles), although their GIY-YIG domains share only 39% identity on average. Unfused relatives (bottom), which have no GIY-YIG domain, also lack the RuvC-I aspartate and zinc finger. Domains are not to scale.

**Limitations.** Conserved active-site residues alone do not show that the fused domain cuts DNA. Six indirect tests did not find the genomic traces expected from cutting, and cleavage itself has not been measured.

- **Data:** Protein Data Bank; AlphaFold DB; Pfam
- **Inputs:** The alignments contained 33 full-length fusions (from 68 loci), 40 unfused relatives, 12 outgroup proteins, and 25 active Cas12f1 proteins. Zinc fingers were also sought in 312 unfused, 125 outgroup, and 77 Cas12f1 sequences. The structures were AsCas12f1 (PDB 8J12), I-TevI R27A (PDB 1LN0), and the model of a homolog (AlphaFold A0A6N7XIU3, 30.4% identical over 13% of the fusion). The Pfam profiles were PF10544 (T5orf172), PF01541 (GIY-YIG), and PF07282 (zinc finger).
- **Method:** In this exploratory analysis, fusions were grouped by single linkage at 90% identity and comparison sequences at 50% (40, 12, and 25 of these were drawn at random for the alignments), and domains were assigned with HHsearch. A substitute acidic residue was sought at AsCas12f1 position 364. The AlphaFold model was superposed on I-TevI with TM-align (TM-score about 0.5, normalized by I-TevI structure length). A tree of the cores was built with FastTree (LG), and a Mantel test with 999 permutations compared core and domain distances. Literature searches, which covered the supplements of the nearest studies [1][4] only in part, did not find this fusion, although Table S1 of [1] lists the representative fusion’s cluster.
- **Outputs:** RuvC and GIY-YIG active-site residues of each protein, a phylogeny of the cores, and zinc finger presence (found in 0 of 33 fusions, 0 of 312 unfused relatives, and 74 of 77 Cas12f1 sequences).

### E2. RNA structure searches predict a guide RNA scaffold in most fusion loci, suggesting that an RNA could still direct the Cas12f-like core to DNA.

Guide RNAs were sought by searching the region around each gene’s stop codon with a covariance (sequence and structure) model of a candidate scaffold joined to a CRISPR repeat. The model matched most loci of the fusions (55 of 68) and of their unfused relatives (372 of 558), but none of 969 other Cas12f and Cas12m-like loci. In the predicted RNA, the scaffold pairs with both ends of the repeat to form two pseudoknots (Fig. 3), one of which directly precedes the guide, as is common in Cas12 and TnpB RNAs [6]. Two patterns of substitution were consistent with this structure. First, paired bases covaried in several helices across the 165 RNAs from which the structure was inferred. Second, downstream copies of the repeat varied less at their two pairing ends than in the middle (changes at 16 of 540 versus 117 of 1,560 positions; *P* = 9 × 10⁻⁵; Fig. 3b). Together, these patterns suggest that the scaffold and the repeats are parts of one system rather than chance neighbors. The predicted RNA is also made. In stranded RNA from three studies, transcripts of two fusion lineages contained the scaffold, repeat, and spacer in the sense orientation, as did those of unfused relatives. Guided by the predicted RNA, the Cas12f-like core could bind a target without cutting it, as Cas12m2 does [7], and thereby position the GIY-YIG domain.

![Under a map of a fusion locus, in which arcs join the scaffold to both ends of the CRISPR repeat, columns show a predicted guide RNA scaffold at 55 of 68 fusion loci, 372 of 558 loci of unfused relatives and none of 969 other Cas12 loci, and changes at 3.0% of positions in the repeat’s pairing ends against 7.5% in its middle.](figures/ev-scaffold-chart.svg)

**Fig. 3.** A guide RNA scaffold is predicted at most loci encoding Cas12f-like–GIY-YIG fusions. Arcs on the map mark predicted pairing between the scaffold and both CRISPR repeat ends. (a) A sequence and structure model of the scaffold and repeat matched 55 of 68 fusion loci, 372 of 558 loci of unfused relatives lacking GIY-YIG, and none of 969 other Cas12 loci (control). Counts include loci used to build the model. (b) Downstream repeat copies varied less at their pairing ends (16 of 540 positions changed) than in the middle (control, 117 of 1,560).

**Limitations.** A scaffold shared with unfused relatives does not show that a guide directs the GIY-YIG domain. A separate analysis only partly confirmed the predicted RNA structure, finding covariation in one of three alignments.

- **Data:** Rfam 14.1; public sequencing reads (SRA, ENA)
- **Inputs:** The model was built from 51 sequences, 15 from fusions and 36 from unfused relatives. It was run on 68 fusion loci, 558 loci of unfused relatives, and 969 other loci (231 outgroup, 259 active Cas12f1, and 479 Cas12m-like). Rfam 14.1 (Bacteria and Archaea) supplied known RNA families.
- **Method:** In this exploratory analysis, a 146-column covariance model of the scaffold and first repeat was built and calibrated with Infernal 1.1.5, and cmsearch was run with an E-value cutoff of 10⁻⁴ (options --toponly and -Z 1). From each group at 70% identity, one RNA scoring at least 50 bits was aligned (27 from fusions and 138 from unfused relatives).
- **Outputs:** Scaffold presence and bit score for each locus, and base-pair counts for each helix in the alignment of 165 RNAs.

### E3. Genomic neighborhoods show that some fusion genes lie in phages or integrated elements and that some are followed by CRISPR arrays that could supply guides.

Of the 11 fusion loci with 4 kb of sequence on both sides, several carried genes typical of mobile elements: four had an integrase or recombinase gene, and two had phage genes, such as capsid and portal genes (Fig. 4a). These 11 loci did not contain any other *cas* gene. However, a CRISPR array of 4–15 repeats followed the fusion gene at 9 of the 22 nonredundant loci with enough downstream sequence (Fig. 4b). Where the fusion gene was intact, the array began within 100 nucleotides of its stop codon. In a larger, partly overlapping set that was scored separately, about half of the fusion loci (22 of 41) had an array of three or more repeats, and most of the rest had two repeats. At some loci, the predicted scaffold could therefore work with the multiple guides of an array, rather than with a single guide as in TnpB.

![Under maps of a fusion gene in a phage or integrated element and before a CRISPR array, bars show that 4 of 11 fusion loci have an integrase or recombinase gene, 2 have phage genes and none has another cas gene, and that CRISPR arrays follow 9 of 22 nonredundant fusions against 38 of 218 unfused relatives, or 22 of 41 against 34 of 72 in a partly overlapping set.](figures/ev-loci-chart.svg)

**Fig. 4.** Some Cas12f-like–GIY-YIG fusion genes lie in mobile elements or precede CRISPR arrays that could supply guides (maps are illustrative). (a) Of 11 fusion loci, 4 carry integrase or recombinase genes within 4 kb, 2 carry phage genes, and none carries another *cas* gene. (b) Among nonredundant loci (one per group at 90% identity), arrays follow 9 of 22 fusions and 38 of 218 unfused controls (relatives lacking GIY-YIG). In a partly overlapping set, arrays follow 22 of 41 fusions and 34 of 72 unfused controls, although these controls were scored with different programs.

**Limitations.** Nearby arrays do not show that guides direct GIY-YIG itself, because relatives lacking this domain also have arrays. Arrays were expected throughout the fusion family but were not found at all in 6 of 41 loci.

- **Data:** Logan; ENA and JGI IMG; NCBI assemblies; public sequencing reads (SRA, ENA)
- **Inputs:** The 68 fusion loci (50 groups at 90% identity) included 33 full-length fusions from Logan, ENA, JGI IMG, and NCBI assemblies. Their proteins were 25–100% identical to the representative fusion. The comparisons used 558 unfused, 231 outgroup, and 259 active Cas12f1 loci. The separately scored set comprised 41 fusion loci, chosen without regard to arrays, and 72 unfused relatives.
- **Method:** From each group at 90% identity, the locus with the most repeats and at least 500 nucleotides downstream was scored, including six loci outside the 33 full-length fusions. In this set, an array required four or more repeats, called by MinCED (default settings) or found as copies of the scaffold’s repeat 24–47 nucleotides apart. Frequencies were compared by Fisher’s exact test. Both 4-kb flanks were examined for *cas*, integrase, phage, and transposase genes, and neighbors were grouped into families with DIAMOND and a custom program. To find homing targets, first guides and reversed controls were searched against 4.3 Mb of related loci. The test for loci without arrays was preset, whereas the flanking-gene analysis was exploratory.
- **Outputs:** Repeat count and neighboring gene families for each locus, and numbers of matches for first guides and reversed controls.

### E4. Spacer searches find candidate DNA targets for the fusions’ arrays, and most of these targets lie next to a TTN motif.

If the arrays supply guides, their spacers should match other DNA, and the matched sites should share a short flanking sequence, the protospacer-adjacent motif (PAM). These predictions were tested in a main search and a second, partial search of viral and metagenomic assemblies, with reversed spacers as controls. In total, 14 of 201 spacers from fusion arrays matched DNA outside their source contig, whereas the reversed spacers had no matches (Fig. 5a). The sequence TTN (where N is any base) directly preceded 13 of these 14 matches (Fig. 5b). This proportion was higher than for unfused relatives (47 of 122 matches; *P* = 10⁻⁴) and higher than expected by chance (about one in ten). The 13 TTN matches came from three or four fusion lineages, mostly from one lake, and did not lie in any recognizable copy of the mobile element that carried the spacer. Together, the results support TTN as a genuine motif in these lineages. In a further search of 637 metagenome runs, TTN also preceded the matches of 67 of 80 fusion spacers, from 15 lineages, mostly of one subclade (Fig. 5b).

![Below a drawing of a CRISPR spacer matching a candidate target next to TTN, bars show that 14 of 201 fusion spacers and no reversed spacers matched other DNA, and that TTN preceded 13 of 14 fusion matches and those of 67 of 80 spacers in a further search, against 47 of 122 for unfused relatives and about one in ten by chance.](figures/ev-spacers-chart.svg)

**Fig. 5.** CRISPR spacers beside Cas12f-like–GIY-YIG fusion genes match candidate targets, mostly next to TTN (N, any base), a possible protospacer-adjacent motif (PAM). (a) Of 201 fusion spacers, 14 matched DNA outside their source contig, whereas reversed spacers (the same sequences read backward) had no matches. (b) TTN preceded 13 of these 14 matches (mostly from one lake), compared with 47 of 122 for unfused relatives, which lack GIY-YIG, and about one in ten expected by chance. In a further search of metagenomes, TTN preceded the matches of 67 of 80 fusion spacers.

**Limitations.** TTN could reflect the host’s spacer acquisition preference without being the fusions’ PAM. Fusion spacers matched less often than unfused relatives’ spacers (equally often in a larger search), so the matches do not show a role for GIY-YIG.

- **Data:** GTDB r232; IMG/VR v4.1; JGI metagenome assemblies; Logan
- **Inputs:** The main search used 142 fusion spacers and 638 spacers of unfused relatives. A second, partial search, which covered 43 Gb of IMG/VR and 520 of 668 JGI source assemblies, added 59 fusion spacers. The source loci came from GTDB r232 (199,247 proteomes), IMG/VR v4.1 (15.7 million contigs), 3,768 JGI assemblies, and 1.87 million metagenomic loci. A further search of 637 public metagenome runs used spacers from fusions (205), unfused relatives (452), host arrays (319), and type I-E control arrays (142).
- **Method:** Spacers, oriented by the Cas12f-like gene, and reversed spacers were searched against IMG/VR and their JGI source samples, allowing up to 10% mismatches and excluding array copies. Copies of the source element were sought on matched contigs by local alignment and DIAMOND blastx (E ≤ 10⁻⁵). The preset criteria of the main search were that spacers from several lineages with a degenerate RuvC match at least five times as often as reversed spacers and that at least half of the sites share a 5′ motif. The satellite test and the search of metagenome runs (two mismatches allowed) also had preset criteria, apart from the number of runs read per spacer, which was lower than specified.
- **Outputs:** Matched site, number of mismatches, 5′ flanking motif, and target type for each spacer, and numbers of matches for reversed spacers.

## Validation

_None._

## Follow-ups

*If some Cas12f-like phage proteins cut DNA with a fused GIY-YIG nuclease instead of RuvC…*

### Q1. Has the degenerate RuvC domain become the switch that turns on the GIY-YIG nuclease?

Gene fusion can supply a new nuclease, but not necessarily a way to control it. In prokaryotic Cas12f, guide–target pairing opens a lid in the RuvC domain [8], a step needed for activity. If the phage proteins retain this lid, its opening could switch on GIY-YIG instead, much as target recognition by a noncutting prokaryotic Argonaute triggers a partner nuclease [9]. An answer could show whether RuvC’s lid-based regulation can outlive its catalysis and pass to an unrelated replacement.

### Q2. Does a sequence preference in the GIY-YIG domain determine whether targets are cut or only silenced?

Guide RNAs largely determine what CRISPR proteins destroy, but a borrowed enzyme may add its own rules. Engineered fusions with the GIY-YIG domain of the phage T4 nuclease I-TevI prefer certain bases at the cut site [10]. If similarly selective, the Cas12f-like fusions could bind some perfectly matched targets without cutting, which is enough for Cas12c to repress transcription [11] in bacteria. The answer might reveal phages that use one protein both to destroy rivals and to regulate genes.

## Data sources

### D1. AsCas12f1 structure

Cryo-EM structure of active Cas12f1 used to place RuvC residues

- [8J12](https://www.rcsb.org/structure/8J12)

### D2. I-TevI nuclease structure

Crystal structure of the I-TevI GIY-YIG catalytic domain, R27A mutant

- [1LN0](https://www.rcsb.org/structure/1LN0)

### D3. Predicted GIY-YIG model

AlphaFold model of a related GIY-YIG protein used to map active-site residues

- [A0A6N7XIU3](https://www.uniprot.org/uniprotkb/A0A6N7XIU3)

### D4. Pfam domain profiles

T5orf172, GIY-YIG, and TNB zinc finger profiles used for domain assignment

- [PF10544](https://www.ebi.ac.uk/interpro/entry/pfam/PF10544/)
- [PF01541](https://www.ebi.ac.uk/interpro/entry/pfam/PF01541/)
- [PF07282](https://www.ebi.ac.uk/interpro/entry/pfam/PF07282/)

### D5. Spacer target databases

IMG/VR v4.1 viral contigs, JGI assemblies, and Logan contigs searched for spacer matches

## References

1. Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Terascale clustering uncovered independent HNH nuclease insertions into DinG, Cas8, and Cas5 of class 1 systems, and a Cas12m possibly paired with a Cas3 helicase-nuclease for interference. [Link](https://doi.org/10.1126/science.adi1910)
2. Wolfs et al. 2016, Proceedings of the National Academy of Sciences. “Biasing genome-editing events toward precise length deletions with an RNA-guided TevCas9 dual nuclease.” Fused the I-TevI nuclease domain to Cas9, creating a dual-active-site RNA-guided nuclease that produced 33–36-bp deletions at up to 40% in HEK293 cells. [Link](https://doi.org/10.1073/pnas.1616343114)
3. Guha and Edgell 2017, International Journal of Molecular Sciences. “Applications of Alternative Nucleases in the Age of CRISPR/Cas9.” Reviewed genome-editing nuclease domains, describing monomeric reagents that fused nuclease and linker domains of GIY-YIG endonuclease I-TevI to zinc fingers, TALEs, meganucleases, and Cas9. [Link](https://doi.org/10.3390/ijms18122565)
4. Altae-Tran et al. 2023, Proceedings of the National Academy of Sciences. “Diversity, evolution, and classification of the RNA-guided nucleases TnpB and Cas12.” A genome-wide census and phylogeny of TnpB found rearranged catalytic sites, about 50 independent origins of type V effectors, and many exapted variants with apparently inactivated nuclease sites. [Link](https://doi.org/10.1073/pnas.2308224120)
5. Ibryashkina et al. 2007, BMC Structural Biology. “Type II restriction endonuclease R.Eco29kI is a member of the GIY-YIG nuclease superfamily.” Modeled R.Eco29kI on I-TevI, citing I-TevI R27 and E75 as critical for catalysis; mutating homologous R104 and E142 reduced cleavage to about 2% and zero, respectively. [Link](https://doi.org/10.1186/1472-6807-7-48)
6. Nakagawa et al. 2023, Nature. “Cryo-EM structure of the transposon-associated TnpB enzyme.” Cryo-EM of *Deinococcus radiodurans* TnpB revealed an ωRNA pseudoknot, and structural comparison showed that Cas12 guide RNAs commonly had pseudoknots preceding the guide sequence. [Link](https://doi.org/10.1038/s41586-023-05933-9)
7. Omura et al. 2023, Nature Structural & Molecular Biology. “Mechanistic and evolutionary insights into a type V-M CRISPR–Cas effector enzyme.” Cryo-EM structures showed the cleavage-deficient type V-M Cas12m2 binds target DNA tightly via a non-canonical HDD RuvC site and arginine-rich pocket, silencing transcription without cutting. [Link](https://doi.org/10.1038/s41594-023-01042-3)
8. Xiao et al. 2021, Nucleic Acids Research. “Structural basis for substrate recognition and cleavage by the dimerization-dependent CRISPR–Cas12f nuclease.” Structures of Cas12f showed that its activation required conformational changes induced by guide–target pairing, including the opening of a lid motif in the RuvC domain. [Link](https://doi.org/10.1093/nar/gkab179)
9. Song et al. 2023, Nature Communications. “Catalytically inactive long prokaryotic Argonaute systems employ distinct effectors to confer immunity via abortive infection.” A system combining a catalytically inactive prokaryotic Argonaute with a nuclease was activated by RNA-guided recognition of target DNA and then degraded other DNA in vitro. [Link](https://doi.org/10.1038/s41467-023-42793-3)
10. Kleinstiver et al. 2012, Proceedings of the National Academy of Sciences. “Monomeric site-specific nucleases for genome editing.” Fusions of the I-TevI GIY-YIG domain to zinc fingers discriminated against DNA lacking a preferred CNNNG cleavage sequence, in vitro and in bacteria and yeast. [Link](https://doi.org/10.1073/pnas.1117984109)
11. Huang et al. 2022, Molecular Cell. “A naturally DNase-free CRISPR-Cas12c enzyme silences gene expression.” A Cas12c protein bound DNA without cutting it, repressed transcription, and could defend bacteria against a lytic phage when it targeted an essential phage gene. [Link](https://doi.org/10.1016/j.molcel.2022.04.020)

## Related conjectures

- [189. CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/189-crispr-like-arrays-inside-phage-genes/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [283. Nature has fused some Fanzors to nucleic acid-modifying enzymes, as labs do with Cas9](../../02-gene-editors/283-enzymes-fused-to-fanzors/conjecture.md)
- [284. Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs](../../02-gene-editors/284-archaeal-tnpb-relatives-and-trna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/282

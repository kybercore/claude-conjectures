---
id: 133
title: "Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Protists and algae", "Mobile elements", "DNA/RNA binding", "Marine", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "Repeat proteins", "DNA-binding proteins", "Transposons", "Algae", "Protists", "Protein–DNA recognition", "TAL effector code", "homing genes", "long-read metagenomics", "Uncultured marine diatom, probable cryptophyte, golden alga, and MAST-4", "Plants and algae", "Genes and RNA", "Proteins", "Evolution", "DNA reads", "Structures"]
related: [21, 23, 201, 135]
version: 1
released_at: "2026-12-17T16:20:16Z"
source: "https://conjectures.claude.com/genome-gazing/133"
---

# 133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats

## Teaser

Each protein repeat predicts one DNA base, and overall these predictions match a gene copy’s own insertion site better than the sites of other copies.

## Significance if true

A typical homing gene encodes a nuclease that cuts one fixed DNA site, and the gene spreads by being copied into the break. By contrast, copies of some plankton mobile genes occupy different sites and encode different arrays of protein repeats. If the conjecture is correct, many arrays would specify part of their own site, one base per repeat, by a code like that of bacterial transcription activator-like (TAL) effectors. A mobile gene could thus evolve new targets by changing its repeats.

## Summary

The DNA target of a TAL effector can be predicted from its array of repeats by rules known as the TAL code [1][2]. Such arrays can direct the homing of engineered genes in flies [3], but natural mobile elements of *Mycoplasma* with predicted TAL-like repeats appear to insert nonspecifically [4]. Long-read seawater metagenomes now show that mobile genes of a diatom, a probable cryptophyte, and the flagellate MAST-4 encode variable TAL-like arrays fused to a putative enzyme. Within each lineage, most insertion sites share a short DNA motif but differ in the bases just upstream of it, and many arrays partly match these bases when read by the TAL code (Fig. 1a). Across 43 insertions, 60% of repeats predicted the correct base at their own site (Fig. 1b), compared with 33% at other sites of the same lineage. Many gene copies may thus encode part of their own insertion site in their repeats.

![A typical homing gene’s nuclease targets one fixed site, whereas two copies of a plankton gene carry different TAL-like repeats that partly match different insertion sites, and bars show that repeats match their own site more often than swapped sites in three lineages and that seven of nine moved copies match their new site better.](figures/figure.svg)

**Fig. 1.** Some plankton mobile genes may partly encode their insertion sites through repeats resembling those of transcription activator-like (TAL) effectors. (a) A typical homing gene’s nuclease guides insertion at one fixed site, whereas plankton gene copies differ in repeats and DNA site bases (gold). Repeats may change and may guide insertion. Each repeat predicts one base by the TAL code, and checks mark illustrative matches upstream of the motif that diatom sites share. Dashes mark proposed proteins and steps. (b) Bars compare the percentage of repeats matching their own site with the percentage matching sites swapped within the lineage (control); n counts sites. Values are 56% compared with 32% in a diatom, 65% compared with 34% in a probable cryptophyte, and 65% compared with 45% in the flagellate MAST-4. (c) Of nine moved copies, seven match their new site better, two match both sites equally, and none matches its old site better. However, repeats remaining at old sites match new sites near chance (44% compared with 36%), so the moves do not show that repeats guide insertion.

## Outcome

_None._

## Evidence

### E1. In long-read seawater metagenomes, many TAL-like repeat arrays from three plankton lineages partly match the DNA at their own insertion sites.

A target sequence was predicted for each array by the bacterial TAL code, in which residue 13 of a repeat specifies one base (aspartate, for example, specifies C) [5]. These predictions were tested at 43 insertions in a diatom, a probable cryptophyte, and the flagellate MAST-4. Within each lineage, the insertion sites share a short motif or a variant of it. When the repeats were aligned with the bases just upstream of this motif (Fig. 2a), 202 of 337 (60%) matched their own site (Fig. 2b), compared with 33% at other sites of the same lineage. The match reached 74% of repeats at the 29 sites with an exact motif 8–16 bases from an insertion junction but was weak at the remaining sites. Shuffling the repeat order, or shifting the alignment (the register) by one base, lowered the overall match to about chance. A retest at 12 further sites from the same sequencing runs reproduced the match (59% of repeats, compared with 38% for arrays from other sites; *P* < 0.001). Finally, a code learned de novo from any two lineages predicted sites in the third, but the prediction for MAST-4 missed the 0.01 significance cutoff. Thus, although the motif supplies most of the specificity, many arrays may encode part of their own site.

![Beside a drawing of how one site is scored, paired bars show that own arrays match their sites better overall than swapped arrays in a diatom, a probable cryptophyte and the flagellate MAST-4.](figures/ev-match-chart.svg)

**Fig. 2.** Many TAL-like repeat arrays partly match their own insertion sites. (a) Each repeat is aligned with one base upstream of a motif shared within a lineage. Checks illustrate matches by the TAL code, in which a repeat’s residue 13 specifies one base. Own arrays are encoded at the site, whereas swapped arrays (control) are swapped among the lineage’s sites and can keep their own site. (b) Own and swapped arrays match at 56% vs. 32% of scored repeats in a diatom, 65% vs. 34% in a probable cryptophyte, and 65% vs. 45% in MAST-4, where support is weaker. New samples have not confirmed the match.

**Limitations.** The match could be inflated because the repeat-to-base alignment came from the same data that were scored. Tests without this assumed alignment found the match only sometimes, in the cryptophyte and one diatom sequencing run.

- **Data:** PacBio HiFi metagenomes; Tara seawater long reads (D1); Helgoland long reads (D2)
- **Inputs:** The 43 insertions (about 4–11 kb), with 42 different arrays, came from Tara (ERR16662437, ERR16662438) and Helgoland (PRJEB67502, PRJEB52999) seawater metagenomes (PacBio HiFi). The diatom supplied 23 insertions (motif GTTTTT, or a variant at eight sites), the cryptophyte supplied 15 (TGGTCAAA, or GGCTCAAA at one site), and MAST-4 supplied 5 (GATTC). The two tests on new samples used 21 gene copies from PacBio Revio metagenomes, mostly labeled as seawater (PRJEB120985). Further sets of copies came from the St. Louis River (PRJNA1515334), lakes, other seas, other marine subfamilies, and cultured algae.
- **Method:** A custom program detected repeats and, without using the arrays, located junctions by alignment to reads that lacked the gene (mappy). Loci without the motif were not scored, and six apparent duplicates were excluded. The last variable repeat was aligned just upstream of the motif copy whose distance from the junction was closest to 12 bases. Asp–C, Gly–T, Asn–G/A, and Arg–G pairs counted as matches, and other residues were not scored. For the pooled control, each array was scored at the other sites of its lineage (20,000 draws). For the controls by lineage, arrays were swapped among the lineage’s sites (100,000 permutations, in which an array can keep its own site). Arrays were also shuffled, shifted, or reversed. Other tests aligned arrays from the junction, scanned for both motif and register, or scored the further sets without a motif. The code, the cutoffs, the rule for the retest and the tests on new samples were specified in advance, whereas the register was exploratory.
- **Outputs:** The analysis gave match and control rates for each insertion and lineage, a residue-by-base table learned without assuming the TAL code, and a junction-based z score for each further set of copies.

### E2. Flanking DNA retained from earlier sites reveals gene copies that have moved, most of which match their new site better than their old one.

Nine gene copies in the diatom, the cryptophyte, and MAST-4 could be traced to an earlier site, because each still carried a piece of that site’s flanking DNA (Fig. 3a). By the TAL code, seven of these copies matched the new site better than the old one, and the other two matched both equally (Fig. 3b). The array of each moved copy was then compared, repeat by repeat, with the array that remains at the old site (the old array). Where the two arrays differed, the sites matched their own array at 39 repeats but matched the other array at only 4. This ratio is about 10 to 1, compared with about 3 to 1 for closely related copies in general, so arrays tend to change along with their sites. If the old array had guided the move, it should also match the new site, but only 26 of 59 repeats (44%) in the old arrays matched the new sites, compared with 36% by chance (Fig. 1c). The moves therefore do not support guidance by the old array, and they leave open whether an array changes before or after its gene moves.

![A gene copy carries old flanking DNA to a new site, above silhouettes of three plankton lineages, and bars show that seven of nine moved copies match the new site better, two match both equally and none matches the old site better.](figures/ev-moves-chart.svg)

**Fig. 3.** Most moved gene copies match their new insertion site better than their old one. (a) A moved copy retains flanking DNA that identifies its old site. Nine moves, forming six independent groups, were traced in a diatom, a probable cryptophyte, and the flagellate MAST-4. (b) Each moved copy’s repeat array (the new array) is scored on both sites by the TAL code, which predicts DNA targets from TAL effector repeats. Seven copies match the new site better, two match both equally, and none matches the old site better.

**Limitations.** The moves do not show that arrays guide insertion, because arrays could adapt to adjacent DNA after genes insert by other means. Arrays at the old sites matched the new sites at a near-chance rate.

- **Data:** Tara seawater long reads (D1); Helgoland long reads (D2)
- **Inputs:** Moves were sought among the diatom, cryptophyte, and MAST-4 insertions in seawater long reads from Tara and Helgoland.
- **Method:** DNA carried within each insertion was compared with the flanks of other insertions, and only moves found by two independent analyses were counted. The old and new arrays were each aligned from the lineage’s shared motif and scored on both sites by the TAL code. The set of moves was exploratory, whereas the search for precursors (donor arrays one step away) was specified in advance.
- **Outputs:** For each move, matching repeats were counted for the old and new arrays on both sites.

### E3. Allele comparisons show that arrays also partly match bases removed by insertion, weakly suggesting that the arrays recognize alleles lacking the gene.

At 30 sites where both insertion junctions were sequenced, alleles that carry the gene were compared with empty alleles, which lack it. To guide homing, an array would have to recognize the empty allele, much as the RNA-guided nucleases of some transposons recognize vacated sites [6]. Bases removed by insertion provide a test of such recognition, because they survive only in the empty allele (Fig. 4a). Of the 49 repeats that aligned with removed bases, 27 (55%) matched them by the TAL code, compared with 36% for arrays swapped among sites (site-level *P* = 0.01; Fig. 4b). Empty alleles were also searched for the small indels that cutting and repair would leave. Such indels lay 4–30 bases upstream of the shared motif at 27 of 39 insertion sites, but at only 1 of 20 unoccupied motifs, where no allele carried the gene. The excess was smaller, about threefold, when measured against adjacent DNA at the same insertion sites. Although these indels are consistent with repaired breaks, the main evidence that arrays could guide homing is the match to removed bases.

![A gene replaces bases of the empty allele, and bars show that 55% of repeats in its own array match these bases, against 36% for swapped arrays.](figures/ev-alleles-chart.svg)

**Fig. 4.** Repeat arrays partly match bases removed by gene insertion, weakly suggesting that the arrays recognize empty alleles, which lack the gene. (a) Only empty alleles retain these bases. The inserted gene encodes the site’s own array. (b) Bars show the percentage of aligned repeats matching removed bases by the TAL code, which predicts the base each repeat binds. At nine sites, 27 of 49 repeats (55%) in own arrays matched, compared with 36% in control arrays swapped among sites (site-level *P* = 0.01). Checks and crosses illustrate matches and mismatches. The match did not recur at four further sites.

**Limitations.** The protein could regulate its gene rather than guide homing, because most insertions leave its predicted binding site intact. The match lost significance when one site was omitted and was near chance outside one sequencing run.

- **Data:** Seawater long reads; Short-read sequencing runs
- **Inputs:** Seawater long reads supplied the 30 sites with both junctions, and indels were counted at 39 insertion sites and 20 unoccupied motifs. Insertion frequencies came from the long reads and from 75 short-read runs.
- **Method:** Junctions were located by gapped alignment of each molecule, and removed bases were scored by the TAL code in the register of the main analysis. Reads that lacked the gene were aligned to the most common empty allele, and an indel was counted if it occurred in at least two reads and was not attributable to repeat slippage. An insertion was counted as common if more than 15% of a site’s long reads carried it. The indel and rare-insertion tests were specified in advance, whereas the comparison with unoccupied motifs was exploratory. The rule for the short-read comparison replaced one under which the test was void, and it was fixed before it was applied.
- **Outputs:** The analysis gave match rates for removed bases and for each frequency class, and the presence and position of indels at each site.

### E4. Protein sequences and structure models indicate that the arrays are fused to putative enzymes resembling Vsr nucleases or, faintly, DNA glycosylases.

The predicted plankton proteins contain an array of four or more variable repeats fused to another domain, and each part was compared with known proteins. The repeats share some features with those of TAL effectors: in a model of a related protein from a xanthophyte alga, for example, ten repeats formed a coil that superposed on the TAL effector dHax3 (TM-score 0.67; Fig. 5). The fused domain takes one of two forms. In the cryptophyte, its catalytic residues resembled those of Vsr nucleases, whose relatives include a predicted family of homing endonucleases [7]. In the diatom, MAST-4, and a golden alga, the fused domain’s sequence instead matched a domain known from cultured species, and a model of that domain, also from a xanthophyte, resembled uracil-DNA glycosylases (TM-score 0.57–0.67). The fused domain is proposed to start homing, either by cutting DNA as a nuclease or by excising a base as a glycosylase.

![Two rows show predicted, solved and superposed structures, with ten repeats resembling a TAL effector coiled around DNA and the fused domain resembling a uracil-DNA glycosylase.](figures/ev-fold-structure.svg)

**Fig. 5.** A predicted *Tribonema minus* protein (orange, AlphaFold DB A0A835YZ04) resembles two solved structures (gray). Top, ten repeats (residues 324–653, mean pLDDT 88) align with TAL effector dHax3 (PDB 3V6T, residues 252–601, DNA yellow) over 307 residues. Bottom, the fused domain (residues 1–219, mean pLDDT 81) aligns with uracil-DNA glycosylase (PDB 1UI0) over 166 residues. TM-scores are 0.67 and 0.60, respectively, by predicted lengths (0.64 and 0.66 by drawn reference lengths). Unaligned or distant parts are pale. Modeled without DNA, the repeat coil is more stretched than DNA-bound dHax3’s.

**Limitations.** Resemblance alone does not establish DNA binding or enzyme activity. A DNA-free model of one cryptophyte protein argues against TAL-like recognition, because its base-specifying residue lay farther from the coil axis than in TAL effectors.

- **Data:** Protein Data Bank; AlphaFold DB; Plankton protein sequences
- **Inputs:** The fused domains came from diatom, cryptophyte, golden alga, and MAST-4 genes. The consensus comparison used 17,458 repeats from across the protein family, some members of which an earlier study listed but did not describe [8]. Structure comparisons used AlphaFold DB models of xanthophyte proteins and solved structures of uracil-DNA glycosylases (PDB 1EMH, 1UI0, 2D3Y, 5GN3), dHax3 on DNA (3V6T), and BurrH on DNA (4CJA) [5], with further TAL effector and BurrH structures (3UGM, 4OSH, 3V6P, 4CJ9).
- **Method:** The xanthophyte models were superposed on solved structures, using Foldseek for the fused domain (TM-align mode, scores normalized by domain length) and TM-align for the repeat coil. Sequence profiles were compared with HHsearch. Plankton proteins were co-folded with their own sites in OpenDDE (three seeds), and a model was counted as in register if successive repeats placed residue 13 on their predicted bases. The DNA-free model was built with ESMFold2 and fitted to the twist of TAL-bound DNA. Two thresholds were specified in advance: three of six proteins in register, and 9.5 Å between residue 13 and the coil axis.
- **Outputs:** The comparisons gave a fold assignment and TM-score for each domain or coil, and co-folding showed whether each protein lay in register.

## Validation

_None._

## Follow-ups

*If some plankton mobile genes partly encode their insertion sites through TAL effector-like repeats…*

### Q1. Do these genes gain or lose repeats to recapture sites that have become resistant to homing?

Some natural homing genes may have solved the problem of targets that evolve resistance, which can stall engineered gene drives. One such drive in caged mosquitoes declined as cleavage-resistant mutations spread [9], whereas some *Xanthomonas* TAL effectors adapted to a mismatched target [10] through repeat changes. In plankton, some alleles lacking the mobile gene carry small indels that may block recognition, but arrays might offset a deleted base by losing the matching repeat. Such paired changes could reveal an arms race that favors unstable repeats.

### Q2. Did bacterial TAL effectors inherit their DNA-reading repeats from mobile genes like these?

The code that some bacteria use to switch on plant genes may have originated in selfish DNA. CRISPR offers a precedent: TnpB, the likely ancestor of Cas12, records a bacterial transposon’s insertion site [11] in its guide RNA. Repeats from two marine bacterial proteins follow the TAL code [12], and related bacterial arrays might still guide a homing enzyme, as proposed in plankton. Such intermediates could show whether TAL effectors arose by trading that enzyme for a gene-activating domain.

## Data sources

### D1. Tara seawater long reads

PacBio HiFi seawater metagenome runs holding most diatom insertions

- [ERR16662437](https://www.ebi.ac.uk/ena/browser/view/ERR16662437)
- [ERR16662438](https://www.ebi.ac.uk/ena/browser/view/ERR16662438)

### D2. Helgoland long reads

PacBio HiFi seawater metagenomes from the North Sea off Helgoland, 2018 and 2020

- [PRJEB67502](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB67502)
- [PRJEB52999](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52999)

### D3. Lake long reads

Nanopore lake metagenome run used in the freshwater test where the code failed

- [ERR14822403](https://www.ebi.ac.uk/ena/browser/view/ERR14822403)

### D4. Other-sea and lagoon long reads

Long-read metagenomes from a brackish lagoon and another sea where the code did not fit

- [ERR14822400](https://www.ebi.ac.uk/ena/browser/view/ERR14822400)
- [SRR32280806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280806)

### D5. Cultured algae reads

Reads of cultured algae whose seven insertions matched at chance

- [ERR16714162](https://www.ebi.ac.uk/ena/browser/view/ERR16714162)

### D6. Solved protein structures

Uracil-DNA glycosylase structures, and TAL effectors and BurrH with and without DNA, used for fold comparison and control

- [1EMH](https://www.rcsb.org/structure/1EMH)
- [1UI0](https://www.rcsb.org/structure/1UI0)
- [2D3Y](https://www.rcsb.org/structure/2D3Y)
- [5GN3](https://www.rcsb.org/structure/5GN3)
- [3V6T](https://www.rcsb.org/structure/3V6T)
- [4CJA](https://www.rcsb.org/structure/4CJA)
- [3UGM](https://www.rcsb.org/structure/3UGM)
- [4OSH](https://www.rcsb.org/structure/4OSH)
- [3V6P](https://www.rcsb.org/structure/3V6P)
- [4CJ9](https://www.rcsb.org/structure/4CJ9)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [AF-A0A835YZ04](https://alphafold.ebi.ac.uk/entry/A0A835YZ04)

## References

1. Boch et al. 2009, Science. “Breaking the Code of DNA Binding Specificity of TAL-Type III Effectors.” Showed that two hypervariable residues in each repeat of *Xanthomonas* TAL effectors recognize one DNA base pair, enabling target prediction and design of artificial specificities. [Link](https://doi.org/10.1126/science.1178811)
2. Moscou & Bogdanove 2009, Science. “A Simple Cipher Governs DNA Recognition by TAL Effectors.” Studied *Xanthomonas* TAL effector repeats and found that a repeat-variable residue pair specifies one target nucleotide each, with no apparent context dependence. [Link](https://doi.org/10.1126/science.1178817)
3. Simoni et al. 2014, Nucleic Acids Research. “Development of synthetic selfish elements based on modular nucleases in *Drosophila melanogaster*.” Engineered TALEN and zinc finger nuclease selfish elements homed in the *Drosophila* male germline (49% and 34% of targets), but repeat instability impaired secondary homing and TALEN spread. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4066794/)
4. Meygret et al. 2019, Frontiers in Microbiology. “High Prevalence of Integrative and Conjugative Elements Encoding Transcription Activator-Like Effector Repeats in *Mycoplasma hominis*.” Genome analysis found integrative conjugative elements in *Mycoplasma hominis* carrying MhoF and MhoH, predicted in silico to contain TAL effector-like 32-residue repeats with putative RVDs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6813540/)
5. Stella et al. 2014, Acta Crystallographica Section D. “BuD, a helix–loop–helix DNA-binding domain for genome modification.” Crystal structures of *Burkholderia rhizoxinica* BurrH, free and bound to DNA, showed TAL-like repeats recognizing bases through a single residue at position 13, contacting both strands. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4089491/)
6. Meers et al. 2023, Nature. “Transposon-encoded nucleases use guide RNAs to promote their selfish spread.” Found that TnpB and IscB nucleases of *Geobacillus* insertion sequences, whose RNA guides come partly from DNA just outside each copy, cut the emptied donor site and favor transposon retention. [Link](https://doi.org/10.1038/s41586-023-06597-1)
7. Dassa et al. 2009, Nucleic Acids Research. “Fractured genes: a novel genomic arrangement involving new split inteins and a new homing endonuclease family.” 37:2560–73. Metagenomic analysis of fractured genes identified a new predicted homing endonuclease family related to Vsr endonucleases, found in split-intein loci, group-I introns, and stand-alone inserts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2677866/)
8. Hu et al. 2024, Nucleic Acids Research. “Systematic discovery of DNA-binding tandem repeat proteins.” Screened tandem repeat proteins for DNA binding and described AspSTAR1 from *Apophysomyces* sp. BC1034 as the first TALE-like protein identified in eukaryotes. [Link](https://doi.org/10.1093/nar/gkae710)
9. Hammond et al. 2017, PLoS Genetics. “The creation and selection of mutations resistant to a gene drive over multiple generations in the malaria mosquito.” A synthetic gene drive in caged malaria mosquitoes rose and then declined as small, nuclease-induced mutations that resisted further cleavage spread at its target gene. [Link](https://doi.org/10.1371/journal.pgen.1007039)
10. Teper and Wang 2021, PLoS Genetics. “Consequences of adaptation of TAL effectors on host susceptibility to Xanthomonas.” In *Xanthomonas citri*, four of seven mismatched TAL effectors adapted to a target promoter, acquiring deletions and mutations in their repeat regions that improved predicted binding. [Link](https://doi.org/10.1371/journal.pgen.1009310)
11. Mears et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “RNA-guided nucleases enable a gene drive of insertion sequences in plasmids.” In bacteria, TnpB, the likely ancestor of Cas12, recorded its transposon’s insertion site in a guide RNA and spread the transposon by cutting plasmids that lacked it. [Link](https://doi.org/10.1101/2025.02.20.638934)
12. Lange et al. 2015, Nucleic Acids Research. “DNA-binding proteins from marine bacteria expand the known sequence diversity of TALE-like repeats.” Repeats from two marine bacterial proteins bound DNA according to the TAL code despite low sequence similarity to TAL effector repeats. [Link](https://doi.org/10.1093/nar/gkv1053)

## Related conjectures

- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [23. Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat](../../02-gene-editors/023-wolbachia-family-repeat-code/conjecture.md)
- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [135. Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code](../../02-gene-editors/135-a-possible-dna-recognition-code-in-insect/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/133

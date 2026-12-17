---
id: 276
title: "A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Archaea", "Phages", "RNA-guided systems", "CRISPR", "Phages and archaeal viruses", "Guide RNAs", "Microbiology", "Molecular evolution", "VIPR guide RNA", "metagenomics", "RNA-guided DNA targeting", "Metagenomic archaea, bacteria, and phages", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [82, 59, 56, 51]
version: 1
released_at: "2026-12-17T16:21:46Z"
source: "https://conjectures.claude.com/genome-gazing/276"
---

# 276. A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps

## Teaser

VIPR guides normally pair with two of every three DNA bases, but an additional variable nucleotide per repeat may let some pair with all three.

## Significance if true

CRISPR proteins such as Cas9 find their targets with a guide RNA that matches a continuous stretch of DNA. VIPR systems, proposed ancestors of CRISPR, use a protein distantly related to Cas5, Cas6, and Cas7, but their guide RNAs follow a different code and skip every third DNA base. If the conjecture is correct, some divergent VIPR guides would instead pair with every base, and VIPR would have a second, gap-free code for recognizing DNA. Such a code could represent an evolutionary step toward CRISPR.

## Summary

Ordinary VIPR guides consist of repeated units, each with three fixed nucleotides that bind the Vipr protein and two variable nucleotides that pair with DNA [1][2][3]. Metagenome assemblies, however, contain divergent guides whose units have a third variable nucleotide, forming triplets that could in principle specify every target base (Fig. 1a). In a search with settings chosen from several alternatives, the joined triplets gave 14 gap-free matches to DNA from the same samples, compared with a mean of 3.4 when the order of the triplets was shuffled (Fig. 1b). Such triplets also occur in predicted guides at remotely related phage loci and, treated as codons, sometimes match the protein of a neighboring gene. These matches were found without using the nucleotide at the third codon position, yet this nucleotide predicted the correct amino acid at 39 of 47 codons, compared with 27.1 expected by chance. Some divergent VIPR guides may thus store the base that ordinary guides skip and, like Cas9 guides, pair with DNA without gaps (Fig. 1a).

![An ordinary VIPR guide leaves every third DNA base unpaired, whereas a divergent guide with a third variable nucleotide may pair with every base as a Cas9 guide does, above bars showing 14 gap-free matches against 3.9 and 3.4 for shuffled controls and 39 of 47 codons predicted against 27.1 by chance.](figures/figure.svg)

**Fig. 1.** Some VIPR guide RNAs may pair with DNA without gaps, like Cas9 guides, although binding is untested. (a) Ordinary guides carry two variable nucleotides (N) per repeat unit and skip every third DNA base, whereas divergent guides carry a third N that may pair with that base. Dashes mark proposed interactions. Y is C or U, and H is A, C, or U. (b) In an exploratory metagenome search, 78 divergent guides gave 14 gap-free matches to same-sample DNA, compared with means of 3.9 with the third N shuffled among units and 3.4 with unit order shuffled. Gap-free matching was not general in a separate viral survey. (c) Variable triplets of predicted phage guides were read as codons and matched to a neighboring gene’s protein using only the first two codon positions. The guide nucleotide at the third position, which may predict the third codon base (dashed arrow), then predicted the correct amino acid at 39 of 47 codons, compared with 27.1 expected by chance.

## Outcome

_None._

## Evidence

### E1. Metagenome assemblies contain divergent VIPR guides that, in an exploratory search, matched uninterrupted DNA from the same samples more often than shuffled guides did.

Divergent guides were found at 18 Vipr loci, of which eight lie among archaeal genes and one among bacterial genes, with nine unassigned. These guides repeat the unit AHNNN instead of the ordinary GGYNN [2], and their third variable nucleotide (N) is inferred to face the DNA base that ordinary guides skip (Fig. 1a). If this nucleotide stores that base, a guide’s variable nucleotides, joined end to end, should match uninterrupted DNA. Applied to 78 guides, this gap-free rule gave 14 matches, compared with a mean of 3.4 (maximum 7) when the units were shuffled (Fig. 2). The matches came from eight loci, and the best site matched its guide at 45 of 50 nucleotides. By contrast, the ordinary skipping rule, which ignores the third nucleotide, gave only 4 matches (compared with a mean of 2.0 after shuffling), partly because it scores fewer nucleotides. If the third nucleotide were unrelated to the target, permuting it among units would barely change the number of gap-free matches. Instead, this number fell from 14 to a mean of 3.9 (Fig. 2). Permuting the first or second nucleotide lowered it similarly (to 5.2 and 4.9), so in these matches the third nucleotide contributes as much as the other two.

![Beside drawings of the two matching rules, horizontal bars show 14 gap-free matches for 78 divergent guides against means of 3.4 for shuffled guides and 5.2, 4.9 and 3.9 after permuting the first, second or third variable nucleotide, whereas the skipping rule gives 4 against 2.0.](figures/ev-local-chart.svg)

**Fig. 2.** In an exploratory metagenome search, 78 divergent VIPR guides, which repeat the unit AHNNN, matched uninterrupted same-sample DNA more often than shuffled guides, whose units were reordered. Drawings show two units’ variable nucleotides (N). The gap-free rule (top), which scores all three per unit, gave 14 matches, compared with a mean of 3.4 (maximum 7) across 20 shuffles. Permuting the first, second, or third variable nucleotide among units gave means of 5.2, 4.9, and 3.9. The skipping rule (bottom), which ignores the third and thus scores fewer nucleotides, gave 4 matches, compared with a mean of 2.0 for shuffled guides.

**Limitations.** The excess over shuffled guides could reflect search settings chosen without held-out samples. Further searches found neither the threefold excess expected in 101 related samples nor the targets expected for other guides with three variable nucleotides.

- **Data:** JGI IMG metagenomes (D1); SRA metagenome runs (D2); ENA metagenome analyses (D3)
- **Inputs:** Eighteen Vipr loci (79 guides, 1,357 units) from 18 metagenome datasets, two of which contain material from another dataset. The datasets were JGI IMG metagenomes (including 3300009034), SRA runs (including SRR20698646), and ENA analyses ERZ27245926 and ERZ23499000. Further searches used 101 related samples with nearby accession numbers (102 Gb) and 88 other guides with three variable nucleotides from 58 samples (54 Gb).
- **Method:** A custom program searched both DNA strands with 78 of the 79 guides under 16 matching rules, three scores, and cutoffs of 34–44 bits, and the choice among these was exploratory. The 14 matches were counted at 38 bits with a score that accounts for local base composition, without excluding short contigs or related copies. Controls were 20 shuffles of unit order and permutation of each variable position. To correct for the number of rules, the real and shuffled sets were each ranked by their best rule. Matches were checked for guide copies, guide flanks, and tandem repeats. The 101-sample and 88-guide tests were specified in advance and used a different program with three shuffles.
- **Outputs:** Matching guide segments per rule and cutoff for real, shuffled, and permuted guides, and matched nucleotides and contig length per site.

### E2. Raw sequencing reads from half of the same metagenomes recover some of these gap-free matches without assembly, adding weak support.

Because errors in assembly could create false matches, the gap-free rule was also applied to the raw reads of 9 of the 18 metagenome datasets. The 41 divergent guides from these datasets gave 5 matches, compared with a mean of 0.8 (maximum 3) when their units were shuffled (Fig. 3a). The matches came from four guides, each at a different locus, and all lay at sites already seen in the assemblies (Fig. 3b). The sites found in the reads, which include the best site from the assemblies, are therefore not artifacts of assembly.

![Bars show 5 gap-free matches in raw reads for 41 divergent guides, against a mean of 0.8 and a maximum of 3 for shuffled guides, beside a drawing of a guide matching a site that lies both in a raw read and in the assembly.](figures/ev-reads-chart.svg)

**Fig. 3.** Raw metagenome reads weakly support gap-free matching, which skips no DNA base, by divergent VIPR guides, whose repeated units carry three variable nucleotides (N) instead of two. (a) The 41 guides gave 5 matches, compared with a mean of 0.8 (maximum 3) across 10 shuffles of unit order. Three control rules that also pair each unit’s fixed adenine (not shown) gave 8, 13, and 17 matches but also matched often after shuffling, although one rule exceeded its own shuffles. (b) All five gap-free matches lie at sites seen in assemblies of the same samples, so these sites are not assembly artifacts.

**Limitations.** Reads from the same samples rule out only assembly errors and are not independent replication. A control rule pairing each unit’s fixed adenine also gave more matches with real guides than shuffled ones (13 versus 4.7).

- **Data:** SRA metagenome runs (D2)
- **Inputs:** Raw reads from nine SRA runs (341 billion bases), including SRR20698646, and the 41 AHNNN guides from those samples.
- **Method:** In a blind search, a custom program applied the gap-free rule and the control rules to the reads, with 10 shuffles of unit order. The score cutoff and the comparison with control rules were specified in advance. The final criteria for seeding a match were fixed later, but before real and shuffled guides were compared. The comparison of each control rule with its own shuffles was exploratory.
- **Outputs:** Matches per rule for real and shuffled guides, and the numbers of guides and loci with a match.

### E3. Phage sequences extend the evidence to remotely related loci, where the guide nucleotide at the third codon position predicts the amino acids encoded by a neighboring gene better than chance.

Predicted guides with a variable triplet in each unit also occur in phages, beside genes for remote relatives of Vipr. These relatives belong to the RAMP superfamily, which includes Cas5, Cas6, and Cas7 [4] and forms the scaffold of class 1 CRISPR effectors [5][6]. Treated as codons, the triplets of some of these guides match the protein encoded by a neighboring gene. Ten such matches were selected using only the first two positions of each codon, so that the guide nucleotide at the third position could be tested separately (Fig. 1c). If this nucleotide stores the base that ordinary guides skip, the full triplet should specify the same amino acid as the gene. Indeed, the amino acids agreed at 39 of 47 codons (Fig. 4), compared with 27.1 expected by chance. This excess supports storage of the skipped base but does not show that the stored information is read, so a second test examined whether phage genomes avoid sites that match their own guides. In 1,005 phage genomes, close matches to the guides’ first four triplets were depleted on the sense strand of genes (597 sites, compared with 715 expected). By contrast, otherwise matching sites with a different third nucleotide in two or more triplets were not depleted, suggesting that this nucleotide is read as well as stored.

![Under a phage locus in which a guide triplet is compared with a codon of the neighboring gene, bars show the same amino acid at 39 of 47 codons, against 27.1 expected by chance.](figures/ev-phage-chart.svg)

**Fig. 4.** At phage loci encoding remote Vipr relatives, triplets (three variable nucleotides per repeat) of some predicted guides specify a neighboring gene’s amino acids above chance. The upper panel shows an illustrative locus. Ten guide–gene matches were selected using only codon positions 1 and 2, so position 3 could be tested separately. The lower panel counts agreement at codons whose third base determines the amino acid. Guide and gene specified the same amino acid at 39 of 47 codons, compared with 27.1 expected by chance, suggesting that these guides store the base that ordinary VIPR guides skip.

**Limitations.** Binding was not tested, so the third guide nucleotide could be copied from the target yet stay unpaired. The depletion test failed its positive control: sites matching ordinary VIPR guides were not depleted.

- **Data:** Phage genomic loci; IMG/VR v4.1 (D4); further assemblies from ENA, Logan, JGI, and NCBI
- **Inputs:** Ten matches on nine contigs (47 codons, from nine of the matches) between guides and neighboring genes at phage RAMP loci. Sites were counted in 1,005 guide-carrying genomes from the viral database IMG/VR v4.1 (at least 5 kb each, one per group of 95% identical RAMP proteins), in 733 further assembled contigs, and in 1,201 Logan contigs (two batches).
- **Method:** In the codon test, the joined triplets of guides from loci outside the initial discovery set were matched, in all six reading frames, to the protein of a neighboring gene with a score that uses only the first two positions of each codon. The guide nucleotide at the third codon position was then compared with the gene’s codon, at codons whose third base decides the amino acid. This nucleotide is the third variable one when each triplet lines up with a codon. In the depletion test, a site had to match the first two nucleotides in each of a guide’s first four triplets, and it counted as a close match if it also matched at least three of the four third nucleotides. Expected numbers of sites came from guides of other lineages with equal G+C content. The codon test, the criteria of the depletion test in IMG/VR v4.1 (including a required positive control), and the two negative tests of pairing were specified in advance.
- **Outputs:** Observed and expected numbers of correctly predicted codons, close matches, and mismatched sites.

### E4. A survey of viral genomes shows that gap-free matching is not general, because, among Vipr lineages with three variable nucleotides per unit, nearly all of the few that could be assigned a rule still match DNA with gaps.

To extend the search beyond the original metagenomes, 19,141 Vipr loci were surveyed in the viral genome database IMG/VR v4.1. These loci contained 4,850 guides with three or four consecutive variable nucleotides per unit, a type of repeat that has been reported before [1]. As a group, these guides gave more gap-free matches than shuffled guides did (162 compared with a mean of 78.5; Fig. 5b). This excess was stronger at a stricter score cutoff (16 matches compared with 0.5). A separate, smaller search used 807 guides beside Vipr genes chosen by protein length alone. This search gave a clear excess only under the known rule of skipping every third base [1], with 19 matches compared with 2.0. About a third of these guides (254) met the survey’s criterion of three or four consecutive variable nucleotides, and all 19 matches came from the other 553 (against 1.7). Gap-free matches were too few to compare the two groups: 8 (compared with 6.3) in all, with 1 (compared with 2.0) from the 254 guides and 7 (compared with 4.3) from the 314 others that had three consecutive unfixed positions to search. The surveyed guides with three variable nucleotides also gave a clear excess under this skipping rule (187 matches over its two registers, which ignore the first or the third variable nucleotide, compared with 36.5 after shuffling; Fig. 5b). When lineages (Vipr proteins grouped at 50% identity) were examined individually, only about 23 of the 296 with at least three such guides gave enough matches to be assigned a rule, and all but one of these followed the skipping rule (Fig. 5a). In matches that ignored the third nucleotide, it agreed with the skipped base in about 30% of units, little more than the 25–27% expected by chance. A third variable nucleotide therefore does not in itself mean that a guide stores the skipped base or matches DNA without gaps.

![Beside drawings of the skipping and gap-free rules, bars show that all but one of about 23 assigned viral Vipr lineages follow the skipping rule, and that pooled guides give 187 skipping matches against 36.5 after shuffling and 162 gap-free matches against 78.5.](figures/ev-census-chart.svg)

**Fig. 5.** Nearly all viral Vipr lineages (proteins grouped at 50% identity) that were assigned a rule match DNA with gaps, despite having three variable nucleotides (N) per guide repeat unit. (a) Of about 23 assigned lineages, all but one skip every third DNA base. (b) Under this skipping rule, with either the first or third N ignored, pooled guides with three Ns gave 187 matches, compared with a mean of 36.5 for shuffled guides, whose units were reordered. Under the gap-free rule, which pairs every base, guides with three or four Ns gave 162 matches, compared with 78.5 for shuffled guides.

**Limitations.** Gap-free matching need not imply function, because it was insufficient for repression by an ordinary phage guide [1]. Surveyed guides gave only about twice as many gap-free matches as shuffled guides, below the expected fivefold minimum.

- **Data:** IMG/VR v4.1 (D4)
- **Inputs:** IMG/VR v4.1 (160 Gb), including its archaeal and thermal subset (2.8 Gb). The searches used 807 guides beside Vipr genes chosen by protein length alone (on a 64-Gb part of the database) and the 4,850 guides with three or four consecutive variable nucleotides.
- **Method:** A custom program searched with the 4,850 guides under the gap-free rule, the skipping rule in both registers, and four other rules, with two shuffles of unit order. A lineage was assigned a rule when at least three dissimilar guides outscored its best shuffle, at cutoffs of 36 bits within a guide’s sample and 46 bits elsewhere. The 187 matches were counted at 48 bits. The search with the 807 guides (44 bits) and the archaeal and thermal test used a different program with three shuffles. The 807 guides were split afterward by the survey’s criterion, and 568 of them had three consecutive unfixed positions that could be searched without gaps. The fivefold criterion and the archaeal and thermal test were specified in advance, whereas the stricter cutoff (52 bits) was exploratory.
- **Outputs:** Matches per rule, lineage and cutoff for real and shuffled guides.

## Validation

_None._

## Follow-ups

*If some VIPR guide RNAs pair with normally skipped DNA bases, leaving no gaps…*

### Q1. Do gap-free guides let phages tell a rival’s gene from their own by synonymous codons?

A virus attacking a close relative must spare itself, even when both encode the same proteins. Related archaeal viruses can carry CRISPR spacers against each other [7], and phage T4 encodes a nuclease that preferentially cuts a relative’s version [8] of the neighboring gene. Triplets in some predicted phage VIPR guides resemble a neighboring gene’s codons, and gap-free pairing could detect synonymous third-position changes that ordinary guides can skip. A preference for the rival’s version might show that codon choice marks viral identity.

### Q2. Do gap-free guides compensate for fewer fixed nucleotides with a CRISPR-like handle at one end?

CRISPR immunity can learn from infection because its proteins accept almost any captured sequence as a guide. In *Escherichia coli*, the CRISPR complex Cascade anchors its guide’s conserved ends [9] and needs a repeat-derived 5′ handle [10] to bind the RNA. The Vipr protein grips three-nucleotide motifs repeated along ordinary guides, but some gap-free guides would shrink each motif to little more than one adenine. A compensating handle could suggest that the CRISPR repeat began as a replacement for such internal motifs.

## Data sources

### D1. JGI IMG metagenomes

Metagenome assemblies holding Vipr loci or matched sites, including test contig Ga0115863_1045201

- [3300009034](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300009034)
- [3300035099](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300035099)
- [3300043569](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300043569)
- [3300031883](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300031883)
- [3300032797](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300032797)
- [3300044799](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044799)
- [3300033062](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300033062)
- [3300044798](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044798)

### D2. SRA metagenome runs

Sequencing runs whose assemblies hold Vipr loci or matched sites

- [SRR22388294](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388294)
- [SRR22580798](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22580798)
- [SRR12113384](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12113384)
- [SRR20698646](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20698646)
- [SRR35212964](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35212964)
- [SRR22580806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22580806)
- [SRR31055112](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31055112)
- [SRR16110266](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16110266)
- [SRR11714386](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11714386)
- [SRR35183641](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35183641)
- [SRR29366205](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29366205)

### D3. ENA metagenome analyses

Metagenome assemblies holding two Vipr loci

- [ERZ27245926](https://www.ebi.ac.uk/ena/browser/view/ERZ27245926)
- [ERZ23499000](https://www.ebi.ac.uk/ena/browser/view/ERZ23499000)

### D4. IMG/VR v4.1

Uncultivated virus genomes in IMG/VR v4.1: 19,141 Vipr loci searched for guide codes, and 2,496 phage RAMP loci

### D5. Reference sequences

Reference phage genome, proteins, helicase hit and integrase family

- [NC_028808](https://www.ncbi.nlm.nih.gov/nuccore/NC_028808)
- [X1U2U4](https://www.uniprot.org/uniprotkb/X1U2U4)
- [A0A1F4YLN4](https://www.uniprot.org/uniprotkb/A0A1F4YLN4)
- [A0A2H9QUI5](https://www.uniprot.org/uniprotkb/A0A2H9QUI5)
- [PF00589](https://www.ebi.ac.uk/interpro/entry/pfam/PF00589/)

## References

1. Yoon et al. 2026, bioRxiv (same preprint as reference 2; published in Science, doi 10.1126/science.aei0498). “A Noncontiguous Code for RNA-Guided DNA Recognition Preceded CRISPR.” Phage-encoded VIPR guide RNAs carried 9–16 YNNGG repeats whose NN dinucleotides recognized double-stranded DNA by a one-nucleotide skip rule, validated biochemically and in cells. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13142463/)
2. Yoon et al. 2026, bioRxiv. “A Noncontiguous Code for RNA-Guided DNA Recognition Preceded CRISPR.” Described VIPR systems whose vrRNAs alternate GGY/NN motifs, with each repeat’s variable NN together specifying a gapped double-stranded DNA target in a noncontiguous code. [Link](https://doi.org/10.64898/2026.04.26.720920)
3. Yoon et al. 2026, bioRxiv. “Triplex formation drives noncontiguous VIPR RNA-guided DNA recognition.” Twenty-one cryo-EM structures showed Vipr protomers sequestering each GGY motif along the vrRNA while every third DNA nucleotide was skipped, forming a gapped hybrid triplex. [Link](https://doi.org/10.64898/2026.04.26.720927)
4. Makarova et al. 2011, Biology Direct. “Unification of Cas protein families and a simple scenario for the origin and evolution of CRISPR-Cas systems.” Sequence and structure comparisons grouped RAMPs into Cas5, Cas6, and Cas7 families and proposed that Type I and III systems evolved from a Type III-A-like ancestor in thermophilic archaea. [Link](https://doi.org/10.1186/1745-6150-6-38)
5. Koonin & Makarova 2019, Philosophical Transactions of the Royal Society B. “Origins and evolution of CRISPR-Cas systems.” This review traced the CRISPR adaptation module to casposons and proposed that class 1 multisubunit effectors arose from a Cas10-based stress-signaling system through serial RRM-domain duplications. [Link](https://doi.org/10.1098/rstb.2018.0087)
6. Wiedenheft et al. 2011, Nature. “Structures of the RNA-guided surveillance complex from a bacterial immune system.” The study determined structures of the RNA-guided surveillance complex from a bacterial immune system. [Link](https://doi.org/10.1038/nature10402)
7. Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” In a study of Sulfolobales archaea, some viruses carried mini-CRISPR arrays, and closely related viruses in the same population held spacers against each other. [Link](https://doi.org/10.1038/s41467-019-13205-2)
8. Belle et al. 2002, Genes & Development. “Intronless homing: site-specific endonuclease SegF of bacteriophage T4 mediates localized marker exclusion analogous to homing endonucleases of group I introns.” The phage T4 endonuclease SegF, encoded beside gene *56*, cleaved gene *56* of the related phage T2 in preference to T4’s own copy. [Link](https://doi.org/10.1101/gad.960302)
9. Jackson et al. 2014, Science. “Crystal structure of the CRISPR RNA–guided surveillance complex from Escherichia coli.” In *Escherichia coli* Cascade, proteins anchored conserved sequences at both ends of the CRISPR RNA, while six subunits displayed the guide in five-nucleotide segments. [Link](https://doi.org/10.1126/science.1256328)
10. Beloglazova et al. 2014, Nucleic Acids Research. “CRISPR RNA binding and DNA target recognition by purified Cascade complexes from Escherichia coli.” Purified *Escherichia coli* Cascade accepted synthetic guide RNAs, but deleting even one nucleotide from their repeat-derived 5′ handle disrupted binding. [Link](https://doi.org/10.1093/nar/gku1285)

## Related conjectures

- [82. Some phage and bacterial TIGR-Tas guides may recognize overlapping half-sites, and others may target protein-coding DNA](../../02-gene-editors/082-tigr-tas-guide-rnas/conjecture.md)
- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)
- [56. Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons](../../02-gene-editors/056-protein-repeats-that-match-phage-genes/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A third variable nucleotide may let some VIPR guide RNAs pair with DNA without gaps (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/276

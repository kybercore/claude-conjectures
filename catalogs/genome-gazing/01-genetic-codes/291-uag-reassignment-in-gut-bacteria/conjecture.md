---
id: 291
title: "Some gut Clostridia may have lost release factor 1 and reassigned stop codon UAG to glutamate"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Gene evolution", "Gut", "Genetic code and translation", "Gene gain and loss", "Codon reassignment", "Stop codons", "Ribosomes", "tRNA", "Microbiology", "Molecular evolution", "Genetic code", "Stop-codon reassignment", "Release factor 1", "Uncultured animal-gut Clostridia and a Victivallales bacterium", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [193, 199, 302, 42]
version: 1
released_at: "2026-12-17T16:25:08Z"
source: "https://conjectures.claude.com/genome-gazing/291"
---

# 291. Some gut Clostridia may have lost release factor 1 and reassigned stop codon UAG to glutamate

## Teaser

As an unreviewed report also describes, these bacteria each have dozens to hundreds of UAG codons inside conserved genes, and the four Clostridia among them may read UAG as glutamate.

## Significance if true

In most bacteria, release factor 1 ends translation when the ribosome reaches the stop codon UAG. If the conjecture is correct, some uncultured bacteria from animal guts would be exceptions, as an unreviewed report also concludes: unlike their close relatives, they would have lost this factor. Instead of stopping at UAG, their ribosomes would insert an amino acid, so genes that appear to be interrupted by this codon would yield full-length proteins. Even closely related bacteria could thus use different genetic codes.

## Summary

UAG can encode pyrrolysine in some bacteria [1] and appears to encode glutamate in some phages [2], whereas UGA appears to encode tryptophan in some mammalian gut Eggerthellaceae that have lost release factor 2 [3]. UAG has also been reassigned in plastids of the plant *Balanophora*, which have lost release factor 1 (RF1) [4][5]. An unreviewed report describes the same two changes in bacteria, including five gut species, four of them Clostridia [6]. Consistent with this report, genome assemblies now show that each of the five has 38–382 in-frame UAG codons in its conserved genes, but only 0–2 UAA or UGA codons. The assemblies also lack a detectable RF1 gene, and raw reads firmly support its absence in two species. In the Clostridia, UAG mostly aligns with glutamate at positions invariant among relatives (56 of 61 codons), and three of these species encode a glutamate-type tRNA whose anticodon matches UAG. The five bacteria may thus have lost RF1 and reassigned UAG to an amino acid, which in the Clostridia would be glutamate (Fig. 1a).

![In most bacteria release factor 1 stops translation at UAG, whereas in five gut bacteria its gene is not found and a proposed tRNA reads UAG to give a full-length protein, with bars showing 38 to 382 in-frame UAG codons per genome against 0 to 2 UAA or UGA and 56 of 61 Clostridia UAG codons aligned with glutamate.](figures/figure.svg)

**Fig. 1.** Five gut bacteria may have lost release factor 1 (RF1) and reassigned the UAG stop codon. (a) In most bacteria, RF1 ends translation at UAG. The five gut bacteria lack a detectable RF1 gene, and raw reads firmly support its absence in two. The four that are Clostridia may read UAG as glutamate (Glu), and three of them encode a glutamate-type tRNA whose anticodon matches UAG. The amino acid in the fifth bacterium is unresolved. Solid outlines mark observed features, and dashed outlines mark proposed or undetected ones. (b) Conserved genes of the five bacteria contain 38 (lowest) to 382 (highest) in-frame UAG codons per genome, compared with 0–2 control stops (in-frame UAA or UGA codons) in each. (c) Bars count UAG codons of the four Clostridia at invariant positions, where all relatives share one amino acid. Of these 61 codons, 56 align with glutamate and 5 with another amino acid.

## Outcome

_None._

## Evidence

### E1. Alignments of conserved genes show frequent in-frame UAG codons in five gut bacteria and suggest that UAG encodes glutamate in the four that are Clostridia.

In-frame stop codons were counted in five bacterial genomes assembled from animal gut metagenomes (Fig. 1b). Four of the bacteria are Clostridia from three separate branches of the family Aristaeellaceae, with two species in the genus SFMI01 and one each in the genera JAUNDF01 and ZC3RG03. The fifth, CASERY01, belongs to the phylum Verrucomicrobiota. Each genome had 38–382 in-frame UAG codons in its conserved genes, but only 0–2 UAA or UGA codons. The probable meaning of these UAG codons was inferred from invariant positions, where all relatives have the same amino acid. In the Clostridia, this amino acid was glutamate for 56 of the 61 UAG codons at such positions (Fig. 1c), and a comparison with Pfam profiles likewise supported glutamate in the three Clostridia tested. The pattern extended to two newer genomes that group with ZC3RG03 and lack detectable release factor 1 (RF1). Each had at least 1,385 UAG codons inside genes, compared with at most 6 in three relatives with RF1 (Fig. 2b). At highly conserved positions in these two genomes, 220 of 232 UAG codons (95%) aligned with glutamate, as did 98% of standard glutamate codons. The 12 exceptions, 4 of them glutamine, exceed the 4 or 5 expected at the rate of the standard codons (*P* ≈ 0.002). Three further lineages on a fourth branch, from black rhinoceroses, also lack detectable RF1, and their UAG codons aligned with glutamate at 48 of 48, 90 of 92, and 308 of 309 conserved positions. Three more lineages from the same study fell short, and the test was not blind. Thus, although the amino acid in CASERY01 remains unresolved, the alignments favor glutamate in the Clostridia (Fig. 2a).

![An alignment places a UAG codon under a column of glutamates, and bars show that 56 of 61 UAG codons at invariant positions align with glutamate in four Clostridia, with CASERY01 unresolved, and that two newer genomes without detectable release factor 1 each have at least 1,385 UAG codons inside genes against at most 6 in three relatives that have it.](figures/ev-codons-chart.svg)

**Fig. 2.** Alignments suggest that the stop codon UAG encodes glutamate (Glu) in four of five gut bacteria. (a) Bars show the percentage of in-frame UAG codons aligned with glutamate at invariant positions, where all relatives share one amino acid (from top, 11/11, 27/29, 13/15, and 5/6). (b) Two newer genomes group with ZC3RG03 and lack detectable release factor 1, which terminates translation at UAG. Each has at least 1,385 UAG codons inside genes, compared with at most 6 in three control relatives that encode this factor.

**Limitations.** Alignments alone cannot rule out that UAG is merely read through or encodes another amino acid. Between assemblies of the bacterium ZC3RG03, UAG was exchanged about as often with CAG (glutamine) as with GAG (glutamate).

- **Data:** Genome assemblies; Pfam profiles; Genome taxonomy (D5)
- **Inputs:** Genome assemblies GCA_024404275.1 (horse SFMI01, from BioProject PRJNA438436 [7]), GCA_045599485.1 (the other SFMI01 species), GCA_030526225.1 (JAUNDF01), GCA_937907055.1 and GCA_045628485.1 (ZC3RG03), and GCA_949290385.1 (CASERY01). The two newer genomes (GCA_061374665.1 and GCA_062016538.1) and, as controls, three relatives with RF1. Conserved protein-coding genes of relatives, Pfam profiles, and Genome Taxonomy Database (GTDB) release R232.
- **Method:** Conserved genes were aligned by codon, and in-frame UAG, UAA, and UGA codons were counted with custom programs. The amino acid aligned with UAG was recorded wherever it was invariant among relatives. For the newer genomes, a position was counted as highly conserved if at least 95% of relatives with RF1 shared one amino acid. In three Clostridia, the fit of UAG to Pfam profiles was scored relative to that of standard glutamate codons. The two newer genomes were not tested blind.
- **Outputs:** Counts of each in-frame stop codon per genome, the amino acid aligned with each scored UAG, and, for three Clostridia, the relative fit of UAG to glutamate.

### E2. Genome assemblies of all five bacteria also lack a detectable RF1 gene (*prfA*), and the genes that normally flank it are joined in three species, which suggests a deletion.

To distinguish a deletion of *prfA* from an assembly gap, each genome was examined at the site that the gene occupies in close relatives. In three of the Clostridia, from the genera JAUNDF01 and SFMI01, the genes that flank this site were joined on one contig. They lay less than 50 base pairs apart in both genera, compared with at least 1,056 base pairs in 433 relatives with RF1. Such a junction favors a deletion over a gap, provided that the relatives retain the ancestral gene order. The junction differs between the two genera, and each Clostridia branch is proposed to have lost *prfA* separately, as in an unreviewed report that also describes these junctions [6]. However, a missing *prfA* need not mean that UAG has been reassigned, because this codon still ends 17% of genes in an insect symbiont that lacks *prfA* [8]. Among relatives of the five bacteria, UAG likewise remained a stop codon in 52 assemblies that lacked detectable *prfA*. By contrast, the five bacteria themselves showed the strongest signs of translation through UAG in a screen of 13,299 genomes without detectable RF1.

**Limitations.** Absence from five incomplete assemblies does not prove loss, because *prfA* could have moved elsewhere or been missed. Of 532 assemblies from the same studies, 168 also lacked *prfA*, so missing genes were common.

- **Data:** Clostridia genomes (D1); Genome taxonomy (D5); Victivallales genome (D2)
- **Inputs:** Assemblies of the five bacteria, 189,211 bacterial genomes from GTDB R232, and, for the distance between flanking genes, 433 relatives with RF1.
- **Method:** Genes for release factors 1 and 2 were sought by homology, and assembly completeness was estimated with CheckM and CheckM2. The genes that flank *prfA* in close relatives were located in each assembly and compared with the *prfA* locus of a relative. The count of joined flanking genes was exploratory, whereas the test of genomic position used preset thresholds. A custom program ranked the GTDB genomes without detectable RF1 by how often alignments continued through UAG.
- **Outputs:** Presence of *prfA* and of a junction in each genome, and a ranking of genomes by alignments through UAG.

### E3. Raw metagenomic reads likewise do not yield a lineage-matched *prfA* for any of the five species, although they firmly support its absence in only two.

To test whether *prfA* had merely failed to assemble, sequencing runs that contain the five species were searched for *prfA* reads matching the lineage of each species. Given its sequencing depth, each species should have yielded 24–282 such reads if it had the gene (5–59 with the general motifs alone), yet the search did not attribute any to the five. By contrast, two general RF1 motifs recovered the gene in all 73 positive controls (55 genomes, each sought by its own RF1 sequence). The lineage-specific motifs likewise recovered it in five of five controls, each a run that contains a relative with RF1 (four SFMI01, one CAKUFA01). With the target genus omitted from the reference set, 88–94% of fragments cut from reference RF1 proteins were still placed in the correct family, whereas reads of the Clostridia were attributed by genus. Reads were also followed from the genes that normally flank *prfA*, and 190 of these 191 reads continued into the site from which *prfA* is missing. For two of the Clostridia, horse SFMI01 and ZC3RG03, these results argue firmly against a lineage-matched *prfA* that was left unassembled.

**Limitations.** A divergent or horizontally acquired RF1 would escape a search by lineage. The co-occurrence search for such an RF1 was underpowered, and evidence of absence is weak for three of the five species.

- **Data:** Raw read runs (D4); Source projects (D3)
- **Inputs:** Metagenomic runs that contain the five species, among them SRR24915835 (JAUNDF01) and SRR6425796 (the apparent source of ZC3RG03 assembly GCA_937907055.1). For testing detection, 73 positive controls (each an assembly paired with a run) and five runs that each hold a relative with RF1.
- **Method:** Reads were searched for lineage-matched *prfA* with a custom program, and the number expected was derived from the sequencing depth of each species. The preset minimum for judging absence was 20 expected reads. The lineage-specific motifs were exploratory. The two firmly supported species clear the minimum with one general motif alone (horse SFMI01, 59 expected and 0 seen; ZC3RG03, 55 expected and 1 related read). The 282 expected reads of ZC3RG03 are summed over nine motifs. The other SFMI01 species clears the minimum only with the lineage-specific motifs (28 expected, against 5 without them), as would JAUNDF01 (42 expected, against 18). Sensitivity was measured in the controls and by omitting the target genus from the reference set. Reads extending from the flanking genes were followed into the usual *prfA* site.
- **Outputs:** Numbers of *prfA* reads observed and expected for each species, recovery of the gene in each control, and the sequence into which each flanking read continued.

### E4. Gene predictions show that three of the four Clostridia also encode a glutamate-type tRNA that could read UAG.

Because the anticodon CUA can pair with UAG, the five genomes were searched for genes encoding a tRNA with this anticodon, tRNA(CUA). Such a gene, 76 nucleotides long, was predicted in ZC3RG03 and both SFMI01 species, with one copy in each assembly. The two SFMI01 copies were identical despite coming from different species and separate sequencing projects, whereas ZC3RG03 had a different version. Each version was examined for identity elements, the features by which an aminoacyl-tRNA synthetase recognizes the tRNAs that it charges. In both versions, the tRNA body and the identity elements of the D-arm were those of a glutamate tRNA, although the acceptor end did not match in ZC3RG03. This resemblance to glutamate tRNA, already noted in an unreviewed report [6], agrees with the separate inference of glutamate from alignments of conserved genes.

**Limitations.** Resemblance to glutamate tRNA does not prove that this tRNA carries glutamate or reads UAG. Bacterial glutamyl-tRNA synthetase recognizes an anticodon base altered in CUA [6], and two species may attach glutamine instead.

- **Data:** Clostridia genomes (D1); Victivallales genome (D2)
- **Inputs:** Assemblies of the five bacteria, with the tRNA(CUA) genes on contigs JAKSQG010000048.1 (horse SFMI01), JAZRWA010000050.1 (the other SFMI01 species) and JAZQPK010000196.1 (ZC3RG03). Genome bins of six further lineages from rhinoceros feces (assemblies PRJEB91136, reads PRJNA532626), three of which met the criteria of the codon analysis.
- **Method:** tRNA genes and their anticodons were predicted with ARAGORN, and each tRNA(CUA) was checked for the identity elements of glutamate and glutamine tRNAs. The copies in each assembly were counted and their sequences were compared between assemblies.
- **Outputs:** For each genome, whether tRNA(CUA) is present, with its copy number, length and body type.

## Validation

_None._

## Follow-ups

*If some gut bacteria have lost release factor 1 and reassigned the UAG stop codon…*

### Q1. Do phages bring release factor 1 back into these bacteria to cut host proteins short?

A new genetic code may shield a cell from some viruses but expose it to others. Metagenomes indicate that code differences contribute to phage–host conflict [9], and viruses can replicate in artificially recoded *Escherichia coli* by supplying tRNAs it lacks [10]. A standard-code phage supplying release factor 1 to these gut bacteria might benefit twice, ending its own proteins correctly at UAG while truncating the host’s. An answer could show whether phage–host conflict over the code extends to bacteria that have naturally reassigned UAG.

### Q2. Did a tolerant glutamyl-tRNA synthetase predispose separate Clostridia lineages to read UAG as glutamate?

Genetic code evolution may be partly predictable, since UAG mostly aligns with glutamate at conserved positions in separate Clostridia lineages. Altering one anticodon base could let a glutamate tRNA read UAG, provided its synthetase still attaches glutamate. One such enzyme, from the bacterium *Acidithiobacillus ferrooxidans*, also accepts a glutamine tRNA [11] differing at that base, and another, from the archaeon *Pyrococcus horikoshii*, works with an engineered UAG-reading tRNA [12]. The answer might reveal whether standard-code Clostridia are one mutation away from inserting glutamate at UAG.

## Data sources

### D1. Clostridia genomes

Gut metagenome-assembled genomes of SFMI01, JAUNDF01, and ZC3RG03 (Aristaeellaceae) from animal feces

- [GCA_024404275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024404275.1/)
- [GCA_045599485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045599485.1/)
- [GCA_030526225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030526225.1/)
- [GCA_937907055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937907055.1/)
- [GCA_045628485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045628485.1/)

### D2. Victivallales genome

CASERY01 metagenome-assembled genome from chicken ceca

- [GCA_949290385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949290385.1/)

### D3. Source projects

Sequencing projects holding the bins and their reads

- [PRJNA438436](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA438436)
- [PRJNA1030165](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1030165)
- [PRJNA983076](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA983076)
- [PRJEB50943](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB50943)
- [PRJNA427653](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA427653)
- [PRJEB57055](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB57055)

### D4. Raw read runs

Runs behind the JAUNDF01 and ZC3RG03 bins

- [SRR24915835](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915835)
- [SRR6425796](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6425796)

### D5. Genome taxonomy

GTDB release 232 genomes and taxonomy used for the RF1 survey

## References

1. Prat et al. 2012, Proceedings of the National Academy of Sciences. “Carbon source-dependent expansion of the genetic code in bacteria.” *Acetohalobium arabaticum* decoded UAG as pyrrolysine only when grown on trimethylamine, switching off the *pyl* operon otherwise; Pyl-decoding bacteria carried in-frame TAGs in about 20% of ORFs. [Link](https://doi.org/10.1073/pnas.1218613110)
2. Rozhoňová 2024, ETH Zurich thesis, chapter 3. “The genetic code and evolution.” UAG was inferred as glutamate in 127 phage genomes, apparently throughout in 106 of them, mostly from wastewater or landfills; undiscovered prokaryotes with that code were one explanation, a phage code unlike the host’s the other. Eight from sheep rumen or mostly human gut appeared to use it in late genes, seven with a tRNA(CUA) bearing some glutamate identity elements. [Link](https://doi.org/10.3929/ethz-b-000706553)
3. Parks et al. 2025, bioRxiv (preprint). “First report of stop codon reassignment to tryptophan in members of the bacterial phylum Actinomycetota.” In 34 metagenome-assembled Eggerthellaceae genomes from the stool of mammals, including equids and primates, UGA appeared to be read as tryptophan, with release factor 2 lost and a tRNA(UCA) gene present, in at least two separate lineages. [Link](https://doi.org/10.64898/2025.12.01.691617)
4. Su et al. 2018, Proceedings of the National Academy of Sciences. “Novel genetic code and record-setting AT-richness in the highly reduced plastid genome of the holoparasitic plant *Balanophora*.” *Balanophora* plastids, with highly reduced, extremely AT-rich plastomes lacking tRNA genes for protein synthesis, reassigned TAG from stop to tryptophan in a novel genetic code. [Link](https://doi.org/10.1073/pnas.1816822116)
5. Ceriotti et al. 2026, Molecular Biology and Evolution. “Reshaping organellar translation and tRNA metabolism: the consequences of photosynthesis loss and massive horizontal gene transfer.” *Balanophora* species lacked the plastid release factor pRF1 but kept pRF2, and a mutated nuclear tRNA-Trp was proposed to read plastid UAG. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128298/)
6. ry-xu/genome-research, folder tag-bacteria, November 2026. Unreviewed public repository of work by AI agents: 12 genomes in six lineages read TAG as an amino acid, including all five here, with RF1 deletion junctions, glutamate in three Aristaeellaceae genera and glutamate-like tRNA(CUA) in two. [Link](https://github.com/ry-xu/genome-research)
7. Mach et al. 2022, Commun Biol. “Mining the equine gut metagenome: poorly-characterized taxa associated with cardiovascular fitness in endurance athletes.” Fecal shotgun metagenomes from 11 elite endurance horses yielded 372 metagenome-assembled genomes, deposited under BioProject PRJNA438436, alongside a 25-million-gene catalog. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9529974/)
8. Choi et al. 2026, ISME J. “Parallel Evolution of Bacteroidota as Long-Term Endosymbionts of Insects.” *Cerorastrobacter*, a scale-insect Bacteroidota symbiont using UGA as tryptophan, lacked *prfA* and *prfB* yet ended 17% of genes with UAG, 83% with UAA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13712303/)
9. Ivanova et al. 2014, Science. “Stop codon reassignments in the wild.” A metagenomic survey found stop codon reassignments in phages and bacteria, with evidence of infection across genetic codes and of phage–host antagonism based on code differences. [Link](https://doi.org/10.1126/science.1250691)
10. Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” Transfer RNAs encoded by viruses and mobile elements allowed viral replication in *Escherichia coli* stripped of three codons and the corresponding tRNA and release factor genes. [Link](https://doi.org/10.1038/s41586-023-05824-z)
11. Salazar et al. 2003, Proceedings of the National Academy of Sciences. “Coevolution of an aminoacyl-tRNA synthetase with its tRNA substrates.” One of two *Acidithiobacillus ferrooxidans* glutamyl-tRNA synthetases attached glutamate to the two glutamate tRNAs and to the glutamine tRNA with anticodon CUG, which shared two structural features with the glutamate tRNAs. [Link](https://doi.org/10.1073/pnas.1936123100)
12. Santoro 2003, Nucleic Acids Research. “An archaebacteria-derived glutamyl-tRNA synthetase and tRNA pair for unnatural amino acid mutagenesis of proteins in Escherichia coli.” The *Pyrococcus horikoshii* glutamyl-tRNA synthetase and a tRNA derived from archaeal glutamate tRNA sequences together suppressed UAG stop codons in *Escherichia coli*. [Link](https://doi.org/10.1093/nar/gkg903)

## Related conjectures

- [193. A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine](../../01-genetic-codes/193-possible-uga-recoding-in-bacteroidota/conjecture.md)
- [199. Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate](../../01-genetic-codes/199-a-possible-codon-reassignment-in-archaea/conjecture.md)
- [302. The leucine codon UUA may serve as a fourth stop codon in a clade of myxobacteria](../../01-genetic-codes/302-a-possible-uua-stop-codon/conjecture.md)
- [42. Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate](../../01-genetic-codes/042-a-possible-four-nucleotide-codon-in-phages/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some gut Clostridia may have lost release factor 1 and reassigned stop codon UAG to glutamate (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/291

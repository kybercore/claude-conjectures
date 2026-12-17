---
id: 193
title: "A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Horizontal transfer", "Gut", "Genetic code and translation", "Horizontal gene transfer", "Codon reassignment", "Stop codons", "tRNA", "Microbial genomics", "Molecular evolution", "genetic code", "stop codon reassignment", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Protein databases"]
related: [48, 81, 43, 191]
version: 1
released_at: "2026-12-17T16:20:55Z"
source: "https://conjectures.claude.com/genome-gazing/193"
---

# 193. A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine

## Teaser

In these bacteria, genes with many in-frame UGA codons often lie beside the gene for a predicted glycine tRNA that could read those codons.

## Significance if true

The codon UGA normally ends translation, but certain bacteria, including *Absconditabacteria*, have reassigned it to glycine throughout their genomes. If the conjecture is correct, some members of the phylum *Bacteroidota* would instead use both meanings in the same cell, reading UGA as a stop in most genes but as glycine in a few, much as selenocysteine insertion already reads UGA as an amino acid in only some genes. Such dual reading could let a bacterium translate genes acquired from species with a different genetic code.

## Summary

Bacteria that have reassigned UGA to glycine [1][2] decode it with a dedicated tRNA whose anticodon is UCA [3]. If such a tRNA served only a few genes, the reassignment could escape screens that infer one code per organism [4][5]. Genome and metagenome assemblies now show that some bacteria with the standard code, mainly *Bacteroidota*, also carry a gene for a predicted glycine tRNA with this anticodon (Fig. 2a), frequently beside genes with many in-frame UGA codons. In alignments of these UGA-rich genes, largely from one gene family, standard-code homologs most often had glycine in place of UGA. Glycine occupied 82 of the 175 UGA positions where at least half of the homologs agreed, compared with 16 for the next most common residue (Fig. 1b). Likewise, at positions where only one of two related gene copies had an in-frame UGA, the other had a glycine codon in most cases. Some standard-code *Bacteroidota* may thus translate UGA as glycine in a few UGA-rich genes (Fig. 1a).

![In one Bacteroidota cell UGA ends translation in most genes, while a predicted tRNA may read it as glycine in a few UGA-rich genes, and two bar charts show that homologs and related gene copies most often have glycine where in-frame UGA is changed.](figures/figure.svg)

**Fig. 1.** Some *Bacteroidota* may read the stop codon UGA as glycine in a few genes. (a) In most genes, UGA ends translation. A predicted glycine tRNA (anticodon 5′-UCA-3′) is often encoded beside genes with many in-frame UGA codons (UGA-rich genes) and may insert glycine at those codons. Solid outlines mark observed features and dashed outlines mark proposed ones. (b) Bars count UGA positions in UGA-rich genes by consensus residue, the amino acid shared by at least half of standard-code homologs. Of 175 positions with a consensus, 82 match glycine, mostly in one gene family, and 16 match threonine, the next most common residue. (c) Where only one of two related gene copies has an in-frame UGA (changed UGA), the other has a glycine codon (GGN) in 48 of 82 cases (59%), compared with 10 of 187 (5%) with a GGN triplet for changed out-of-frame UGA, the same triplet in another reading frame (control).

## Outcome

_None._

## Evidence

### E1. Genome and metagenome assemblies show that some standard-code bacteria, mainly *Bacteroidota*, carry a gene for a tRNA whose UCA anticodon is complementary to UGA.

A search of public contigs found 2,001 copies of the UCA-anticodon tRNA gene, 1,723 of which were predicted to encode a glycine tRNA. Most contigs with this gene also carried a second tRNA gene, with a UCG or CCG anticodon. This pair of tRNA genes was examined further in 20 species of *Bacteroidales* from ruminants, and in 18 of these species the pair lay within 6 kb of a gene with many in-frame UGA codons (a UGA-rich gene). By contrast, control tRNA genes had such a neighbor in only 14–33% of cases. In principle, a UCA-anticodon tRNA gene with UGA-rich neighbors could have come from contaminating *Absconditabacteria* DNA, which accounted for some localized UGA reassignments in an earlier screen [6]. However, *Absconditabacteria* do not use UGA as a stop, whereas 28% of the ordinary genes within about 10 kb of the locus ended in UGA (Fig. 2b). One caveat is that the gene finder chose the genetic code itself, and recoded genes predicted under the standard code would also end at UGA. Separately, the tRNA gene was flanked on both sides by genes of the standard-code host in 220 genomic regions. The same locus also recurred in 40 BioProjects and in at least nine closed genomes, some outside *Bacteroidota*. Together, these results argue against contamination and place the tRNA gene within standard-code genomes.

![Columns show the tRNA locus on 61 Bacteroidota contigs, 14 of Campylobacterota and 4 of other phyla, beside a predicted tRNA whose UCA anticodon is complementary to UGA, and 28% of ordinary genes within about 10 kb of the locus ending in UGA, whereas no UGA stops are expected in contaminating Absconditabacteria DNA.](figures/ev-locus-chart.svg)

**Fig. 2.** Some standard-code bacteria encode a predicted tRNA whose UCA anticodon is complementary to UGA, at a locus found mainly in *Bacteroidota*. (a) Among representative genomes, the locus (the tRNA gene near an RNase III-like gene) occurs on 61 contigs from *Bacteroidota*, 14 from *Campylobacterota*, and 4 from other phyla. (b) Within about 10 kb of the locus, 28% of predicted ordinary genes (those not rich in in-frame UGA codons) end in UGA. This result argues against contaminating DNA from *Absconditabacteria*, in which UGA is not a stop codon and no genes are expected to end in it. Dashed outlines mark predictions.

**Limitations.** Presence does not establish function, because the tRNA genes could be decaying or misannotated. Many UGA-rich genes expected to need the tRNA occurred without it, mostly near contig ends but also on one closed chromosome.

- **Data:** NCBI/INSDC; Logan, ENA/MGnify, JGI IMG; GTDB release r232 (D1)
- **Inputs:** 2,912 RNase III-like proteins and the 2,386 contigs (3 kb or longer) retrieved with them from NCBI/INSDC, Logan, ENA/MGnify, and JGI IMG. Seed assemblies for the search, including GCA_017534815.1, GCA_017439305.1, GCA_905233285.1, and GCA_027019175.1. GTDB r232 representative genomes and 4,488 assemblies of *Bacteroidales* from ruminants.
- **Method:** tRNA genes and their isotypes were predicted with tRNAscan-SE. A UCA-anticodon tRNA gene was counted as a locus if it lay within 1.5 kb of the RNase III-like gene from which the search started. Closed genomes and GTDB taxonomy were used to assign hosts. The contamination test required contigs with the locus, a UGA-rich gene, and five or more ordinary genes from a standard-code phylum. Such contigs had to come from two independent BioProjects and from a closed chromosome or an isolate, and at least 4% of their ordinary genes had to end in UGA. The need for the tRNA was tested in copies of the largest gene family that lacked a nearby RNase III-like gene. Both tests were specified in advance.
- **Outputs:** The anticodon and predicted isotype of each tRNA gene. For each contig, the host phylum, BioProject, flanking genes, and share of ordinary genes ending in UGA.

### E2. Protein alignments show that UGA most often matches glycine in UGA-rich genes beside the UCA-anticodon tRNA gene, although most matches come from one gene family.

The UGA-rich genes were aligned with standard-code homologs to test whether UGA lies at conserved glycine positions, as it often does in bacteria that read it as glycine [3]. At 175 UGA positions, at least half of the homologs agreed on one residue. This consensus residue was glycine at 82 positions (47%) and threonine, the next most common, at 16 (Fig. 3a). The match to glycine was not confined to the largest gene family: in a separate analysis of closely spaced UGA codons in 11 other families, glycine occupied 40 of 64 consensus positions (Fig. 3a). UGA nevertheless matched glycine less often than ordinary glycine codons did. When positions without a consensus were included, glycine occupied 26% of UGA positions in the main analysis (15% in another count), compared with about 50% of positions with ordinary glycine codons (Fig. 3b). A second line of evidence came from 26 pairs of related gene copies (32–99% identical, each copy with two or more UGAs, from families with a type IX secretion domain). At positions where only one copy had an in-frame UGA, the other had a glycine codon in 48 of 82 cases (direction of change not determined), compared with only 10 of 187 for the same triplet out of frame (Fig. 1c). Gene families in genomes where the tRNA gene was not found showed the same pattern, so these changes do not show which tRNA reads the codon. Both the alignments and the substitutions thus fit the use of UGA as a glycine codon in these genes.

![Columns, each above its codon and the aligned homolog residue, show glycine at 82 of 175 UGA positions with a consensus, against 16 for threonine, and at 40 of 64 in 11 other gene families, while 26% of all UGA positions match glycine, against about 50% for ordinary glycine codons.](figures/ev-glycine-chart.svg)

**Fig. 3.** In UGA-rich genes, UGA most often aligns with glycine in standard-code homologs, although most matches come from one gene family. (a) The consensus residue, shared by at least half of the homologs, is glycine at 82 of 175 UGA positions and threonine at 16. In a separate analysis of closely spaced UGA codons in 11 other families, glycine occupies 40 of 64 consensus positions. (b) When the main analysis includes positions without a consensus, 26% of UGA codons match glycine (15% in another count), compared with about 50% of ordinary glycine codons (GGN, control).

**Limitations.** Alignments cannot show how the host reads UGA, because untranslated genes acquired from *Absconditabacteria* would look the same. One count found that UGA matched glycine at only 6 of 121 positions on confirmed *Bacteroidota* contigs.

- **Data:** GTDB release r232 (D1); Metagenome contigs; NCBI genome assemblies (D2)
- **Inputs:** UGA-rich genes from the 1,997 of 2,386 contigs (3 kb or longer) that carry the tRNA gene, grouped at 70% identity into 517 clusters. Standard-code homologs from the Genome Taxonomy Database (GTDB r232; 7,000 genomes of *Bacteroidota* and 300 of *Campylobacterota*). For the 11 other families, GTDB contigs with the tRNA locus. For other tests, 120,717 public mass spectra, closed chromosomes and further loci (372 held-out loci and those on shorter contigs).
- **Method:** In the main analysis, a custom program identified reading frames of at least 150 codons that overlapped ordinary open reading frames by at most 20%. A frame was counted as UGA-rich if it had at least five UGAs and at least 1.5 per 100 codons. Homologs were found with DIAMOND (E ≤ 10⁻⁵, 25–80% identity, at least 80 aligned positions), with UGA and arginine codons masked. A position was scored if it had at least two homologs and 30% identity over the five positions on either side (319 UGA positions in 27 families, and 956 positions of ordinary glycine codons). With two homologs, one residue counted as the consensus even if they disagreed. Glycine had to occupy 40% or more of consensus positions and to outnumber every other residue at least threefold. A contig’s other genes were used to confirm its host. The main analysis and the tests on further loci were specified in advance, apart from the choice of GTDB for homologs.
- **Outputs:** The consensus residue of the homologs at each position, tallied by codon, gene family and contig set.

### E3. Protein searches show that the UGA-rich genes have close homologs in *Absconditabacteria* as well as in *Bacteroidota*, but leave open which group is nearer.

Nearest homologs were identified to assess whether the genes beside the UCA-anticodon tRNA gene could have come from *Absconditabacteria*, which already use UGA at glycine positions [3]. Of 36 such genes in *Bacteroidota*, 16 were nearest to an *Absconditabacteria* protein and 20 to another *Bacteroidota* protein (Fig. 4a). Among the 23 genes that were UGA-rich, however, *Absconditabacteria* supplied most of the nearest homologs (13), as they did in a larger search of UGA-rich genes. In GC-rich hosts, base composition also set the UGA-rich genes apart from the surrounding DNA: their GC fraction at third codon positions was only 0.24–0.46, compared with 0.60–0.69 in the flanking genes (Fig. 4b). This shift was in the direction of *Absconditabacteria*, whose copies of the largest gene family had still lower values (0.14–0.21). These observations are consistent with acquisition of the UGA-rich genes from bacteria that read UGA as glycine.

![Two split bars under a small gene map show the nearest homolog in Absconditabacteria for 13 of 23 UGA-rich genes and 16 of 36 candidate genes beside the tRNA gene, and in Bacteroidota for the rest, while a range plot places third-position GC of UGA-rich genes in GC-rich hosts (0.24–0.46) between that of their flanking genes (0.60–0.69) and Absconditabacteria copies of the largest gene family (0.14–0.21).](figures/ev-kin-chart.svg)

**Fig. 4.** UGA-rich genes of *Bacteroidota* have close homologs in both *Bacteroidota* and *Absconditabacteria*, the latter of which read UGA as glycine. (a) *Absconditabacteria* supplied the nearest homolog (best protein match) for 16 of 36 candidate genes that have a homolog and lie beside the UCA-anticodon tRNA gene, including 13 of 23 rich in in-frame UGA codons (stripes). *Bacteroidota* supplied the rest. The searches overstate closeness to *Absconditabacteria*, leaving open which group is nearer. (b) Bars span GC fractions at third codon positions. In GC-rich hosts, UGA-rich genes (0.24–0.46) fall between their flanking genes (control, 0.60–0.69) and *Absconditabacteria* copies of the largest UGA-rich gene family (0.14–0.21).

**Limitations.** The searches overstate closeness to *Absconditabacteria*, the proposed gene donors, because *Bacteroidota* sequences were fragmented or left out. Strain comparisons failed to show purifying selection on the genes in the host, as donor-only clades were equally constrained.

- **Data:** GTDB release r232 (D1); Metagenome contigs
- **Inputs:** 36 candidate genes in *Bacteroidota* that had a usable homolog. For the larger search, 517 clusters of UGA-rich genes (70% identity) and proteins from 8,197 GTDB r232 genomes: 7,000 of 23,901 *Bacteroidota*, 300 *Campylobacterota*, and 897 *Gracilibacteria*. These genomes included 143 from *Absconditabacteria*.
- **Method:** The clusters were searched against GTDB proteins with DIAMOND, and the best hit of at most 75% identity was counted as the nearest homolog. The test of third-position GC, which required a correlation (rho) of at least 0.5 with the host, was specified in advance, as was one of the two strain comparisons. dN/dS was estimated over 485 differing codons in five pairs of UGA-rich genes. The two copies in each pair shared a *Bacteroidota* contig and were nearer to each other than to any copy known from *Absconditabacteria* or their relatives.
- **Outputs:** The taxon that supplied the nearest homolog of each gene or cluster, GC fractions at third codon positions and dN/dS values.

### E4. Protein alignments of the UGA-rich genes also show an excess of tryptophan matches at the arginine codon CGA, but do not settle whether this codon is reassigned.

CGA was examined because *Absconditabacteria* are predicted to read it as tryptophan instead of arginine [6]. This codon is also complementary to the UCG anticodon of the second tRNA encoded at many *Bacteroidota* loci. When the UGA-rich genes were aligned with standard-code homologs, CGA matched tryptophan at 10 of 77 positions (13%; Fig. 5). By comparison, four other arginine codons did so at only 2 of 507 positions (Fisher’s exact test, *P* = 5 × 10⁻⁸). The excess did not extend to ordinary neighboring genes, where CGA matched arginine at 328 of 604 positions and tryptophan at only 3. Even in the UGA-rich genes, however, CGA matched arginine (14 positions) more often than it matched tryptophan (Fig. 5). The alignments therefore neither establish nor exclude a reassignment of this codon.

![A bar chart beside two small alignment drawings shows CGA in UGA-rich genes matching tryptophan at 13% of positions, against under 1% for four other arginine codons and for CGA in ordinary neighboring genes, but matching arginine at 18%.](figures/ev-tryptophan-chart.svg)

**Fig. 5.** In genes rich in in-frame UGA codons (striped), the arginine codon CGA shows excess tryptophan matches, but its reassignment remains unsettled. A match means that at least half of standard-code homologs have that residue at the aligned position. Ordinary neighboring genes were instead aligned with one another, under a different rule. At top, CGA matches tryptophan at 13% of positions, exceeding two controls: four other arginine codons (AGA, AGG, CGU, and CGC) in the same genes (0.4%, *P* from Fisher’s exact test) and CGA in ordinary neighboring genes (0.5%). At bottom, the same 77 CGA positions in UGA-rich genes match arginine (18%) more often than they match tryptophan.

**Limitations.** The tryptophan matches may not reflect reassignment, because they were unevenly distributed across sequences. Arginine matches were not much rarer at CGA than at four other arginine codons (18% versus 24%), which weighs against reassignment.

- **Data:** GTDB release r232 (D1); Metagenome contigs
- **Inputs:** The 517 clusters of UGA-rich genes, aligned with standard-code homologs from the Genome Taxonomy Database (GTDB r232). As a negative control, the ordinary neighboring genes at the same loci. For other counts, closed chromosomes and assemblies of *Bacteroidales* from ruminants.
- **Method:** UGA and arginine codons were masked for alignment, and the consensus was the residue shared by at least half of the homologs. To support reassignment, CGA had to meet both expected rates over ten or more positions from three families, with *P* < 0.01 for each residue (Fisher’s exact test). The other four codons had to match arginine at 25% or more of positions and match tryptophan at no more than 3%. Reassignment was to be rejected if CGA matched tryptophan at no more than 5% of positions and matched arginine at least half as often as those codons did. This test was specified in advance. In the assemblies from ruminants, CGA was counted together with the remaining arginine codon, CGG.
- **Outputs:** The consensus residue at each position of CGA and of four other arginine codons, with *P* values for the differences between them.

## Validation

_None._

## Follow-ups

*If some Bacteroidota read the stop codon UGA as glycine in a few genes…*

### Q1. Does the UGA-reading tRNA promote glycine insertion by curbing production of its competitor, release factor 2?

The genetic code might change more readily if a new tRNA also weakened a codon’s old meaning. To make release factor 2, which stops translation at UGA, *Escherichia coli* ribosomes bypass a premature UGA in the factor’s mRNA [7] by an autoregulatory frameshift broadly conserved in bacteria [8]. Where *Bacteroidota* keep this control, inserting glycine at that UGA could preempt the frameshift and deplete the factor. This shortage might explain how UGA-rich genes are translated, at the cost of leakier stops elsewhere.

### Q2. Can glycine codons in ordinary genes drift to UGA, making the UGA-reading tRNA indispensable?

A new codon meaning could become permanent without ever benefiting the cell. One mutation turns the glycine codon GGA into UGA, and a tRNA masking that change in an essential gene would itself become essential. Such drift is plausible, because UGA interchanges with standard glycine codons [3] in oral *Absconditabacteria*, and bacteria engineered to read through UAG stops evolved new UAGs within genes [9]. Affected *Bacteroidota* genes, easily mistaken for pseudogenes, might show how reassignment spreads while UGA still means stop.

## Data sources

### D1. GTDB release r232

Genomes and proteins of *Bacteroidota*, *Campylobacterota*, *Gracilibacteria*, and *Absconditabacterales* used to find standard-code and nearest homologs

### D2. NCBI genome assemblies

Bacterial assemblies carrying the UCA-anticodon tRNA and UGA-rich genes, including closed chromosomes

- [GCF_019551475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019551475.1/)
- [GCA_017534815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017534815.1/)
- [GCA_902788095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902788095.1/)
- [GCA_905233285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905233285.1/)
- [GCA_017443345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017443345.1/)
- [GCA_017439305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_017439305.1/)
- [GCA_019163175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019163175.1/)
- [GCA_900315935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900315935.1/)
- [GCA_027019175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027019175.1/)
- [CM134218](https://www.ncbi.nlm.nih.gov/nuccore/CM134218)

### D3. Public metagenome contigs

Assembled contigs from Logan, ENA/MGnify, and JGI IMG carrying the RNase III-like gene and tRNA locus

## References

1. Rinke et al. 2013, Nature. “Insights into the phylogeny and coding potential of microbial dark matter.” Single-cell genomes from 201 uncultivated archaeal and bacterial cells across 29 mostly uncharted lineages revealed a novel amino acid assignment for the opal (UGA) stop codon. [Link](https://doi.org/10.1038/nature12352)
2. Hanke et al. 2014, Frontiers in Microbiology. “Recoding of the stop codon UGA to glycine by a BD1-5/SN-2 bacterium and niche partitioning between Alpha- and Gammaproteobacteria in a tidal sediment microbial community naturally selected in a laboratory chemostat.” Proteomics of a chemostat-enriched tidal-sediment BD1-5/SN-2 bacterium found 97 peptides unique to UGA-as-glycine translation versus 3 for tryptophan and none for stop, confirming glycine recoding. [Link](https://doi.org/10.3389/fmicb.2014.00231)
3. Campbell et al. 2013, Proceedings of the National Academy of Sciences. “UGA is an additional glycine codon in uncultured SR1 bacteria from the human microbiota.” A single-cell genome of an oral SR1 bacterium showed in-frame UGA codons in 85% of genes, decoded as glycine by a dedicated tRNA(Gly)UCA rather than terminating translation. [Link](https://doi.org/10.1073/pnas.1303090110)
4. Shulgina & Eddy 2022, Bioinformatics. “Codetta: predicting the genetic code from nucleotide sequence.” Presented a tool inferring one genetic code per organism by pooling codon-to-amino-acid alignments of conserved protein profiles across input sequence, with high accuracy on yeast and mitochondrial benchmarks. [Link](https://doi.org/10.1093/bioinformatics/btac802)
5. Rozhoňová 2024, thesis, ETH Zurich. “The genetic code and evolution.” Screened viral contigs with Codetta and noted that its detection of partial genome recoding might improve if it could predict several genetic codes. [Link](https://doi.org/10.3929/ethz-b-000706553)
6. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A genome-wide screen of over 250,000 prokaryotic assemblies inferred one decoding per codon, found *Absconditabacteria* reading CGA/CGG as tryptophan, and traced localized stop-codon reassignments to contamination. [Link](https://doi.org/10.7554/elife.71402)
7. Craigen et al. 1985, Proceedings of the National Academy of Sciences. “Bacterial peptide chain release factors: conserved primary structure and possible frameshift regulation of release factor 2.” The *Escherichia coli* release factor 2 gene contained a premature in-frame UGA, and protein and DNA sequencing implied that a frameshift allowed translation to be completed. [Link](https://doi.org/10.1073/pnas.82.11.3616)
8. Prince et al. 2025, mBio. “Conservation and evolution of the programmed ribosomal frameshift in prfB across the bacterial domain.” A survey of over 12,000 bacterial genomes found the autoregulatory frameshift motif of the release factor 2 gene broadly conserved and suggested that the motif was ancestral. [Link](https://doi.org/10.1128/mbio.01055-25)
9. Tack et al. 2018, Scientific Reports. “Evolving Bacterial Fitness with an Expanded Genetic Code.” In bacteria engineered to depend on reading UAG as nitrotyrosine, the codon remained ambiguous after 2,000 generations, but improved fitness allowed new UAG codons to populate protein-coding sequences. [Link](https://doi.org/10.1038/s41598-018-21549-w)

## Related conjectures

- [48. SR1 bacteria with a variant genetic code may carry genes that their bacterial hosts translate](../../01-genetic-codes/048-standard-code-like-genes-in-sr1-bacteria/conjecture.md)
- [81. A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons](../../01-genetic-codes/081-stop-codon-recoding/conjecture.md)
- [43. A natural glycine tRNA may read four-base codons in an order of gut bacteria](../../01-genetic-codes/043-codon-length-in-gut-bacteria/conjecture.md)
- [191. Some inovirus-like phages may use their own tRNA to read a serine codon as glycine](../../01-genetic-codes/191-sense-codon-reassignment-in-phages/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/193

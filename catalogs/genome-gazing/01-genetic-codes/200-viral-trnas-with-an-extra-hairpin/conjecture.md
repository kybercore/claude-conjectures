---
id: 200
title: "Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Phages", "Code and translation", "Phages and archaeal viruses", "Genetic code and translation", "tRNA", "RNA biology", "Virus genomics", "Aminoacylation", "Bacteriophage", "RNA reads", "Phages, plasmids, and prokaryotes including Xanthomonadaceae and Actinomyces", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Protein databases", "DNA reads"]
related: [29, 132, 63, 72]
version: 1
released_at: "2026-12-17T16:20:58Z"
source: "https://conjectures.claude.com/genome-gazing/200"
---

# 200. Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin

## Teaser

When the true anticodon is UAU, the extra hairpin usually carries GAU, a proposed signal for the host’s synthetase to attach isoleucine.

## Significance if true

A transfer RNA (tRNA) normally has one anticodon hairpin, which reads a codon and often also tells a synthetase which amino acid to attach. Some viral tRNA genes, however, have an alternative isoleucine anticodon and carry the sequence of the usual one on a second hairpin. If the conjecture is correct, selection would preserve this sequence, which the host’s synthetase could recognize as a cue to attach isoleucine. Such recognition would let a tRNA change its anticodon yet keep its amino acid.

## Summary

A tRNA with a UAU anticodon can read the isoleucine codon AUA, but some isoleucyl-tRNA synthetases charge it poorly [1]. UAU tRNAs with a long variable region [2][3] or possible five-stem structures [4] are already known. In other tRNAs, features outside the anticodon can direct charging [2][4][5][6], and an artificial anticodon-like hairpin modestly enhanced charging by an engineered synthetase [7]. Scans of genomes and metagenomes have now uncovered natural UAU tRNA genes with an extra hairpin whose loop carries GAU, the usual isoleucine anticodon. These genes occur in viruses and in nearly all examined species of *Actinomyces*, bacteria that appear to lack the standard means of reading AUA. In metagenomes, 503 of 542 UAU genes with the hairpin have the GAU triplet, whereas genes with other anticodons rarely do. Moreover, between related viral UAU genes with the hairpin in the same position, the triplet changed only 0.17 times as often as other loop positions. Selection may thus conserve GAU in these viral tRNAs, where the host’s isoleucyl-tRNA synthetase is proposed to recognize it and attach isoleucine (Fig. 1a).

![The usual isoleucine tRNA, whose GAU anticodon is held by a synthetase, stands beside a viral tRNA with a UAU anticodon and GAU on an extra hairpin, which a dashed host synthetase may recognize to attach isoleucine, above bars showing that most extra hairpins in UAU genes carry GAU and that this triplet changes less often than the rest of its loop.](figures/figure.svg)

**Fig. 1.** Some viral tRNA genes carry a second isoleucine anticodon sequence, GAU, that may be conserved by selection. (a) Isoleucyl-tRNA synthetase recognizes the usual tRNA’s GAU anticodon and attaches isoleucine. The viral tRNA’s anticodon is UAU, which may read the isoleucine codon AUA, but the host synthetase may recognize GAU on a predicted extra hairpin and attach isoleucine. Dashed lines mark proposed steps. (b) Among metagenome tRNA genes with the extra hairpin, its loop carries GAU in 503 of 542 genes with a UAU anticodon, versus 18 of 886 control genes with other anticodons. (c) In 879 pairs of related viral UAU genes with identically placed hairpins, 88 of 2,637 positions changed in the GAU triplet, versus 694 of 3,516 in the rest of the loop (control). Triplet positions thus changed 0.17 times as often as control positions, although this ratio rises to 0.46 when pairs with differently placed hairpins are included.

## Outcome

_None._

## Evidence

### E1. In public virus DNA, some tRNA genes with a UAU anticodon carry an extra hairpin whose GAU triplet appears to be conserved.

Virus DNA in IMG/VR [8] and INPHARED was scanned for tRNA genes with an extra hairpin between the anticodon and T arms. Although the scan ignored the sequence of the hairpin’s loop, most such genes with a UAU anticodon had GAU, the usual isoleucine anticodon, at the loop’s center. This combination occurred in 1,934 distinct sequences, largely from one tRNA family (Fig. 2a). In a test set from a larger metagenome collection that includes the virus data, 503 of 542 UAU genes with the hairpin had GAU, compared with 18 of 886 control genes with other anticodons (Fig. 1b). The sequences flanking this triplet were able to pair into a stem far more often than flanks swapped between genes. The paired positions also covaried more strongly than any others tested, which supports a conserved hairpin. Moreover, in tRNA sequenced from seawater [9], a UAU family from unidentified hosts retained this hairpin in all 38 molecules that spanned its site. Between related viral UAU genes, the triplet itself changed only 0.22 times as often as other loop positions (*P* = 2.1 × 10⁻⁹⁶; Fig. 2b). A second analysis broadly agreed, and a third analysis, limited to gene pairs with the hairpin in the same position, gave 0.17 (*P* = 2 × 10⁻⁹³; Fig. 1c). Such slow change is expected if the triplet is under selection.

![A tRNA cloverleaf with a UAU anticodon and GAU on an extra hairpin, found in 1,934 distinct viral sequences, stands beside bars showing that the triplet changes 0.22 times as often as the other four loop positions between related genes.](figures/ev-census-chart.svg)

**Fig. 2.** Some viral tRNA genes with a UAU anticodon carry an extra hairpin whose GAU triplet appears conserved. (a) GAU, the usual isoleucine anticodon, occupies the center of the hairpin’s loop in 1,934 distinct sequences, largely from one tRNA family. (b) Bars show changes per position between related viral UAU genes, relative to the other four positions of the same loop (control, set to 1). The triplet changed 0.22 times as often as the control, and such slow change is expected under selection. The *P* value compares the triplet with the control (Fisher’s exact test).

**Limitations.** The hairpin could be a duplication remnant whose apparent conservation is inflated by shared ancestry. One estimate of the triplet’s change rate, relative to other loop positions, rose from 0.17 to 0.46 with differently placed hairpins included.

- **Data:** IMG/VR v4.1 (D1); INPHARED phage genomes (D2); Metagenome sequences; tRNA sequencing of seawater (PRJNA1201851)
- **Inputs:** The scan covered IMG/VR v4.1 (15,722,824 records, 160.2 Gb), INPHARED (51,332 GenBank records, 2.3 Gb), and 8.3 Gb of reversed control sequence. The metagenome collection supplied 619 UAU, 102 CUA, and 80 UCA genes with the extra hairpin. Its separate test sets contained 542 UAU, 63 CUA, and 139 UCA genes and 886 control genes. Seawater tRNA reads came from 66 O’ahu sequencing runs (PRJNA1201851).
- **Method:** A custom program scanned virus DNA for anticodon arms followed by an extra hairpin, each with a seven-nucleotide loop closed by at least four of five base pairs. The score cutoff (45) was exploratory. To assess conservation, changes at the triplet and other loop positions were compared in nearest-neighbor gene pairs with 60–97% identity outside both hairpins (Fisher’s exact test). The third analysis used 2,058 distinct viral genes from a second scan and 424 distinct cellular genes from the genomes of 199,073 species, and paired only genes with equal spacer lengths on both sides of the extra hairpin. Its 879 viral pairs differed at 88 of 2,637 triplet positions and 694 of 3,516 others, and its 157 cellular pairs at 34 of 471 and 145 of 628 (p = 3 × 10⁻¹³). In the metagenome collection, genes found by a separate search were tested for flank pairing, A37, and covariation (ranked across 105 pairs of positions), and genes that this search missed were tested for triplet recurrence. CRISPR spacers linked phages to hosts. The conservation, recurrence, and A37 tests were preset, without a conservation threshold for cellular UAU genes. The equal-spacer condition was exploratory, set with the first counts known, and was defined without regard to loop sequences.
- **Outputs:** The analysis gave counts of distinct sequences for each anticodon and triplet, covariation for each pair of positions and a conservation ratio for each anticodon.

### E2. Genomes of nearly all *Actinomyces* species examined encode a similar tRNA, and all appear to lack *tilS*, which most bacteria use to read AUA codons.

Beyond viruses, a genome survey found UAU genes with the GAU hairpin in 407 of 199,073 prokaryotic species, and 56 of the 57 *Actinomyces* species scanned encode a UAU tRNA with an extra hairpin. Most bacteria read the isoleucine codon AUA with tRNA-Ile2, which the enzyme TilS modifies for this purpose. A separate search did not detect the gene for this enzyme, *tilS*, in any of 58 *Actinomyces* species but found it in 64 of 66 closely related species. *Actinomyces* nevertheless uses AUA, about half as often as its relatives do, and a UAU anticodon can read this codon without modification [1][10]. At least one species, *A. graevenitzii*, expresses its UAU gene, as shown by tRNA sequencing of human tongue samples [11], in which all 128 molecules that spanned the hairpin’s site retained the hairpin. Like mature tRNAs, the full-length molecules also ended in CCA, which the gene almost never encodes. Together, these results make the UAU tRNA the candidate AUA reader in *Actinomyces*.

**Limitations.** Expression does not show that this tRNA reads AUA or needs its extra hairpin. Hairpin-less UAU tRNAs are charged in other bacteria and encoded by *tilS*-lacking bifidobacteria that share a synthetase type with *Actinomyces*.

- **Data:** Actinomyces RefSeq assemblies (D4); Actinomycetaceae genomes; Xanthomonadaceae genomes; tRNA sequencing of tongue samples (GSE304916)
- **Inputs:** The surveys used GTDB R232 genomes of 199,073 prokaryotic species and, for *tilS*, of 58 *Actinomyces* and 66 closely related species. Other sets comprised nine *Bifidobacterium* genomes without *tilS* and 286 *Xanthomonadaceae* genomes. Tongue tRNA reads came from GSE304916, and 140 assemblies with the UAU gene were checked for encoded CCA. Enrichment was retested in 187,214 further genomes.
- **Method:** A custom program identified tRNA-Ile genes by their cloverleaf structure. For the *tilS* survey, *Actinomyces* was defined as in GTDB, that is, without *tilS*-bearing *A. mediterranea* and its relatives. Separately, 20 *Actinomyces* RefSeq assemblies and 46 relatives were checked for annotated *tilS* and searched in six frames with NCBIfam profile TIGR02432 (post hoc cutoff). From the tongue samples, 143 molecules were selected by their first 22 nucleotides. To test for enrichment, UAU genes with the GAU hairpin were compared with those without an extra hairpin in 1,912 *tilS*-positive genomes, by host family within phyla. This test had a preset minimum odds ratio of 3 and was repeated on new genes from the further genomes. The comparison in phages used inferred hosts.
- **Outputs:** Species were scored for *tilS* and the UAU gene, AUA was counted per 1,000 codons, and UAU genes with and without the hairpin were tallied by host synthetase type.

### E3. Public transposon sequencing shows that one *Xanthomonas hortorum* strain with a UAU tRNA gene tolerates disruption of *tilS*, as expected if this tRNA reads AUA.

UAU genes with the extra hairpin also occur in *Xanthomonadaceae* that retain *tilS*. In such bacteria, a UAU tRNA that reads AUA could make both TilS and its substrate, tRNA-Ile2, dispensable. Transposon sequencing (Tn-seq) libraries were therefore compared for three *X. hortorum* strains, one of which carries a UAU gene. This strain tolerated insertions at 12 of 13 sites in *tilS*, whereas its two sister strains had no insertions in this gene. If a second copy of *tilS* explained this tolerance, the strain would still depend on tRNA-Ile2, but unlike its sisters, it also had insertions at 3 of 4 sites in the tRNA-Ile2 gene. These results argue against a second copy as the cause and instead suggest that in this strain the UAU tRNA reads AUA through its anticodon.

**Limitations.** Correlation alone does not show that the UAU gene causes tolerance of *tilS* disruption. The extra hairpin was not sequenced in the tolerant strain; in related strains it forms only three of five base pairs.

- **Data:** Xanthomonas Tn-seq libraries (D5)
- **Inputs:** The public Tn-seq libraries (SRP604151) came from *X. hortorum* CFBP8641, which carries the UAU gene, and sister strains CFBP8638 and CFBP8642, which do not.
- **Method:** To compare the strains’ tolerance, 13 sites in *tilS* and 4 sites in the tRNA-Ile2 gene were scored for transposon insertions in each strain.
- **Outputs:** Sites with insertions were counted for each gene and strain.

### E4. Protein alignments at recoded stop codons do not resolve whether the extra hairpin determines which amino acid a viral tRNA inserts.

Because both triplets of a UAU tRNA correspond to isoleucine, the hairpin’s effect was instead tested in suppressor tRNAs, which read the stop codons that some phages recode [12]. A reanalysis of a published screen [13] found the extra hairpin in some of the suppressors active in *Escherichia coli* extract. In viruses, a minority of suppressor genes encode this hairpin, often with a glutamine or tryptophan anticodon in place of GAU. As expected if a synthetase recognizes it, this triplet predicted the inserted amino acid (inferred from homologous proteins) in 35 of 37 tRNA families. However, the true anticodon and the rest of the tRNA (its body) nearly always made the same prediction, so their effects could not be separated. Among suppressors whose bodies resemble tryptophan tRNA, two comparisons pointed in opposite directions. At UAG codons, tryptophan was inferred at 12 of 18 sites when the triplet specified tryptophan, but at none of 61 when it specified glutamine. At UGA codons, tryptophan was inferred whether the hairpin was present (12 of 13 families) or absent (20 of 21). The UAG comparison thus favors a role for the hairpin, but these UGA suppressors do not appear to need it.

**Limitations.** The tRNA body, rather than the hairpin, could determine the inserted amino acid. The hairpin’s triplet predicted this amino acid no better than the body at UGA codons, counting against the hairpin, although not conclusively.

- **Data:** IMG/VR v4.1 (D1); INPHARED phage genomes (D2); UniRef90 and Swiss-Prot (D3)
- **Inputs:** Contigs from IMG/VR v4.1 and INPHARED were used if they encoded exactly one kind of suppressor. UAG suppressors without the hairpin were limited to 12 genes per family and acceptor end. Viral UniRef90 2026_03, UniProtKB/Swiss-Prot 2026_03, and INPHARED open reading frames (clustered at 90% identity) supplied 2,016,414 reference proteins.
- **Method:** To infer inserted amino acids, six-frame translations were aligned to at least three homologs (MMseqs2, E ≤ 10⁻⁵, 25–95% identity). Masked CAG and UGG codons were positive controls. A family was assigned an amino acid that reached three sites, 40% of sites, and twice the count of the runner-up. The anticodon was taken to predict glutamine at UAG and tryptophan at UGA, and a custom naive Bayes classifier assigned bodies to glutamine, tryptophan, or glycine. Three families whose triplet appeared to override the body were excluded, because similar bodies without the hairpin often gave the same amino acid. The UGA comparison used identical acceptor ends, whereas the UAG comparison set one tryptophan-triplet family (any acceptor end) against three glutamine-triplet families (tryptophan-type end). Decision thresholds and families at 80% body identity were preset, whereas the UAG comparison and the reported finer families (85%) were exploratory.
- **Outputs:** Each family’s inferred amino acid was scored for agreement with the triplet, body, and anticodon.

## Validation

_None._

## Follow-ups

*If some viral tRNAs conserve a second isoleucine anticodon for the host’s synthetase to recognize…*

### Q1. Does the tRNA switch folds, showing GAU to the synthetase and UAU to the ribosome?

A tRNA that alternates between two folds would break the rule that one L shape serves both synthetase and ribosome. To reach the synthetase’s anticodon-binding site, the GAU hairpin might trade places with the UAU hairpin. Refolding is plausible, since a tRNA mimic from brome mosaic virus rearranges to bind a synthetase [14] and since an archaeal modifying enzyme holds tRNA in an alternative fold [15]. An answer could show whether the tRNA refolds after every charging or can decode with either anticodon.

### Q2. Does the GAU hairpin let phages switch anticodons to escape a tRNA-cutting host defense?

Unusual viral genes can be the first sign of an undiscovered host defense. Phage T5 makes a variant tRNA that resists an antiphage nuclease [16], but phages typically avoid encoding tRNAs targeted in the anticodon itself [17], which cannot mutate freely. If a nuclease recognized the host’s TilS-modified anticodon for AUA, phages might escape by switching to UAU, with the GAU hairpin preserving charging. Finding such a nuclease could show that conflict with hosts produces new tRNA architectures.

## Data sources

### D1. IMG/VR v4.1

Uncultivated virus genomes scanned for two-hairpin tRNA genes and residues at stop codons

### D2. INPHARED phage genomes

GenBank phage genomes scanned with the same method

- [OL539447.1](https://www.ncbi.nlm.nih.gov/nuccore/OL539447.1)

### D3. UniRef90 and Swiss-Prot

Protein homologs (release 2026_03) used to call residues at in-frame stop codons

### D4. Actinomyces RefSeq assemblies

*Actinomyces* genomes checked for *tilS* and the long tRNA-Ile gene

- [GCF_001553565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001553565.1/)
- [GCF_001553935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001553935.1/)
- [GCF_001278845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001278845.1/)
- [GCF_002999235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002999235.1/)
- [GCF_003606385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003606385.1/)
- [GCF_004010955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004010955.1/)
- [GCF_004798665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004798665.1/)
- [GCF_009930875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009930875.1/)
- [GCF_013184985.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013184985.2/)
- [GCF_014595995.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014595995.2/)
- [GCF_015711475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015711475.1/)
- [GCF_005696555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_005696555.1/)
- [GCF_004102025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004102025.1/)
- [GCF_019974135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019974135.1/)
- [GCF_016598775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016598775.1/)
- [GCF_013177295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013177295.1/)
- [GCF_900323545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900323545.1/)
- [GCF_900637975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637975.1/)
- [GCF_900637295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637295.1/)
- [GCF_900637165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_900637165.1/)

### D5. Xanthomonas Tn-seq libraries

Public transposon insertion libraries of three *Xanthomonas hortorum* strains and one *X. citri* strain

### D6. tRNA sequencing

Public tRNA sequencing of seawater and human tongue samples

- [PRJNA1201851](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1201851)
- [GSE304916](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE304916)

## References

1. Taniguchi et al. 2013, Nucleic Acids Research. “Decoding system for the AUA codon by tRNAIle with the UAU anticodon in *Mycoplasma mobile*.” In *tilS*-lacking *Mycoplasma mobile*, an unmodified UAU-anticodon tRNA-Ile2 was charged by a specialized IleRS and read AUA but not AUG on native ribosomes. [Link](https://doi.org/10.1093/nar/gks1344)
2. Hamashima et al. 2015, PLoS ONE. “Analysis of Genetic Code Ambiguity Arising from Nematode-Specific Misacylated tRNAs.” Leucine-charged, V-arm-containing nematode tRNAs matured and were exported in *C. elegans*, yet proteomics detected no leucine misincorporation at their GGG codons. [Link](https://doi.org/10.1371/journal.pone.0116981)
3. Tomikawa et al. 2018, The Journal of Biochemistry. “Characterization of redundant tRNAIles with CAU and UAU anticodons in *Lactobacillus plantarum*.” In *tilS*-bearing *Lactobacillus plantarum*, a stable, unmodified-anticodon tRNA-Ile(UAU) with a long variable loop, encoded in prophages, was not charged with isoleucine by a cell extract. [Link](https://doi.org/10.1093/jb/mvx075)
4. Mukai et al. 2016, Nucleic Acids Research. “Transfer RNAs with novel cloverleaf structures.” Genome and metagenome searches uncovered tRNAs with 8/4 or 9/3 acceptor/T-stem structures in bacteria and phages; in *Escherichia coli* these inserted serine, alanine, and cysteine at stop and sense codons. [Link](https://doi.org/10.1093/nar/gkw898)
5. Krahn et al. 2020, Frontiers in Microbiology. “Naturally Occurring tRNAs With Non-canonical Structures.” Reviewed natural tRNAs with noncanonical structures, including allo-tRNAs whose incorporated amino acid in *E. coli* depended on identity elements rather than the anticodon. [Link](https://doi.org/10.3389/fmicb.2020.596914)
6. Schuntermann et al. 2023, Journal of Biological Chemistry. “Mistranslation of the genetic code by a new family of bacterial transfer RNAs.” Natural proline-type tRNAs of *Streptomyces* and *Kitasatospora* with asparagine or threonine anticodons inserted proline at those codons in *E. coli*. [Link](https://doi.org/10.1016/j.jbc.2023.104852)
7. Mukai 2020, International Journal of Molecular Sciences. “Rational Design of Aptamer-Tagged tRNAs.” Engineered allo-tRNAs whose variable arm mimicked an α-proteobacterial tRNA^His anticodon arm were charged in *Escherichia coli* by HisRS fused with a heterologous anticodon-binding domain, modestly enhancing aminoacylation. [Link](https://doi.org/10.3390/ijms21207793)
8. Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a public database of over 15 million uncultivated virus genomes and fragments from (meta)genomes, clustered into 8.7 million vOTUs with downloadable data. [Link](https://doi.org/10.1093/nar/gkac1037)
9. Tucker et al. 2025, Scientific Data. “A high-resolution diel survey of surface ocean metagenomes, metatranscriptomes, and transfer RNA transcripts.” Presented metagenomes, metatranscriptomes and tRNA sequencing of surface seawater sampled every 1.5 hours for 48 hours at two stations off Oʻahu, Hawaiʻi, deposited under PRJNA1201851. [Link](https://doi.org/10.1038/s41597-025-06166-3)
10. Fabret et al. 2011, Molecular Microbiology. “Life without the essential bacterial tRNAIle2–lysidine synthetase TilS: a case of tRNA gene recruitment in *Bacillus subtilis*.” Showed that *Bacillus subtilis* survives loss of *tilS* when a tRNA-Ile1 gene mutates to a UAU anticodon, which then reads AUA as isoleucine with some misreading as methionine, and noted bacteria that naturally lack *tilS* but carry such a gene. [Link](https://doi.org/10.1111/j.1365-2958.2011.07630.x)
11. Katanski et al. 2026, PNAS Nexus. “A transfer RNA inosine modification drives genome-wide synonymous recoding across human commensal bacterial families.” Linked an inosine modification of tRNA-Leu to genome-wide synonymous recoding of leucine codons in commensal bacterial families, with tRNA sequencing of human tongue scrapings deposited under GSE304916. [Link](https://doi.org/10.1093/pnasnexus/pgag187)
12. Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveyed gut-microbiome phages and found stop codon recoding, with suppressor tRNAs detected in 35–40% of recoded genomes, in diverse lineages predicted to infect standard-code hosts, with recoded stops enriched in lysis genes. [Link](https://doi.org/10.1101/2021.08.26.457843)
13. Seki et al. 2026, ACS Synthetic Biology. “Engineered Orthogonal Translation Systems from Metagenomic Libraries Expand the Genetic Code.” Metagenomic screening profiled over 200 tRNAs and 1,250 synthetase:tRNA pairs, identifying an orthogonal tryptophan pair decoding UGA, later engineered for 5-hydroxytryptophan incorporation. [Link](https://doi.org/10.1021/acssynbio.6c00373)
14. Bonilla et al. 2021, Science. “A viral RNA hijacks host machinery using dynamic conformational changes of a tRNA-like structure.” The tRNA-like structure of brome mosaic virus underwent large conformational rearrangements to bind tyrosyl-tRNA synthetase, in a form that differed substantially from tRNA. [Link](https://doi.org/10.1126/science.abe8526)
15. Ishitani et al. 2003, Cell. “Alternative Tertiary Structure of tRNA for Recognition by a Posttranscriptional Modification Enzyme.” In a crystal structure, tRNA bound to the modifying enzyme archaeosine tRNA-guanine transglycosylase adopted an alternative conformation drastically different from the usual L form. [Link](https://doi.org/10.1016/s0092-8674%2803%2900280-0)
16. Burman et al. 2024, Nature. “A virally encoded tRNA neutralizes the PARIS antiviral defence system.” The nuclease of the antiphage system PARIS blocked infection by cleaving host lysine tRNA, and phage T5 restored infection by expressing a variant that was not cleaved. [Link](https://doi.org/10.1038/s41586-024-07874-3)
17. Berg et al. 2023, eLife. “Phage tRNAs evade tRNA-targeting host defenses through anticodon loop mutations.” Anticodon-loop mutations were predicted to make phage tRNAs insensitive to host nucleases, and phages typically avoided encoding tRNAs that are targeted in the anticodon itself. [Link](https://doi.org/10.7554/elife.85183)

## Related conjectures

- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)
- [132. Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine](../../01-genetic-codes/132-an-isoleucine-codon-at-leucine-sites/conjecture.md)
- [63. Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases](../../01-genetic-codes/063-giant-bacterial-trnas/conjecture.md)
- [72. A natural tRNA encoded by soil viruses may decode five bases as one amino acid](../../01-genetic-codes/072-five-bases-for-one-amino-acid/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some viral tRNAs may conserve a second isoleucine anticodon sequence on an extra hairpin (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/200

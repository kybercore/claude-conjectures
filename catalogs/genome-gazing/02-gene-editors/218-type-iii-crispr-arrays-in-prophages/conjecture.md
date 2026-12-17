---
id: 218
title: "Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Phages", "RNA-guided systems", "Immunity and defense", "CRISPR", "Phages and archaeal viruses", "Antiviral defense", "Guide RNAs", "Phage biology", "CRISPR immunity", "prophage", "type III CRISPR", "self-targeting spacers", "Lambda-type prophages of commensal Bacillota, including Pilibacter", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Protein databases"]
related: [98, 108, 272, 238]
version: 3
released_at: "2026-12-17T16:21:06Z"
source: "https://conjectures.claude.com/genome-gazing/218"
---

# 218. Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages

## Teaser

The prophages encode CRISPR arrays without *cas* genes, and some spacers that match related phages also match the prophage that carries them.

## Significance if true

Type III CRISPR complexes defend bacteria by using guide RNAs to recognize phage transcripts. If the conjecture is correct, some prophages would borrow this defense by supplying their hosts with guides against the transcripts that related phages make during lytic growth. Because relatives share sequence, these guides would sometimes match the prophage itself as well. Self-matching guides are usually regarded as harmful mistakes of CRISPR immunity. Some of these apparent mistakes could instead be by-products of competition between related viruses.

## Summary

RNA-targeting CRISPR systems supplied with spacers against a prophage’s lytic transcripts largely tolerate the silent prophage but restrict its induction [1][2][3]. Viruses themselves can carry mini-arrays, some with type III repeats, whose spacers typically match related viruses rather than the carrier [4][5][6]; Cas-less arrays of *Clostridioides difficile* prophages likewise carry spacers matching other phages [7]. A survey of lambda-type Bacillota prophage genomes has now found 215 type III arrays just downstream of the regulatory gene *cro*, all oriented opposite to the lytic operon. The arrays lack *cas* genes but sometimes share a genome with a candidate host type III-A system (Fig. 1a). Some of their spacers are complementary to lytic transcripts of both the prophage itself and related phages. However, a wider survey shows that, at nucleotides where the two differ, spacers match the related phage at least as often as the prophage (280 versus 199 positions; Fig. 1c). The arrays may thus supply host type III complexes with guides against lytic transcripts of related phages (Fig. 1a).

![A host type III CRISPR complex uses a host guide against a phage transcript, and the same complex, dashed, uses a guide from a Bacillota prophage's array against a related phage's lytic transcript, above bar charts showing that prophage spacers, like host spacers, match the lytic strand and that related phages match the spacers at least as well as the prophage itself does.](figures/figure.svg)

**Fig. 1.** Some *Bacillota* prophages may direct host type III CRISPR complexes against related phages. (a) Host complexes use guide RNAs to recognize phage transcripts. Prophage arrays of repeats (diamonds) and guide-encoding spacers lack *cas* genes, are oriented opposite to the lytic operon, and may supply borrowed host complexes with guides. Solid lines mark observed features, dashed lines mark proposed ones, and blunt ends indicate inhibition. (b) Prophage spacers would pair with lytic transcripts (lytic strand) at all 1,726 sites scored in related phages. For reference, 330 of 347 host type III spacers with sites beyond the array in phages of a wider survey would also pair with lytic transcripts (364 of 395 counting both sides of the array). (c) Some spacers also match their own prophage. Bars count nucleotides matched by 120 groups of similar spacers from the wider survey, at 479 positions where the prophage and a related phage differ. Spacers match the related phage at 280 positions and their own prophage at 199, but the counts are nearly equal for the subset on deeply sequenced contigs (128 versus 127).

## Outcome

_None._

## Evidence

### E1. Genome sequences show that some lambda-type Bacillota prophages carry type III CRISPR arrays without *cas* genes, oriented opposite to the lytic operon.

A search of prophage sequences identified 215 arrays with type III repeats (2–13 per array) just downstream of *cro*, which together with *cI* forms the switch between lysogeny and lytic growth. Pfam searches of 193 regions around these arrays found neither *cas* genes nor anti-CRISPR domains. All 215 arrays were oriented opposite to the lytic operon, as were the 25 new arrays in a validation set, including those from three new prophage lineages. Across a larger set of genomes, this orientation occurred in 8 of 9 lineages with type III arrays, but in only 10 of 30 lineages with DNA-targeting arrays at the same position (Fisher’s exact test, *P* = 0.006; Fig. 2). RNA from the type III arrays was also detected in stranded metatranscriptomes, and most of it (100 of 124 molecules covering spacers) came from the strand that would yield guide RNAs. The opposite strand encodes the lytic operon, and a scan of this strand from *cro* through the array did not find any terminator or promoter motifs. When the prophage is induced, transcription from its lytic promoter, pR, is therefore predicted to continue across the array and copy it into antisense RNA.

![A prophage gene map shows a type III CRISPR array without cas genes pointing opposite to the lytic operon, and bars show this orientation in 8 of 9 type III lineages against 10 of 30 DNA-targeting control lineages, while a separate comparison of 7 of 7 type III clusters with 5 of 7 type I lineages shows no significant difference.](figures/ev-direction-chart.svg)

**Fig. 2.** Type III CRISPR arrays in lambda-type Bacillota prophages usually run opposite to the lytic operon. The map shows an array (diamonds mark repeats) downstream of the *cI*–*cro* lysis–lysogeny switch, without nearby *cas* genes. Thick bars show this orientation in 8 of 9 type III lineages versus 10 of 30 control lineages with DNA-targeting arrays at the same position (Fisher’s exact test). Thin bars show a separate control, suggesting the orientation might not be type III-specific, as 7 of 7 type III clusters (groups of closely related prophages) and 5 of 7 type I lineages share this orientation.

**Limitations.** The array RNA could instead act as an anti-CRISPR by competing for Cas proteins. The opposite orientation might not be specific to type III arrays, because 5 of 7 type I lineages shared it.

- **Data:** Bacillota prophage genomes (D1); Protein domain database
- **Inputs:** The 215 arrays came from seven clusters of lambda-type Bacillota prophages, which merge into four lineages under stricter grouping. Additional genome sets included a validation set with 25 new arrays and three new lineages. The controls were 30 lineages with DNA-targeting arrays downstream of *cro*, and the RNA molecules came from 40 stranded metatranscriptome runs of 11 studies.
- **Method:** A custom program detected the arrays, which were classified by their similarity to type III repeats. Arrays were counted as lacking *cas* genes if none of 95 core Cas Pfam families, which excluded Csm6, Cas4, and CARF, matched within 6 kb. The lytic strand was scanned for terminator and promoter motifs (815 kb in total). Type III and control lineages were compared by Fisher’s exact test, and the test in the validation set was specified in advance.
- **Outputs:** Each array and lineage was scored for orientation relative to the lytic operon, and each surrounding region was scored for Pfam matches.

### E2. Genome assemblies that contain the arrays sometimes encode a candidate host type III-A system, which could supply the missing Cas proteins.

Seven assemblies with a prophage array were searched for host type III-A loci, because other prophage arrays [7][8] and viral mini-arrays [4] are thought to rely on host Cas proteins. Three of the assemblies had a locus whose repeat was identical or similar to that of the array, and each of these loci encodes a Cas10 subunit with both of its catalytic motifs (HD nuclease and GGDD cyclase). One of these loci is in a *Pilibacter* isolate, where 11 of the 12 spacers in the prophage array match the prophage itself, within the operon that extends from the large terminase gene to the tail genes. This single genome thus brings together an array, the lytic genes that it matches, and a host system that could load the guide RNAs.

**Limitations.** Co-occurrence does not show that host complexes load the guide RNAs. Type III loci with similar repeats occurred in only 13% of array-containing samples (at least 20% expected), versus 8% of samples with related array-free phages.

- **Data:** Bacterial genome assemblies; Pilibacter isolate genome (D2)
- **Inputs:** The search used seven named assemblies with a prophage array, including one from a *Pilibacter* isolate and one from a human gut metagenome.
- **Method:** Type III-A loci were identified with Pfam domains and a custom program, and their Cas10 sequences were checked for the HD and GGDD motifs. Each host repeat was compared with the prophage repeat from the same assembly.
- **Outputs:** Each assembly was scored for a candidate type III-A locus, its Cas10 motifs, and the similarity between host and prophage repeats.

### E3. Spacer sequences from some arrays match their own prophage, overwhelmingly on the strand that would pair with lytic transcripts.

The spacers of the 215 arrays formed 48 groups of similar sequences, and 20 of these groups matched the prophage that carries them (Fig. 3a). Such self-matches were not found in any of 30 control groups from arrays elsewhere in phage genomes. They were also rare for DNA-targeting arrays downstream of *cro*, where only 2 of 161 groups matched within about 10 kb of the array. Because type III complexes recognize RNA, the strand of a match determines whether the guide RNA could pair with a prophage transcript. None of the 20 self-matching type III groups was predicted to pair with RNA expressed during lysogeny (Fig. 3b). Instead, all 20 would pair with lytic transcripts, as would most host type III spacers that match the lytic operon beyond the array in such prophages from a wider survey (330 of 347 spacers; Fig. 1b). In 17 of the 20 groups, the matched sites also lacked an anti-tag, the flanking sequence that protects a target by keeping the bound complex inactive. By contrast, an antisense transcript of the array, predicted to be made when the prophage is induced, would carry an anti-tag beside the complement of every spacer. This RNA is therefore hypothesized to serve as a decoy that occupies host complexes without activating them, thereby shielding the lytic transcripts.

![Two bar charts under small drawings of a prophage and its RNAs show that 20 of 48 type III spacer groups match their own prophage, against 2 of 161 and 0 of 30 control groups, and that all 20, half of them from one prophage, would pair with lytic transcripts and none with RNA expressed during lysogeny.](figures/ev-selfmatch-chart.svg)

**Fig. 3.** Some prophage type III CRISPR spacers self-match, sharing at least 80% identity with their own prophage. (a) Of 48 groups of similar spacers, 20 self-match, half from one *Pilibacter* prophage. Among controls, self-matches occur in 2 of 161 groups from DNA-targeting arrays downstream of *cro* and 0 of 30 from arrays elsewhere in phage genomes. In a validation set (not plotted), 3 of 15 groups self-match, none from new lineages. Diamonds mark repeats. (b) Guide RNAs from all 20 self-matching groups are predicted to pair with lytic transcripts, and none are predicted to pair with RNA expressed during lysogeny.

**Limitations.** The decoy hypothesis remains untested, and the antisense RNA might instead be cleaved like any target. Self-matches were rarer and not significantly above control levels when validation-set spacers were regrouped or a further set was tested.

- **Data:** Bacillota prophage genomes (D1); CRISPR spacer sequences
- **Inputs:** The 215 arrays provided 48 spacer groups, and the validation set provided 15, seven of them from three new lineages. The controls were 30 groups from arrays elsewhere in phage genomes (with 2 kb of phage genes) and 161 groups from DNA-targeting arrays downstream of *cro*.
- **Method:** Spacers were grouped if they shared a 12-nucleotide sequence, and a group was counted as self-matching if it had at least 80% identity (separately, 90%) to its own prophage. A matched site was counted as lacking an anti-tag if its flank paired with at most three nucleotides of the guide RNA’s eight-nucleotide tag. The test in the validation set, with its 15 spacer groups and its minimum of three, was specified in advance; a first run, which pooled spacers across genome sets, gave self-matches in 2 of 12 groups and was corrected to those 15 groups.
- **Outputs:** The analysis gave identity, strand and tag complementarity for each self-matching group, and the fraction of such groups in each class of array and in the validation set.

### E4. Sequence comparisons indicate that the prophages retain the matched sites, but the spacers examined match related phages at least as closely.

Some groups of similar spacers match their own prophage, and prophages that carry a spacer from these groups had rarely lost the matched site (1 of 140 assessable cases). For every spacer group with a match outside its own prophage, the corresponding site was also sought in the prophage itself. This site was retained for all 21 groups that could be assessed, compared with just 10 of 60 groups from type I phage arrays (Fig. 4a). The prophages thus do not appear to escape their spacers by losing these sites. However, the spacers also match related phages that do not carry them, and would pair with lytic transcripts at each of the 1,726 sites scored in these relatives (Fig. 1b). To determine whether the prophage or a relative is the better match, their sites were compared for 120 spacer groups from a larger set of arrays in public metagenomes and metatranscriptomes. Where the two sites differed, the spacers matched the relative at 280 nucleotide positions and their own prophage at 199. This difference arose at sites within 3.5 kb of the array (192 compared with 115) and was absent at more distant sites (88 compared with 84) and on deeply sequenced contigs (128 compared with 127; Fig. 4b). In a separate comparison that excluded *Pilibacter*, at least one relative (of 3–56 searched per spacer) was again the better match for 15 of 22 spacers, although the prophage matched better than the median relative for 21 spacers. In another count, the prophage matched better than its nearest relative for 12 groups and worse for 9, and the fit to single close relatives was that expected of spacers taken from a relative, not from the prophage (*P* = 0.03, six families). Together, these comparisons favor the view that the spacers target related phages and that self-matches arise because relatives share sequence.

![Two bar charts under small drawings show that the matched site is retained for 21 of 21 type III spacer groups against 10 of 60 type I control groups, and that, where the two sites differ, spacers match the related phage more often than their own prophage for spacer groups whose median site lies within 3.5 kb of the array (192 against 115 nucleotides) and about equally for more distant groups (88 against 84) and with relatives re-picked among deeply sequenced contigs (128 against 127).](figures/ev-retention-chart.svg)

**Fig. 4.** Prophages appear to retain sites matching their CRISPR spacers, but the spacers examined match related phages at least as closely. (a) Sites were retained for all 21 assessable groups of similar spacers from type III prophage arrays, versus 10 of 60 from control type I phage arrays. Diamonds mark repeats. (b) Where a prophage and a relative lacking the spacer differ, spacers matched the relative versus the prophage at 192 versus 115 nucleotides for groups whose median site lies near the array, 88 versus 84 for distant groups, and 128 versus 127 with relatives repicked among deeply sequenced contigs. Crosses mark example mismatches.

**Limitations.** The spacers might instead target their own prophage, as proposed for some host spacers [9][10]. Spacers outside *Pilibacter* matched their own prophage more often (18 of 22) than expected if aimed at random relatives (9.3).

- **Data:** Bacillota prophage genomes (D1); Phage genome contigs
- **Inputs:** Retention was examined in 142 cases of a prophage with a spacer from a self-matching group, and type I phage arrays provided 60 control groups. Contigs of related phages that lack the spacer provided 1,931 matched sites, of which 1,726 were scored. The comparisons with relatives used 120 informative groups from 3,247 arrays (2,910 sequencing runs of 687 studies) and, separately, 22 informative spacers from outside *Pilibacter*.
- **Method:** Sites in the prophages were located by their flanking sequence, and sites in related phages were classified by strand. Prophage sites were also paired by their flanks with sites in relatives that came from other studies and lacked the spacer (558 pairs), and spacers were scored where the two differed.
- **Outputs:** The analysis gave a retention rate for each type of array and the number of positions at which each spacer group matched its own prophage or the relative.

## Validation

_None._

## Follow-ups

*If some prophages direct host type III CRISPR complexes against related phages…*

### Q1. Does a prophage gain new spacers from the related phages that its repressor silences?

A virus may have its own innate and adaptive immunity, with the former training the latter. The repressor that keeps a prophage dormant should also silence some invading relatives, leaving DNA that host enzymes might add to the prophage’s array. In staphylococci, host arrays can similarly gain spacers when restriction enzymes cut phage DNA [11] or when incomplete phage genomes enter cells [12]. Spacers from silenced relatives could show that failed invasions arm a prophage against variants that escape its repressor.

### Q2. Do self-matching guides catch rival phages that would otherwise escape by copying the prophage’s genes?

Self-targeting is usually a flaw in immunity but may be useful when attackers can borrow the defender’s genes. *Streptococcus thermophilus* phages replaced CRISPR-targeted sequences through recombination [13], and a mycobacterial phage overcame a prophage’s defense by recombining with the prophage itself [14]. If a guide also matches the prophage’s own version of a gene, a rival that copies this version remains a target. Denying rivals this escape could help explain why the array-carrying prophages rarely lose the matched sites.

## Data sources

### D1. Bacillota prophage genomes

Bacillota genomes and metagenome contigs carrying lambda-type prophages with arrays downstream of *cro*

### D2. Pilibacter isolate genome

Isolate genome of *Pilibacter termitis* with prophage array and host type III-A locus

- [GCA_900167335](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900167335/)

### D3. Pfam database

Protein family models used to call *cas* genes and anti-CRISPR, CARF, and ring-nuclease domains

## References

1. Goldberg et al. 2018, Nature Communications. “Incomplete prophage tolerance by type III-A CRISPR-Cas systems reduces the fitness of lysogenic hosts.” Engineered type III-A spacers let *Staphylococcus aureus* lysogens keep targeted prophages but blocked induced lytic propagation, while leaky prophage transcription imposed fitness costs that spacer mismatches relieved. [Link](https://doi.org/10.1038/s41467-017-02557-2)
2. Godsil et al. 2026, Nature Microbiology. “Conditional activation of Cas13 enforces lysogeny in a native type VI-A CRISPR host.” In *Listeria seeligeri*, introduced type VI-A spacers against a prophage’s lytic transcripts caused no detectable growth defect, but Cas13 activation during induction forced prophage reintegration. [Link](https://doi.org/10.1038/s41564-026-02288-5)
3. Goldberg et al. 2014, Nature. “Conditional tolerance of temperate phages via transcription-dependent CRISPR-Cas targeting.” A *Staphylococcus epidermidis* type III-A system with spacers against temperate phages tolerated prophages whose targets were not transcribed but blocked lytic infection, because targeting required transcription across the target, and it resumed on prophage induction. [Link](https://doi.org/10.1038/nature13637)
4. Koonin and Makarova 2024, BMC Biology. “CRISPR in mobile genetic elements: counter-defense, inter-element competition and RNA-guided transposition.” Reviewed CRISPR recruitment by mobile elements, reporting that most spacers in phage and archaeal virus mini-arrays targeted related viruses, contributing to inter-virus competition. [Link](https://doi.org/10.1186/s12915-024-02090-x)
5. Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” CRISPRome sequencing showed archaeal portogloboviruses SPV1 and SPV2 carry leader-preceded, cas-less mini-CRISPR arrays whose spacers target closely related viruses, suggesting CRISPR-mediated superinfection exclusion. [Link](https://doi.org/10.1038/s41467-019-13205-2)
6. Faure et al. 2019, Nature Reviews Microbiology. “CRISPR–Cas in mobile genetic elements: counter-defence and beyond.” Viruses and proviruses carry mini-arrays without *cas* genes, some with type III repeats; spacers of viral mini-arrays matched related viruses but not their own genome. [Link](https://doi.org/10.1038/s41579-019-0204-7)
7. Hargreaves et al. 2014, mBio. “Abundant and Diverse Clustered Regularly Interspaced Short Palindromic Repeat Spacers in *Clostridium difficile* Strains and Prophages Target Multiple Phage Types within This Pathogen.” *Clostridioides difficile* prophages carry CRISPR arrays without *cas* genes in their structural region, likely processed by bacterial Cas proteins, with spacers matching other phages. [Link](https://doi.org/10.1128/mBio.01045-13)
8. Liu et al. 2024, bioRxiv. “Phage CRISPR-like regulatory RNAs silence multilayered bacterial immune systems.” In *Escherichia coli*, a two-spacer array from a *Salmonella enterica* prophage was processed by *Salmonella* type I-E Cas proteins, lowered *casA* transcription and blocked type I-E immunity to phage T7, and a single phage guide-like RNA reduced the immune guide RNAs bound to Cas12a. [Link](https://doi.org/10.1101/2024.10.29.618823)
9. Song et al. 2022, International Journal of Molecular Sciences. “CRISPR-Cas Controls Cryptic Prophages.” In *Escherichia coli* K-12, removing crRNAs or the spacer array derepressed cryptic prophage lysis genes *ydfD* and *rzoD*, causing lysis, likely via crRNA–mRNA binding. [Link](https://doi.org/10.3390/ijms232416195)
10. Margolis and Meeske 2025, Cell Host & Microbe. “Crosstalk between three CRISPR-Cas types enables primed type VI-A adaptation in *Listeria seeligeri*.” *Listeria seeligeri* overexpressing type II-C Cas1–Cas2 acquired type VI-A spacers from a resident prophage, and spacers against its lytic mRNA were proposed to act only on reactivation. [Link](https://doi.org/10.1016/j.chom.2025.05.020)
11. Maguin et al. 2022, Molecular Cell. “Cleavage of viral DNA by restriction endonucleases stimulates the type II CRISPR-Cas immune response.” In staphylococci, methylated phage soon overcame restriction, but a small fraction of cells acquired spacers from the cleavage site and gained type II-A CRISPR immunity against that phage. [Link](https://doi.org/10.1016/j.molcel.2022.01.012)
12. Banh et al. 2025, Cell Reports. “Phage induction of Staphylococcus aureus pathogenicity islands promotes the CRISPR-Cas adaptive immune response.” In staphylococci, incomplete phage genomes delivered in the particles of a mobile genetic element stimulated spacer acquisition by both type II and type III CRISPR systems. [Link](https://doi.org/10.1016/j.celrep.2025.116776)
13. Paez-Espino et al. 2015, mBio. “CRISPR Immunity Drives Rapid Phage Genome Evolution in Streptococcus thermophilus.” During long-term coevolution with *Streptococcus thermophilus*, coexisting phages recombined into chimeric genomes in which sequences heavily targeted by CRISPR were replaced. [Link](https://doi.org/10.1128/mbio.00262-15)
14. Mohammed et al. 2023, G3: Genes, Genomes, Genetics. “Characterization of novel recombinant mycobacteriophages derived from homologous recombination between two temperate phages.” Attempts to isolate mycobacteriophage Island3 mutants that escaped defense by the Butters prophage yielded only hybrids, which carried the structural genes of Butters. [Link](https://doi.org/10.1093/g3journal/jkad210)

## Related conjectures

- [98. Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA](../../02-gene-editors/098-possible-crispr-guided-dna-marks/conjecture.md)
- [108. Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes](../../02-gene-editors/108-crispr-like-arrays-in-phage-genes/conjecture.md)
- [272. Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids](../../02-gene-editors/272-a-candidate-crispr-guide/conjecture.md)
- [238. Some CRISPR-Cas13a systems may use an inherited guide to detect Phycocordibacterales bacteria by their ribosomal RNA](../../02-gene-editors/238-cas13a-spacers-that-match-rrna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/218

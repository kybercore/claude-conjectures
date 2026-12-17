---
id: 303
title: "Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Mobile elements", "RNA-guided systems", "Soil", "CRISPR", "Mobile genetic elements", "Guide RNAs", "Transposons", "Recombination", "Microbial genomics", "IS110 elements", "target-binding loop", "insertion site selection", "Streptomyces coelicolor and other Actinomycetes", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [201, 230, 183, 31]
version: 1
released_at: "2026-12-17T16:22:03Z"
source: "https://conjectures.claude.com/genome-gazing/303"
---

# 303. Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site

## Teaser

Within a single genome, identical copies of an IS117 relative sometimes occupy dissimilar sites, each matching a different predicted loop.

## Significance if true

IS110 elements are bacterial mobile DNAs that use a bridge RNA to select where they insert. Typically, a single loop of this RNA base-pairs with host DNA, giving the element one target sequence. If the conjecture is correct, members of one IS110 family, including IS117 from *Streptomyces*, would instead use multiple loops, each recognizing a different sequence. Insertion would thus remain specific without being confined to one target. This flexibility could let a mobile element insert when its preferred site is missing.

## Summary

A typical IS110 insertion sequence [1] expresses the bridge RNA from its noncoding left end [2][3]. Two guide sequences in the target-binding loop pair with the DNA flanking the insertion point [4], so the loop that selected a site should match both flanks. Genome records now show that many left ends in the IS117 family encode extra predicted loops upstream of the usual one (Fig. 1a). Insertion sites in this family often matched an upstream loop on both flanks (286 of 496), whereas control sites from other IS110 families almost never did (1 of 4,960 trials; Fig. 1b). Moreover, elements with identical left ends sometimes occupied sites that matched different loops. For IS117 itself, four of seven published laboratory insertion sites [5][6] partially matched one upstream loop, and the other three partially matched another. Thus, in IS117 and its relatives, two or more upstream loops of one left end may each select a different insertion site.

![A typical IS110 bridge RNA selects one target with one loop, whereas IS117 has three extra predicted loops, two of which may select different insertion sites, and bars show that 286 of 496 family sites but only 1 of 4,960 control trials match an upstream loop and that three published IS117 sites partially match loop 2 and four loop 3, against 0.15% of possible sites in control DNA.](figures/figure.svg)

**Fig. 1.** IS117 and related IS110 mobile elements may use multiple RNA loops to select different insertion sites. (a) A typical IS110 left end (top) expresses a bridge RNA whose target-binding (usual) loop carries two guides, sequences that pair with one target sequence in host DNA flanking the insertion point. The *Streptomyces* IS117 left end encodes a predicted RNA with three extra loops upstream. Dashed lines mark proposed features. (b) An upstream loop matches both flanks at 286 of 496 IS117-family insertion sites, compared with 1 of 4,960 control trials with sites drawn from other IS110 families. (c) Of seven published laboratory insertion sites of IS117, three partially match loop 2 and four partially match loop 3 (10–12 of 13 guide positions in the best alignment), whereas none matches loop 1 or the usual loop. By chance, 0.15% of possible insertion points (CT dinucleotides) in control DNA match as closely. The seven sites form two sequence classes and therefore represent just two independent matches.

## Outcome

_None._

## Evidence

### E1. Genome records show that IS117-family insertion sites often match a predicted upstream loop rather than the loop in the usual position.

Most long left ends in the IS117 family (303 of 327) encoded one to three predicted loops upstream of the usual target-binding position (Fig. 2a). Any loop that directed an insertion should match the DNA on both sides of the element. Indeed, both flanks matched the same upstream loop at 286 of 496 insertion sites, but in only 1 of 4,960 trials with sites drawn from other IS110 families (Fig. 2a). Such matches recurred in a multi-loop lineage that had been held out from the main analysis. By contrast, in a separate genome search, the loop in the usual position (the donor-adjacent loop) gave the best match only in short left ends that lacked an upstream loop (6 of 10 such left ends, compared with 0 of 334 insertions with longer left ends; Fig. 2b). Upstream loops may thus select many of the insertion sites in this family.

![Under drawings of a long left end with two predicted RNA loops and a short left end with only the usual loop, bars show that an upstream loop matches both flanks at 286 of 496 IS117-family sites but 1 of 4,960 control trials, whereas the usual loop matches best in 0 of 287 insertions with long left ends and 6 of 10 short left ends.](figures/ev-sites-chart.svg)

**Fig. 2.** IS117-family insertion sites often match a predicted RNA loop upstream of the usual target-binding loop. (a) Most long left ends (noncoding regions with at least 250 nucleotides before the donor-binding loop) encode one to three upstream loops. Both DNA flanks matched one upstream loop’s guide sequences (arcs) at 286 of 496 IS117-family sites (58%), compared with 1 of 4,960 control trials with sites drawn from other IS110 families. (b) In a separate genome search, the usual loop matched best in 6 of 10 short left ends lacking upstream loops (60%), but in none of 287 insertions with long left ends.

**Limitations.** Shared descent may inflate the match rate, because the comparison between families ignores phylogeny. The pattern was weaker in other multi-loop families and one held-out lineage, where only 14 of 62 insertion sites matched a loop.

- **Data:** NCBI; ENA; JGI
- **Inputs:** Public NCBI, ENA, and JGI records, limited to two loci per recombinase protein, supplied 496 IS117-family sites, 285 insertions with confirmed ends, and 375 sites of other IS110 families. A quarter of the family was held out (470 records, 150 complete copies). The separate search used 7,595 Actinomycetes genomes.
- **Method:** Custom programs detected loops with a sequence profile (recall about 63%) and located element ends from the donor-binding loop and the CT core, the dinucleotide at the insertion point. A left end was counted as long if at least 250 nucleotides preceded the donor-binding loop. Insertions with confirmed ends were scored over 15 nucleotides (8 of the left flank, the core, and 5 of the right flank), whereas the 496 sites were scored under a different, stricter rule. The separate genome search used another profile, and the held-out records were analyzed blind and then rescored unblinded to count matches.
- **Outputs:** Number of upstream loops per left end, rate at which each loop position matches both flanks, share of sites that no single loop matches, and extent of the matched sequence.

### E2. Genome assemblies show that even elements with identical left ends sometimes occupy sites that match different upstream loops.

If a left end had only one active loop, the insertion sites of its identical copies would be expected to match that loop alone. This expectation was tested in 12,455 Streptomycetaceae assemblies, where 23 left ends had identical copies at dissimilar sites within the same genome. For 13 of these left ends, the sites instead matched two different upstream loops. In nine of these cases, the entire elements were identical and lay on a single contig longer than 5 Mb. Likewise, in six of seven separately selected pairs of copies with identical left ends, the two copies lay at sites that matched different loops (chance match rate, 1.5–4.5% per site; Fig. 3). An IS117 relative in a draft genome of *Streptomyces acidiscabies*, and another element in a complete *Streptomyces* chromosome, even had copies at sites matching three different loops. A single left end may therefore have more than one target.

![Two copies of an element encode the same loops A and B, yet the flanks of one match A and those of the other match B, a pattern found for 13 of 23 Streptomycetaceae left ends (none expected with one active loop) and 6 of 7 selected pairs (chance match rate, 1.5–4.5% per site).](figures/ev-copies-chart.svg)

**Fig. 3.** IS117 relatives with identical left ends (noncoding regions encoding bridge RNA) sometimes occupy sites matching different upstream loops. Above, host DNA flanking each copy matches a different predicted loop. Below, sites match two loops for 57% of Streptomycetaceae left ends with copies at dissimilar sites and 86% of nonrandomly selected pairs of copies. The chance control shows the highest rate (4.5%) at which these pairs’ loops match other elements’ sites. In a wider count of 53 left ends (not plotted), fewer had sites matching two loops (14) than one loop (21), and 18 were unclear.

**Limitations.** Elements using one loop could appear to use two if gene conversion made left ends identical after insertion. Only 157 of 6,525 assemblies containing a known multi-loop element had insertions matching two or more loops.

- **Data:** Actinomycete host assemblies (D1); NCBI, ENA, JGI contigs; *S. acidiscabies* draft genome (D3)
- **Inputs:** The two counts used 12,455 Streptomycetaceae assemblies and a wider set of 22,965 genomes. Public NCBI, ENA, and JGI contigs supplied eight pairs of copies, each pair encoding the same recombinase, and seven of these pairs had identical left ends. The draft genome was that of *S. acidiscabies* 84-104.
- **Method:** Copies were grouped by identical left end, and the site of each copy was scored against each loop. In the exploratory analysis of selected pairs, element ends were set where the two copies diverged, and each site had to match a loop at 13 or more of 15 nucleotides. The chance match rate for each left end came from 174–233 distinct sites of other recombinase clusters.
- **Outputs:** For each genome set, the number of identical left ends classed as using two loops, using one loop, or unclear. For the selected pairs, the matching loop and score of each copy.

### E3. Published laboratory insertion sites of IS117 itself each partially match one of two upstream loops.

IS117 encodes three predicted upstream loops, numbered 1 to 3 from the outermost. Their guides were compared with seven published sites at which IS117 vectors had inserted in two foreign hosts, *Actinosynnema pretiosum* (with an end-modified element) [5] and *Mycobacterium smegmatis* [6]. In its best alignment, each site matched a loop at 10–12 of the 13 guide positions, whereas only 0.15% of possible insertion points (CT dinucleotides) in control DNA did so (Fig. 4). None of the seven sites matched loop 1 or the donor-adjacent loop, which occupies the usual target-binding position. Instead, four sites matched loop 3 and three matched loop 2 (Figs. 1c, 4), and each host yielded sites of both kinds. The original studies had likewise divided the sites into two sequence classes [5][6], so the seven sites count as just two independent matches. Chance nevertheless remains an unlikely explanation, because each class included a site that matched at 11 or more positions, a level reached by 0.02% of possible insertion points in control DNA (*P* < 10⁻⁶). The two published classes may therefore reflect recognition by two different loops.

![Four predicted IS117 RNA loops above two bars show that three of seven laboratory insertion sites partially match loop 2, four match loop 3 and none match loop 1 or the usual (donor-adjacent) loop, whereas only 0.15% of possible insertion points in control DNA match.](figures/ev-lab-chart.svg)

**Fig. 4.** Seven published IS117 insertion sites from *Actinosynnema pretiosum* and *Mycobacterium smegmatis* each partially match a predicted upstream RNA loop. The diagram shows three loops upstream of the usual target-binding loop, each with two guides (DNA-pairing sequences). Bars compare the percentages of insertion sites (100%) and possible insertion points (CT dinucleotides) in control DNA (0.15%) that match 10–12 of 13 guide positions in the best alignment, which lets one guide shift by a nucleotide. Three sites (43%) match loop 2 and four (57%) match loop 3. The sites form two sequence classes and therefore represent just two independent matches.

**Limitations.** Sequence matches alone cannot rule out a single loop with relaxed specificity. Four of the seven matches require shifting one guide by a nucleotide, and without shifts the sites match only 7–11 of 13 positions.

- **Data:** Published IS117 insertion sites (D4); Published cloning primers
- **Inputs:** Four of the published IS117 insertion sites came from *A. pretiosum* [5] and three came from *M. smegmatis* [6]. Loop sequences were taken from a genomic IS117 copy that matches the published cloning primers [5]. In control DNA, occurrences of the CT core dinucleotide served as possible insertion points.
- **Method:** The published sites and the possible insertion points in control DNA were scored against the 13 positions of each loop’s left and right guides, with the left guide allowed to shift by one nucleotide. A search of the two IS117 studies [5][6] and of papers on IS110 RNAs [2][3][4][7][8] did not find natural arrays of target-binding loops with different guides.
- **Outputs:** For each published site, the matching loop and the number of guide positions matched.

### E4. DNA sequencing reads from *Streptomyces coelicolor* and close relatives reveal a few apparent IS117 insertions at sites that match the same two loops.

A new IS117 insertion creates two junctions with host DNA (Fig. 5a), which are absent from the reference genome but can appear in individual reads. In public DNA sequencing runs from the element’s native host (*S. coelicolor*) and close relatives, a minority of reads showed such junctions at eight sites, five of which matched a loop at 10 or more of 13 guide positions. Both junctions, one at each end of the element, were found at four of these sites. Three of the four matched upstream loop 2 and the other matched loop 3. Because junctions can also appear by chance, potential sites matching these two loops were compared with similar sites predicted for mock elements. Both junctions appeared at 4 of 317 loop-matched sites but at only 1 of 36,734 mock-element sites (Fig. 5b). A second control comprised 944 sites that resemble the flanks of IS117 in the reference genome but not any guide, and none of these had both junctions (Fig. 5b). Loops 2 and 3 thus match apparent insertions in these *Streptomyces* samples as well as laboratory insertions in foreign hosts.

![A drawing shows the guides of a predicted RNA loop matching the host DNA on each side of IS117, with a read across each junction, and bars show both junctions at 4 of 317 loop-matched sites (three for loop 2, one for loop 3), against 1 of 36,734 mock-element sites and 0 of 944 sites resembling the reference flanks of IS117.](figures/ev-reads-chart.svg)

**Fig. 5.** Four apparent IS117 insertions lie at loop-matched sites, which match predicted RNA loop 2 or 3 at 10 or more of 13 guide positions. (a) An insertion, shown for loop 2, creates two junctions with host DNA. (b) In 1,214 *Streptomyces* DNA sequencing runs, reads spanned both junctions at 4 of 317 loop-matched sites (1.3%), three for loop 2 and one for loop 3. Controls are similar sites predicted for mock elements in place of IS117 (1 of 36,734) and sites resembling IS117’s flanks in the reference genome but not any guide (0 of 944).

**Limitations.** Sparse junction reads may not reflect real insertions, because junctions also appear at mock-element sites. Two of the four sites with both junctions came from runs selected for junctions, and one resembles an IS117 flank.

- **Data:** Public sequencing runs (D2)
- **Inputs:** Reads came from 1,214 public DNA sequencing runs of *S. coelicolor* and close relatives. The comparison used 317 sites that match IS117 loop 2 or 3 and 36,734 similar mock-element sites.
- **Method:** A match to a loop required agreement at 10 or more of its 13 guide positions. For each site, the junction with either end of IS117 was predicted and sought in the reads. The share of sites with both junctions was then compared between IS117 and the mock elements.
- **Outputs:** Nonreference sites joined to IS117, the loop that matches each, and the numbers of loop-matched and control sites with reads across both junctions.

## Validation

_None._

## Follow-ups

*If Streptomyces IS117 and its relatives use multiple RNA loops to select different insertion sites…*

### Q1. Do some loops target the chromosome, whereas others target plasmids that travel between cells?

A mobile element needs a safe home and a vehicle to new hosts, and separate loops could secure each. The bacterial transposon Tn7 evolved one targeting pathway for a conserved chromosomal site and another for mobile plasmids [9]. Many *Streptomyces* plasmids share a highly conserved DNA motif [10], the kind of target that a single IS117 loop might recognize. Loops specialized for each destination could show that IS117 has converged on the strategy of the more elaborate Tn7.

### Q2. Is the multi-loop RNA cut into separate guide RNAs, like a CRISPR array transcript?

Arrays of guide RNAs let one protein reach many targets, and IS117 may reveal how such arrays evolve. TIGR arrays from phages and parasitic bacteria are processed into short guides [11] for proteins such as TasR, which structurally resembles IS110 recombinases. A bacterial IS110 complex holds the target-binding and donor-binding loops in separate recombinase dimers [4], so an IS117 loop might work once detached. Free, active loops could show that IS117 and TIGR systems share guide processing as well as protein structure.

## Data sources

### D1. Actinomycete host assemblies

Public assemblies of *Streptomyces* and other Actinomycetes carrying IS117-family elements with loop arrays

- [GCF_030817355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030817355.1/)
- [GCF_006088715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_006088715.1/)
- [GCA_016699675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016699675.1/)
- [GCF_036178845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036178845.1/)
- [GCF_010728725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_010728725.1/)
- [GCF_041261225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041261225.1/)
- [GCF_963853665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963853665.1/)
- [GCF_002943525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002943525.1/)
- [GCF_035917675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035917675.1/)
- [GCF_036010325.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036010325.1/)
- [GCF_022647665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022647665.1/)
- [GCF_029541745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029541745.1/)
- [GCF_008704555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008704555.1/)
- [GCF_009796285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009796285.1/)
- [GCF_023221595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023221595.1/)
- [GCF_036108815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036108815.1/)
- [GCF_000383595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000383595.1/)
- [GCF_036226365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036226365.1/)
- [GCF_035975855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035975855.1/)
- [GCF_003751945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003751945.1/)
- [GCF_041346955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041346955.1/)
- [CP090840.1](https://www.ncbi.nlm.nih.gov/nuccore/CP090840.1)
- [GCF_019977355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019977355.1/)
- [NZ_CP109080.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP109080.1)
- [GCF_006540305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_006540305.1/)
- [GCF_036077095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036077095.1/)
- [GCF_026339875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026339875.1/)
- [NZ_CP109267.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP109267.1)
- [GCF_014205015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014205015.1/)
- [GCF_005938745.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_005938745.2/)
- [GCF_026340655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_026340655.1/)
- [GCF_001267885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001267885.1/)
- [GCF_036227485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036227485.1/)
- [GCF_036030735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036030735.1/)
- [GCF_001886715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001886715.1/)
- [GCF_011761185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011761185.1/)
- [GCF_001701025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001701025.1/)
- [GCF_041053105.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041053105.1/)
- [GCF_030817415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030817415.1/)
- [GCF_000244955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000244955.1/)

### D2. Public sequencing runs

1,214 public DNA sequencing runs of *Streptomyces coelicolor* and close relatives

### D3. *S. acidiscabies* draft genome

Draft genome assembly of *Streptomyces acidiscabies* 84-104 carrying six copies of an IS117 relative

### D4. Published IS117 insertion sites

Laboratory insertion sites of IS117 vectors in *Actinosynnema pretiosum* and *Mycobacterium smegmatis*

## References

1. Siguier et al. 2015, Microbiology Spectrum. “Everyman's Guide to Bacterial Insertion Sequences.” This review surveyed over 4000 prokaryotic insertion sequences, their organization, limited transposition mechanisms, and genomic impact, and described the individual IS families in detail. [Link](https://doi.org/10.1128/microbiolspec.mdna3-0030-2014)
2. Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” Showed the IS621 bridge RNA has one target-binding and one donor-binding internal loop, each reprogrammable, while predicted bridge RNAs of many IS1111 orthologs place potential donor-binding nucleotides in multi-loop structures. [Link](https://doi.org/10.1038/s41586-024-07552-4)
3. Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” The study showed an NCR-derived seekRNA directs target choice in IS1111/IS110 elements, yet some IS carried two long NCRs and IS621 showed no clear consensus target across 920 insertions. [Link](https://doi.org/10.1038/s41467-024-49474-9)
4. Hiraizumi et al. 2024, Nature. “Structural mechanism of bridge RNA-guided recombination.” Cryo-EM of IS621 synaptic complexes resolved the target-binding loop’s stem, left and right target guides, and stem loop, and suggested target and donor loops come from different bridge RNAs. [Link](https://doi.org/10.1038/s41586-024-07570-2)
5. Goh et al. 2007, BMC Biotechnology. “An integrative expression vector for *Actinosynnema pretiosum*.” End-modified *Streptomyces coelicolor* IS117 vectors integrated at four *Actinosynnema pretiosum* chromosomal sites, mostly one, with flanking consensus sequences falling into two groups by AG or TAG crossover. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC2194683/)
6. Bhatt & Kieser 1999, Microbiology. “Transposition of IS117 of Streptomyces coelicolor A3(2) in Mycobacterium smegmatis.” Comparing *Mycobacterium smegmatis* and *Streptomyces lividans* IS117 target sites, the study found only ‘AG’ conserved, but splitting sites into two groups yielded consensuses GtcAAGg and gCCGATAGg. [Link](https://doi.org/10.1099/13500872-145-5-1201)
7. Perry et al. 2025, Science. “Megabase-scale human genome rearrangement with programmable bridge recombinases.” Engineered the ISCro4 bridge recombinase and its bridge RNA for human genome insertion, inversion, and excision, reaching 20% insertion efficiency and megabase-scale rearrangements. [Link](https://doi.org/10.1126/science.adz0276)
8. Hu et al. 2026, bioRxiv. “Canonically minimal RNA-guided insertion sequences expand into large elements that disseminate antimicrobial resistance.” Junction mapping and comparative genomics showed IS110 elements expanding to about 100 kb with resistance cargo, with boundary configurations indicating flexible bridge RNA–DNA recognition. [Link](https://doi.org/10.64898/2026.08.14.744561)
9. Hsieh and Peters 2024, Annual Review of Biochemistry. “Natural and Engineered Guide RNA–Directed Transposition with CRISPR-Associated Tn7-Like Transposons.” A review described how Tn7 and CRISPR-associated Tn7-like elements evolved one pathway that recognizes a conserved chromosomal site and another that targets mobile plasmids. [Link](https://doi.org/10.1146/annurev-biochem-030122-041908)
10. Thoma et al. 2014, Frontiers in Microbiology. “The stability region of the Streptomyces lividans plasmid pIJ101 encodes a DNA-binding protein recognizing a highly conserved short palindromic sequence motif.” A palindromic DNA sequence, bound by a protein of the conjugative plasmid pIJ101, was highly conserved in many *Streptomyces* plasmids. [Link](https://doi.org/10.3389/fmicb.2014.00499)
11. Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Tandem interspaced guide RNA (TIGR) arrays from phages and parasitic bacteria were processed into 36-nucleotide guides, and the associated protein TasR structurally resembled IS110 transposases. [Link](https://doi.org/10.1126/science.adv9789)

## Related conjectures

- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [230. Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes](../../02-gene-editors/230-trna-matching-transposon-tail/conjecture.md)
- [183. CRISPR-associated transposons in *Azospirillum*, *Endozoicomonas* and a cyanobacterium may replace host DNA between two guide targets](../../02-gene-editors/183-two-guide-crispr-transposons/conjecture.md)
- [31. A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites](../../02-gene-editors/031-predicted-rna-guided-phage-nucleases/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some bacterial mobile elements may encode several RNA loops that each recognize a different insertion site (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/303

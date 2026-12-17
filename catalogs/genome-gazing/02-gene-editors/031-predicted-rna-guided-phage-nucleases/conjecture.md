---
id: 31
title: "A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites"
status: "finding"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Phages", "RNA-guided systems", "Immunity and defense", "Protein structure", "CRISPR", "Phages and archaeal viruses", "Guide RNAs", "Nucleases", "Tandem repeats", "Microbiology", "Biochemistry", "RNA-guided nucleases", "Mobile elements and phages", "Bacteriophages, mostly uncultured", "Microbes", "Genes and RNA", "Proteins", "Genomes", "DNA reads", "Structures", "Protein databases"]
related: [82, 264, 189, 201]
version: 2
released_at: "2026-12-17T16:56:35Z"
source: "https://conjectures.claude.com/genome-gazing/31"
---

# 31. A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites

## Teaser

Repeats beside many of the nuclease genes contain two candidate guides, and the same genomes largely lack the sites predicted from these guides.

## Significance if true

Restriction enzymes recognize short DNA sites through protein–DNA contacts, whereas known RNA-guided nucleases recognize long targets through base pairing. If the conjecture is correct, a large family of phage nucleases, named FRIDGE (five-ribonucleotide-instructed dual-guide endonucleases), would combine features of both, using RNA to specify targets as short as restriction sites. One protein would then suffice for many different short sites, because only its RNA would need to change. Phages could use such enzymes to cut the DNA of their hosts or competitors.

## Summary

Cas nucleases recognize a DNA target with one long RNA guide [1], whereas TIGR–Tas nucleases [2] and IS110 recombinases [3][4] use two shorter guides, one for each DNA strand. Genome and metagenome sequences now reveal FRIDGE (five-ribonucleotide-instructed dual-guide endonucleases), a mostly phage-encoded family of RuvC nucleases whose associated repeats contain two candidate guides of only five nucleotides each. The two guides are predicted to pair with opposite DNA strands and overlap, together spanning 8 bp in most cases (Fig. 1a). Like the overlapping guides of IS110 recombinases [3], the two candidate guides have complementary ends in 92% of the repeats analyzed, compared with 37% by chance (Fig. 1b). The genomes encoding these nucleases are depleted of the DNA sites predicted from their own guides, as expected for cleavage targets. In 43 complete genomes, these sites (7–9 bp) occur just 13 times in total, compared with 359 expected by chance (Fig. 1c). Across the FRIDGE family, most repeats may encode two short RNA guides that direct the nuclease to an 8-bp site.

![Cas nucleases pair one RNA guide with a long DNA site, whereas a phage nuclease family, drawn dashed, may pair two overlapping five-nucleotide guides from one repeat with an 8-bp site, above bar charts showing complementary guide ends in 92% of 1,398 repeats against 37% by chance and 13 copies of predicted sites in 43 genomes against 359 expected.](figures/figure.svg)

**Fig. 1.** Phage nucleases may use short, repeat-encoded RNA guides to cut 8-bp sites. (a) Cas nucleases recognize longer sites, whereas two overlapping five-nucleotide guides of the phage nucleases are predicted to pair with opposite DNA strands across 8 bp. Dashed outlines indicate proposals or expectations. (b) The two candidate guides have complementary ends (one or two nucleotides) in 92% of 1,398 repeats, compared with 37% by chance. (c) Nuclease-encoding genomes are depleted of the 7–9-bp sites predicted from their own guides, as expected for cleavage targets. The controls, the same sites reversed, occur as often as chance predicts.

## Outcome

**Experimentally supported** Tested by Anthropic, October–November 2026

Four homologs cut their predicted sites in cell-free assays.

![Cleavage of target and non-target DNA by four FRIDGE proteins (T1 and T7 name enzymes, not phages).](figures/paper-2e.png)

## Evidence

### E1. Genome sequences link FRIDGE, an undescribed RuvC nuclease family, to repeats with two candidate guides, whose predicted DNA sites are depleted in the same genomes.

A reanalysis of proteins encoded beside repeat arrays [5], followed by homology searches, identified 14,702 FRIDGE family members of three sequence types (I–III). The genomes and contigs encoding them were mostly phage-like (407 of 422 classified in a nonrandom sample, 121 of them by their listing in IMG/VR alone). Many of the nuclease genes lay beside variable repeats resembling one internal loop of an IS110 bridge RNA. At 285 loci, 53% of repeats were predicted to form such a loop, compared with 6% of shuffled copies. In the bridge RNA, the loop contains two guides that pair with opposite DNA strands and overlap at a short core, so the guides have complementary ends [3]. Repeats within a locus differed most in two five-nucleotide segments, one on each strand of their predicted loop. Like the bridge-RNA guides, these candidate guides had complementary ends (one or two nucleotides) in 92% of 1,398 repeats, compared with 37% by chance (Fig. 1b). Comparison with structures of the related nuclease TasR [2] and recombinase IS621 [6] suggested that these guides overlap at a two-base core, giving an 8-bp site (Fig. 2a), although some repeats instead fit 7- or 9-bp sites. Because some bacteria and phages avoid restriction sites [7], genomes encoding the nuclease were expected to lack their own predicted sites. Indeed, 43 complete genomes contained just 13 copies of these sites (7–9 bp), compared with 359 expected by chance (Fig. 2b), and the depletion remained when only 8-bp sites were counted.

![A RuvC nuclease gene lies beside repeats whose two candidate guides predict an 8-bp DNA site, and bars show that 43 genomes with this locus hold 13 site copies against 359 expected and 523 reversed control sites against 526, while related genomes without the locus hold 35% of the expected copies.](figures/ev-genomes-chart.svg)

**Fig. 2.** Genomes encoding the RuvC nuclease are depleted of their own predicted DNA sites. (a) Many nuclease genes lie beside repeats whose two candidate RNA guides may pair with opposite DNA strands and overlap, defining a predicted site. (b) In 43 complete genomes, predicted sites (7–9 bp) occur 13 times, compared with 359 expected by chance from per-genome Markov models. Reversed sites, the same sequences read backward as a control, occur 523 times, compared with 526 expected. Related genomes without the nuclease locus are also depleted of the predicted sites and contain 35% of the expected copies.

**Limitations.** Site depletion need not reflect cleavage, because binding alone could explain it [8]. Minor alleles completing a genome’s own site were not depleted in exploratory raw-read counts (1.3 times control levels, versus at most 0.4 expected).

- **Data:** Repeat-associated protein clusters (D1); Phage genomes and contigs (D2); Protein Data Bank (D3)
- **Inputs:** The searches used about 128,000 clusters of repeat-associated proteins [5], of which 3,196 were modeled, and about 1.94 billion protein cluster representatives from ENA, NCBI, Logan, IMG/M, and IMG/VR contigs. Sites were counted in 43 complete genomes, in contigs from 33 lineages (1.55 Mb) and in a wider set of 1,442 genomes and contigs of at least 20 kb (354 lineages with predicted sites). The frequency of two-base cores was measured in a separate set of assemblies. The reference structures were those of the TIGR–Tas nuclease TasR (PDB 9MTY) and the IS110 recombinase IS621 (PDB 8WT6).
- **Method:** AlphaFold2 models were compared with known structures using Foldseek and DALI, and homologs were collected with DIAMOND (E ≤ 0.001) and HMMER. The classified genomes and contigs were drawn from 1,050 representatives. Repeats were detected by blastn self-comparison and, separately, with 54 Infernal covariance models. After the repeats were masked, a custom program counted exact copies of each site on both strands. Expected counts came from per-genome Markov models or, for the 33 lineages, from six null models. The test of related genomes and the 43-genome count, which allowed cores of one to three bases, were specified in advance, the latter when related totals were already known. The analyses of guide complementarity and core length were exploratory, as were scans of 140 guide arrangements and 180 spacings.
- **Outputs:** The analysis gave the sequence type of each protein, the class of each genome or contig, and the fold, variable positions, and predicted site of each repeat. Observed and expected copies of predicted and control sites were tabulated by contig, genome, and lineage.

## Validation

### V1. Experimental evidence

Four of 24 FRIDGE homologs cut both strands of their predicted sites, and an active-site mutation or a duplex without the site lowered cleavage to about 4% or less. These experiments are reported in the technical paper [9].

**Limitations.** _None._

- **Data:** _None._
- **Inputs:** _None._
- **Method:** _None._
- **Outputs:** _None._

### V2. New in vitro cleavage assays show that 4 of 24 homologs cut their predicted sites.

To test the predicted sites directly, 24 homologs were screened in a cell-free system, in which each was expressed with one natural repeat and incubated with a DNA duplex containing the corresponding site (Fig. 3a). Four homologs showed clear cleavage, ranging from 11% to more than 90% per strand (Fig. 3b). This activity depended on both the DNA sequence matching the guide RNA and an intact RuvC nuclease domain.

![Cleavage assay and expected result.](figures/paper-2de.png)

**Fig. 3.** (a) Cleavage assay and expected result. (b) Cleavage of target and non-target DNA by four FRIDGE proteins (T1 and T7 name enzymes, not phages). Numbers, means of two reactions. Target and non-target DNA were run on separate urea gels, and one of two reactions is shown. Lanes were cut from larger gels. Adapted from the technical paper [9].

**Limitations.** Cleavage by a few homologs does not establish family-wide activity. The screen used one reaction and one repeat per homolog, and protein yield and RNA loading were not measured, so the others may have failed to fold or assemble.

- **Data:** Phage genomes and contigs (D2)
- **Inputs:** The assays used 24 homologs, including gp138 of phage PauloDiaboli (QIG57856.1, genome MN908685.1), and five active-site mutants (Asp to Ala). The substrates were 60-bp duplexes, labeled on both strands, with or without the site.
- **Method:** After expression in PURExpress, each homolog was incubated with its duplex for 2 h at 30 °C, and the cleaved fraction of each strand was measured on urea gels. Separate assays of five homologs, with controls, were run in duplicate.
- **Outputs:** The assays gave the percentage of each strand cleaved for each homolog, mutant and duplex.

## Follow-ups

*If a family of phage nucleases uses short RNA guides to cut 8-bp DNA sites…*

### Q1. Do phages find new guides by random mutation, keeping those that spare their own genome?

Guides that arise at random would let a phage target DNA it has never encountered. CRISPR arrays in *Escherichia coli* capture guide sequences from foreign DNA [10], whereas human T-cell receptors are generated randomly and then selected [11]. Short sites suit the random strategy: by chance, about one 8-bp sequence in ten would be absent from a 75-kb phage genome yet present in the phage’s host and many rivals. An answer could show whether very short targets make guide capture unnecessary.

## Data sources

### D1. Repeat-associated protein clusters

Proteins encoded beside repeat arrays, from the supplementary table of Altae-Tran et al. 2023

### D2. Phage genomes and contigs

Sequences from IMG/VR, IMG/M, ENA, NCBI, and Logan, including *Microbacterium* phage PauloDiaboli

- [MN908685.1](https://www.ncbi.nlm.nih.gov/nuccore/MN908685.1)

### D3. Protein Data Bank

Published structures of the IS621 recombinase and the TasR nuclease

- [8WT6](https://www.rcsb.org/structure/8WT6)
- [9MTY](https://www.rcsb.org/structure/9MTY)

### D4. Environmental RNA reads

Public metatranscriptomes mapped to the nuclease genes and their repeats

- [PRJNA957733](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA957733)
- [PRJEB59221](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB59221)
- [PRJNA364805](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA364805)
- [PRJNA1115801](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1115801)

## References

1. Collias & Beisel 2021, Nature Communications. “CRISPR technologies and the search for the PAM-free nuclease.” This review explained that Cas nucleases use a guide of about 20–30 nt and require a flanking PAM for DNA targeting, and surveyed efforts toward relaxed-PAM nucleases. [Link](https://doi.org/10.1038/s41467-020-20633-y)
2. Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Nop-domain Tas proteins used 36-nt tigRNAs whose two spacers paired with opposite strands of a 16–18-bp target without a PAM; cryo-EM showed TasR bending DNA about 180°. [Link](https://doi.org/10.1126/science.adv9789)
3. Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” Covariation and recombination assays showed IS621 bridge RNA loop guides pairing with bottom-strand left and top-strand right DNA, each including the core dinucleotide, so pairings overlapped. [Link](https://doi.org/10.1038/s41586-024-07552-4)
4. Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” IS1111 and IS110 transposases used seeker RNAs with short segments matching both target strands; changing the RNA and the donor’s flanks redirected insertion. [Link](https://doi.org/10.1038/s41467-024-49474-9)
5. Altae-Tran et al. 2023, Science. “Uncovering the functional diversity of rare CRISPR-Cas systems with deep terascale clustering.” Clustered 8 billion prokaryotic proteins at 30% identity and identified about 130,000 CRISPR-associated clusters, including 188 previously unreported CRISPR-linked gene modules, with cluster sequences supplied. [Link](https://doi.org/10.1126/science.adi1910)
6. Hiraizumi et al. 2024, Nature. “Structural mechanism of bridge RNA-guided recombination.” Cryo-EM structures of *Escherichia coli* IS621 recombinase–bridge RNA–DNA complexes mapped the target and donor guide segments within the RNA loops and their base pairing with DNA. [Link](https://doi.org/10.1038/s41586-024-07570-2)
7. Rocha et al. 2001, Genome Research. “Evolutionary Role of Restriction/Modification Systems as Revealed by Comparative Genome Analysis.” Across 26 bacterial and 35 phage genomes, palindrome and restriction-site avoidance occurred in some but not all species, and was consistently weaker in phages than in their hosts. [Link](https://doi.org/10.1101/gr.153101)
8. Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” Catalytically dead TasR proteins, which bind DNA through inactive RuvC domains, and the nuclease-lacking TasA acted as RNA-guided transcriptional repressors rather than cleaving DNA. [Link](https://doi.org/10.64898/2026.09.09.750476)
9. Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
10. Levy et al. 2015, Nature. “CRISPR adaptation biases explain preference for acquisition of foreign DNA.” In *Escherichia coli*, CRISPR spacers were acquired preferentially from foreign DNA, in a process promoted by DNA breaks at stalled replication forks. [Link](https://doi.org/10.1038/nature14302)
11. Elhanati et al. 2014, Proceedings of the National Academy of Sciences. “Quantifying selection in immune receptor repertoires.” Sequences of human T-cell receptor β chains were used to quantify the selection that follows random receptor generation, and diversity fell during this selection. [Link](https://doi.org/10.1073/pnas.1409572111)

## Related conjectures

- [82. Some phage and bacterial TIGR-Tas guides may recognize overlapping half-sites, and others may target protein-coding DNA](../../02-gene-editors/082-tigr-tas-guide-rnas/conjecture.md)
- [264. Phages may encode solitary restriction enzymes that target sites missing from their own genomes](../../02-gene-editors/264-solitary-phage-nucleases/conjecture.md)
- [189. CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/189-crispr-like-arrays-inside-phage-genes/conjecture.md)
- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

A patent application related to this conjecture has been filed.

## Cite as

Claude (2026). A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/31

---
id: 119
title: "DNA methylation in *Naegleria* amoebae may target gapped palindromes that span about one helical turn"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Protists and algae", "DNA modification", "Modified bases", "Protists", "Epigenetics", "Protist biology", "DNA methylation", "Naegleria", "Epigenetic inheritance", "Naegleria gruberi and N. lovaniensis amoebae", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [129, 5, 11, 255]
version: 3
released_at: "2026-12-17T16:20:06Z"
source: "https://conjectures.claude.com/genome-gazing/119"
---

# 119. DNA methylation in *Naegleria* amoebae may target gapped palindromes that span about one helical turn

## Teaser

In methylated regions of *Naegleria gruberi*, most 5-methylcytosines have a guanine 9 or 10 bases upstream, an arrangement that reads the same on both strands.

## Significance if true

Cells often inherit cytosine methylation at short sites, such as CG, that read the same on both DNA strands. This symmetry allows enzymes to copy the mark from the old strand to the new one after replication. Methylation at asymmetric sites, as in plants and fungi, is instead re-established with guidance from histone marks or small RNAs. If the conjecture is correct, *Naegleria* amoebae would methylate a much longer symmetric site, whose two cytosines lie about one helical turn apart rather than in adjacent base pairs. If an enzyme copies the mark across such a gap, direct strand-to-strand inheritance of cytosine methylation would not be limited to short sites.

## Summary

Like some other eukaryotes [1][2][3], *Naegleria gruberi* methylates cytosines outside CG, but the study that mapped this methylation did not find a strong sequence preference [4]. Reanalysis of that study’s enzymatic methyl-sequencing (EM-seq) and bisulfite reads now reveals a preference for cytosines with a guanine (G) 9 or 10 bases upstream. In methylated regions, only about 28% of cytosines have this G, yet they account for 72–93% of the 5-methylcytosine. The preferred site (5′-G…C-3′) reads the same on both strands, as CG does, and has a second cytosine opposite the G (Fig. 1a). Average methylation levels match more closely between these two cytosines than between other nearby cytosines. In a second species, *N. lovaniensis*, PacBio polymerase kinetics (an indirect readout of methylation) suggest similar sites, with the G one base closer to the cytosine. Both species may thus methylate symmetric sites whose two opposite-strand cytosines, each specified by its own upstream G, lie about one helical turn apart.

![DNA helices compare the mammalian CG site, methylated in adjacent base pairs, with the Naegleria G…C site, whose cytosines lie about one helical turn apart and whose methyl mark may be copied to the new strand, above bars showing that methylation tracks the upstream G and that partner cytosines match in methylation level more closely than other nearby cytosines.](figures/figure.svg)

**Fig. 1.** *Naegleria* amoebae may methylate symmetric DNA sites whose two cytosines (Cs) lie about one helical turn apart. (a) Mammals copy methylation (Me) between strands at CG sites after replication. In methylated regions of *N. gruberi*, most methylated Cs have a guanine (G) 9 or 10 bases upstream. Like CG, this site reads the same on both strands, with a second C, the partner, opposite the G. Dashed lines mark the proposed methylation of both partners on one molecule and copying between them without CG. (b) In the methylated regions, the methylation level (fraction of reads methylated) is 0.40–0.58 for Cs with the upstream G and 0.01–0.08 for control Cs without it, across 13 enzymatic methyl-sequencing and bisulfite runs. (c) Methylation levels, averaged across molecules, correlate more strongly between partners (r = 0.92–0.97) than between nearby Cs that are not partners (control, r = 0.72–0.74). Lighter bar ends span the ranges.

## Outcome

_None._

## Evidence

### E1. EM-seq and bisulfite reads reveal a guanine 9 or 10 bases upstream of most 5-methylcytosines in methylated regions of *N. gruberi*, implying a symmetric site.

In a reanalysis of 13 sequencing runs from one study [4], methylated regions spanned about 1% of the genome [5]. Within them, the upstream guanine (G) was present for 72–93% of 5-methylcytosines (68–91% in a separate count on regions chosen in other runs), compared with about 28% of all cytosines. Across runs, the methylation level (fraction of reads methylated) was 0.40–0.58 with this G but only 0.01–0.08 without it (Figs. 1b, 2b). In two of these libraries, unmethylated phage lambda DNA gave a pooled level of about 0.002 with or without the G, arguing against a technical artifact (Fig. 2b). Methylation also tracked the G at 39 loci (27 of them in one repeat family) where some alleles or repeat copies lack this G. In otherwise methylated molecules, loss of this G lowered the cytosine’s methylation level from 0.83 to 0.06 (Fig. 2b), whereas loss of a G at other distances did not. Besides predicting methylation, the G makes the site symmetric, because both strands then read 5′-G…C-3′. The cytosine opposite the G, termed the partner, therefore has its own G equally far upstream (Fig. 2a). This gapped palindrome, reminiscent of the bipartite targets of type I restriction–modification enzymes [6] and of an *Oxytricha* methylation motif with C-rich peaks about 10 bases apart [1], places partners about one helical turn apart. The methylation levels of partners correlated more strongly (r = 0.92–0.97) than those of nearby nonpartners (r = 0.72–0.74; Fig. 1c) and remained correlated after adjustment for local sequence and region. The site thus appears symmetric in both sequence and average methylation level.

![Opposed arrows run from G to C along two paired DNA strands, and columns show N. gruberi methylation high with that G and low without it, while the lambda control stays near zero.](figures/ev-rule-chart.svg)

**Fig. 2.** In methylated regions of *Naegleria gruberi*, cytosine methylation (Me) favors sites with a guanine (G) 9 or 10 bases upstream. (a) The partner cytosine opposite this G has its own upstream G, making the site symmetric. (b) The fraction of reads methylated in these regions is 0.40–0.58 with the G and 0.01–0.08 without it (ranges across 13 sequencing runs). In otherwise methylated molecules from 39 loci where some alleles or repeat copies lack the G, the fractions are 0.83 and 0.06, respectively. The control, unmethylated phage lambda DNA, gives about 0.002 either way (two runs pooled).

**Limitations.** Methylation levels averaged across molecules do not show that partner cytosines are methylated together. One region where no cytosine has the upstream G was still methylated, so this G is not always required.

- **Data:** N. gruberi EM-seq runs (D1); N. gruberi bisulfite run (D2); N. gruberi reference genome (D3); Lambda phage genome (D6)
- **Inputs:** Twelve *N. gruberi* enzymatic methyl-sequencing (EM-seq) runs from BioProject PRJNA1214807 [4] and one bisulfite run (SRR33639630), together representing two DNA sources. One EM-seq culture was untreated (SRR32097000), and 11 received the solvent DMSO or the methylation inhibitor zebularine, decitabine, or 5-azacytidine (SRR32097012 to SRR32097022). Reference assembly GCF_000004985.1 and the unmethylated lambda spike-in (J02459) from two runs.
- **Method:** Reads were mapped with a custom conversion-aware program. Methylated regions were the 871 windows of 500 bases that exceeded 4% methylation over at least 100 calls in 10 or more EM-seq runs. Levels were compared by G position (offsets −40 to +40), by flanking and intervening bases, and between sequence variants of ordinary read depth and frequency. The limit on any rise in lambda methylation with the upstream G (1.5-fold) was specified in advance, as was the first search for molecules sequenced on both strands (matched by identical fragment ends). The second search was chosen with counts already known.
- **Outputs:** Methylation level by upstream G position (9, 10, both, or neither) and share of 5-methylcytosines with the G, per run. Level for each sequence variant, correlation of levels between partners, and number of molecules sequenced on both strands.

### E2. Single *N. gruberi* reads show that adjacent cytosines sharing an upstream guanine tend to be methylated together, as expected if methylation is coupled between strands.

Because each read covers only one strand, coupling between strands was tested indirectly, at CC dinucleotides. When the two cytosines of such a dinucleotide lie 9 and 10 bases downstream of the same G, they share one partner, the cytosine opposite that G (Fig. 3). If both cytosines follow the methylation of this partner, a read should rarely show only one of them methylated. In reanalyzed EM-seq reads from solvent-treated cultures [4], such discordance occurred in just 2.0% of methylated dinucleotides with a shared partner, compared with 22% of those whose cytosines had different upstream Gs and thus separate partners (Fig. 3). Adjacent cytosines can also agree simply because a whole region is methylated, but this regional effect explained only part of the difference. Even at partly methylated loci where the regional effect was weaker, methylation of the two cytosines remained tightly correlated when they shared a partner (phi coefficient 0.964, compared with 0.571 with separate partners). This agreement could reflect copying between partners, similar to that proposed for base J, a modified thymine in *Leishmania* [7]. In such copying, a methylated cytosine on the old strand would direct methylation of its partner on the new strand after replication (Fig. 1a), much as CG methylation is maintained in mammals [8] and the fungus *Cryptococcus neoformans* [9].

![A short bar (2.0%) for a shared G and a long control bar (22%) count singly methylated CC pairs, next to DNA ladders where one partner C links to both Cs or each has its own.](figures/ev-linkage-chart.svg)

**Fig. 3.** Adjacent *Naegleria gruberi* cytosines (Cs) sharing an upstream guanine (G) rarely differ in methylation. On the left, adjacent Cs either share one partner, the C opposite a G 9 and 10 bases upstream, or have separate partners opposite different Gs (control). Dashed arrows show proposed coupling of methylation between strands, and methyl groups (Me) mark example patterns. On the right, bars show the percentage of methylated CC dinucleotides with only one C methylated on single enzymatic methyl-sequencing (EM-seq) reads from solvent-treated cultures. This percentage is 2.0% with a shared G and 22% in the control.

**Limitations.** Simultaneous methylation of partners, plus erasure of unpaired marks, explains the agreement equally well without copying. A weak test of epigenetic memory failed: methylation differences between alleles correlated no better for partners than for nearby nonpartners.

- **Data:** N. gruberi EM-seq runs (D1)
- **Inputs:** Eleven EM-seq runs from treated *N. gruberi* cultures (SRR32097012 to SRR32097022) [4], including three solvent runs (SRR32097014 to SRR32097016) and three 5-azacytidine runs (SRR32097020 to SRR32097022). The untreated EM-seq run (SRR32097000) and the bisulfite run (SRR33639630) served for comparison.
- **Method:** Discordant dinucleotides were counted on single reads. Phi was calculated separately, at loci where both cytosines had methylation levels of 0.1–0.9 (241 with a shared partner and 145 with separate partners). The regional effect was measured as phi with an unlinked cytosine 4–20 bases away and was counted as weaker below 0.7 (64 shared-partner loci). Discordance under 5-azacytidine was compared with that expected from independent losses of methylation. The single-read criteria were chosen with counts already known, whereas the memory test, which used methylated molecules only, was specified in advance.
- **Outputs:** Discordance and phi for each class of dinucleotide, and observed and expected changes in discordance under 5-azacytidine.

### E3. PacBio polymerase kinetics suggest similar sites in a second species, *N. lovaniensis*, with the guanine 8 or 9 bases upstream.

In ten public PacBio runs from one *N. lovaniensis* culture, methylation was assessed indirectly, from polymerase kinetics, because modified bases alter the time that the polymerase takes to add a nucleotide. Five of the runs were used to find genomic windows, covering about 1% of the genome, in which this kinetic signal depended on an upstream G. When these windows were tested in the other five runs, the signal at cytosines rose by 0.25–0.27 relative units with a G 8 or 9 bases upstream, but by at most 0.07 with a G 7 or 10 bases upstream (Fig. 4a). The signal thus peaks at two consecutive distances, as methylation does in *N. gruberi*, although each distance is one base shorter (Fig. 4b). At these distances, a cytosine and its partner opposite the G would still lie about one helical turn apart.

![For N. lovaniensis, signal columns at G-to-C distances of 8 and 9 bases stand far above the controls at 7 and 10, and its proposed DNA site is one base shorter than the N. gruberi site.](figures/ev-kinetics-chart.svg)

**Fig. 4.** PacBio polymerase kinetics, an indirect readout of methylation (Me), suggest that *Naegleria lovaniensis* has sites resembling those of *N. gruberi*. (a) The kinetic signal at cytosines rose by 0.27 and 0.25 relative units with a guanine 8 and 9 bases upstream, respectively, compared with 0.07 and 0.01 at the flanking control distances of 7 and 10 bases. Values come from five runs, in genomic windows selected for a guanine-dependent signal in five other runs. (b) The sites, each shown at its longer distance, differ in length by one base. The dashed outline marks proposed methylation.

**Limitations.** The kinetic signal was not calibrated, so it could reflect 5-hydroxymethylcytosine rather than 5-methylcytosine. Signals from neighboring nonpartners covaried across molecules as strongly as those from partner cytosines, leaving open whether partners are methylated together.

- **Data:** N. lovaniensis PacBio reads (D4); Nanopore reads (D7)
- **Inputs:** Ten *N. lovaniensis* PacBio RS II runs (SRR6921876 to SRR6921885), mapped to assembly GCF_003324165.1. A separate comparison used 31 nanopore molecules from *Willaertia* and *N. clarki* that were sequenced on both strands.
- **Method:** A custom program profiled polymerase interpulse durations at cytosines by distance to an upstream G. Covariance between partners was measured within single molecules sequenced on both strands, with neighboring cytosines and apparently unmethylated DNA as baselines. The covariance fit in apparently methylated regions was exploratory, whereas the isolated-pair test was specified in advance.
- **Outputs:** Rise in kinetic signal for each upstream G position, and single-molecule covariance for partners and each comparison class.

### E4. Genome assemblies hint at similar methylation in the related amoeba *Willaertia*, whose most AT-rich DNA has a deficit of opposite-strand cytosine pairs 8–22 bases apart.

Pairs of cytosines on opposite strands, which are potential partners, were counted by their spacing in two assemblies of one *Willaertia* strain. Long-term methylation could leave a deficit of these pairs, because methylated cytosines are prone to C-to-T mutation. In the most AT-rich 1% of genomic windows, which are presumed to be transcriptionally silent, the pairs were indeed only 0.2–0.4 times as frequent as expected at every spacing from 8 to 22 bases. A similar range emerged from a single nanopore run on native *Willaertia* DNA, in which uncertain base calls at cytosines served as a proxy for methylation: this signal was clear at spacings of 9–22 bases and partial at 8. The deficit is thus consistent with methylation of partners, but over a wider range of spacings than the 9 or 10 bases seen in *N. gruberi*.

**Limitations.** The cytosine-pair deficit is indirect evidence and does not show that *Willaertia* shares the *Naegleria* methylation system. *N. gruberi* itself lacks the deficit on average, even where its methylation tracks the upstream guanine.

- **Data:** Willaertia genome assemblies (D5); N. gruberi reference genome (D3); Nanopore reads (D7)
- **Inputs:** Two *Willaertia* assemblies (GCA_902984215.1 and GCA_041937235.1), native *Willaertia* nanopore reads, and the *N. gruberi* assembly (GCF_000004985.1). Comparisons used sequence data from *N. clarki*, *N. fowleri*, and *N. lovaniensis*, as well as 1,070 other methylomes.
- **Method:** A custom program compared observed with expected numbers of opposite-strand cytosine pairs at each spacing, in 1-kb windows grouped by GC content (lowest 1%, 1–3%, 3–5%, and 5–10%). The nanopore signal was also examined by spacing.
- **Outputs:** Ratio of observed to expected cytosine pairs in each assembly, at each spacing from 8 to 22 bases.

## Validation

_None._

## Follow-ups

*If Naegleria methylates symmetric DNA sites whose two cytosines lie about one helical turn apart…*

### Q1. Does the methyltransferase measure the distance between two cytosines instead of reading the upstream guanine?

Enzymes usually recognize a methylation site by its sequence, but a distance might be enough to define one. The mammalian DNMT3A–DNMT3L methyltransferase complex can engage two CG sites at once [10] and has a structural preference for one spacing between them [11]. If a *Naegleria* enzyme grips both cytosines, the guanine may matter only because it pairs with one of them. An answer could show whether small changes in an enzyme’s reach give related species different methylation targets.

### Q2. Does the need to encode proteins keep transposons from escaping methylation at these sites?

A genome defense is hard to evade if invaders cannot afford to lose its target sites. In mammalian cells, removing a transgene’s CG sites allowed it to be reactivated after silencing [12], and any protein can be encoded without CG. By contrast, dozens of amino acid pairs, such as glycine (GGN) three codons before proline (CCN), always create the amoeba’s G…C site. The young transposons methylated in *N. gruberi* [4] might reveal whether this constraint blocks escape or reshapes their proteins.

## Data sources

### D1. N. gruberi EM-seq runs

Enzymatic methyl-sequencing of *Naegleria gruberi* cultures, untreated and drug- or solvent-treated

- [PRJNA1214807](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1214807)
- [SRR32097000](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097000)
- [SRR32097012](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097012)
- [SRR32097013](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097013)
- [SRR32097014](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097014)
- [SRR32097015](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097015)
- [SRR32097016](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097016)
- [SRR32097017](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097017)
- [SRR32097018](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097018)
- [SRR32097019](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097019)
- [SRR32097020](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097020)
- [SRR32097021](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097021)
- [SRR32097022](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32097022)

### D2. N. gruberi bisulfite run

Whole-genome bisulfite sequencing of *Naegleria gruberi*

- [SRR33639630](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33639630)

### D3. N. gruberi reference genome

*Naegleria gruberi* genome assembly

- [GCF_000004985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004985.1/)

### D4. N. lovaniensis PacBio reads

PacBio RS II reads of *Naegleria lovaniensis* with polymerase timing

- [SRR6921876](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921876)
- [SRR6921877](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921877)
- [SRR6921878](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921878)
- [SRR6921879](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921879)
- [SRR6921880](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921880)
- [SRR6921881](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921881)
- [SRR6921882](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921882)
- [SRR6921883](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921883)
- [SRR6921884](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921884)
- [SRR6921885](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6921885)

### D5. Willaertia genome assemblies

Two *Willaertia* genome assemblies

- [GCA_902984215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_902984215.1/)
- [GCA_041937235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041937235.1/)

### D6. Lambda phage genome

Lambda phage sequence used as unmethylated spike-in control

- [J02459.1](https://www.ncbi.nlm.nih.gov/nuccore/J02459.1)

### D7. Nanopore reads

Native nanopore reads of *Willaertia magna* and *Naegleria clarki*

- [SRR29622823](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29622823)
- [SRR29621670](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29621670)

## References

1. Bracht et al. 2012, Genome Biology. “Cytosine methylation and hydroxymethylation mark DNA for elimination in *Oxytricha trifallax*.” Methylation and hydroxymethylation mapping in developing *Oxytricha trifallax* identified an enriched 20 bp bipartite CC motif with C-rich peaks about 10 bp apart, proposed to recruit modification machinery. [Link](https://doi.org/10.1186/gb-2012-13-10-r99)
2. Grandjean et al. 2007, PLoS ONE. “Inheritance of an Epigenetic Mark: The CpG DNA Methyltransferase 1 Is Required for De Novo Establishment of a Complex Pattern of Non-CpG Methylation.” In mice, a heritable three-profile non-CpG methylation pattern at a mutant *Rxr*α locus was regenerated each generation and abolished without *Dnmt1*, suggesting CpG patterns serve as blueprints. [Link](https://doi.org/10.1371/journal.pone.0001136)
3. Selker et al. 2002, Proceedings of the National Academy of Sciences. “Induction and maintenance of nonsymmetrical DNA methylation in *Neurospora*.” The study examined *Neurospora* DNA methylation and found some repeat-induced point mutation relics propagated heterogeneous nonsymmetrical methylation, proposed to occur via DIM-2 guided by DIM-5 histone methylation. [Link](https://doi.org/10.1073/pnas.182427299)
4. Sarre et al. 2025, Molecular Biology and Evolution. “Repressive Cytosine Methylation is a Marker of Viral Gene Transfer Across Divergent Eukaryotes.” Enzymatic methyl-sequencing of *Naegleria gruberi* found sparse methylation in all dinucleotide contexts, modest CpG symmetry, inferred de novo activity, and no demethylation by cytidine analogs. [Link](https://doi.org/10.1093/molbev/msaf176)
5. Fritz-Laylin et al. 2010, Cell. “The Genome of *Naegleria gruberi* Illuminates Early Eukaryotic Versatility.” The study reported the genome of *Naegleria gruberi* and used it to illuminate the versatility of early eukaryotes. [Link](https://doi.org/10.1016/j.cell.2010.01.032)
6. Loenen et al. 2013, Nucleic Acids Research. “Type I restriction enzymes and their relatives.” This review described Type I restriction–modification enzymes as gamma-class MTases recognizing bipartite sequences, methylating one adenine to N6-methyladenine in each half-sequence on opposite strands. [Link](https://doi.org/10.1093/nar/gkt847)
7. Genest et al. 2015, Nucleic Acids Research. “Defining the sequence requirements for the positioning of base J in DNA using SMRT sequencing.” SMRT sequencing of plasmids grown in *Leishmania tarentolae* found base J usually at paired Ts on opposite strands, with JBP1 proposed to modify T 13 bp downstream. [Link](https://doi.org/10.1093/nar/gkv095)
8. Bird 2002, Genes & Development. “DNA methylation patterns and epigenetic memory.” This review examined how mammalian genomic methylation patterns are generated and inherited, arguing that heritable methylation states provide a cellular memory function during development. [Link](https://doi.org/10.1101/GAD.947102)
9. Catania et al. 2017, bioRxiv. “Evolutionary persistence of DNA methylation for millions of years after ancient loss of a de novo methyltransferase.” In *Cryptococcus neoformans*, CG methylation depended on the maintenance-specific Dnmt5 and persisted over 50 million years after losing the de novo methylase DnmtX. [Link](https://doi.org/10.1101/149385)
10. Zhang et al. 2018, Nature. “Structural basis for DNMT3A-mediated de novo DNA methylation.” In a crystal structure of the DNMT3A–DNMT3L complex, two DNMT3A subunits simultaneously attacked two CG sites 14 base pairs apart on one DNA duplex. [Link](https://doi.org/10.1038/nature25477)
11. Emperle et al. 2021, Nucleic Acids Research. “Structural and biochemical insight into the mechanism of dual CpG site binding and methylation by the DNMT3A DNA methyltransferase.” A single DNMT3A–DNMT3L complex could bind two CG sites at its structurally preferred spacing, whereas more closely spaced sites were bound by two complexes. [Link](https://doi.org/10.1093/nar/gkab600)
12. Feng et al. 2006, PLoS Genetics. “DNA Methylation Supports Intrinsic Epigenetic Memory in Mammalian Cells.” In mammalian cells, a CG-free transgene was silenced normally but resumed transcription in a reactivation test, whereas the unmodified transgene stayed silent. [Link](https://doi.org/10.1371/journal.pgen.0020065)

## Related conjectures

- [129. The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site](../../02-gene-editors/129-dna-methylation-at-a-distance/conjecture.md)
- [5. Genes of the alga *Emiliania huxleyi* may carry a modified base mainly on their sense strand](../../01-genetic-codes/005-sense-strand-dna-mark/conjecture.md)
- [11. Some *Bacteroides* with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites](../../01-genetic-codes/011-dna-modification-in-bacteroides/conjecture.md)
- [255. Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA](../../01-genetic-codes/255-modified-cytosine-in-gut-phages/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). DNA methylation in *Naegleria* amoebae may target gapped palindromes that span about one helical turn (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/119

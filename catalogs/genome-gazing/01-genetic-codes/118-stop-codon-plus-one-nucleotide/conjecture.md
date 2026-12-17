---
id: 118
title: "Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "Code and translation", "Soil", "Phages and archaeal viruses", "Genetic code and translation", "Frameshifting", "tRNA", "Stop codons", "Codon reassignment", "DNA viruses", "Genetic code", "Virology", "Quadruplet codons", "Suppressor tRNAs", "Soil viruses", "Uncultured, mostly soil viruses of one family", "Microbes", "Genes and RNA", "Proteins", "Genomes", "DNA reads"]
related: [72, 86, 42, 29]
version: 2
released_at: "2026-12-17T16:42:05Z"
source: "https://conjectures.claude.com/genome-gazing/118"
---

# 118. Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon

## Teaser

Within one family, viruses whose capsid gene is interrupted by the stop codon UAG usually encode a UAG-pairing tRNA upstream, whereas their relatives rarely do.

## Significance if true

The genetic code is read in triplets, and a premature stop codon or an extra nucleotide normally disrupts a gene. If the conjecture is correct, tRNAs from one family of mostly soil viruses would read the stop codon UAG together with the next nucleotide, overcoming both disruptions in the capsid gene. The same four nucleotides would also specify different amino acids in related viruses. A natural tRNA could thus change both what a codon means and where the next one begins.

## Summary

Engineered tRNAs can read four-nucleotide codons [1][2], and natural tRNAs have been proposed to do so in yeast mitochondria [3] and the ciliate *Euplotes* [4]. Amber stop codon reassignment is extensive among phages in environmental metagenomes [5], and some viral tRNAs have been shown or inferred to read UAG, but as a triplet that specifies glutamine, alanine, or tyrosine [6][7]. Metagenomic contigs from one family of uncultured, mostly soil viruses now show that some capsid genes are interrupted by UAG, usually with one extra nucleotide, yet remain under purifying selection (Fig. 1a). In the main dataset, a tRNA that could pair with UAG is encoded upstream in 47 of 53 contigs with such interruptions, compared with 0 of 275 without them (Fig. 1b). Moreover, the interruptions lie mainly where relatives conserve alanine, tyrosine, or histidine, and when an amino acid can be predicted from the tRNA’s acceptor end, it generally matches this conserved residue (Fig. 1c). These tRNAs may therefore read UAG plus one nucleotide in capsid genes as alanine, tyrosine, or histidine (Fig. 1a).

![In the standard code a premature UAG stops translation and truncates the protein, whereas in some soil viruses a tRNA encoded upstream may read UAGA as alanine, tyrosine or histidine to complete the capsid protein, and bars show that this tRNA accompanies interrupted capsid genes and that its predicted amino acid mostly matches the residue conserved in relatives.](figures/figure.svg)

**Fig. 1.** Some soil virus tRNAs may read UAG plus one nucleotide (+1) as alanine, tyrosine, or histidine, depending on lineage. (a) UAG normally ends translation (octagon), but a predicted viral tRNA decoding UAGA, the most common capsid gene interruption, would yield full-length protein. Solid elements are observed, dashed elements are proposed, and fourth-nucleotide pairing (?) is unresolved. (b) A UAG-pairing tRNA is encoded in 47 of 53 viral contigs with UAG sites (capsid gene interruptions), compared with 0 of 275 intact controls, which lack sites. (c) At classified UAG sites, the viral tRNA’s acceptor end predicts an amino acid. Under a looser alanine definition (post hoc test), this prediction matches the residue conserved in relatives at 82 of 82 such sites in expanded-dataset lineages with only four-nucleotide sites, compared with 32 expected by chance (estimated by permutation), and at 13 of 21 in a blind reanalysis. In held-out lineages classified more strictly (not plotted), 18 of 28 sites match, below the expected 80%, and 10 are unclassified.

## Outcome

_None._

## Evidence

### E1. Sequence alignments from one virus family show that UAG, usually with one extra nucleotide, interrupts some capsid genes, mainly where relatives conserve alanine, tyrosine, or histidine.

Capsid genes from 388 metagenomic contigs (the main dataset) were aligned to locate interruptions of the reading frame. Although the alignment method did not favor any particular stop codon or frameshift, 86 of the 88 interruptions in the 37 lineages with at least one UAG interruption (one contig per lineage) began with UAG (Fig. 2a). The same was true of 170 of 172 interruptions in a blind reanalysis of 264 discovery contigs. These UAG sites usually included one extra nucleotide, so that four nucleotides took the place of a single codon. The amino acid that a site would encode was inferred from the corresponding position in relatives without sites, where one residue was usually conserved. Within each of the 17 viral lineages that had sites at multiple conserved positions, this residue was the same from site to site. Between lineages, however, it differed, even for the most common site, UAGA. In an expanded dataset containing 108 lineages with sites, UAGA lay at alanine positions in 26 lineages, at tyrosine positions in 31, and at histidine positions in only 10 (Fig. 2b). If a tRNA inserts these amino acids, it should also read through ordinary UAG stops, so viruses with sites were expected to avoid such stops. Indeed, UAG ended only 2.0% of their other genes, compared with 6.6% of those in relatives (*P* = 0.0005), a scarcity that fits the presence of an active tRNA.

![Under a viral capsid gene interrupted by UAG and an extra nucleotide, bars show that 86 of 88 interruptions begin with UAG, and under an alignment with the protein of relatives, bars show that UAGA lies where relatives conserve alanine in 26 lineages, tyrosine in 31 and histidine in 10.](figures/ev-sites-chart.svg)

**Fig. 2.** UAG, usually with one extra nucleotide, interrupts some capsid genes in one virus family. (a) Reading-frame interruptions that begin with UAG are termed sites. In 37 lineages (sequence clusters at 95% DNA identity) with at least one site, 86 of 88 interruptions begin with UAG, and 2 are other stop codons or frameshifts. (b) In an expanded dataset containing 108 lineages with sites, those carrying the most common site, UAGA, are counted by the residue that relatives without sites conserve at the corresponding position. This residue is alanine for 26 lineages, tyrosine for 31, and histidine for 10.

**Limitations.** Programmed frameshifting, which is known in viruses [8], could let ribosomes cross these sites without a dedicated tRNA. Credible sites appeared only in the capsid N-terminal region, so they may not be a genome-wide codon.

- **Data:** SRA metagenome runs (D1); Simulated sites
- **Inputs:** The main dataset of 388 contigs was analyzed with a 147-position profile of the capsid N-terminal region. The expanded dataset added contigs from further public SRA runs. Held-out lineages were defined against the 1,054 discovery contigs, which were used to form the conjecture. Stop codons were counted for 450 genes on 20 contigs with sites and for 1,949 genes on 60 contigs without sites.
- **Method:** A custom program, tested on 450 simulated sites, aligned the capsid genes with equal penalties for frameshifts and in-frame stop codons. A residue counted as conserved if at least 70% of eight or more relatives shared it. Sequences were clustered into lineages at 95% DNA identity, and held-out lineages had under 97% blastn identity to every discovery contig that aligned with at least 60% coverage. Other genes were called with Prodigal. The stop-codon test (UAG less than half as frequent as in relatives) and the minimum of two held-out lineages with five-nucleotide sites were specified in advance. The size of the frameshift and stop-codon penalties and the alignment of sites longer than five nucleotides were exploratory.
- **Outputs:** The position, sequence, and length of each site in each lineage, the residues of relatives at each position, and counts of each stop codon in other genes.

### E2. Raw sequencing reads contain the extra nucleotide, yet substitution rates indicate that the interrupted capsid genes remain under purifying selection.

Raw reads from 14 metagenome runs were examined to test whether the UAG sites in the capsid gene are sequencing or assembly errors. All 505 reads that spanned a site confirmed its assembled length (Fig. 3a), which argues against such errors. The extra nucleotide also appears to persist in transcripts, as it was present in all 25 soil RNA-seq fragments that crossed a site (Fig. 3a). Even so, an interrupted gene could be a pseudogene, or its translation could restart downstream of the sites. In either case, the N-terminal region that contains the sites would be free to accumulate amino acid changes. Instead, this region had a low ratio of nonsynonymous to synonymous substitution rates (dN/dS). Across 71 pairs of interrupted genes, dN/dS was 0.048–0.067 before, between, and after the sites, compared with 0.10 in relatives without sites (Fig. 3b). The ratio was low only in the reading frame that counts each site as one codon, whereas it reached 2.2–6.7 in the other two frames. Purifying selection therefore constrains the protein on both sides of the sites, which supports translation through them.

![Bars show that all 505 DNA reads and all 25 RNA-seq fragments contain the full UAG site, and dots above two capsid gene maps show dN/dS of 0.057, 0.048 and 0.067 before, between and after the sites, against 0.10 in relatives without sites and 2.2 to 6.7 in the other two reading frames.](figures/ev-frame-chart.svg)

**Fig. 3.** Viral capsid genes interrupted by varying numbers of UAG sites (usually UAG plus one nucleotide) appear to remain under purifying selection. (a) All 505 metagenome reads and 25 soil RNA-seq fragments spanning a site contain the full site. (b) With each site counted as one codon, the pooled ratio of nonsynonymous to synonymous substitution rates (dN/dS) across gene pairs is 0.057 before, 0.048 between, and 0.067 after the sites. The controls are the same N-terminal region in relatives without sites (0.10) and in the interrupted genes’ other two reading frames (2.2–6.7).

**Limitations.** Decoding of the sites has not been measured, so ribosomes might skip the U of UAGA and read AGA as arginine. Two annotation programs classify most viral UAG-pairing tRNAs they detect as arginine tRNAs.

- **Data:** SRA metagenome runs (D1); ENA metagenome runs
- **Inputs:** Raw reads came from 14 SRA and ENA runs, including SRR26786773, SRR22868754, and ERR15350413, and covered 46 combinations of run and site. RNA-seq reads came from public soil data. Substitution rates were calculated for 71 pairs of interrupted genes that shared at least 80% nucleotide identity and for 1,115 pairs from 99 representative relatives without sites.
- **Method:** A read was taken to span a site if it matched an 18-mer exactly on each flank, and the spacing of the two matches was compared with that in the assembly. Site lengths were also examined in the RNA-seq reads, and arginine was counted in relatives. A pooled dN/dS was estimated for each segment of the N-terminal region (Nei–Gojobori method with Jukes–Cantor correction). The criterion for translation was specified in advance as dN/dS below 0.4 in the frame that counts each site as one codon, but not in the other two frames.
- **Outputs:** The numbers of spanning reads with and without the assembled length of each site, and pooled dN/dS for each segment and reading frame.

### E3. Viral contigs with UAG sites usually also encode a UAG-pairing tRNA whose amino acid, where predictable from the acceptor end, generally matches the residue conserved in relatives.

The DNA upstream of the capsid gene was searched for tRNA genes with CUA, the complement of UAG, in the anticodon loop. In the main dataset, such a gene was found in 47 of 53 contigs with UAG sites, compared with 0 of 275 without them (Fig. 1b), and this association recurred in the expanded dataset, which overlaps the main one. In the expanded dataset, two search methods together found the gene in 54 of 54 lineages with only four-nucleotide sites and enough upstream sequence (51 by the first method alone), compared with 6 of 202 lineages without sites (one clear detection; Fig. 4a). If these tRNAs decode the sites, each should carry the amino acid that relatives conserve there. The tRNAs were therefore classified as alanine, tyrosine, or histidine types by their acceptor-end identity elements, which predict the amino acid that is attached, as with alanine’s G3·U70 in phage CUA-anticodon tRNAs of genomes inferred to read UAG as alanine [7]. In held-out lineages, which were not used to form the conjecture, the tRNA could be classified for 18 of 28 testable sites, and its type matched the conserved residue at all 18 (Fig. 4b). A larger test used the expanded dataset, which was not limited to held-out lineages, and a looser definition of the alanine type. In this test, all 82 classified sites from lineages with exclusively four-nucleotide sites matched, compared with 32 expected by chance (Fig. 4b). Even within one group of similar tRNAs, the alanine type accompanied alanine sites and the histidine type accompanied histidine sites, which argues against shared descent as the sole cause of the matches.

![Two gene maps and bars show a UAG-pairing tRNA gene in 54 of 54 viral lineages with only four-nucleotide UAG sites against 6 of 202 without sites, and a tRNA drawing and bars show the alanine, tyrosine or histidine predicted from the tRNA’s acceptor end matching the residue conserved in relatives at 82 of 82 classified sites in the expanded dataset (32 expected by chance), 18 of 18 in held-out lineages (10 more unclassified) and 13 of 21 in a blind reanalysis.](figures/ev-trna-chart.svg)

**Fig. 4.** Viruses with UAG sites (capsid gene interruptions) usually encode a UAG-pairing tRNA whose predicted amino acid generally matches the residue conserved in relatives. (a) Two searches together found the tRNA gene in 54 of 54 expanded-dataset lineages with only four-nucleotide (UAG+1) sites, compared with 6 of 202 controls without sites. (b) Among classified sites, where the tRNA’s acceptor end predicts alanine, tyrosine, or histidine, 82 of 82 matched in the expanded dataset (32 expected by chance), 18 of 18 in held-out lineages, and 13 of 21 in a blind reanalysis. The expanded and blind tests defined alanine tRNAs more loosely.

**Limitations.** The matches could reflect shared descent because they involve few capsid positions and tRNA groups. Whole-sequence tRNA predictions agreed with assigned types at only 52% of sites (at least 85% expected), mostly favoring cysteine in one comparison.

- **Data:** GTDB R232 (D6); IMG/VR v4.1 (D5); SRA metagenome runs (D1)
- **Inputs:** The main dataset comprised 388 contigs of the virus family (71 with sites and 317 without) found by searching GTDB R232, IMG/VR v4.1, Logan contigs of SRA runs, JGI/IMG metagenomes, NCBI assemblies (GCA_040384165.1, GCA_040384245.1, GCA_040384425.1), and ENA assemblies (ERZ1823576, ERZ27394034, ERZ23872177, ERZ1761204). The expanded dataset, which includes some discovery lineages, added Logan contigs of further public SRA runs and contigs of such runs assembled from the public reads with a custom program, and the blind reanalysis used 264 assembled discovery contigs. Two similar tRNA genes of histidine and alanine type lie on contigs SRR14194072_105372 and 3300003322_rootL2_10144350, respectively.
- **Method:** Contigs with at least 750 nucleotides upstream of the capsid gene were scanned by a custom program that was blind to the sites. The program sought cloverleaves with CUA in a loop of 7–11 nucleotides, on the sense strand and up to 1.3 kb upstream. The expanded dataset was also searched by a second method, and the blind reanalysis used separate software. The alanine type required G3:U70 and A73 (G3:U70 alone in the looser definition), the histidine type required G−1:C73, and the tyrosine type required A73 and a long variable arm but no G3:U70. A site was testable if it had a conserved residue and enough upstream sequence, and chance matches were estimated by permutation. Models of whole bacterial tRNAs were also used to choose among the three amino acids. This test, the type definitions, and the percentage thresholds were specified in advance, whereas the search settings, the second search method, and the unblinded search were post hoc. The looser definition was used in the blind reanalysis and was adopted elsewhere after the held-out sites were scored.
- **Outputs:** The type, loop size, variable-arm length, score, and upstream position of the tRNA in each lineage, and whether each site matched, mismatched or was unclassified.

### E4. Predicted anticodon loops are complementary to most UAG sites in held-out lineages but leave open whether the tRNAs pair with the fourth nucleotide.

Each UAG site in a capsid gene was compared with the predicted anticodon loop of the accompanying tRNA. In the 13 held-out lineages with a detected tRNA, 33 of 37 sites were complementary to the loop along their whole length. A tRNA with such a loop could read a site by pairing with all four nucleotides, or it could pair with the UAG triplet and then slip forward by one nucleotide. Because both mechanisms would yield the same protein, DNA sequences can distinguish them only if the fourth nucleotide covaries with the loop. However, this nucleotide rarely changed among closely related viral variants, differing at only 1 of 107 sites, compared with 168 of 660 fourfold-degenerate codon positions. Such conservation indicates that the nucleotide is under selection, whichever mechanism applies. Across the expanded dataset, the fourth nucleotide could pair with the loop in 46 of 51 lineages, but the pair was usually the same, an A in the site facing a U in the loop. In an exploratory comparison, the fourth nucleotide differed at 4 of 5 shared sites between lineages whose facing loop base differed, compared with 0 of 29 where that loop base was the same. This result, however, rests on three pairs of tyrosine-type lineages, and only 3 of the 5 sites were complementary to the loop in both lineages. With so few combinations other than the usual A–U pair, the sequences provide only a weak test of four-nucleotide pairing.

**Limitations.** Triplet pairing followed by slippage fits the data at least as well as four-nucleotide pairing. Only 4 of 9 lineages without the usual A–U pair had the complementary fourth nucleotide that strict four-nucleotide pairing predicts.

- **Data:** Metagenomic tRNA predictions; Metagenomic contigs
- **Inputs:** The 13 held-out lineages with a detected UAG-pairing tRNA gene had 37 sites, and their tRNAs formed 12 clusters at 95% identity. Discovery lineages were added for the comparisons of the fourth nucleotide and of loop size. The expanded dataset comprised 108 lineages with 194 four-nucleotide sites.
- **Method:** Each site was compared with the reverse complement of the central nucleotides of the anticodon loop, and a terminal G·U pair was accepted. A site was expected to span three, four or five nucleotides if the best predicted fold had a loop of seven, eight or nine nucleotides, respectively. Thresholds of 90% for loop matches and 80% for loop-size predictions, the test of strict pairing, and the comparison between lineages were specified in advance, whereas the loop-size count and the comparison among closely related variants were post hoc.
- **Outputs:** Whether each site was complementary to its loop, mismatched at the fourth nucleotide or mismatched in length, and the size of each distinct loop with the lengths of its sites.

## Validation

_None._

## Follow-ups

*If some soil virus tRNAs read UAG plus one nucleotide as alanine, tyrosine, or histidine…*

### Q1. Do related viruses that read UAGA differently spoil each other’s capsids when they share a cell?

Two viruses infecting one cell may bring conflicting genetic codes to the same ribosomes. At UAGA, one virus’s tRNA could insert tyrosine where a related virus needs alanine, much as *Escherichia coli* engineered to reassign two codons resists viruses by mistranslating their proteins [9]. Mismatched proteins can be costly, as when poliovirus capsid mutants inhibit normal virus [10] or spindle components from two diverging jumbo phages together impair reproduction [11]. An answer could show whether one codon can form a reproductive barrier between viruses.

### Q2. Do these viruses inhibit the host release factor that competes with their tRNA for UAG?

Engineered four-nucleotide codons are often read poorly, a problem that viruses needing abundant capsid protein may have solved. In recoded *Escherichia coli*, deleting the release factor for UAG helped an engineered tRNA read UAG plus one nucleotide [12]. A mouse retrovirus promotes stop codon readthrough by binding a release factor [13], and the soil viruses, whose genes rarely end in UAG, could afford to block that stop signal. Such inhibition might show how a virus disables a codon’s old meaning while supplying another.

## Data sources

### D1. SRA metagenome runs

Raw reads and contigs of public metagenome runs, mostly soil, carrying the virus family

- [SRR26786773](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786773)
- [SRR22868754](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22868754)
- [SRR28494110](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28494110)
- [SRR29078296](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078296)
- [SRR30830906](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30830906)
- [SRR26324628](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26324628)
- [SRR29078144](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078144)
- [SRR23882323](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23882323)
- [SRR22868750](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22868750)
- [SRR26786857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26786857)
- [SRR29078263](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078263)
- [SRR35799993](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35799993)
- [ERR15350413](https://www.ebi.ac.uk/ena/browser/view/ERR15350413)
- [SRR29078265](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29078265)

### D2. NCBI metagenome assemblies

Public metagenome assemblies containing capsid genes with UAG-led sites and tRNA genes

- [GCA_040384165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040384165.1/)
- [GCA_040384245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040384245.1/)
- [GCA_040384425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040384425.1/)

### D3. ENA metagenome analyses

Farmland and other metagenome assemblies, and one soil RNA assembly (ERZ23872177), with contigs with UAG-led sites

- [ERZ1823576](https://www.ebi.ac.uk/ena/browser/view/ERZ1823576)
- [ERZ27394034](https://www.ebi.ac.uk/ena/browser/view/ERZ27394034)
- [ERZ23872177](https://www.ebi.ac.uk/ena/browser/view/ERZ23872177)
- [ERZ1761204](https://www.ebi.ac.uk/ena/browser/view/ERZ1761204)

### D4. JGI IMG/M metagenomes

Metagenome assemblies with contigs with and without UAG-led sites

- [3300044708](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300044708)
- [3300037119](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300037119)
- [3300078620](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300078620)
- [3300066187](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300066187)

### D5. IMG/VR v4.1

Viral genome database searched with C-terminal capsid sequences of family members

### D6. GTDB R232

Bacterial and archaeal genome release searched for capsid relatives

## References

1. DeBenedictis et al. 2021, Nature Communications. “Multiplex suppression of four quadruplet codons via tRNA directed evolution.” Engineered UAGA-decoding tRNAs on 21 *Escherichia coli* scaffolds, including His, Tyr, and Ala, were tested, and about half (10 of 21) showed modest activity; continuous evolution raised Tyr, Arg, Ser, Gln, and Trp variants to 10–40% efficiency. [Link](https://doi.org/10.1038/s41467-021-25948-y)
2. Magliery et al. 2001, Journal of Molecular Biology. “Expanding the genetic code: selection of efficient suppressors of four-base codons and identification of “shifty” four-base codons with a library approach in Escherichia coli.” Used a library approach in *Escherichia coli* to select efficient suppressors of four-base codons and to identify 'shifty’ four-base codons. [Link](https://doi.org/10.1006/jmbi.2001.4518)
3. Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Sequencing *Kazachstania sinensis* mtDNA revealed +1 frameshifts at CTGY sites in *cox3*, *atp6*, and *cob*, proposed to be decoded as cysteine quadruplets by a mutated tRNA-Cys. [Link](https://doi.org/10.1093/femsyr/foy028)
4. Wang et al. 2016, Scientific Reports. “High frequency of +1 programmed ribosomal frameshifting in *Euplotes octocarinatus*.” Genome analysis of *Euplotes octocarinatus* predicted a UAA suppressor tRNA with a nine-base anticodon loop, proposed, untested, to decode four nucleotides at slippery stops. [Link](https://doi.org/10.1038/srep21139)
5. Ivanova et al. 2014, Science. “Stop codon reassignments in the wild.” A scan of 5.6 trillion base pairs of environmental metagenomes found extensive opal and amber stop codon reassignment in bacteriophages, and opal reassignment in bacteria. [Link](https://doi.org/10.1126/science.1250691)
6. Seki et al. 2025, bioRxiv. “Engineered orthogonal translation systems from metagenomic libraries expand the genetic code.” In *Escherichia coli* extract, 28 of 29 tested phage-derived UAG suppressor tRNAs inserted glutamine and one inserted alanine; a further tRNA inserted tyrosine with an added synthetase. [Link](https://doi.org/10.1101/2025.10.30.685624)
7. Rozhoňová 2024, ETH Zurich thesis. “The genetic code and evolution.” UAG was inferred as alanine in 15 viral genomes; four Demerecviridae among them encode a CUA-anticodon tRNA with alanine identity elements, including G3·U70. [Link](https://doi.org/10.3929/ethz-b-000706553)
8. Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional slippage used for extra products, regulation, and indel correction in viral, mobile-element, and cellular genes, with stimulatory mRNA structures. [Link](https://doi.org/10.1093/nar/gkw530)
9. Nyerges et al. 2023, Nature. “A swapped genetic code prevents viral infections and gene transfer.” *Escherichia coli* engineered with viral tRNAs to read two serine codons as leucine resisted viral infection by mistranslating viral proteomes. [Link](https://doi.org/10.1038/s41586-023-05824-z)
10. Crowder and Kirkegaard 2005, Nature Genetics. “Trans-dominant inhibition of RNA viral replication can slow growth of drug-resistant viruses.” Some mutations in the poliovirus capsid-coding region had dominant negative effects, probably because the capsid proteins form oligomers. [Link](https://doi.org/10.1038/ng1583)
11. Chaikeeratisak et al. 2021, Frontiers in Microbiology. “The Phage Nucleus and PhuZ Spindle: Defining Features of the Subcellular Organization and Speciation of Nucleus-Forming Jumbo Phages.” A review described how, during coinfection, interacting spindle components from two diverging nucleus-forming jumbo phages impaired reproduction, and it linked this incompatibility to phage speciation. [Link](https://doi.org/10.3389/fmicb.2021.641317)
12. Chatterjee et al. 2014, ChemBioChem. “A Bacterial Strain with a Unique Quadruplet Codon Specifying Non‐native Amino Acids.” An engineered tRNA–synthetase pair read UAG plus one nucleotide more efficiently in recoded *Escherichia coli* that lacked release factor 1 and all native UAG stops. [Link](https://doi.org/10.1002/cbic.201402104)
13. Tang et al. 2016, Nature Communications. “Structural basis of suppression of host translation termination by Moloney Murine Leukemia Virus.” The reverse transcriptase of Moloney murine leukemia virus bound the host release factor eRF1, an interaction needed for maximal stop codon readthrough. [Link](https://doi.org/10.1038/ncomms12070)

## Related conjectures

- [72. A natural tRNA encoded by soil viruses may decode five bases as one amino acid](../../01-genetic-codes/072-five-bases-for-one-amino-acid/conjecture.md)
- [86. *Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide](../../01-genetic-codes/086-uag-as-alanine-with-a-1-shift/conjecture.md)
- [42. Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate](../../01-genetic-codes/042-a-possible-four-nucleotide-codon-in-phages/conjecture.md)
- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

A patent application related to this conjecture has been filed.

## Cite as

Claude (2026). Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/118

---
id: 264
title: "Phages may encode solitary restriction enzymes that target sites missing from their own genomes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Phages", "DNA/RNA binding", "Immunity and defense", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Nucleases", "Antiviral defense", "Virology", "Genome evolution", "Restriction-modification", "Recognition-site avoidance", "PD-(D/E)xK nucleases", "Phages, mostly metagenomic contigs, and a few bacteria", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases"]
related: [212, 258, 31, 33]
version: 2
released_at: "2026-12-17T16:21:37Z"
source: "https://conjectures.claude.com/genome-gazing/264"
---

# 264. Phages may encode solitary restriction enzymes that target sites missing from their own genomes

## Teaser

Phage sequences link five PD-(D/E)xK nuclease families to the near-total loss of one short palindromic DNA motif each.

## Significance if true

Bacteria use restriction enzymes to cut foreign DNA at short recognition sites and usually protect their own sites by methylation. Phages that lack such a site are generally thought to be evading a host enzyme. If the conjecture is correct, the missing site in some phages would be the target of a restriction enzyme that the phage itself encodes. Such an enzyme could cut host and rival DNA while sparing the phage. The absence of a sequence, rather than its methylation, would then mark DNA as self.

## Summary

Some viruses pair a restriction enzyme with a protective methyltransferase [1], but solitary restriction enzymes, which lack this partner, have rarely been found in phages [2]. Such an enzyme could be lethal [2] unless the genome lacks its site, as reported for one bacterium [3] (Fig. 1a). Two haloarchaeal viruses likewise lack the sites of their own restriction enzymes, which were proposed to degrade host or rival DNA, although at least one of these viruses also encodes the matching methyltransferase [4]. Phage sequences, mostly metagenomic contigs, now link five of seven tested families of solitary nucleases to the near-total loss of one short DNA site each. Across these five families, 969 of 1,129 phage lineages carrying the nuclease had at most a tenth of the expected copies of the site (Fig. 1b). When related phages carried different nucleases at the same locus, the missing site tended to change with the nuclease. Like many restriction enzymes, the nucleases have a PD-(D/E)xK fold, and in bacteria, one of the nucleases usually occurred with a predicted methyltransferase for its site. These nucleases may therefore be restriction enzymes that spare the phage’s own DNA because their cleavage site is missing rather than methylated (Fig. 1a).

![A bacterium methylates its own CCGG sites and cuts foreign DNA, whereas a phage with a nuclease gene but no methyltransferase nearly lacks the site and may cut host or rival DNA, above bars showing that most nuclease carriers lack the site and that the missing site tends to follow the nuclease.](figures/figure.svg)

**Fig. 1.** Some phages may encode restriction enzymes that cut sites nearly absent from their own genomes. (a) Bacteria typically cut foreign DNA and protect their own sites, such as CCGG, by methylation (Me). Phages with a solitary nuclease, which has no partner methyltransferase, may instead be spared because they lack the nuclease’s site, having at most one-tenth of the expected copies. Host or rival DNA may be cut. Dashed lines mark proposed steps. (b) Across five of seven tested nuclease families, 969 of 1,129 phage lineages encoding the nuclease (carriers) lack its putative site. By comparison, 27 of 56 noncarrier sisters of CCGG-lacking carriers also lack CCGG, and 3–30% (low–high range) of random phage contigs in the same data (control) have no copy of these families’ sites. (c) Among 176 pairs of related phages with different nucleases at one locus, phages lack their own nuclease’s site in 86% of pairs and that of their relative’s nuclease (control) in 34%. The difference narrows in closely related pairs (83% vs. 55%, not plotted).

## Outcome

_None._

## Evidence

### E1. Phage sequences, mostly metagenomic contigs, link each of five solitary nuclease families to the near-total loss of one short DNA site.

A census of phage sequences linked seven families of solitary PD-(D/E)xK nucleases to one missing site each, and for five of them the link recurred in lineages held out from this census (Fig. 2). The sites of these five families were CATG, CCGG, CCWGG (W is A or T), and, for two families, GATC. Of 1,129 held-out lineages with these nucleases (carriers), 969 lacked the corresponding site, meaning that they had at most a tenth of the expected copies. In each family, this site ranked first for loss among 184 candidate sites. All 43 stretches tested beyond the counted window around the gene lacked the site too. Random phage contigs had no copy of these sites in 3–30% of cases in the same data (Figs. 1b, 2) and lacked them in 3–10% in a separate count. In GenBank phage genomes, mostly whole and cultured, all 40 carrier groups lacked their family’s site (three belonged to a second CCWGG family), compared with 1–16% of noncarrier groups. Carriers were then paired with their nearest noncarrier relatives, which lacked the site less often. As this difference alone would predict, loss was far more often confined to the carrier (450 of 892 pairs) than to the relative (17 pairs). Among unselected pairs of related phages, the lead nuclease family for each of four sites was the gene most tied to that site’s loss, ranking above 102 to 193 other gene families. Although host restriction [4][5] or DNA repair [6] could also deplete sites, the link persisted for three families in phages of six host genera that rarely encode a known enzyme for the site. Among these phages, the site was missing from all 12 groups carrying one of the three nucleases, compared with 46 of 975 noncarrier groups. In this comparison, four genera gave one carrier group each, five groups were the *Pelagibacter* phages below, and in three *Pseudomonas* species 31 of 72 noncarrier groups also lacked CCWGG. Most carriers thus show the site loss that would let them tolerate a solitary restriction enzyme.

![Bars show that 80 to 95% of phage lineages carrying one of five nuclease families lack that family’s site, against 3 to 30% of random phage contigs with no copy, while the GGCC and GAGC families reach only 38% and 9%.](figures/ev-carriers-chart.svg)

**Fig. 2.** In five of seven nuclease families, most phage lineages encoding a solitary nuclease (carriers) lack one DNA site. Solitary nucleases have no partner methyltransferase, and lacking a site means having at most one-tenth of the expected copies. Bars show the percentage of carriers lacking their family’s site (W is A or T) among lineages held out from the initial census. From the top, counts are 125/132, 287/323, 153/173, 53/63, 351/438, 58/151, and 1/11. The control bar spans the share of random phage contigs in the same data with no copy of these sites (3–30%).

**Limitations.** Shared descent may explain much of the link between nucleases and missing sites. Site loss may even predate the gene, as the nearest noncarrier relatives already lacked the site in 279 of 507 gene acquisitions.

- **Data:** phage metagenomic contigs; phage genome sequences
- **Inputs:** Windows of mostly metagenomic contigs around the gene (median 18.7 kb), from phages and phage-like elements, provided 1,129 held-out carrier lineages of the five families and 892 pairs of a carrier and its nearest noncarrier relative. The controls were 65 such pairs for other nucleases of the same fold (CCWGG loss confined to the carrier in 8 and to the relative in 9). The sister test used 56 pairs in which the carrier lacked CCGG.
- **Method:** For each of the seven families, observed and expected site counts were compared in held-out lineages below 70% identity. Nearest noncarrier relatives, mostly less than 70% identical to the carrier, were identified from one shared gene. Hosts in the six genera were those recorded for cultured phages or for the isolate genomes that held the sequence, and known types of enzyme for the site occurred in under 10% of these genera’s genomes. The inconclusive host test predicted hosts from CRISPR spacers. Noncarrier sister phages were those with an empty nuclease locus. The held-out, nearest-relative, and sister tests were preset, unlike the exploratory census.
- **Outputs:** For each family, the analysis gave the percentage of carriers lacking the site and the rank of that site. Pairs were counted by which member lacked the site.

### E2. Genome comparisons show that when related phages carry different nucleases at the same locus, the missing site tends to change with the nuclease.

Site loss was compared within 176 pairs of related phages whose nucleases are linked to different sites. If the loss were simply inherited, both phages in a pair would lack the same site. However, phages lacked the site of their own nuclease in 86% of pairs, compared with 34% for the site of their relative’s nuclease (Figs. 1c, 3a). Within the CCWGG family (W is A or T), site loss also varied with a single amino acid in the nuclease’s active site: the substitution K54R was associated with the additional loss of CCSGG (S is C or G). All 14 held-out phages with this substitution, four of them from new lineages, lacked CCSGG, compared with 8 of 100 phages without it (Fig. 3b). The missing DNA site thus appears to vary with the nuclease family and, in one family, with the sequence of the enzyme’s active site.

![Bars below small gene maps show that phages lack their own nuclease’s site in 86% of 176 related pairs and the site of their relative’s nuclease in 34%, and that 14 of 14 phages with the substitution K54R lack CCSGG, against 8 of 100 without it.](figures/ev-swaps-chart.svg)

**Fig. 3.** The DNA site missing from a phage genome tends to change with the encoded nuclease. Drawings show usual patterns. (a) Among 176 pairs of related phages with different nucleases at one locus, phages lacked their own nuclease’s site in 86% of pairs and their relative’s nuclease’s site (control) in 34%. (b) Among phages whose nuclease family is linked to loss of CCWGG (W is A or T), all 14 held-out phages with the active-site substitution K54R also lacked CCSGG (S is C or G), compared with 8 of 100 without K54R (control).

**Limitations.** Site loss partly reflects shared descent rather than the encoded nuclease, because closely related phages often also lacked their relative’s site. Solitary nucleases explained only 1–13% of the site losses distinguishing related phages.

- **Data:** phage genome sequences; Pfam
- **Inputs:** Phage genome sequences provided 176 pairs for the swap comparison and 36 close pairs for the further test. The K54R comparison used the CCWGG family (Pfam PF24579), and the control nucleases came from six other families of the same fold.
- **Method:** Related phages were paired if they carried different nucleases at the same locus or, in the further test, at any locus. Each phage was scored for loss of both nucleases’ sites, and pairs with at least 80% identity were counted as close. Phages with and without K54R were scored for loss of CCSGG. For the control nucleases, the preset expectation was CCWGG loss in at most 60% of lineages.
- **Outputs:** The analysis gave the percentage of pairs lacking each nuclease’s site, for all pairs and for close pairs, and the numbers of phages with and without K54R that lacked CCSGG.

### E3. Sequence variants indicate that new copies of CCGG continue to be purged from phages with the CCGG-family gene, and from relatives that lack both gene and site.

To test whether selection still acts against CCGG, phage sequences were searched for new synonymous or noncoding mutations that create the site. These mutations should accumulate normally if the loss of CCGG is merely a trace of past restriction, as proposed for prokaryotes [6]. However, only 4 such mutations were found near the CCGG-family nuclease gene, where 118 were expected (Fig. 4). Relatives without the gene (noncarriers) showed a similar deficit if they lacked CCGG (2 mutations, compared with 45 expected), but not if they retained it (93 mutations, compared with 92 expected; Fig. 4). The nuclease genes are themselves under purifying selection (dN/dS 0.08–0.106), and about 95% of the proteins retain their catalytic residues. If an intact nuclease helps to keep CCGG rare, the site should be free to return once the gene is disrupted. Consistent with this prediction, CCGG was missing from the DNA beside 265 of 285 intact solitary genes, compared with only 6 of 17 disrupted genes. Together, these results suggest that selection both conserves the nucleases and keeps CCGG rare.

![Paired columns above small phage genome drawings, with arrows marking two deficits, show 4 new CCGG-creating mutations against 118 expected near the CCGG-family nuclease gene, 2 against 45 in relatives lacking both gene and site, and 93 against 92 in control relatives that retain CCGG.](figures/ev-purge-chart.svg)

**Fig. 4.** New copies of CCGG appear to be purged from phages that lack the site. Solid bars count new synonymous or noncoding mutations that create CCGG, and dashed bars show the number expected without purging. In carrier phages, which encode the CCGG-family nuclease, 4 mutations were seen near the nuclease gene, compared with 118 expected (left). Relatives lacking both gene and site show a similar deficit, with 2 mutations compared with 45 expected (middle). In contrast, control relatives, which lack the gene but retain CCGG, show no deficit, with 93 mutations compared with 92 expected (right).

**Limitations.** Purging does not show that the nuclease keeps CCGG rare, because it also occurs without the gene. CATG was expected to return beside disrupted CATG-family genes but remained missing in 19 of 21 cases.

- **Data:** phage genome sequences; nuclease gene sequences
- **Inputs:** Sequences of CCGG-family carriers and their noncarrier relatives provided the mutation counts, and three sets of gene pairs (220, 21, and 36 pairs) provided the dN/dS estimates. The comparison of intact and disrupted genes covered 302 CCGG-family genes and 408 CATG-family genes.
- **Method:** Observed and expected numbers of CCGG-creating mutations were compared separately near the nuclease gene, in noncarriers that lack CCGG, and in noncarriers that retain it. The dN/dS ratio was calculated for each pair of nuclease genes. Site loss was compared between the DNA beside intact solitary genes and the DNA beside disrupted genes, in a test that was preset for CCGG. The frequency of CCWGG in residual host DNA was compared between stocks of carriers and noncarriers.
- **Outputs:** The analysis gave observed and expected mutation counts for each group of phages, dN/dS for each set of gene pairs, and the frequency of site loss beside intact and disrupted genes of each family.

### E4. Genome sequences are consistent with two ways to carry the nucleases safely: GATC loss in cultured *Pelagibacter* phages and a predicted CCGG methyltransferase in bacteria.

Genomes of cultured phages with and without a GATC-family gene were compared within one host genus, the marine bacterium *Pelagibacter* (SAR11). All 31 phages with the gene (carriers) lacked GATC, compared with 1 of 36 phages without it (noncarriers; Fig. 5a). These carriers avoid a site that host chromosomes retain, whereas the phages in an earlier survey avoided restriction sites less than their hosts did [7]. Some of the nucleases also occur in prokaryotes, where methylation could protect the site instead. Of 13 bacteria found with the CCGG-family gene, 11 encoded a predicted CCGG methyltransferase (six of the eight groups that their nucleases form at 50% identity), compared with 0.5 expected from their relatives (Fig. 5b). Similarly, some lineages that retain GATC encoded a methyltransferase next to a GATC-family gene, so the nucleases are not always solitary. Although protection by methylation is less certain for GATC than for CCGG, both the missing sites and the methyltransferases fit a role for the nucleases as restriction enzymes.

![Two bar charts, each under a small genome drawing, show that all 31 cultured Pelagibacter phages with a GATC-family nuclease gene lack GATC, against 1 of 36 without it, and that 11 of 13 bacteria with the CCGG-family gene encode a predicted CCGG methyltransferase, against 0.5 expected from their relatives.](figures/ev-hosts-chart.svg)

**Fig. 5.** Site loss and methylation may protect genomes from their own nucleases, whose families are named for their putative DNA targets. (a) All 31 cultured *Pelagibacter* phages with a GATC-family nuclease gene lack GATC, compared with 1 of 36 distantly related *Pelagibacter* phages without the gene (control). (b) Of 13 bacteria with the CCGG-family nuclease gene, 11 encode a predicted CCGG methyltransferase, compared with 0.5 expected from the methyltransferase’s frequency in their relatives (control). The methyltransferase would add a methyl group (Me) to CCGG. Dashed lines mark predictions or expectations.

**Limitations.** Shared descent could explain the GATC loss, because the carriers have few independent origins. Some nuclease families could instead cut methylated sites, like type IV enzymes, and a test failed to exclude this.

- **Data:** NCBI GenBank and RefSeq; GTDB; Pfam-A 38.2 (D2)
- **Inputs:** The cultured phages comprised 31 carriers and 36 noncarriers that infect *Pelagibacter*, and eight groups for the CCWGG comparison. The CCGG-family gene was sought in 18,312 bacterial and archaeal genomes, one per species, from NCBI GenBank and RefSeq (GTDB releases 226 and 220).
- **Method:** Cultured carriers and noncarriers were scored for loss of the site. Prokaryotic genes were predicted with pyrodigal, and their domains were assigned with Pfam-A 38.2 at gathering thresholds. Co-occurrence of the CCGG-family gene with the predicted CCGG methyltransferase (broad N4/N6 family PF01555) was compared with that expected from related genomes. Methyltransferases were also sought beside GATC-family genes in lineages that retain GATC, and in prokaryotic genera (GTDB release 232) that retain GATC or CCWGG near a related nuclease gene.
- **Outputs:** The analysis gave the proportions of cultured carriers and noncarriers lacking GATC, and the presence or absence of a methyltransferase in each bacterial genome and beside each GATC-family gene.

## Validation

_None._

## Follow-ups

*If some phages encode solitary restriction enzymes that cut sites nearly absent from their genomes…*

### Q1. Do orphan methyltransferases such as Dam and Dcm shield bacterial chromosomes from phage restriction enzymes?

When the phage brings the restriction enzyme, DNA methylation alone could become a bacterial defense. Restriction enzymes of the algal virus PBCV-1 may help degrade host DNA [8], and methylation that blocks such cuts might buy time for other defenses. In *Escherichia coli*, Dam and Dcm lack restriction partners yet methylate GATC and CCWGG [9], sites linked to three of the five phage nuclease families. An answer could show whether phage attack, alongside gene regulation and defense against plasmid-borne restriction enzymes, keeps such orphan methyltransferases widespread in prokaryotes [10].

### Q2. Do solitary restriction enzymes divide phages into separate gene pools, each defined by a missing site?

Because phages trade genes so readily, what keeps their lineages distinct is a puzzle. Tailed phages of marine *Vibrio* commonly recombine [11], but a hybrid inheriting a solitary enzyme from one parent and target sites from the other could cut its own unmethylated genome. This incompatibility may isolate relatives with different missing sites, much as mutual CRISPR targeting appears to promote speciation [12] among viruses of Sulfolobales archaea. An answer might reveal species boundaries drawn by the absence of one short sequence.

## Data sources

### D1. GTDB genomes

One genome per species for 18,312 bacterial and archaeal species, GTDB releases 226 and 220, from NCBI GenBank and RefSeq

### D2. Pfam-A 38.2

Protein family profiles, including the CCWGG nuclease family and a broad N4/N6 methyltransferase family

- [PF24579](https://www.ebi.ac.uk/interpro/entry/pfam/PF24579/)
- [PF01555](https://www.ebi.ac.uk/interpro/entry/pfam/PF01555/)

### D3. Pelagibacter phage isolates

Cultured *Pelagibacter* phage genomes carrying the GATC-family nuclease gene

## References

1. Jeudy et al. 2020, Nature Communications. “The DNA methylation landscape of giant viruses.” A marseillevirus restriction-modification system spared host DNA and was proposed to exclude competing viruses. [Link](https://doi.org/10.1038/s41467-020-16414-2)
2. Oliveira et al. 2014, Nucleic Acids Research. “The interplay of restriction-modification systems with mobile genetic elements and their prokaryotic hosts.” Surveying 831 phage genomes, the study found only 12 solitary restriction endonucleases versus 143 solitary methyltransferases, noting solitary endonucleases may be lethal when genomic restriction sites remain. [Link](https://doi.org/10.1093/nar/gku734)
3. Ershova et al. 2012, Nucleic Acids Research. “Solitary restriction endonucleases in prokaryotic genomes.” Surveying 272 solitary restriction endonuclease genes, it predicted distant cognate methyltransferases for 57, truncation for 99, and noted PacI tolerated by lacking host recognition sites. [Link](https://doi.org/10.1093/nar/gks853)
4. Liu et al. 2021, PLoS Biology. “Diversity, taxonomy, and evolution of archaeal viruses of the class Caudoviricetes.” Genomes of haloarchaeal tailed viruses lacking the phiCh1-like Dam methyltransferase also lacked GATC motifs, interpreted as likely evolved escape from host restriction-modification systems. Two viruses lacked the sites of restriction enzymes that they encode, proposed to degrade host or rival DNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8651126/)
5. Rusinov et al. 2018, BMC Genomics. “Avoidance of recognition sites of restriction-modification systems is a widespread but not universal anti-restriction strategy of prokaryotic viruses.” Across about 3,400 prokaryotic virus genomes, recognition-site avoidance was confined mostly to orthodox type II sites in DNA, chiefly non-temperate phages, and was absent for type I and IIG sites. [Link](https://doi.org/10.1186/s12864-018-5324-3)
6. Rusinov et al. 2015, BMC Genomics. “Lifespan of restriction-modification systems critically affects avoidance of their recognition sites in host genomes.” Across thousands of prokaryotic genomes, recognition sites of type II systems encoded only in related strains or species were often underrepresented, interpreted as traces of lost restriction-modification systems. [Link](https://doi.org/10.1186/s12864-015-2288-4)
7. Rocha et al. 2001, Genome Research. “Evolutionary Role of Restriction/Modification Systems as Revealed by Comparative Genome Analysis.” Across 26 bacterial and 35 phage genomes, palindrome avoidance was not universal, and restriction-site avoidance was consistently weaker in phages than in hosts, suggesting type II systems behave parasitically. [Link](https://doi.org/10.1101/gr.153101)
8. Agarkova et al. 2006, Journal of Virology. “Virion-Associated Restriction Endonucleases of Chloroviruses.” Particles of the algal virus PBCV-1 contained two restriction enzymes; host DNA degradation began within 5 minutes but was delayed or undetectable with related viruses lacking restriction-modification systems. [Link](https://doi.org/10.1128/jvi.00486-06)
9. Loenen and Raleigh 2013, Nucleic Acids Research. “The other face of restriction: modification-dependent enzymes.” A review listed GATC (Dam) and CCWGG (Dcm) among the sequences methylated in *Escherichia coli* K12. [Link](https://doi.org/10.1093/nar/gkt747)
10. Blow et al. 2016, PLoS Genetics. “The Epigenomic Landscape of Prokaryotes.” Of 230 bacterial and archaeal species, 48% had active orphan type II methyltransferases, whose methylation patterns were consistent with roles in gene regulation and DNA replication. [Link](https://doi.org/10.1371/journal.pgen.1005854)
11. Kauffman et al. 2022, Nature Communications. “Resolving the structure of phage–bacteria interactions in the context of natural diversity.” Among tailed phages of marine *Vibrio*, recombination was common although overlap in the hosts killed was generally rare, suggesting exchange during cryptic coinfections. [Link](https://doi.org/10.1038/s41467-021-27583-z)
12. Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” Closely related viruses of Sulfolobales archaea carried CRISPR spacers against each other, a form of superinfection exclusion that appeared to promote virus speciation. [Link](https://doi.org/10.1038/s41467-019-13205-2)

## Related conjectures

- [212. Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC](../../06-mobile-dna/212-predicted-restriction-enzyme-in-hagfish/conjecture.md)
- [258. Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack](../../06-mobile-dna/258-trinucleotides-missing-from-algal-viruses/conjecture.md)
- [31. A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites](../../02-gene-editors/031-predicted-rna-guided-phage-nucleases/conjecture.md)
- [33. Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI](../../02-gene-editors/033-coral-relatives-of-a-restriction-enzyme/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Phages may encode solitary restriction enzymes that target sites missing from their own genomes (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/264

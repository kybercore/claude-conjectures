---
id: 260
title: "Some group II introns of Loki-type Asgard archaea may self-splice after a noncanonical 3′-terminal guanosine"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Archaea", "RNA processing", "Mobile elements", "Splicing and RNA processing", "Mobile genetic elements", "Introns and inteins", "Retroelements", "Ribozymes", "Eukaryote origins", "Evolutionary biology", "RNA biology", "group II introns", "Asgard archaea", "twintron", "Uncultured Loki-type Asgard archaea (Lokiarchaeia)", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Protein databases"]
related: [187, 69, 138, 143]
version: 1
released_at: "2026-12-17T16:21:34Z"
source: "https://conjectures.claude.com/genome-gazing/260"
---

# 260. Some group II introns of Loki-type Asgard archaea may self-splice after a noncanonical 3′-terminal guanosine

## Teaser

Group II introns usually end in C or U, yet DNA reads show that 17 inserted copies of one intron clade end in G.

## Significance if true

Group II introns are mobile elements that insert into DNA and splice themselves out of RNA. Their last nucleotide, usually C or U, helps to set the splice site by forming a base pair within the intron. Loki-type Asgard archaea are close relatives of eukaryotes. If the conjecture is correct, some of these introns in those archaea would splice after a final G that cannot form this pair. Natural group II introns would thus have more than one way to mark where they end.

## Summary

Group II introns are already known in Asgard archaea [1], where different intron clades have been linked to different host lineages [2]. Asgard genome assemblies now reveal 54 copies of one clade, all assigned to Loki-type hosts. Nearly all copies end in G, which often follows the canonical intron ending, AC or AU. For one family in the clade, DNA reads cover 17 insertion sites both with and without the intron, and every intron-free read lacks the G, which is therefore part of these insertions. The nucleotide after the G, in turn, behaves like the start of the exon, covarying with an exon-binding site in the intron. Unlike a canonical last nucleotide, the G is not predicted to form the terminal base pair, although the nucleotide before the G usually can. Some copies of this possibly Loki-specific clade may thus self-splice after the G (Fig. 1a), with the terminal pair absent or moved one nucleotide inward.

![A canonical group II intron splices after a paired last C or U, whereas a Loki-type intron may splice after a final G that does not fit its partner base, above bar charts showing that the G lies inside the insertions scored and that the next base covaries with the exon-binding site.](figures/figure.svg)

**Fig. 1.** Some group II introns of Loki-type Asgard archaea may self-splice after a final G. (a) The last base of a canonical intron pairs with an internal partner, and this terminal pair marks the splice site. The Loki-type G (ending 53 of 54 clade copies), often following AC or AU, is not predicted to form this pair, which may be absent or moved inward. Horizontal arrows denote self-splicing. Dashes mark proposed, unobserved pairing and splicing. (b) Comparison with intron-free DNA reads of the same sites places the G inside 17 of 17 insertions from one intron family. The base after a canonical intron (control) lies inside only 2 of 30 insertions. (c) The intron’s exon-binding site normally pairs with the downstream exon’s first base. Among related introns differing at the first base after the G, the exon-binding site covaries in 25 of 33 intron pairs (76%), although in none of the five most similar. The same proportion averages 5% for the next 39 bases (control).

## Outcome

_None._

## Evidence

### E1. DNA reads show that 17 insertions of one intron clade end in G, and intron–exon covariation is consistent with splicing after this G.

Of the 54 clade copies in Asgard assemblies, 53 have G in the last position. In 41 copies, mostly from two bins of one project, the G follows the canonical intron ending, AC or AU [3][4], and so could belong to the host (elsewhere, the G follows this ending in about half of copies or fewer). However, at 17 sites sequenced both with and without the intron, all of about 536 intron-free reads lacked the G (Figs. 1b, 2a). Intron-free homologs of the target DNA, mostly from other loci, likewise placed the G inside 9 of 10 insertions (the tenth insertion ended in T; Fig. 2a). At 28 of 30 control sites with canonical introns, by contrast, the nucleotide after the intron belonged to the host (Figs. 1b, 2a). If the G also ends the intron RNA, the next nucleotide should begin the exon and pair with the intron’s exon-binding site 3 (EBS3). Indeed, EBS3 had changed to match in 25 of 33 pairs of related introns that differed at this nucleotide, although it had done so in none of the five most similar pairs (Figs. 1c, 2b). For the next 39 positions, tested in the same way, this proportion averaged only 5% (Figs. 1c, 2b). An intron’s last nucleotide, in turn, normally marks the splice site by pairing with a partner termed γ [5][6]. This terminal pair is predicted in all 58 introns of the clade’s sister group, but γ cannot pair with the G in any of the 73 clade copies examined. In 69 of these copies, γ can instead pair with the nucleotide before the G, although 51 of these pairs would be G·U wobble pairs. By comparison, two mutant *Bacillus* introns that are also predicted to lack the usual pair still partly use their normal splice sites in vitro [6][7]. Some clade copies may thus splice after the G, with the terminal pair absent or moved one nucleotide inward.

![Under two small drawings, bars show the G inside 17 of 17 and 9 of 10 clade insertions, against an extra base at no more than 2 of 30 control sites, and exon-binding site 3 (EBS3) changing to match the first base after the G in 25 of 33 intron pairs (none of the five most similar), against an average of 5% at the next 39 bases.](figures/ev-ends-chart.svg)

**Fig. 2.** Seventeen insertions of one Asgard intron clade end in G, and covariation is consistent with splicing after this G. (a) Insertions include this G at 100% of sites compared with intron-free reads (one intron family) and at 90% of sites compared with intron-free target homologs (the remaining insertion has T there). Control insertions of canonical introns include an extra base at up to 7% of sites. (b) Exon-binding site 3 (EBS3) changed to match in 76% of related intron pairs differing immediately after the G, but in none of the five most similar pairs. For the next 39 bases, tested likewise as a control, the proportion averaged 5%.

**Limitations.** DNA reads and predicted base pairing do not establish splicing, which remains unobserved. The clade’s 144 putative RNA reads showed no excision, while junctions that can signal excision appeared in better-sampled canonical relatives.

- **Data:** Public Asgard assemblies (D1); Target DNA homologs
- **Inputs:** DNA reads from shore-sediment enrichments (SRP516939, 17 sites). The 54 clade copies in Asgard assemblies, with intron-free homologs of the target DNA at 10 sites. As comparators, 30 control sites of canonical introns in the same assemblies and an AC-ending Loki-type intron lineage outside the clade (GCA_004524535.1). For a second homolog comparison, 43 insertions, with homologs at 14–15 sites. For EBS3, 33 pairs of related introns and 74 G-ending copies. For γ, 73 clade copies and 58 introns of the sister group. For excision, 144 reads at intron ends from a scan of 54 RNA-seq runs, and a wider scan of about 6,400 runs.
- **Method:** The 3′ boundary of each copy was placed with a sequence profile that stops two nucleotides before the end and so does not require a G. The boundary was also scored with the Rfam model of group II introns. Insertions were compared with intron-free reads from the same sites and with intron-free homologs of the target, which was usually a repeat or another intron. Base pairing was inferred from sequence, and RNA reads were scanned for junctions between the intron’s end and its start. Criteria were specified in advance for excision (five distinct junctions in two runs) and for the test of covariation at γ (four independent groups of non-G copies). Three analyses were exploratory: the comparison with intron-free reads, which was not planned; the placement of γ, which was chosen by inspection; and the second homolog comparison, whose matching threshold (28 of 32 nucleotides) was set post hoc.
- **Outputs:** Nucleotides at the 3′ boundary of each copy. Presence of the G at each intron-free site. First downstream host nucleotide at each control site.

### E2. Genome assemblies of Asgard archaea contain 54 copies of this mostly G-ending clade, all assigned to Loki-type hosts.

To determine its host range, the clade was sought in 1,265 public Asgard assemblies, about 490 of which are Loki-type. It occurred in 21 assemblies, all in the Loki-type order *Sigyniarchaeales*, and was not found in other Asgard lineages. Because the hosts are uncultured, they are identified most firmly where a long contig links the intron to many host genes. Four copies have such support: a complete copy and a short 3′ fragment lie on a 3.7-Mb Loki-type contig, and two copies with disrupted reverse transcriptase genes lie on a 4.36-Mb Loki-type scaffold. At least two of the 54 copies lie inside other group II introns, forming twintrons like those already known in archaea [8][9] and bacteria [10]. Wider searches for hosts covered 1,105 recent Asgard assemblies, most of them outside the first set, and 519,439 recent bacterial and archaeal genomes. Among these, every host of the clade that could be classified by its ribosomal proteins again belonged to *Sigyniarchaeales*. A profile search of representative genomes in the Genome Taxonomy Database (GTDB R232) likewise supported restriction of the clade to Loki-type hosts.

**Limitations.** The restriction to Loki-type hosts could partly reflect genome binning, which often misassigns mobile elements. The clade has few independent occurrences, with 32 of its 54 copies in two bins from one project.

- **Data:** Public Asgard assemblies (D1); Newer prokaryote genomes (D5); GTDB release R232 (D3)
- **Inputs:** 1,265 public Asgard assemblies available by about February 2026, including GCA_021498095.1 (4.36-Mb scaffold of two contigs), GCA_041305945.1 (3.7-Mb contig), and GCA_964525635.1 (twintrons). A second set of 1,105 Asgard assemblies released from September 12, 2025, to October 26, 2026 (823 outside the first set). A set of 519,439 bacterial and archaeal genomes released from September 4, 2025, to December 2, 2026 (at most 20 per named species). The 199,923 representative genomes of GTDB R232.
- **Method:** Assemblies were scanned with a custom program, and the recent Asgard assemblies were searched with intron proteins and a profile of the 3′ end. Hosts were assigned from bins and from the long scaffold and contig. All predicted genes of the GTDB R232 representatives were searched with a profile of 10 complete clade members.
- **Outputs:** Number of copies in each assembly. Assigned host of each copy and whether it is nested within another intron.

### E3. Phylogenies of the intron-encoded reverse transcriptase separate this Asgard clade from the bacterial introns examined, with one possible exception.

Because archaea can acquire group II introns from bacteria, as inferred for *Methanosarcina* [9], bacterial members of the clade were sought in two reverse transcriptase trees. The first tree, built with proteins from the Genome Taxonomy Database (GTDB R232), recovered the clade with 100% bootstrap support and did not place any bacterial sequence inside it. The second, which added metagenome proteins, placed a single bacterial candidate inside the clade, from a 2.1-kb contig in a *Deltaproteobacteria* bin (GCA_019306345.1). In a search for relatives outside the clade, the best-scoring bacterial intron protein in GTDB R232 was only 47% identical to a complete clade protein. Newer genomes gave slightly closer matches (49–51% identity), but these matches included incomplete proteins and one that is likely misbinned. Apart from the 2.1-kb contig, the clade therefore does not appear to have close bacterial relatives in the genomes searched.

**Limitations.** The clade could extend beyond Loki-type archaea, because most of its metagenome proteins lack a named host. The bacterial candidate inside the clade, from a 2.1-kb contig, could be truly bacterial or misbinned Loki-type DNA.

- **Data:** GTDB release R232 (D3); Newer prokaryote genomes (D5); Metagenome protein database
- **Inputs:** Reverse transcriptase sequences of the clade, and reference sequences from 11 species for the established intron classes [11]. Bacterial genomes of GTDB R232, newer bacterial and archaeal genomes released since R232, and a metagenome protein database.
- **Method:** Two phylogenetic trees were built from the clade’s reverse transcriptases and related GTDB R232 proteins, one with metagenome proteins added. The nearest bacterial intron proteins were sought using single proteins and a profile of 10 complete clade members as queries, and matches were compared by amino acid identity. The newer genomes and the metagenome database were also searched. The test for published proteins inside the clade was specified in advance, as was the first test of contigs that encode clade proteins from the metagenome database (20 contigs required). The second, which matched the DNA flanking the intron to Loki-type archaea, was exploratory.
- **Outputs:** Position of each bacterial sequence relative to the clade. Identity of the nearest bacterial intron protein in each genome set. Number of distinct clade proteins in the metagenome database.

## Validation

_None._

## Follow-ups

*If some group II introns of Loki-type Asgard archaea self-splice after a terminal G…*

### Q1. Does the terminal G pair with the start of the intron, as in the spliceosome?

Spliceosomal introns typically end in G, unlike their probable group II ancestors, and how that ending arose is unclear. In the yeast spliceosome, the final AG pairs with the intron’s start and branch point [12], which are joined in a lariat. The equivalent junction helps position the 3′ end [13] of an excised group II intron and might hold the conserved Loki-type G, which is not predicted to form the canonical terminal pair. An answer could show whether spliceosome-like recognition of a terminal G can evolve in a self-splicing RNA.

### Q2. Can a mobile intron gain a terminal G by capturing the next exon’s first base?

Errors in splicing normally vanish with the transcript, but introns that spread by copying their excised RNA could inherit those errors. A *Bacillus anthracis* intron sometimes splices four nucleotides past its usual end [6], and mammalian L1 retrotransposons can carry downstream sequence to new sites [14]. The Loki-type G often follows a canonical intron ending, as if an ancestor spliced one base too far and, when it moved, kept that base. Such capture could explain how a whole intron lineage acquires a new boundary.

## Data sources

### D1. Public Asgard assemblies

1,265 public Asgard archaea assemblies, to about Feb 2026, searched for the intron clade

### D2. Long Loki-type contigs

Two Loki-type assemblies carrying clade copies on a 4.36-Mb scaffold (two contigs) and a 3.7-Mb contig

- [GCA_021498095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021498095.1/)
- [GCA_041305945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041305945.1/)

### D3. GTDB release R232

199,923 bacterial and archaeal representative genomes searched for relatives of the intron protein

### D4. Newer Asgard assemblies

1,105 Asgard assemblies released Sep 12, 2025, to Oct 26, 2026

### D5. Newer prokaryote genomes

519,439 bacterial and archaeal genomes released Sep 4, 2025, to Dec 2, 2026

## References

1. Vosseberg et al. 2023, Molecular Biology and Evolution. “Integrating Phylogenetics With Intron Positions Illuminates the Origin of the Complex Spliceosome.” Group II introns of ML, D, E, CL2A, and a separate CL IEP type were detected in Asgard archaeal genomes, suggesting possible presence in eukaryotes’ archaeal ancestor. [Link](https://doi.org/10.1093/molbev/msad011)
2. Mattick et al. 2024, bioRxiv. “Group II Introns in Archaeal Genomes and the Evolutionary Origin of Eukaryotic Spliceosomal Introns.” Functional group II intron maturases were documented in genomes of several Asgard archaea, including Heimdallarchaeales, *Lokiarchaeia*, *Thorarchaeia*, and Njordarchaeales. [Link](https://doi.org/10.1101/2024.12.10.627823)
3. Zimmerly & Semper 2015, Mobile DNA. “Evolution of group II introns.” Reviewed group II intron evolution, noting most introns end in a 3′ AY boundary and that only classes CL, D, and E occur in archaebacteria. [Link](https://doi.org/10.1186/s13100-015-0037-5)
4. Abebe et al. 2013, Mobile DNA. “A pipeline of programs for collecting and analyzing group II intron retroelement sequences from GenBank.” Group II intron 3′ boundaries shared a short general consensus AY (Y = C or U), too short alone to define boundaries unambiguously. [Link](https://doi.org/10.1186/1759-8753-4-28)
5. Jacquier & Michel 1990, Journal of Molecular Biology. “Base-pairing interactions involving the 5′ and 3′-terminal nucleotides of group II self-splicing introns.” Identified base-pairing interactions involving the 5′- and 3′-terminal nucleotides of group II self-splicing introns. [Link](https://doi.org/10.1016/s0022-2836%2805%2980206-2)
6. Robart et al. 2004, RNA. “Principles of 3′ splice site selection and alternative splicing for an unusual group II intron from *Bacillus anthracis*.” A *Bacillus anthracis* intron spliced one nucleotide past its expected 3′ site, with both 3′ pairings restored there. Site choice was flexible but contingent on these pairings. [Link](https://doi.org/10.1261/rna.5246804)
7. Stabell et al. 2007, Nucleic Acids Research. “Group II intron in *Bacillus cereus* has an unusual 3′ extension and splices 56 nucleotides downstream of the predicted site.” A *Bacillus cereus* group II intron mutated at its 3′ splice site spliced there in vitro in 55% of events, either without the usual 3′ pairings or through non-canonical interactions. [Link](https://doi.org/10.1093/nar/gkm031)
8. Dai & Zimmerly 2003, RNA. “ORF-less and reverse-transcriptase-encoding group II introns in archaebacteria, with a pattern of homing into related group II intron ORFs.” Found 21 group II introns, seven ORF-less, in *Methanosarcina acetivorans*, the first archaeal retroelements, forming nested clusters of up to four introns inserted into other intron ORFs. [Link](https://doi.org/10.1261/rna.2126203)
9. Rest & Mindell 2003, Molecular Biology and Evolution. “Retroids in Archaea: Phylogeny and Lateral Origins.” Characterized 13 retrointrons, including three twintrons, at seven *Methanosarcina acetivorans* loci, plus four in *M. mazei*, inferred to derive by lateral transfer from Bacteria. [Link](https://doi.org/10.1093/molbev/msg135)
10. Pfreundt & Hess 2015, Scientific Reports. “Sequential splicing of a group II twintron in the marine cyanobacterium *Trichodesmium*.” A 5,400-nt group II twintron interrupting a conserved *Trichodesmium erythraeum* protein-coding gene spliced sequentially in vivo, the inner intron first, excising as a true circle. [Link](https://doi.org/10.1038/srep16829)
11. Simon et al. 2008, RNA. “Group II introns in Eubacteria and Archaea: ORF-less introns and new varieties.” An updated compilation of 234 eubacterial and archaeal group II introns identified one new phylogenetic class, several specialized lineages, and few ORF-less introns. [Link](https://doi.org/10.1261/rna.1056108)
12. Wilkinson et al. 2017, Science. “Postcatalytic spliceosome structure reveals mechanism of 3′–splice site selection.” A yeast spliceosome structure showed that the intron’s final AG was recognized through non-Watson–Crick pairing with the 5′ splice site and the branch-point adenosine. [Link](https://doi.org/10.1126/science.aar3729)
13. Costa et al. 2016, Science. “Crystal structures of a group II intron lariat primed for reverse splicing.” Crystal structures of an excised group II intron showed that its lariat branch organized active-site contacts positioning the intron’s 3′ end for reverse splicing. [Link](https://doi.org/10.1126/science.aaf9258)
14. Buzdin 2003, Nucleic Acids Research. “The human genome contains many types of chimeric retrogenes generated through in vivo RNA recombination.” A study of chimeric retrogenes in the human genome noted that L1 retrotransposons can carry their 3′ flanking regions to new genomic loci. [Link](https://doi.org/10.1093/nar/gkg496)

## Related conjectures

- [187. A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites](../../03-splicing/187-intron-may-join-distant-exons/conjecture.md)
- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)
- [138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome](../../06-mobile-dna/138-candidate-intron-in-viral-rna/conjecture.md)
- [143. Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription](../../03-splicing/143-permuted-5s-rrna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some group II introns of Loki-type Asgard archaea may self-splice after a noncanonical 3′-terminal guanosine (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/260

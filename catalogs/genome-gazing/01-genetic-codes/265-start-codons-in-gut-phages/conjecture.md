---
id: 265
title: "Some gut phages may encode an initiator tRNA that starts translation at the arginine codon AGG"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "Code and translation", "Gut", "Phages and archaeal viruses", "Genetic code and translation", "tRNA", "Codon reassignment", "Translation", "Phage genomics", "start codons", "genetic code", "Gut phages, mostly of Lachnospiraceae", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Protein databases"]
related: [191, 29, 72, 193]
version: 1
released_at: "2026-12-17T16:21:36Z"
source: "https://conjectures.claude.com/genome-gazing/265"
---

# 265. Some gut phages may encode an initiator tRNA that starts translation at the arginine codon AGG

## Teaser

Among cataloged human gut phages with three or more predicted AGG start codons, nearly all encode an initiator-like tRNA(CCU), and most have *Lachnospiraceae* hosts.

## Significance if true

In bacteria, a dedicated initiator tRNA begins each protein, usually at the codon AUG, and other tRNAs then elongate the chain. Phages can also encode tRNAs, most of which are thought to assist elongation. If the conjecture is correct, a tRNA found in some gut phages would act as a second initiator, recognizing AGG. This codon normally specifies arginine, but it would also mark where certain phage proteins begin. A virus could thus add a start codon to its host’s genetic code.

## Summary

AGG is at best a very weak start codon in *Escherichia coli* [1]. However, initiator tRNAs with engineered anticodons can start translation at codons other than AUG [2][3][4], including AGG in yeast [5]. A survey of cataloged human gut phage genomes now links predicted AGG starts to a natural tRNA that has the complementary anticodon, CCU, and an acceptor-stem mismatch typical of bacterial initiators (Fig. 1a). This initiator-like tRNA(CCU) was encoded by 134 of the 136 near-complete genomes with three or more predicted AGG starts, but by only 99 of the 52,444 with none (Fig. 1b). In separate alignments of phage genes with predicted AGG starts, the counterparts in close relatives without the tRNA usually had a standard start codon. Some gut phages, mostly those of *Lachnospiraceae* bacteria, may thus use this tRNA to start proteins at AGG.

![A bacterial initiator tRNA starts a protein at AUG and an ordinary tRNA(CCU) reads an internal AGG as arginine, while a phage tRNA with the initiator’s mismatch and the same CCU anticodon may start a protein at AGG, and bars show that cataloged gut phages with three or more predicted AGG starts nearly always encode this tRNA and that multiple such starts are rare with the ordinary form.](figures/figure.svg)

**Fig. 1.** Some gut phages encode a tRNA that may start translation at the arginine codon AGG. (a) In bacteria, the initiator tRNA has an acceptor-stem mismatch and starts proteins, usually at AUG, whereas ordinary tRNA(CCU) lacks the mismatch and reads AGG as arginine. The phage initiator-like tRNA(CCU) (predicted fold) combines the mismatch with the arginine anticodon 5′-CCU-3′. Dashes mark proposed initiation, and the question mark denotes the unknown first residue. (b) Among cataloged human gut phage genomes, initiator-like tRNA(CCU) is encoded by 134 of 136 with three or more predicted AGG starts, but by only 99 of 52,444 with none (control). (c) In the IMG/VR virus database, two or more predicted AGG starts occur in 206 of 353 species-level virus groups with initiator-like tRNA(CCU), but in only 4 of 2,030 with ordinary tRNA(CCU) (control). Both associations could reflect shared descent.

## Outcome

_None._

## Evidence

### E1. Cataloged human gut phage genomes with three or more predicted AGG start codons nearly always encode an otherwise rare, initiator-like tRNA(CCU).

Among 55,444 near-complete phage genomes, 136 had three or more genes predicted to start at an AGG codon downstream of a Shine–Dalgarno motif. Most of these phages (107) had an assigned *Lachnospiraceae* host. Although the starts were predicted without reference to tRNAs, 134 of the 136 genomes encoded a tRNA(CCU) with the acceptor-stem mismatch of bacterial initiators. By contrast, this tRNA occurred in only 99 of the 52,444 genomes without a predicted AGG start (Fig. 2). A tRNA(CCU) could simply support elongation, because phage tRNAs tend to match codons that are common in the phage but rare in its host [6]. However, an ordinary tRNA(CCU), which lacks the mismatch, rarely accompanied multiple predicted AGG starts in the IMG/VR virus database. Only 4 of 2,030 species-level virus groups with the ordinary form had two or more such starts, whereas 206 of 353 groups with the initiator-like form did (Fig. 1c). In this database, predicted AGG starts are thus concentrated in viruses whose tRNA combines the CCU anticodon with an initiator-like acceptor stem.

![Bars beside small gene maps show the initiator-like tRNA(CCU) in 99 of 52,444 cataloged gut phage genomes with no predicted AGG start, 59% of those with two or more and 134 of 136 with three or more, next to a tRNA cloverleaf with an acceptor-stem mismatch whose anticodon faces a predicted AGG start.](figures/ev-virusgroups-chart.svg)

**Fig. 2.** Cataloged human gut phage genomes with three or more predicted AGG start codons nearly always encode an initiator-like tRNA(CCU). Bars show that this tRNA occurs in 0.2% of control genomes, which have no predicted AGG start (99 of 52,444), 59% of genomes with two or more such starts, and 98.5% of those with three or more (134 of 136). The second group includes the third. The tRNA (upper right) combines an anticodon complementary to AGG with the acceptor-stem mismatch of bacterial initiator tRNAs. Dashed lines mark predictions. The association between the tRNA and predicted AGG starts could reflect shared descent.

**Limitations.** The tRNA and AGG starts could simply have been inherited together. Outside the catalog, only 21 of 42 genomes with three or more predicted AGG starts encoded the tRNA, although mispredictions are common at this cutoff.

- **Data:** UHGV (D5); IMG/VR (D4)
- **Inputs:** The Unified Human Gut Virome catalog (UHGV) provided 55,444 near-complete phage genomes under 100 kb, one per species. IMG/VR provided species-level virus groups with the initiator-like tRNA(CCU), other initiator-like tRNAs, or an ordinary tRNA(CCU).
- **Method:** All catalog genomes were scanned for a tRNA(CCU) with bases 1 and 72 mismatched, and a looser search of the remaining genomes rich in predicted AGG starts supplied ten of the 134 genomes with the tRNA and three or more such starts. IMG/VR groups were classified by tRNA type and anticodon. The permutation test shuffled CCU, CGU, and CUU anticodons among groups defined by the phage terminase. The IMG/VR search, the permutation test and the three tests of start codon changes were specified in advance, whereas the comparisons in the catalog and between IMG/VR classes were exploratory.
- **Outputs:** The tRNA class and the number of predicted AGG starts were recorded for each catalog genome. Each IMG/VR group was scored for the presence of two or more such starts.

### E2. Bacterial genomes contain a few related groups of prophages in which predicted start codons likewise match the anticodon of a nearby initiator-like tRNA.

A scan of bacterial genomes found 891 loci encoding an initiator-like tRNA with an anticodon other than the usual CAU. A nearby gene was counted as a match if its predicted start codon was nonstandard and complementary to this anticodon. Because relatives can share a match simply by descent, the loci were grouped into 253 lineages. With one locus drawn from each, an average of 23.5 lineages had at least one match, compared with 13.7 by chance (*P* = 0.005; Fig. 3a). No significant excess was seen at a control site four codons downstream (*P* = 0.70) or with the reversed-pairing control, which takes the anticodon sequence itself as the codon (*P* = 0.14). The overall excess of lineages with a match was 1.72-fold rather than the expected 3-fold, which left the test undecided. An excess was also seen when two or more matches per locus were required. Of the 20 loci that met this cutoff, 17 lay near prophage virion genes (Fig. 3b) and 13 were in *Lachnospiraceae*. In addition, 16 of the 20 encoded a tRNA with a CCU, CGU, or CUU anticodon, and 12 of these combined tRNA(CCU) with predicted AGG starts, as in the gut catalog.

![On a bacterial genome, a tRNA’s CCU anticodon matches the predicted AGG starts of nearby genes beside prophage virion genes, and bars show a mean of 23.5 of 253 lineages with a match against 13.7 with shuffled anticodons, short of the expected threefold, and that of 20 loci with two or more matches, 17 lie near prophage virion genes and 16, in two to five related groups, have a CCU, CGU or CUU anticodon.](figures/ev-match-chart.svg)

**Fig. 3.** In some bacterial genomes, predicted nonstandard start codons match (are complementary to) a nearby initiator-like tRNA's anticodon, as in the generic locus at top. (a) With one locus drawn per lineage (a set of related tRNA loci), an average of 23.5 of 253 lineages have a match, compared with 13.7 by chance (anticodons shuffled between lineages). This excess falls below the expected threefold, leaving the test undecided. (b) Of 20 loci with multiple matches, 17 lie near prophage virion genes. An overlapping set of 16 loci has CCU, CGU, or CUU anticodons and forms only two to five related groups.

**Limitations.** The matches could reflect shared descent or base composition rather than tRNA pairing. In further bacterial genomes and filamentous phages, anticodons predicted start codons less accurately than expected, with one phage set counting against pairing.

- **Data:** GTDB r232 representatives (D1); Rfam tRNA model (D2); Pfam virion protein families (D3)
- **Inputs:** The scan covered 143,409 of the 189,801 bacterial species representatives in GTDB r232. The loci found included tRNA(CCU) genes in *Lacrimispora defluvii* (GCF_013036995.1) and *Eisenbergiella porci* (GCF_009696275.1). Searches used the Rfam tRNA model RF00005 and 15 Pfam-A terminase, portal, or capsid families.
- **Method:** A custom program and Infernal identified tRNAs with bases 1 and 72 mismatched, the pairs G2:C71 and C3:G70, and a non-CAU anticodon. For genes called by pyrodigal within 20 kb, starts other than ATG, GTG, or TTG were predicted blind to the anticodon and required a Shine-Dalgarno motif. Loci sharing at least 20% of their genes at 30% protein identity (MMseqs2) were joined into lineages by single linkage, and lineages were merged into groups by terminase family or by any shared protein. The shuffles between and within lineages and the negative controls were specified in advance, whereas the two-match cutoff, host stratification and merged groups were exploratory. A preset requirement for a purine at tRNA position 37 was omitted post hoc. With this requirement, a scan of about 24,000 genomes missed three of four positive-control loci, and 7.7 lineages matched against 4.3 by chance (*P* = 0.054). The missed loci have U37, as do 13 of the 20 loci with two or more matches. The comparison with shuffles within families in further bacterial genomes was exploratory.
- **Outputs:** The anticodon, lineage, matching genes and nearby virion genes were recorded for each locus. Each test gave observed and chance numbers of matches and a permutation *P* value.

### E3. Alignments between related phages show that the same genes have predicted AGG starts more often in carriers of the initiator-like tRNA(CCU) than in noncarriers.

Genes chosen for their predicted AGG starts were aligned with their counterparts in close relatives that lack the initiator-like tRNA(CCU). If the host initiator were sufficient to read AGG, these noncarriers could use the same starts. However, 178 of the 224 counterparts had a standard start codon (ATG, GTG, or TTG), and only 7 had AGG (Fig. 4a). Similarly, in 16 of 62 pairs of related phages, the carrier of the tRNA had predicted AGG starts where the noncarrier had standard ones, and the reverse did not occur (Fig. 4b). These 16 pairs form six sets of virus families that share no such genes. Most are distant (14 of the 32 pairs sharing under half of their genes, 2 of the 30 closer pairs), and in 24 of the 30 closer pairs the carrier had no predicted AGG start. This bias toward carriers was not seen with an ordinary tRNA(CCU). A further comparison focused on virion genes, in which some gut phages are known to recode stop codons [7]. In Bacillota prophages, 13% of virion genes near an initiator-like CCU, CGU, or CUU tRNA lacked a standard start, compared with 2.7% of those in other prophages (both lower bounds). Predicted AGG starts in particular were enriched near tRNA(CCU). Outside gut phages, analyses of an ejection gene in environmental phages and of conjugative elements in gut spirochetes showed, in some but not all tests, signs that start codon and anticodon change together.

![Below a gene drawn with a predicted AGG start in a phage carrying the initiator-like tRNA(CCU) and a standard start in a related noncarrier, bars show a standard start in 178 of 224 aligned noncarrier genes against AGG in 7, and this pattern in 16 of 62 phage pairs against the reverse in none.](figures/ev-kin-chart.svg)

**Fig. 4.** Shared genes have predicted AGG starts more often in phages encoding the initiator-like tRNA(CCU) (carriers) than in relatives lacking it (noncarriers, the control). (a) Carrier genes with predicted AGG starts were aligned with 224 noncarrier counterparts, of which 178 have a standard start (ATG, GTG, or TTG) and 7 have AGG. The remainder are not shown. (b) In 16 of 62 pairs of related phages, the carrier has predicted AGG starts where the noncarrier has standard ones, and no pair shows the reverse. Most of these 16 pairs share under half of their genes.

**Limitations.** The link between the tRNA and predicted AGG starts could reflect shared descent. Some AGG starts may be mispredicted: they align less well than expected with relatives’ starts and mostly lack proteomic support.

- **Data:** GTDB r232 representatives (D1); IMG/VR (D4); UHGV (D5); Ejection-gene and conjugative-element records (D8)
- **Inputs:** Alignments covered 224 IMG/VR genes from close relatives lacking tRNA(CCU). Carriers and noncarriers were also compared in 62 phage pairs and eight UHGV genera. Virion genes comprised 203 near a CCU, CGU, or CUU tRNA; 1,006 from other prophages; and two sets of 50 and 24 from related phages without a detected tRNA.
- **Method:** Start codons were compared in the genes shared by related phages. Predicted AGG starts per 100 genes were averaged within and then across genera, excluding a ninth genus whose only noncarrier is a truncated contig (with it, noncarriers 0.91 against carriers 0.69). The criterion for counting this result against the conjecture was specified in advance. The comparison of virion genes was limited post hoc to Bacillota. The analyses of the ejection gene and spirochete conjugative elements were partly exploratory.
- **Outputs:** A start codon was recorded for each aligned gene and virion gene, and starts were tallied by phage pair and genus.

### E4. Predicted structures show that the tRNAs linked to nonstandard starts mostly share a further feature with initiators but rarely have the full initiator set of anticodon-stem G:C pairs.

Because the acceptor stem had been used to identify some of the tRNAs, two other features of bacterial initiators were examined. One is a purine–pyrimidine pair at positions 11 and 24 (R11:Y24), which is linked to formylation. This pair occurred at 192 of the 231 bacterial and viral loci where multiple predicted starts matched a CCU, CGU, or CUU anticodon. By contrast, it occurred in only 10 of 1,315 ordinary tRNA(CCU) genes from gut phages (Fig. 5a). The other feature, found in most initiators, is a set of three consecutive G:C pairs in the anticodon stem, although *E. coli* can grow, if less well, with the middle pair alone [8]. In gut catalog phages with multiple predicted AGG starts, none of the 242 initiator-like tRNA(CCU) genes had the full set (Fig. 5b). The 56 such genes in the catalog that had the full set were confined to *Akkermansia* phages, whose starts the predictions largely miss. However, gut phages’ own initiator-like tRNA(CAU) genes also mostly lack the full set (280 of 1,141 had it in a separate count, although 935 had G31:C39, which none of the 242 has). Overall, the R11:Y24 pair suggests initiator ancestry, but the predicted structures leave a role in initiation unresolved.

![Two bar charts, each tied to its site on a bacterial initiator tRNA cloverleaf, show the R11:Y24 pair at 192 of 231 loci linked to nonstandard starts against 10 of 1,315 ordinary tRNA(CCU) genes, and all three anticodon-stem G:C pairs in 0 of 242 tRNA(CCU) genes linked to AGG starts against 280 of 1,141 phage initiator-like tRNA(CAU) genes and 78% of conventional initiators.](figures/ev-structure-chart.svg)

**Fig. 5.** Predicted tRNA structures are compared for two bacterial initiator features, marked on the cloverleaf. (a) The purine–pyrimidine pair R11:Y24 occurs at 83% of bacterial and viral loci where multiple predicted nonstandard starts match the anticodon, versus 0.8% of ordinary gut phage tRNA(CCU) genes (control). (b) All three anticodon-stem G:C pairs occur in 0% of initiator-like tRNA(CCU) genes from gut phages with multiple predicted AGG starts, 24.5% of gut phage initiator-like tRNA(CAU) genes, and 78% of conventional CAU initiators (control). Initiator-like tRNAs have an acceptor-stem mismatch typical of initiators, but their role in initiation is untested.

**Limitations.** Predicted structure does not establish initiation, and the tRNA could instead act in elongation [9]. The ends marking a mature tRNA were enriched in RNA over DNA libraries by less than the expected tenfold.

- **Data:** GTDB r232 representatives (D1); Newer NCBI genomes (D7); IMG/VR (D4); UHGV (D5); Stool proteome and metagenomes (D6)
- **Inputs:** GTDB r232 and IMG/VR provided 231 loci with two or more matching starts. UHGV genomes of any completeness with two or more predicted AGG starts provided 242 tRNA(CCU) genes. Further searches covered 41,367 newer NCBI genomes and IMG/VR v4.1. Ribosome footprints came from three public studies of human gut samples (SRP427900, SRP235454, SRP731797). Peptides came from one stool proteome (PXD011515), with DNA of the same adults’ stools (PRJNA877821).
- **Method:** The acceptor stem, the 11:24 pair and the anticodon-stem pairs (G29:C41, G30:C40 and G31:C39) were scored in predicted cloverleaf folds. The 11:24 and anticodon-stem pairs were not used to select genes. In phages with the tRNA, 428 internal AGG codons were aligned with relatives. Ribosome footprints from the gut microbes of 37 people were searched for genes with predicted AGG starts.
- **Outputs:** The 11:24 pair was recorded for each locus, and the three anticodon-stem pairs were recorded for each tRNA gene.

## Validation

_None._

## Follow-ups

*If some gut phages use their own tRNA to start translation at AGG…*

### Q1. Do phages favor new start codons whose initiator tRNAs can still carry methionine?

A protein’s first amino acid may be harder for evolution to change than its start codon. Most tRNAs linked to predicted new starts have anticodons (CCU, CGU, CUU) that differ from methionine’s CAU only at the middle base. These tRNAs might still receive methionine, since some uncultivated Bacilli appear to read the arginine codon AGG as methionine [9], and *Escherichia coli* methionyl-tRNA synthetase weakly accepts two nonmethionine tRNAs, depending on their anticodons [10]. An answer could show whether this enzyme limits which start codons evolve.

### Q2. Does the phage tRNA escape nucleases that cut the host’s initiator, giving AGG-started genes priority?

With its own initiator tRNA, a virus could profit when its host curbs translation. VapC nucleases of enteric bacteria cut the cell’s initiator beside nucleotide 39 [11], and in *Haemophilus influenzae*, anticodon-stem base pairs are key to VapC cleavage [12]. The gut phage tRNA usually lacks that stem’s G31:C39 pair and might be spared, much as phage T5’s lysine tRNA escapes an antiviral nuclease [13]. An answer could show whether a new start codon lets phages claim idle ribosomes without restarting host translation.

## Data sources

### D1. GTDB r232 representatives

Bacterial species-representative genomes scanned for tRNA genes; loci in *Lachnospiraceae* and other hosts listed

- [GCA_045580645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045580645.1/)
- [GCA_944376495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944376495.1/)
- [GCA_963559585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963559585.1/)
- [GCF_009696275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009696275.1/)
- [GCF_013036995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013036995.1/)
- [GCF_040096615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040096615.1/)
- [GCA_050874665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050874665.1/)
- [GCA_934432595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_934432595.1/)
- [GCA_964450185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964450185.1/)
- [GCA_963558985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963558985.1/)
- [GCF_004346095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004346095.1/)
- [GCA_018713145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018713145.1/)
- [GCA_937915735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937915735.1/)
- [GCA_045531555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045531555.1/)
- [GCA_045633955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045633955.1/)
- [GCF_014287435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014287435.1/)

### D2. Rfam tRNA model

Covariance model used to confirm tRNA gene calls

- [RF00005](https://rfam.org/family/RF00005)

### D3. Pfam virion protein families

Profiles for terminase, portal, and major capsid genes near the tRNAs

- [PF03354](https://www.ebi.ac.uk/interpro/entry/pfam/PF03354/)
- [PF20441](https://www.ebi.ac.uk/interpro/entry/pfam/PF20441/)
- [PF03237](https://www.ebi.ac.uk/interpro/entry/pfam/PF03237/)
- [PF17289](https://www.ebi.ac.uk/interpro/entry/pfam/PF17289/)
- [PF04466](https://www.ebi.ac.uk/interpro/entry/pfam/PF04466/)
- [PF17288](https://www.ebi.ac.uk/interpro/entry/pfam/PF17288/)
- [PF05876](https://www.ebi.ac.uk/interpro/entry/pfam/PF05876/)
- [PF20454](https://www.ebi.ac.uk/interpro/entry/pfam/PF20454/)
- [PF04860](https://www.ebi.ac.uk/interpro/entry/pfam/PF04860/)
- [PF05133](https://www.ebi.ac.uk/interpro/entry/pfam/PF05133/)
- [PF05136](https://www.ebi.ac.uk/interpro/entry/pfam/PF05136/)
- [PF16510](https://www.ebi.ac.uk/interpro/entry/pfam/PF16510/)
- [PF05065](https://www.ebi.ac.uk/interpro/entry/pfam/PF05065/)
- [PF03864](https://www.ebi.ac.uk/interpro/entry/pfam/PF03864/)
- [PF20036](https://www.ebi.ac.uk/interpro/entry/pfam/PF20036/)

### D4. IMG/VR

Virus genomes grouped at species level and searched for tRNA(CCU) and AGG-start genes

### D5. UHGV

Unified Human Gut Virome genomes, one per virus species (Zenodo record 17402089)

### D6. Stool proteome and metagenomes

Public mass spectra (Rechenberger et al. 2019, Proteomes 7:2) and shotgun DNA of the same adults’ stools (Djukovic et al. 2022, Nature Communications, doi 10.1038/s41467-022-33313-w); one cultured carrier genome

- [PXD011515](https://www.ebi.ac.uk/pride/archive/projects/PXD011515)
- [PRJNA877821](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA877821)
- [CP048438.1](https://www.ncbi.nlm.nih.gov/nuccore/CP048438.1)

### D7. Newer NCBI genomes

Clostridia and other genomes released September 2025 to December 2026, read for tRNA features

### D8. Ejection-gene and conjugative-element records

Contigs assembled from public metagenome runs (Logan, some joined or reassembled for this work), JGI metagenome assemblies, IMG/VR v4.1 records (for example, IMGVR_UViG_3300036761_002594), and spirochete genomes

- [PRJNA691683](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA691683)
- [JAEDCY010000002.1](https://www.ncbi.nlm.nih.gov/nuccore/JAEDCY010000002.1)

## References

1. Hecht et al. 2017, Nucleic Acids Research. “Measurements of translation initiation from all 64 codons in *E. coli*.” Quantified *E. coli* translation initiation from all 64 codons with fluorescent and luciferase reporters, detecting 47 codons, with noncanonical starts at 0.007–3% of AUG levels. [Link](https://doi.org/10.1093/nar/gkx070)
2. Varshney & RajBhandary 1990, Proceedings of the National Academy of Sciences. “Initiation of protein synthesis from a termination codon.” A mutant *Escherichia coli* initiator tRNA with a CUA anticodon initiated protein synthesis from a UAG start codon, likely with glutamine, at 60–70% of AUG efficiency. [Link](https://doi.org/10.1073/pnas.87.4.1586)
3. Mayer et al. 2003, Biochemistry. “Anticodon Sequence Mutants of *Escherichia coli* Initiator tRNA: Effects of Overproduction of Aminoacyl-tRNA Synthetases, Methionyl-tRNA Formyltransferase, and Initiation Factor 2 on Activity in Initiation.” Anticodon mutants of *Escherichia coli* initiator tRNA initiated protein synthesis at non-AUG codons (UAG, CAG, GUC, AUC, UUC) with amino acids other than methionine. [Link](https://doi.org/10.1021/bi034011r)
4. Scopelliti et al. 2025, bioRxiv. “Defining bottlenecks and physiological impact of an orthogonal translation initiation system.” An engineered initiator tRNA with an AAC anticodon initiated only at GUU codons, improved by valyl-tRNA synthetase and formyltransferase overexpression, which perturbed host tRNAs and proteome. [Link](https://doi.org/10.64898/2025.12.21.695813)
5. Cigan et al. 1988, Science. “tRNAiMet Functions in Directing the Scanning Ribosome to the Start Site of Translation.” An anticodon-mutant yeast initiator tRNA pairing with AGG restored *his4* expression only from an AGG start codon, and the first AGG encountered was used, supporting scanning. [Link](https://doi.org/10.1126/science.3051379)
6. Bailly-Bechet et al. 2007, Genome Research. “Causes for the intriguing presence of tRNAs in phages.” Comparative genome analysis and modeling showed phage tRNAs tend to correspond to codons heavily used by phage genes but rare in hosts, proposed to compensate for compositional differences, especially in virulent phages. [Link](https://doi.org/10.1101/gr.6649807)
7. Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveying gut phages, the study found stop codon recoding in diverse lineages (suppressor tRNAs detected in 35–40% of recoded phages), with recoded stops enriched in lysis and structural genes, suggesting late-gene regulation. [Link](https://doi.org/10.1101/2021.08.26.457843)
8. Shetty et al. 2016, Nucleic Acids Research. “Two highly conserved features of bacterial initiator tRNAs license them to pass through distinct checkpoints in translation initiation.” In *E. coli*, the initiator’s three anticodon-stem G:C pairs acted mainly after 30S binding, in passage to an elongating 70S ribosome, and the middle pair alone sustained growth, though less well than all three. [Link](https://doi.org/10.1093/nar/gkw854)
9. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A genome-wide screen predicted that uncultivated gut Bacilli read AGG as methionine through a Met-identity tRNA(CCU), and that co-sampled phages lacking this tRNA shared the code. [Link](https://doi.org/10.7554/elife.71402)
10. Jones et al. 2011, Proceedings of the National Academy of Sciences. “Misacylation of specific nonmethionyl tRNAs by a bacterial methionyl-tRNA synthetase.” *Escherichia coli* methionyl-tRNA synthetase attached methionine at a low level to two non-methionine tRNAs, and their anticodon nucleotides were critical for this mischarging. [Link](https://doi.org/10.1073/pnas.1019033108)
11. Winther and Gerdes 2011, Proceedings of the National Academy of Sciences. “Enteric virulence associated protein VapC inhibits translation by cleavage of initiator tRNA.” VapC nucleases of enteric bacteria cleaved the initiator tRNA’s anticodon stem-loop between nucleotides 38 and 39, inhibiting translation and stimulating initiation at elongator codons. [Link](https://doi.org/10.1073/pnas.1019587108)
12. Walling and Butler 2017, Journal of Bacteriology. “Homologous VapC Toxins Inhibit Translation and Cell Growth by Sequence-Specific Cleavage of tRNA fMet.” Two VapC nucleases of nontypeable *Haemophilus influenzae* cleaved the initiator tRNA in its anticodon loop, and base pairs in the anticodon stem played a key role in cleavage. [Link](https://doi.org/10.1128/jb.00582-17)
13. Burman et al. 2024, Nature. “A virally encoded tRNA neutralizes the PARIS antiviral defence system.” The nuclease of the antiviral system PARIS blocked infection by cleaving host lysine tRNA, and phage T5 restored infection by expressing a variant that was not cleaved. [Link](https://doi.org/10.1038/s41586-024-07874-3)

## Related conjectures

- [191. Some inovirus-like phages may use their own tRNA to read a serine codon as glycine](../../01-genetic-codes/191-sense-codon-reassignment-in-phages/conjecture.md)
- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)
- [72. A natural tRNA encoded by soil viruses may decode five bases as one amino acid](../../01-genetic-codes/072-five-bases-for-one-amino-acid/conjecture.md)
- [193. A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine](../../01-genetic-codes/193-possible-uga-recoding-in-bacteroidota/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some gut phages may encode an initiator tRNA that starts translation at the arginine codon AGG (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/265

---
id: 129
title: "The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "DNA modification", "DNA/RNA binding", "DNA-binding and RNA-binding proteins", "Modified bases", "Plasmids", "DNA-binding proteins", "Molecular microbiology", "DNA methylation", "DNA methyltransferase", "IncP-1 plasmids", "base modification sequencing", "IncP-1 plasmids in soil and wastewater bacteria; a soil phage; Vibrio prophages", "Microbes", "Proteins", "Genes and RNA", "DNA reads", "Genomes"]
related: [98, 6, 119, 126]
version: 3
released_at: "2026-12-17T16:20:13Z"
source: "https://conjectures.claude.com/genome-gazing/129"
---

# 129. The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site

## Teaser

In IncP-1 plasmids encoding Upf31, the 15th base from the center of its proposed binding site, whether adenine or cytosine, is often modified.

## Significance if true

Bacteria mark their DNA with sequence-specific methyltransferases, for example to protect it from cleavage. Known natural enzymes of this kind methylate a base inside the sequence that they recognize. If the conjecture is correct, the plasmid protein Upf31 would instead bind one site and methylate an adenine or cytosine a fixed distance away. It would thus recognize a single sequence yet methylate many different ones. Patterns of DNA methylation could then depend on distance from a binding site as well as on sequence.

## Summary

Some IncP-1 plasmids encode the repressor Upf31 and carry arrays of its proposed binding site, the operator [1]. Upf31 was also predicted to methylate DNA [2][3], but an experimental study concluded that it probably lacks this activity [1]. Nevertheless, public bisulfite, PacBio, and nanopore reads of these plasmids now reveal a modified base on one strand, just outside the operator. This base can be adenine or cytosine and occurs in varied sequence contexts, yet its position is fixed at 15 bases from the operator center (Fig. 1a). Cytosines at this distance showed bisulfite resistance, a sign of modification, in 31% of reads, compared with 0.3–1.2% at other distances. Moreover, the modification was mostly lost where a transposon had deleted *upf31* and downstream DNA (Fig. 1c). Upf31 may thus methylate DNA outside its binding site, selecting the target base more by distance than by local sequence.

![A typical methyltransferase marks a base inside its binding site, whereas Upf31, dashed as proposed, sits on its operator and may methylate an adenine or cytosine 15 bases from the center, above bars showing that cytosine resists bisulfite in 31% of reads at base 15 against 0.3–1.2% at other distances and that the nanopore signal falls from 57% to 12% of plasmid molecules where the upf31 region is deleted.](figures/figure.svg)

**Fig. 1.** The plasmid protein Upf31 may methylate DNA at a fixed distance from its proposed binding site, the operator. (a) Whereas Dam methylates one target sequence inside its binding site, IncP-1 plasmids carry a chemically unidentified modification outside the operator, 15 bases from its center (base 15). The modified adenine or cytosine (A/C) occurs in varied sequences (N, variable base). Dashed outlines mark proposed features. (b) Cytosine resisted bisulfite conversion, a sign of modification, in 31% of reads at base 15, compared with 0.3–1.2% at 18 control distances (bar shows the maximum). (c) Plasmid molecules were scored for excess nanopore errors, a modification signal, at one of two strongly modified base-15 cytosines. The signal appeared on 57% of intact molecules but 12% of those lacking *upf31* and downstream DNA, compared with 8% and 5%, respectively, on the opposite strand (control). Across five base-15 sites (not plotted), the signal appeared in 34% of readings with *upf31* and 8–9% without the gene.

## Outcome

_None._

## Evidence

### E1. Public bisulfite reads of IncP-1 plasmids reveal a modified cytosine outside the Upf31 operator, 15 bases from its center.

IncP-1 plasmids from unknown bacterial hosts were found as contaminants in 26 bisulfite sequencing runs of plants, animals, and a fungus. Because modified cytosines resist bisulfite conversion, the plasmid reads could be used to map modification around the operator, defined as the 18-bp sequence ATCG-N10-CGAT. At the 15th base from the operator center (base 15), cytosine resisted conversion in 31% of 13,838 reads, compared with 0.3–1.2% at other distances (Figs. 1b, 2). In one run, a scan of 32,766 cytosine positions across the whole plasmid found only 18 that were resistant, and each of these lay 15 bases from an operator center. The same spacing recurred in a soil phage that has a Upf31 homolog but a different operator sequence. An enzyme bound at the operator could produce this spacing by acting at a distance, as is known for engineered methyltransferase fusions [4][5] and proposed for the *Leishmania* thymine hydroxylase JBP1 [6]. Alternatively, conventional methyltransferases of the bacterial hosts could be responsible, because base 15 often falls within sequence motifs that such enzymes recognize. However, in copies of these motifs at other positions, cytosine resisted conversion in only 0.3–0.6% of reads in the two deepest runs, which argues against modification by host enzymes alone.

![Three bars under a map of the operator show bisulfite-resistant cytosine in 31% of reads at base 15, outside the Upf31 operator, against 0.3–1.2% at 18 other distances and 0.3–0.6% in five host methyltransferase motifs elsewhere in the two deepest runs.](figures/ev-bisulfite-chart.svg)

**Fig. 2.** Cytosine on IncP-1 plasmids resists bisulfite conversion, a sign of modification, outside the operator, the proposed Upf31 binding site. The map (top) locates base 15, counted from the operator center, with N denoting any base. Bars (bottom) show that cytosine at base 15 resisted conversion in 31% of reads (4,271 of 13,838, from 26 sequencing runs). Cytosines at 18 other distances serve as one control. Because base 15 often falls within motifs recognized by bacterial host methyltransferases, the same motifs elsewhere in the two deepest runs serve as a second control. Control bars show range maxima of 1.2% (26 runs) and 0.6% (five motifs, two deepest runs), respectively. One motif reaches 2.2% across the 26 runs.

**Limitations.** The modification could come from a partner enzyme, because bisulfite resistance conventionally indicates 5-methylcytosine, which Upf31’s enzyme class does not make. Plasmids outside the IncP-1 group showed almost no modification despite carrying *upf31*.

- **Data:** SRA, ENA, and DDBJ; Bisulfite sequencing runs; Soil phage metagenome reads
- **Inputs:** Plasmid reads came from 26 bisulfite runs of plant, mouse, cattle, and *Neurospora* samples. The deepest are SRR33958173 and SRR25700293, and two others (ERR5162772, SRR23442094) share a library. The soil phage, whose operator has ATAG in place of ATCG, was found in four sorghum root runs (SRR8442708, SRR8442710, SRR8442628, SRR8442715). The other conversion methods were bisulfite followed by APOBEC3A (SRP448283), Tet-assisted bisulfite (SRP018408, SRP041083, SRP057505), ACE-seq (SRP342595), and EM-seq (SRP434365, SRP497464, SRP389892), the last with *Bacillus amyloliquefaciens* H (SRR13908676) as an N4-methylcytosine reference.
- **Method:** Runs were chosen by screening for the target sequences in converted and unconverted form, and reads with an exact 30-base match were retained. Their cytosines were scored for conversion and sorted by distance from the operator center. Base 15 was then compared with 18 other distances on the plasmids and 13 in the phage. The whole-plasmid scan (SRR25700293) used an IncP-1 contig assembled from another run (SRR24111676) as reference. The scan included all 32,766 cytosines, on either strand, with a unique 30-base context and a local depth of at least 50 converted reads. Another 7,050 cytosines had a depth of at most 4, and 10 had a repeated context. Cytosines were called resistant at 8% of reads or more; the 18 resistant ones gave 27–43% and all other counted cytosines at most 4.5%.
- **Outputs:** Percentage of reads in which cytosine resisted conversion, for each distance, run, and site.

### E2. PacBio kinetics show that the modification extends to adenine and is rarely detected on a plasmid that lacks *upf31*.

Bisulfite sequencing cannot detect modified adenine, but PacBio sequencing can, because its polymerase slows at modified template bases. In public runs from three bacterial hosts, two plasmids that carry *upf31* showed such slowing at the 15th base from the operator center (base 15), on one strand only. The polymerase slowed in 96 of 99 measurements where this base was adenine or cytosine, compared with 0 of 19 where it was guanine (Fig. 3). Slowing at cytosine did not require a strict sequence context, as it occurred at all 21 sites in the most common context (GGC or GTC) and at 12 of 13 in other contexts. By contrast, slowing was rare on a control plasmid that has operators but lacks *upf31* (at most 1 of 28 sites in one host and 0 of 17 in another; Fig. 3). This difference persisted even at 16 sites whose local sequence is the same in plasmids with and without the gene.

![Bars beside small plasmid and operator maps show that the PacBio polymerase slowed at base 15 in 96 of 99 adenine or cytosine measurements and 0 of 19 guanine measurements on two plasmids with upf31, against at most 1 of 28 and 0 of 17 adenine or cytosine sites in two hosts of a control plasmid without the gene.](figures/ev-kinetics-chart.svg)

**Fig. 3.** PacBio polymerase slowing indicates modified adenine and cytosine (A/C) 15 bases from the center of the operator, the proposed Upf31 binding site. Bars show the percentage of measurements (each one site in one host) with slowing at this position (base 15). On two plasmids with *upf31* in three bacterial hosts (top), slowing occurred in 96 of 99 A/C measurements and 0 of 19 guanine measurements. On the control, a different plasmid with operators but without *upf31* (bottom), slowing occurred in at most 1 of 28 and 0 of 17 A/C measurements in two other hosts.

**Limitations.** Kinetics do not identify the enzyme, so another methyltransferase could be responsible. Cloned *upf31* alone produced no detectable methylation in *E. coli* [1], even though that host’s chromosome has 59 potential target sites.

- **Data:** SRA and DDBJ; PacBio kinetics runs (D2); Enteric chromosomal elements
- **Inputs:** Reads of plasmids with *upf31* came from *Delftia acidovorans* (SRR12045673), *Mesorhizobium* sp. (SRR29430160), and *Hydrogenophaga* sp. (SRR29429604). Reads of the control plasmid came from *Cupriavidus necator* NH9 (SRR5229582) and *Achromobacter pestifer* (SRR9668340, with SRR9668341 and SRR9668342 for insertion errors only). Further runs covered a truncated *upf31* in *Burkholderia ambifaria* (SRR11195331) and *B. plantarii* (SRR12048528), the ATAG operator variant in *Acinetobacter baumannii* (SRR3063815) and four sphingomonads (SRR32573789, SRR12349700, SRR9266829, DRR391575), and the ACAG and ACCG variants in chromosomal elements of six enteric strains.
- **Method:** After read alignment with mappy, the interpulse duration at each site (trimmed mean) was divided by the value expected from the surrounding sequence (bases −8 to +5). Expected values came from a LightGBM model trained on positions distant from operators and host motifs. Slowing was called when the ratio exceeded a threshold specified in advance, the 97.5th percentile for the same base on the chromosome in that run. The opposite strand and neighboring positions served as controls. A measurement is one site in one host, and the 99 measurements cover 64 distinct sites. Sites were considered to have the same local sequence if they matched over 17 bases. Known motifs included GGNNCC [7] (exploratory) but not the *upf31* promoter sequence TGTCAA.
- **Outputs:** Ratio of observed to expected interpulse duration at each site, and percentage of sites with slowing for each base, context, host, and plasmid.

### E3. Nanopore reads show that the modification is mostly lost where a transposon has deleted the *upf31* region.

In sludge and sewage metagenomes, intact plasmids occur in the same samples as plasmids from which a transposon has deleted *upf31*. Both kinds of plasmid were scored for excess nanopore errors, a signal of modification, at one of two strongly modified cytosines 15 bases from the operator center (base 15). The signal appeared on 57% of 671 molecules with the intact gene but on only 12% of 202 with a deletion, compared with 8% and 5%, respectively, for the opposite strand (control; Fig. 4). If this signal were a sequence artifact, it would persist in unmodified PCR copies, yet their error rate at base 15 was only one-fifth of that in native DNA. If the signal instead came from a host methyltransferase, the motif around base 15 should also be modified on the host chromosome. However, in bacterial isolates with *upf31*, base 15 gave a signal even within motifs that appeared unmodified on the chromosome (59 of 74 sites, pooled across isolates). By contrast, the signal was rare where these motifs lay elsewhere on the plasmids (149 of 7,808 sites) and at base 15 in isolates without the gene (at most 1 of 46 sites). In metagenomes from tree-fruit packing houses, errors at three base-15 cytosines likewise appeared in 65–73% of observations with whole *upf31* but in 25–31% with an allele cut at codon 112 (other cytosines, 21–25% in both). This allele also has 1.5 kb of downstream DNA replaced and marks one plasmid lineage in other hosts. Together, these results associate the modification with the *upf31* region.

![Two double-stranded gene maps lead into bars that show a nanopore modification signal at base 15 on 57% of 671 intact plasmid molecules but 12% of 202 in which a transposon deleted the upf31 region, against 8% and 5% on the opposite strand.](figures/ev-nanopore-chart.svg)

**Fig. 4.** Excess nanopore errors, a signal of DNA modification, are mostly lost where a transposon has deleted *upf31* and downstream DNA. Maps show the operator, the proposed Upf31 binding site. Each plasmid molecule from sludge and sewage was scored at one of two cytosines 15 bases from the operator center (base 15). Bars (right) show the signal on 57% of intact molecules (385 of 671) and 12% of those with a deletion (24 of 202), compared with 8% and 5%, respectively, for the opposite strand at the same position (control).

**Limitations.** Signal loss could reflect host differences or a neighboring gene deleted with *upf31*. The signal might be a sequencing artifact: the PCR control rests on few reads, and several runs labeled as amplified showed full signal.

- **Data:** SRA and ENA; Nanopore isolate runs (D3); Sludge and sewage metagenomes (D4)
- **Inputs:** Metagenomes came from activated sludge sampled worldwide (PRJEB83983) and from Quebec sewage (PRJNA1134722). Isolates of *Delftia* (SRR33981857), *Ectopseudomonas* (SRR41612903), *Xanthomonas* (SRR30037949), *Klebsiella* (SRR15989268), *Citrobacter* (SRR16525810), and *Variovorax* (SRR40356297) had *upf31*, whereas those of *Escherichia*, *Enterobacter*, *Aeromonas*, and *Methylobacterium* did not. PCR copies came from SRR39957047, ERR13298117, ERR13298102, and, judging by its listed kit, SRR28820037. The eight runs labeled as amplified belong to a bromodeoxyuridine-detection study (PRJNA1156938). Further runs covered fruit-packing houses (PRJNA730551, PRJNA660494, SRR17118536, SRR17118537) and *Vibrio* prophages (SRR37493119, SRR41915687, SRR38181043).
- **Method:** At sites with at least 10 reads, two custom programs summed the error rates of each strand over five bases. Metagenomic reads that spanned the operators and the *upf31* locus were matched for upstream sequence and pooled across runs. Depending on its strand, each read was checked at one of two strongly modified cytosines for errors within bases 13–17. The choice of these two was post hoc, and every deletion retains five array sites (these two cytosines, two adenines and a guanine). Across all five sites, in the same reads of one study, 34% of readings had such an error with *upf31* intact and 8–9% with it deleted. Isolate runs that were noisy, shallow or without a detectable host motif were discarded. In the rest, a site gave a signal if its summed error rate reached the 97.5th percentile of the chromosome, and a motif was considered unmodified if under 5% of its chromosomal copies did so. Thresholds were specified in advance, but the rule for detecting host motifs, the addition of one sister isolate and the treatment of PRJNA1156938 as native DNA were post hoc.
- **Outputs:** Percentage of molecules or sites with a signal, by position, strand, and *upf31* genotype, and error rate relative to the plasmid backbone in each run.

### E4. Homolog sequences show that two adjacent Upf31 residues covary with two operator bases, linking the protein to the operator.

The operator sequence differs among lineages of Upf31 homologs, so residues that change together with it are candidates for recognizing the DNA. An alignment revealed two such residues in the C-terminal helix (Phe185 and Arg186 in IncP-1 Upf31). Residue 185 covaried with the ninth base from the operator center (base 9), and residue 186 with the seventh (base 7; Fig. 5a). To test this correspondence, the two residues were used to predict these bases in a separate, held-out set of lineages. Residue 185 correctly predicted base 9 in 74 of 76 lineages, whereas simply copying the base from the nearest homolog succeeded in only 52 (Fig. 5b). Likewise, residue 186 correctly predicted base 7 in all 77 lineages tested, compared with 62 for the nearest homolog (Fig. 5b). A phylogeny of 329 lineages further showed that each of the two bases changed about 30 times, usually together with the corresponding residue. This repeated covariation suggests that Upf31 recognizes the operator through its C-terminal helix.

![Arrows pair Phe185 and Arg186 of the Upf31 C-terminal helix with operator bases 9 and 7, and bars show that residue 185 predicts operator base 9 in 74 of 76 held-out lineages and residue 186 predicts base 7 in 77 of 77, against 52 and 62 for the nearest homolog.](figures/ev-code-chart.svg)

**Fig. 5.** Across homologs, two adjacent Upf31 residues covary with two bases of the operator, the protein’s proposed binding site. (a) C-terminal helix residues 185 and 186 (Phe and Arg in IncP-1 Upf31) covary with bases 9 and 7 from the operator center, respectively. DNA binding by this helix remains untested. (b) In held-out lineages, residue 185 correctly predicted base 9 in 74 of 76, and residue 186 correctly predicted base 7 in all 77. The control, which copies the base from the nearest homolog's operator, succeeded in 52 and 62 lineages, respectively.

**Limitations.** Covariation alone does not implicate Upf31 in methylation, because it could reflect a repressor’s ordinary specificity for its operator. PacBio kinetics detected no modification at 23 of 28 sites next to two operator variants.

- **Data:** IMG/VR v4.1; GTDB r232; Published PacBio methylomes
- **Inputs:** IMG/VR v4.1 and GTDB r232 supplied 824 lineages of homologs (reference Upf31 from CP014846). Logan assemblies supplied 485 more, and the 81 of these with an operator were held out for testing. Host methyltransferase motifs were taken from 230 published PacBio methylomes [8].
- **Method:** Homologs were identified with pyhmmer and DIAMOND and then aligned, and each position in the helix was compared with the operator half-site. A prediction was not possible where the residue was absent or not covered by the correspondence (5 held-out lineages for base 9 and 4 for base 7). Nearest homologs (median identity 55%) and the phylogeny (FastTree) were determined without the helix. ESMFold2 models of protein–DNA complexes were tested for the two contacts, with a threshold specified in advance (five of eight proteins, of which six were modeled).
- **Outputs:** Prediction accuracy for each operator base, substitutions along the phylogeny, and residue–base contacts in each model.

## Validation

_None._

## Follow-ups

*If the plasmid protein Upf31 methylates DNA at a fixed distance from its binding site…*

### Q1. Does the sliding clamp KorB activate Upf31, so that only the plasmid’s own DNA is marked?

An enzyme that moves between species may need to tell its plasmid from host chromosomes. IncP-1 plasmids encode a possible cue, KorB, which in *Escherichia coli* slides along plasmid DNA until a bound partner latches it [9]. Upf31 might likewise catch KorB and be switched on, much as a sliding clamp activates late transcription [10] in phage T4. An answer could show whether Upf31 identifies its plasmid by the clamp threaded onto that plasmid, and why plasmids outside IncP-1 were almost unmarked despite carrying *upf31*.

### Q2. Do Upf31’s marks make the plasmid unstable in hosts whose nucleases attack methylated DNA?

The marks a plasmid writes on itself may limit its host range. Bacterial type IV restriction enzymes can reduce gene import when marks lie in the wrong context [11], and one such enzyme, *Escherichia coli* Mrr, recognizes both methyladenine and methylcytosine [12]. By marking adenines in many sequence contexts, Upf31 could provoke a wider range of Mrr-like nucleases than a methyltransferase confined to one motif. The answer might help explain why plasmids with and without *upf31* coexist in sludge and sewage.

## Data sources

### D1. Contaminant bisulfite runs

26 bisulfite runs of plants, animals, and *Neurospora* containing IncP-1 plasmid DNA

- [SRR33958173](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33958173)
- [SRR7135731](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7135731)
- [ERR13373935](https://www.ebi.ac.uk/ena/browser/view/ERR13373935)
- [SRR23001413](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23001413)
- [SRR13623147](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13623147)
- [SRR12681077](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12681077)
- [SRR10850099](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10850099)
- [SRR18734736](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18734736)
- [DRR811736](https://www.ncbi.nlm.nih.gov/sra/?term=DRR811736)
- [SRR19331583](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19331583)
- [ERR5162987](https://www.ebi.ac.uk/ena/browser/view/ERR5162987)
- [SRR19419178](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19419178)
- [SRR10907234](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10907234)
- [SRR7135729](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7135729)
- [SRR25700293](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25700293)
- [SRR36539763](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36539763)
- [SRR13650158](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13650158)
- [SRR36539767](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36539767)
- [SRR6976997](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6976997)
- [DRR811783](https://www.ncbi.nlm.nih.gov/sra/?term=DRR811783)
- [SRR8404577](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8404577)
- [ERR5162772](https://www.ebi.ac.uk/ena/browser/view/ERR5162772)
- [SRR23442094](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23442094)
- [DRR811775](https://www.ncbi.nlm.nih.gov/sra/?term=DRR811775)
- [SRR17446765](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17446765)
- [SRR7413221](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7413221)

### D2. PacBio kinetics runs

PacBio reads of *Delftia*, *Mesorhizobium*, *Hydrogenophaga*, *Cupriavidus*, *Achromobacter*, and *Burkholderia* hosts of IncP-1 plasmids

- [SRR12045673](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12045673)
- [SRR29430160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29430160)
- [SRR29429604](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29429604)
- [SRR5229582](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5229582)
- [SRR9668340](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668340)
- [SRR9668341](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668341)
- [SRR9668342](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9668342)
- [SRR11195331](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11195331)
- [SRR12048528](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12048528)

### D3. Nanopore isolate runs

Nanopore reads of bacterial isolates bearing IncP-1 operators, with and without *upf31*, and PCR-amplified runs

- [SRR33981857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33981857)
- [SRR41612903](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41612903)
- [SRR30037949](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30037949)
- [SRR15989268](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15989268)
- [SRR16525810](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16525810)
- [SRR40356297](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40356297)
- [DRR911476](https://www.ncbi.nlm.nih.gov/sra/?term=DRR911476)
- [ERR13802521](https://www.ebi.ac.uk/ena/browser/view/ERR13802521)
- [SRR21472548](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21472548)
- [SRR23044208](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23044208)
- [SRR30896226](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30896226)
- [SRR31598782](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31598782)
- [SRR31599163](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31599163)
- [SRR40290829](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40290829)
- [SRR41585471](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41585471)
- [SRR39957047](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39957047)
- [SRR28820037](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28820037)
- [ERR13298117](https://www.ebi.ac.uk/ena/browser/view/ERR13298117)
- [ERR13298102](https://www.ebi.ac.uk/ena/browser/view/ERR13298102)

### D4. Sludge and sewage metagenomes

Nanopore metagenomes of activated sludge worldwide, Quebec sewage, and tree-fruit packing houses spanning operators and *upf31*

- [PRJEB83983](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83983)
- [PRJNA1134722](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1134722)
- [PRJNA730551](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA730551)
- [PRJNA660494](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA660494)
- [PRJNA1156938](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1156938)

### D5. Second-operator read sets

Soil phage bisulfite runs, *Acinetobacter baumannii* and sphingomonad PacBio runs, *Vibrio* nanopore runs

- [SRR8442708](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442708)
- [SRR8442710](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442710)
- [SRR8442628](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442628)
- [SRR8442715](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8442715)
- [SRR3063815](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3063815)
- [SRR32573789](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32573789)
- [SRR12349700](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12349700)
- [SRR9266829](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9266829)
- [DRR391575](https://www.ncbi.nlm.nih.gov/sra/?term=DRR391575)
- [SRR37493119](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37493119)
- [SRR41915687](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41915687)
- [SRR38181043](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38181043)

### D6. Reference IncP-1 plasmids

IncP-1β plasmid sequences carrying *upf31* and operator arrays

- [CP014846](https://www.ncbi.nlm.nih.gov/nuccore/CP014846)
- [NZ_OR146256.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_OR146256.1)

## References

1. Elg et al. 2025, Molecular Biology and Evolution. “Evolution of a Plasmid Regulatory Circuit Ameliorates Plasmid Fitness Cost.” Experimental evolution showed inactivating *upf31* improved pBP136 persistence in *E. coli*; Upf31 repressed its own transcription and was predicted to contact KorB via a C-terminal dimerization domain. [Link](https://doi.org/10.1093/molbev/msaf062)
2. Thorsted et al. 1998, Journal of Molecular Biology. “Complete sequence of the IncPβ plasmid R751: implications for evolution and organisation of the IncP backbone.” Reported the complete sequence of IncPβ plasmid R751 and considered its implications for the evolution and organization of the IncP plasmid backbone. [Link](https://doi.org/10.1006/jmbi.1998.2060)
3. Millacura et al. 2018, Genes. “Unintentional Genomic Changes Endow *Cupriavidus metallidurans* with an Augmented Heavy-Metal Resistance.” Resequencing *Cupriavidus metallidurans* MSR33 showed a 1230-bp pTP6 deletion destroying *upf30.5*, *upf31.0* (a putative site-specific DNA methylase), and *parA*, among 20 genomic changes. [Link](https://doi.org/10.3390/genes9110551)
4. Ślaska-Kiss et al. 2021, Scientific Reports. “Lowering DNA binding affinity of SssI DNA methyltransferase does not enhance the specificity of targeted DNA methylation in *E. coli*.” In *E. coli*, a zinc finger–M.SssI(T313H) fusion methylated CG sites 5–32 bp from its binding site, most efficiently at 13–20 bp by AvaI assay. [Link](https://doi.org/10.1038/s41598-021-94528-3)
5. Xiong et al. 2017, Scientific Reports. “Targeted DNA methylation in human cells using engineered dCas9-methyltransferases.” Targeting a split CpG methyltransferase with dCas9 showed methylation only 8–25 bp from the PAM, oscillating with about 11 bp periodicity and strand bias, with rules transferring to human cells. [Link](https://doi.org/10.1038/s41598-017-06757-0)
6. de Vries et al. 2023, Life Science Alliance. “Distant sequence regions of JBP1 contribute to J-DNA binding.” Modeling and mutagenesis of *Leishmania* JBP1 showed its J-binding domain and N-terminus bind base J, with hydroxylation proposed at a thymine 13 bp away on the opposite strand. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276184/)
7. Sater et al. 2015, PLoS ONE. “DNA Methylation Assessed by SMRT Sequencing Is Linked to Mutations in *Neisseria meningitidis* Isolates.” SMRT sequencing of two *Neisseria meningitidis* strains detected 5-methylcytosine at GGNNCC in one, confirmed by resistance to NlaIV digestion. [Link](https://doi.org/10.1371/journal.pone.0144612)
8. Blow et al. 2016, PLoS Genetics. “The Epigenomic Landscape of Prokaryotes.” SMRT sequencing of 230 bacterial and archaeal genomes detected methylation in 93%, yielding over 800 methylated motifs and specificities for 620 methyltransferases, mostly m6A. [Link](https://doi.org/10.1371/journal.pgen.1005854)
9. McLean et al. 2025, Nature Microbiology. “KorB switching from DNA-sliding clamp to repressor mediates long-range gene silencing in a multi-drug resistance plasmid.” KorB of plasmid RK2, studied in *Escherichia coli*, entrapped DNA and slid to promoters up to 1.5 kb away, where DNA-bound KorA latched KorB and stimulated repression. [Link](https://doi.org/10.1038/s41564-024-01915-3)
10. Geiduschek and Kassavetis 2010, Virology Journal. “Transcription of the T4 late genes.” A review described how the phage T4 sliding clamp gp45, topologically linked to DNA but bound to no specific site, activated transcription of the late genes. [Link](https://doi.org/10.1186/1743-422x-7-288)
11. Fomenkov et al. 2017, PLoS ONE. “EcoBLMcrX, a classical modification-dependent restriction enzyme in Escherichia coli B: Characterization in vivo and in vitro with a new approach to cleavage site determination.” Modification-dependent restriction enzymes were described as reducing gene import; consistent with this, *Escherichia coli* EcoBLMcrX and two related enzymes cut plasmids with 5-methylcytosine in particular motifs. [Link](https://doi.org/10.1371/journal.pone.0179853)
12. Loenen and Raleigh 2013, Nucleic Acids Research. “The other face of restriction: modification-dependent enzymes.” A review described type IV restriction enzymes as recognizing modified DNA with low sequence selectivity, and *Escherichia coli* Mrr as recognizing both methylcytosine and methyladenine. [Link](https://doi.org/10.1093/nar/gkt747)

## Related conjectures

- [98. Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA](../../02-gene-editors/098-possible-crispr-guided-dna-marks/conjecture.md)
- [6. Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages](../../02-gene-editors/006-a-repeat-code-in-phages/conjecture.md)
- [119. DNA methylation in *Naegleria* amoebae may target gapped palindromes that span about one helical turn](../../01-genetic-codes/119-methylation-at-gapped-palindromes/conjecture.md)
- [126. Some tailed phages may modify specific DNA motifs using a radical SAM enzyme](../../01-genetic-codes/126-phage-dna-modification/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/129

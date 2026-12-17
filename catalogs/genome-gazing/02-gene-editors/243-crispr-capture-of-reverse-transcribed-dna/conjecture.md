---
id: 243
title: "Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Mobile elements", "RNA-guided systems", "Immunity and defense", "CRISPR", "Mobile genetic elements", "Retroelements", "Antiviral defense", "Microbiology", "Comparative genomics", "CRISPR spacers", "Reverse transcriptases", "Antiphage defense", "Bacteria with CRISPR arrays", "Microbes", "Genes and RNA", "Genomes", "DNA reads"]
related: [105, 140, 110, 131]
version: 3
released_at: "2026-12-17T16:21:24Z"
source: "https://conjectures.claude.com/genome-gazing/243"
---

# 243. Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2

## Teaser

Some spacers match the tandem-repeat DNA made by the antiphage enzyme DRT2, and others suggest what two uncharacterized reverse transcriptases make.

## Significance if true

Bacteria record past infections by storing fragments of invading DNA, called spacers, in CRISPR arrays. Many bacteria also encode reverse transcriptases, some of which defend against phages, but the DNA that these enzymes make is often unknown. If the conjecture is correct, natural arrays would also capture fragments of this DNA, so the products of some unstudied enzymes could be inferred from genome sequences alone. Bacterial immune memory would thus record a cell’s defenses as well as its attackers.

## Summary

Reverse transcriptases (RTs) within CRISPR systems can supply spacers [1][2], and spacers spanning an engineered splice junction absent from DNA showed that one such RT takes them from RNA [1]. Among stand-alone RTs, only those of retrons have been shown to supply spacers, and only in the laboratory [3][4]. Another stand-alone RT, DRT2, copies an RNA template into tandem-repeat DNA [5][6] (Fig. 1a), recognizable by head-to-tail junctions that are absent from a single chromosomal copy of the template. A search of 32 million natural spacers now reveals 29 that span such a junction, compared with none in a control search with reversed sequences. Moreover, in sequencing reads from rodent guts, 28 of 282 newly added type II-C spacers matched the template where the DRT2 gene was present, compared with none of 77 where it was absent. In public genomes, other spacers matched the regions copied by some retrons or suggested the products of two uncharacterized RTs. Natural arrays may therefore acquire DNA made by the cell’s own RTs, leaving spacers that reveal what some of these enzymes make.

![Invading phage DNA supplies a CRISPR spacer (solid arrow), and tandem-repeat DNA made by a bacterium's own reverse transcriptase, DRT2, may supply a junction spacer (dashed arrow), above bars showing 29 junction spacers against none in a control and template matches in 28 of 282 new spacers with DRT2 against 0 of 77 without it.](figures/figure.svg)

**Fig. 1.** Bacteria may acquire CRISPR spacers from DNA made by their own reverse transcriptases. (a) Spacers, the DNA fragments stored between repeats (diamonds) in CRISPR arrays, are usually captured from invaders such as phages (top). The reverse transcriptase DRT2 copies an RNA template into tandem-repeat DNA, whose head-to-tail junctions are absent from the template’s single chromosomal copy (bottom). Dashes mark the proposed capture of a junction. (b) Among 32 million natural spacers, 29 span a DRT2 junction, whereas none match reversed-sequence controls, which estimate chance matches. Some junction spacers (12 of 28 cataloged) could instead record phage infections. (c) In rodent gut sequencing runs with the DRT2 gene, 28 of 282 (9.9%) new type II-C spacers (rare spacers at an array’s start) match the template, compared with none of 77 in control runs lacking both gene and template. This comparison rests on one *Prevotella* lineage.

## Outcome

_None._

## Evidence

### E1. Public genomes and metagenomes contain CRISPR spacers, some newly added, that match the known DNA product of the reverse transcriptase DRT2.

Spacers were screened for head-to-tail junctions, which link template copies in the product of *Klebsiella pneumoniae* DRT2 [5][6] but are absent from a single chromosomal copy of the template. Among 32 million spacers, 29 spanned a DRT2 junction, compared with none for reversed-sequence controls (Fig. 1b). If spacers came from the chromosome instead, they should match not only the template but also the DNA that flanks it. However, six spacers matched the template region at one *Neisseria* locus and six more did so across 89 further species, whereas none matched the corresponding flanks or other control DNA (Fig. 2). To detect recent acquisition, raw reads from 1,640 rodent gut sequencing runs were searched for rare spacers newly added at the start of an array. Where the DRT2 gene was present, 28 of 282 new type II-C spacers matched the template, compared with none of 77 where it was absent (*P* = 9 × 10⁻⁴; Fig. 1c). Runs without the gene also lack the template, so this contrast alone does not exclude acquisition from the chromosome; however, in a further count none of 177 such spacers matched the other 2,224 nucleotides of the locus (Fig. 2). Some runs had been chosen because they contained a match, but the difference persisted when all runs already known to contain one were excluded (one-sided *P* = 0.02). Most of the rare spacers that matched the template spanned a junction, and their array belonged to the same *Prevotella* lineage as the DRT2 gene. Together, these results suggest that natural arrays acquire DNA made by the cell’s own DRT2.

![Bars under drawings of matching spacers show 29 spacers spanning a junction of the DRT2 product against none for reversed sequences, 12 matching the template region against none for its flanks, and 28 of 282 newly added rodent gut spacers matching the template against none of 177 for the rest of the locus.](figures/ev-junctions-chart.svg)

**Fig. 2.** Some CRISPR spacers match the DNA product of the reverse transcriptase DRT2. At left, 29 spacers span head-to-tail junctions (chevrons) between template copies, although some could record phage infections. None match reversed sequences, which estimate chance matches. In the middle, 12 spacers match the template region, whereas none match its chromosomal flanks. At right, 28 of 282 newly added spacers (rare spacers at an array’s start) from one rodent gut *Prevotella* lineage match the template, whereas none of 177 in a further count match the rest of the DRT2 locus. Both latter controls test for acquisition from the chromosome.

**Limitations.** Some junction spacers also match phage DNA, so they could instead record infections. Where acquisition should require an adjacent motif (PAM), DRT2 products had the inferred motif for one spacer but only 3 of 10 other families.

- **Data:** GenBank and GTDB (D1); Phage and plasmid sequences (D5); Public sequencing runs (D2)
- **Inputs:** The study drew on collections that included GenBank, GTDB r220 and r232, IMG/VR 4.1, PLSDB 2025, INPHARED, UHGV, and Logan assemblies of about 37 million sequencing runs. *Neisseria* arrays, mostly of *N. dumasiana*, came from dog genome-sequencing runs that contain DNA from oral bacteria (PRJNA800779, PRJNA675863, PRJEB36029) and from one cat run and one pangolin run. *S. ruminantium* sequences came from GCF_021654535.1 and SRR25764600. The 1,640 rodent gut runs were mostly from mice, with some from rats.
- **Method:** RTs were classified with PADLOC-DB, and spacers were compared with DRT2 templates joined head to tail. In assembled runs, a custom program counted a spacer only if a single run held every indexed 31-mer of the spacer and its flanking repeats. The *Neisseria* test compared 138 copied nucleotides with 7,099 control nucleotides. The 89-species test, which was specified in advance, compared the 350 nucleotides upstream of the RT gene with the gene, its flanks, and A+T-matched host DNA (97,520 upstream and 774,140 control positions), and with reversed sequences. A rodent gut spacer was counted as new if it was rare and lay next to an array’s first spacer, in a pairing that no other run showed on six or more reads. For *S. ruminantium*, 26 other targets of arrays with the same Cas9 type were used to infer the PAM (NNGYRAW).
- **Outputs:** Numbers of spacers matching a junction, a template, or a control region, presence of DRT2 in each genome or run, and fit of the PAM to the product and to the chromosome.

### E2. Genome surveys and laboratory reads extend such matches to some retrons and possibly to G2L4-type and Cas1-associated reverse transcriptases.

If spacers come from an RT product, they should cluster in the sequence that the RT copies. In public genomes, spacers that match a class of myxobacterial retrons did cluster in this way, falling in the copied *msd* region but not in the uncopied *msr* region or the RT gene. For type VI-like retrons, 50 families of related spacers likewise clustered in one short region upstream of the operon, whereas only 2 fell in the much longer RT genes (Fig. 3a). In a further comparison, most families centered on the main sequence that one such retron copies. For G2L4-type RTs, too, 13 of 24 spacers matching their own genome fell in a segment that these enzymes are inferred to copy. Other spacers were recognized by their structure rather than by their position. Retron DNA folds into a hairpin, and in reanalyzed laboratory reads, the retron of *Escherichia coli* BL21 yielded mosaic spacers that combine the hairpin’s two arms (13 events, compared with 3 control mosaics from the opposite strand). In natural type III CRISPR arrays, some spacers instead followed one genomic strand and then folded back along the other. Genomes with a Cas1-associated RT (RT-Cas1) contained 25 of these fold-back spacers (219 per million spacers), whereas genomes without RT-Cas1 contained 2 (12 per million; Fig. 3b). This excess fits snap-back cDNA synthesis, an in vitro reaction in which RT-Cas1 extends the folded-back end of its template [7].

![Under drawings of where a CRISPR spacer matches its genome, bars show 50 spacer families in a short region upstream of type VI-like retrons against 2 in the RT genes, and 219 fold-back spacers per million in genomes with RT-Cas1 against 12 without it.](figures/ev-retrons-chart.svg)

**Fig. 3.** CRISPR spacers match some retrons and possibly products of Cas1-associated reverse transcriptases (RT-Cas1). (a) Fifty families of related spacers match one short region upstream of type VI-like retrons, whereas 2 match the much longer reverse transcriptase (RT) genes (control). One such retron copies sequence in this region, but clustering tests missed their thresholds. (b) Fold-back spacers in type III arrays follow one genomic strand and return along the other. Genomes with RT-Cas1 contain 25 such spacers (219 per million spacers lacking a full-length match in their genome), whereas genomes without RT-Cas1 (control) contain 2 (12 per million).

**Limitations.** Matching spacers need not come from RT-made DNA, because some could derive from retron RNA [1] or chromosomes [8]. Fold-back spacers also exceeded chance in type III arrays lacking RT annotation, undercutting the RT-Cas1 comparison.

- **Data:** Spacer acquisition reads (D3); GenBank and GTDB (D1)
- **Inputs:** Retron surveys used 1,052 myxobacterial genomes and a separate set of 812 genomes with both a retron and an array. The scan of 103 RT classes used 50.7 million spacers and 140,423 RT loci from 378,204 genomes and from viral records. Fold-back spacers were counted in 4,000 genomes with RT-Cas1, 7,000 that have type III arrays but lack RT-Cas1, and 7,000 with other CRISPR types. Spacer acquisition reads came from BL21 (96 runs in PRJNA625964, 88 in a second study, and 60 from another laboratory) and from a study of RT-Cas1 in *Marinomonas mediterranea* [1] (325 runs in PRJNA301768).
- **Method:** Spacers that match their own genome, which occur in about a fifth of bacteria with CRISPR [9], were located relative to *msd*, *msr*, and the RT gene. The main sequence copied by a type VI-like retron was identified from direct sequencing of its DNA. Two custom programs, one with blinded counts, classified BL21 spacers as linear or mosaic, and the reported counts come from the 88-run study. A spacer was counted as folding back if its only match to its genome, outside arrays, consisted of two exact pieces of at least 11 nucleotides, on opposite strands and within 150 nucleotides of each other. Thresholds were specified in advance for the BL21 and 812-genome tests and for the blinded fold-back count, whereas the first fold-back search and both type VI-like comparisons were exploratory. In the scan, some count thresholds were specified in advance and others were exploratory. The literature, including a review speculating that retrons contribute to adaptive immunity [10] and another stating, without data, that retrons make cDNA for new spacers [11], was searched for natural retron spacers.
- **Outputs:** Numbers of spacers in copied and control regions for each RT family, mosaic events in BL21, and fold-back spacers per million distinct spacers that lack a full-length match in their genome.

### E3. Spacers and a conserved RNA motif predict that an uncharacterized reverse transcriptase, UG39, makes tandem repeats, and sequencing reads contain such repeats.

Because spacers match some known RT products, they could also reveal unknown ones, as has been reported for a type VI retron with spacers acquired in the laboratory [4]. This possibility was examined for UG39, an “unknown group” RT [12] that has not been studied experimentally. In some public genomes, an RNA encoded just upstream of the UG39 gene contains a conserved 20-nucleotide motif. Although this motif was not repeated in any of 16 chromosomal copies, some spacers contained it as a tandem repeat (Fig. 4a). Such spacers were associated with UG39: seven CRISPR array lineages had both in the same genome, compared with 0.78 expected after matching for relatedness (Fig. 4a). UG39 was therefore predicted to copy the motif into tandem repeats. Indeed, raw reads from three pure cultures of bacteria with UG39 contained tandem repeats, each matching that strain’s own upstream sequence. Repeats of the motif itself appeared in 334 of 61,610 public DNA libraries. If these repeats were merely short chromosomal tracts, long reads would show them joined directly to other DNA. However, such joins were absent from 65 of 67 repeat-containing reads in one nanopore run from river water (Fig. 4b), which argues against a short tract in that sample. The spacers may thus record a tandem-repeat product of UG39.

![Two bar charts under small drawings show that 7 CRISPR array lineages have both UG39 and a spacer repeating the motif found once upstream of its gene, against 0.78 expected, and that 65 of 67 repeat-containing nanopore reads from one river-water run lack a join to other DNA.](figures/ev-repeats-chart.svg)

**Fig. 4.** CRISPR spacers may record tandem repeats made by the reverse transcriptase UG39. (a) A 20-nucleotide RNA motif is encoded once upstream of *UG39* at 16 chromosomal loci but is repeated head to tail (chevrons) in some spacers. Seven array lineages (groups of related CRISPR arrays) have such a spacer and *UG39* in the same genome, compared with 0.78 expected after matching for relatedness. (b) In one river-water nanopore run, the repeats are joined to other DNA in 2 of 67 repeat-containing reads. The remaining 65 lack such joins, which argues against a short chromosomal tract of repeats in that sample.

**Limitations.** UG39 has not been shown to make the repeats, which could instead arise from an undetected mobile element or replication slippage. The UG39 gene went undetected in three-quarters of the samples containing the repeats.

- **Data:** Environmental long reads (D4); Public sequencing runs (D2); GenBank and GTDB (D1)
- **Inputs:** Spacers from public genomes, 16 chromosomal copies of the motif, raw reads from pure cultures of bacteria with UG39, and 61,610 public DNA libraries. Nanopore reads from a UK river (SRR25230097), four runs of Hong Kong sewage (PRJNA1207805), and four runs of sludge granules (PRJNA1224817).
- **Method:** Head-to-tail copies of the 20-nucleotide motif were sought in spacers, chromosomal loci, and DNA libraries. The product was predicted from the spacers and, as has been done for DRT2 and DRT10 homologs [6][13], from the RNA sequence. The number of array lineages with both a tandem-repeat spacer and UG39 was compared with the number expected after matching for relatedness. Each long read with the repeat was examined for other sequence attached to it.
- **Outputs:** The predicted repeat unit, observed and expected numbers of lineages with UG39, and numbers of libraries and nanopore reads containing the repeat.

### E4. The base composition of spacers likewise suggests that a second uncharacterized reverse transcriptase, UG9, makes DNA with only purines on one strand.

Some RTs make DNA without a template. Spacers taken from such DNA would be among the many that cannot be mapped to a source [14], but their base composition could still point to the enzyme. The DRT3 system is known to build an untemplated strand of alternating A and C [15], so it served as a reference. In a discovery set of public genomes, A-C repeat spacers (one break or up to three other end bases allowed) were indeed associated with DRT3, which was present in 12 of the 24 CRISPR array lineages with an A-C spacer but in only 0.9% of other lineages (Fig. 5a). Purine-only spacers were similarly associated with UG9, an RT that has a partner DNA polymerase. This RT was present in 8 of the 35 lineages with such a spacer but in only 0.2% of other lineages (Fig. 5b). In all, genomes with UG9 contained 12 purine-only spacers, compared with 0.03–0.17 expected from ordinary DNA acquisition. When the association was then examined in a test set of further genomes, purine-only spacers occurred in 2 of 21 lineages with UG9, compared with 19 of 45,989 without it (*P* = 0.00004). These results suggest that the spacers record a purine-only strand made by UG9.

![Under drawings that lead from each enzyme through its DNA strand to a spacer, two bar charts show that DRT3 is present in 50% of CRISPR array lineages with an A-C repeat spacer against 0.9% of others, and UG9 in 23% of lineages with a purine-only spacer against 0.2% of others.](figures/ev-composition-chart.svg)

**Fig. 5.** Purine-only spacers may record DNA made by the reverse transcriptase (RT) UG9. Bars show percentages of CRISPR array lineages (groups of related arrays) carrying each RT in the discovery genomes. Controls are lineages without the respective spacer type. (a) DRT3, which makes alternating A-C DNA, occurred in 12 of 24 lineages with an A-C repeat spacer, compared with 0.9% of controls. (b) UG9 occurred in 8 of 35 lineages with a purine-only spacer, compared with 0.2% of controls. In further genomes, the DRT3 association did not replicate, and the UG9 association remains unconfirmed.

**Limitations.** The spacers could instead come from ordinary purine tracts and accompany UG9 through shared ancestry. The association was only 2.5-fold within genera, and both supporting lineages in the test set were already known.

- **Data:** GenBank and GTDB (D1); Public sequencing runs (D2)
- **Inputs:** A discovery set of 383,874 public genomes, a test set of 372,608 further genomes, and raw reads from one bacterium with UG9.
- **Method:** Spacers that were purine-only or A-C over their whole length were counted by array lineage and compared with the numbers expected from ordinary DNA acquisition. The comparison within genera used one genome per GTDB species. Two exploratory screens for associations covered 1,805 pairings and 353,502 gene families, respectively. The purine cutoff and the pooling of subtypes that gave 8 of 35 lineages were also exploratory, whereas the list of test genomes and the threshold for support were specified in advance.
- **Outputs:** Observed and expected numbers of purine-only and A-C spacers, lineages with each kind of spacer with and without UG9 or DRT3, and P values for association.

## Validation

_None._

## Follow-ups

*If bacteria acquire CRISPR spacers from DNA made by their own stand-alone reverse transcriptases…*

### Q1. Do bacterial exonucleases limit CRISPR autoimmunity by clearing the cell’s surplus reverse-transcribed DNA?

Any cell that copies its RNA into DNA while monitoring for foreign DNA risks attacking itself. Spacers from a retron’s reverse-transcribed DNA could target the chromosome, so bacteria may need a counterpart to Trex1, a mammalian exonuclease that prevents autoimmunity and can degrade reverse-transcribed DNA [16]. One candidate is *Escherichia coli* exonuclease I (SbcB), which impedes prime editing [17], a technique that also writes such DNA into genomes. An answer could show whether bacteria and animals tolerate their own reverse transcriptases by similar means.

### Q2. Can spacers from DRT2’s DNA hold that defense in reserve until a phage disables Cas9?

Besides recognizing invaders, immune memory might control when other, costlier defenses act. The *Klebsiella pneumoniae* reverse transcriptase DRT2 halts infected cells by building a toxic gene from repeats [6] whose junctions are absent from the chromosome. Given a suitable motif (PAM), junction spacers found in *Prevotella* could let Cas9 suppress such a gene until a phage’s anti-CRISPR protein intervenes, much as an *Acinetobacter* CRISPR system keeps a toxin repressed [18]. The outcome could reveal whether these spacers simply disarm DRT2 or make it CRISPR’s backup.

## Data sources

### D1. GenBank and GTDB

Bacterial genomes with CRISPR arrays and reverse transcriptase genes, including *Streptococcus ruminantium*

- [GCF_021654535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021654535.1/)

### D2. Public sequencing runs

Sequence Read Archive runs and Logan assemblies, including those with *Neisseria* and *Streptococcus ruminantium* spacers

- [PRJNA800779](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA800779)
- [PRJNA675863](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA675863)
- [PRJEB36029](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB36029)
- [SRR25764600](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25764600)

### D3. Spacer acquisition reads

Spacers acquired by laboratory *Escherichia coli* BL21; the accession covers one of several studies

- [PRJNA625964](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA625964)

### D4. Environmental long reads

Nanopore reads from river water, sewage, and sludge granules

- [SRR25230097](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25230097)
- [PRJNA1207805](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207805)
- [PRJNA1224817](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1224817)

### D5. Phage and plasmid sequences

Viral and plasmid genomes from IMG/VR, UHGV, INPHARED, and PLSDB

### D6. PADLOC-DB and Pfam

Defense system and protein family profiles

- [PF00078](https://www.ebi.ac.uk/interpro/entry/pfam/PF00078/)
- [PF01867](https://www.ebi.ac.uk/interpro/entry/pfam/PF01867/)

## References

1. Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a type III RT-Cas1 fusion acquired RNA-derived spacers in vivo in an RT-dependent manner; in vitro, with Cas2, it ligated RNA into arrays before reverse transcription. [Link](https://doi.org/10.1126/science.aad4234)
2. Lee et al. 2023, Cell. “Mining metatranscriptomes reveals a vast world of viroid-like circular RNAs.” Found that the type III CRISPR system of *Roseiflexus*, which includes an RT, holds spacers matching RNA viruses and viroid-like circular RNAs. [Link](https://doi.org/10.1016/j.cell.2022.12.039)
3. Bhattarai-Kline et al. 2022, Nature. “Recording gene expression order in DNA by CRISPR addition of retron barcodes.” The study recorded the order of gene expression events in DNA by CRISPR-mediated addition of retron-derived barcodes. [Link](https://doi.org/10.1038/s41586-022-04994-6)
4. Zhang et al. 2026, Molecular Cell (preprint: bioRxiv, 2025). “Reverse transcribed ssDNA derepresses translation of a retron antiviral protein.” Co-expressing type VI Retron-Vpa2 with Cas1-Cas2 in *E. coli* yielded spacers enriched in a 63-nucleotide region, a signal absent with a catalytically dead RT. [Link](https://doi.org/10.1016/j.molcel.2026.09.026)
5. Tang et al. 2024, Science. “De novo gene synthesis by an antiviral reverse transcriptase.” In *Klebsiella pneumoniae* DRT2, the reverse transcriptase template-jumped on its ncRNA to make head-to-tail concatenated cDNA repeats, forming a stop-codon-less *neo* gene whose protein arrested growth. [Link](https://doi.org/10.1126/science.adq0876)
6. Wilkinson et al. 2024, Science. “Phage-triggered reverse transcription assembles a toxic repetitive gene from a noncoding RNA.” In *Klebsiella pneumoniae* DRT2, phage infection triggered reverse transcription of a 120-nt ncRNA template into tandem-repeat cDNA whose end-to-start junctions reconstituted a promoter and open reading frame. [Link](https://doi.org/10.1126/science.adq3977)
7. Mohr et al. 2024, Science Advances. “Mechanisms used for cDNA synthesis and site-specific integration of RNA into DNA genomes by a reverse transcriptase–Cas1 fusion protein.” In vitro, *Marinomonas mediterranea* RT-Cas1/Cas2 added short DNA tails to RNA protospacers and synthesized cDNA by several mechanisms, including snap-back priming from the template’s own 3′ end. [Link](https://doi.org/10.1126/sciadv.adk8791)
8. Zhang et al. 2021, Nucleic Acids Research. “Unique properties of spacer acquisition by the type III-A CRISPR-Cas system.” In *Streptococcus thermophilus*, type III-A adaptation acquired spacers PAM-independently, favoring host and plasmid regions able to form DNA secondary structures, suggesting structured DNA as preferred substrate. [Link](https://doi.org/10.1093/nar/gkab1193)
9. Nobrega et al. 2020, Nucleic Acids Research. “Prophages are associated with extensive CRISPR–Cas auto-immunity.” Surveyed self-targeting CRISPR spacers across over 100,000 bacterial genomes, finding them in one-fifth of CRISPR-carrying bacteria, often mapping to prophage regions. [Link](https://doi.org/10.1093/nar/gkaa1071)
10. Simon et al. 2019, Nucleic Acids Research. “Retrons and their applications in genome engineering.” This review of retron biology and genome-editing uses speculated, citing CRISPR-associated RTs possibly derived from retron-like RTs, that retrons might function in adaptive immunity or sequence integration. [Link](https://doi.org/10.1093/nar/gkz865)
11. Yang et al. 2026, mLife. “Prokaryotic defense systems: Diversity and evolutionary adaptation.” This review surveyed the diversity and evolutionary adaptation of prokaryotic defense systems, from surface barriers to innate and adaptive antiviral immunity. [Link](https://doi.org/10.1002/mlf2.70068)
12. Mestre et al. 2022, Nucleic Acids Research. “UG/Abi: a highly diverse family of prokaryotic reverse transcriptases associated with defense functions.” Systematically classified prokaryotic UG and Abi reverse transcriptases into 42 numbered groups in three classes, most linked to defense or mobile elements, four confirmed antiphage. [Link](https://doi.org/10.1093/nar/gkac467)
13. Tang et al. 2025, bioRxiv. “Antiviral reverse transcriptases reveal the evolutionary origin of telomerase.” Predicted the DNA products of DRT10 homologs from their noncoding RNA templates. [Link](https://doi.org/10.1101/2025.10.16.682844)
14. Vink et al. 2021, Genome Biology. “PAM-repeat associations and spacer selection preferences in single and co-occurring CRISPR-Cas systems.” Mapped roughly a third of over 200,000 CRISPR spacers to metagenomic targets, deriving subtype-specific PAMs, strand preferences, and evidence of spacers shared between co-occurring systems. [Link](https://doi.org/10.1186/s13059-021-02495-9)
15. Deng et al. 2026, Science. “Protein-templated synthesis of dinucleotide repeat DNA by an antiphage reverse transcriptase.” Showed that the DRT3 antiphage system synthesized alternating poly(GT/AC) double-stranded DNA, with Drt3b making the poly(AC) strand without any nucleic acid template. [Link](https://doi.org/10.1126/science.aed1656)
16. Stetson et al. 2008, Cell. “Trex1 Prevents Cell-Intrinsic Initiation of Autoimmunity.” Single-stranded DNA from endogenous retroelements accumulated in cells lacking Trex1, an exonuclease that could metabolize reverse-transcribed DNA and whose deficiency was linked to lethal autoimmunity. [Link](https://doi.org/10.1016/j.cell.2008.06.032)
17. Zhang et al. 2024, Nature Communications. “BacPE: a versatile prime-editing platform in bacteria by inhibiting DNA exonucleases.” In *Escherichia coli*, the exonuclease encoded by *sbcB* impeded prime editing, and deleting this gene along with two other exonuclease genes raised editing efficiency up to 100-fold. [Link](https://doi.org/10.1038/s41467-024-45114-4)
18. Wang et al. 2023, Nature Communications. “Associate toxin-antitoxin with CRISPR-Cas to kill multidrug-resistant pathogens.” An *Acinetobacter* type I-F CRISPR effector repressed the bactericidal RNA of CreTA, a kind of toxin–antitoxin module that induced dormancy or death when CRISPR was inactivated. [Link](https://doi.org/10.1038/s41467-023-37789-y)

## Related conjectures

- [105. A cyanobacterial CRISPR system may acquire spacers from foreign mRNA cleaved on translating ribosomes](../../02-gene-editors/105-reading-frame-in-crispr-spacers/conjecture.md)
- [140. Rare reverse transcriptase–Cas1 fusions lacking neighboring CRISPR arrays may insert whole genes between *dif*-like sites](../../02-gene-editors/140-rare-reverse-transcriptasecas1-module/conjecture.md)
- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)
- [131. Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts](../../02-gene-editors/131-animal-dna-in-crispr-arrays/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Natural CRISPR arrays may acquire spacers from DNA made by the antiphage reverse transcriptase DRT2 (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/243

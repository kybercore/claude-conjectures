---
id: 11
title: "Some *Bacteroides* with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "DNA modification", "DNA/RNA binding", "Immunity and defense", "Gut", "DNA-binding and RNA-binding proteins", "Modified bases", "Antiviral defense", "Microbiology", "PacBio HiFi", "defense systems", "Bacteroides gut and termite bacteria; side evidence from a Staphylococcus phage", "Microbes", "Genes and RNA", "Proteins", "DNA reads", "Genomes", "Protein databases"]
related: [126, 28, 129, 221]
version: 7
released_at: "2026-12-17T16:18:47Z"
source: "https://conjectures.claude.com/genome-gazing/11"
---

# 11. Some *Bacteroides* with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites

## Teaser

Guanine could join adenine and cytosine among the DNA bases methylated by bacteria.

## Significance if true

Many bacterial defense systems modify DNA at specific sequences, usually by methylating adenine or cytosine. If the conjecture is correct, the DNA in some *Bacteroides* with a cassette of predicted defense genes would bear a modification of unknown chemistry. One protein encoded by this cassette distantly resembles Trm1, an enzyme that methylates guanine in tRNA, and could do the same in DNA. Guanine would then join the bases that bacteria methylate to mark their genomes.

## Summary

Besides methylated adenine and cytosine [1], microbial DNA can contain modified guanines, such as 7-deazaguanine derivatives [2][3] and, in one phage, N7-methylguanine [4]. Even before its chemistry is known, a modification can reveal itself by causing sequencing errors at one motif. PacBio HiFi reads from some *Bacteroides* with a predicted defense cassette now show such errors, in which a single G or C is deleted from RGATCY (R, purine; Y, pyrimidine). These deletions affected 2.55% of sequenced copies of the motif in the *B. reticulotermitis* type strain, compared with 0.10–0.23% in ten relatives without the cassette. In *B. fragilis* isolates with the cassette, nanopore errors were also concentrated around the motif’s G at some sites, and inherited mutations accumulated at the same base pair. The RGATCY sites of some cassette-carrying *Bacteroides* may therefore bear an unidentified modification, which the cassette’s Trm1-like protein could install (Fig. 1a).

![Typical bacteria methylate A or C and give intact sequencing reads, whereas in some Bacteroides a cassette's Trm1-like protein may install an unidentified modification at or beside the G of RGATCY and a few reads lose a G or C, above bar charts showing more sequencing errors and more mutations at the motif's G:C pair with the cassette than without it.](figures/figure.svg)

**Fig. 1.** Some *Bacteroides* with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites (R = A/G, Y = C/T). (a) Typical adenine or cytosine methylation causes almost no PacBio HiFi sequencing errors, whereas the proposed modification would cause G or C deletions in a few reads. A cassette protein distantly resembling Trm1, which methylates guanine in tRNA, may install the proposed modification at or beside G. Solid lines mark observations and dashed lines mark proposals. Genes and reads are illustrative. (b) In HiFi reads, these deletions affect 2.55% of sequenced RGATCY copies in *B. reticulotermitis* and 1.39% in a *B. fragilis*-group genome, both with the cassette, compared with 0.10–0.23% in ten relatives without it (the bar shows the maximum). (c) In *B. fragilis*, 20 isolates with the cassette acquired 122 isolate-specific G-to-T mutations at the motif’s G:C pair, compared with 0.6 expected, whereas 17 isolates without the cassette acquired 18, compared with 2.3 expected.

## Outcome

_None._

## Evidence

### E1. PacBio HiFi reads show deletion errors at AGATCT, one form of RGATCY, in four *Bacteroides* cassette carriers but almost never in related noncarriers.

Because a modification can cause sequencing errors, each pass of a read over RGATCY was scored for the deletion of one G or C (Fig. 2a). Deletions affected 2.55% of passes in the *B. reticulotermitis* type strain and 1.39% in a second carrier, a *B. fragilis*-group genome from stool (Fig. 1b). Ten related noncarriers had a background rate of 0.10–0.23%, which almost disappeared at AGATCT, a form of RGATCY without error-prone GG or CC runs. At this hexamer, the ten noncarriers had no deletions in 81,313 passes, and an eleventh noncarrier had 2 in 16,952 (13 further noncarrier runs had 43 in 497,930). By contrast, four carriers, including the type strain and the *B. fragilis*-group genome, had deletions in 0.52–3.13% of passes over AGATCT (Fig. 2b). This difference does not appear to reflect sequence context, because it persisted when identical sites were compared within one species. Nor do the deletions appear to be polymorphisms, because they were spread over many sites and molecules, despite some clustering by site. They could instead come from known methylation, as N6-methyladenine [5] and N4-methylcytosine [6] have been reported at RGATCY. However, deletions affected only 0.007% of passes in DNA with N6-methyladenine made by the Dam methyltransferase. They were similarly rare (0.009% at AGATCT) in eight noncarriers whose methyltransferases, if active, would make N4-methylcytosine. In a search beyond *Bacteroides*, all eight further cassette carriers that could be scored had excess deletions (five at AGATCT, three at GGATCC only), whereas noncarrier contigs in the same runs had a deletion rate of 0.007% at AGATCT. Together, these results suggest an unidentified modification in the carriers.

![Beside an alignment of HiFi reads that lose a base, a range plot shows that 0.52% to 3.13% of passes over AGATCT lose a G or C in four Bacteroides cassette carriers, against none in ten related noncarriers, 0.012% in an eleventh and 0.009% in eight noncarriers with genes for N4-methylcytosine.](figures/ev-loss-chart.svg)

**Fig. 2.** Deletion errors in four *Bacteroides* carriers of a predicted defense cassette suggest an unidentified DNA modification. (a) PacBio HiFi reads can lose the G or C of AGATCT, one form of RGATCY, where R is a purine and Y is a pyrimidine. (b) The percentage of passes (one read crossing one site) with either deletion is compared between carriers and two controls. The bar spans the carriers’ range of 0.52–3.13%. Related noncarriers lack the cassette, and the methylation control comprises eight noncarriers whose methyltransferases, if active, would make N4-methylcytosine.

**Limitations.** The deletions could reflect run quality or DNA preparation rather than a modification. The comparison with stool noncarriers across all RGATCY sites was inconclusive, because three of four noncarriers exceeded the expected background deletion rate.

- **Data:** JCM HiFi isolate reads (D1); Stool HiFi metagenomes (D2); GTDB release 232 (D6)
- **Inputs:** Revio isolate reads (PRJDB20694) came from *B. reticulotermitis* JCM 10512 (DRR723560) and six Bacteroidales noncarriers (DRR723583, DRR723558, DRR723544, DRR723753, DRR723733, DRR723604). Sequel II stool metagenomes (PRJNA1052403) contained the *B. fragilis*-group carrier and two noncarriers in one run (SRR27281043, a second deposit of SRR13392931 from another project) and two noncarriers of that carrier’s species (SRR27281028, SRR27281026). Separate counts used two further *B. fragilis* carriers, also from stool (SRR27281024, SRR15489009), one *B. fragilis* noncarrier (SRR27281039), eight genomes with genes for N4-methylcytosine, and native (ERR12303947) and amplified (ERR14749985) libraries of the sponge sample. Names follow GTDB release 232.
- **Method:** A custom program located each site by its unique flanks and called single-nucleotide deletions against the majority read sequence. A metagenome site was counted if it had at least five passes and agreed with the reference, and one read in five was used for the *B. fragilis*-group carrier. Controls included the motifs RGTACY and YGATCR in the same genomes, a reference-free count, and simulated deletions. RGATCY thresholds were specified in advance for the type strain (at least 1% of passes, although a screen of read errors had already shown 2.5–3.7% in this strain), the *B. fragilis*-group carrier (at least 0.3%), and their controls. The comparisons at AGATCT were exploratory.
- **Outputs:** Deletion rates at RGATCY, AGATCT, and control motifs were recorded for two carriers and ten noncarriers, with identical-site comparisons and dispersion by read and site. AGATCT rates were recorded for the remaining genomes.

### E2. Gene comparisons link the deletion errors in two *Bacteroides* genomes to the cassette, whose Trm1-like protein is a candidate for the modifying enzyme.

The modifying enzyme should be shared by genomes with excess HiFi deletion errors and missing from relatives without them. The *B. reticulotermitis* type strain and the *B. fragilis*-group carrier, which both have the errors, shared 67 proteins that were not found in two *Bacteroides* noncarriers. The only candidate methyltransferase among the 67 was the cassette’s Trm1-like protein, but the list also included other cassette proteins, such as a HerA-like ATPase, so it cannot single out one gene. Evidence on the Trm1-like gene itself comes from other microbes. Ten closely related strains from one sponge sample have this gene but lack *herA* and its conserved partner, *nurA* [7], and their pooled reads still had deletion errors at GGATCC, one form of RGATCY. In addition, an uncultured seaweed bacterium with the gene had deletions in 9.4% of read passes over GGATCC but in only 0.01% of those over AGATCT, so its motif is narrower than that of *Bacteroides*. However, this bacterium also carries *herA* and *nurA* homologs beside the gene, so it links the errors to the cassette rather than to the Trm1-like gene alone.

**Limitations.** Another protein could cause the errors, because the Trm1-like gene has not been knocked out or heterologously expressed. The bacterial Trm1-like proteins had no Trm1 domain recognized by Pfam, so any resemblance is distant.

- **Data:** JCM HiFi isolate reads (D1); Stool HiFi metagenomes (D2); Bacteroides reference proteomes
- **Inputs:** Proteins came from the type strain (DRR723560), the *B. fragilis*-group carrier (SRR27281043), and the noncarriers *B. fragilis* NCTC 9343 and *B. nordii* JCM 12987. Reads came from six noncarrier isolates, two stool runs without the cassette (SRR27281028, SRR27281026), one with it (SRR27281024), and the seaweed bacterium (SRR35846948). The queries were 23 Trm1-like proteins, four cassette proteins, and fifteen 30-mers from the 7.8-kb cassette contig.
- **Method:** Domains were assigned with Pfam, and homologs were identified with DIAMOND and tblastn, requiring at least 50% identity for shared proteins and 40% for IbrA. Noncarriers were checked for the cassette by translated searches of isolate reads and by exact 30-mer matches in stool reads, with type-strain reads as a positive control. For the seaweed bacterium, a separate program counted any deletion at the site per pass (one read crossing one site).
- **Outputs:** Cassette genes and phosphorothioation genes were recorded for each genome, and the proteins shared by the two carriers were screened for methyltransferase domains.

### E3. Nanopore errors in cassette-carrying *B. fragilis* concentrate around the G of some RGATCY sites, and inherited mutations accumulate at the same base pair.

HiFi reads merge the two DNA strands and therefore do not show which nucleotide is modified, whereas nanopore reads come from single strands. At RGATCY sites flanked by A or T, nanopore reads from cassette-carrying *B. fragilis* had excess errors around the G but little or no excess at the C. In three carrier runs, this G was deleted in 20 per 1,000 reads, compared with 3 per 1,000 in two noncarriers and 13 and 15 per 1,000 in two others. A modification can also leave a heritable trace by making its base pair prone to mutation [8]. Consistent with such a trace, the genomes of 20 carrier isolates had acquired 122 isolate-specific G-to-T substitutions at the motif, where only 0.6 were expected (Fig. 1c). The excess was much smaller in 17 noncarriers, which had 18 substitutions where 2.3 were expected. In a separate analysis, all ten near-clonal lineages with the Trm1-like gene met a threshold for this excess, against 22 of 333 without the gene. Together, the read errors and mutations support a modification at or beside the G in *B. fragilis* strains with the cassette.

**Limitations.** The modification need not be on guanine, because other modifications can cause similar errors or mutations [8]. The G-deletion excess was weaker than expected in a wider isolate set, and some noncarriers exceeded every carrier.

- **Data:** Nanopore sequencing reads; Illumina short reads; Ion Torrent reads; PacBio reads
- **Inputs:** Nanopore reads came from five carriers (six runs on R9 pores), three carrier isolates (R10.4.1 pores), *Salmonella* with phosphorothioate (R9 pores, PRJNA801225), and, for the wider comparison, 165 isolates (PRJNA1372458). Substitutions were counted in 20 carrier and 17 noncarrier isolates and, separately, in 2,031 genomes from 343 near-clonal lineages. Short reads came from six *B. fragilis* carriers and the *B. reticulotermitis* type strain (Ion Torrent, DRR003174; Illumina, SRR10873106). PacBio data included single-pass (non-HiFi) reads of one *B. fragilis* carrier and HiFi reads of moss (ERR16908876) and sponge (ERR15903773) samples.
- **Method:** A custom program counted deletions and miscalls at the motif on each platform, with noncarriers from the same projects as nanopore controls. Nine nanopore runs of carriers were counted over all sites, and five of them and one further run were split by flanking sequence. The G deletion rate at A/T-flanked sites was measured in three runs on R10 pores. In the lineage analysis, G-to-T substitutions were compared between motif sites and control sites. The threshold for this comparison, the twofold G-to-T limit, and the threefold criterion for G deletions were specified in advance, whereas the comparison within carrier lineages was exploratory.
- **Outputs:** G deletions per 1,000 nanopore reads and observed and expected G-to-T substitutions were recorded, together with the presence or absence of a signal for each carrier and platform.

### E4. PacBio kinetics in a *Flagellimonas* strain and a phage, both with a Trm1-like gene, show the polymerase stalling chiefly opposite the G of GATC-containing sites.

A modified nucleotide can reveal its position by stalling the sequencing polymerase. In *Flagellimonas lutaonensis*, a cassette carrier in the same phylum as *Bacteroides*, stalls occurred at a small fraction of RGATCY sites but rarely at other GATC sites. Most RGATCY stalls recurred every time the same molecule was reread (77 of 129), whereas few at a control motif did (4 of 132). Stalls were far more common in a *Staphylococcus hyicus* phage that encodes a distant relative of the Trm1-like protein. Free phage DNA, unlike the integrated prophage or host chromosome, stalled the polymerase in most passes over GATC (883 of 1,384), compared with 2–5% of passes over seven other sequences. Of 1,621 PacBio samples in one search, only this phage and *F. lutaonensis* showed this pattern of stalling, chiefly opposite the G. On affected phage molecules, the polymerase waited about 600 times longer than usual at this position, in a pattern unlike those of N6-methyladenine, N4- and 5-methylcytosine, 7-deazaguanine, and phosphorothioate. The closest published pattern is that of O6-methylguanine [9], which should favor incorporation of T, but the polymerase incorporated C in 95% of passes. Some purified polymerases [10], although not all [11], also incorporate C when guanine is methylated at N2, the atom that Trm1 modifies in tRNA. Together, these kinetics fit a modified guanine in the phage.

**Limitations.** Polymerase stalls in other organisms do not establish a modified guanine in *Bacteroides*. Nanopore errors at the G affected only a minority of *S. hyicus* phage molecules and resembled those of a strain with N6-methyladenine.

- **Data:** Staphylococcus hyicus genome (D4); Flagellimonas genome and reads (D3); PacBio sequencing runs
- **Inputs:** PacBio reads came from *F. lutaonensis* CC-HSB-11 (SRR1822665; chromosome NZ_CP011071.1), from *S. hyicus* NCTC10350 and its phage (ERR1140964; chromosome NZ_LS483304.1), and from one other phage with a Trm1-like gene. Short reads came from 16 such phages, and nanopore reads came from 16 *S. hyicus* genomes with the gene. The search for the stall pattern used single-pass (non-HiFi) reads of 1,621 PacBio samples.
- **Method:** A custom program counted stalls per pass (one read crossing one site) at GATC-containing hexamers and control sequences. The stall was located within the motif from polymerase timing on 384 affected phage molecules and at *F. lutaonensis* sites that stalled on other passes. In *F. lutaonensis*, recurrence after one stall was counted per molecule and site, with YGATCR as the control motif, and the frequency of tenfold longer waits was the measure specified in advance.
- **Outputs:** The fraction of passes with a stall and the position of the stall were recorded for both genomes. Stall duration was recorded for the phage, and stall recurrence and tenfold longer waits were recorded for *F. lutaonensis*.

## Validation

_None._

## Follow-ups

*If some Bacteroides with a predicted defense cassette bear an unidentified DNA mark at RGATCY…*

### Q1. Do scattered marks protect the whole chromosome by restraining a nuclease that travels along DNA?

Classical restriction systems mark nearly every target site, so sparse marks would imply another way to recognize self. The bacterial Dnd marking module modifies only 12% of its sites [12] in one *Escherichia coli* strain, and the often independent Dnd restriction module, like the cassette, can include a HerA/FtsK-type ATPase [13]. If the cassette’s ATPase drives a nuclease along DNA, even the seemingly sparse marks in *Flagellimonas* might restrain the nuclease, as Chi sequences restrain a repair nuclease [14] in *Bacillus subtilis*. An answer could show how one mark shields many unmarked sites.

### Q2. Do cassette carriers need a damage-bypass polymerase to copy their own marked DNA?

A protective mark that behaves like DNA damage would force a trade-off between defense and replication. RGATCY sites in *Flagellimonas* DNA hint at this cost, sometimes stalling a sequencing polymerase. An *Escherichia coli* polymerase readily passes one methyl on guanine’s amino group [15], but if the Trm1-like protein adds two, as archaeal Trm1 does in tRNA [16], carriers might need DinB, a polymerase that copies past a larger lesion on that group [17] in *E. coli*. Such dependence could show that damage tolerance shapes which marks bacteria adopt.

## Data sources

### D1. JCM HiFi isolate reads

PacBio Revio HiFi reads of *Bacteroides reticulotermitis* JCM 10512 and six cassette-less Bacteroidales

- [PRJDB20694](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB20694)
- [DRR723560](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723560)
- [DRR723583](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723583)
- [DRR723558](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723558)
- [DRR723544](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723544)
- [DRR723753](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723753)
- [DRR723733](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723733)
- [DRR723604](https://www.ncbi.nlm.nih.gov/sra/?term=DRR723604)

### D2. Stool HiFi metagenomes

PacBio Sequel II HiFi reads of human stool with a *B. fragilis*-group cassette carrier and controls

- [PRJNA1052403](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1052403)
- [SRR27281043](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281043)
- [SRR27281028](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281028)
- [SRR27281026](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281026)
- [SRR27281024](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27281024)

### D3. Flagellimonas genome and reads

*Flagellimonas lutaonensis* CC-HSB-11 chromosome and PacBio reads

- [NZ_CP011071.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP011071.1)
- [SRR1822665](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1822665)

### D4. Staphylococcus hyicus genome

*Staphylococcus hyicus* NCTC10350 chromosome and PacBio reads, host of the gene-carrying phage

- [NZ_LS483304.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_LS483304.1)
- [ERR1140964](https://www.ebi.ac.uk/ena/browser/view/ERR1140964)

### D5. Type strain Illumina reads

Illumina reads of the *B. reticulotermitis* type strain used to look for a signal at the motif

- [SRR10873106](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10873106)

### D6. GTDB release 232

Genome Taxonomy Database names, genomes, and proteomes used for naming

## References

1. Blow et al. 2016, PLoS Genetics. “The Epigenomic Landscape of Prokaryotes.” Across 230 bacterial and archaeal methylomes, 858 methylated motifs were found, with modifications typed as m6A (75%), m4C (20%), or m5C (5%). [Link](https://doi.org/10.1371/journal.pgen.1005854)
2. Thiaville et al. 2016, Proceedings of the National Academy of Sciences. “Novel genomic island modifies DNA with 7-deazaguanine derivatives.” 7-deazaguanine derivatives were detected in DNA of *Salmonella enterica* Montevideo and other bacteria carrying the *dpd* genomic island, apparently serving restriction-modification. [Link](https://doi.org/10.1073/pnas.1518570113)
3. Hutinet et al. 2019, Nature Communications. “7-Deazaguanine modifications protect phage DNA from host restriction systems.” Phage genomes carried dPreQ0, dPreQ1, dADG, or dG+ replacing up to about 32% of guanines, and DpdA-dependent modification protected phage DNA from restriction enzymes. [Link](https://doi.org/10.1038/s41467-019-13384-y)
4. Weigele and Raleigh 2016, Chemical Reviews. “Biosynthesis and Function of Modified Bases in Bacteria and Their Viruses.” This review covers *Shigella* phage DDVI, whose DNA carries 7-methylguanine written by a phage-induced methylase (Nikolskaya et al. 1976, 1979). [Link](https://doi.org/10.1021/acs.chemrev.6b00114)
5. Tisza et al. 2023, Nature Communications. “Roving methyltransferases generate a mosaic epigenetic landscape and influence evolution in *Bacteroides fragilis* group.” Native and amplified nanopore reads gave methylation motifs for 268 isolates of the *B. fragilis* group, including RGATCY, typed as 6mA in *B. fragilis*. [Link](https://doi.org/10.1038/s41467-023-39892-6)
6. Ding et al. 2023, Nucleic Acids Research. “PacBio sequencing of human fecal samples uncovers the DNA methylation landscape of 22 673 gut phages.” PacBio sequencing of 22 673 gut phage genomes called RGATCY (n=2676) the second most frequent 4mC motif, after GCAACT. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10711547/)
7. Iyer et al. 2004, Nucleic Acids Research. “Comparative genomics of the FtsK-HerA superfamily of pumping ATPases: implications for the origins of chromosome segregation, cell division and viral capsid packaging.” Genomic context analysis predicted a distinct NurA-superfamily nuclease as the likely endonuclease of a novel restriction-modification system, and *herA* formed a conserved operon with *nurA*. [Link](https://doi.org/10.1093/nar/gkh828)
8. Cherry 2021, mBio. “Extreme C-to-A Hypermutation at a Site of Cytosine-N4 Methylation.” A *Salmonella* restriction-modification system with a cytosine-N4 methyltransferase raised C-to-A mutation (G-to-T on the other strand) about 500-fold at its methylated cytosine, whereas two other *Salmonella* N4 methyltransferases had no such dramatic effect. [Link](https://doi.org/10.1128/mBio.00172-21)
9. Clark et al. 2011, Genome Integrity. “Direct Detection and Sequencing of Damaged DNA Bases.” O6-methylguanine gave a very strong kinetic signal in single-molecule real-time sequencing. [Link](https://doi.org/10.1186/2041-9414-2-10)
10. Choi and Guengerich 2004, Journal of Biological Chemistry. “Analysis of the Effect of Bulk at N2-Alkylguanine DNA Adducts on Catalytic Efficiency and Fidelity of the Processive DNA Polymerases Bacteriophage T7 Exonuclease- and HIV-1 Reverse Transcriptase.” N2-methylguanine lowered the efficiency of dCTP incorporation about 1,000-fold but was bypassed, whereas larger N2 groups blocked the polymerases. [Link](https://pubmed.ncbi.nlm.nih.gov/14985330/)
11. Lim et al. 2012, Chemical Research in Toxicology. “Effects of N2-Alkylguanine, O6-Alkylguanine, and Abasic Lesions on DNA Binding and Bypass Synthesis by the Euryarchaeal B-Family DNA Polymerase Vent (exo–).” Opposite N2-methylguanine, the archaeal B-family polymerase Vent (exo−) inserted G about 3-fold more efficiently than C, whereas Dpo4 favored C. [Link](https://doi.org/10.1021/tx300168p)
12. Cao et al. 2014, Nature Communications. “Genomic mapping of phosphorothioates reveals partial modification of short consensus sequences.” In *Escherichia coli* B7A, the Dnd restriction-modification system placed its phosphorothioate mark at only 12% of 40,701 possible sites. [Link](https://doi.org/10.1038/ncomms4951)
13. Rakesh et al. 2024, Nucleic Acids Research. “Reappraisal of the DNA phosphorothioate modification machinery: uncovering neglected functional modalities and identification of new counter-invader defense systems.” Comparative genomics identified a HerA/FtsK ATPase domain in variants of DndH, part of the Dnd module that restricts invading DNA and is commonly decoupled from the marking module. [Link](https://doi.org/10.1093/nar/gkad1213)
14. Gilhooly and Dillingham 2014, Nucleic Acids Research. “Recombination hotspots attenuate the coupled ATPase and translocase activities of an AddAB-type helicase–nuclease.” The *Bacillus subtilis* helicase-nuclease AddAB traveled along DNA and slowed after recognizing Chi, a sequence known to weaken AddAB’s cutting of one strand. [Link](https://doi.org/10.1093/nar/gku188)
15. Yasui 2001, Nucleic Acids Research. “Translesional synthesis on a DNA template containing N2-methyl-2′-deoxyguanosine catalyzed by the Klenow fragment of Escherichia coli DNA polymerase I.” The Klenow fragment of *Escherichia coli* DNA polymerase I stalled slightly before N2-methylguanine but readily completed synthesis past it. [Link](https://doi.org/10.1093/nar/29.9.1994)
16. Ihsanawati et al. 2008, Journal of Molecular Biology. “Crystal Structure of tRNA N2,N2-Guanosine Dimethyltransferase Trm1 from Pyrococcus horikoshii.” Structures of *Pyrococcus horikoshii* Trm1 suggested how the enzyme adds one and then a second methyl to the amino group (N2) of a tRNA guanine. [Link](https://doi.org/10.1016/j.jmb.2008.08.068)
17. Yuan et al. 2008, Proceedings of the National Academy of Sciences. “Efficient and accurate bypass of N2-(1-carboxyethyl)-2′-deoxyguanosine by DinB DNA polymerase in vitro and in vivo.” In *Escherichia coli*, DinB was the main polymerase that bypassed N2-carboxyethylguanine, a weakly mutagenic DNA lesion formed by a byproduct of glycolysis. [Link](https://doi.org/10.1073/pnas.0711546105)

## Related conjectures

- [126. Some tailed phages may modify specific DNA motifs using a radical SAM enzyme](../../01-genetic-codes/126-phage-dna-modification/conjecture.md)
- [28. A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine](../../01-genetic-codes/028-signs-of-modified-adenine-in-viral-dna/conjecture.md)
- [129. The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site](../../02-gene-editors/129-dna-methylation-at-a-distance/conjecture.md)
- [221. Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages](../../01-genetic-codes/221-a-nearly-guanine-free-dna-strand/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some *Bacteroides* with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/11

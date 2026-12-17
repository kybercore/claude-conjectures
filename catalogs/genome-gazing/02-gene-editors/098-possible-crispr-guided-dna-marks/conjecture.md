---
id: 98
title: "Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Phages", "DNA modification", "RNA-guided systems", "Immunity and defense", "CRISPR", "Phages and archaeal viruses", "Modified bases", "Guide RNAs", "Microbiology", "Virology", "Nanopore sequencing", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [218, 6, 272, 126]
version: 3
released_at: "2026-12-17T16:19:53Z"
source: "https://conjectures.claude.com/genome-gazing/98"
---

# 98. Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA

## Teaser

RNA-guided DNA modification would occur in bacteria as well as in plants and animals.

## Significance if true

In bacterial CRISPR immunity, guide RNAs direct Cas9 or the Cascade complex to matching sequences in phages and other invaders, whose DNA is then cut. No natural CRISPR system is known to mark this DNA chemically. If the conjecture is correct, enzymes encoded by some invaders would use the host’s Cas9 or Cascade to place such a mark, leaving the DNA uncut. RNA would thus direct DNA modification in bacteria, as it does in plants and animals.

## Summary

A role in DNA modification has been proposed for type IV-B CRISPR systems [1] and for invader loci that encode the candidate enzyme IbrAB with an SNF2-family motor [2]. DNA modification can cause errors, or misreads, in single-molecule sequencing (Fig. 1a). Public nanopore and PacBio data now show that the DNA of several IbrAB-encoding invaders is misread at guided PAMs, the protospacer adjacent motifs beside sequences that match host guides. In one nanopore run of the bacterium *Anaerocolumna aminovalerica*, only 7% of reads pooled over five Cascade-guided PAMs were correct, compared with 87% at unguided controls, and Illumina reads argued against sequence variants as the cause. At eight sites in a pig-gut phage, misreads were frequent only when a matching Cas9 guide was present (Fig. 1b). In another phage, misreads occurred in native DNA but rarely in PCR-amplified DNA, which lacks modifications. Invader enzymes may thus use host Cas9 or Cascade to chemically mark guide-matched DNA that would otherwise be cut (Fig. 1a).

![Host Cas9 or Cascade leads to cut DNA in a typical invader but, joined by the enzymes of an IbrAB-encoding invader, may instead leave a chemical mark at the PAM, and bars show frequent misreads at guided PAMs, few at unguided controls and none in 27 PCR-amplified reads.](figures/figure.svg)

**Fig. 1.** Some phages and mobile elements may redirect host CRISPR systems from cutting to chemically marking DNA. (a) Cas9 or Cascade normally triggers cleavage of guide-matched DNA beside a protospacer adjacent motif (PAM, yellow). In the proposed pathway (dashed), untested invader enzymes, including SNF2 and IbrAB, instead act with the same host complex to mark this guided PAM (star), leaving DNA uncut. Sequencing errors (misreads, crosses) could reflect either this mark or damage. (b) In the bacterium *Anaerocolumna*, 93% of nanopore reads were misread at guided PAMs, against 13% at control sites that no guide matches. In a pig-gut phage, 90–92% (lower value plotted) were misread at guided PAMs, compared with 10% at identical sites in a gut lacking the matching guide. (c) At two Cas9-guided PAMs in another phage, misreads occurred in 48 of 172 PacBio reads (28%) of native DNA but in none of 27 reads of the PCR-amplified control, which lacks modifications and was sampled in a different month.

## Outcome

_None._

## Evidence

### E1. Pooled nanopore reads of an *Anaerocolumna* isolate are rarely correct at Cascade-guided PAMs, although Illumina reads show a single sequence at each site.

The type I-C (Cascade) guides of one *Anaerocolumna aminovalerica* isolate match five guided sites, three imperfectly, in or just beyond an integrated mobile element. This element carries candidate DNA-modification genes encoding a putative adaptor protein, an SNF2-family motor, and two possible modifying enzymes, IbrAB and a methylase. At the PAMs beside the five matches (guided PAMs), only 7% of pooled nanopore reads were correct (Fig. 2a), compared with 87% at unguided controls. Such misreads could reflect either chemically altered DNA or sequence variants, but variants would agree between strands and appear in Illumina reads. Instead, the misreads differed between strands, and Illumina reads showed one sequence at each site (Fig. 2b). At three sites, this sequence unexpectedly differed from the nanopore assembly, but correcting these presumed assembly errors did not remove the misreads. These results indicate that variants, mixed strains, and misassembly do not explain this isolate’s misreads. The enrichment of misreads at guided PAMs instead suggests guide-directed damage or an unidentified mark, which is assumed to be a modified base. A calf-gut *Sodaliphilus* prophage with similar candidate genes showed a different anomaly, an excess of Illumina read ends at all 12 TTC PAMs guided by one type I-C array (1,212 read ends, compared with 382 expected). This excess could likewise reflect damage or a mark that makes the DNA fragile.

![Nanopore reads are 7% correct in the bar for five guided PAMs and 87% correct in the bar for 105 unguided controls, while crosses mark different misreads on the two nanopore strands and check marks show that Illumina reads agree.](figures/ev-culture-chart.svg)

**Fig. 2.** Pooled nanopore reads of one *Anaerocolumna* isolate are rarely correct at guided PAMs, the protospacer adjacent motifs beside sequences matching Cascade guides. (a) Across ten nucleotides, 51 of 733 reads (7%) were correct at guided PAMs, against 11,671 of 13,435 (87%) at unguided controls, which no guide matches. Only three of five guided PAMs were misread more often than every unguided control. (b) Illustrative reads show that nanopore misreads (crosses) differ between strands, whereas Illumina reads give one sequence (check marks). Sequence variants would instead agree between strands and appear in Illumina reads.

**Limitations.** The misreads could reflect damage, Cascade leftovers, or repaired cuts [3] rather than a mark. Many other guided PAMs, including 41 in *Sodaliphilus*, showed no excess read ends; one did in a *Bifidobacterium* lacking the candidate genes.

- **Data:** SRA nanopore and Illumina reads; NCBI BioProject/BioSample records
- **Inputs:** One *A. aminovalerica* isolate (PRJNA1305322, SAMN50590773), its MinION (SRR34988030) and MiSeq (SRR35295652) runs, and a 130-kb window of its nanopore assembly. For *Sodaliphilus*, 12 sheared calf-gut Illumina libraries. For the PacBio control, *P. aeruginosa* runs SRR6799378, SRR6807658, SRR6807659, and SRR3666044, with Illumina runs SRR6799377, SRR3112343, and SRR32806072 to confirm guides and targets. For comparison, PacBio runs of three carriers of candidate genes, *Photorhabdus asymbiotica* DSM 15149 (SRR7140807, SRR6942620), *Actinobacillus lignieresii* NCTC 10568 (ERR768062), and *Pasteurella multocida* NCTC 8489 (ERR759477).
- **Method:** The five guided PAMs (TTC) lie beside two exact guide matches and three with two to six mismatches. A custom program scored nanopore reads by strand across ten nucleotides (−8 to +2) at these PAMs and at 105 unguided controls, 93 of which share six to eight nucleotides with a guided site. Illumina bases were counted from −12 to +6 at the guided PAMs and at 500 random sites. This base count was specified in advance, whereas the ten-nucleotide score and 73 of the controls were exploratory. The assembly was corrected from Illumina reads at eight positions, under a rule defined after nanopore counting. In *Sodaliphilus*, read 5′ ends at PAMs were compared with expected counts. In the PacBio control, lengthened C runs at CC PAMs were counted in raw passes at guided and unguided sites.
- **Outputs:** Fraction of correct nanopore reads per site and strand. Illumina minor-base frequency, assembly corrections and read ends per site.

### E2. Nanopore reads of a *Flavobacterium columnare* prophage extend the pattern to Cas9, with frequent misreads on both strands at all six guided PAMs.

*F. columnare* ATCC 49512 carries a prophage whose candidate DNA-modification genes encode SNF2, IbrAB [2][4], and a putative Cas9 adaptor. The strain’s Cas9 guides target this prophage [5] at nine sites, six of which are close matches beside a PAM. In nanopore data from a mock microbial community, reads assigned to this strain were correct at these six guided PAMs only 0.11–0.42 times as often as in flanking DNA, depending on site and strand. By contrast, this ratio was 0.84–1.19 at the other three targets, and its median was near 1 at 181 unguided controls. The two strands mostly gave different errors at the guided PAMs, which argues against sequence variants as the cause. A similar pattern appeared on both strands in another bacterium, group B *Streptococcus*, where strains with the candidate genes and intact *cas9* showed misreads in all seven strain–target combinations with a matching guide. The same sequences were not misread in any of 21 combinations without the guide, and one strain without the candidate genes did not show misreads. In both species, misreads at these targets thus coincided with a close guide match beside a PAM.

**Limitations.** The misreads could reflect DNA damage at bound Cas9 [6][7] rather than chemical marking. One phage lineage carrying the candidate genes kept apparent marks after over 20 doublings on a host without matching guides.

- **Data:** NCBI RefSeq genome; SRA GridION mock-community reads
- **Inputs:** The *F. columnare* ATCC 49512 genome (NC_016510.2, GCF_000240075.2), GridION mock-community run SRR23653020 (1,572,207 reads, PRJNA868201) and low-coverage run SRR37171797. Reads of group B *Streptococcus* strains (five targets in six strains) and a separate run with an SNF2 frameshift (ERR3468095). Virion reads of phage V156 grown on *F. columnare* B245, and reads of B245 alone (PRJNA842198).
- **Method:** The unnamed mock-community strain was identified by its guides and sequence, and misreads at the methylation motif GGCC were used to confirm that its DNA was native. Custom programs matched the 42 type II-C guides to the prophage (about 40 kb). A target was counted as guided if it had at most one mismatch and lay beside the PAM NNNNNTAAA [8]. Unguided controls shared seven nucleotides with a guided site. For each site and strand, the number of reads with the exact 17-mer over the PAM was divided by the corresponding number in flanking DNA. The frameshift run was scored by excess read ends at guided sites.
- **Outputs:** Ratio of correct reads at the PAM to correct reads in flanking DNA, per site and strand.

### E3. Nanopore reads of one phage in two pig guts show misreads that follow the guides of a Cas9 array rather than the local DNA sequence.

To separate the effect of a guide from that of local sequence, two strains of one phage were compared between nanopore metagenomes (gut 1 and gut 2) that contain different CRISPR arrays. The strains are about 97.5% identical, and both carry candidate DNA-modification genes, which encode SNF2, IbrAB, and a putative Cas9 adaptor. Targets of array 1, a type II-C array from gut 1, were misread at 16 of 17 sites in that sample but at only 1 of 15 sites in gut 2 (Fig. 3). Conversely, targets of array 2B, which was chosen from gut 2, were misread at all 18 sites in that sample but at only 3 of 15 sites in gut 1 (Fig. 3). The contrast persisted at eight sites that are identical in the two strains, where 8–10% of reads were correct in the sample with the guide, compared with 90% in the sample without it (Fig. 1b). Moreover, the misreads centered on the PAM, eight nucleotides from the Cas9 cut site, and read ends did not accumulate at the cut site itself. Together, these results tie the misreads at these targets to the guides of one array per sample and argue against cleavage as their cause.

![Two pairs of bars, each bar under a drawing of phage DNA and a nanopore read, show that nearly all phage targets are misread in the pig gut that has their Cas9 guides (16 of 17 for array 1, 18 of 18 for array 2B), against few in the other gut (1 of 15 and 3 of 15).](figures/ev-swap-chart.svg)

**Fig. 3.** Nanopore misreads at these phage targets follow the Cas9 guides in two pig-gut metagenomes. Drawings show typical reads at the protospacer adjacent motif (PAM). Bars give the percentage of sites misread, meaning that most reads of each strand were incorrect. Each CRISPR array’s control is the gut lacking that array. Array 1 targets (left) were misread at 16 of 17 sites in gut 1 versus 1 of 15 in the control. Array 2B targets (right) were misread at all 18 sites in gut 2 versus 3 of 15 in the control. Array and phage strain are confounded.

**Limitations.** Phage strain differences could explain the misreads, because strain and CRISPR array are confounded in this two-sample comparison. A low-coverage sample with both matching guides and the candidate DNA-modification genes lacked the expected misreads.

- **Data:** ENA pig-gut nanopore metagenomes; SRA pig-gut Illumina metagenomes
- **Inputs:** Six pig-gut nanopore runs of five samples from one institute (PRJEB88111, PRJEB86838), comprising PromethION runs ERR15939764 (gut 1) and ERR15939766 (gut 2), GridION runs ERR14721148 and ERR14721203 (one sample at two multiplexing levels), and low-coverage runs ERR15934725 and ERR15935830. Twelve Illumina pig-gut metagenomes from another laboratory (PRJNA1421978).
- **Method:** Arrays were reconstructed from individual reads, and array 2B was chosen from three. A custom program matched each run’s guides to its copy of the 36-kb phage, allowing up to two mismatches, and scored reads by strand in ten-nucleotide windows between exact flanking matches. A site was counted as identical if the two strains matched across 46 nucleotides; the eight sites, four per array, were rescored in a 22-nucleotide window with strands pooled, using 12% of the gut 2 reads. The phage was also scanned for misreads without regard to guides, and it was linked to its host by methylation motifs shared with the array’s contig. PAM or seed changes and the ends of Tn5-made fragments were counted in the Illumina reads. The choice of array 2B was exploratory.
- **Outputs:** Fraction of correct reads per site, strand, and position. Number of misread sites per array and sample.

### E4. PacBio data from an anaerobic digester show misreads in native DNA but rarely in amplified DNA, and a wider survey associates misreads with candidate DNA-modification genes.

In an anaerobic digester, two phages share an identical pair of type II-A Cas9 targets. Phage A carries candidate DNA-modification genes encoding SNF2, IbrAB, and a putative Cas9 adaptor, whereas phage B lacks them, apart from a distant SNF2 homolog. In native DNA sampled in January, the targets were misread in 48 of 172 phage A reads but in none of 166 phage B reads, a contrast that recurred in October (Fig. 4a). Because sequence context alone can mimic modification in PacBio kinetics [9], native DNA was compared with PCR-amplified DNA, which retains the sequence but loses modifications. In amplified DNA from another month, none of 27 phage A reads was misread at the two targets (Figs. 1c, 4a), and misreads were rare across a wider set of guided PAMs. The misreads thus appear to reflect a property of native DNA. Their relation to invader genes was examined in an exploratory survey of 265 PacBio runs, mostly metagenomes and including this digester, in which either *ibrAB* or type IV CRISPR genes were counted as candidate genes. Guide-matched sites were misread, within the match or up to 14 nucleotides beyond it on the PAM side, in 11 of 45 sequence groups with these genes, compared with 38 of 4,003 groups in which the genes were not detected (Fig. 4b). About half of the latter (2,031) gave no hit to any searched gene family or were not searched, and at least three of the 38 map in part to contigs that carry the genes. In this survey, the genes are therefore associated with misreads, although most carriers were not misread.

![Bars put misreads at 28% (January) and 37% (October) of native phage A reads and at zero for PCR-amplified phage A and for native phage B, and a second panel puts them at or near guide-matched sites in 24% of survey groups that carry ibrAB or type IV CRISPR genes and 0.9% of groups in which none were detected.](figures/ev-kit-chart.svg)

**Fig. 4.** PacBio misreads at protospacer adjacent motifs (PAMs) are associated with native DNA and candidate DNA-modification genes. (a) At two Cas9 targets shared by two anaerobic digester phages, extra PAM nucleotides (misreads) appeared in 48 of 172 January reads and 23 of 62 October reads of native phage A. None appeared in its PCR-amplified control, which lacks modifications, or in phage B. (b) In an exploratory survey, misreads appeared at or near guide-matched sites in 11 of 45 sequence groups with candidate genes and 38 of 4,003 control groups in which none were detected. Two further scans did not reproduce this association.

**Limitations.** Misreads alone do not establish marking, because the candidate genes’ products could merely block cutting and expose bound DNA to damage. The association between these genes and misreads was not reproduced in two further scans.

- **Data:** SRA PacBio HiFi metagenomes; Digester phage genomes
- **Inputs:** PacBio HiFi runs from an acid-phase digester in Madison, Wisconsin, comprising native DNA from January 2021 (SRR26424706, SRR26424702) and October 2021 (SRR35984728, SRR35984729, SRR35984694, SRR35984695) and PCR-amplified DNA from August (SRR26424708). Genomes of phage A (33,476 bp) and phage B (about 68.5 kb). For the survey, 265 PacBio runs, mostly of native DNA.
- **Method:** Custom programs recruited reads by the sequence flanking each target and counted extra nucleotides at PAM positions 2–9 as misreads. The amplified run was identified by the low-input primer at read starts, and its wider set of guided PAMs was scored with different flanks and a wider window. In the survey, genes were detected by HMM search, and groups were scored separately from the two-phage comparison and compared by Fisher’s exact test. The survey’s scoring rule was not fixed before gene content was known, and hosts and sites were selected across many runs. The two further scans were a reference-free scan and a scan of 913 nanopore isolate runs, from which four known hosts were set aside.
- **Outputs:** Misread PacBio reads per phage and month, in native and amplified DNA. Number of misread survey groups with and without candidate genes.

## Validation

_None._

## Follow-ups

*If some phages and mobile elements redirect bacterial CRISPR from cutting to chemically marking DNA…*

### Q1. Do marks made in one host protect a phage against the same guides in the next?

CRISPR lets bacteria remember their phages, and marks could let phages remember their hosts. In *Pseudomonas aeruginosa*, phages that rely on anti-CRISPR proteins can fail unless several infect one cell [10], whereas marked DNA might arrive already protected. In one pig-gut phage, sequencing errors consistent with marks center on the PAM, the motif beside each target, where a single methyl group can block cutting [11] by *Acidothermus cellulolyticus* Cas9. An answer could show whether CRISPR-guided marks let phages adapt without mutating, spreading fastest among bacteria with the previous host’s guides.

### Q2. Can a mobile element addict its host by marking chromosomal sites that CRISPR would otherwise cut?

A parasite could make itself indispensable by turning its host’s immune memory into a liability. *Streptococcus thermophilus* can collect many guides against its own genome [12] when targets are not destroyed, so any marking of host DNA could let such guides accumulate. Losing the element would then expose the chromosome to cutting, much as *Escherichia coli* lineages that lose certain restriction–modification genes appear to be killed by leftover nuclease [13]. Such dependence might reveal an RNA-guided restriction–modification system split between host and invader.

## Data sources

### D1. *Anaerocolumna* culture reads

Nanopore and Illumina MiSeq reads of one *Anaerocolumna aminovalerica* BioSample

- [SRR34988030](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34988030)
- [SRR35295652](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35295652)
- [SAMN50590773](https://www.ncbi.nlm.nih.gov/biosample/SAMN50590773)
- [PRJNA1305322](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1305322)

### D2. Pig-gut metagenomes

Nanopore and Illumina metagenomes of pig guts containing the Cas9-targeted phage and host arrays

- [ERR15939764](https://www.ebi.ac.uk/ena/browser/view/ERR15939764)
- [ERR15939766](https://www.ebi.ac.uk/ena/browser/view/ERR15939766)
- [ERR14721148](https://www.ebi.ac.uk/ena/browser/view/ERR14721148)
- [ERR14721203](https://www.ebi.ac.uk/ena/browser/view/ERR14721203)
- [ERR15934725](https://www.ebi.ac.uk/ena/browser/view/ERR15934725)
- [ERR15935830](https://www.ebi.ac.uk/ena/browser/view/ERR15935830)
- [PRJEB88111](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB88111)
- [PRJEB86838](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB86838)
- [PRJNA1421978](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1421978)

### D3. *F. columnare* genome, reads

Complete *Flavobacterium columnare* ATCC 49512 genome and nanopore mock-community runs containing it

- [NC_016510.2](https://www.ncbi.nlm.nih.gov/nuccore/NC_016510.2)
- [GCF_000240075.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000240075.2/)
- [SRR23653020](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23653020)
- [SRR37171797](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37171797)
- [PRJNA868201](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA868201)

### D4. Digester PacBio metagenomes

PacBio HiFi reads of an anaerobic digester, native and one PCR-amplified sample

- [SRR26424706](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424706)
- [SRR26424702](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424702)
- [SRR26424708](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424708)
- [SRR35984728](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984728)
- [SRR35984729](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984729)
- [SRR35984694](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984694)
- [SRR35984695](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35984695)

### D5. Sequencing data behind the counts (including all 13 misread invaders)

| Data | Accessions |
|---|---|
| Hot-spring phage and host: native, Illumina, and PCR-amplified reads | SRR35812529, SRR35812528, SRR35816488, PRJNA1323834, PRJNA1323710 |
| Digester phage: January and October native, August PCR-amplified reads | SRR26424702, SRR26424706, SRR26424708, SRR35984694, SRR35984695, SRR35984728, SRR35984729 |
| Pasteurella multocida sequencing project and runs | PRJNA1219398, SRR35674074, SRR35674096, SRR35673975, SRR35674082 |
| Actinobacillus pleuropneumoniae HD-5-2 sequencing project and runs | PRJNA1532551, SRR40769150, SRR40769151 |
| Anaerocolumna aminovalerica sequencing project and runs | PRJNA1305322, SRR34988030, SRR35295652 |
| Virus of a Methanosarcina-type host: sequencing project and runs | PRJNA1175651, SRR31061295, SRR31061296 |
| Methanocaldococcus sp. 16A sequencing project and run | PRJEB115696, ERR17593151 |
| Pig-gut phage sequencing project and runs | PRJEB88111, ERR15939764, ERR15939766 |
| Flavobacterium columnare ATCC 49512 sequencing project and run | PRJNA868201, SRR23653020 |
| Calf-gut Illumina libraries with the Sodaliphilus prophage | PRJNA362629 |
| Sheep Illumina libraries, second laboratory | PRJNA1299692 |
| Group B Streptococcus nanopore reads (7 of 7 versus 0 of 21) | PRJNA1550952 |
| Group B Streptococcus run with an SNF2 frameshift (read ends) | PRJEB11000, ERR3468095 |
| Streptococcus uberis runs with the whole operon (read ends) | PRJEB2655, ERR1007520, ERR1007521, ERR1007522, ERR1007523, ERR1007525, ERR1007526, ERR1007527, ERR1007529, ERR1063798 |
| Read-end controls: dCas9 ChIP in E. coli; crosslinked input with excess ends | SRR22129587, SRR22129588, SRR22129589, SRR15679143 |
| Read-end controls: type I-C targets without the candidate genes in Bifidobacterium cultures | PRJNA577207, SRR12716754 |
| Macrococcoides canis KW0150 sequencing run | SRR16608004 |
| Weissella strains ESL1136, ESL1137, ESL1151, ESL1156: project and runs | PRJNA1288210, SRR34687333, SRR34687332, SRR34702423, SRR34687326 |
| Clostridium scindens ATCC 35704 sequencing runs | SRR15171286, SRR15171223 |
| Aeribacillus FSL M8-0235 sequencing runs | SRR21362368, SRR21415932 |
| Carriers without misreads: M. caseolyticum, Listeria seeligeri, A. thermoalcaliphilus, a type I-E host, a bumblebee-gut phage | GCF_019357515.1, SRR15061301, SRR32486274, SRR28374924, SRR3440235, SRR3440236, SRR3440238, SRR37717731, SRR30633694 |
| PacBio survey, sequencing runs | DRR290133, DRR520373, DRR520503, DRR520505, DRR844390, DRR844391, DRR844392, DRR844393, DRR844394, DRR844395, DRR844396, DRR844397, DRR844398, DRR844399, DRR959823, DRR959824, DRR959825, DRR959826, DRR959827, DRR959828, DRR959829, DRR959830, DRR959831, DRR959832, ERR12034916, ERR12034917, ERR12087256, ERR12087257, ERR12087261, ERR12380048, ERR12380049, ERR12380050, ERR12660948, ERR12716960, ERR14064710, ERR14064711, ERR14064712, ERR14064714, ERR14064716, ERR14064717, ERR14064718, ERR14653889, ERR14653890, ERR14653891, ERR14653892, ERR14653893, ERR14653894, ERR15479329, ERR15479330, ERR15479331, ERR16176933, ERR17057745, ERR17057746, ERR17057747, ERR17057748, ERR17593151, ERR9575723, ERR9769279, SRR15214153, SRR17220974, SRR17687159, SRR18495445, SRR18495448, SRR19542534, SRR19683891, SRR19732514, SRR19732729, SRR19736685, SRR20115218, SRR21024894, SRR21539855, SRR22024616, SRR22024617 |
| PacBio survey, sequencing runs | SRR22024618, SRR22024619, SRR22034051, SRR22034052, SRR22034053, SRR22034054, SRR22034055, SRR22113990 |
| PacBio survey, sequencing runs | SRR22967537, SRR24899273, SRR25749193, SRR25757609, SRR25757610, SRR26424693, SRR26424694, SRR26424695, SRR26424709, SRR26424788, SRR26425187, SRR26425196, SRR26425197, SRR26871261, SRR26871262, SRR27281022, SRR27281023, SRR27281024, SRR27281026, SRR27281027, SRR27281029, SRR27281030, SRR27281031, SRR27281032, SRR27281033, SRR27281034, SRR27281036, SRR27281037, SRR27281038, SRR27281040, SRR27281042, SRR27902276, SRR27902277, SRR27902278, SRR27936031, SRR27941445, SRR28211701, SRR28859581, SRR28996637, SRR29679608, SRR29911655, SRR29923404, SRR30545106, SRR30545107, SRR30545109, SRR31045102, SRR31045109, SRR31045113, SRR31045114, SRR31045116, SRR31045124, SRR31045131, SRR31045133, SRR31045134, SRR31045156, SRR31045164, SRR31045166, SRR31045168, SRR31045170, SRR31045171, SRR31045172, SRR31045176, SRR31045217, SRR31061295, SRR31061296, SRR31065934, SRR31234294, SRR31412735, SRR31749834 |
| PacBio survey, sequencing runs | SRR31749836, SRR32066269, SRR32280801, SRR32292557, SRR33693167, SRR34940143, SRR34940144, SRR35147657, SRR35147658, SRR35147659, SRR35178714, SRR35181505, SRR35181506, SRR35181507, SRR35181508, SRR35181518, SRR35181519, SRR35183701, SRR35183702, SRR35184073, SRR35184074, SRR35184136, SRR35197003, SRR35197004, SRR35197005, SRR35197850, SRR35197851, SRR35197852, SRR35275446, SRR35275447, SRR35557382, SRR35571890, SRR35571891, SRR35571892, SRR35571893, SRR35571894, SRR35644451, SRR35674074, SRR35812529, SRR35984606, SRR35984694, SRR35984728, SRR35984729, SRR35984808, SRR36402021, SRR36927601, SRR36927602, SRR36927603, SRR36927604, SRR36927605, SRR36927606, SRR36927607, SRR36927608, SRR36927609, SRR37275304, SRR37275306, SRR37275307, SRR37275308, SRR37275309, SRR37515926, SRR37515930, SRR37880799, SRR37880802, SRR38876754, SRR40028245, SRR40028249, SRR40028251, SRR40028253, SRR40028255 |
| PacBio survey, sequencing runs | SRR40028261, SRR40028263, SRR40570688, SRR40570689, SRR40570690, SRR40570691, SRR40570692, SRR40570693, SRR40570694, SRR40570695, SRR40570696, SRR40570697, SRR40570698, SRR40570699, SRR40570700, SRR40570701, SRR40570702, SRR40570703, SRR40570704, SRR40570705, SRR40570706, SRR40570707, SRR40570708, SRR40570709, SRR40570710, SRR40570711, SRR40570712, SRR40570713, SRR40570714, SRR40570715, SRR40570716, SRR40722378, SRR40722380, SRR40722381, SRR40722382, SRR40722384, SRR41071944, SRR41071945, SRR41071946, SRR41071947, SRR41071948, SRR41071949, SRR41435737, SRR41435739, SRR41435741, SRR41435743 |

## References

1. Taylor et al. 2021, Frontiers in Microbiology. “Positioning Diverse Type IV Structures and Functions Within Class 1 CRISPR-Cas Systems.” Sequence and phylogenetic analysis showed type IV-B CasCysH lacks the catalytic cysteine, leading to a hypothesis that the RNP recruits it to modify targets via ATP α-hydrolysis. [Link](https://doi.org/10.3389/fmicb.2021.671522)
2. Iyer et al. 2013, Nucleic Acids Research. “Computational identification of novel biochemical systems involved in oxidation, glycosylation and other complex modifications of bases in DNA.” Sequence, structure, and comparative-genomic analyses predicted over 12 novel enzymatic systems modifying DNA bases in bacteriophages, large DNA viruses, prokaryotes, and some eukaryotes. [Link](https://doi.org/10.1093/nar/gkt573)
3. Villani et al. 2026, bioRxiv. “A ΦKMV ligase-dependent DNA repair mechanism that mitigates DNA-targeting nucleases.” ΦKMV-like *Pseudomonas* phages resisted Cas12a and restriction cleavage, apparently by repairing breaks with their DNA ligase gp17, which also protected phage DMS3 from CRISPR targeting. [Link](https://doi.org/10.64898/2026.09.21.753257)
4. Laanto et al. 2015, Frontiers in Microbiology. “The use of phage FCL-2 as an alternative to chemotherapy against columnaris disease in aquaculture.” Sequenced the lytic *F. columnare* phage FCL-2 and noted that its IbrA and IbrB genes, of unknown function, and the two genes upstream also occur in the *F. columnare* ATCC 49512 genome. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4541368/)
5. Laanto et al. 2020, Microorganisms. “Prophages and Past Prophage-Host Interactions Revealed by CRISPR Spacer Content in a Fish Pathogen.” Reported the prophage of *F. columnare* ATCC 49512 and the strain’s own spacers that match it. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7761591/)
6. Laughery et al. 2018, Nucleic Acids Research. “R-loop formation by dCas9 is mutagenic in *Saccharomyces cerevisiae*.” In *Saccharomyces cerevisiae*, guide-targeted dCas9 raised *CAN1* mutation up to about 100-fold (about 1e-5), clustering at targets via non-target-strand cytosine deamination, homopolymer indels, and pol zeta-dependent miscoding. [Link](https://doi.org/10.1093/nar/gky1278)
7. Nguyen et al. 2025, Nucleic Acids Research. “Rapid CRISPR–Cas9 target-strand nicking can provide phage resistance by reducing DNA abundance.” At physiological Mg2+, SpCas9 nicked the target strand rapidly via HNH while RuvC cleavage lagged, and the Cas9 complex stayed bound to the nicked target. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12455587/)
8. Hoikkala et al. 2021, mBio. “Cooperation between Different CRISPR-Cas Types Enables Adaptation in an RNA-Targeting System.” Described the type II-C system of *F. columnare*, its PAM, and partial immunity against a plasmid. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8092290/)
9. Takahashi et al. 2022, BMC Genomics. “Context-dependent DNA polymerization effects can masquerade as DNA modification signals.” Comparing native with whole-genome-amplified *C. elegans* DNA, sequence contexts raised SMRT polymerase interpulse durations without modification, implying earlier 6mA calls were largely false positives. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8973881/)
10. Borges et al. 2018, Cell. “Bacteriophage Cooperation Suppresses CRISPR-Cas3 and Cas9 Immunity.” Phages producing anti-CRISPR proteins overcame CRISPR immunity in *Pseudomonas aeruginosa* only when multiple phage genomes contributed a sufficient dose to a single cell. [Link](https://doi.org/10.1016/j.cell.2018.06.013)
11. Das et al. 2020, Nature Communications. “The molecular basis for recognition of 5′-NNNCC-3′ PAM and its methylation state by Acidothermus cellulolyticus Cas9.” Methylation of the first, but not the second, cytosine of its PAM abolished the activity of the type II-C Cas9 of *Acidothermus cellulolyticus*. [Link](https://doi.org/10.1038/s41467-020-20204-1)
12. Wei et al. 2015, Genes & Development. “Cas9 function and host genome sampling in Type II-A CRISPR–Cas adaptation.” A type II-A CRISPR system of *Streptococcus thermophilus* acquired sequences from the bacterium’s own genome extensively, an activity that was masked when targets were destroyed. [Link](https://doi.org/10.1101/gad.257550.114)
13. Naito et al. 1995, Science. “Selfish Behavior of Restriction-Modification Systems.” Type II restriction–modification genes stabilized plasmids in *Escherichia coli*, apparently because descendants of cells that lost the genes could not protect their chromosomes from the remaining restriction enzyme. [Link](https://doi.org/10.1126/science.7846533)

## Related conjectures

- [218. Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages](../../02-gene-editors/218-type-iii-crispr-arrays-in-prophages/conjecture.md)
- [6. Short protein repeats may specify the DNA targets of some Dam-related methyltransferases in tailed phages](../../02-gene-editors/006-a-repeat-code-in-phages/conjecture.md)
- [272. Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids](../../02-gene-editors/272-a-candidate-crispr-guide/conjecture.md)
- [126. Some tailed phages may modify specific DNA motifs using a radical SAM enzyme](../../01-genetic-codes/126-phage-dna-modification/conjecture.md)

## Acknowledgments

For run ERR3468095 (study PRJEB11000) and the *Streptococcus uberis* runs of study PRJEB2655: these data were provided by the Wellcome Sanger Institute and can be obtained from the European Nucleotide Archive under these accessions.

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some phages and mobile elements may use host CRISPR guides to chemically modify their own DNA (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/98

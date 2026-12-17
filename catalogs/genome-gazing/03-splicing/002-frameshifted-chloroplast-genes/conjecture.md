---
id: 2
title: "Frameshifted chloroplast genes in some *Cladophora* algae may yield in-frame mRNAs that lack the inserted nucleotides"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "Organelles and symbiosis", "RNA processing", "Marine", "Freshwater", "RNA editing and modification", "Splicing and RNA processing", "Symbiosis", "Algae", "RNA biology", "Plastid genetics", "frameshift", "chloroplast", "Cladophora green algae and unnamed relatives", "Plants and algae", "Genes and RNA", "RNA reads", "DNA reads"]
related: [97, 69, 121, 93]
version: 7
released_at: "2026-12-17T16:18:39Z"
source: "https://conjectures.claude.com/genome-gazing/2"
---

# 2. Frameshifted chloroplast genes in some *Cladophora* algae may yield in-frame mRNAs that lack the inserted nucleotides

## Teaser

In *Cladophora glomerata*, short insertions interrupt photosynthesis genes, yet 95.5% of RNA reads covering the insertion sites lack the extra nucleotides.

## Significance if true

An insertion that shifts a gene’s reading frame is normally copied into the mRNA and scrambles the rest of the protein. Some chloroplasts edit their mRNAs, but nearly all known edits are base substitutions, which cannot repair a frameshift. If the conjecture is correct, chloroplasts in certain *Cladophora* green algae and their close relatives would restore the frame by skipping the inserted nucleotides during transcription or by removing them afterward. A gene that looks broken in the genome could therefore still be functional.

## Summary

RNA editing in organelles ranges from base conversion in land plants [1] to the insertion [2] and deletion [3] of nucleotides in slime mold mitochondria. In one dinoflagellate plastid, editing repairs a frameshift by adding two nucleotides that the gene lacks [4]. Public sequencing data from some *Cladophora* species and their relatives now show the opposite pattern, in which chloroplast photosynthesis genes carry short, usually frameshifting insertions that most RNA reads lack (Fig. 1a). In biofilms of unnamed relatives, insertions at 43 sites were present in about 94% of DNA reads but in only 1.5% of RNA reads from the same samples. This difference recurred in separately sampled DNA and RNA from *C. glomerata*, regardless of which of two kinds of reverse transcriptase had copied the RNA (Fig. 1c). In this species and several close relatives, including a marine *Cladophora*, the chloroplast mRNAs themselves may therefore lack the insertions and have intact reading frames (Fig. 1a).

![An insertion copied from a typical gene shifts the reading frame and scrambles the protein, whereas most RNA reads from a Cladophora chloroplast gene lack the insertion, so its mRNA and protein may be intact, and bars show insertions in most DNA reads but few RNA reads, with either of two kinds of reverse transcriptase.](figures/figure.svg)

**Fig. 1.** Chloroplast mRNAs of some *Cladophora* algae and relatives may lack their genes’ frameshifting insertions. (a) A typical insertion (left) is transcribed and scrambles the protein, whereas skipping or removing the insertion (right, where most RNA reads lack it) would restore the reading frame of a photosynthesis protein. Digits mark codon positions, and dashes mark proposed steps and products. (b) At sites selected because RNA lacks the insertions, RNA reads are compared with DNA reads from the same sites (DNA control). Insertions occur in about 94% of DNA reads versus 1.5% of RNA reads from biofilms of *Cladophora* relatives, and in 92% versus 5.3% from a marine relative (9.6% of RNA reads by another counting method). (c) In *C. glomerata*, insertions occur in all 8,515 reads at three of the sites in the separately sampled DNA control, but in only 26 of 1,833 reads from RNA copied by avian retroviral reverse transcriptase and 91 of 10,477 from RNA copied by murine-type enzymes (21 sites each). Reverse-transcription artifacts nevertheless remain possible.

## Outcome

_None._

## Evidence

### E1. DNA and RNA sequenced from the same biofilms show that chloroplast genes of *Cladophora* relatives carry short, usually frameshifting insertions that most RNA reads lack.

Public DNA and RNA-seq reads from three biofilms grown in laboratory reactors were compared at 43 sites where the chloroplast genes of unnamed *Cladophora* relatives carry insertions. If ribosomes corrected the resulting frameshifts, as they can in other chloroplasts [5], the insertions would be present in both DNA and RNA. Instead, they were present in about 94% of DNA reads but in only 1.5% of RNA reads from the same samples. Data from a second study gave a similar result at 18 sites in an unnamed marine relative. In this alga, 92% of DNA reads carried the insertions, whereas 94% of RNA reads lacked them (Figs. 1b, 2). In nine paired samples from a third study, all 556 DNA reads at 24 sites carried the insertions, and 97.8% of RNA reads lacked them (Fig. 2). Loss of the inserted nucleotides restores the reading frame in which the genes have evolved as coding sequences. Across variants of 12 genes, dN/dS in this frame was 0.054 (95% interval 0.036–0.083), indicating purifying selection. Together, these results suggest that the frameshifted genes yield in-frame mRNAs.

![Under a frameshifted DNA read aligned over an in-frame RNA read that lacks its insertion, paired bars show insertions in about 94% of DNA reads but 1.5% of RNA reads in reactor biofilms, 92% but 5.3% in a marine relative, and 100% but 1.9% in a third study.](figures/ev-paired-chart.svg)

**Fig. 2.** Chloroplast genes of *Cladophora* relatives carry insertions, usually frameshifting, that most RNA reads lack. Above, losing an insertion restores the reading frame, with digits marking codon positions. Below, bars show percentages of pooled reads (n) carrying insertions, with DNA from the same sites as the control. From left, about 94%, 92%, and 100% of DNA reads carry insertions, whereas 98.5%, 94% (79% by another counting method), and 97.8% of RNA reads lack them. In the latter two studies, 5.3% and 1.9% of RNA reads carry insertions, and the rest have other lengths. Sites in all three studies were identified as differences between DNA and RNA, which excludes insertions that RNA mostly retains.

**Limitations.** The RNA and DNA could come from different strains because the biofilms were not clonal. RNA was not shorter than DNA at any of nine frame disruptions in second copies of three chloroplast genes.

- **Data:** Reactor biofilm DNA, RNA (D1)
- **Inputs:** Three algal biofilm samples from laboratory reactors, deposited as sludge metagenomes (PRJNA1403151). DNA runs SRR36844446, SRR36844447, and SRR36844448 pair with RNA runs SRR37502584, SRR37502585, and SRR37502586, respectively. A separate count at 30 sites added three further pairs from the same study (DNA SRR36844456 to SRR36844458, RNA SRR37502594 to SRR37502596). For the marine relative (PRJNA1415266), 501 DNA reads and 4,470 RNA reads at its sites, which were also chosen from RNA contigs that lack the insertions. For dN/dS, variants of 12 genes from 123 public runs.
- **Method:** Reactor reads were aligned to 13 contigs assembled from one RNA library and were pooled over the three samples, separately for DNA and RNA. A position was counted as a site if at least 20% of DNA reads had an insertion there and at least 5 DNA and 20 RNA reads covered it. The pooled percentages are approximate, because they come from a read pileup (DNA insertion counts were capped at the estimated coverage of each site), and each read was counted at every site that it spanned. Sequence windows defined from DNA were used for the further reactor samples (38 windows) and for the marine count that gave 79%. The dN/dS ratio was estimated from a comparison of 12 genes across 123 public runs.
- **Outputs:** Numbers and percentages of DNA and RNA reads carrying or lacking the insertions, per site and pooled, and dN/dS in the restored frame.

### E2. Separately sampled DNA and RNA extend the finding to *Cladophora glomerata* and related species, in which most RNA reads also lack the insertions.

Insertions at 21 sites in *C. glomerata* chloroplast genes were missing from 95.5% of RNA-seq reads. Likewise, in an unnamed relative from a bay (the bay species), 96.1% of RNA reads lacked the insertions (Fig. 3a). The pattern recurred in another related alga (order Cladophorales), whose reads were present in an independent study of fern fronds. At 15 sites in this alga, all 45 DNA fragments carried the insertions, whereas 96 of 97 RNA fragments lacked them (Fig. 3a). If such insertion-free RNA came from intact copies of the genes, those copies should appear among the DNA reads. However, in one deep sequencing run of *C. glomerata* DNA, all 8,515 reads at three sites carried the insertions. At the same sites, 5,318 RNA reads from other samples lacked the insertions and only 97 carried them (Fig. 3a). If the RNA came instead from another strain, it would probably also differ from the DNA elsewhere in the gene. Yet one *psbC* mRNA sequence from a wild marine *Cladophora* was identical to the DNA of cultured *C. albida* over 1,335 nucleotides, except that it lacked the two inserted nucleotides (Fig. 3b). Together, these results argue against both an intact copy and another strain as the source of the insertion-free RNA.

![Stacked bars show that all DNA reads at the compared sites carry the insertions while over 95% of RNA reads from three algae lack them, beside a psbC mRNA from a wild marine Cladophora that matches cultured C. albida DNA over 1,335 nucleotides except for two inserted nucleotides.](figures/ev-separate-chart.svg)

**Fig. 3.** Most RNA reads from *Cladophora glomerata* and relatives lack insertions found in their chloroplast genes. (a) From top, insertions are missing from 5,318 of 5,415 RNA reads, 96 of 97 RNA fragments (read pairs, excluding two sites departing from this pattern), and 96.1% of RNA reads from the bay species, an unnamed relative. In the control (separately sampled DNA), all reads or fragments carry the insertions. (b) One wild *Cladophora* *psbC* mRNA matches cultured *C. albida* DNA over 1,335 nucleotides (nt) except for the insertion, arguing against a strain difference as the reason for the insertion’s absence.

**Limitations.** The insertion-free RNA could still come from other strains, rare intact gene copies, or attached diatoms. Deep DNA sequencing found 61 insertion-free reads at one site in *petA*, versus none at 11 other sites.

- **Data:** C. glomerata river DNA (D2); C. glomerata RNA (D3); Marine Cladophora reads (D4)
- **Inputs:** *C. glomerata* river DNA (SRR21279724) and, for the three-site count, 70 RNA runs from 26 studies (all but one deposited as environmental or host-associated metagenome samples), mainly PRJNA716119, PRJNA564313, PRJNA482773, PRJNA1164467, PRJNA828124, and PRJEB21674 (1KP sample ERR2041083); SRR32314434 and SRR5214090 are probably one library deposited twice. Marine *Cladophora* DNA (PRJNA1014254, PRJEB49064) and RNA (PRJNA1195823, PRJNA1202945, PRJNA1251697, PRJNA1255870, PRJNA1276033, PRJNA1236906, stranded library SRR31646768, *psbC* library SRR16068811), and DNA of cultured *C. albida* Calb2 (SRR5500905). Bay species RNA and bisulfite DNA (SRR32089622). DNA (SRR31322652) and RNA (SRR31322651) from fronds of the fern *Marsilea mutica* (PRJNA1185439). Marine double-stranded and total RNA libraries (PRJDB3979). For comparison, reads from one *Chaetomorpha tokyoensis* culture (PRJNA1331326). As alignment references only, *petA* and *petD* contigs from a river RNA run (SRR35976719).
- **Method:** A custom program counted raw reads that exactly matched each site with or without its insertion. Read pairs from the fern fronds were aligned to algal chloroplast contigs assembled from DNA and from RNA, and each pair was counted as one fragment. The bound on intact copies came from 11 sites with 6,000 or more reads each in SRR21279724. The *psbC* library, deposited as a metagenome, was classed as RNA solely because it covers genes but not the spacers between them.
- **Outputs:** DNA and RNA read counts per species and site, and percentages of RNA reads lacking the insertions.

### E3. In RNA-seq libraries made with either of two kinds of retroviral reverse transcriptase, most reads lack the insertions, which makes an artifact of reverse transcription less likely.

If the inserted nucleotides were chemically modified, reverse transcriptase could skip them and produce insertion-free reads from an mRNA that retains them. Because such skipping could differ between enzymes, public libraries made with two kinds of enzyme were compared at 21 *C. glomerata* sites. With the avian myeloblastosis virus (AMV) enzyme, 1,807 reads lacked the insertions and only 26 carried them. Enzymes of the Moloney murine leukemia virus (M-MLV) type gave a similar result, with 10,386 reads lacking the insertions and only 91 carrying them (Fig. 4a). This pattern held when the count was restricted to six insertions that do not consist of one repeated nucleotide, which argues against a homopolymer artifact. As a second test, reads from several of the algae were examined for mismatches, because modified bases often cause reverse transcriptase to misincorporate nucleotides. Known modified bases in rRNA, which served as a control, were rarely skipped (at most 0.5% of reads) but typically gave mismatches in 18–72% of reads. By contrast, 70 insertion sites in the same libraries gave mismatches in only about 0.14% of reads (Fig. 4b). The insertion sites therefore do not behave like these modified bases.

![For Cladophora glomerata RNA libraries made with avian (AMV) or murine (M-MLV-type) reverse transcriptase, two nearly equal columns show that about 99% of reads lack the insertions, beside mismatches in typically 18–72% of reads at modified rRNA bases but about 0.14% at 70 insertion sites.](figures/ev-transcriptases-chart.svg)

**Fig. 4.** Two tests make it less likely, though still possible, that reverse transcriptase skips chemically modified insertions in chloroplast mRNA. (a) Skipping could differ between enzymes, yet at 21 *Cladophora glomerata* sites, insertions are missing from 1,807 of 1,833 reads in libraries made with avian myeloblastosis virus (AMV) enzyme and from 10,386 of 10,477 in libraries made with Moloney murine leukemia virus (M-MLV) type enzymes. (b) Known modified rRNA bases, which reverse transcriptase often misreads, serve as a control. In several algae, these bases typically give mismatches in 18–72% of reads, compared with about 0.14% at 70 insertion sites in the same libraries.

**Limitations.** Skipping by reverse transcriptase remains possible, because the mRNA was never read directly. Neighboring insertion pairs that preserved or shifted the reading frame were retained about equally, whereas a difference would have argued against an artifact.

- **Data:** Reverse transcriptase libraries (D6); Reactor biofilm DNA, RNA (D1); C. glomerata RNA (D3)
- **Inputs:** Illumina libraries made with AMV reverse transcriptase (SRP371059, 34 runs), SuperScript III (SRP271335), NEBNext kits (SRP311740), and TruSeq kits (SRP200276, SRP498252, SRP599397, SRP294353). For sites in relatives only, NEBNext (SRP170932, SRP591657) and TruSeq libraries (SRP322938, SRP550201, SRP254590, SRP544838, SRP591657). For the mismatch analysis, 10 RNA pools, including reactor, bay species, and additional river libraries. For the nanopore search, 994 RNA runs (171 from direct RNA studies), with river DNA (SRR25230077) as a control.
- **Method:** The enzyme used for each library was taken from its record or, for AMV and several others, was inferred from the kit manual. Reads were counted by exact matching. To detect enzyme stalling, read ends at each site were compared with positions 2–17 nucleotides away. A library was counted as retaining an insertion if at least half of 30 or more reads carried it while libraries prepared by other methods lacked it in at least 95% of reads. The two signs of an artifact and the test of neighboring insertions, which predicted at least a fourfold difference in retention, were specified in advance, whereas the control regions were post hoc. Nanopore runs were screened with exact 20-mers outside the sites, and 122 runs were then searched for site-spanning sequences.
- **Outputs:** Percentage of reads lacking the insertions for each enzyme, rates of mismatches and skipping at insertion sites and modified rRNA bases, accumulation of read ends at each site, and the number of nanopore RNA runs that covered any site.

### E4. Sequences at the insertion sites fit ordinary transcriptional slippage poorly and leave open other mechanisms of loss, namely skipping by RNA polymerase and deletion editing.

The insertions could be lost through transcriptional slippage, in which RNA polymerase adds or drops nucleotides at certain sequences [6], such as a run of nine Ts in mungbean *psbF* [7]. In one *Cladophora* relative (the bay species), however, about half of the 34 insertion sites did not lie in a run of even three identical nucleotides (Fig. 5a). A second possibility is that the polymerase skips ahead over each insertion without needing such a run. If the polymerase also slid back occasionally, it would copy some nucleotides twice. Such duplications were rare in RNA reads but were enriched at insertion sites over matched positions (11-fold in the bay species and 19-fold in the reactor biofilms; Fig. 5b). This enrichment argues against ordinary stutter during library preparation as the source of the duplications. Yet they could also reflect a third mechanism, deletion editing, in which the transcript is cleaved and rejoined without the insertion (Fig. 5b). Addition of an A to the cleaved end could mimic a duplication, and chloroplast mRNAs of the related alga *Pithophora* do receive poly(A) additions [8]. Indeed, some apparent duplications can equally be read as the gene sequence plus one A, and three sites had an added A that was not a duplication. The reads therefore do not distinguish skipping from editing.

![Under a drawing of RNA polymerase slipping on nine Ts, a bar shows that about half of 34 insertion sites lack a run, and under drawings of proposed skipping and editing, which could give the same duplication, bars show duplications in RNA reads enriched over matched positions 11-fold in the bay species and 19-fold in reactor biofilms.](figures/ev-junctions-chart.svg)

**Fig. 5.** Chloroplast gene insertions missing from most RNA reads fit ordinary transcriptional slippage poorly. (a) RNA polymerase can slip at single-nucleotide runs, but about half of 34 insertion sites in the bay species, a *Cladophora* relative, lie outside runs. (b) Insertions (plus signs) could instead be skipped by the polymerase or excised from RNA (deletion editing), and either mechanism could produce apparent nucleotide duplications. Relative to matched positions elsewhere in the same mRNAs (set to 1), duplications at insertion sites are enriched 11-fold (95% interval 3.6–134) in the bay species and 19-fold (12–30) in related algae from reactor biofilms.

**Limitations.** Ordinary slippage remains possible because most insertion sites in the bay species lay in direct repeats. Simple loss of the insertions does not explain six sites where RNA reads contained nucleotides absent from the DNA.

- **Data:** Marine Cladophora reads (D4); Reactor biofilm DNA, RNA (D1)
- **Inputs:** Bay species RNA from studies of *Ulva prolifera* (SRR27446749, SRR27448834, SRR27448697 and SRR28468974, the last of which was deposited as *Mus musculus*), and bisulfite DNA attributed to the same field collection (SRR32089622). Reactor RNA (SRR37502584 to SRR37502586) and DNA (SRR36844446 to SRR36844448) from PRJNA1403151. Insertion-free reference sequences for the bay species (18 kb) and the reactor biofilms (4.8 kb).
- **Method:** At insertion sites and at matched positions, a custom program counted the raw reads that exactly matched each possible duplication of one to four nucleotides. Ratios included a pseudocount of half a read per class, and sites were bootstrapped for 95% intervals, with a minimum lower bound specified in advance. The stricter count used fragments instead of reads and excluded DNA alleles. This count and the pooling across duplication lengths were exploratory.
- **Outputs:** Fold enrichment of duplications over matched positions, and numbers of sites in homopolymers or direct repeats.

## Validation

_None._

## Follow-ups

*If chloroplast mRNAs of some Cladophora algae lack frameshifting insertions present in their genes…*

### Q1. Are insertion-free mRNAs copied back into chloroplast DNA, erasing insertions from the genes?

An mRNA more intact than its gene could become a template for repairing the genome. Reverse-transcribed mRNAs appear to have replaced some mitochondrial genes [9] in trypanosomatids and may erase RNA editing sites [10] in mitochondria of the plant *Silene*. A chance deletion could remove one *Cladophora* insertion, but the precise loss of several neighbors together would suggest an RNA template. Such losses could show what limits the buildup of insertions and whether dependence on RNA correction is reversible.

## Data sources

### D1. Reactor biofilm DNA, RNA

Paired DNA and RNA runs from three laboratory algal-biofilm reactor samples

- [PRJNA1403151](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1403151)
- [SRR36844446](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36844446)
- [SRR36844447](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36844447)
- [SRR36844448](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36844448)
- [SRR37502584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37502584)
- [SRR37502585](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37502585)
- [SRR37502586](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37502586)

### D2. C. glomerata river DNA

River-biofilm DNA run of *Cladophora glomerata*

- [SRR21279724](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21279724)
- [PRJNA872572](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA872572)

### D3. C. glomerata RNA

*Cladophora glomerata* RNA runs from freshwater studies (river, stream mesocosm, and lake beach sediment) and the 1KP project

- [PRJNA716119](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA716119)
- [PRJNA564313](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA564313)
- [PRJNA482773](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA482773)
- [PRJNA1164467](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1164467)
- [PRJNA828124](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA828124)
- [PRJEB21674](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB21674)
- [ERR2041083](https://www.ebi.ac.uk/ena/browser/view/ERR2041083)

### D4. Marine Cladophora reads

DNA and RNA runs containing wild marine *Cladophora* (the RNA runs were deposited as kelp, another brown alga, coral, eelgrass, ascidian, plastic-surface or biofilm samples), including the library containing the 1,335-nucleotide mRNA

- [PRJNA1014254](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1014254)
- [PRJEB49064](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB49064)
- [PRJNA1195823](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1195823)
- [PRJNA1202945](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945)
- [PRJNA1251697](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1251697)
- [PRJNA1255870](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1255870)
- [PRJNA1276033](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1276033)
- [PRJNA1236906](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1236906)
- [SRR16068811](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16068811)
- [SRR31646768](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31646768)

### D5. Cultured C. albida DNA

DNA run of the cultured *Cladophora albida* strain Calb2

- [SRR5500905](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5500905)

### D6. Reverse transcriptase libraries

RNA libraries made with AMV and M-MLV-type reverse transcriptases (SRP322938, SRP550201, SRP254590, SRP544838, SRP591657, and SRP170932 hold relatives’ sites only)

- [SRP371059](https://www.ncbi.nlm.nih.gov/sra/?term=SRP371059)
- [SRP271335](https://www.ncbi.nlm.nih.gov/sra/?term=SRP271335)
- [SRP200276](https://www.ncbi.nlm.nih.gov/sra/?term=SRP200276)
- [SRP322938](https://www.ncbi.nlm.nih.gov/sra/?term=SRP322938)
- [SRP498252](https://www.ncbi.nlm.nih.gov/sra/?term=SRP498252)
- [SRP599397](https://www.ncbi.nlm.nih.gov/sra/?term=SRP599397)
- [SRP550201](https://www.ncbi.nlm.nih.gov/sra/?term=SRP550201)
- [SRP294353](https://www.ncbi.nlm.nih.gov/sra/?term=SRP294353)
- [SRP254590](https://www.ncbi.nlm.nih.gov/sra/?term=SRP254590)
- [SRP544838](https://www.ncbi.nlm.nih.gov/sra/?term=SRP544838)
- [SRP591657](https://www.ncbi.nlm.nih.gov/sra/?term=SRP591657)
- [SRP311740](https://www.ncbi.nlm.nih.gov/sra/?term=SRP311740)
- [SRP170932](https://www.ncbi.nlm.nih.gov/sra/?term=SRP170932)

### D7. Sequencing data behind the read counts

| Data | Accessions |
|---|---|
| Three paired biofilm samples: DNA and RNA sequencing runs | PRJNA1403151, SAMN54620184: SRR36844446, SRR37502584, SAMN54620182: SRR36844447, SRR37502585, SAMN54620180: SRR36844448, SRR37502586 |
| Second reactor study: biofilm sequencing runs | PRJNA1556443 (runs SRR41616532 to SRR41616549) |
| Marine relative in rotting Sargassum, DNA and RNA: sequencing runs | PRJNA1415266, SRR37005988/SRR37005985, SRR37005987, SRR37005993/SRR37005990, SRR37005999/SRR37005994, SRR37006019/SRR37006016, SRR37006025/SRR37006024, SRR37006030/SRR37006026, SRR37006028, SRR37006029 |
| Cladophora glomerata DNA sequencing run | SRR21279724 (PRJNA872572) |
| Cladophora glomerata RNA at three sites: 70 runs, 26 studies | PRJNA716119 (SRP311740), PRJNA564313 (SRP220699), PRJNA482773 (SRP200276), PRJNA1164467 (SRP535041), PRJEB21674, PRJNA828124 (SRP371059), ERR2041083, SRR10080830, SRR10080831, SRR10080832, SRR10080833, SRR10080835, SRR12197289, SRR12197290, SRR12197303, SRR12197304, SRR13151504, SRR14039779, SRR14368540, SRR14368541, SRR14368542, SRR18770918, SRR18771403, SRR18811670, SRR18811671, SRR18811672, SRR18811682, SRR18811683, SRR18811687, SRR18811688, SRR18811691, SRR18811694, SRR18811695, SRR18811696, SRR18811697, SRR18811698, SRR18811699, SRR28146034, SRR29294763, SRR30127068, SRR30127130, SRR30127181, SRR30127183, SRR30809074, SRR30809085, SRR30809101, SRR30809102, SRR30809108, SRR30809111, SRR30809112, SRR30809114, SRR30809120, SRR30809125, SRR30809129, SRR32314434, SRR34438481, SRR34438498, SRR35107572, SRR35210651, SRR37080438, SRR3747802, SRR39685603, SRR40912389 |
| Cladophora glomerata RNA at three sites: 70 runs, 26 studies | SRR41379591, SRR5214090, SRR5864109, SRR5864114, SRR6281433, SRR6281438, SRR6281439, SRR8840781, SRR8840828, SRR9189181, SRR9189182, SRR9189185, SRR9189186 |
| RNA studies using AMV or M-MLV reverse transcriptase | SRP371059, SRP271335, SRP200276, SRP322938, SRP498252, SRP599397, SRP294353, SRP254590, SRP544838, SRP550201, SRP311740, SRP170932, SRP591657 |
| Marine Cladophora DNA runs | SRR25950189, SRR25950190, SRR25950194 (PRJNA1014254), ERR7439267 (PRJEB49064) |
| Marine Cladophora RNA runs | SRR31646768 (PRJNA1195823), SRR31837515 (PRJNA1202945), SRR33167576 (PRJNA1251697), SRR33397858, SRR33397867 (PRJNA1255870), SRR33954073, SRR33954074 (PRJNA1276033), SRR32906216 (PRJNA1236906) |
| Cladophora sequencing runs behind the 1,335-nucleotide figure | SRR16068811 (PRJNA753157), SRR5500905 (PRJNA384503, culture Calb2) |
| Cladophora glomerata transcriptome from the 1KP project | ERR2041083 (PRJEB21674) |

## References

1. Small et al. 2019, The Plant Journal. “Plant organellar RNA editing: what 30 years of research has revealed.” Land-plant organellar RNA editing consisted of C-to-U base conversions, plus U-to-C in some plants, altering codons and specified by sequence-specific PPR proteins. [Link](https://doi.org/10.1111/tpj.14578)
2. Byrne et al. 2002, The EMBO Journal. “Editing site recognition and nucleotide insertion are separable processes in *Physarum* mitochondria.” Editing site recognition and nucleotide insertion were shown to be separable processes in *Physarum* mitochondria. [Link](https://doi.org/10.1093/emboj/cdf610)
3. Gott et al. 2005, Nucleic Acids Research. “Discovery of new genes and deletion editing in *Physarum* mitochondria enabled by a novel algorithm for finding edited mRNAs.” Reported nucleotide deletion editing in *Physarum* mitochondria, where *nad2* mRNA lacks three adjacent A residues encoded in the DNA. [Link](https://doi.org/10.1093/nar/gki820)
4. Matsuo et al. 2022, Frontiers in Plant Science. “Comparative Plastid Genomics of Green-Colored Dinoflagellates Unveils Parallel Genome Compaction and RNA Editing.” In the plastid of dinoflagellate strain TGD, a frameshifted *psaA* was restored in transcripts by insertion of two consecutive nucleotides, a type of editing unprecedented in dinoflagellate plastids. [Link](https://doi.org/10.3389/fpls.2022.918543)
5. Malinova et al. 2021, The Plant Cell. “Correction of frameshift mutations in the atpB gene by translational recoding in chloroplasts of *Oenothera* and tobacco.” Frameshift indels in the *atpB* oligoA tract of *Oenothera* and tobacco chloroplasts were corrected, mainly by ribosomal frameshifting, while mRNAs faithfully retained the mutations. [Link](https://doi.org/10.1093/plcell/koab050)
6. Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” Reviewed ribosomal frameshifting and transcriptional realignment at slippage-prone sequences, which yield productive trans-frame products and can correct problem indels. [Link](https://doi.org/10.1093/nar/gkw530)
7. Lin et al. 2015, PLoS ONE. “Transcriptional Slippage and RNA Editing Increase the Diversity of Transcripts in Chloroplasts: Insight from Deep Sequencing of *Vigna radiata* Genome and Transcriptome.” Mungbean *psbF* transcripts (about 12% of reads) carried U-insertions or U-deletions at a nine-T run, attributed to transcriptional slippage and causing frameshifts predicted to alter the protein. [Link](https://doi.org/10.1371/journal.pone.0129396)
8. Meade et al. 2020, Journal of Phycology. “Chloroplast mRNAs are 3′ polyuridylylated in the Green Alga *Pithophora roettleri* (Cladophorales).” In *Pithophora roettleri*, six of eight chloroplast mRNAs carried 3′ poly(U) tails, alongside poly(A) additions, primary 5′ start sites, and circularized RNAs. [Link](https://doi.org/10.1111/jpy.13033)
9. Simpson et al. 2000, Proceedings of the National Academy of Sciences. “Evolution of RNA editing in trypanosome mitochondria.” In trypanosomatid mitochondria, some genes whose transcripts needed extensive editing appeared to have been replaced by cDNA copies of partially edited RNA. [Link](https://doi.org/10.1073/pnas.97.13.6986)
10. Sloan et al. 2010, Genetics. “Extensive Loss of RNA Editing Sites in Rapidly Evolving Silene Mitochondrial Genomes: Selection vs. Retroprocessing as the Driving Force.” In *Silene* mitochondria, editing sites changed far faster than synonymous sites, possibly through gene conversion with reverse-transcribed mRNA affecting one or two sites at a time. [Link](https://doi.org/10.1534/genetics.110.118000)

## Related conjectures

- [97. Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria](../../03-splicing/097-dna-breaks-and-rna-editing/conjecture.md)
- [69. The tRNA-splicing enzymes EndA and RtcB may also splice many mRNAs in Asgard archaea](../../03-splicing/069-candidate-introns-in-asgard-mrnas/conjecture.md)
- [121. The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine](../../01-genetic-codes/121-a-possible-two-base-codon-in-wasps/conjecture.md)
- [93. Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA](../../03-splicing/093-insertional-rna-editing-in-amoebae/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Frameshifted chloroplast genes in some *Cladophora* algae may yield in-frame mRNAs that lack the inserted nucleotides (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/2

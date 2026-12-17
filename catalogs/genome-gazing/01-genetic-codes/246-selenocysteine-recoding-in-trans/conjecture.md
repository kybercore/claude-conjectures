---
id: 246
title: "An archaeal selenoprotein mRNA may obtain its selenocysteine insertion hairpin by pairing with a separate RNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Archaea", "Code and translation", "RNA-guided systems", "CRISPR", "Genetic code and translation", "Rare amino acids", "Stop codons", "Noncoding RNA", "RNA biology", "Archaeal genetics", "selenocysteine", "SECIS element", "antisense pairing", "Methanocaldococcus methanogens, chiefly M. indicus", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [193, 20, 288, 165]
version: 1
released_at: "2026-12-17T16:21:26Z"
source: "https://conjectures.claude.com/genome-gazing/246"
---

# 246. An archaeal selenoprotein mRNA may obtain its selenocysteine insertion hairpin by pairing with a separate RNA

## Teaser

In *M. indicus*, *fwuB* lacks a detectable hairpin for recoding UGA, but RNA from an element 41 kb away may supply one by base pairing.

## Significance if true

Ribosomes can read the stop codon UGA as the amino acid selenocysteine. This recoding depends on a hairpin, the selenocysteine insertion sequence (SECIS), that normally lies in the same mRNA. If the conjecture is correct, the *fwuB* mRNA in the archaeon *Methanocaldococcus indicus* would obtain this hairpin by pairing with a separate RNA. A selenoprotein mRNA would then not need to carry its own SECIS. Cells could thus use one RNA to change the meaning of a codon in another.

## Summary

Mammalian and archaeal selenoprotein mRNAs typically carry their selenocysteine insertion sequence (SECIS) in the 3′ untranslated region [1][2]. However, a SECIS engineered into bacterial ribosomal RNA can recode a separate mRNA [3], and a SECIS supplied on a separate molecule weakly restored expression of a UGA-containing mRNA in mammalian cells and frog oocytes [1]. Viral mRNAs have also been proposed to capture a host SECIS by antisense pairing [4][5][6]. A comparison of *Methanocaldococcus* genomes shows that the formylmethanofuran dehydrogenase gene *fwuB* is usually followed by a short element containing the gene’s probable SECIS. In *M. indicus*, this element instead lies 41 kb away, and no SECIS was detected on *fwuB* or its same-strand neighbors. Part of the distant element is complementary to *fwuB* and, more strongly, to another selenoprotein gene, *hdrA*, just past their UGA codons. This pairing region is conserved in the closest relative of *M. indicus*, differing at only 1 of 43 nucleotides, whereas the adjacent sequence has diverged. The element may therefore produce a separate RNA that base-pairs with the *fwuB* mRNA to supply a SECIS in trans (Fig. 1a).

![In most Methanocaldococcus the probable SECIS hairpin lies on the fwuB mRNA, whereas in M. indicus an element 41 kb away may make a separate RNA that pairs just past the UGA codon and supplies the hairpin, above bar charts showing no SECIS detected on fwuB where the element is distant and the element matching hdrA and fwuB best.](figures/figure.svg)

**Fig. 1.** A separate RNA may supply the selenocysteine insertion sequence (SECIS), a hairpin that recodes the UGA stop codon as selenocysteine (Sec), for *fwuB* in *Methanocaldococcus indicus*. (a) A SECIS-like element usually follows *fwuB* on the same mRNA but lies 41 kb away in *M. indicus*, where the element’s RNA may pair with the *fwuB* mRNA and recode UGA. Dashes mark proposed or undetected features. (b) A SECIS was detected on all 22 *fwuB* genes in 21 assemblies from three related genera but in none of four species with a detached element, although choosing these species selects for that absence. In the same four species, a SECIS was detected on all 17 controls, which are the other selenoprotein genes except *hdrA*, another possible target of the element. (c) Pairing scores measure predicted duplex strength between the element and the sequence just past UGA. Among 124 conserved UGA sites in *M. indicus*, *hdrA* and *fwuB* (both selenoprotein genes) score 59.5 and 43.5, respectively, compared with 25.5 for the best other UGA site (control).

## Outcome

_None._

## Evidence

### E1. Genome assemblies of *M. indicus* lack a detectable SECIS on *fwuB* or its same-strand neighbors.

In most *Methanocaldococcus* genomes examined, *fwuB* is followed by a short element containing the gene’s probable SECIS. However, two closed assemblies of one *M. indicus* strain place this element 41 kb away (Fig. 1a). The element is also detached from *fwuB* in the closest relative (a draft genome from the same lineage) and in two other species, *M. villosus* and *M. infernus*. In these four species, covariance models detected a SECIS on all 17 control selenoprotein genes but not on *fwuB* (Figs. 1b, 2a). By contrast, the same models recovered the *fwuB* hairpin on all 22 *fwuB* genes in 21 assemblies from three related genera (Fig. 1b). Because *fwuB* could share an mRNA with its same-strand neighbors, these genes were also scanned in *M. indicus*, but no SECIS was detected on any of them (Fig. 2a). A separate, broad search scored the hairpins across *fwuB* and these neighbors for their resemblance to a SECIS. The best hairpin scored only 15.5, the median for random windows, whereas 71 of 72 known *fwuB* hairpins scored 20.5–39 (Fig. 2b). Taken together, these results argue against an ordinary SECIS on the *fwuB* mRNA in *M. indicus*, as expected if the SECIS is supplied in trans.

![Four gene maps show a SECIS hairpin on fwuB in 22 of 22 genes (21 assemblies) of related genera and on 17 of 17 control genes, but none detected on fwuB in four species or on its M. indicus neighbors, beside equal bars (15.5) for the best hairpin across these M. indicus genes and the random median, both below the range of 71 of 72 known hairpins (20.5–39).](figures/ev-hairpin-chart.svg)

**Fig. 2.** No selenocysteine insertion sequence (SECIS) was detected on *Methanocaldococcus indicus fwuB* or its same-strand neighbors, although a divergent SECIS remains possible. (a) Covariance models were used to search four species whose probable *fwuB* SECIS is detached from the gene. Controls are their other selenoprotein genes (except *hdrA*) and *fwuB* in related genera. (b) A separate search scored hairpins for resemblance to a SECIS. The best hairpin across *M. indicus fwuB* and its neighbors scored 15.5, equal to the median for random sequence windows (control), whereas 71 of 72 known *fwuB* hairpins scored 20.5–39 (band).

**Limitations.** The searches cannot exclude a divergent SECIS [7] or UGA read-through without any hairpin. The models recovered only 26 of 35 *fwuB* hairpins in *Methanococcus*, where even a known selenoprotein gene showed no standard SECIS.

- **Data:** GTDB release 232 (D3); UniProt Swiss-Prot (D4); NCBI Methanococci assemblies (D5)
- **Inputs:** The 95 Methanococcales and Methanopyrales assemblies from GTDB release 232, except those of *Methanopyrus*. The four species with a detached element are *M. indicus* (GCF_049554935.1; closed, 99% complete), its closest relative (GCA_024278985.1; draft, 86% complete), *M. villosus*, and *M. infernus*. Positive controls came from *Methanothermococcus* (6 assemblies, 7 genes), *Methanofervidicoccus* (13), and *Methanotorris* (2). Other inputs were the second closed *M. indicus* assembly (GCA_055386235.1), Swiss-Prot selenoproteins, and 131 training hairpins.
- **Method:** DIAMOND identified selenoprotein genes by homology on both sides of an in-frame UGA. Each gene and its 500-nt flanks were searched on the coding strand with Infernal covariance models trained without the tested family or the *fwuB*, *hdrA*, and element hairpins. The threshold (5.7–6.3 bits) allowed hits in 5% of 1,324 decoy windows around cysteine codons. This search was specified in advance, with gene positions known; its window, its uncalibrated bit scores, and the positive control were exploratory. For the neighboring genes, nondetection means that no whole-model (glocal) alignment reached 3 bits between 3.5 kb upstream and 3.69 kb downstream of *fwuB*. Controls for the broad search were 1,500 random windows. The rival hairpin (in *pyrE*) met a rule set in advance, and its stability at 80 °C was predicted with ViennaRNA 2.7.2 (Lorenz et al. 2011; Institute for Theoretical Chemistry, University of Vienna).
- **Outputs:** Detection, score, and position of a SECIS for each selenoprotein gene, and the fraction of hairpins recovered in each genus.

### E2. In the *M. indicus* genome sequence, a distant element with a SECIS-like hairpin is complementary to *fwuB* and *hdrA* just past their UGA codons.

The distant element in *M. indicus* is about 100 nt long and ends in a SECIS-like hairpin. Because base pairing could guide this hairpin to the correct UGA in trans, the element was tested for complementarity to each conserved UGA-containing site that a search found in the genome (not *frhA* or *selD*). The pairing score, a measure of predicted duplex strength, was highest for two selenoprotein genes: the heterodisulfide reductase gene *hdrA*, at 59.5 points, and *fwuB*, at 43.5 points (Fig. 1c). The next-best frame scored only 25.5 points. A second analysis gave *fwuB* a similar score of 42.5 points, compared with 30 for the best of 5,000 random genomic windows (Fig. 3b). The complementarity also extends beyond *M. indicus*. In all four tested species whose element is detached from *fwuB*, the sequences just past the UGA codons of both *fwuB* and *hdrA* outscored all equivalent sequences past cysteine codons, which served as controls. For *fwuB*, the same was true in 20 of 21 *Methanocaldococcus* assemblies. Within one mRNA, pairing past a UGA can bring a SECIS close to this codon, as engineered in *E. coli* [8] and proposed for *fdhA1* in Methanococcales, although in a reporter such pairing cut mRNA about threefold and did not significantly change activity [9]. In *M. indicus*, the predicted duplex would likewise place the distant element’s hairpin near the *fwuB* UGA (Fig. 3a).

![The proposed RNA of a distant element, ending in a SECIS-like hairpin, is drawn in predicted pairing with the window just past a UGA codon, beside bars in which hdrA scores 59.5 points and fwuB 43.5 against 25.5 for the next best of 124 sites, and fwuB scores 42.5 in a second analysis against 30 for the best of 5,000 random windows.](figures/ev-pairing-chart.svg)

**Fig. 3.** A distant *Methanocaldococcus indicus* element is complementary to *hdrA* and *fwuB* just past their UGA codons. (a) Pairing with the scored window could bring the element’s hairpin, which resembles a selenocysteine insertion sequence (SECIS), near the UGA. (b) Among 124 conserved UGA sites (in at most 107 reading frames), pairing scores (predicted duplex strength) were 59.5 points for *hdrA*, 43.5 for *fwuB*, and 25.5 for the next-best site (control). In a second analysis, *fwuB* scored 42.5, compared with 30 for the best of 5,000 random genomic windows (control). However, random genomic stretches replacing the element can equal the *fwuB* score elsewhere in the genome (not shown).

**Limitations.** Shared ancestry alone could explain the complementarity, because the element derives partly from *hdrA* and *fwuB*. Random genomic stretches can pair somewhere in the *M. indicus* genome as well as the element pairs with *fwuB*.

- **Data:** *M. indicus* genome (D1); *M. indicus* lineage draft (D2); GTDB release 232 (D3)
- **Inputs:** The closed *M. indicus* assembly GCF_049554935.1 (element within NZ_CP186926.1, positions 978,125–978,270) and the 95 Methanococcales and Methanopyrales assemblies from GTDB release 232 (23 of *Methanocaldococcus*), except those of *Methanopyrus*. The four species with a detached element form three lineages: *M. indicus* with its closest relative (draft assembly GCA_024278985.1), *M. villosus* and *M. infernus*.
- **Method:** A custom program scored the best helix, without gaps or mismatches, between the 75 nt before the element’s hairpin and positions +4 to +75 after each UGA (3 points per GC pair, 2 per AU, and 0.5 per GU). Controls included 4,184–6,725 equivalent windows past cysteine codons per genome and 5,000 random genomic windows. The cysteine-codon comparison (*P* below 0.01 for both genes) was specified in advance, with gene positions known. The 124 sites (in at most 107 reading frames) were ranked in a separate search, and the *fwuB* score was also compared with the second-best matches of 12 random genomic stretches.
- **Outputs:** Pairing score, rank, and *P* value for each gene in each assembly, and pairing score for each conserved UGA-containing frame in *M. indicus*.

### E3. In genome alignments of *M. indicus* and its closest relative, the pairing region of the detached element is nearly identical, whereas the adjacent sequence has diverged.

Among 15 *Methanocaldococcus* genomes with the hairpin-containing element, 11 carry it 52–210 nt downstream of *fwuB*, where related genera encode the SECIS of this gene. Indeed, the reported *fwuB* SECIS of *M. jannaschii* [2][10] is probably the element’s hairpin. The same locus has also been predicted to encode a small RNA, cnr16 [11], and has a reported transcription start site [12]. In the other four genomes, the element is detached from *fwuB* and could be merely a decaying relic of the gene’s 3′ untranslated region. However, the part of the element that is complementary to *fwuB* and *hdrA* (the pairing region) differs at only 1 of 43 nucleotides between *M. indicus* and its closest relative. By comparison, the sequence linking this region to the hairpin differs at 8 of 19 aligned positions (four substitutions and four gaps). Only 12 of the 43 nucleotides pair with *fwuB* alone, and the one substitution lies among them and is offset by a compensatory change in *fwuB*. Similarly, visual inspection showed that three species differ in the sequence past the *fwuB* UGA, yet each retains a match to its own element. Complementarity has thus persisted in these genomes despite changes in sequence.

**Limitations.** Antisense regulation would explain the element’s conservation just as well as supplying a SECIS. Selection for complementarity remains unproven: third codon positions were not clearly more conserved inside the *hdrA* pairing site than outside it.

- **Data:** *M. indicus* genome (D1); *M. indicus* lineage draft (D2); GTDB release 232 (D3)
- **Inputs:** The element and its matching sites in *M. indicus* (GCF_049554935.1) and its closest relative, and 41 genomes from *Methanocaldococcus* and a related family.
- **Method:** Orthologs of the element were identified with BLAST and located relative to *fwuB*. In separate analyses, differences were counted in the 43-nt pairing region and in a global alignment of the sequence between that region and the hairpin. Compensatory changes were identified by aligning elements to their matching sites with fitted offsets. The post hoc analysis accounted for the phylogeny and used positions chosen after inspection.
- **Outputs:** Distance of the element from *fwuB* in each genome, differences in each region, and the number and timing of compensatory changes.

### E4. Metagenomic reads from two wild samples of *M. indicus* often carry a cysteine codon instead of the *fwuB* UGA, leaving the gene’s need for a SECIS uncertain.

The cultured strain of *M. indicus* retains the UGA in its single copy of *fwuB*, and the conjecture assumes that this codon is read as selenocysteine. An allele with a cysteine codon at this position, however, would not need a SECIS. In two wild samples of *M. indicus*, both from hydrothermal vents, such alleles accounted for 20% and 36% of the reads covering this site (28% and 35% in a separate count). By comparison, a cysteine codon occupied the selenocysteine site of *hdrA* in 0 of 148 reads from one sample and 2 of 649 reads from the other. In these populations, cysteine alleles are thus common in *fwuB*, which lacks a detectable cis SECIS, but rare in *hdrA*, which is followed by the SECIS of its neighbor *vhuD*. The counts cannot distinguish among three explanations for this difference: the distant element could supply its SECIS inefficiently in trans, *fwuB* could have a weak, undetected cis hairpin, or this gene could generally tend to acquire cysteine.

**Limitations.** The *fwuB* gene may simply be losing selenocysteine, making a separately supplied SECIS unnecessary. Cysteine codons replaced UGA in over half of wild reads from an *M. infernus* relative whose putative SECIS element is also detached from *fwuB*.

- **Data:** Wild *M. indicus* sequencing reads; *M. indicus* genome (D1)
- **Inputs:** Reads covering the selenocysteine sites of *fwuB* and *hdrA* from two hydrothermal vent metagenomes containing *M. indicus* (SRR33094770 and SRR33094772), and the assembly of the cultured strain (GCF_049554935.1). Further reads came from the relative of *M. infernus* (SRR33214776 and SRR33214774), the sample with an attached element (SRR32938010) and the Okinawa vent sample (DRR750727).
- **Method:** Codons at the selenocysteine sites of *fwuB* and *hdrA* were counted in the reads with a custom program, and the two genes were compared by their fraction of cysteine codons.
- **Outputs:** Fraction of reads with a cysteine codon at the selenocysteine site of each gene.

## Validation

_None._

## Follow-ups

*If a separate RNA supplies the selenocysteine insertion sequence (SECIS) for fwuB in Methanocaldococcus indicus…*

### Q1. Does *hdrA* mRNA withhold the separate RNA from *fwuB* when selenium is scarce?

Competition for one RNA could decide which proteins receive a cell’s limited selenium. The separate RNA is predicted to pair even better with *hdrA*, a selenoprotein gene already followed by a SECIS. Like a *Salmonella* transcript that binds a small RNA and promotes its degradation [13], *hdrA* mRNA may act as a decoy until selenium lets ribosomes pass the UGA and thereby block pairing. An answer could show whether FwuB synthesis waits for HdrA, coordinating two enzymes that share a complex [14] in *Methanococcus maripaludis*.

### Q2. Does the separate RNA let *fwuB* evolve back and forth between selenocysteine and cysteine?

Dropping and regaining selenocysteine could let a lineage adapt as its selenium supply changes. Losses and gains both occur: vertebrates repeatedly replaced selenocysteine with cysteine [15], whereas bacterial replacements appear to run mostly the other way [16]. An unused SECIS should decay, but the separate one may persist if it also aids *hdrA* recoding, so natural cysteine alleles of *fwuB* could revert with one mutation. Recurrent reversals might show that a surviving SECIS can make selenocysteine loss temporary.

## Data sources

### D1. *M. indicus* genome

Closed genome assembly of cultured *Methanocaldococcus indicus* carrying the element

- [GCF_049554935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049554935.1/)
- [NZ_CP186926.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP186926.1)

### D2. *M. indicus* lineage draft

Draft assembly of a *Methanocaldococcus* relative in the *M. indicus* lineage

- [GCA_024278985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024278985.1/)

### D3. GTDB release 232

Genome taxonomy set; 95 Methanococcales and Methanopyrales assemblies used

### D4. UniProt Swiss-Prot

Reviewed selenoprotein sequences used as homology queries

### D5. NCBI Methanococci assemblies

60 Methanococci assemblies released September 2025 to December 2026, scanned for *fwuB*

## References

1. Berry et al. 1993, The EMBO Journal. “Functional characterization of the eukaryotic SECIS elements which direct selenocysteine insertion at UGA codons.” Mutational analysis of rat selenoprotein P, deiodinase, and glutathione peroxidase SECIS elements identified critical conserved nucleotides; downstream-linked SECIS elements directed selenocysteine insertion at UGAs in any position; in COS-7 cells and *Xenopus* oocytes, a SECIS on a separate plasmid or RNA weakly restored expression of a UGA-containing mRNA, which the authors judged probably too inefficient to matter in vivo. [Link](https://doi.org/10.1002/j.1460-2075.1993.tb06001.x)
2. Wilting et al. 1997, Journal of Molecular Biology. “Selenoprotein synthesis in archaea: identification of an mRNA element of *Methanococcus jannaschii* probably directing selenocysteine insertion.” Identified seven *Methanococcus jannaschii* selenoproteins and a conserved mRNA element, mostly in 3′ untranslated regions, that was exclusively linked to selenoprotein genes and proposed to direct selenocysteine insertion. [Link](https://doi.org/10.1006/jmbi.1996.0812)
3. Thaenert et al. 2024, Proceedings of the National Academy of Sciences. “Engineered mRNA–ribosome fusions for facile biosynthesis of selenoproteins.” Engineered ribosomes whose 16S rRNA was fused to a SECIS read UAG codons as selenocysteine and produced three functional selenoproteins in *E. coli*. [Link](https://doi.org/10.1073/pnas.2321700121)
4. Taylor et al. 2016, Current Topics in Medicinal Chemistry. “Cellular Selenoprotein mRNA Tethering via Antisense Interactions with Ebola and HIV-1 mRNAs May Impact Host Selenium Biochemistry.” Predicted and gel-shift-confirmed antisense pairing of host selenoprotein mRNAs with Ebola and HIV-1 mRNAs near conserved UGA codons, proposing SECIS capture for selenocysteine insertion. [Link](https://doi.org/10.2174/1568026615666150915121633)
5. Stubbs et al. 2024, Pathogens. “Modular Polymerase Synthesis and Internal Protein Domain Swapping via Dual Opposed Frameshifts in the Ebola Virus L Gene.” The study proposed that an Ebola L-gene region antisense to human *DIO2* mRNA could capture its SECIS element, building on the 2016 SECIS-capture model, and confirmed duplex formation in vitro. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11510084/)
6. Premadasa et al. 2021, American Journal of Biopharmacy and Pharmaceutical Sciences. “Selenium-Dependent Read Through of the Conserved 3’-Terminal UGA Stop Codon of HIV-1 nef.” In a human cell reporter, read-through of the HIV-1 *nef* UGA rose with selenium. The signal fell by about 67% with an siRNA against host *TXNRD1* (mRNA down 27–28%), significantly more than with *GAPDH* (about 50%) or scrambled siRNA. Selenocysteine was not shown. [Link](https://doi.org/10.25259/ajbps_6_2021)
7. Mariotti et al. 2016, Molecular Biology and Evolution. “Lokiarchaeota Marks the Transition between the Archaeal and Eukaryotic Selenocysteine Encoding Systems.” Analyzed Lokiarchaeota selenoproteins in five families and found eukaryote-like SECIS structures resembling the archaeal VhuD SECIS, marking an intermediate Sec-encoding system. [Link](https://doi.org/10.1093/molbev/msw122)
8. Su et al. 2005, Nucleic Acids Research. “Selenocysteine insertion directed by the 3'-UTR SECIS element in *Escherichia coli*.” Placing an *E. coli* SECIS in the 3'-UTR beside sequence complementary to the region after the UGA allowed selenocysteine insertion into mammalian PHGPx, though tryptophan predominated. [Link](https://doi.org/10.1093/nar/gki547)
9. Peiter et al. 2025, RNA Biology. “Defining the methanogenic SECIS element in vivo by targeted mutagenesis.” Using a *Methanococcus maripaludis* reporter, a 5′-UTR SECIS supported Sec insertion; *bla*-complementary flanks did not significantly change activity but lowered mRNA about threefold, and the *fwuB* SECIS gave roughly half activity. [Link](https://doi.org/10.1080/15476286.2025.2472448)
10. Kryukov and Gladyshev 2004, EMBO Reports. “The prokaryotic selenoproteome.” The study surveyed the prokaryotic selenoproteome, the set of selenocysteine-containing proteins encoded across prokaryotic genomes. [Link](https://doi.org/10.1038/sj.embor.7400126)
11. Schattner 2002, Nucleic Acids Research. “Searching for RNA genes using base-composition statistics.” Screening the *Methanococcus jannaschii* genome by (G+C)% and CG dinucleotide frequency recovered known structural RNAs and predicted 19 candidate noncoding RNAs. [Link](https://doi.org/10.1093/nar/30.9.2076)
12. Smollett et al. 2017, Nature Microbiology. “A global analysis of transcription reveals two modes of Spt4/5 recruitment to archaeal RNA polymerase.” A global analysis of archaeal transcription revealed two modes by which the elongation factor Spt4/5 is recruited to RNA polymerase. [Link](https://doi.org/10.1038/nmicrobiol.2017.21)
13. Figueroa-Bossi et al. 2009, Genes & Development. “Caught at its own game: regulatory small RNA inactivated by an inducible transcript mimicking its target.” In *Salmonella*, an RNA from the *chb* operon paired with the small RNA ChiX and promoted its degradation, relieving the silencing of *chiP*. [Link](https://doi.org/10.1101/gad.541609)
14. Costa et al. 2010, Proceedings of the National Academy of Sciences. “Protein complexing in a methanogen suggests electron bifurcation and electron delivery from formate to heterodisulfide reductase.” A protein complex from *Methanococcus maripaludis* contained both heterodisulfide reductase and formylmethanofuran dehydrogenase, evidence of a physical link between these two steps of methanogenesis. [Link](https://doi.org/10.1073/pnas.1003653107)
15. Mariotti et al. 2012, PLoS ONE. “Composition and Evolution of the Vertebrate and Mammalian Selenoproteomes.” A comparison of 44 sequenced vertebrates traced 12 replacements of selenocysteine with cysteine, and found that glutathione peroxidase 6 lost selenocysteine several times independently. [Link](https://doi.org/10.1371/journal.pone.0033066)
16. Zhang et al. 2006, Genome Biology. “Dynamic evolution of selenocysteine utilization in bacteria: a balance between selenoprotein loss and evolution of selenocysteine from redox active cysteine residues.” Comparative genomics of bacteria suggested that replacement of cysteine with selenocysteine was a general trend for most selenoproteins, and detected few replacements in the reverse direction. [Link](https://doi.org/10.1186/gb-2006-7-10-r94)

## Related conjectures

- [193. A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine](../../01-genetic-codes/193-possible-uga-recoding-in-bacteroidota/conjecture.md)
- [20. Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs](../../01-genetic-codes/020-glutamine-at-stop-codons/conjecture.md)
- [288. The tyrosine tRNA intron of some archaea may guide pseudouridylation of its own tRNA precursor](../../03-splicing/288-a-candidate-guide-rna-in-a-trna-intron/conjecture.md)
- [165. Some soil bacteria may encode antisense RNAs that silence their own mistranslating tRNAs](../../01-genetic-codes/165-antisense-partners-of-trna-like-genes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). An archaeal selenoprotein mRNA may obtain its selenocysteine insertion hairpin by pairing with a separate RNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/246

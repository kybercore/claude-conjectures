---
id: 121
title: "The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Invertebrates", "Code and translation", "Organelles and symbiosis", "Genetic code and translation", "Frameshifting", "Mitochondria", "Codon reassignment", "Insects", "Genetic code", "Translation", "Codon length", "Ribosomal frameshifting", "Parasitoid wasps", "Agathidine wasps (Braconidae: Agathidinae)", "Animals", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Genomes"]
related: [30, 256, 67, 72]
version: 3
released_at: "2026-12-17T16:20:08Z"
source: "https://conjectures.claude.com/genome-gazing/121"
---

# 121. The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine

## Teaser

The mitochondrial genes of these wasps appear broken by one-nucleotide deletions, yet hardly any frameshifts remain when CU is read as a complete codon.

## Significance if true

Ribosomes read mRNA in triplets, so deleting one nucleotide normally shifts the reading frame and inactivates a gene. However, some agathidine parasitoid wasps have such deletions in apparently functional mitochondrial genes. If the conjecture is correct, a threonine codon shortened from ACU to CU would still be read as threonine, keeping these genes in frame. Two-base and three-base codons would then coexist in an animal genetic code. Evolution could thus change a codon’s length as well as its meaning in animal mitochondria, as once proposed for those of the protist *Perkinsus*.

## Summary

Earlier studies proposed that RNA editing corrects the agathidine deletions or that ribosomes regain the reading frame by slipping back one nucleotide [1][2][3]. A third possibility, two-base decoding, has been shown for one bacterial tRNA in vitro and proposed for a second tRNA [4], but only inferred for mutant tRNAs in living bacteria [5][6] (Fig. 1a). Mitochondrial gene sequences from ten agathidine specimens now place 89% of the deletions within two codons of an in-frame CU, compared with 21% of simulated random deletions (Fig. 1b). This CU would normally begin a leucine triplet, but reading it as a complete codon removes nearly every frameshift (Fig. 1a). At positions conserved in at least 90% of other insects, CU almost always corresponds to threonine, even after a U, where a slip would give serine (UCU). Moreover, RNA from all three species tested still contains the deletions. Rather than editing their RNA, the mitochondria of some agathidines may thus routinely read CU as a two-base threonine codon.

![The threonine codon ACU of other insects is shortened to CU in the mitochondrial mRNA of some agathidine wasps and may still be read as threonine, keeping the frame, above bars showing that 89% of deletions lie near CU against 21% of random ones and that all 23 deletions after U at conserved sites match threonine rather than serine.](figures/figure.svg)

**Fig. 1.** Mitochondria of some agathidine wasps may read CU as a two-base threonine codon. (a) A one-nucleotide deletion, probably from the three-base codon ACU, leaves CU in the mRNA. Two-base decoding would keep the reading frame, whereas triplet decoding would give leucine and then out-of-frame residues (crosses). N is any base, and dashes mark proposed or predicted decoding. (b) Of 181 agathidine deletions, 161 (89%) lie within two codons of an in-frame CU, one that begins a codon, compared with 40 of 192 random deletions (21%) simulated in other braconid wasps. (c) Where CU follows U, a ribosome slipping back one nucleotide would read UCU as serine. Yet at conserved positions, where at least 90% of other insects share one residue, all 23 such deletions (at 11 positions) match threonine and none match serine. Both bars score the same deletions against other insects’ residue. A slip remains possible after UUU, where other insects favor serine at 7 of 14 positions, conserved or not.

## Outcome

_None._

## Evidence

### E1. Mitochondrial gene sequences from ten agathidine specimens place most one-nucleotide deletions near an in-frame CU.

Frameshifts were common in the mitochondrial genes of agathidines but almost absent from those of 33 other species of braconid wasp (3 frameshifts in 108,593 codons). The position of each underlying deletion in the agathidines was estimated by alignment to protein profiles, without any assumption about CU. Of 181 deletions, 161 (89%) lay within two codons of an in-frame CU, that is, a CU that begins a codon. By contrast, only 40 of 192 random deletions (21%) simulated in the genes of other braconids lay this close (Fig. 2). In agathidine sequences assembled from insect trap samples, most deletions were also near CU (19 of 21). To test whether a two-base codon could restore the reading frame, each of the 16 dinucleotides was tried in turn. Of these, CU gave the best alignment in all 74 frameshifted gene fragments, although the next best dinucleotide matched 72.5% as many codons (under 70% was expected). In the ten specimens, CU hardly ever aligned as the start of a normal leucine triplet (CUN). Reading CU instead as a complete codon removed nearly every frameshift across 27,274 codons from these specimens and did not leave any premature stop codons.

![Below a gene drawing that marks an example deletion within two codons of an in-frame CU, bars show that 89% of deletions in ten agathidine wasp specimens and 90% in agathidines from insect traps lie in this window, against 21% of random deletions simulated in other braconid wasps.](figures/ev-rule-chart.svg)

**Fig. 2.** Most one-nucleotide deletions in the mitochondrial genes of agathidine wasps lie near an in-frame CU, that is, a CU that begins a codon. The diagram shows one deletion within two codons of this CU. Bars give the percentage of deletions inside this window for ten agathidine specimens (161 of 181, 89%), agathidine sequences from insect trap samples (19 of 21, 90%), and a control of random deletions simulated in the genes of other braconid wasps (40 of 192, 21%). The agathidine deletions share alignment positions and are therefore not independent observations.

**Limitations.** The deletions are not independent observations, because many occupy the same positions in different specimens. Deletions were expected in all agathidines but occurred in the published barcodes of only 8 of 19 species.

- **Data:** NCBI SRA sequencing runs; DNA barcode libraries; Mitochondrial genome records
- **Inputs:** Logan assemblies supplied contigs from nine agathidine DNA capture runs (PRJNA814466), one *Liragathis javana* RNA run (SRR14710222), and an eleventh specimen sequenced inside a moth larva (SRR26527548). Barcodes of *cox1*, a gene surveyed across ichneumonoid wasps [7], came from 19 published agathidine sequences and from the BIOSCAN-5M and CanadianInvertebrates-ML libraries. Insect traps contributed 155 contigs from 153 SRA runs. The comparisons used 35 mitochondrial genomes from 33 other braconid species and 396 insect mitochondrial records.
- **Method:** Custom programs aligned protein profiles to DNA, with the same penalty for a frameshift at any position. The second aligner used a profile built from other braconids’ *cox1* barcodes for the trap contigs and barcodes, and MAFFT profiles seeded from Swiss-Prot for whole mitochondrial genes. Random deletions in intact sequences provided the baselines, in which at most 38% of deletions lay near CU. Trap contigs needed at least 93% identity to an agathidine barcode over 200 nucleotides and were clustered at 97% identity. Thresholds were specified in advance, except for a 92% barcode-identity cutoff for the other public sequences. The trap data were chosen after other results were known.
- **Outputs:** Frameshifts, deletions, and CUN triplets were recorded for each specimen, gene, and alignment position, with positions numbered on honey bee proteins.

### E2. Raw DNA reads almost always contain the deletions, and so do RNA reads, which argues against RNA editing in the three species tested.

The agathidine deletions are unlikely to be assembly errors, because they were present in all but one of about 3,800 DNA reads from seven specimens (Fig. 3). The deletions also appear to lie in functional genes rather than nuclear pseudogenes, which would coexist with an intact copy. Such a copy could not be found for 176 of 177 deletions, and dN/dS remained low downstream of the *cox1* deletions (0.04–0.21), as expected under purifying selection. The transcripts of these genes could still be corrected by RNA editing [1][2], which would add the missing nucleotide. However, in the agathidine *Liragathis javana*, an exact-match search did not detect an added nucleotide in any of 7,927 RNA-seq reads spanning 16 deletions (Fig. 3). A wider version of this search (an added nucleotide counted at any of 14 positions beside the match, not 3) readily detected editing in the slime mold *Physarum* (1,137 of 1,146 reads). When the whole *L. javana* library was aligned, insertions were rare both near the deletions (0.19% of reads) and elsewhere (0.10%). In two further agathidine species, the deletions were present in all 75 distinct RNA reads spanning them. Most mRNAs of these three species thus appear to remain uncorrected.

![Bars under drawings of a read with one nucleotide missing and a read with one added show the deletion in all but one of about 3,800 wasp DNA reads and in all 7,927 and 75 wasp RNA reads, whereas 1,137 of 1,146 RNA reads of the positive control, the slime mold Physarum, have an added nucleotide. One wasp read has an added nucleotide.](figures/ev-reads-chart.svg)

**Fig. 3.** Agathidine wasp reads almost always contain the mitochondrial deletions, arguing against RNA editing in the three species tested. Bars show percentages of reads lacking (left) or carrying (right) an added nucleotide. Deletions appear in all but one of about 3,800 DNA reads, all 7,927 *Liragathis javana* RNA reads, and all 75 RNA reads from two further species. These two species were found by searching for the deletions, so fully edited sites would have been missed. One read has an added nucleotide, but none restores the deleted A. In the positive control, *Physarum*, which edits its RNA, 1,137 of 1,146 reads carry an added nucleotide.

**Limitations.** RNA editing remains possible in other agathidines and a small fraction of transcripts. The pseudogene test gave dN/dS of 0.62 in one species pair, above the conjecture’s rejection cutoff, although species without deletions had similar values.

- **Data:** NCBI SRA sequencing runs; RNA-seq reads; Targeted DNA capture reads
- **Inputs:** DNA reads came from capture runs (PRJNA814466) of seven agathidine specimens. *L. javana* RNA came from one poly(A) library (SRR14710222), and 58 million of its 145 million fragments were used for the exact-match search. The two further species, both unnamed, were contaminants in RNA libraries from a pupa of the moth *Citripestis eutraphera* (SRR39352451) and from *Paulownia* trees (SRR11787964, SRR11787965, and SRR11787966). Field-sample amplicons, apparently from one of these species, supplied DNA for 1 of their 14 deletions (PRJNA1171891). *Physarum* reads came from SRR291633.
- **Method:** Reads were retrieved from both strands by exact matches to 13–16 nucleotides beside each deletion, with complete ACU codons and out-of-frame CU as negative controls. A custom program aligned the whole *L. javana* library and counted insertions within four nucleotides of a deletion in 84,439 reads. Contigs of any depth were searched for intact gene copies. The criterion for rejecting editing (insertions in under 1% of reads) and the dN/dS cutoffs were specified in advance. The 0.5 cutoff was set aside post hoc, after an exploratory comparison with species lacking deletions.
- **Outputs:** Intact gene copies and reads with or without an added nucleotide were counted for each deletion, and dN/dS was recorded for each species pair.

### E3. Insect protein alignments show that CU nearly always corresponds to threonine at strictly conserved positions, even where a ribosomal slip would give serine.

The amino acid that CU would encode was inferred at strictly conserved positions, where at least 90% of 396 other insects share one residue. In 11 agathidine specimens, this residue was threonine for 74 of 75 deletions (Fig. 4). In addition, CU and the ordinary threonine codons (ACN) replaced each other between species, as expected if they encode the same amino acid. However, a ribosome could also regain the frame by skipping CU or by slipping back one nucleotide (a −1 slip). Skipping is unlikely, because the protein would lose a conserved residue, which is missing from other insects in only 2 of 17,593 cases. A slip would reread the nucleotide before CU, giving threonine (ACU) after A but serine (UCU) after U, whereas a two-base codon would give the same residue after either. Yet at strictly conserved positions, the shared residue was threonine for all 23 deletions in which CU follows U (Figs. 1c, 4). This result argues against a slip at these positions.

![Codon diagrams show that a two-base codon would give threonine after A or U whereas a ribosomal slip would give serine after U, and bars below show that other insects conserve threonine for 51 of 52 wasp deletions after A and for all 23 after U.](figures/ev-residue-chart.svg)

**Fig. 4.** In agathidine wasp mitochondria, CU at one-nucleotide deletions nearly always corresponds to threonine at strictly conserved positions, where at least 90% of 396 other insects share one residue. Diagrams (top) show the residue expected if CU is a two-base codon or if the ribosome slips back and rereads the preceding nucleotide (curved arrows). Bars (bottom) give the percentage of deletions in 11 specimens that match each conserved residue. After A, 51 of 52 deletions match threonine and one matches serine. After U, where a slip predicts serine, all 23 deletions (at 11 positions) match threonine.

**Limitations.** Threonine is only inferred from other insects, because the wasp proteins have not been sequenced. A threonine tRNA slipping back regardless of the preceding nucleotide would yield the same protein as two-base decoding.

- **Data:** Insect mitochondrial records; NCBI SRA sequencing runs; UniProtKB/Swiss-Prot
- **Inputs:** The analysis used 212 deletions from 11 specimens, including one sequenced inside a moth larva, and 18 from published barcodes. The references were 396 mitochondrial records of insects other than agathidines (49 ichneumonoids, 92 other Hymenoptera, and 255 other insects). Separate counts used runs of other braconids (SRP366644) and arthropod mitochondrial proteins from UniProtKB/Swiss-Prot.
- **Method:** The residues of the reference insects were counted at the alignment position of each deletion. The looser cutoff was 70% conservation among ichneumonoids. The more common of threonine and serine was counted as favored at a position, unless both were under 10%. One of the other aligners, a custom program, allowed two-nucleotide steps anywhere on MAFFT profiles of the arthropod proteins. The comparison of threonine with serine after U was specified in advance, whereas the analyses of UUU and of skipped residues were exploratory.
- **Outputs:** The reference residue, the preceding nucleotide, and the preceding codon were recorded for each deletion.

### E4. Sequences upstream of CU mostly do not permit a conventional ribosomal slip, and the nucleotide that a slip would reread varies between species.

The agathidine sequences were tested against two predictions of a conventional −1 ribosomal slip, a response to tRNA shortage that is known in bacteria [8] and debated in human mitochondria [9][10]. First, the P-site tRNA on the codon before CU must be able to re-pair one nucleotide upstream [8], but only 44 of 112 distinct sequence contexts (39%) allowed this re-pairing (Fig. 5a). Second, the nucleotide before CU should be constrained, because a slip would reread this third codon position as a first position. Yet this nucleotide differed between the closest species at 7 of 39 shared deletions (18%). This rate is closer to that of third codon positions (13.9%) than to that of first positions (3.9%; Fig. 5b). Such variation fits a two-base codon, although the tRNA that would read it is unidentified. A leucine tRNA normally reads CUN, but its gene was missing from the usual locus in all nine deletion-bearing specimens that could be checked, as it was in three relatives without deletions; a survey of mitochondrial genomes had also not recovered this gene in three agathidines [11]. Instead, a bacterial precedent makes the threonine tRNA a candidate. A frameshifting *Escherichia coli* tRNA [12] needs U36 in its anticodon to read two bases [4], and in the wasp mitochondria, only the threonine tRNA combines U36 with a G35 that could pair with the C of CU.

![Below drawings of a tRNA slipping back and of the nucleotide that would be reread, bars show that the tRNA could re-pair in 39% of contexts before CU, above the 23% control but short of the 60% that would support a slip, and that the nucleotide before CU differs between close species at 18% of shared deletions, nearer third codon positions (13.9%) than first (3.9%).](figures/ev-slip-chart.svg)

**Fig. 5.** Agathidine wasp sequences before CU mostly do not permit a conventional −1 ribosomal slip, although one is not excluded. (a) The tRNA could re-pair one nucleotide upstream in 44 of 112 four-nucleotide contexts before CU (39%), compared with 23% of 247 contexts before ordinary ACU codons (control). At least 60% would support a slip. (b) A slip would reread the nucleotide before CU (N) as a first codon position. However, N differs between the closest species at 7 of 39 shared deletions (18%), nearer the rate at third positions (13.9%, control) than at first positions (3.9%).

**Limitations.** Sequence patterns cannot exclude ribosomal slippage, which the leucine tRNA’s possible absence could cause [13]. Variation in the nucleotide before CU came mostly from one species pair and, in stricter comparisons, did not clearly exceed that of first codon positions.

- **Data:** NCBI SRA sequencing runs; Assembled mitochondrial contigs
- **Inputs:** The upstream sequence could be read for 180 deletions in codon alignments of ten specimens (PRJNA814466, SRR14710222). In-frame ACU codons from these specimens and from relatives without deletions provided 247 control contexts. The closest species were one pair in *Agathis* and one in *Alabagrus*.
- **Method:** Each context, defined as the codon before CU and one further upstream nucleotide, was counted once per position. A custom program tested whether the first two positions of that codon could both re-pair, allowing G·U pairs. The cutoffs, specified in advance, were re-pairing in at least 60% of contexts to support a slip and in under 35% to reject one. Changes in the nucleotide before CU were counted in species pairs under 10% divergence, and the stricter comparisons used matched codons or excluded conserved threonine positions. The analyses of conserved positions and of A before CU were exploratory. Contigs were searched for the leucine tRNA gene upstream of *nad1*.
- **Outputs:** The analysis recorded the pairing class of each context, the observed and expected changes before CU in each comparison, and the presence of the tRNA gene in each specimen.

## Validation

_None._

## Follow-ups

*If mitochondria of some agathidine wasps read CU as a two-base codon for threonine…*

### Q1. Can other codons beginning with A shrink to two bases once a competing tRNA is lost?

The triplet code may contain a two-base code, normally hidden by competition among tRNAs. In isolated *Escherichia coli* ribosomes, an rRNA adenine can mimic a codon’s first base [4], letting one tRNA read GC as AGC. Reading CU as ACU fits this pattern, and the wasps may lack the competing leucine tRNA, a kind of loss implicated in mitochondrial code changes [14] in other eukaryotes. Finding CG read as threonine (ACG) where the competing arginine tRNA is missing could reveal a general route to two-base codons.

### Q2. Have the wasps’ mitochondrial proteins evolved through short frameshifts that a downstream CU corrects?

Mixing codon lengths could make a genetic code partly self-correcting. After a one-base deletion, a two-base step at the first CU in the shifted frame would restore the original frame, much as certain words resynchronize some variable-length digital codes [15]. Unless a stop codon intervened, one mutation could thus rewrite several amino acids, as paired frameshifts apparently did in a few human genes [16]. Short rewritten stretches, each ending in threonine, might show that normally destructive mutations now supply protein variation.

## Data sources

### D1. Agathidine sequencing runs

DNA capture runs of seven agathidine genera, *Liragathis javana* RNA, and moth larvae carrying an agathidine

- [PRJNA814466](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA814466)
- [SRP366644](https://www.ncbi.nlm.nih.gov/sra/?term=SRP366644)
- [SRR18533327](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533327)
- [SRR18533350](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533350)
- [SRR18533351](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533351)
- [SRR18533352](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533352)
- [SRR18533353](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533353)
- [SRR18533354](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533354)
- [SRR18533363](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533363)
- [SRR18533451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533451)
- [SRR18533515](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533515)
- [SRR14710222](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14710222)
- [SRR26527548](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26527548)
- [SRR26527566](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26527566)

### D2. Other wasp runs

*Therophilus tumidulus*, *Sigalphus*, *Acampsis alternipes*, the fairyfly *Chrysoctonus*, and braconid control projects

- [ERR13762716](https://www.ebi.ac.uk/ena/browser/view/ERR13762716)
- [SRR18533493](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18533493)
- [SRR18432342](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18432342)
- [SRR21788806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21788806)
- [PRJNA1254093](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1254093)
- [PRJNA1513666](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1513666)

### D3. Insect trap runs

Public trap metabarcoding runs whose contigs match agathidine barcodes

- [SRP396470](https://www.ncbi.nlm.nih.gov/sra/?term=SRP396470)
- [SRP641270](https://www.ncbi.nlm.nih.gov/sra/?term=SRP641270)
- [SRP259356](https://www.ncbi.nlm.nih.gov/sra/?term=SRP259356)
- [ERP146205](https://www.ncbi.nlm.nih.gov/sra/?term=ERP146205)
- [SRP409201](https://www.ncbi.nlm.nih.gov/sra/?term=SRP409201)
- [SRP396880](https://www.ncbi.nlm.nih.gov/sra/?term=SRP396880)
- [ERP169487](https://www.ncbi.nlm.nih.gov/sra/?term=ERP169487)
- [SRP463815](https://www.ncbi.nlm.nih.gov/sra/?term=SRP463815)
- [SRR35998457](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35998457)
- [SRR36021619](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36021619)
- [SRR35990242](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35990242)

### D4. Barcode libraries

BIOSCAN-5M and CanadianInvertebrates-ML insect *cox1* barcodes, and published agathidine barcodes

### D5. Editing and flatworm controls

RNA of the editing slime mold *Physarum* and of *Macrostomum* flatworms

- [SRR291633](https://www.ncbi.nlm.nih.gov/sra/?term=SRR291633)
- [SRR11928683](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928683)
- [SRR35702746](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35702746)
- [SRR35702748](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35702748)
- [SRR35702751](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35702751)
- [SRR11928753](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928753)

## References

1. Sharkey et al. 2022, ZooKeys. “More discussion of minimalist species descriptions and clarifying some misconceptions contained in Meier et al. 2021.” Agathidine *cox1* barcodes with one-base deletions were argued to be functional, carrying a subfamily-wide −1 frameshift possibly removed by unknown RNA editing, not pseudogenes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9848685/)
2. Hrcek et al. 2011, Molecular Ecology Resources. “Molecular detection of trophic links in a complex insect host–parasitoid food web.” DNA barcoding of hosts, parasitoids, and tissue remnants revealed a caterpillar–parasitoid food web; frequent one-base deletions in agathidine barcodes were suggested to be corrected by RNA editing or −1 frameshifting. [Link](https://pubmed.ncbi.nlm.nih.gov/21535428/)
3. Sharkey and Stoelb 2012, Journal of Hymenoptera Research. “Revision of *Zelodia* (Hymenoptera, Braconidae, Agathidinae) from Thailand.” Noted scattered one-base deletions in most agathidine *cox1* barcodes and suggested that a programmed frameshift decodes the genes. [Link](https://doi.org/10.3897/jhr.26.2527)
4. Krishnaswamy et al. 2025, Nature Communications. “Doublet decoding of tRNASer3 demonstrates plasticity of ribosomal decoding center.” Cryo-EM showed *E. coli* tRNASer3 reading a GCA codon’s first two bases via G-C pairs, with U36 Hoogsteen-paired to A1493; in vivo frequency presumably low. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12202706/)
5. O’Mahony et al. 1989, Journal of Bacteriology. “Suppression of a -1 frameshift mutation by a recessive tRNA suppressor which causes doublet decoding.” A recessive suppressor mapping to the glycine tRNA(Gly2) gene suppressed a -1 frameshift at GGA in *Escherichia coli* and *Salmonella typhimurium*, from which doublet decoding was inferred. [Link](https://pubmed.ncbi.nlm.nih.gov/2472379/)
6. Atkins & Björk 2009, Microbiology and Molecular Biology Reviews. “A Gripping Tale of Ribosomal Frameshifting: Extragenic Suppressors of Frameshift Mutations Spotlight P-Site Realignment.” Reviewed bacterial and yeast frameshift-suppressor tRNAs and proteins, concluding they mainly cause P-site realignment rather than altered translocation, and noting that no -1 suppressor tRNA has a shortened anticodon loop. [Link](https://pubmed.ncbi.nlm.nih.gov/19258537/)
7. Quicke et al. 2012, Molecular Ecology Resources. “Utility of the DNA barcoding gene fragment for parasitic wasp phylogeny (Hymenoptera: Ichneumonoidea): data release and new measure of taxonomic congruence.” Analyzed barcoding *cox1* sequences from about 4168 putative ichneumonoid species, finding taxonomic congruence broadly increased with the number of included sequences. Also recorded single-base deletions in agathidine *cox1* barcodes, recovered with several primer pairs and in specimens from distant localities, and left open whether they mark pseudogenes. [Link](https://doi.org/10.1111/j.1755-0998.2012.03143.x)
8. Barak et al. 1996, Journal of Molecular Biology. “On the Mechanism of Leftward Frameshifting at Several Hungry Codons.” Examined leftward frameshifting at hungry codons in *E. coli*. [Link](https://pubmed.ncbi.nlm.nih.gov/8642590/)
9. Temperley et al. 2010, Science. “Hungry Codons Promote Frameshifting in Human Mitochondrial Ribosomes.” Proposed that human mitochondrial ribosomes shift −1 at AGA and AGG codons, which places a standard stop codon in the A site. [Link](https://doi.org/10.1126/science.1180674)
10. Krüger et al. 2023, Nature Communications. “Human mitochondria require mtRF1 for translation termination at non-canonical stop codons.” Found that human mitochondria require mtRF1 to terminate at AGA and AGG, questioning the need for a −1 shift. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9810596/)
11. Jasso-Martínez et al. 2022, BMC Ecology and Evolution. “Mitochondrial phylogenomics and mitogenome organization in the parasitoid wasp family Braconidae (Hymenoptera: Ichneumonoidea).” Assembled 132 new ichneumonoid mitogenomes, mostly braconid, supplied a reading-frame-checked concatenated alignment, and tabulated genes not recovered, including the CUN leucine tRNA gene in three agathidines. [Link](https://doi.org/10.1186/s12862-022-01983-1)
12. Atkins et al. 1979, Cell. “Normal tRNAs promote ribosomal frameshifting.” Normal tRNAs were shown to promote ribosomal frameshifting. [Link](https://doi.org/10.1016/0092-8674%2879%2990225-3)
13. Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Found conserved frameshifts in all *Perkinsus* mitochondrial protein genes, at otherwise unused codons, and no candidate tRNAs with extended anticodons. [Link](https://doi.org/10.1093/molbev/msac191)
14. Sengupta et al. 2007, Journal of Molecular Evolution. “The Mechanisms of Codon Reassignments in Mitochondrial Genetic Codes.” A survey of mitochondrial genomes classified codon reassignments by tRNA gains and losses, including a route in which the loss comes first and leaves the codon unassigned. [Link](https://doi.org/10.1007/s00239-006-0284-7)
15. Ferguson and Rabinowitz 1984, IEEE Transactions on Information Theory. “Self-synchronizing Huffman codes (Corresp.).” Some variable-length binary codes were shown to contain a codeword that resynchronized the decoder regardless of the slippage before that codeword. [Link](https://doi.org/10.1109/tit.1984.1056931)
16. Biba et al. 2022, Molecular Biology and Evolution. “Pairs of Mutually Compensatory Frameshifting Mutations Contribute to Protein Evolution.” A screen of vertebrate and insect genomes for pairs of mutually compensating frameshift mutations found six genes that passed stringent filtering, three of them human. [Link](https://doi.org/10.1093/molbev/msac031)

## Related conjectures

- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)
- [256. A family of nuclear-encoded repeat proteins may help mealybug mitochondrial ribosomes translate across frameshift mutations](../../01-genetic-codes/256-broken-reading-frames-in-mealybug-mitochondria/conjecture.md)
- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)
- [72. A natural tRNA encoded by soil viruses may decode five bases as one amino acid](../../01-genetic-codes/072-five-bases-for-one-amino-acid/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The mitochondria of some parasitoid wasps may read CU as a two-base codon for threonine (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/121

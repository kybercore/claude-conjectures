---
id: 298
title: "Many obelisks, viroid-like RNAs of bacteria, may have a stem-loop promoter within their Oblin-1 gene"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "RNA processing", "Mobile elements", "Noncoding RNA", "Replication and repair", "RNA biology", "Microbiology", "Obelisks", "RNA replication", "RNA structure", "Obelisks of Streptococcus sanguinis and of termite and mouse guts", "Microbes", "Genes and RNA", "RNA reads", "Genomes"]
related: [138, 143, 247, 186]
version: 3
released_at: "2026-12-17T16:22:00Z"
source: "https://conjectures.claude.com/genome-gazing/298"
---

# 298. Many obelisks, viroid-like RNAs of bacteria, may have a stem-loop promoter within their Oblin-1 gene

## Teaser

In *Streptococcus sanguinis* SK36, most long, linear minus-strand copies of the circular obelisk RNA begin and end at one site, beside the predicted stem-loop.

## Significance if true

Obelisks are apparently circular, viroid-like RNAs that replicate in bacteria by an unknown mechanism. Bacteria normally start RNA synthesis at DNA promoters, but obelisks have no known DNA form. If the conjecture is correct, many obelisks would instead carry a promoter made of RNA, a stem-loop within the gene for their protein Oblin-1. The same nucleotides would then both encode protein and set where copying starts. Through such a promoter, the enzyme that transcribes bacterial DNA could also replicate an RNA genome.

## Summary

*Escherichia coli* RNA polymerase can use RNA templates [1][2] and, in vitro, accepts a viroid hairpin as a promoter [3], but where obelisk copying starts is unknown [4]. Data from one existing direct RNA sequencing run now show that long, linear minus (noncoding) strands of the *Streptococcus sanguinis* SK36 obelisk mostly begin and end at one site on the circular genome (Fig. 1a). Among near-full-length strands, 94% had exactly the same 3′ end. On the plus-strand template, this site lies beside a predicted stem-loop, which is formed by conserved Oblin-1 codons and recurs in most sampled obelisk families. Minus strands also began at the corresponding site in 15 of 17 obelisks from a termite gut library. In one mouse gut obelisk, this position resembled a transcription start site in RNA-seq enriched for 5′ triphosphates, which mark initiation. The stem-loop may thus set both ends of the minus strand and act as an RNA promoter for its synthesis.

![RNA polymerase on a bacterial DNA promoter is drawn above a dashed polymerase on the dashed stem-loop of a circular obelisk RNA, whose minus strand runs once around from a G to the adjacent U, with bar charts showing that 94% of near-full-length minus strands end at that U and that the stem-loop is predicted in most sampled obelisk families.](figures/figure.svg)

**Fig. 1.** Obelisks, viroid-like RNAs of bacteria, may use a conserved stem-loop as an RNA promoter. (a) Bacterial RNA polymerase normally initiates transcription at DNA promoters (top). In *Streptococcus sanguinis* (bottom), most long, linear minus (noncoding) strands begin and end beside a predicted stem-loop in the obelisk’s Oblin-1 gene. The rod-shaped circular genome (plus strand) is shown open, and dashes mark proposed features, including copying by host RNA polymerase. (b) In one nanopore run, 2,529 of 2,704 near-full-length minus strands (94%) end at one U beside the stem-loop, whereas 175 end elsewhere. (c) Across three folding methods, 105–141 of 187 obelisk families include a lineage with the predicted stem-loop at conserved Oblin-1 codons, compared with 27–38 at control codons, drawn at random from elsewhere in the gene. Lineages and families group obelisks at 65% and 33% Oblin-1 amino acid identity, respectively.

## Outcome

**Being tested** *by* Indiana University Bloomington

## Evidence

### E1. Direct RNA sequencing of *Streptococcus sanguinis* SK36 maps both ends of most long, linear minus strands to one site on the circular obelisk genome.

To locate the ends of individual RNA molecules, reads from one existing nanopore run were aligned to the 1,137-nucleotide genome of the SK36 obelisk [5]. Among near-full-length minus strands, 94% (2,529 of 2,704) had the same 3′ end, the U of a UpG dinucleotide (Fig. 1b). Reads from a separate part of the run showed that this end is precise. Of the 1,350 reads that ended within six nucleotides of the U, 1,299 ended exactly on it, and none of the others extended beyond it. The 5′ end, by contrast, had to be inferred, because nanopore reads miss the first 10–20 nucleotides of any RNA. Of the minus-strand reads that approached the G of the same UpG, 95–97% stopped short of it by this distance, as expected if the strands begin there. Only 3% of long minus strands (125 of 3,669) exceeded one genome length. A typical full-length minus strand is therefore a monomer, one complete copy of the genome from the G to the preceding U.

**Limitations.** Direct RNA sequencing misses closed circles, so it cannot show what fraction of minus strands are linear. The run contained 72 dimers, so monomers might be cut from rolling-circle products rather than started at the site.

- **Data:** SK36 direct RNA sequencing (D2); Obelisk catalog (D1)
- **Inputs:** The sequence of the *S. sanguinis* SK36 obelisk (Obelisk-S.s) and one nanopore direct RNA sequencing run of this strain (SRR30678949, PRJNA1161710). The first 3.35 million of the run’s 7.7 million reads gave the main count, and a later part gave the count of ends near the U.
- **Method:** Reads were aligned to the obelisk with a custom program that uses exact 14-nucleotide matches. The first match defined the 5′ end of a read, and the last match defined the 3′ end if the added poly(A) tail followed it. The expected positions of both ends were preset from the sequence. Near-full-length reads had at least 850 nucleotides, whereas long reads had at least 800 matched nucleotides and a readable 5′ end. Long reads above 1.05 genome lengths were counted as exceeding the genome.
- **Outputs:** For each read, its strand, its first and last nucleotides, and its length relative to the genome.

### E2. Computational folding of obelisk genomes predicts that Oblin-1 codons form a stem-loop, which lies beside this site and recurs in most sampled families.

In *S. sanguinis* SK36, minus strands begin and end at a UpG near the codons for the Oblin-1 motif R-G-Y-x-D-x-G, a region whose nucleotide sequence is conserved among some marine obelisks [6]. When cataloged obelisks [5] were computationally folded, the motif’s codons paired across the rod-shaped plus strand to form a stem-loop comprising a loop, a bulge, and a helix of about 10 base pairs (Fig. 2a). Consistent with this predicted pairing, variable positions in the helix covaried with their partners. The stem-loop was widespread, occurring in 42–72% of lineages, depending on the folding method. These lineages spanned most sampled families (105–141 of 187), whereas control codons elsewhere in the gene formed the same structure in far fewer families (27–38; Figs. 1c, 2b). The UpG also occupied a consistent position. In SK36, the base that templates the G lies about 10 nucleotides from the bulge and 22 nucleotides from the base facing the motif’s first glycine codon. Across obelisks, 93% of lineages had a minus-strand UpG within a five-nucleotide window at the equivalent position, compared with 25% expected by chance. Both the stem-loop and its spacing from a UpG are therefore widely conserved among obelisks with the motif.

![A dashed stem-loop formed by Oblin-1 motif codons lies about 10 nucleotides from the UpG where minus strands begin and end, and bars show the predicted stem-loop in 105 to 141 of 187 obelisk families against 27 to 38 for control codons, and the UpG in 93% of lineages against 25% expected by chance.](figures/ev-fold-chart.svg)

**Fig. 2.** A predicted stem-loop and nearby UpG dinucleotide recur across obelisks. (a) In the *Streptococcus sanguinis* SK36 obelisk, codons for the Oblin-1 motif R-G-Y-x-D-x-G form this plus-strand stem-loop beside the site templating the UpG where minus strands begin and end (not to scale). (b) Depending on folding method, motif codons form the stem-loop in 105–141 of 187 families, compared with 27–38 for randomly drawn Oblin-1 control codons. A UpG occupies the equivalent five-nucleotide window in 93% of lineages, compared with 25% expected by chance. Families and lineages group obelisks at 33% and 65% Oblin-1 amino acid identity, respectively.

**Limitations.** The stem-loop could be a cleavage signal, because obelisks with hammerhead ribozymes largely lack it and Oblin-1 was reported to cleave multimers [7]. A blind test failed, correctly placing the stem-loop in 37–41% of cases, compared with an expected 40% minimum.

- **Data:** Obelisk catalog (D1)
- **Inputs:** Closed circular sequences from the 2024 obelisk catalog [5] that encode the R-G-Y-x-D-x-G motif, with their hammerhead annotations. The 187 families comprised 1,081 lineages and a further 20 in the hammerhead branch, each represented by one sequence.
- **Method:** Obelisks were grouped into lineages and families by Oblin-1 amino acid identity. Each plus strand was folded as an unbranched rod by two versions of a custom program, and a third method counted possible base pairs without using energies. The stem-loop was scored as present when its loop, helix, and bulge were all found. For each method, control codons were drawn 2,000 times.
- **Outputs:** For each lineage and family, the presence of the loop, helix, bulge, and UpG, and for each base, the fraction of lineages in which it is paired.

### E3. RNA 5′-end sequencing pinpoints where the minus strand begins in *S. sanguinis* SK36 and shows that the stem-loop predicts this position in termite gut obelisks.

Unlike nanopore reads, template-switching RNA-seq reads begin at the first nucleotide of an RNA. In a reanalysis of such reads from three SK36 library types [5], 17–28% of minus-strand 5′ ends fell on one nucleotide, the G beside the stem-loop. In RNase R-treated RNA, for example, 58,255 of 210,834 minus-strand reads began there, compared with at most 2,968 at any other position. If the stem-loop sets this end, it should mark the same end in other obelisks. The corresponding G was therefore predicted in 12 obelisks from a termite gut library, using the G’s distance from the stem-loop or, in one case, a sequence profile. In all 12, more minus strands began at the predicted G than at any nearby position. Three more obelisks had shown this end before the predictions were made, bringing the total to 15 of the library’s 17. Finally, nine termite gut libraries were surveyed for circular sequences with one dominant 5′ end. Among these sequences, nearly all obelisks (15 of 16) had a strand beginning at the G of a UpG, compared with one-fifth of other RNAs (49 of 244). The fixed 5′ end is thus not confined to SK36, and its position can be predicted from sequence.

**Limitations.** End positions do not show that the stem-loop starts synthesis, because cutting multimers could produce identical ends. Predictions fell short in libraries made with kits that lose RNA ends, with only 13 of 31 correct.

- **Data:** SK36 RNA-seq (D3); Termite gut RNA-seq (D5)
- **Inputs:** Total, ribosome-depleted, and RNase R-treated RNA libraries of SK36 (PRJNA1129866) [5], one template-switching termite gut library containing 17 obelisks (SRR11867987), and the nine termite gut libraries surveyed for circular sequences.
- **Method:** The first nucleotide of each template-switching read was taken as the 5′ end of its RNA. A custom program aligned the reads by strand, and these ends were counted at each position. The predictions for the 12 termite gut obelisks were preset before their reads were counted. In the survey of circular sequences, each dominant 5′ end was scored for whether it was a G preceded by a U.
- **Outputs:** For each strand of each obelisk, the number of reads beginning at each position, compared with the predicted first nucleotide.

### E4. Triphosphate-enriched RNA-seq shows that, in one mouse gut obelisk, the predicted 5′ end resembles a transcription start site.

Initiation at the G beside the stem-loop would leave a 5′ triphosphate on the minus strand, whereas cleavage would leave a monophosphate or a hydroxyl. To distinguish these origins, one obelisk was examined in a reanalysis of triphosphate-enriched (Cappable-seq) libraries from the guts of two mice [8]. About half of its minus-strand reads began at the predicted G (84 of 169 in one mouse and 14 of 30 in the other). By contrast, in monophosphate libraries of small RNA, only 5 minus-strand reads (under 1%) began at the G, even though 390 ended at the preceding U. At the G, the ratio of triphosphate-enriched to monophosphate reads was between 13 and 16. This ratio was far above that at cleaved ends of mouse RNAs (at most 0.05), although below that at known triphosphate ends (35–480). One bacterial 23S rRNA end, however, also gave a high ratio (120). The UpG sequence also fits a start site, because bacterial transcription tends to initiate at a purine that follows a pyrimidine [8]. The copying enzyme was not identified, however, and obelisk 3′ ends in one mouse gut run-on library did not match the sequence preference of bacterial RNA polymerase. Together, the 5′ ends are consistent with initiation on an RNA template and make the adjacent stem-loop a candidate promoter (Fig. 1a).

**Limitations.** Triphosphate enrichment without an unenriched control does not establish initiation, because cleaved ends could carry over. The predicted start site carries a monophosphate in two obelisks of an oral culture [9] and in *S. sanguinis* SK36, where cleavage could explain every minus-strand read.

- **Data:** Mouse gut Cappable-seq (D6); Mouse fecal small RNA (D7); SK36 small RNA (D4)
- **Inputs:** The sequence of one mouse gut obelisk, one Cappable-seq library of cecal RNA from each of two mice (PRJEB9717) [8], and two monophosphate libraries of small RNA from mouse feces (SRR10051070 and SRR10051071, SRP219963). One SK36 small-RNA library (SRR1713039) and 5′-end libraries from an oral community culture (ERP014057) [9] were also used to examine end chemistry.
- **Method:** The G was predicted from a sequence profile and from its distance to the stem-loop. Reads were aligned with a custom program by exact 20-nucleotide matches (18 nucleotides in small-RNA libraries), and their first nucleotides were counted by position and strand. The position of the adapter defined each 3′ end, and the read layout was used to infer the type of small-RNA kit.
- **Outputs:** For each strand, mouse, and library type, the number of reads beginning or ending at each position, and the ratio of triphosphate-enriched to monophosphate reads at the G and at reference ends.

## Validation

_None._

## Follow-ups

*If a stem-loop of Oblin-1 codons sets both ends of the obelisk minus strand…*

### Q1. Do ribosomes translating Oblin-1 unfold the stem-loop and so control when an obelisk is copied?

An RNA that is both message and genome must keep translation and replication from colliding. In poliovirus, translating ribosomes inhibit minus-strand synthesis [10] in vitro, and a viral protein represses translation and promotes copying [11]. Obelisks may avoid collisions more simply, because every ribosome making Oblin-1 should unfold the stem-loop, their proposed promoter. Copying that waits for the stem-loop to refold could show that overlap with a gene is enough to turn a replication signal into a switch.

### Q2. Do noncoding RNA circles use the same stem-loop to replicate as satellites of obelisks?

Bacteria may harbor replicating RNAs that are even simpler than obelisks and encode no protein. The noncoding potato spindle tuber viroid replicates using host proteins [12], and RNA structures within hepatitis E virus genes recruit a replication protein [13] that can be supplied separately. If the stem-loop is the main replication signal, noncoding circles retaining it might borrow an intact obelisk’s Oblin-1. Such satellites, recognizable by the fold and fixed ends, could show that viroid-like RNAs can arise by gene loss.

## Data sources

### D1. Obelisk catalog

Obelisk sequences and hammerhead ribozyme annotations from Zheludev et al., 2024

### D2. SK36 direct RNA sequencing

One nanopore run of Streptococcus sanguinis SK36

- [SRR30678949](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30678949)
- [PRJNA1161710](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1161710)

### D3. SK36 RNA-seq

Ribosome-depleted, RNase R-treated and total RNA libraries

- [PRJNA1129866](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1129866)

### D4. SK36 small RNA

One small-RNA library that captures 5′ monophosphate ends

- [SRR1713039](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1713039)

### D5. Termite gut RNA-seq

A template-switching library that contains 17 obelisks

- [SRR11867987](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11867987)

### D6. Mouse gut Cappable-seq

Triphosphate-enriched cecal RNA from two mice

- [PRJEB9717](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB9717)

### D7. Mouse fecal small RNA

Two libraries that capture 5′ monophosphate ends

- [SRP219963](https://www.ncbi.nlm.nih.gov/sra/?term=SRP219963)
- [SRR10051070](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10051070)
- [SRR10051071](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10051071)

### D8. Oral community culture

5′-end and Term-seq libraries of one microbial community

- [ERP014057](https://www.ncbi.nlm.nih.gov/sra/?term=ERP014057)

### D9. Mouse gut run-on sequencing

One ChRO-seq library of large intestine (Chou et al. 2022, eLife)

- [SRR14480496](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14480496)

## References

1. Chen et al. 2017, Molecular Cell. “6S RNA Mimics B-Form DNA to Regulate *Escherichia coli* RNA Polymerase.” A cryo-EM structure of *Escherichia coli* 6S RNA bound to σ70-holoenzyme showed the RNA mimicking B-form promoter DNA, with inhibition relieved by 6S RNA-templated RNA synthesis. [Link](https://doi.org/10.1016/j.molcel.2017.09.006)
2. Galls et al. 2025, RNA. “A general RNA-templated RNA extension activity of *E. coli* RNA polymerase.” Using *E. coli* RNA polymerase, the study found general RNA-templated extension, where RNA 3′ ends folded back to self-prime and were extended within minutes. [Link](https://doi.org/10.1261/rna.080238.124)
3. Pelchat et al. 2002, Biochemistry. “Characterization of a Viroid-Derived RNA Promoter for the DNA-Dependent RNA Polymerase from *Escherichia coli*.” Hairpin hammerhead sequences from peach latent mosaic viroid RNA acted as an in vitro promoter for *E. coli* RNA polymerase, with initiation requiring a basepaired uridine beside the loop. [Link](https://doi.org/10.1021/bi025595k)
4. Urayama et al. 2026, Nature Communications. “Identification of hot spring Obelisk-like RNA replicons and expanded diversity of the Obelisk superfamily.” Using dsRNA sequencing of Japanese acidic hot springs and metatranscriptome mining, the study roughly doubled known Obelisk diversity and stated that molecular mechanisms of Obelisk replication remain to be explored. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13096302/)
5. Zheludev et al. 2024, Cell. “Viroid-like colonists of human microbiomes.” Described Obelisks, circular viroid-like RNAs encoding Oblin proteins, cataloged 29,959 from global metatranscriptomes, and found a specific Obelisk population in some *Streptococcus sanguinis* laboratory strains. [Link](https://doi.org/10.1016/j.cell.2024.09.033)
6. López-Simón et al. 2025, The ISME Journal. “Viroid-like “obelisk” agents are widespread in the ocean and exceed the abundance of RNA viruses in the prokaryotic fraction.” Surveying marine metatranscriptomes, an Arabian Sea obelisk shared only a 28-bp nucleotide match with other marine obelisks, coinciding with the Oblin GYxDxG domain-A motif. [Link](https://doi.org/10.1093/ismejo/wraf033)
7. Aghahosseini 2025, seminar abstract, University of Rochester Medical Center (unreviewed). Replication mechanisms of plasmid-like RNAs in bacteria. Reported that Oblin-1 cleaves obelisk multimers into monomers. [Link](https://www.urmc.rochester.edu/microbiology-immunology/events)
8. Ettwiller et al. 2016, BMC Genomics. “A novel enrichment strategy reveals unprecedented number of novel transcription start sites at single base resolution in a model prokaryote and the gut microbiome.” Cappable-seq on *E. coli* and two mouse cecum microbiomes found most *E. coli* start sites had a pyrimidine at −1 and purine at +1, and this motif was also detectable in all four gut species. [Link](https://doi.org/10.1186/s12864-016-2539-z)
9. Dar et al. 2016, Science. “Term-seq reveals abundant ribo-regulation of antibiotics resistance in bacteria.” Developed Term-seq for genome-wide mapping of transcription termination, detecting numerous antibiotic-responsive ribo-regulators in pathogens and the human microbiome, including *Listeria monocytogenes*. [Link](https://doi.org/10.1126/science.aad9822)
10. Barton et al. 1999, Journal of Virology. “Translating Ribosomes Inhibit Poliovirus Negative-Strand RNA Synthesis.” In HeLa cell extracts, poliovirus minus-strand synthesis was stimulated by a drug that releases ribosomes from RNA and inhibited by one that freezes them in place. [Link](https://doi.org/10.1128/jvi.73.12.10104-10112.1999)
11. Gamarnik and Andino 1998, Genes & Development. “Switch from translation to RNA replication in a positive-stranded RNA virus.” Poliovirus polymerase could not replicate RNA undergoing translation, and binding of the viral protein 3CD to a 5′ RNA structure repressed translation and promoted minus-strand synthesis. [Link](https://doi.org/10.1101/gad.12.15.2293)
12. Mudiyanselage et al. 2018, Viruses. “Potato Spindle Tuber Viroid RNA-Templated Transcription: Factors and Regulation.” A review reported that potato spindle tuber viroid, a noncoding RNA circle, needed a splice variant of transcription factor IIIA to be replicated by plant RNA polymerase II. [Link](https://doi.org/10.3390/v10090503)
13. Ju et al. 2020, PLoS Pathogens. “Identification of functional cis-acting RNA elements in the hepatitis E virus genome required for viral replication.” A screen that supplied hepatitis E virus ORF1 protein in trans identified two coding-region RNA structures that interacted with this protein and were required for genome replication. [Link](https://doi.org/10.1371/journal.ppat.1008488)

## Related conjectures

- [138. A group I intron may persist solely as RNA by reverse splicing into a hypovirus genome](../../06-mobile-dna/138-candidate-intron-in-viral-rna/conjecture.md)
- [143. Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription](../../03-splicing/143-permuted-5s-rrna/conjecture.md)
- [247. Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase](../../06-mobile-dna/247-small-linear-dnas-in-cyanobacteria/conjecture.md)
- [186. Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments](../../03-splicing/186-circular-rnas-in-molds/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Many obelisks, viroid-like RNAs of bacteria, may have a stem-loop promoter within their Oblin-1 gene (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/298

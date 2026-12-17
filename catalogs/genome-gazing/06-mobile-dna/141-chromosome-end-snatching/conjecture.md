---
id: 141
title: "Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Protists and algae", "Genome rearrangement", "Chromosome biology", "Mobile elements", "Freshwater", "Mobile genetic elements", "Retroelements", "Chromosomes", "Plasmids", "Ciliates", "Ciliate genome biology", "LINE retrotransposons", "telomeres", "cap snatching", "Halteria grandinella and two unidentified ciliates", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads"]
related: [192, 257, 321, 18]
version: 1
released_at: "2026-12-17T16:20:23Z"
source: "https://conjectures.claude.com/genome-gazing/141"
---

# 141. Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription

## Teaser

In one *Halteria* clone, the element’s copies appear to be free, telomere-capped DNA molecules rather than insertions, and some carry sequences matching host chromosome ends.

## Significance if true

LINE retrotransposons are thought to reverse-transcribe their RNA using a host chromosome as the primer, so each new copy normally joins that chromosome. If the conjecture is correct, some ciliate LINEs would instead clip off a chromosome’s telomere-capped end to use as the primer, much as certain RNA viruses snatch caps from host mRNAs. The new copy would keep the telomere and remain a free molecule. A mobile element could thus become a chromosome rather than join one.

## Summary

Several mobile elements act at chromosome ends. Mammalian LINE-1, which also rearranges chromosomes [1][2][3], can retrotranspose at dysfunctional telomeres [4], and certain bacterial DNA transposons can replace host telomeres [5]. Penelope-like retroelements that lack an endonuclease lie at telomeres in diverse eukaryotes and may prime reverse transcription on chromosome ends [6]. Ciliates create new chromosome ends as their somatic nucleus develops, by cutting germline chromosomes and adding telomeres [7][8]. Genomic reads from one clone of the ciliate *Halteria grandinella* now indicate that a LINE-associated element exists as free DNA segments with telomeres at both ends. A short sequence, termed the tip, usually lies between segment and telomere, and 152 of 515 distinct 3′ tips match host chromosome ends. Long reads also reveal free molecules with host-matching tips in two other ciliate LINE families. A few *Halteria* segments are truncated, all at the 5′ end, as expected from incomplete reverse transcription. The *Halteria* element may thus snatch its tips from newly cut, telomere-capped host ends and use them to prime reverse transcription (Fig. 1a).

![A typical LINE copy joins the host chromosome that primes it, whereas the Halteria LINE may snatch a telomere-capped chromosome end as its primer and stay a free molecule, above bar charts showing that many tips match host chromosome ends and that both ends of the Halteria copies nearly always reach a telomere.](figures/figure.svg)

**Fig. 1.** A LINE retrotransposon of the ciliate *Halteria* may snatch host chromosome ends to prime reverse transcription. (a) Typical LINE copies insert into chromosomes, whereas *Halteria* copies would gain a second end and remain free. Tips (orange) are short sequences between LINE and telomere that often match host ends (18–20 nucleotides). Dashes mark proposed steps. (b) Host chromosome ends match 152 of 515 *Halteria* 3′ tips, 54 of 98 tips from a second LINE family, and tips in 14 of 18 free molecules from a third family. The same tips read backward (reversed controls) give 0, 0, and 1 matches, respectively. (c) In one *Halteria* clone, the element comprises 30 DNA segments, and 94% of reads at 5′ ends (14 segments) and 97% at 3′ ends reach a telomere. Including two fixed loci (excluded here), which may not be copies, lowers the 3′ value to 87%. Insertion beside a telomere would give about 75%, rather than half, because telomere-capped ends yield more reads.

## Outcome

_None._

## Evidence

### E1. Genomic reads from one *Halteria* clone indicate that LINE-associated segments exist as free molecules with telomere-capped tips, some of which match host chromosome ends.

Reads were examined at both ends of the 30 DNA segments that make up the *Halteria* element. Two segments encode halves of the LINE enzyme, and the rest are grouped with them only by shared terminal motifs. Free segments would have a telomere at both ends, whereas segments inserted beside a telomere would be capped at only one. In the latter case, about 75% of the reads, rather than half, would reach a telomere, because capped ends yield more reads. Instead, 94% of reads at 5′ ends and 97% at 3′ ends (excluding two fixed loci) reached a telomere, which fits free segments (Figs. 1c, 2a). Between the segments and their telomeres lay over 900 different short sequences, termed tips. Of 515 distinct 3′ tips, 152 matched the sequence just inside the telomere of a host chromosome (the donor), whereas none did when read backward (reversed controls; Figs. 1b, 2b). Matches usually stopped after 18–20 nucleotides, marking where the donor would have been cut. Some donors also gain a telomere at an alternative site beyond the usual one, and a cut at a constant chromosomal position would then give longer tips (22–30 nucleotides). However, all 17 tips from such sites matched their donors for 18–22 nucleotides (tip lengths 15–21), which favors a cut at a set distance from the telomere.

![Columns under drawings of free and inserted Halteria segments show that 94% of reads at 5′ ends and 97% at 3′ ends reach a telomere, against about 75% expected if inserted, and that 152 of 515 distinct 3′ tips match a host chromosome end, against none when reversed.](figures/ev-halteria-chart.svg)

**Fig. 2.** LINE-associated DNA segments in one *Halteria* clone appear to be free molecules. (a) A telomere is reached by 1,093 of 1,157 reads (94%) at 5′ ends and 4,503 of 4,623 (97%) at 3′ ends (87% including two fixed loci that may not be segment copies). Insertion beside one telomere predicts about 75% because telomere-capped ends yield more reads. (b) Of 515 distinct 3′ tips, the sequences between segment and telomere, 152 (30%) match host chromosome ends, usually over 18–20 nucleotides (nt), whereas none match when read backward (reversed tips).

**Limitations.** The host’s chromosome fragmentation machinery, rather than the LINE, could make the tips. Many tips mapped away from observed telomeres: only 128 of 708 lay at mature chromosome ends, whereas 71 matched chromosome interiors.

- **Data:** Halteria genomic reads (D1); Halteria somatic assembly (D2); Halteria germline data (D3); Halteria RNA-seq (D4)
- **Inputs:** The *H. grandinella* data were paired 150-nucleotide genomic reads (SRR8270648, 22.46 Gb, PRJNA448784), a somatic genome assembly (GCA_006369765.1), and poly(A)+ RNA-seq (SRR8282610–13), all from a clone grown from a single cell [9]. A germline assembly (JBGTZI01) and single-cell genomic reads (SRR26688617–19, PRJNA1035826) came from a second isolate (filed, like the clone, as strain QDHG01), in which 3.5–3.7% of aligned nucleotides differ from those of the clone.
- **Method:** Reads containing a terminal motif (at 5′ ends, a form of the motif found in 14 of the 30 segments) were scored for telomeric repeats. In a separate count across all 30 segments, 96% of reads at 5′ ends (3,121 of 3,239) reached a telomere. The expectation for insertion allows for capped ends yielding about three times as many reads as interior junctions. The preset cutoffs, chosen without this allowance, were at least 90% of reads for free copies and at most 60% for insertion. Custom programs found tips by k-mer search (31-nucleotide context), clustered them at a Hamming distance of up to 2, and mapped them by exact matching to both assemblies, excluding element contigs. In the read-based count of 515 tips, a match had to start at the same telomere junction, lie in the same orientation, and span at least 16 nucleotides, with reversed sequences as controls. Match lengths were measured separately, including at junctions with one to three extra nucleotides. Length and donor counts omitted tips of 9–12 nucleotides (9% of 3′ reads). To test for excision, tips were scored for their orientation in the host and, on the germline assembly, for an adjacent tip from the element’s other end.
- **Outputs:** The fraction of reads reaching a telomere was obtained for each end, as were the length, mapping location, and extent of donor identity of each distinct tip.

### E2. Long reads show that a second LINE family also forms free molecules with host-derived tips, as does a third family that mostly inserts into chromosomes.

Long reads spanned 30 whole free molecules of a second LINE family, whose ciliate host is unidentified. The 5′ tip was traced to a host chromosome in 23 of these molecules, and the 3′ tip in 18. The two tips came from different chromosomes in all 12 molecules assessed. Short reads showed that nearly all of this family’s 3′ ends had a telomere (328 reads from 219 distinct ends, compared with 2 without one). As in *Halteria*, many tips matched telomere-capped host ends (54 of 98 in one sequencing run), whereas none of the reversed controls did (Figs. 1b, 3a). The family’s RNA was exclusively sense-strand and, unlike its DNA, did not include the 5′ tip (0 of about 25 reads at that end). Long reads were also used to compare free and inserted copies in a third family, which came from activated sludge and probably occurs in another class of ciliates (Fig. 3b). Of this family’s 18 free molecules, 14 likewise had tips that matched host ends, whereas only one reversed control did (Figs. 1b, 3a). At both tips of free copies, the match most often stopped 24–25 nucleotides inward from the host telomere. Inserted copies, by contrast, most often had their 3′ junction 14–15 nucleotides inward. The offset between these two positions fits a single staggered cut that can produce either kind of copy.

![Under a free LINE molecule with one tip aligned to a host chromosome end, bars show host-end matches for 54 of 98 second-family tips and 14 of 18 free third-family molecules, against none and one of the reversed controls, and bars beside molecule maps, each with a 5′ tip and telomere, show that 105 of 146 third-family molecules are inserted, 23 mixed and 18 free.](figures/ev-molecules-chart.svg)

**Fig. 3.** Two ciliate LINE retrotransposon families form free, telomere-capped molecules whose tips, the sequences between LINE and telomere, often match host chromosome ends. (a) Matches occurred in 54 of 98 second-family tips from one sequencing run and in 14 of 18 free third-family molecules. Reversed tips, the same sequences read backward as controls, gave zero matches and one match, respectively. (b) Of 146 third-family molecules spanned by long reads, all with a 5′ tip and telomere, 105 were inserted (distinguished from mixed molecules by target doubling), 23 were mixed (usually with one tip and one chromosome junction), and 18 were free.

**Limitations.** The free molecules could instead arise by template switching or host end joining. Any tip snatching could be a by-product of retrotransposition, because telomere-capped LINE genes of eight other spirotrich ciliates lacked host tips.

- **Data:** Second family reads (D5); Activated sludge reads (D6)
- **Inputs:** Second-family data were nanopore reads (ERR15758252–54), short reads (ERR13340332, ERR4674147, SRR27335584, ERR3997373), RNA reads (SRR32366126, SRR32366127, ERR14949530), and six further DNA runs (including PRJNA1192411), one of which supplied the 98 tips. Third-family data were 11 HiFi runs from activated sludge (SRR26424591, SRR26424593, SRR26424594, SRR26424636, SRR26424682, SRR26424692, SRR26424712, SRR26424809, SRR26425187, SRR26425188, SRR26425196), a wider dataset of 22 sludge runs and short reads from a second laboratory (SRR33038229).
- **Method:** Custom programs identified element ends capped by telomeric repeats (C4A4 in the second family and C4A3 in the third). Each whole molecule was classified as free, inserted, or mixed, and tips were traced to host chromosomes, using reversed sequences as controls. RNA reads were scored for strand and for extension into tips. For the third family, recombination was assessed in the wider sludge dataset.
- **Outputs:** Counts of capped and uncapped ends were obtained for each family, as were the class and tip origins of each whole molecule and the strand of each RNA read.

### E3. DNA reads from *Halteria* and the second family reveal copies truncated only at the 5′ end, which suggests that the free molecules arise by reverse transcription.

The ends of the free molecules were examined for signs of reverse transcription. This process starts at the 3′ end of a LINE RNA, so unfinished copies lack the 5′ end. In *Halteria* and the second family, about 36 telomere-capped copies were 5′-truncated, and most still carried a tip of the usual length for their family (Fig. 4). By contrast, 3′ truncation was not found among 555 *Halteria* ends or 51 second-family ends. Similar 5′ truncation occurred in four related families whose copies are mostly inserted by target-primed reverse transcription (about 580 truncated copies next to a telomere). In *Halteria*, some 5′ junctions between tip and element also contained a single extra, untemplated G (17 of 168 junctions), which fits copying from an RNA with a 5′ guanosine cap, as reported for many 5′ junctions of full-length insertions (mostly of processed pseudogenes) made by human LINE-1 in cultured cells [10]. At 3′ junctions, an extra G was less common (7 of 160) and usually just continued the element’s terminal repeat. Together, these signs suggest that the free molecules derive from RNA, like the free circles made by a fungal LINE in yeast [11].

![Reverse transcription that starts at the 3′ end of a LINE RNA and stops early leaves a 5′-truncated copy, and a bar shows about 36 such copies in Halteria and the second family, against no 3′ truncation among 555 and 51 ends.](figures/ev-truncation-chart.svg)

**Fig. 4.** Copies of two ciliate LINE retrotransposon families were found truncated only at the 5′ end, suggesting that their free DNA molecules arise by reverse transcription. Left, reverse transcription starts at the RNA’s 3′ end, so unfinished copies lack the 5′ end. Right, about 36 telomere-capped copies were 5′-truncated, 9 from *Halteria* and the rest from a second family. Most retained a tip, the short sequence between LINE and telomere. No 3′ truncation was found among 555 *Halteria* ends or 51 second-family ends, although related families showed two such truncations.

**Limitations.** Truncation does not show that host chromosome ends are primers, because it fits any priming route. The extra G suggesting RNA copying was less common at 5′ junctions than an extra A in both families.

- **Data:** Halteria genomic reads (D1); Second family reads (D5); Activated sludge reads (D6)
- **Inputs:** DNA reads came from *Halteria* (SRR8270648), the second family (ERR15758252–54 and short reads including ERR13340332), and four related families. These were the third family (sludge runs including SRR26424636), a pond plankton family (eight runs from four projects, including one run labeled as amplified) and two others.
- **Method:** For each family, a custom program counted full-length copies and telomere-capped copies that were missing the 5′ or 3′ terminus, and the tips of truncated copies were compared with the family’s typical tip length. The 51 second-family ends scored for 3′ truncation came from nanopore reads. Junctions with traced tips were examined for overlap with the donor, and single extra nucleotides were counted on the element’s sense strand.
- **Outputs:** Counts of full-length, 5′-truncated, and 3′-truncated copies were obtained for each family, as were the tip length of each truncated copy and the presence of an untemplated G at each traced junction.

## Validation

_None._

## Follow-ups

*If a LINE retrotransposon in the ciliate Halteria snatches chromosome ends to prime reverse transcription…*

### Q1. Can the LINE pass to sexual offspring as RNA, bypassing the germline nucleus?

Retrotransposons normally need a germline insertion to be inherited, but one that forms its own chromosomes might not. Ciliates rebuild their somatic nucleus from the germline after mating, yet *Oxytricha* offspring appear to inherit RNA copies of whole somatic chromosomes [12]. The *Halteria* LINE could use snatched ends to turn inherited RNA back into DNA, much as parental LINE-1 RNA can apparently retrotranspose [13] in offspring of transgenic rodents. An answer might reveal chromosomes remade from their own RNA after each mating.

### Q2. Can end snatching turn host messenger RNAs into new single-gene chromosomes?

An enzyme that turns RNA into chromosomes could give its host a new way to duplicate genes. Human LINE-1 can copy cellular messenger RNAs [14] at low frequency, and a *Halteria* LINE doing so could yield spliced gene copies with snatched telomeres. These copies would resemble normal somatic chromosomes, which in *Halteria* are nearly all gene-sized, with extremely short nongenic regions [9]. The answer might reveal another way for RNA abundance to alter chromosome copy number [15], besides that seen in *Oxytricha* offspring.

## Data sources

### D1. Halteria genomic reads

Whole-genome reads of one *Halteria grandinella* clone

- [SRR8270648](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8270648)
- [PRJNA448784](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA448784)

### D2. Halteria somatic assembly

Macronuclear genome assembly of *Halteria grandinella*

- [GCA_006369765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_006369765.1/)

### D3. Halteria germline data

Germline assembly and single-cell reads of a second *Halteria grandinella* isolate

- [JBGTZI01](https://www.ncbi.nlm.nih.gov/Traces/wgs/JBGTZI01)
- [SRR26688617](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26688617)
- [SRR26688618](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26688618)
- [SRR26688619](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26688619)
- [PRJNA1035826](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1035826)

### D4. Halteria RNA-seq

Poly(A)+ RNA reads of *Halteria grandinella*

- [SRR8282610](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282610)
- [SRR8282611](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282611)
- [SRR8282612](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282612)
- [SRR8282613](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8282613)

### D5. Second family reads

Nanopore, short DNA and RNA reads carrying a second free element family

- [ERR15758252](https://www.ebi.ac.uk/ena/browser/view/ERR15758252)
- [ERR15758253](https://www.ebi.ac.uk/ena/browser/view/ERR15758253)
- [ERR15758254](https://www.ebi.ac.uk/ena/browser/view/ERR15758254)
- [ERR13340332](https://www.ebi.ac.uk/ena/browser/view/ERR13340332)
- [ERR4674147](https://www.ebi.ac.uk/ena/browser/view/ERR4674147)
- [SRR27335584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27335584)
- [ERR3997373](https://www.ebi.ac.uk/ena/browser/view/ERR3997373)
- [SRR32366126](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32366126)
- [SRR32366127](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32366127)
- [ERR14949530](https://www.ebi.ac.uk/ena/browser/view/ERR14949530)

### D6. Activated sludge reads

Long and short reads from activated sludge with an element of a probable phyllopharyngean ciliate

- [SRR26424591](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424591)
- [SRR26424593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424593)
- [SRR26424594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424594)
- [SRR26424636](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424636)
- [SRR26424682](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424682)
- [SRR26424692](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424692)
- [SRR26424712](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424712)
- [SRR26424809](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26424809)
- [SRR26425187](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425187)
- [SRR26425188](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425188)
- [SRR26425196](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26425196)
- [SRR33038229](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038229)

## References

1. Rodriguez-Martin et al. 2020, Nature Genetics. “Pan-cancer analysis of whole genomes identifies driver rearrangements promoted by LINE-1 retrotransposition.” This pan-cancer whole-genome analysis identified driver rearrangements promoted by LINE-1 retrotransposition in human tumors. [Link](https://doi.org/10.1038/s41588-019-0562-0)
2. Zumalave et al. 2024, bioRxiv. “Synchronous L1 retrotransposition events promote chromosomal crossover early in human tumorigenesis.” Long-read sequencing of 10 high-retrotransposition tumors showed that L1-mediated reciprocal translocations between non-homologous chromosomes typically arose from two synchronous somatic L1 insertions. [Link](https://doi.org/10.1101/2024.08.27.596794)
3. Mendez-Dorantes et al. 2024, bioRxiv. “Chromosomal rearrangements and instability caused by LINE-1 retrotransposition.” Whole-genome sequencing of LINE-1-expressing experimental models showed ORF2p-generated breaks whose distal end joining could produce acentric, dicentric or ring chromosomes undergoing further instability. [Link](https://doi.org/10.1101/2024.12.14.628481)
4. Morrish et al. 2007, Nature. “Endonuclease-independent LINE-1 retrotransposition at mammalian telomeres.” The study reported endonuclease-independent LINE-1 retrotransposition at dysfunctional telomeres in DNA repair-deficient hamster cells. [Link](https://doi.org/10.1038/nature05560)
5. Hsieh et al. 2025, Science. “Telomeric transposons are pervasive in linear bacterial genomes.” Identified telomeric transposon families in cyanobacteria and *Streptomyces* that mobilize with an associated telomere, which allows them to replace the host’s native telomeres. [Link](https://doi.org/10.1126/science.adp1973)
6. Gladyshev & Arkhipova 2007, Proceedings of the National Academy of Sciences. “Telomere-associated endonuclease-deficient Penelope-like retroelements in diverse eukaryotes.” Penelope-like retroelements lacking the endonuclease domain lie at telomeres in bdelloid rotifers, basidiomycete fungi, stramenopiles and plants, and carry telomeric repeats near their 3′ ends that could let them prime reverse transcription on chromosome ends. [Link](https://doi.org/10.1073/pnas.0702741104)
7. Möllenbeck & Klobutcher 2002, Nucleic Acids Research. “De novo telomere addition to spacer sequences prior to their developmental degradation in *Euplotes crassus*.” Using PCR in *Euplotes crassus*, at least some eliminated spacer DNAs received de novo telomeres before degradation, at heterogeneous positions unlike macronuclear-destined ends. [Link](https://doi.org/10.1093/nar/30.2.523)
8. Rzeszutek et al. 2020, Cellular and Molecular Life Sciences. “Programmed genome rearrangements in ciliates.” This review of programmed genome rearrangements in ciliates describes the *Euplotes crassus* chromosome breakage sequence, which directs a staggered break at a precise distance and orientation for telomere addition. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7599177/)
9. Zheng et al. 2021, mBio. “The Compact Macronuclear Genome of the Ciliate *Halteria grandinella*: A Transcriptome-Like Genome with 23,000 Nanochromosomes.” The study sequenced the macronuclear genome of a *Halteria grandinella* clone grown from a single pond cell and deposited its assembly, genomic reads and RNA-seq reads in GenBank. [Link](https://doi.org/10.1128/mBio.01964-20)
10. Mendez-Dorantes et al. 2026, bioRxiv. “Human LINE-1 reverse transcriptase performs microhomology-mediated end joining to integrate diverse insertions.” Full-length insertions made by human LINE-1, mostly processed pseudogenes, frequently carried a single extra G at their 5′ junctions, and the LINE-1 enzyme ORF2p copied the RNA’s guanosine cap in vitro. [Link](https://doi.org/10.64898/2026.12.02.770967)
11. Han & Shao 2012, Nucleic Acids Research. “Circular retrotransposition products generated by a LINE retrotransposon.” In budding yeast, the *Candida albicans* LINE Zorro3 generated chromosomal insertions and, more often, RNA-derived extrachromosomal DNA circles, apparently via a target-primed reverse transcription variant. [Link](https://doi.org/10.1093/nar/gks859)
12. Lindblad et al. 2017, RNA. “Thousands of RNA-cached copies of whole chromosomes are present in the ciliate Oxytricha during development.” During development, *Oxytricha trifallax* produced long noncoding RNA copies of over 10,000 of its 16,000 somatic chromosomes, consistent with a model in which these copies pass to sexual progeny. [Link](https://doi.org/10.1261/rna.058511.116)
13. Kano et al. 2009, Genes & Development. “L1 retrotransposition occurs mainly in embryogenesis and creates somatic mosaicism.” In transgenic rodent models, LINE-1 RNA and somatic retrotransposition events were found in offspring lacking the transgene, indicating that the RNA could be carried over through fertilization. [Link](https://doi.org/10.1101/gad.1803909)
14. Wei et al. 2001, Molecular and Cellular Biology. “Human L1 Retrotransposition: cis Preference versus trans Complementation.” In cultured human cells, LINE-1 proteins mainly mobilized their own RNA but, at much lower frequency, also mobilized cellular messenger RNAs, creating processed pseudogenes. [Link](https://doi.org/10.1128/mcb.21.4.1429-1439.2001)
15. Nowacki et al. 2010, Proceedings of the National Academy of Sciences. “RNA-mediated epigenetic regulation of DNA copy number.” In *Oxytricha*, experimentally induced changes in RNA abundance during sexual reproduction could raise or lower the levels of corresponding DNA molecules in progeny. [Link](https://doi.org/10.1073/pnas.1012236107)

## Related conjectures

- [192. A ciliate LINE reverse transcriptase may assemble from two protein halves encoded by separately inserting elements](../../06-mobile-dna/192-a-split-reverse-transcriptase-in-ciliates/conjecture.md)
- [257. Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers](../../06-mobile-dna/257-self-priming-bel-pao-retrotransposons/conjecture.md)
- [321. Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres](../../06-mobile-dna/321-telomerase-on-mobile-dna/conjecture.md)
- [18. A sesame L1 retrotransposon may copy many host mRNAs into ribosomal DNA](../../02-gene-editors/018-gene-copies-in-ribosomal-dna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/141

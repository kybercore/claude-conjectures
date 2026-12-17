---
id: 81
title: "A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Code and translation", "Marine", "Soil", "Genetic code and translation", "Stop codons", "tRNA", "Codon reassignment", "Rare amino acids", "Genetic code", "Molecular evolution", "stop codon recoding", "aminoacyl-tRNA synthetase paralog", "suppressor tRNA", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [193, 180, 4, 63]
version: 3
released_at: "2026-12-17T16:19:40Z"
source: "https://conjectures.claude.com/genome-gazing/81"
---

# 81. A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons

## Teaser

Genomes and metagenomes reveal a recurring cassette pairing an atypical synthetase with a UAG-matching tRNA, usually near a small gene with largely conserved in-frame UAGs.

## Significance if true

The codon UAG normally ends translation, but some microbes read it as the amino acid pyrrolysine, which a dedicated aminoacyl-tRNA synthetase attaches to a matching tRNA. If the conjecture is correct, *Breoghania* and other bacteria would use a different synthetase–tRNA pair to insert an amino acid at the many UAGs within one small gene. The synthetase’s altered substrate pocket suggests an amino acid other than aspartate. This could be a standard amino acid or one that no organism is yet known to encode. In the latter case, the genetic code would be larger than is currently recognized.

## Summary

Only 22 amino acids are known to be genetically encoded, even in bacteria [1][2] and phages [3] with repurposed codons, but genome screens could have missed a rare 23rd [4][5]. The 22nd, pyrrolysine, depends on a gene cassette that encodes its biosynthetic enzymes, synthetase, and tRNA [6]. Public genomes and metagenomes now reveal a similar cassette, whose synthetase resembles aspartyl-tRNA synthetase but has an altered substrate pocket. At 67 of 70 cassette loci, the cassette’s tRNA has an anticodon that matches UAG. Most loci also contain a possible target for the tRNA, a small gene with 11–20 in-frame UAGs. This gene is transcribed in some soil bacteria, its stop codons are largely conserved, and between these codons the gene evolves like a weakly constrained coding sequence. In *Breoghania corrubedonensis* and other bacteria, the synthetase and tRNA may thus decode the gene’s UAGs as either a standard amino acid or one beyond the known 22 (Fig. 1a).

![Three columns show UAG as a stop in a typical gene, as pyrrolysine with a known synthetase–tRNA pair, and possibly as a standard or 23rd amino acid in a small, UAG-rich gene of Breoghania and other bacteria, above bars showing that most of the gene’s UAGs are conserved and that its dN/dS lies between that of a coding control and the value for no selection.](figures/figure.svg)

**Fig. 1.** A synthetase–tRNA pair may decode a small gene’s UAG stop codons. (a) UAG typically ends translation (left), but the pyrrolysine (Pyl) cassette’s synthetase charges a tRNA that decodes UAG (middle). A similar cassette in *Breoghania* and other bacteria (right; UAG-matching tRNA at 67 of 70 loci), usually beside the small gene, may insert an unidentified standard or 23rd amino acid at UAG. Dashes mark proposed steps, stripes mark in-frame UAGs, and the tRNA's 210-nucleotide insert is omitted. (b) At 14 positions, UAG fills 642 of 644 codons in the 46 small-gene copies used to choose those positions. In a stricter test, UAG fills 40–52 of 56 codons (pale segment, range) in four copies found by searching soil reads only for the tRNA gene and aligned without favoring UAG. (c) Between its UAGs, the small gene (37 copies) has a ratio of nonsynonymous to synonymous substitution rates (dN/dS) of 0.39 (weak constraint), compared with 0.15 for the synthetase gene (coding control) and 1 expected without selection.

## Outcome

_None._

## Evidence

### E1. Genome and metagenome assemblies reveal a recurring cassette that encodes an altered aspartyl-tRNA synthetase and a UAG-matching tRNA, usually beside a small UAG-rich gene.

A search of public assemblies for extra synthetase genes beside tRNA genes identified the cassette in *Breoghania* and other bacteria. These include leaf symbionts, in which an earlier study recorded two of the cassette’s genes but did not discuss them [7]. The cassette’s synthetase is a homolog of aspartyl-tRNA synthetase (AspRS), and in *Breoghania* it coexists with an intact AspRS. All 19 full-length sequences of this homolog retain the ATP-binding residues but have five substitutions in the aspartate-binding pocket. Three of these substitutions alter the closest contacts with the aspartate side chain, suggesting a different substrate. The accompanying tRNA is also unusual, with a 210-nucleotide (nt) insert in its variable region, but otherwise most resembles tRNA-Leu. With the insert trimmed, the *Breoghania* copy of this tRNA scores 67 bits on the Rfam tRNA model, close to the median for endogenous tRNAs (66 bits) and far above decoy sequences trimmed in the same way (at most 7 bits). At 67 of the 70 cassette loci analyzed, which largely share one evolutionary origin, this tRNA has the UAG-matching anticodon CUA. Its possible target, a small gene with 11–20 in-frame UAGs, lies nearby at 54 of the 70 loci (Fig. 2). Where the flanking genes could be examined (about half the loci), the cassette nearly always encodes the same four enzymes as well. This combination of enzymes, synthetase, and tRNA resembles the one used to make pyrrolysine and insert it at UAG [6] (Fig. 1a).

![Three bars, each under its gene in a cassette map and a drawing of its feature, show an altered aspartate pocket in 19 of 19 synthetases, a UAG-matching tRNA at 67 of 70 loci and a small UAG-rich gene at 54 of 70 loci.](figures/ev-cassette-chart.svg)

**Fig. 2.** A recurring bacterial cassette encodes an altered aspartyl-tRNA synthetase (AspRS) and a UAG-matching tRNA, usually beside a small UAG-rich gene. The illustrative locus (top) includes four enzymes, nearly always encoded where flanking genes could be examined. Below the locus are the synthetase’s five aspartate (Asp) pocket substitutions (crosses) relative to the *Escherichia coli* AspRS control, the tRNA with its 210-nucleotide insert, and the small gene’s in-frame UAGs (stripes). Bars show that all 19 full-length synthetases (100%) carry these substitutions and that, of 70 largely related loci, 67 (96%) have the UAG-matching anticodon CUA and 54 (77%) contain the small gene.

**Limitations.** Sequence alone does not show that the tRNA decodes UAG rather than supplying a nonribosomal pathway [8]. Three leaf-symbiont cassettes retain only five codons of the proposed target gene, yet their other genes remain constrained.

- **Data:** NCBI/ENA/JGI genome assemblies; Breoghania reference genome (D1); Rfam tRNA model
- **Inputs:** Seventy cassette loci from public genome and metagenome assemblies (NCBI, ENA, JGI, and Logan), and 19 full-length synthetase sequences. The genome of *B. corrubedonensis* DSM 23382 (GCF_003053845.1), in which the small gene occupies positions 165,372–165,593 on the minus strand of NZ_QAYG01000004.1. The Rfam tRNA covariance model, endogenous *Breoghania* tRNAs and decoy sequences.
- **Method:** Loci were found with a custom program, and their flanking genes were annotated. Each synthetase was aligned with *Escherichia coli* AspRS and compared at three side-chain contacts (K198, H448, and R489), a second-shell residue (D233), and an amino-group contact (E171). The tRNA gene, taken as 279 nt, was scored on the Rfam model (filters off) with and without its insert. Decoys were trimmed in the same way, and the best score among 515 trimmed versions was taken. Stop codons were counted across annotated genes.
- **Outputs:** Anticodon, presence of the small gene, and number of in-frame UAGs at each locus. Pocket substitutions in each synthetase, and bit score of each tRNA or decoy. Number of *Breoghania* genes that end in UAG (974 of 4,632).

### E2. Genome comparisons show that the small gene retains UAG at 14 positions and otherwise evolves like a weakly constrained protein-coding gene.

In *Breoghania*, 16 of the small gene’s 73 codons are UAG, so the gene can be translated in full only if this stop codon is repeatedly decoded as an amino acid. Across 46 complete copies of the gene, UAG was almost perfectly conserved at 14 positions (642 of 644 codons; Figs. 1b, 3a). In a separately drawn set of 37 copies, a gene finder that ignores UAG always chose the reading frame containing these codons. Between the UAGs, this frame showed signs of selection against amino acid changes, as expected if it encodes a protein. Its ratio of nonsynonymous to synonymous substitution rates (dN/dS) was 0.39, lower than in the other five frames but higher than in the synthetase gene (0.15; Fig. 1c). A related ratio, pN/pS, was likewise lower in the small gene (0.43) than in untranslated DNA from the same loci (0.78–1.01), and it was 0.60 in five further pairs of small-gene copies (Fig. 3b). The changes that did occur also fit a coding sequence, as third codon positions evolved fastest and amino acid replacements were conservative. Upstream of the small gene, a ribosome-binding site (AGGAGG) follows 37 of 48 variants of the cassette tRNA gene, whereas it follows none of the 49 endogenous *Breoghania* tRNA genes. In data released after September 2025, 11 of 16 further loci had a small gene with 15–17 UAGs, and UAG filled 152 of 154 codons at the 14 positions (133 when aligned without favoring UAG; Fig. 3a). Together, these features suggest that the small gene is translated through its UAGs.

![Under aligned copies of the small gene, bars show UAG at 14 positions in 642 of 644 codons of 46 copies and 152 or 133 of 154 codons of newer copies, and a second set of bars places the small gene (dN/dS 0.39, pN/pS 0.43 and 0.60) between the synthetase gene (dN/dS 0.15) and untranslated DNA (pN/pS 0.78–1.01).](figures/ev-coding-chart.svg)

**Fig. 3.** The small gene retains UAG and otherwise evolves like a weakly constrained protein-coding gene. (a) At 14 positions (spacing illustrative) chosen from 46 copies, UAG fills 99.7% of codons in those copies and 98.7% in 11 newer copies (86.4% when aligned without favoring UAG). (b) Two ratios of nonsynonymous to synonymous change, dN/dS and pN/pS, measure constraint. The small gene’s dN/dS (0.39) exceeds that of the synthetase gene (coding control, 0.15). However, the small gene’s pN/pS (0.43, and 0.60 in five further pairs of copies) falls below that of untranslated DNA from the same loci (noncoding control, 0.78–1.01).

**Limitations.** Coding-like evolution does not establish translation, because an untranslated, structured RNA could evolve similarly. In newer data, UAG conservation falls just below the preset 90% threshold when two omitted small genes are included.

- **Data:** Small-gene copies from assemblies; Endogenous tRNA genes; Cassette locus DNA
- **Inputs:** Forty-six complete copies of the small gene for conservation counts, and a separately drawn set of 37 copies for gene finding and dN/dS. Untranslated DNA from cassette loci as a control for pN/pS. Forty-eight variants of the cassette tRNA gene and 49 endogenous *Breoghania* tRNA genes for counting ribosome-binding sites.
- **Method:** The 14 conserved UAG positions were chosen from the 46 copies. A gene finder that ignores UAG assigned the reading frame, and dN/dS was calculated in all six frames. The measured pN/pS was compared with that of untranslated flanking DNA and with the value expected solely from the number of changes at each codon position. In an exploratory analysis, the AGGAGG motif was sought downstream of tRNA genes. A prediction was counted as post hoc if it was made or changed after the data had been seen. Most of the predictions that were met were post hoc.
- **Outputs:** Number of UAGs at the 14 positions. Predicted frame for each copy, dN/dS for each frame, and pN/pS for the small gene and its controls. Presence of a ribosome-binding site after each tRNA gene.

### E3. Long reads from soil metagenomes show that the small gene also retains most of its UAGs at four loci found by searching only for the tRNA gene.

Raw long reads were searched with the tRNA gene as the only query, because loci found without reference to the small gene give a less circular test of UAG conservation. At four such loci, each with a UAG-matching tRNA, the small gene was examined at its 14 conserved positions, giving 56 codons in all. Of these, 55 were UAG when the positions were located from the spacing of the UAGs themselves. That method can inflate conservation, so the positions were also located by an alignment that did not favor UAG. Even by this fairer estimate, most of the UAGs were conserved (40–52 of 56 codons; Fig. 1b).

**Limitations.** The apparent conservation depends on how the sequences are aligned. The alignment specified in advance found it at only 9 of 20 codons, below the preset 80%, although a replacement alignment found most UAGs conserved.

- **Data:** Soil long-read runs (D4); SRA/ENA metagenome reads
- **Inputs:** Raw long reads from public soil metagenome projects, including runs SRR38223762, ERR15660930, and SRR36388760.
- **Method:** Reads were searched for the tRNA gene. In the neighboring small gene, the 14 conserved positions were located either by UAG spacing or by an alignment that did not favor UAG, and their UAGs were counted. In a separate count, positions were chosen afresh, first by an alignment specified in advance and then by a post hoc one.
- **Outputs:** Presence of a UAG-matching tRNA gene at each locus. Number of UAGs at the conserved positions under each counting method.

### E4. Soil RNA reads show that some bacteria with the cassette transcribe both the small gene and the tRNA, including its long insert.

Total-RNA reads from cropland soil were mapped to the cassette of one uncultured bacterium. Matching reads came from both the tRNA and its proposed target, the small gene, whose RNA retained all 16 UAGs (Fig. 4a). Transcripts of this gene also appeared in poly(A) RNA from one *Umbilicaria* lichen and in RNA from soybean roots, where they matched the cassette of *Bradyrhizobium* strain USDA 168. Transcripts of related tRNAs from other soils were checked for the long insert, because inserts in tRNA genes can be introns [9]. In one *Arabidopsis* rhizosphere study, the assembled tRNA transcripts were about 280 nt long, ended in CCA and still contained the insert (Fig. 4b). The underlying reads showed the insert in about 40 molecules, and floodplain soil yielded a transcript nearly identical to one of these tRNAs. In these soils, at least some of the tRNA molecules therefore retain their insert.

![Below a cassette map, bars show 102 cropland soil RNA reads for the tRNA and small-gene region, 17 of them from the small gene, against 6 for four enzymes and 5 for the synthetase, and arrows lead from a tRNA gene to a cloverleaf that retains the long insert, seen in about 40 molecules, and to the dashed form expected after splicing.](figures/ev-transcripts-chart.svg)

**Fig. 4.** Some soil bacteria transcribe a gene cassette’s tRNA and its proposed target, a small gene with in-frame UAG codons (stripes). (a) Cropland soil RNA yielded 102 reads from one bacterium’s tRNA and small-gene region, including 17 from the small gene, compared with 6 from four enzyme genes and 5 from the synthetase gene. (b) Related *Arabidopsis* rhizosphere tRNAs (about 280 nt, loci unknown) end in CCA and retain a long insert in about 40 molecules, unlike the form expected after splicing (dashed). Retention is only weakly supported, partly because one read pair lacked most of the insert.

**Limitations.** The full cassette may not be expressed, because synthetase and enzyme transcripts were barely detected in soil. Insert retention is only weakly supported, because in one study even a normally spliced tRNA appeared mostly unspliced.

- **Data:** Rhizosphere RNA study (D2); Floodplain soil metatranscriptome (D3); Umbilicaria poly(A) RNA; Soybean root RNA (D6)
- **Inputs:** Eighteen total-RNA libraries from cropland soil (SRP516289), mapped to a cassette-bearing contig from another study. Poly(A) RNA from one *Umbilicaria* thallus (SRR33313097). Soybean root RNA from 47 unstranded libraries (PRJNA514200), 22 of which had matching reads. Sixteen RNA libraries (11 rhizosphere, 5 bulk soil) from an *Arabidopsis* study (PRJNA1108915, including runs SRR28969992, SRR28969994, SRR28969995, SRR28969996, SRR28969998, and SRR28970005) and one floodplain soil metatranscriptome (SRR11563839, PRJNA622045).
- **Method:** A custom program mapped reads to the tRNA, small-gene, synthetase, and enzyme sequences and searched for these sequences in assembled contigs. Small-gene reads were checked at each UAG site, and assembled tRNA transcripts were checked for the insert and a terminal CCA. One soybean library, which supplied one-third of the matching reads, was examined before the expression criteria were set.
- **Outputs:** Number of reads for each cassette gene. Codon at each UAG site in small-gene reads. Length of each assembled tRNA transcript and presence of its insert.

## Validation

_None._

## Follow-ups

*If a synthetase–tRNA pair in Breoghania decodes the stop codons within a small gene…*

### Q1. Is the small gene an amino acid sensor that controls the cassette’s enzyme genes?

A genetic code might expand to measure a molecule rather than build proteins with it. Bacteria commonly switch on an amino acid’s synthesis when ribosomes slow at its codons [10] in an upstream reading frame, as in attenuation of the *Salmonella* leucine operon [11]. The small gene, UAG-rich but otherwise weakly constrained, could signal a shortage of charged tRNA by ending translation early, although it usually lies downstream of the synthetase, unlike these leaders. An answer might show whether it acts as a sensor or as a protein.

### Q2. Does the tRNA’s long insert guide it to the small gene’s mRNA, sparing normal stop codons?

Confining a codon’s new meaning to one gene could expand the code without disturbing other proteins. In *Escherichia coli*, an mRNA signal marks a stop codon for selenocysteine insertion [12], and engineered tRNAs can tolerate small protein-binding hairpins in their variable region [13]. Unless spliced out, the cassette tRNA’s 210-nucleotide insert in that region might pair with the small gene’s mRNA downstream of its coding sequence, favoring that mRNA’s 16 UAGs over the 974 that end *Breoghania* genes. The result could reveal a tRNA that selects both codon and mRNA.

## Data sources

### D1. Breoghania reference genome

*Breoghania corrubedonensis* DSM 23382 assembly carrying the cassette and the 73-codon small gene

- [GCF_003053845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003053845.1/)
- [GCA_003053845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003053845.1/)
- [NZ_QAYG01000004.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_QAYG01000004.1)

### D2. Rhizosphere RNA study

Rhizosphere and bulk-soil RNA reads from an *Arabidopsis* study with whole tRNA relatives, insert included

- [PRJNA1108915](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1108915)
- [SRR28969992](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969992)
- [SRR28969994](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969994)
- [SRR28969995](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969995)
- [SRR28969996](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969996)
- [SRR28969998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28969998)
- [SRR28970005](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28970005)

### D3. Floodplain soil metatranscriptome

Bulk floodplain soil RNA with one assembled tRNA relative

- [SRR11563839](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11563839)
- [PRJNA622045](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA622045)

### D4. Soil long-read runs

Raw metagenome long reads holding loci found by the tRNA gene alone

- [SRR38223762](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38223762)
- [ERR15660930](https://www.ebi.ac.uk/ena/browser/view/ERR15660930)
- [SRR36388760](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36388760)

### D5. Newly released copies of the small gene

One assembly or run for each of the 11 copies

- [GCA_989194465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_989194465.1/)
- [SRR38526210](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38526210)
- [SRR37452279](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37452279)
- [SRR39738338](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39738338)
- [DRR1076101](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1076101)
- [SRR41220268](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41220268)
- [SRR39925981](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39925981)
- [SRR37501532](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37501532)
- [SRR41131532](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41131532)
- [SRR38218751](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38218751)
- [SRR39230581](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39230581)

### D6. Soybean root RNA

Unstranded root RNA libraries and the genome whose cassette the reads match

- [PRJNA514200](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA514200)
- [GCA_041260405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041260405.1/)

### D7. Leaf-symbiont genomes

Genomes keeping the synthetase and tRNA(CUA) without the small gene

- [GCA_940590185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940590185.1/)
- [GCA_940739445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940739445.1/)
- [GCA_940746845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940746845.1/)
- [GCA_940746945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940746945.1/)
- [GCA_940746745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940746745.1/)
- [GCA_940747215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940747215.1/)
- [GCA_940740205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940740205.1/)

## References

1. Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” In *Acidimicrobiales* with ACA reassigned to aspartate, no dedicated duplicated AspRS was found; a non-discriminating AspRS with anticodon-binding substitutions was proposed to charge tRNA_UGU. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13819129/)
2. Mukai et al. 2016, Angewandte Chemie International Edition. “Facile Recoding of Selenocysteine in Nature.” A metagenomic and genomic survey found natural tRNA(Sec) species reading UAG, with UAG-directed selenoprotein synthesis confirmed in *Geodermatophilus* and *Blastococcus*. [Link](https://doi.org/10.1002/anie.201511657)
3. Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveying gut phages, the study found stop codon recoding evolved repeatedly, with suppressor tRNAs and recoded TAG/TGA enriched in lysis and structural genes. [Link](https://doi.org/10.1101/2021.08.26.457843)
4. Fujita et al. 2007, BMC Bioinformatics. “Mining prokaryotic genomes for unknown amino acids: a stop-codon-based approach.” Screening 191 prokaryotic genomes for conserved stop-codon readthrough proteins recovered known selenoproteins and pyrrolysine proteins but found no 23rd amino acid candidate, implying absence or limited distribution. [Link](https://doi.org/10.1186/1471-2105-8-225)
5. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” The Codetta screen of over 250,000 bacterial and archaeal genomes chose among only the 20 canonical amino acids, so it could not predict reassignment to a noncanonical amino acid. [Link](https://doi.org/10.7554/elife.71402)
6. Longstaff et al. 2007, Proceedings of the National Academy of Sciences. “A natural genetic code expansion cassette enables transmissible biosynthesis and genetic encoding of pyrrolysine.” Transferring *Methanosarcina acetivorans* *pylTSBCD* into *Escherichia coli* enabled pyrrolysine biosynthesis by *pylBCD* and UAG translation via its own tRNA and synthetase, forming a genetic code expansion cassette. [Link](https://doi.org/10.1073/pnas.0610294104)
7. Danneels et al. 2022, bioRxiv. “Cyclitol secondary metabolism is a central feature of *Burkholderia* leaf symbionts.” Seventeen leaf-endophyte genomes were assembled. [Link](https://doi.org/10.1101/2022.09.27.509721)
8. Aravind et al. 2010, Biology Direct. “Predicted class-I aminoacyl tRNA synthetase-like proteins in non-ribosomal peptide synthesis.” Sequence and genomic-context analyses predicted that cyclodipeptide synthases derive from class-I aminoacyl-tRNA synthetases and that a bacterial methionyl-tRNA synthetase paralog acts as a non-ribosomal peptide ligase. [Link](https://doi.org/10.1186/1745-6150-5-48)
9. Nakagawa et al. 2026, mSystems. “Group I introns in tRNA genes of Patescibacteria.” In Patescibacteria genomes, group I introns at anticodon-loop position 35/36 led ARAGORN and tFind to misannotate tRNA-Asn and tRNA-Asp as tRNA-Thr and tRNA-Ala through a two-nucleotide boundary shift. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13011429/)
10. Elf and Ehrenberg 2005, PLoS Computational Biology. “What Makes Ribosome-Mediated Transcriptional Attenuation Sensitive to Amino Acid Limitation?” A model of bacterial attenuation, in which slow translation of a leader permitted transcription of amino acid biosynthesis genes, showed the importance of a high fraction of regulatory codons. [Link](https://doi.org/10.1371/journal.pcbi.0010002)
11. Carter et al. 1986, Proceedings of the National Academy of Sciences. “Transcription attenuation in Salmonella typhimurium: the significance of rare leucine codons in the leu leader.” In *Salmonella typhimurium*, replacing three rare leucine codons in the leucine operon’s leader with common ones greatly weakened the operon’s response to leucine limitation. [Link](https://doi.org/10.1073/pnas.83.21.8127)
12. Zinoni et al. 1990, Proceedings of the National Academy of Sciences. “Features of the formate dehydrogenase mRNA necessary for decoding of the UGA codon as selenocysteine.” In *Escherichia coli*, efficient decoding of the *fdhF* UGA codon as selenocysteine required at least 40 downstream bases of mRNA, which included a putative stem-loop. [Link](https://doi.org/10.1073/pnas.87.12.4660)
13. Mukai 2020, International Journal of Molecular Sciences. “Rational Design of Aptamer-Tagged tRNAs.” In *Escherichia coli*, engineered UAG-reading tRNAs with small hairpin aptamers on the variable arm could function in translation, and the aptamers were recognized by their partner proteins. [Link](https://doi.org/10.3390/ijms21207793)

## Related conjectures

- [193. A few genes in some *Bacteroidota* may use the stop codon UGA to encode glycine](../../01-genetic-codes/193-possible-uga-recoding-in-bacteroidota/conjecture.md)
- [180. The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria](../../01-genetic-codes/180-cysteate-and-the-genetic-code/conjecture.md)
- [4. Some soil bacteria may read the glutamate codon GAA as a 23rd amino acid](../../01-genetic-codes/004-a-candidate-23rd-amino-acid/conjecture.md)
- [63. Bacterial tRNAs with D loops exceeding 100 nucleotides may form a family encoded near extra synthetases](../../01-genetic-codes/063-giant-bacterial-trnas/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A divergent aspartyl-tRNA synthetase may enable bacteria to translate a gene with 11–20 stop codons (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/81

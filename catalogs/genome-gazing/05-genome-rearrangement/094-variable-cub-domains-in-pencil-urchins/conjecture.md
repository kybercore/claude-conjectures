---
id: 94
title: "Incomplete genes in a pencil urchin may yield CUB domains with a variable, aromatic-rich face"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Protein structure", "Immunity and defense", "Marine", "Molecular evolution", "Comparative genomics", "CUB domain", "Transcript diversity", "Echinoderms", "Pencil urchins", "Animals", "Proteins", "Genes and RNA", "Evolution", "RNA reads", "Genomes", "DNA reads", "Protein databases", "Structures"]
related: [104, 50, 80, 226]
version: 4
released_at: "2026-12-17T16:19:49Z"
source: "https://conjectures.claude.com/genome-gazing/94"
---

# 94. Incomplete genes in a pencil urchin may yield CUB domains with a variable, aromatic-rich face

## Teaser

A CUB gene breaks off in mid-exon, yet its transcripts continue past the break in dozens of different forms, more than alleles can explain.

## Significance if true

The CUB domain, a small module of extracellular proteins, folds into a sandwich of two β-sheets and is usually conserved. In a pencil urchin, however, some genes break off partway through this domain, and their transcripts continue into variable segments. If the conjecture is correct, these segments would complete the domain in different ways, diversifying a face that is rich in aromatic amino acids. A seemingly broken gene could thus give one animal many different protein surfaces.

## Summary

Lampreys diversify their antigen receptors by filling incomplete genes with sequence from spare gene cassettes [1]. Sea urchins also diversify an immune gene family somatically [2], but its proteins lack distinct hypervariable regions [3][4]. Public spine RNA-seq of the pencil urchin *Eucidaris tribuloides* now shows that transcripts of three incomplete CUB genes usually continue in frame where the genes break off. Although these transcripts come almost entirely from one gene and mostly from two adults, the segment beyond the break takes 65 forms, which resemble CUB-coding pieces elsewhere in the draft genome. Among pieces encoding whole domains, the outward face of one β-sheet is 1.4–2.0 times as diverse in sequence as the opposite face and is rich in tyrosine and tryptophan. A second pencil urchin shares this pattern, whereas typical animal CUB families do not. The transcript segments resemble these pieces and may therefore diversify the same aromatic-rich face of each CUB domain (Fig. 1a).

![A typical complete gene gives one conserved CUB domain, whereas a pencil urchin's incomplete gene gives RNAs with variable segments, possibly supplied by genomic pieces, that may yield domains with different aromatic-rich faces, above bar charts showing that RNA but not DNA continues past the break and that the pieces, unlike a typical CUB family, vary more on one aromatic-rich face.](figures/figure.svg)

**Fig. 1.** Incomplete genes of the pencil urchin *Eucidaris tribuloides* may yield CUB domains with a variable, aromatic-rich face (one β-sheet’s outward-pointing residues). (a) A typical animal gene encodes a complete, conserved CUB domain, whereas these genes break off mid-domain. Their transcripts, nearly all from one two-domain gene, continue into variable segments that may be supplied by hundreds of CUB-coding pieces elsewhere in the genome. Stripes (sequence differences) and residues (aromatics: Tyr, Trp) are illustrative, and dashes mark proposed steps and proteins. (b) CUB segments follow this gene's break in 90 of 98 spine RNA fragments but in none of 42 control DNA fragments from another individual. (c) In 694 pieces encoding the second CUB domain, amino acid diversity on the variable face is 1.85 times that on the opposite face (gray line, equal diversity), compared with 0.84 times in the typical CUB family (the median of 296 animal families). Tyrosine and tryptophan make up 25.6% of the variable face in the pieces and 8.7% in the typical family.

## Outcome

_None._

## Evidence

### E1. In spine RNA-seq of *Eucidaris tribuloides*, transcripts of incomplete CUB genes carry diverse in-frame segments that resemble CUB-coding pieces elsewhere in the genome.

The draft genome of this pencil urchin contains an incomplete gene for two CUB domains and, elsewhere, hundreds of separate pieces that encode all or part of either domain. The gene’s coding sequence breaks off in mid-exon, partway through the first domain. In DNA from the individual used for this genome, the gene was likewise incomplete in all 42 sequenced fragments that crossed the break. In spine RNA from other individuals, by contrast, the gene’s sequence usually continued past the break into a segment that resembled the genomic pieces (90 of 98 fragments; Fig. 1b). These segments were diverse, as shown by a separate analysis of 96 RNA fragments from three incomplete genes (nearly all from this gene and mostly from two adults). Of these fragments, 85 contained in-frame segments, which took 65 different forms. The segments varied even within individuals, and their first nine residues alone had 34 distinct sequences in one adult and 11 in the other. If this variation were simply allelic, each allele of the gene’s 5′ part, before the break, would be followed by only one form. Instead, reads from one adult supported six forms after each allele. The transcripts are therefore more diverse than alleles can explain.

**Limitations.** Complete inherited paralogs missing from the draft genome could explain the transcripts, because DNA and RNA came from different individuals. The segments only loosely resemble their closest genomic pieces, with a median nucleotide difference of 11%.

- **Data:** Eucidaris spine RNA-seq (D1); Eucidaris DNA reads (D2); Eucidaris genome (D4)
- **Inputs:** Short-read spine RNA-seq of three *E. tribuloides* adults from one study (SRR31801534, SRR31801535, and SRR31801536) and RNA-seq of other tissues. The DNA reads and the 2015 draft genome (GCA_001188425.1) both came from one other individual.
- **Method:** In the analysis of the two-domain gene alone, fragments that contained its 5′ part were retrieved, and the segments beyond the break were translated, grouped into forms and compared with the genomic pieces. Separate analyses used the two alleles of the 5′ part as markers for counting forms per allele and detecting chimeras.
- **Outputs:** Numbers of RNA and DNA fragments with and without a segment resembling the pieces, the number of forms in each individual and after each allele, and each segment’s nucleotide distance from its closest piece.

### E2. Draft genome sequences show that these pieces vary more on an aromatic-rich face of each CUB domain than on the opposite face.

To find where the CUB-coding pieces of the *Eucidaris* genome vary, their amino acid diversity was compared between the two faces of the CUB domain. Each face consists of the outward-pointing residues of one β-sheet, as defined from crystal structures. Among 694 pieces encoding the second of the incomplete gene’s two domains, one face was 1.85 times as diverse as the opposite face (Fig. 1c). Among pieces encoding a whole first domain, the same face was 1.37–2.03 times as diverse, depending on the analysis. This asymmetry persisted in both domains when a separate analysis defined the face in three ways, with diversity ratios of 1.50–1.93. For 12 other CUB families from the same genome, by contrast, that analysis gave ratios of only 0.64–1.16. The variable face of the pieces was also rich in the aromatic residues tyrosine and tryptophan (Fig. 1c), which in the second domain made up 25.6% of this face but only 0.5% of the opposite face. In whole domains, these residues’ share of the variable face remained high across analyses and definitions (17–34%). Transcript segments drawn from the pieces would therefore diversify an aromatic-rich face of each domain (Fig. 1a).

**Limitations.** The variable face could reflect lost functional constraint and reshuffling rather than selection for diversity. The first domain’s face is partly invariant in transcripts, where it varies less than in a typical animal CUB family.

- **Data:** Eucidaris genome (D4); Protein Data Bank (D6); Pfam (D7)
- **Inputs:** The draft genome of *E. tribuloides* (GCA_001188425.1), the Pfam CUB profile (PF00431.27) and crystal structures of 33 CUB domains in 17 Protein Data Bank entries (21 domains for the analysis with three face definitions).
- **Method:** Pieces were found in six-frame translations of the genome and aligned to the Pfam profile. Under an exploratory definition, a custom program assigned the exposed, outward-pointing strand residues of the crystal structures to two faces. Diversity was calculated at each position as 1 minus the sum of squared amino acid frequencies and averaged over each face, with pieces of at least 90% identity weighted as one. Under a separate face definition, dN/dS was estimated, and a codon model was used to simulate evolution from an inferred ancestor along the tree of pieces, with and without exchange of sequence tracts. Structures were predicted with ESMFold2 (public weights).
- **Outputs:** Each face’s amino acid diversity and aromatic content (tyrosine and tryptophan), the diversity ratio between the faces, dN/dS of the variable face and its aromatic content in simulations.

### E3. Protein database sequences show that such a variable, aromatic-rich face is not typical of animal CUB families.

To test whether CUB domains in general vary as the *Eucidaris* pieces do, both β-sheet faces were scored for amino acid diversity in 296 inherited CUB families from 102 animal genera. In the median family, the face that varies in *Eucidaris* was no more diverse than the opposite face (a diversity ratio of 0.84, compared with 1.85 in pieces encoding the second *Eucidaris* domain; Fig. 2). This face also contained less tyrosine and tryptophan than it did in the *Eucidaris* pieces (a median of 8.7% of residues, compared with 25.6% in the second domain; Fig. 2). Each family was then screened for a match to the *Eucidaris* pattern. To match, the face had to be diverse (at least 0.60 on a scale of 0 to 1), more diverse than the opposite face (a ratio of at least 1.7) and aromatic-rich (at least 17% tyrosine or tryptophan). No family met all three thresholds, either in this analysis or in a second analysis of 298 families, in which each threshold alone was met by some families. The *Eucidaris* pieces thus depart from a typical CUB family both in where they vary and in their aromatic content.

![Two bar charts beside drawings of the CUB domain show that Eucidaris pieces exceed the thresholds for diversity ratio (1.7) and aromatic content (17%), whereas the median of 296 animal CUB families falls below both and no family met all three thresholds.](figures/ev-families-chart.svg)

**Fig. 2.** A variable, aromatic-rich β-sheet face is not typical of animal CUB families. Genomic pieces encoding the second *Eucidaris* CUB domain are compared with the median of 296 families, beside domains with illustrative residues. Left bars show amino acid diversity of the face that varies in *Eucidaris* relative to that of the opposite face (1.85 vs. 0.84). Right bars show the variable face’s tyrosine and tryptophan content (25.6% vs. 8.7%). Matching the *Eucidaris* pattern required reaching both marked thresholds (1.7 and 17%) and a face diversity of 0.60 on a 0–1 scale. No family matched, although the screen could miss true matches.

**Limitations.** Finding no matches does not establish that such a face is rare, because chance alone predicts almost none. The screen failed its positive control, detecting an inserted *Eucidaris* face in only 15–23 of 205 families.

- **Data:** UniRef90 (D8); Eucidaris genome (D4); Protein Data Bank (D6)
- **Inputs:** The *Eucidaris* genomic pieces, the two faces defined from crystal structures, and 131,806 CUB domains found in 21.5 million animal entries of UniRef90 (release 2026_03).
- **Method:** Within each genus, CUB domains were clustered into families by single linkage at 50% identity. A custom program scored every family with at least eight effective sequences. The three thresholds were preset from the *Eucidaris* values, and diversity was corrected post hoc for small samples. As a positive control, residues of the *Eucidaris* face were inserted into inherited families.
- **Outputs:** Each family’s face diversity, diversity ratio and aromatic content (tyrosine and tryptophan), and the numbers of families meeting each threshold and all three.

### E4. In chromosome-level assemblies of a second pencil urchin, the only detectable copy of the CUB gene is again incomplete, and the pieces have the same variable face.

Because the *Eucidaris* draft genome could have missed complete paralogs of the incomplete gene, such copies were sought in chromosome-level assemblies of a close relative, *Stylocidaris affinis*. None was found in either haplotype of the one animal sequenced. Instead, each haplotype had a single copy of the gene, which breaks off at the same nucleotide as in *Eucidaris* (Fig. 3a). Each haplotype also had hundreds of CUB-coding pieces (about 798 and 564) in arrays on the same chromosome, a median of 18–19 Mb from the gene. In both haplotypes, pieces encoding the second CUB domain were 1.89–2.06 times as diverse on the β-sheet face that varies in *Eucidaris* as on the opposite face, similar to the ratio of 1.82 in *Eucidaris* when scored in the same way (Fig. 3b). In whole first domains, the ratio was 1.38–1.46, compared with 1.39 in *Eucidaris*. The variable face was again aromatic-rich in both domains, with 19–24% tyrosine or tryptophan, compared with less than 1% on the opposite face. A second genus therefore has the same arrangement of gene and pieces, and the apparent lack of a complete copy makes inherited paralogs a less likely source of the *Eucidaris* transcripts.

![Gene maps show the CUB gene breaking at the same nucleotide in Eucidaris and both Stylocidaris haplotypes, which carry about 798 and 564 pieces but no detectable complete copy, and paired bars show the variable face of the second CUB domain to be 1.82 to 2.06 times as diverse as the opposite face in all three assemblies.](figures/ev-haplotypes-chart.svg)

**Fig. 3.** Two pencil urchins share an incomplete CUB gene and a variable CUB domain face. (a) In both haplotypes of one *Stylocidaris* individual, the only detectable copy breaks off at the same nucleotide as in *Eucidaris*. Hundreds of separate CUB-coding sequences (pieces) lie on the same chromosome. (b) Among pieces encoding the second CUB domain, amino acid diversity on the variable face (the β-sheet face that varies more in *Eucidaris*) relative to that on the opposite face is 1.82 in *Eucidaris*, 2.06 in *Stylocidaris* haplotype 1, and 1.89 in haplotype 2.

**Limitations.** *Eucidaris* could still have complete paralogs, because these assemblies represent only one animal of a sister genus. Some other *Stylocidaris* CUB families, though less aromatic-rich than the pieces, also varied more on one face (1.68–2.05-fold).

- **Data:** Stylocidaris genome (D5); Eucidaris genome (D4)
- **Inputs:** The two chromosome-level haplotype assemblies of one *S. affinis* (GCA_986342245.1 and GCA_986341955.1, released in August 2026) and the draft genome of *E. tribuloides* (GCA_001188425.1).
- **Method:** Pieces were found by profile searches with a threshold of 60 bits. Each assembly was also scanned for the gene’s leader exon and first tail exon and for k-mers of the gene family. One custom program scored the two faces, as defined from crystal structures, in all three assemblies.
- **Outputs:** For each haplotype, the copy number and breakpoint of the gene, the number and location of pieces, and the variable face’s diversity ratio and aromatic content (tyrosine and tryptophan).

## Validation

_None._

## Follow-ups

*If incomplete genes in a pencil urchin yield CUB domains with a variable, aromatic-rich face…*

### Q1. Do different versions of the aromatic CUB face recognize different microbial glycans?

A gene that yields many sugar-binding surfaces could let an animal tell microbes apart by their glycan coats. Aromatic rings in proteins often stack against bound sugars and help set specificity [5], so varying a face rich in tyrosine and tryptophan may change which glycans fit. Another protein built from segments, a jawless vertebrate’s antigen receptor, binds a sugar on its variable surface [6]. Distinct preferences among CUB variants could show that pencil urchins evolved antibody-like recognition from a different protein fold.

### Q2. Does each cell commit to one CUB variant, as a lymphocyte commits to one receptor?

When each cell makes its own receptor, an animal can fight infection by multiplying the useful cells. Lamprey lymphocytes each express one uniquely assembled receptor gene [1], and single purple sea urchin phagocytes appear to express one sequence [7] from a diverse immune gene family. The pencil urchin’s many CUB variants might likewise be expressed one per cell, especially if DNA rearrangement creates them. Commitment that survives cell division could reveal a basis for clonal selection outside vertebrates.

## Data sources

### D1. Eucidaris spine RNA-seq

Reads from the spines of three Eucidaris tribuloides adults

- [SRR31801534](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31801534)
- [SRR31801535](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31801535)
- [SRR31801536](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31801536)

### D2. Eucidaris DNA reads

Sperm DNA reads of Eucidaris tribuloides

- [SRR343068](https://www.ncbi.nlm.nih.gov/sra/?term=SRR343068)
- [SRR343069](https://www.ncbi.nlm.nih.gov/sra/?term=SRR343069)

### D3. Other pencil urchin reads

RNA and DNA reads from further tissues, stages and species

- [SRR2844625](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2844625)
- [SRR1138704](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1138704)
- [SRR7961922](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7961922)
- [SRR7961923](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7961923)
- [SRR16134549](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134549)
- [SRR16134559](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134559)
- [SRR7513584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7513584)
- [DRR178033](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178033)
- [DRR178034](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178034)
- [DRR178035](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178035)
- [DRR178036](https://www.ncbi.nlm.nih.gov/sra/?term=DRR178036)
- [SRR33745579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33745579)
- [SRR16134547](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16134547)

### D4. Eucidaris genome

Draft assembly of Eucidaris tribuloides

- [GCA_001188425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001188425.1/)

### D5. Stylocidaris genome

Two chromosome-level haplotypes of one Stylocidaris affinis

- [GCA_986342245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_986342245.1/)
- [GCA_986341955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_986341955.1/)

### D6. Protein Data Bank

CUB crystal structures used to define the two sheet faces

- [1SFP](https://www.rcsb.org/structure/1SFP)
- [1SPP](https://www.rcsb.org/structure/1SPP)
- [1NZI](https://www.rcsb.org/structure/1NZI)
- [1NT0](https://www.rcsb.org/structure/1NT0)
- [2QQK](https://www.rcsb.org/structure/2QQK)
- [2QQM](https://www.rcsb.org/structure/2QQM)
- [2QQO](https://www.rcsb.org/structure/2QQO)
- [2WNO](https://www.rcsb.org/structure/2WNO)
- [3DEM](https://www.rcsb.org/structure/3DEM)
- [3KQ4](https://www.rcsb.org/structure/3KQ4)
- [3POJ](https://www.rcsb.org/structure/3POJ)
- [4LOR](https://www.rcsb.org/structure/4LOR)
- [4LOS](https://www.rcsb.org/structure/4LOS)
- [5CIS](https://www.rcsb.org/structure/5CIS)
- [6F1D](https://www.rcsb.org/structure/6F1D)
- [6FZV](https://www.rcsb.org/structure/6FZV)
- [4GZ9](https://www.rcsb.org/structure/4GZ9)

### D7. Pfam

CUB domain profile used for alignment

- [PF00431.27](https://www.ebi.ac.uk/interpro/entry/pfam/PF00431/)

### D8. UniRef90

Animal protein sequences with CUB domains, release 2026_03

### D9. Comparison genomes

Deuterostome assemblies searched for further CUB families and for EBR1

- [GCF_041260155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041260155.1/)
- [GCF_015706575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015706575.1/)
- [GCF_000002235.5](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002235.5/)
- [GCF_018143015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018143015.1/)
- [GCF_037042905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037042905.1/)
- [GCF_000003605.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003605.3/)
- [GCF_902459465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_902459465.1/)
- [GCF_037975245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037975245.1/)
- [GCA_940671915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_940671915.1/)
- [GCF_035083965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035083965.1/)
- [GCA_003118195.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003118195.1/)

## References

1. Pancer et al. 2004, Nature. “Somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey.” The study examined somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey. [Link](https://doi.org/10.1038/nature02740)
2. Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification in *Strongylocentrotus purpuratus* showed individual coelomocytes, unlike sperm, carried altered *SpTrf* (*Sp185/333*) repertoires through gene deletions, duplications and SNPs, all in-frame. [Link](https://doi.org/10.3389/fimmu.2019.01298)
3. Terwilliger et al. 2007, BMC Molecular Biology. “Distinctive expression patterns of 185/333 genes in the purple sea urchin, *Strongylocentrotus purpuratus*: an unexpectedly diverse family of transcripts in response to LPS, β-1,3-glucan, and dsRNA.” Sequencing 608 *185/333* cDNAs from nine purple sea urchins (seven PAMP-challenged, two injury controls) revealed no hypervariable elements or regions, though element 1 diversity increased after LPS and β-1,3-glucan. [Link](https://doi.org/10.1186/1471-2199-8-16)
4. Roth et al. 2014, PLoS ONE. “Characterization of the Highly Variable Immune Response Gene Family, He185/333, in the Sea Urchin, *Heliocidaris erythrogramma*.” Codon-level selection analyses of 112 *He185/333* cDNAs from *Heliocidaris erythrogramma* found selected sites spread evenly, supporting that 185/333 polypeptides lack distinct hypervariable regions. [Link](https://doi.org/10.1371/journal.pone.0062079)
5. Asensio et al. 2012, Accounts of Chemical Research. “Carbohydrate–Aromatic Interactions.” A review concluded that aromatic residues of proteins often stack against sugar rings and play a major role in determining the specificity of carbohydrate recognition. [Link](https://doi.org/10.1021/ar300024d)
6. Han et al. 2008, Science. “Antigen Recognition by Variable Lymphocyte Receptors.” A crystal structure showed a jawless vertebrate’s variable lymphocyte receptor binding a human blood-group trisaccharide on the highly variable concave surface of its leucine-rich repeats. [Link](https://doi.org/10.1126/science.1162484)
7. Majeske et al. 2014, The Journal of Immunology. “Single Sea Urchin Phagocytes Express Messages of a Single Sequence from the Diverse Sp185/333 Gene Family in Response to Bacterial Challenge.” In purple sea urchins challenged with heat-killed bacteria, *Sp185/333* transcripts within single phagocytes were identical or nearly identical, suggesting restricted expression from a diverse family of about 50 genes. [Link](https://doi.org/10.4049/jimmunol.1401681)

## Related conjectures

- [104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies](../../05-genome-rearrangement/104-split-receptor-gene-in-sea-anemones/conjecture.md)
- [50. Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition](../../05-genome-rearrangement/050-cut-and-paste-receptor-genes/conjecture.md)
- [80. A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments](../../05-genome-rearrangement/080-antibody-like-genes-in-lampreys/conjecture.md)
- [226. Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing](../../03-splicing/226-shared-exons-in-a-sponge/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Incomplete genes in a pencil urchin may yield CUB domains with a variable, aromatic-rich face (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/94

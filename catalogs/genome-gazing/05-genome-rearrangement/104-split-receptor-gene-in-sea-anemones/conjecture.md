---
id: 104
title: "Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Immunity and defense", "Marine", "Comparative immunology", "Genome biology", "Somatic DNA rearrangement", "SRCR receptors", "Gene conversion", "Actinioidean sea anemones", "Animals", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads"]
related: [80, 94, 50, 52]
version: 3
released_at: "2026-12-17T02:17:47Z"
source: "https://conjectures.claude.com/genome-gazing/104"
---

# 104. Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies

## Teaser

The gene is inherited in two distant halves, yet rare DNA molecules carry it in one piece, with dozens of substitutions in its variable exons.

## Significance if true

Vertebrates inherit their antigen receptor genes as separate segments, which lymphocytes assemble in many different combinations. If the conjecture is correct, somatic cells in some sea anemones would likewise assemble another kind of receptor gene, by deleting the DNA between its two halves. These cells would also copy nearby sequence into the gene, creating receptor variants that the animal did not inherit. Building a receptor repertoire by gene assembly would therefore not be unique to vertebrates.

## Summary

Lampreys generate diverse antigen receptors by copying donor segments into an incomplete gene [1][2]. Among invertebrates, sea urchins and snails also appear to diversify immune genes somatically [3][4] but are not known to assemble them from parts. Genomes of actinioidean sea anemones now reveal a scavenger receptor cysteine-rich (SRCR) gene that is split into two distant halves. In a small fraction of long DNA reads from several genera, however, a deletion has joined the halves, and dozens of substitutions have rewritten the variable-domain exons (Fig. 1a). Across nine sequencing runs, rewriting appears in all 28 joined reads (from perhaps a dozen joining events) but in none of about 1,007 unjoined gene copies. In one animal, every rewritten molecule is different, and the new sequence mostly matches silent (unexpressed) exon copies on the same chromosome. Some actinioideans may thus assemble and diversify this receptor gene in somatic cells, using nearby silent copies as donors.

![Next to a lamprey gene assembled from donor segments, a sea anemone's split SRCR gene appears in rare DNA reads with its halves joined by a deletion and its variable exons rewritten, while copying from silent exon copies and receptor variants on somatic cells are dashed as proposed, above bar charts showing that only joined genes are rewritten and that new sequence mostly matches silent copies on the same chromosome.](figures/figure.svg)

**Fig. 1.** Some sea anemones may somatically assemble and diversify an inherited split scavenger receptor cysteine-rich (SRCR) gene. (a) Lamprey lymphocytes copy donor segments into an incomplete antigen receptor gene. In rare anemone DNA reads, a deletion (e.g., 143 kb) has joined the SRCR gene’s halves, and dozens of substitutions have rewritten its variable exons (white boxes). Tracts of new sequence (illustrative stripes) may be copied from among hundreds of silent exon copies. Dashes mark proposed steps and products. (b) All 28 joined long SRCR reads, representing perhaps a dozen joining events, were rewritten, compared with none of about 1,007 unjoined controls, which are gene copies lacking the deletion. (c) In 11 rewritten molecules from one *Anthopleura xanthogrammica*, 121 tracts (90 and 31 from the two haplotypes) matched silent copies on the same chromosome, whereas 2 matched silent copies on the homologous chromosome. About 17 tracts would match the homologous chromosome by chance if equally similar donors were drawn from both chromosomes.

## Outcome

**Being tested** *by* Anthropic

## Evidence

### E1. Long DNA reads from several sea anemone genera reveal rare copies of the split SRCR gene with joined halves and rewritten variable exons.

The front half of the gene contains two variable exons, which encode the variable domains of a predicted membrane receptor, and the back half encodes its constant domains. Genome assemblies place the halves tens to hundreds of kilobases apart, yet a few long reads ran directly from the front half into the back half. In a PCR-free library from one *Anthopleura xanthogrammica*, a 143-kb deletion had joined the halves in 7 of the 63 reads that crossed the front half. Six of these joined reads also covered the variable exons and revealed a second change: although the introns were still in place, each exon had been rewritten with 34–52 substitutions. By contrast, 44 unjoined reads from the same library had at most three substitutions per exon. Other actinioidean genera yielded similar joins, with three to five joined reads each in *Actinia*, *Paranemonia*, and *Stichodactyla* and one each in *Entacmaea*, *Anemonia*, and *Condylactis*. A tally across species found joins in seven of nine sequencing runs, with a total of 28 joined reads that represent perhaps a dozen joining events. All 28 were rewritten in every variable exon that they covered, whereas none of about 1,007 unjoined gene copies was rewritten (Fig. 1b). Joining and rewriting thus appear to be coupled.

**Limitations.** Chance repair of one DNA break, rather than a dedicated cellular program, could produce both joining and rewriting. Other deletions at this repeat-rich locus were about as common as those joining the gene’s halves.

- **Data:** SRA and ENA long DNA reads (D1); GenBank genome assemblies (D2)
- **Inputs:** Public whole-genome long reads, mostly from one animal per species, with the matching genome assemblies. *Actinia mediterranea* was sequenced by nanopore (ERR13381619). Species sequenced by PacBio HiFi included *Anthopleura xanthogrammica* (ERR12736881), *Anthopleura artemisia* (ERR12804367), *Paranemonia cinerea* (ERR15001886), *Stichodactyla haddoni* (SRR28033109), *Entacmaea quadricolor* (SRR28033111), *Anemonia sulcata* (ERR14709306, ERR14709307), and *Condylactis gigantea* (ERR13485699).
- **Method:** Reads were retrieved with k-mers from the locus, and custom programs compared them with the inherited gene. A read was counted as joined if it ran from a front half into a back half and lacked the DNA between them. Substitutions were counted per variable exon in both joined and unjoined reads. For loci with several front halves, the counts given for a species refer to the main front half.
- **Outputs:** Counts of joined and unjoined reads, the length and junction position of each deletion, and the number of substitutions per variable exon.

### E2. Long DNA reads show that this combination of joining and rewriting is far more frequent at the SRCR gene than at other repeated sequences.

To test for a general artifact of library preparation or sequencing, the front half of the SRCR gene was compared with control sites, which included other repeated genes and silent copies of the variable exons. At every site, a read counted as joined and rewritten only if it had both a large deletion and a heavily substituted exon. In 22 sequencing runs from actinioideans, 32 of the 2,879 reads at the front half (1.1%) met both criteria. At control sites, however, only 19 of 2.49 million read crossings (0.0008%) from these and eight other sea anemone runs did so. This contrast held within the PCR-free *Anthopleura xanthogrammica* library, in which 8 of 115 reads pooled over copies of the gene’s front half were joined and rewritten, compared with 0 of 154,035 read crossings of control sites. Moreover, the 32 joined, rewritten reads were spread over 11 runs, eight genera, five sequencing centers, and two platforms (PacBio HiFi and nanopore). This spread argues against an artifact of one center or platform, and the contrast with control sites argues against an artifact of repeated DNA in general.

**Limitations.** Template switching during amplification [5] could still mimic joining and rewriting, because the gene’s halves join at similar sequences. A blinded recheck of 23 joined, rewritten reads confirmed 7 and left 16 doubtful.

- **Data:** SRA and ENA long DNA reads (D1); GenBank genome assemblies (D2)
- **Inputs:** Thirty public long-read DNA runs (29 from sea anemones), listed up to October 2026, with genome assemblies of the same species. Actinioideans with the split gene accounted for 22 of the runs.
- **Method:** Sites were located in the assemblies with a Pfam domain search and an upstream sequence motif, and two front halves were added by their coordinates. The control sites were silent exon copies, other SRCR genes, positions offset from each front half, and 21 other domain families whose linked paralogs are 70–97% identical. Custom programs aligned the reads and applied preset thresholds. To count as joined and rewritten, a read needed a deletion of 3 kb to 2 Mb, and the site’s first exon needed at least 20 substitutions and a sequence that was rare in the run. At most three substitutions were allowed in the 300 bases upstream. On error-prone platforms, the exon instead needed at least 25 substitutions and at least three times the upstream substitution rate.
- **Outputs:** Counts of joined, rewritten reads among all reads scored at front halves and at control sites, for each run, sequencing center, and library type.

### E3. Hi-C reads from one *Aulactinia verrucosa* anemone show that the join seen in its long reads recurs in a separately prepared library.

Two libraries from this animal were compared to test whether joining of the SRCR gene is reproducible. In the long-read library, 3 of the 21 reads that crossed one copy of the gene’s front half were joined by a 180-kb deletion and rewritten in both variable exons. The join reappeared in the amplified Hi-C library, in 6 of about 29 molecules that spanned the same site. If template switching during amplification had made these joins, it should have linked the halves equally often in the reverse order, but such reciprocal joins were not found (*P* = 0.03). The Hi-C library also contained rewritten molecules, defined as those with at least five substitutions because its short reads cover only part of an exon. With CpG transitions and out-of-register reads excluded, these molecules were 6.5 times as frequent at the variable exons (4 of 134 molecules) as at silent exon copies (111 of 24,015 molecules; *P* = 0.004). The rewritten sequences themselves, however, differed between the libraries. If the three sequences in the long reads were inherited alleles or products of one large cell clone, they should have recurred at a similar frequency in the Hi-C library, in about 15 molecules. These sequences were not detected, which argues against both origins.

**Limitations.** The Hi-C joins could be artifacts of amplification or ligation. The replication remains inconclusive because the primary analysis found a fourfold excess of rewriting at variable exons over silent copies, not the expected tenfold.

- **Data:** SRA and ENA short DNA reads (D3); SRA and ENA long DNA reads (D1); GenBank genome assemblies (D2)
- **Inputs:** Hi-C reads (ERR14224611, 378 million pairs), PacBio HiFi reads (ERR14209126), and both haplotype assemblies (GCA_965282975.1, GCA_965282985.1) of *A. verrucosa*. The two runs were assigned to one animal because they share a BioSample (SAMEA112859157). Other runs included short reads from *C. gigantea* (ERR13474163), a second *A. xanthogrammica* (ERR12737276), and *P. cinerea*, as well as Hi-C reads from a second *P. cinerea* (ERR15006949).
- **Method:** Read pairs were retrieved with exact 25-mers that flank the variable exons and the junction, and a wider search added 25-mers across both halves. Pairs with identical start positions were treated as one molecule. Custom programs aligned the exon sequence to the assembly and scored variable exons and silent exon copies alike. The preset criteria for *A. verrucosa* included at least three joined molecules and a tenfold excess of rewriting (*P* < 0.001). The post hoc analysis excluded CpG transitions and reads that aligned out of register with the exon. In *C. gigantea*, a rewritten molecule also needed an altered segment of 18 or more bases that was at least 85% identical to an SRCR exon copy. The preset criteria for this species were three or more such molecules, all different in sequence, and the same tenfold excess.
- **Outputs:** Counts of joined and unjoined molecules and of reciprocal joins, and the fraction of molecules rewritten at the variable exons and at silent exon copies.

### E4. Haplotype-resolved long reads from one *Anthopleura xanthogrammica* show that the new sequence in rewritten exons mostly matches silent exon copies on the same chromosome.

In this animal’s PCR-free library, the 11 rewritten molecules from the two haplotypes all differed from one another, which argues against an inherited allele. Their tracts of new sequence could instead come from the hundreds of silent exon copies around the SRCR gene, so each tract was compared with these potential donors. In molecules from one haplotype, 80 tracts matched copies on that same haplotype, and only 1 matched copies on the other (Fig. 2). Molecules from the second haplotype showed the same bias, with 30 tracts matching copies on their own haplotype and none matching copies on the other (Fig. 2). A second program reproduced these biases and found them stronger than expected if equally similar donors were drawn from both haplotypes (*P* = 0.0008 for one haplotype and 0.002 for the other; Fig. 1c). In a further test of copying, exact 20-nucleotide matches to sequence on the same haplotype accounted for all but about 9% of the substituted bases. Simulated copying left a similar share of bases unmatched, whereas 26–34% were unmatched when the silent exon copies themselves were tested as a control. These results suggest that the new sequence is copied from donors on the same chromosome, much as gene conversion transfers pseudogene sequence into chicken immunoglobulin genes [6].

![Beside a drawing of a rewritten exon and the silent copies on two chromosomes of Anthopleura xanthogrammica, bars show 80 and 30 tracts matching copies on the same chromosome against 1 and 0 on the homologous one.](figures/ev-donors-chart.svg)

**Fig. 2.** In one sea anemone, *Anthopleura xanthogrammica*, new sequence in rewritten (heavily substituted) exons of a scavenger receptor cysteine-rich gene mostly matches silent exon copies on the same chromosome. At left, dashed arrows mark proposed copying from the same chromosome or from the homologous chromosome, which carries the other haplotype and serves as the control. At right, bars count tracts (stretches of new sequence) in 11 rewritten DNA molecules. Tracts matching copies on the same and homologous chromosomes number 80 and 1, respectively, in haplotype A molecules, and 30 and 0 in haplotype B molecules.

**Limitations.** The haplotype bias could reflect sequence similarity to the gene rather than chromosomal position. Silent exon copies could be reconstructed as mosaics of other copies about as easily as rewritten exons could, weakening support for copying.

- **Data:** SRA and ENA long DNA reads (D1); GenBank genome assemblies (D2)
- **Inputs:** PCR-free PacBio HiFi reads (ERR12736881) from the mid-body of one *A. xanthogrammica*, with assemblies of its two haplotypes (GCA_964019055.1, GCA_964019075.1).
- **Method:** Tracts of new sequence were matched to silent exon copies by two separate custom programs, each of which counted the tracts favoring either haplotype. Expected counts came from drawing equally similar donors from both haplotypes. The fraction of substituted bases outside any exact 20-nucleotide match was compared with the fractions for simulated copying and for the silent exon copies, and with a preset ceiling of 6%.
- **Outputs:** Observed and expected numbers of tracts for each haplotype, with *P* values, and the fractions of bases left unmatched.

## Validation

_None._

## Follow-ups

*If some sea anemones assemble and diversify a split SRCR receptor gene in somatic cells…*

### Q1. Does a relative of the antibody-diversifying enzyme AID trigger both joining and rewriting of the gene?

Systems that assemble and diversify genes seem hard to evolve, yet they may begin with one repurposed enzyme. In vertebrate antibody genes, the deaminase AID is required for class switch recombination and, in chicken cells, gene conversion [7]. The anemone gene appears to couple similar changes (joining distant DNA and copying from donors), and related deaminases occur in cnidarians [8]. A single trigger could explain that coupling and show that anemones and vertebrates independently recruited the same enzyme family.

### Q2. Does infection selectively multiply the anemone cells whose SRCR variant binds the invading microbe?

Rewritten genes would persist as cells divide, so even an animal without lymphocytes might remember specific infections. Lamprey lymphocytes with assembled receptors proliferate when stimulated by antigen [9], and some SRCR receptors help cattle γδ T cells respond to particular bacteria [10]. Microbes might likewise select among anemone cells, whose predicted membrane receptors would differ from cell to cell. Lasting expansion of microbe-binding cells could show that clonal selection, the basis of adaptive immunity, also evolved in cnidarians.

## Data sources

### D1. SRA and ENA long DNA reads

Whole-genome PacBio and nanopore runs of sea anemones

- [ERR12736881](https://www.ebi.ac.uk/ena/browser/view/ERR12736881)
- [ERR13381619](https://www.ebi.ac.uk/ena/browser/view/ERR13381619)
- [ERR15001886](https://www.ebi.ac.uk/ena/browser/view/ERR15001886)
- [SRR28033109](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033109)
- [SRR28033110](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033110)
- [SRR28033111](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28033111)
- [ERR14709306](https://www.ebi.ac.uk/ena/browser/view/ERR14709306)
- [ERR14709307](https://www.ebi.ac.uk/ena/browser/view/ERR14709307)
- [ERR12804367](https://www.ebi.ac.uk/ena/browser/view/ERR12804367)
- [ERR13485699](https://www.ebi.ac.uk/ena/browser/view/ERR13485699)
- [ERR14209126](https://www.ebi.ac.uk/ena/browser/view/ERR14209126)
- [ERR15170327](https://www.ebi.ac.uk/ena/browser/view/ERR15170327)
- [SRR31568874](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31568874)
- [SRR19252021](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19252021)
- [SRR7651651](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7651651)

### D2. GenBank genome assemblies

Sea anemone assemblies used to locate the gene halves, silent exon copies and control sites

- [GCA_964019055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964019055.1/)
- [GCA_964019075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964019075.1/)
- [GCA_965224875.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965224875.2/)
- [GCA_965243875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965243875.1/)
- [GCA_049996035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049996035.1/)
- [GCA_050437185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437185.1/)
- [GCA_050437215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050437215.1/)
- [GCA_965177965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965177965.1/)
- [GCA_964304775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964304775.1/)
- [GCA_964304795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964304795.1/)
- [GCA_964258915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258915.1/)
- [GCA_964258905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258905.1/)
- [GCA_965282975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965282975.1/)
- [GCA_965282985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965282985.1/)
- [GCA_023349385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023349385.1/)
- [GCA_023349425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023349425.1/)
- [GCA_051176595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051176595.1/)
- [GCA_051176645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051176645.1/)
- [GCA_011057435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_011057435.1/)
- [GCA_054491775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054491775.1/)

### D3. SRA and ENA short DNA reads

Hi-C and whole-genome runs of Aulactinia, Condylactis, Anthopleura and Paranemonia

- [ERR14224611](https://www.ebi.ac.uk/ena/browser/view/ERR14224611)
- [ERR13474163](https://www.ebi.ac.uk/ena/browser/view/ERR13474163)
- [ERR12737276](https://www.ebi.ac.uk/ena/browser/view/ERR12737276)
- [ERR15006949](https://www.ebi.ac.uk/ena/browser/view/ERR15006949)

### D4. SRA long cDNA reads

Iso-Seq transcripts of Paracondylactis sinensis

- [SRR28341359](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28341359)

## References

1. Pancer et al. 2004, Nature. “Somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey.” The study examined somatic diversification of variable lymphocyte receptors in the agnathan sea lamprey. [Link](https://doi.org/10.1038/nature02740)
2. Nagawa et al. 2006, Nature Immunology. “Antigen-receptor genes of the agnathan lamprey are assembled by a process involving copy choice.” Lamprey (*Lethenteron japonicum*) VLR genes were assembled by copy choice, with short homologies priming the copying of donor LRR-encoding germline segments into the recipient gene. [Link](https://doi.org/10.1038/ni1419)
3. Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification of purple sea urchin coelomocytes versus sperm showed somatic *SpTrf* gene deletions, duplications and SNPs, creating new combinations of complete, in-frame genes. [Link](https://doi.org/10.3389/fimmu.2019.01298)
4. Hanington et al. 2012, PLoS Neglected Tropical Diseases. “A Somatically Diversified Defense Factor, FREP3, Is a Determinant of Snail Resistance to Schistosome Infection.” Knocking down the somatically diversified *FREP3*, diversified by gene conversion and point mutation per earlier work, let *Schistosoma mansoni* infect 21% of resistant *Biomphalaria glabrata*. [Link](https://doi.org/10.1371/journal.pntd.0001591)
5. Hanlon et al. 2026, PLoS ONE. “Diversity at the HYP1 locus in potato cyst nematodes does not result from developmentally-programmed somatic mutations.” Re-sequencing *HYP1* in potato cyst nematodes showed apparent rare alleles were nanopore read errors, PCR template switching, and inherited germline alleles, not somatic editing. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13577501/)
6. Kurosawa & Ohta 2011, Genes. “Genetic Diversification by Somatic Gene Conversion.” This review described chicken B-cell immunoglobulin diversification, in which short DNA stretches from upstream pseudo-V segments are copied unidirectionally into the rearranged functional V region. [Link](https://doi.org/10.3390/genes2010048)
7. Arakawa et al. 2002, Science. “Requirement of the Activation-Induced Deaminase (AID) Gene for Immunoglobulin Gene Conversion.” Disrupting *AID*, already shown to be needed for switch recombination and somatic hypermutation, completely blocked immunoglobulin gene conversion in a chicken B cell line. [Link](https://doi.org/10.1126/science.1067308)
8. Krishnan et al. 2018, Proceedings of the National Academy of Sciences. “Diversification of AID/APOBEC-like deaminases in metazoa: multiplicity of clades and widespread roles in immunity.” Sequence analysis uncovered AID/APOBEC-like deaminases in cnidarians and other invertebrates, prompting the proposal that animals besides vertebrates might have independently recruited these deaminases to mutate their own DNA. [Link](https://doi.org/10.1073/pnas.1720897115)
9. Guo et al. 2009, Nature. “Dual nature of the adaptive immune system in lampreys.” Two sea lamprey lymphocyte populations, each assembling one allele of a different receptor gene, both proliferated in response to antigenic stimulation. [Link](https://doi.org/10.1038/nature08068)
10. Hsu et al. 2015, The Journal of Immunology. “WC1 Is a Hybrid γδ TCR Coreceptor and Pattern Recognition Receptor for Pathogenic Bacteria.” Some cattle WC1 receptors were required for the γδ T cell response to *Leptospira*, and binding of WC1 SRCR domains to these bacteria correlated with that response. [Link](https://doi.org/10.4049/jimmunol.1402021)

## Related conjectures

- [80. A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments](../../05-genome-rearrangement/080-antibody-like-genes-in-lampreys/conjecture.md)
- [94. Incomplete genes in a pencil urchin may yield CUB domains with a variable, aromatic-rich face](../../05-genome-rearrangement/094-variable-cub-domains-in-pencil-urchins/conjecture.md)
- [50. Sea cucumbers may expand their genome’s coding capacity by assembling diverse receptors through somatic transposition](../../05-genome-rearrangement/050-cut-and-paste-receptor-genes/conjecture.md)
- [52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon](../../05-genome-rearrangement/052-transposon-excision-in-sharks/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Sea anemones may somatically assemble and diversify a split SRCR receptor gene using silent exon copies (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/104

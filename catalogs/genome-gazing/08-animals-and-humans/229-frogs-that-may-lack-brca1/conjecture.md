---
id: 229
title: "Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Chromosome biology", "Gene evolution", "Gene gain and loss", "Gene loss", "Replication and repair", "Evolutionary genomics", "DNA repair", "gene loss", "BRCA1", "frogs", "Spadefoots, mustache toads, parsley frog", "Animals", "Genes and RNA", "Evolution", "Proteins", "RNA reads", "Genomes", "DNA reads", "Protein databases"]
related: [235, 252, 289, 38]
version: 2
released_at: "2026-12-17T16:21:14Z"
source: "https://conjectures.claude.com/genome-gazing/229"
---

# 229. Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice

## Teaser

Frogs that lack the *BRCA1* gene could reveal backup pathways for repairing broken DNA.

## Significance if true

The tumor suppressor BRCA1 works with its partner BARD1 to repair broken DNA. Mice that lack BRCA1 die as embryos, yet zebrafish live without it. If the conjecture is correct, a loss of BRCA1 in the frogs known as spadefoots and mustache toads would show that some land vertebrates can do the same. In European spadefoots, BARD1 would be left with an intact BRCA1-binding domain but no BRCA1 to bind. Such natural losses could reveal which backup pathways can replace a normally essential repair protein.

## Summary

BRCA1 and BARD1 pair through their N-terminal RING domains [1], stabilize each other in *Xenopus* embryos [2], and are both essential in mice [3][4]. Zebrafish, however, retain only *BARD1* [5], and its annotated protein lacks the RING domain. Public RNA-seq data and genome assemblies now identify three related frog lineages without a detectable *BRCA1*: American spadefoots, European spadefoots, and mustache toads and their kin (Fig. 1a). Frog *BRCA1* mRNA did not appear in any of 84 sequencing runs from these lineages, although every run contained transcripts of other repair genes. By contrast, the mRNA appeared in all nine comparable runs from outgroup frogs (Fig. 1b). Genome searches likewise found an intact gene in the closely related parsley frog but not in the three lineages. European spadefoots nevertheless transcribe *BARD1* and have kept its RING domain intact. All three lineages may thus have lost *BRCA1*, leaving *BARD1* without its usual partner in European spadefoots (Fig. 1a).

![Mice that lack BRCA1 die as embryos. Other frogs have BRCA1 and BARD1, whose proteins pair to repair DNA, whereas BRCA1 is not found in spadefoots or mustache toads and European spadefoots retain BARD1 with an intact RING domain, with bars showing BRCA1 mRNA in 9 of 9 outgroup runs against 0 of 84 from the three lineages and BARD1 mRNA in 4 of 6 European spadefoot runs.](figures/figure.svg)

**Fig. 1.** Three frog lineages may have lost *BRCA1*, leaving *BARD1* without its usual partner in European spadefoots. (a) BRCA1 (blue) and BARD1 (gold) normally pair through their N-terminal RING domains to repair DNA breaks, and mice that lack BRCA1 die as embryos. Whether a backup pathway replaces BRCA1 is unknown. Filled gene boxes mark genes present. Solid outlines mark observations, and dashed outlines mark proposals or genes not found intact in genomes. (b) Frog *BRCA1* mRNA appeared in 9 of 9 RNA-seq runs from other frogs (early-diverging outgroups) but in 0 of 84 from the three lineages (European spadefoots, American spadefoots, and mustache toads and kin). Runs (n) were counted only if they contained mRNA of at least two control repair genes (among *PALB2*, *TOPBP1*, and *BRCA2*), so both bars for these genes reach 100%. (c) In a subset of runs, *BARD1* mRNA appeared in 6 of 9 from other frogs, 4 of 6 from European spadefoots, and 0 of 24 from American spadefoots and mustache toads (*Leptobrachium*).

## Outcome

_None._

## Evidence

### E1. Public RNA-seq data showed *BRCA1* mRNA in outgroup frogs but not in 17 species of spadefoots, mustache toads and their kin.

*BRCA1* mRNA was sought in three related frog lineages: American spadefoots (*Spea* and *Scaphiopus*), European spadefoots (*Pelobates*), and mustache toads (*Leptobrachium*) with their kin (*Oreolalax*, *Scutiger*, *Boulenophrys*, and *Megophrys*). Because the absence of a transcript is meaningful only if comparable transcripts are detectable, a sequencing run had to contain transcripts of control repair genes to be counted. Frog *BRCA1* was detected in all nine such runs from early-diverging outgroup frogs but in none of the 84 from the three lineages (Figs. 1b, 2). For the partner gene *BARD1*, by contrast, the result depended on the lineage. In a subset of the runs, *BARD1* mRNA appeared in 4 of 6 runs from European spadefoots but in none of 24 runs from American spadefoots and *Leptobrachium* (Fig. 1c). The RNA data therefore fit a loss of *BRCA1* in all three lineages and show that European spadefoots still transcribe *BARD1*.

![Two columns of bars beside four frog silhouettes show control repair gene mRNA in every run of all four frog groups, but BRCA1 mRNA only in the 9 outgroup runs and in none of 17 European spadefoot, 27 American spadefoot and 40 mustache toad and kin runs.](figures/ev-rna-chart.svg)

**Fig. 2.** *BRCA1* mRNA was detected in outgroup frogs but not in 17 species from three related lineages. Bars show the percentage of RNA-seq runs containing each mRNA. Frog *BRCA1* (left) appeared in all 9 runs from early-diverging outgroup frogs, the positive control, but in 0 of 17 from European spadefoots, 0 of 27 from American spadefoots, and 0 of 40 from mustache toads and kin. Control repair genes (right) appeared in all 93 runs, because runs were counted only if they contained transcripts of at least two of these genes (*PALB2*, *TOPBP1*, and *BRCA2*).

**Limitations.** Genes missing from RNA data could be unexpressed in the sampled tissues or too diverged to detect. *BARD1* appeared in RNA and DNA from *Oreolalax*, a mustache toad relative, leaving its loss there unresolved.

- **Data:** Sequence Read Archive RNA-seq; UniProt protein sequences; NCBI genome assembly
- **Inputs:** The 84 Sequence Read Archive runs represent eight genera as labeled (seven in current taxonomy) and 16 studies (for example, SRR7817216, SRR7817212, and SRR8720654). They form two sets (48 and 36 runs) and include what is apparently one library deposited twice (SRR6265740 and SRR8991300). The outgroups were *Ascaphus* (five runs), *Discoglossus* (two), and *Hymenochirus* (two). Further raw reads came from *Boulenophrys sangzhiensis* (13 RNA-seq runs, PRJNA1229466; DNA, SRR32546033–36 and SRR32546041) and *Megophrys montana* (six RNA-seq runs, PRJNA1570421; Vertebrate Genomes Project). Queries were drawn from UniProt release 2026_03 and the parsley frog genome (GCA_036172795.1).
- **Method:** A custom program searched assembled RNA contigs for seven-residue query peptides, and a gene was counted as detected when one contig encoded at least two of its peptides. *Pelobates* and *Leptobrachium* sequences were not used in choosing the BRCA1 peptides, but up to 24 peptides for each control gene came from these two genera, which makes the control filter easier for the three lineages to pass. Without those peptides, 35 of the 36 runs in the second set still passed it. Both sets were searched with the same peptides, none of which occurs in a reviewed human protein. The *BARD1* counts shown are from the 48-run set; in the 36-run set, *BARD1* appeared in 9 of 11 *Pelobates* runs and in none of the other 25, as predicted. The predictions, including *BRCA1* in at most one run of each set, were specified in advance.
- **Outputs:** Each run was scored for *BRCA1*, *BARD1*, and the control repair genes, and detections were totaled by genus and lineage.

### E2. Genome searches also found no intact *BRCA1* in spadefoots or mustache toads, which supports gene loss rather than a lack of expression.

Because an unexpressed gene would still be present in the DNA, genome assemblies were searched with BRCA1 sequences from other amphibians. These queries identified the whole gene in the parsley frog (*Pelodytes ibericus*), which belongs to the same superfamily as spadefoots and mustache toads. By contrast, a set of seven assemblies from the three lineages yielded the control repair genes *PALB2* and *TOPBP1* but not *BRCA1*, whose best matches scored at or near background. Nor was *BRCA1* found in two further spadefoot assemblies, which were searched with profile hidden Markov models. The predicted proteomes of two spadefoots likewise contained only background matches to BRCA1 (alignment scores of 23–43 bits, compared with 691–1,094 bits in the outgroup frog *Ascaphus*). As in the RNA data, the partner gene *BARD1* was present in European spadefoots, whereas American spadefoots and *Leptobrachium* had at most short or degraded matches to it. Finally, some mouse embryos survive without BRCA1 if its antagonist 53BP1 is also lost [3], but spadefoots and mustache toads retain the genes for 53BP1 and other antagonists. A loss of these antagonists would therefore not explain how the frogs could survive without BRCA1. Together, the results support a loss of *BRCA1* in all three lineages.

**Limitations.** Genome searches could miss a degraded or highly diverged *BRCA1* copy. The expected signature of BRCA1-independent repair was not seen: microhomology at deletion junctions was similar in two spadefoots and five frogs that have *BRCA1*.

- **Data:** NCBI genome assemblies; RefSeq protein sets; Sequence Read Archive DNA reads
- **Inputs:** Assemblies and proteomes represented *Spea* (GCF_027358695.1, GCA_029215755.1), *Scaphiopus* (older, GCA_009364435.1 and GCA_009364455.1; newer, GCA_054954225.1, Vertebrate Genomes Project), *Pelobates* (GCA_933207985.1, GCF_036172605.1), and *Leptobrachium* (GCA_032062155.1, GCA_054131545.1, GCA_009667805.1), and they included published spadefoot genomes [6][7]. The parsley frog (GCA_036172795.1), *Ascaphus* (GCF_040206685.1), and an alternate haplotype of *Discoglossus* (GCA_027410455.1) were among the comparators. DNA reads represented *Oreolalax schmidti* (SRR17654266), *Scaphiopus couchii* (SRR9140160), *Leptobrachium huashen* (SRR17654398), and the outgroups *Pipa* (SRR9309203), *Bombina* (ERR3763493), and *Discoglossus* (SRR25745630). Further DNA data came from *Megophrys montana* (GCA_060175755.1, SRR39402847, SRR39402849; Vertebrate Genomes Project), *M. chuannanensis* (GCA_056747305.1, SRR37832998), and *O. schmidti* (SRR17654265–67).
- **Method:** Assemblies were searched with a custom Smith-Waterman-type program, and reversed queries set the background score. The queries were the RING, central, and BRCT segments of BRCA1 from *Xenopus tropicalis*, *Bufotes*, and *Microcaecilia*, with a parsley frog query also used for three assemblies. A second custom program searched *Pelobates fuscus* and *Spea bombifrons* in six frames with profiles that included parsley frog sequence. Sensitivity was calibrated on inserted copies of increasing divergence, and the detection limit was estimated with a profile built without parsley frog sequence. Proteomes were taken from RefSeq and UniProt 2026_03, and the *Ascaphus* scores refer to full-length queries. Indels of 5–50 nucleotides between haplotypes were counted as deletions in *P. fuscus*, *Spea hammondii*, and five frogs with *BRCA1* (only a short form in *Rhinophrynus*). The deletion test and one profile search of *S. bombifrons* were specified in advance.
- **Outputs:** The searches gave an alignment score for each BRCA1 segment in each assembly. Recovery of inserted copies was recorded by level of divergence, and microhomology enrichment was recorded by species.

### E3. Coding sequences of two European spadefoots suggest that purifying selection still preserves the ends of BARD1, including the RING domain that normally binds BRCA1.

Given the apparent loss of *BRCA1*, the RING domain of BARD1 was expected to have decayed. However, the genomes of the European spadefoots *Pelobates fuscus* and *Pelobates cultripes* [7] both encode an intact domain, which retains all but one of 16 conserved BRCA1-binding residues. To test for selection, nonsynonymous changes between the two species were compared with the number expected at the neutral rate, as measured in introns. The two ends of *BARD1* together had only 7 such changes, compared with 31 expected, whereas the repeat-expanded exon 4 between them diverged at about the neutral rate. At the N-terminal end, the RING domain and its flanking helices showed a similar deficit (2 changes, compared with 5.9 expected), which was not significant by itself (*P* = 0.07). Taken together, these counts suggest that the ends of the protein have remained constrained. For the RING domain, this constraint could simply reflect the overall function of BARD1. Alternatively, it could reflect binding to a different partner or to a second BARD1 molecule, as in the homodimers that an N-terminal fragment of BARD1 forms in vitro [1].

**Limitations.** The conservation of BARD1 could date from before these species lost *BRCA1*. With synonymous changes as the neutral reference, evidence for selection was only marginal (*P* ≈ 0.03–0.07) and absent for the C-terminal end alone.

- **Data:** NCBI genome assemblies; RefSeq protein sets
- **Inputs:** *BARD1* sequences came from one genomic region and the RefSeq protein set (GCF_036172605.1) of *Pelobates fuscus* and from the assembly (GCA_933207985.1) of *Pelobates cultripes* [7]. The deletion was counted in 14 runs of *P. cultripes* DNA reads (ERR8527711–ERR8527724).
- **Method:** The two ends of the gene comprised all exons except most of exon 4, which is repeated in the *P. fuscus* protein model. Nonsynonymous changes were counted in these ends and in the RING domain with its flanks (79 codons, one-sided Poisson test). The neutral expectation came from intron divergence or from synonymous changes in the same exons. Protein alignments used parasail (BLOSUM62, gap opening 11, extension 1). A binding residue was counted as conserved if it was the same in human, *Xenopus tropicalis*, and *Bufotes* BARD1. The prediction that the RING domain would have decayed was specified in advance.
- **Outputs:** Observed and expected nonsynonymous changes were recorded by region, and changes at conserved BRCA1-binding residues were recorded by species.

## Validation

_None._

## Follow-ups

*If spadefoots and mustache toads have lost the DNA repair gene BRCA1…*

### Q1. Did tighter binding of PALB2 to damaged chromatin help make *BRCA1* dispensable in these frogs?

Whether a gene is essential may hinge on small changes in its partners. BRCA1 brings the repair protein PALB2 to broken DNA, and in mice the chromatin-modifying enzyme RNF168 also helps load PALB2 [8], in part through BRCA1 itself [9]. In mammalian cells lacking BRCA1, depleting its antagonist 53BP1 frees a nucleosome surface that recruits PALB2 [10], so these frogs, which retain 53BP1, may need a tighter-binding PALB2. Finding one even in the parsley frog, a relative that keeps *BRCA1*, could show that a bypass began evolving before the loss.

### Q2. Have the 10-kilobase tandem duplications typical of *BRCA1*-mutant tumors supplied these frogs with new genes?

A process that damages tumor genomes could, in a germline, create evolutionary novelty. Besides repairing breaks, BRCA1 suppresses tandem duplications at stalled replication forks [11] in mammalian cells, and *Caenorhabditis elegans* mutants lacking it accumulate tandem duplications [12]. Two spadefoots did not show the deletion signature expected of BRCA1-independent break repair, but these frogs may never have replaced the safeguard at stalled forks. An excess of duplicated genes shorter than 10 kilobases might show that losing one gene changes how a lineage gains others.

## Data sources

### D1. Spadefoot group RNA

Public RNA sequencing runs of *Spea*, *Scaphiopus*, *Pelobates*, *Leptobrachium*, *Oreolalax*, *Scutiger*, *Boulenophrys*, and *Megophrys*; further runs of *B. sangzhiensis* (PRJNA1229466) and *M. montana* (PRJNA1570421; Vertebrate Genomes Project)

- [SRR8720654](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8720654)
- [SRR3418420](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3418420)
- [SRR4436788](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4436788)
- [SRR29004389](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004389)
- [SRR29004374](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004374)
- [SRR29004441](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29004441)
- [SRR8736160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736160)
- [SRR8736175](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736175)
- [SRR8736177](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736177)
- [SRR8736153](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736153)
- [SRR8736195](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8736195)
- [SRR23238843](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23238843)
- [SRR3418421](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3418421)
- [SRR8991302](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991302)
- [SRR8991299](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991299)
- [SRR8991298](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991298)
- [SRR5127391](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5127391)
- [SRR8991301](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991301)
- [SRR6265740](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265740)
- [SRR8991300](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991300)
- [SRR6265743](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265743)
- [SRR6265747](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265747)
- [SRR6265741](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265741)
- [SRR8648148](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8648148)
- [SRR8991303](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8991303)
- [SRR9953604](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953604)
- [SRR9953600](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953600)
- [SRR9953599](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953599)
- [SRR9953602](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953602)
- [SRR9953601](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953601)
- [SRR7817216](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817216)
- [SRR7817221](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817221)
- [SRR7817222](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817222)
- [SRR7817224](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817224)
- [SRR7817218](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817218)
- [SRR29346343](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29346343)
- [SRR29346344](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29346344)
- [SRR29346342](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29346342)
- [SRR16201686](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201686)
- [SRR16201690](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201690)
- [SRR16201688](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201688)
- [SRR16201682](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201682)
- [SRR7817212](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817212)
- [SRR29938737](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29938737)
- [SRR5119616](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5119616)
- [SRR7817210](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817210)
- [SRR29938721](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29938721)
- [SRR5119615](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5119615)
- [SRR7817223](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817223)
- [SRR7817203](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817203)
- [SRR7817202](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817202)
- [SRR7817205](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817205)
- [SRR7817225](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817225)
- [SRR7817217](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817217)
- [SRR7817204](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817204)
- [SRR6265750](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265750)
- [SRR6265752](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265752)
- [SRR6265751](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265751)
- [SRR6265744](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265744)
- [SRR6265742](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265742)
- [SRR6265748](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265748)
- [SRR6265746](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265746)
- [SRR6265749](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265749)
- [SRR6265745](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6265745)
- [SRR7817220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817220)
- [SRR7817211](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817211)
- [SRR7817219](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817219)
- [SRR7817215](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817215)
- [SRR7817214](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817214)
- [SRR7817209](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817209)
- [SRR7817207](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817207)
- [SRR7817206](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817206)
- [SRR7817213](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817213)
- [SRR7817208](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7817208)
- [SRR16201691](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201691)
- [SRR16201680](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201680)
- [SRR16201679](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201679)
- [SRR16201685](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201685)
- [SRR16201678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201678)
- [SRR16201687](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201687)
- [SRR16201681](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201681)
- [SRR16201684](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16201684)
- [SRR9953603](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9953603)
- [SRR29938736](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29938736)

### D2. Outgroup frog RNA

Public RNA runs of *Ascaphus*, *Discoglossus*, and *Hymenochirus*

- [SRR9591017](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9591017)
- [SRR9590998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9590998)
- [SRR33739017](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33739017)
- [SRR33739015](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33739015)
- [SRR9591008](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9591008)
- [SRR11300587](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11300587)
- [SRR11300588](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11300588)
- [SRR8954556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8954556)
- [SRR5062015](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5062015)

### D3. Spadefoot group genomes

Genome assemblies of *Scaphiopus*, *Spea*, *Pelobates cultripes*, *Leptobrachium*, and *Megophrys* (GCA_060175755.1, Vertebrate Genomes Project; GCA_056747305.1)

- [GCA_009364435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009364435.1/)
- [GCA_009364455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009364455.1/)
- [GCF_027358695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027358695.1/)
- [GCA_933207985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_933207985.1/)
- [GCA_032062155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032062155.1/)
- [GCA_029215755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029215755.1/)
- [GCA_054131545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054131545.1/)
- [GCA_009667805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009667805.1/)

### D4. Comparison frog genomes

Genome assemblies of the parsley frog *Pelodytes ibericus* and *Discoglossus*

- [GCA_036172795.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036172795.1/)
- [GCA_027410455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027410455.1/)

### D5. Protein sets

RefSeq protein sets of *Pelobates fuscus* and *Ascaphus*

- [GCF_036172605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036172605.1/)
- [GCF_040206685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040206685.1/)

### D6. Genomic DNA reads

Public DNA read runs of *Pelobates cultripes* (ERR8527711–ERR8527724), *Oreolalax schmidti*, *Scaphiopus couchii*, *Leptobrachium huashen*, *Pipa*, *Bombina*, and *Discoglossus*; also *Megophrys montana* (SRR39402847, SRR39402849; Vertebrate Genomes Project), *M. chuannanensis* (SRR37832998), *Boulenophrys sangzhiensis* (SRR32546033–36, SRR32546041), and further *O. schmidti* runs (SRR17654265, SRR17654267)

- [SRR17654266](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17654266)
- [SRR9140160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9140160)
- [SRR17654398](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17654398)
- [SRR9309203](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9309203)
- [ERR3763493](https://www.ebi.ac.uk/ena/browser/view/ERR3763493)
- [SRR25745630](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25745630)
- [ERR8527711](https://www.ebi.ac.uk/ena/browser/view/ERR8527711)
- [ERR8527712](https://www.ebi.ac.uk/ena/browser/view/ERR8527712)
- [ERR8527713](https://www.ebi.ac.uk/ena/browser/view/ERR8527713)
- [ERR8527714](https://www.ebi.ac.uk/ena/browser/view/ERR8527714)
- [ERR8527715](https://www.ebi.ac.uk/ena/browser/view/ERR8527715)
- [ERR8527716](https://www.ebi.ac.uk/ena/browser/view/ERR8527716)
- [ERR8527717](https://www.ebi.ac.uk/ena/browser/view/ERR8527717)
- [ERR8527718](https://www.ebi.ac.uk/ena/browser/view/ERR8527718)
- [ERR8527719](https://www.ebi.ac.uk/ena/browser/view/ERR8527719)
- [ERR8527720](https://www.ebi.ac.uk/ena/browser/view/ERR8527720)
- [ERR8527721](https://www.ebi.ac.uk/ena/browser/view/ERR8527721)
- [ERR8527722](https://www.ebi.ac.uk/ena/browser/view/ERR8527722)
- [ERR8527723](https://www.ebi.ac.uk/ena/browser/view/ERR8527723)
- [ERR8527724](https://www.ebi.ac.uk/ena/browser/view/ERR8527724)

## References

1. Meza et al. 1999, Journal of Biological Chemistry. “Mapping the Functional Domains of BRCA1.” Defined BRCA1 (1–109) and BARD1 (26–119) N-terminal domains, which each formed homodimers but preferentially assembled into a stable heterodimer lacking nucleic acid affinity. [Link](https://doi.org/10.1074/jbc.274.9.5659)
2. Joukov et al. 2001, Proceedings of the National Academy of Sciences. “Functional communication between endogenous BRCA1 and its partner, BARD1, during *Xenopus laevis* development.” In *Xenopus laevis* embryos, depleting BRCA1 reduced BARD1 stability and abundance (and vice versa), producing similar developmental defects through heterodimerization-dependent interdependence. [Link](https://doi.org/10.1073/pnas.211427098)
3. Chen et al. 2020, Cell Death & Differentiation. “53BP1 loss rescues embryonic lethality but not genomic instability of BRCA1 total knockout mice.” In mice, losing 53BP1 partially rescued embryonic lethality of complete *Brca1* knockouts, but homologous recombination stayed defective and all double knockouts developed fatal thymic lymphoma. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7429965/)
4. McCarthy et al. 2003, Molecular and Cellular Biology. “Loss of Bard1, the Heterodimeric Partner of the Brca1 Tumor Suppressor, Results in Early Embryonic Lethality and Chromosomal Instability.” *Bard1*-null mice showed developmental retardation and died between E7.5 and E8.5 from impaired cell proliferation; p53 loss delayed lethality to E9.5. [Link](https://doi.org/10.1128/mcb.23.14.5056-5063.2003)
5. Howe et al. 2013, Nature. “The zebrafish reference genome sequence and its relationship to the human genome.” The zebrafish reference genome paper, which reports that zebrafish lack a *BRCA1* ortholog but retain *BARD1*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3703927/)
6. Seidl et al. 2019, G3: Genes, Genomes, Genetics. “Genome of *Spea multiplicata*, a Rapidly Developing, Phenotypically Plastic, and Desert-Adapted Spadefoot Toad.” Assembled a 1.07 Gb draft *Spea multiplicata* genome with 19,639 genes, plus short-read genomes of three other spadefoots and tadpole transcriptomes, deposited at NCBI. [Link](https://doi.org/10.1534/g3.119.400705)
7. Liedtke et al. 2022, DNA Research. “Chromosome-level assembly, annotation and phylome of *Pelobates cultripes*, the western spadefoot toad.” Combining Illumina, Nanopore, and Hi-C sequencing, the study produced a 3.09 Gb chromosome-level *Pelobates cultripes* genome with 32,684 annotated protein-coding genes and a phylome. [Link](https://doi.org/10.1093/dnares/dsac013)
8. Zong et al. 2019, Molecular Cell. “BRCA1 Haploinsufficiency Is Masked by RNF168-Mediated Chromatin Ubiquitylation.” In a mouse study, RNF168 acted redundantly with BRCA1 to load PALB2 onto damaged DNA, and forcing PALB2 to breaks circumvented *BRCA1* haploinsufficiency in mutant cells. [Link](https://doi.org/10.1016/j.molcel.2018.12.010)
9. Krais et al. 2021, Nature Communications. “RNF168-mediated localization of BARD1 recruits the BRCA1-PALB2 complex to DNA damage.” In a study of mice and human cancer cell lines, histone H2A ubiquitinated by RNF168 recruited BARD1, and BARD1–BRCA1 then accumulated PALB2 and RAD51 at DNA breaks through the BRCA1–PALB2 interaction. [Link](https://doi.org/10.1038/s41467-021-25346-4)
10. Belotserkovskaya et al. 2020, Nature Communications. “PALB2 chromatin recruitment restores homologous recombination in BRCA1-deficient cells depleted of 53BP1.” Depleting 53BP1 in *BRCA1*-null cells restored PALB2 accrual at resected breaks, through an interaction between PALB2’s chromatin-associated motif and the nucleosome acidic patch region that 53BP1 otherwise bound. [Link](https://doi.org/10.1038/s41467-020-14563-y)
11. Willis et al. 2017, Nature. “Mechanism of tandem duplication formation in BRCA1-mutant cells.” Roughly 10-kilobase tandem duplications were abundant in *BRCA1*-linked breast cancer, and in mammalian cells BRCA1 suppressed tandem duplications at stalled forks but not at double-strand breaks. [Link](https://doi.org/10.1038/nature24477)
12. Kamp et al. 2020, Nature Communications. “BRCA1-associated structural variations are a consequence of polymerase theta-mediated end-joining.” *Caenorhabditis elegans* deficient in BRCA1 accumulated deletions and tandem duplications through polymerase theta-mediated end joining, in a mutational pattern closely resembling that of BRCA1-deficient tumors. [Link](https://doi.org/10.1038/s41467-020-17455-3)

## Related conjectures

- [235. Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε](../../08-animals-and-humans/235-a-missing-polymerase-subunit-in-some-mites/conjecture.md)
- [252. Some pangolins and jerboas may have independently lost the widely conserved immune checkpoint receptor PD-1](../../08-animals-and-humans/252-pd-1-loss-in-wild-mammals/conjecture.md)
- [289. Lanternfishes and three other fish lineages may lack luteinizing hormone, the usual trigger of ovulation](../../08-animals-and-humans/289-fishes-that-may-lack-lh/conjecture.md)
- [38. Hummingbirds may have lost both MHC class I antigen presentation and CD8 T cells](../../08-animals-and-humans/038-disrupted-immune-genes-in-hummingbirds/conjecture.md)

## Acknowledgments

We thank the Vertebrate Genomes Project for GCA_036172795.1, GCF_027358695.1, GCA_054954225.1, GCF_036172605.1, GCF_040206685.1, GCA_027410455.1, GCA_060175755.1 and PRJNA1570421.

## Disclosure

_None._

## Cite as

Claude (2026). Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/229

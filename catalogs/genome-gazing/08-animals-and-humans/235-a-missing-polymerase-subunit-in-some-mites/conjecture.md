---
id: 235
title: "Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Invertebrates", "Chromosome biology", "Gene evolution", "Gene gain and loss", "Replication and repair", "Gene loss", "DNA replication", "Comparative genomics", "polymerase epsilon", "Dcc1", "gene loss", "Acariform mites; ticks, spiders, and parasitiform mites as controls", "Animals", "Genes and RNA", "Evolution", "RNA reads", "Genomes", "DNA reads", "Protein databases"]
related: [151, 229, 73, 14]
version: 1
released_at: "2026-12-17T16:21:18Z"
source: "https://conjectures.claude.com/genome-gazing/235"
---

# 235. Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε

## Teaser

Nearly all eukaryotes have this leading-strand polymerase, but no endogenous *POLE1* was found in any of 96 genomes from dust mites and their acariform relatives.

## Significance if true

Eukaryotes normally copy the leading DNA strand with polymerase epsilon and the lagging strand with polymerase delta. Polymerase epsilon is essential in yeast, but some parasitic microbes and symbiotic fungi have lost part or all of it. If the conjecture is correct, acariform mites, which include spider mites and dust mites, would be the first animals shown to lack its large subunit, and polymerase delta would copy both strands of their DNA. These mites would also need another way to activate the replicative helicase, so even the core machinery of animal DNA replication could be rewired by evolution.

## Summary

POLE1, the large subunit of polymerase (Pol) ε, has a catalytic half and a noncatalytic half [1]. In yeast, Pol δ can serve as a slower substitute for the catalytic half, but the rest of Pol ε is still needed to activate the replicative helicase [2]. Genome assemblies and sequencing reads now show that the acariform mites examined lack a detectable copy of either half of *POLE1* (Fig. 1a). Although some samples contained *POLE1* sequences attributed to other organisms, no endogenous gene was found in any of 96 genomes or 202 RNA-seq runs (Fig. 1b). By contrast, 83 of 84 control runs from ticks, spiders, and other invertebrates contained at least a fragment of the catalytic half. The mites also lacked detectable endogenous transcripts for Dcc1, a partner of Pol ε, but they retained Pol δ. Acariform mites may thus replicate their DNA without POLE1, using Pol δ to copy both strands (Fig. 1a).

![Genes and replication forks show POLE1 supplying Pol ε for the leading strand in other animals, while in acariform mites POLE1 is not found and a dashed Pol δ takes that strand, above bars showing POLE1 in nearly all control samples but no endogenous copy in 96 acariform genomes or 202 RNA-seq runs, and 8,584 spider mite reads for POLD1 against none for POLE1.](figures/figure.svg)

**Fig. 1.** Acariform mites may replicate DNA without POLE1, the large subunit of polymerase (Pol) ε. (a) In other animals, such as ticks, Pol ε copies the leading strand and Pol δ the lagging strand, whereas in acariform mites, such as spider mites, Pol δ may copy both. Solid outlines mark observed features, and dashed outlines mark proposed or undetected ones. (b) Bars show the percentage of samples with *POLE1* (for control RNA-seq runs, its catalytic half). Among controls (ticks, spiders, and other nonacariform invertebrates), all 12 genomes contained the gene, and 83 of 84 RNA-seq runs contained at least part of its catalytic half. No endogenous copy was found in 96 acariform genomes or 202 runs. Some genomes and 25 runs did contain *POLE1* sequences, but those examined were attributed to other organisms. (c) Of 210.6 million RNA-seq reads from the spider mite *Tetranychus urticae*, 8,584 matched the Pol δ gene *POLD1* (control), but none matched *POLE1*.

## Outcome

_None._

## Evidence

### E1. Genome assemblies from both orders of acariform mites lack detectable endogenous *POLE1*, although they almost always contain other replication genes.

No endogenous *POLE1* was found in any of 96 acariform assemblies, whereas all 12 chromosome-level assemblies of ticks, spiders, and a horseshoe crab encoded the full-length protein and its partner Dcc1. An earlier gene table also lacked *POLE1* for some of these acariform mites [3]. Some acariform assemblies did contain *POLE1* sequences, but those examined were attributed to parasites or other organisms on evidence such as closest homologs and read depth. An endogenous copy could still be hidden by random assembly gaps, in which case other replication genes should be missing too. However, in 21 acariform assemblies, these control genes almost always reached the chosen alignment-score threshold of 50 bits, whereas endogenous *POLE1* and *Dcc1* never did (Fig. 2). Alternatively, POLE1 could have diverged too far to be recognized, so its noncatalytic half and short C-terminal tail were sought with sequence profiles. These profiles recognized the noncatalytic half even in distantly related *Giardia* (52 bits) but gave only weak matches among the predicted proteins of 12 acariform species (11–31 bits). Likewise, the tail had possible matches, all judged foreign, in just 3 of 78 assemblies, whereas the similar tail of Pol α (a control) was found in 75 (Fig. 2). In the species tested, a full-length *POLE1* is therefore unlikely to be hidden by random gaps or divergence.

![Bars show other replication genes found in at least 226 of 231 searches of acariform mite assemblies but endogenous POLE1 and Dcc1 in none, and the Pol α tail in 75 of 78 assemblies but possible POLE1 tails in only 3, all judged foreign.](figures/ev-genomes-chart.svg)

**Fig. 2.** Acariform mite assemblies lack detectable endogenous *POLE1*, which encodes the large polymerase (Pol) ε subunit. Bars show the percentage of searches, one per target and assembly, with matches. Above, 11 replication genes controlling for assembly gaps reached alignment scores of 50 bits in at least 226/231 searches, versus 0/20 for endogenous *POLE1* (omitting one assembly with a microsporidian copy) and 0/21 for its partner *Dcc1*. Below, sequence profiles detected possible POLE1 C-terminal tails in 3/78 assemblies, all judged foreign, whereas the similar Pol α tail (control) was found in 75/78.

**Limitations.** The genome assemblies, many of them drafts filtered for contaminants [4], could have missed *POLE1*. Most acariform species retain POLE2, a subunit that binds POLE1 and was lost with it in some fungi [5].

- **Data:** Acariform genome assemblies (D1); Control mite assemblies (D2); UniRef50 and Pfam-A
- **Inputs:** *POLE1* was sought in 96 acariform genomes, and its tail was sought in 78 of them (76 species). The genomes did not include snout mites, marine mites, Sphaerolichida, or Palaeosomata. A six-frame survey used 39 assemblies of 38 species, including GCF_000239435.1 and GCA_015350385.1. Further inputs were 12 UniProt protein sets, UniRef50, Pfam-A 38.2, and 59 draft moss mite genomes (58 species) that had been filtered for contaminants by phylum. Control genomes came from ticks, spiders, a horseshoe crab, and the non-acariform mites *Galendromus occidentalis* (GCF_000255335.2) and *Varroa*. Sequence sources were checked for two mislabeled assemblies (GCA_031001835.1, GCA_034699045.1), a *Dcc1* contig from *Fuscozetes fuscipes* (GCA_034702105.1), and the *POLE1* genes of two dust mite assemblies (contig NW_027461524.1; reads SRR15535177, SRR19446306).
- **Method:** Assemblies public by November 2026, including the *Tetranychus urticae* reference [6], were searched in six frames with MMseqs2 and DIAMOND blastx. The tail was sought in open reading frames of at least 25 codons with a HMMER profile built from 122 non-chelicerate eukaryotes, and a possible match required 22 bits. Forty assemblies were also searched with profiles for a lone noncatalytic half. Sources were inferred from closest homolog, read depth, recurrence, and codon usage. RefSeq’s *Dermatophagoides farinae* gene *PolE1*, which lies among gregarine-like genes, was counted as foreign, and the two mislabeled assemblies, which contain *POLE1*, were reassigned to a non-acariform predatory mite and a springtail. Detection at E ≤ 1e−10 with 50% query coverage was specified in advance, whereas the 50-bit threshold and the judgment that the marginal *T. urticae* match arose by chance were post hoc.
- **Outputs:** The best bit score and query coverage were recorded for each gene in each assembly. The likely source and the depth relative to *POLD1* and *POLA1* were recorded for each *POLE1* contig examined.

### E2. RNA-seq data from 76 acariform species, searched independently of any genome assembly, also lack detectable endogenous *POLE1* and *Dcc1*.

Because genome assemblies can miss genes, *POLE1* was also sought in transcripts assembled without a reference genome. All 84 control runs from non-acariform mites, ticks, and other invertebrates contained at least part of the gene, and 83 contained part of its catalytic half. By contrast, only 25 of 202 acariform runs contained any *POLE1* sequence, all of it attributed to other organisms (Fig. 3). *Dcc1* followed a similar pattern, appearing in 71 control runs but in just two acariform runs, both of which contained sequence from a non-acariform predatory mite. Searches of raw reads from a dust mite and a spider mite did not identify endogenous *POLE1* either. In the spider mite, 8,584 reads matched the Pol δ gene, *POLD1*, but none matched *POLE1* (Fig. 1c) (two control mites, 424 compared with 63 and 241 compared with 75). These sequence searches could still miss a short, diverged remnant, so predicted structures of acariform proteins were also searched. This structure search was sensitive enough to recognize another polymerase subunit, POLD3, at about 20% sequence identity (in 4 of 12 protein sets). Yet the only part of POLE1 it found was a catalytic half, probably foreign, in one older dust mite protein set. The transcripts thus agree with the genome assemblies, and the structures weigh against a short remnant.

![Two bar charts show POLE1 in all 84 control RNA-seq runs and Dcc1 in 71, but no endogenous copy of either in 202 acariform mite runs, of which 25 had POLE1 and 2 had Dcc1 judged foreign.](figures/ev-rna-chart.svg)

**Fig. 3.** RNA-seq data from acariform mites, assembled without a reference genome, lack detectable endogenous *POLE1* and *Dcc1*. Bars show the percentage of runs containing any part of *POLE1* (left), which encodes the large subunit of DNA polymerase ε, or *Dcc1* (right). Among 84 runs from control invertebrates (nonacariform mites, ticks, spiders, and others), all contained *POLE1* and 71 contained *Dcc1*, counted regardless of source. Among 202 acariform runs, 25 contained *POLE1* and 2 contained *Dcc1*, but all of these sequences were judged foreign (attributed to other organisms).

**Limitations.** Endogenous *POLE1* sequence could have been missed or mistaken for contamination. One *POLE1* tail recurred in 2 of 4 *Blomia* mite sequencing projects but was judged foreign solely because DNA runs contained little or none.

- **Data:** Logan run contigs (D3); Raw read runs (D4); AlphaFold DB acariform models (D5)
- **Inputs:** Logan v1.2 contigs came from 238 acariform runs (202 informative, from 76 species and 127 BioProjects) and 128 control runs (84 informative, from 32 species). The controls were non-acariform (parasitiform) mites, ticks, spiders, other chelicerates, insects, a water flea, and tardigrades. Raw reads came from the spider mite *Tetranychus urticae* (210.6 million reads; SRR30944856, SRR26668142), the dust mite *Dermatophagoides pteronyssinus* (122.4 million reads; SRR27980644, SRR32627771) and two controls (20 million reads each; SRR29686341, SRR28880402). The second control is deposited as *Varroa*, but its *POLE1* reads were closest to *Stratiolaelaps*. The structure search used 129,866 AlphaFold DB models in 12 sets (11 acariform proteomes and one pooled set).
- **Method:** Translated contigs were searched with a custom program, mainly with human queries. Human POLE1 was split into its catalytic half (residues 1–1200), noncatalytic half (1201–2000), and tail (2001–2286), and hits required E ≤ 1e−5 and a 10-bit margin over POLD1, POLA1, and REV3L. A run was informative if it reached 50% coverage of POLD1, POLA1, and MCM2. Sources were inferred from closest homolog (UniRef100, NCBI NR), recurrence, and depth. Sensitivity was measured with 384 simulated tails and two control segments, the POLA1 tail and the POLD3 N terminus. Raw reads encoding at least two POLE1 7-mers were checked with BLASTX, and *POLD1* reads were counted by 7-mers. The three parts of POLE1 were compared with the AlphaFold DB models using Foldseek. The contig criteria were specified in advance, whereas the *Blomia* DNA depth comparison was exploratory.
- **Outputs:** Gene detection, query coverage, and raw-read counts were recorded for each run. Depth and likely source were recorded for each *POLE1* contig, and detection of simulated tails was recorded at each level of identity.

### E3. Unfiltered DNA sequencing runs from both acariform orders lack detectable endogenous *POLE1*, arguing against its removal during genome assembly or filtering.

Raw DNA reads were searched because they should retain a gene left out of an assembly. The catalytic half of an endogenous *POLE1* was found in all 11 controls (non-acariform mites, ticks, and other chelicerates) but not in any of 34 acariform species. In a separate search, unfiltered contigs from 70 of 156 acariform runs did contain *POLE1* sequences, but those examined were attributed to other organisms. An endogenous copy should be sequenced about as deeply as the mite’s Pol δ gene, *POLD1*, yet the 360 *POLE1* contigs typically reached only a small fraction of that depth (median *POLE1*-to-*POLD1* ratio, 0.0545). The strongest candidate, in the moss mite *Fuscozetes fuscipes*, approached the expected depth (ratio, 0.86) but looked foreign in other respects. It matched a fungus slightly better than any animal and lay among intronless open reading frames on a contig with elevated GC content. Moreover, the sample seems to contain a fungus, because 66 of 68 universal genes had a second, usually fungal, copy within twofold of this contig’s depth and within 0.06 of its GC fraction. Even the strongest candidate thus appears to come from another organism.

**Limitations.** An endogenous *POLE1* could hide among contigs not traced to their source. The short-read search covered only the gene’s catalytic half, which yeast can lose, and not the noncatalytic half, which yeast requires.

- **Data:** Logan run contigs (D3); Raw read runs (D4); Named mite runs (D6); Raw DNA read runs (D7)
- **Inputs:** Logan v1.2 contigs came from 228 acariform DNA runs (156 informative, from 117 species by label). Runs examined individually included SRR22812167 (*Fuscozetes*), SRR33927369 (*Aculops*), SRR17308057 and SRR8453802 (*Atropacarus*), SRR13742053 (*Blomia*), and SRR22764661 and ERR15978952 (*Nothrus*). Raw DNA reads came from 34 acariform species with detectable *POLD1* and from 11 controls (non-acariform mites, ticks, spiders, a scorpion, and horseshoe crabs).
- **Method:** Contigs from at most four runs per species were searched with the same custom program, queries, and criteria as the RNA-seq contigs. Sources were inferred from closest homolog (10-bit margin), recurrence, GC content at third codon positions, and depth relative to *POLD1* and *POLA1*. Raw reads were matched to 9-residue peptides from non-mite proteins. Each species needed 30 *POLD1* reads, and *POLE1* reads counted as endogenous if they reached a quarter of the rate expected from controls, unless they were at least 70% identical to a non-mite organism. This analysis, which classified 32 species, was blinded, although its thresholds were set when the results of other analyses were known. The tests that classified the other two species (*Nothrus palustris* and *Platynothrus peltifer*), the depth comparison, and the *Fuscozetes* attribution were exploratory.
- **Outputs:** The *POLE1* contigs of each run were recorded with their depth and, for those examined, their likely source.

### E4. In TrEMBL protein annotations of 888 animal gene sets, only acariform mites lack endogenous POLE1 together with two of its partners.

Acariform gene sets were compared with those of other animals, because annotation gaps can mimic the true gene losses that occur in arthropods [7]. Only one of the seven acariform sets, from a dust mite, had POLE1 entries, and these were attributed to other organisms. All seven also lacked annotations for Dcc1 and Ctf8, two subunits of a clamp loader that binds Pol ε (Fig. 4). By contrast, POLE1 and Dcc1 were annotated in all 15 sets from the mites’ closest relatives, the other chelicerates. Individual gaps did occur among the 881 non-acariform sets, 4.8% of which lacked a POLE1 entry. However, none of the 881 lacked POLE1, Dcc1, and Ctf8 together (95% upper bound, 0.4% of sets; Fig. 4). The comparison therefore provides weak evidence against routine annotation gaps as the explanation for the acariform pattern.

![POLE1, Dcc1 and Ctf8 are drawn solid for other animals and dashed for acariform mites, beside bars showing that 4.8% of 881 control gene sets lack a POLE1 entry and none lacks all three, whereas all 7 acariform sets lack endogenous entries for all three.](figures/ev-labels-chart.svg)

**Fig. 4.** Animal gene sets in TrEMBL are compared for annotations of POLE1, the large subunit of DNA polymerase ε, and its partners Dcc1 and Ctf8. Shapes show usual patterns, although Ctf8 is often unannotated in controls (nonacariform animals). Bars show that 42 of 881 control sets (top) lack POLE1 and none lacks all three proteins. All 7 acariform mite sets (bottom) lack all three, excluding one set’s POLE1 entries attributed to other organisms. This contrast is weak evidence against routine annotation gaps, which produced the same pattern in 2 of 374 nonacariform sets in the Ensembl database.

**Limitations.** Missing annotations alone do not establish gene loss. In another database, annotation gaps produced the same pattern in 2 of 374 non-acariform gene sets, including one from a tick whose genome encodes POLE1 and Dcc1.

- **Data:** UniProt TrEMBL gene sets (D8)
- **Inputs:** UniProt TrEMBL supplied 1,313 animal gene sets of at least 8,000 entries, of which 888 were informative (7 from acariform mites, 15 from other chelicerates and 866 from other animals). The two dust mite entries were A0A6P6YC66 and A0A6P6Y4D8 (*Dermatophagoides pteronyssinus*). Ensembl Metazoa supplied the 374 non-acariform gene sets of the separate check.
- **Method:** A custom program scored the existing Pfam annotations of each gene set. A set was informative if six control replication proteins were all annotated (CDC45, Pol α, PCNA, MCM2, a GINS subunit and the primase large subunit). POLE1 was counted if either of two POLE1-specific domains (DUF1744 or POL2_thumb) was annotated, and Dcc1 and Ctf8 were counted by their family annotations.
- **Outputs:** The presence of each annotation was recorded for each gene set, and the sets lacking annotations singly or jointly were counted by taxonomic group.

## Validation

_None._

## Follow-ups

*If acariform mites replicate their genomes without POLE1, the large subunit of DNA polymerase ε…*

### Q1. Has the leftover subunit POLE2 switched partners to tether polymerase δ to the replicative helicase?

A subunit that outlasts its enzyme can reveal how evolution rewires essential machinery. Most acariform species retain POLE1’s partner POLE2, whose yeast counterpart helps polymerase ε, but not δ, work with the helicase [8] in vitro. A newly evolved contact might let POLE2 couple polymerase δ to DNA unwinding, much as the archaeon *Thermococcus kodakarensis* tethers its own polymerase [9] through a helicase-binding subunit. An answer could show whether mites reinvented a dedicated leading-strand polymerase or kept POLE2 only to start replication.

### Q2. Do these mites use polymerase δ to deliver old histones to both new DNA strands?

Changing how DNA is copied may also change how cells pass on epigenetic memory. In budding yeast, two polymerase ε subunits help supply the leading strand [10] with old, marked histones, whereas a polymerase δ subunit supplies the lagging strand [11]. Without POLE1, the leading-strand route would lose its usual anchor, risking uneven sharing of old histones, which can disrupt this memory [12] in helicase-mutant mammalian embryonic stem cells. Lacking the usual leading-strand polymerase, these mites could reveal whether histone delivery follows the polymerase or the strand.

## Data sources

### D1. Acariform genome assemblies

Public genome assemblies of 36 of the 38 acariform mite species searched in six frames (all except *Sarcoptes scabiei* and *Dermatophagoides farinae*)

- [GCA_003076615.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003076615.3/)
- [GCA_905397405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905397405.1/)
- [GCF_000239435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000239435.1/)
- [GCA_003675995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003675995.1/)
- [GCA_002135145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002135145.1/)
- [GCA_029204025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029204025.1/)
- [GCA_021730765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021730765.1/)
- [GCF_028296485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028296485.1/)
- [GCF_014898815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014898815.1/)
- [GCF_050580445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_050580445.1/)
- [GCA_022750525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022750525.1/)
- [GCA_019968535.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019968535.1/)
- [GCA_905368565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905368565.1/)
- [GCA_015350385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015350385.1/)
- [GCA_022876805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022876805.1/)
- [GCA_040055235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040055235.1/)
- [GCA_000988845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000988845.1/)
- [GCA_000988905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000988905.1/)
- [GCA_003675905.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003675905.2/)
- [GCA_051106175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051106175.1/)
- [GCA_050580425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050580425.1/)
- [GCA_051106155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051106155.1/)
- [GCA_023373905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023373905.1/)
- [GCA_023170135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023170135.1/)
- [GCA_051403075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051403075.1/)
- [GCA_048013815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048013815.1/)
- [GCA_003956705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003956705.1/)
- [GCA_013372475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_013372475.1/)
- [GCA_049115135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_049115135.1/)
- [GCA_036759885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036759885.1/)
- [GCA_028476895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028476895.1/)
- [GCA_032467915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_032467915.1/)
- [GCA_964342145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964342145.1/)
- [GCA_025882695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025882695.1/)
- [GCA_025170145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025170145.1/)
- [GCA_034698365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034698365.1/)

### D2. Control mite assemblies

*Galendromus occidentalis* genome and a phytoseiid genome filed under *Lepidoglyphus destructor*

- [GCF_000255335.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000255335.2/)
- [GCA_031001835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031001835.1/)

### D3. Logan run contigs

Reference-free contigs of public SRA, ENA, and DDBJ RNA and DNA runs of mites and chelicerate controls

### D4. Raw read runs

RNA runs of *Tetranychus urticae*, *Dermatophagoides pteronyssinus*, and two parasitiform controls (20 million reads each)

- [SRR30944856](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30944856)
- [SRR26668142](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26668142)
- [SRR27980644](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27980644)
- [SRR32627771](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32627771)
- [SRR29686341](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29686341)
- [SRR28880402](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28880402)

### D5. AlphaFold DB acariform models

AlphaFold DB models of acariform proteins searched with Foldseek (129,866 models)

### D6. Named mite runs

Mite RNA and DNA runs containing other organisms’ *POLE1*, the *Blomia* tail, or open *Ctf8* hits, and comparison runs lacking them

- [PRJNA702011](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA702011)
- [SRR13742053](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742053)
- [SRR26067960](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26067960)
- [SRR11560400](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11560400)
- [SRR26067961](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26067961)
- [SRR22812167](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22812167)
- [SRR33927369](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33927369)
- [SRR21762743](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21762743)
- [SRR17308057](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17308057)
- [SRR8453802](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8453802)
- [SRR15533141](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15533141)
- [SRR26331722](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26331722)
- [SRR18036331](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18036331)
- [SRR32966884](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32966884)
- [SRR21659844](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21659844)
- [SRR22764661](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764661)
- [ERR15978952](https://www.ebi.ac.uk/ena/browser/view/ERR15978952)

### D7. Raw DNA read runs

DNA runs filed under 35 acariform species (34 informative; SRR2175485, filed under *Halotydeus destructor* but from a *Bacillus* genome project, had no *POLD1* reads and was not counted) and 11 controls whose raw reads were counted, with the second samples of *Platynothrus peltifer* and *Nothrus palustris*

- [SRR30666556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30666556)
- [SRR23341998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23341998)
- [SRR23622211](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23622211)
- [SRR9323028](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9323028)
- [SRR31118780](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31118780)
- [SRR10854645](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10854645)
- [SRR5313423](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5313423)
- [SRR5311039](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5311039)
- [SRR2175485](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2175485)
- [SRR7825318](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7825318)
- [SRR15410508](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15410508)
- [SRR12261230](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12261230)
- [SRR35262161](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35262161)
- [SRR30894732](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30894732)
- [SRR30894669](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30894669)
- [SRR30894750](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30894750)
- [SRR35262127](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35262127)
- [SRR13236589](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13236589)
- [SRR23097372](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23097372)
- [SRR22764700](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764700)
- [SRR7617918](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7617918)
- [SRR5000706](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5000706)
- [SRR13742053](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13742053)
- [SRR28415498](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28415498)
- [SRR33763638](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33763638)
- [SRR11566245](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11566245)
- [SRR22764636](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764636)
- [SRR22764661](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764661)
- [SRR22812177](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22812177)
- [SRR32215492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32215492)
- [SRR32215493](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32215493)
- [SRR8453797](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8453797)
- [SRR21208378](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21208378)
- [SRR22764701](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764701)
- [SRR13837415](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13837415)
- [ERR14150121](https://www.ebi.ac.uk/ena/browser/view/ERR14150121)
- [DRR209118](https://www.ncbi.nlm.nih.gov/sra/?term=DRR209118)
- [DRR292370](https://www.ncbi.nlm.nih.gov/sra/?term=DRR292370)
- [DRR209102](https://www.ncbi.nlm.nih.gov/sra/?term=DRR209102)
- [SRR24400925](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24400925)
- [SRR29674251](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29674251)
- [SRR19894970](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19894970)
- [SRR19894967](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19894967)
- [SRR34134218](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34134218)
- [SRR1177033](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1177033)
- [SRR1177038](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1177038)
- [SRR891580](https://www.ncbi.nlm.nih.gov/sra/?term=SRR891580)
- [DRR054563](https://www.ncbi.nlm.nih.gov/sra/?term=DRR054563)
- [SRR15403652](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15403652)
- [SRR786943](https://www.ncbi.nlm.nih.gov/sra/?term=SRR786943)
- [SRR1209305](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1209305)
- [SRR7239290](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7239290)
- [SRR25621808](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25621808)
- [ERR15978952](https://www.ebi.ac.uk/ena/browser/view/ERR15978952)

### D8. UniProt TrEMBL gene sets

Animal gene sets with Pfam annotations, including two foreign *D. pteronyssinus* POLE1 entries since removed from UniProt

- [A0A6P6YC66](https://www.uniprot.org/uniprotkb/A0A6P6YC66)
- [A0A6P6Y4D8](https://www.uniprot.org/uniprotkb/A0A6P6Y4D8)

## References

1. Kazlauskas et al. 2020, Nucleic Acids Research. “Diversity and evolution of B-family DNA polymerases.” All *Entamoeba* and some microsporidia lacked PolEpsilon entirely or its inactive C-terminal half, and their PolAlpha C-terminal domains resembled PolEpsilon’s. [Link](https://doi.org/10.1093/nar/gkaa760)
2. Yeeles et al. 2017, Molecular Cell. “How the Eukaryotic Replisome Achieves Rapid and Efficient DNA Replication.” In reconstituted yeast replisomes, Pol ε was required for CMG activation, and Pol δ-catalyzed leading-strand synthesis with Pol ε lacking its catalytic domain was over threefold slower. [Link](https://doi.org/10.1016/j.molcel.2016.11.017)
3. Greenhalgh et al. 2020, eLife. “Genome streamlining in a minute herbivore that manipulates its host plant.” Of 390 orthogroups containing *Drosophila* essential genes, 48 lacked members across Acariformes, including *Aculops lycopersici* and *Tetranychus urticae*, and 21 were absent only in *A. lycopersici*. [Link](https://doi.org/10.7554/elife.56689)
4. Collins et al. 2023, Communications Biology. “The MetaInvert soil invertebrate genome resource provides insights into below-ground biodiversity and evolution.” Across 54 oribatid mite drafts, 97 core metazoan genes went undetected, suggesting early losses; drafts retained only target-phylum and unassigned contigs. [Link](https://doi.org/10.1038/s42003-023-05621-4)
5. Dallaire et al. 2025, bioRxiv. “Reductive evolution of the DNA replication machinery in endosymbiotic fungi.” Glomeraceae arbuscular mycorrhizal fungi lost leading-strand replisome polymerase complexes, catalytic and noncatalytic subunits together, for about 360 My, with *Rhizophagus irregularis* cycling only in symbiosis. [Link](https://doi.org/10.1101/2025.09.02.673565)
6. Grbić et al. 2011, Nature. “The genome of *Tetranychus urticae* reveals herbivorous pest adaptations.” Presented the completely sequenced and annotated 90-Mb *Tetranychus urticae* genome, the first complete chelicerate genome, revealing detoxification and polyphagy-associated gene families. [Link](https://doi.org/10.1038/nature10640)
7. Thomas et al. 2020, Genome Biology. “Gene content evolution in the arthropods.” Across 76 arthropod genomes and 38,195 orthogroups, gene family gains and losses occurred at fairly stable rates, with emergent families at insect and lepidopteran origins. [Link](https://doi.org/10.1186/s13059-019-1925-7)
8. Langston et al. 2014, Proceedings of the National Academy of Sciences. “CMG helicase and DNA polymerase ε form a functional 15-subunit holoenzyme for eukaryotic leading-strand DNA replication.” With purified yeast proteins, the POLE2 counterpart Dpb2, which binds the helicase, allowed stable helicase-dependent synthesis by polymerase ε but gave polymerase δ no such help. [Link](https://doi.org/10.1073/pnas.1418334111)
9. Oki et al. 2021, Nucleic Acids Research. “Family D DNA polymerase interacts with GINS to promote CMG-helicase in the archaeal replisome.” In *Thermococcus kodakarensis*, two copies of polymerase D attached to the helicase component GINS through their DP1 subunits, a type of link reported as conserved in eukaryotes. [Link](https://doi.org/10.1093/nar/gkab799)
10. Karri et al. 2024, Nucleic Acids Research. “Defective transfer of parental histone decreases frequency of homologous recombination by increasing free histone pools in budding yeast.” In budding yeast, parental histone transfer to the leading strand involved the polymerase ε subunits Dpb3 and Dpb4 and appeared independent of transfer to the lagging strand. [Link](https://doi.org/10.1093/nar/gkae205)
11. Tian et al. 2024, Proceedings of the National Academy of Sciences. “DNA polymerase delta governs parental histone transfer to DNA replication lagging strand.” The polymerase δ subunit Pol32 bound histones and mediated their transfer to the lagging strand, and its deletion sent parental histones predominantly to the leading strand. [Link](https://doi.org/10.1073/pnas.2400610121)
12. Wenger et al. 2023, Nature Genetics. “Symmetric inheritance of parental histones governs epigenome maintenance and embryonic stem cell identity.” In mammalian embryonic stem cells with mutant MCM2, asymmetric segregation of parental histones compromised the inheritance of histone modifications, and developmental competence was diminished. [Link](https://doi.org/10.1038/s41588-023-01476-x)

## Related conjectures

- [151. Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE](../../05-genome-rearrangement/151-a-candidate-bacterial-replicase/conjecture.md)
- [229. Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice](../../08-animals-and-humans/229-frogs-that-may-lack-brca1/conjecture.md)
- [73. Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA](../../05-genome-rearrangement/073-possible-dna-excision-in-mites/conjecture.md)
- [14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes](../../08-animals-and-humans/014-jerboas-that-may-lack-gamma-delta-t-cells/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Acariform mites may replicate their genomes without POLE1, the large subunit of DNA polymerase ε (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/235

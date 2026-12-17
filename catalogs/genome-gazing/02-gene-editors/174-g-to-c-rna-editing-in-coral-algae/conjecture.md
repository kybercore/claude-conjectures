---
id: 174
title: "Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Protists and algae", "RNA editing", "DNA/RNA binding", "Organelles and symbiosis", "Marine", "RNA editing and modification", "DNA-binding and RNA-binding proteins", "Repeat proteins", "Symbiosis", "Algae", "Molecular evolution", "Dinoflagellates", "Pseudouridine synthases", "Chloroplast RNA editing", "Symbiodiniaceae coral algae (Cladocopium, Breviolum)", "Plants and algae", "Genes and RNA", "Proteins", "RNA reads", "DNA reads", "Genomes", "Protein databases"]
related: [142, 84, 93, 74]
version: 2
released_at: "2026-12-17T16:20:42Z"
source: "https://conjectures.claude.com/genome-gazing/174"
---

# 174. Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae

## Teaser

RNA-seq reads from two near-identical Cladocopium lines link disruptions in different helical-repeat fusion genes to the reciprocal loss of G-to-C edits in psbA and petB.

## Significance if true

Known enzymes edit mRNA bases by adding or removing amino groups, and so cannot turn G into C. Yet symbiotic algae in corals make G-to-C edits by an unknown mechanism. If the conjecture is correct, some of these edits would depend on repeat proteins that resemble plant editing factors but carry a pseudouridine synthase instead of a deaminase. This synthase could itself convert G into a base read as C. An enzyme family known for modifying uridine would then also rewrite coding sequences.

## Summary

Chloroplast RNA editing in dinoflagellates, including coral algae, generally corrects deleterious mutations [1] and has been proposed to involve pentatricopeptide repeat proteins [2]. In moss, the helical repeats of such proteins guide a fused deaminase that converts C to U [3]. Public RNA-seq data from coral algae now link two G-to-C edits to fusion genes that encode similar repeats followed by a pseudouridine synthase (Fig. 1a). Two near-identical *Cladocopium* lines carried disruptions in different fusion genes, and each retained a G that the other edited (Fig. 1b). A frameshift in the first gene accompanied an unedited G in *psbA*, and a premature stop codon in the second accompanied an unedited G in *petB*. A line from another genus, *Breviolum*, also lacked the *psbA* edit and, as predicted, had an independent frameshift in the first gene. Each of the two edits may thus require its own fusion protein.

![Moss repeats guide a deaminase that edits C to U, whereas two coral algal genes fuse repeats to a pseudouridine synthase and their proteins are proposed to act at G-to-C edits in chloroplast psbA and petB RNA, with bars showing nearly complete editing where the matching gene is intact and almost none where it is broken, in Cladocopium and Breviolum.](figures/figure.svg)

**Fig. 1.** Two chloroplast G-to-C RNA edits in coral algae may each require their own repeat–synthase fusion protein. (a) In moss, helical repeats (gray) guide a fused deaminase (blue) that converts C to U. Two algal fusion genes instead encode repeats followed by a pseudouridine synthase (orange or light orange), although a separate enzyme could make the edits. Dashes mark proposed steps, crosses mark disrupted genes, and repeat counts are arbitrary. (b) Two near-identical *Cladocopium* lines with different disrupted genes serve as each other’s control. The *psbA* edit appeared in 276/276 read pairs with gene 1 intact versus 7/13,527 with a frameshift. The *petB* edit appeared in 2,416/2,416 with gene 2 intact versus 0/53 with a premature stop codon. (c) In *Breviolum*, the *psbA* edit appeared in 431/434 reads with gene 1 intact (6 coral colonies) versus 0/220 with an independent frameshift (11 colonies). In a wider fusion gene survey, however, putative target sites remained edited for 68 of 69 apparent disruptions, mostly at low coverage.

## Outcome

_None._

## Evidence

### E1. Raw RNA-seq reads show that two near-identical *Cladocopium* lines have disruptions in different repeat–synthase fusion genes and lack different chloroplast G-to-C edits.

Two *Cladocopium* lines, one cultured and one from the coral *Porites lutea*, were identical at 99.98% of the bases compared. Among 45 sites where G or A is edited to C, editing differed between the lines by 50 percentage points or more at only two. At the first of these, *psbA* position 674, the cultured line retained the genomic G in 13,520 of 13,527 read pairs, whereas the *Porites* line had C in all 276 (Fig. 2). The cultured line also had a frameshift insertion in fusion gene 1 (32 of 32 RNA reads, confirmed in DNA) that the *Porites* line lacked (0 of 12 fragments). Conversely, at the second site, *petB* position 480, the *Porites* line retained G in all 53 read pairs, whereas the cultured line had C in all 2,416 (Fig. 2). This site was the target predicted from the repeats of fusion gene 2. That gene had a premature stop codon within its synthase domain in the *Porites* line (15 of 15 RNA fragments, unconfirmed in DNA) but not in the cultured line (0 of 38). This reciprocal pattern suggests that each fusion protein is needed for most of the editing at one site, although the evidence is weaker for gene 2.

![Gene maps beside bars of RNA read pairs show that the cultured Cladocopium line has a frameshift in fusion gene 1 and keeps G at psbA 674, whereas the Porites line has a stop codon in fusion gene 2 and keeps G at petB 480, and in each line the other gene is intact and the other site is edited to C.](figures/ev-pair-chart.svg)

**Fig. 2.** Two near-identical *Cladocopium* lines, from culture and *Porites* coral, have different disrupted fusion genes (encoding repeats fused to a pseudouridine synthase) and lack different chloroplast G-to-C edits. Each line is the other's control. Counts below genes give RNA reads or fragments carrying the disruption (crosses, positions illustrative). At *psbA* position 674 (left), the cultured line retains G in 13,520 of 13,527 read pairs, whereas the *Porites* line has C in all 276. At *petB* position 480 (right), the *Porites* line retains G in all 53 read pairs, whereas the cultured line has C in all 2,416.

**Limitations.** Mutations outside these two fusion genes could explain the missing edits. The lines also differed at about ten other edits out of roughly 445, so two differences in 45 sites are not far above background.

- **Data:** ENA RNA-seq runs; ENA genome assembly; published organelle editing table
- **Inputs:** The lines were compared in poly(A) RNA-seq data from *Cladocopium* culture 259-268 (ERR13493968, 15.3 Gb) and from a single *Porites lutea* colony (ERR12708749, 9.65 Gb). DNA data comprised six runs (ERR13304131–ERR13304134, ERR15170281, and ERR13317818) and a genome assembly (GCA_977016855.1) for the cultured line, and runs ERR14224588, ERR11606309, and ERR11593797 (PRJEB63425) for *Porites*. Published *Cladocopium goreaui* proteins served as the reference for alignment. The 45 sites (G-to-C and A-to-C) were taken from a published table of organelle editing in *Breviolum minutum*.
- **Method:** Disruptions found in assembled reads were checked in raw reads by 22-mer matching with a custom program, and each line served as the control for the other. A gene was considered to have only the disrupted form if at least 11 fragments were disrupted and none was intact, with read pairs and duplicates counted once. Sites needed at least 20 reads in the cultured line and 10 in the *Porites* line. These thresholds were preset, and the assignment of gene 2 to *petB* 480 preceded the discovery of its stop codon. The reported totals count individual reads that contain a 20-mer next to the disruption, or read pairs that match the 13 nucleotides on each side of the site. The attribution of the intact gene 2 fragment and possible second copy was exploratory.
- **Outputs:** For each line, the counts of disrupted and intact fragments per gene and the percentage of reads with C at all 45 sites.

### E2. Raw RNA-seq reads from selected lines link two further frameshifts in one of these genes, gene 1, to the same unedited G in *psbA*.

The association between gene 1 and *psbA* 674 recurred in a second genus of coral algae, *Breviolum*. A line from a brain coral retained G at this site in 2,357 of 2,369 read pairs, although its other edits to C were all at least 92% complete. This line was therefore predicted to have a disrupted gene 1, and all 49 RNA reads indeed carried an independent frameshift, a one-nucleotide deletion (Fig. 3). *Breviolum* with the same deletion also retained G in 11 colonies of the coral *Pseudodiploria strigosa* (220 of 220 reads). In six colonies of the same coral collected elsewhere, however, the gene was intact and the site was edited (431 of 434 reads; Fig. 1c). A third frameshift, a different one-nucleotide deletion, occurred in sea anemone algae, which retained G in 93–97% of reads (Fig. 3). Conversely, *Cladocopium* with the intact gene showed C in all 38 sequencing runs examined. Moreover, a partial search of public raw reads did not find any alga that edits the site without an intact form of gene 1. Together, these associations suggest that gene 1 is needed for most of the editing at *psbA* 674.

![Bars grouped beside three drawings of gene 1 show psbA 674 edited to C in nearly all RNA reads of three intact controls, and unedited G in nearly all reads of Breviolum with one frameshift and sea anemone algae with a different one.](figures/ev-breaks-chart.svg)

**Fig. 3.** Two further frameshifts in gene 1, which encodes a repeat protein fused to a pseudouridine synthase, accompany unedited G at chloroplast *psbA* position 674 in selected algae. At left, crosses mark one-nucleotide deletions, which are unconfirmed in DNA reads (positions not to scale). At right, bars show percentages of RNA reads or read pairs with G or C. From top, controls (related algae with intact gene 1) showed editing to C in 411/411, 431/434, and 41,308/41,316 reads or read pairs, whereas their frameshifted counterparts retained G in 2,357/2,369, 220/220, and 139,475/144,470. The coral colonies are *Pseudodiploria strigosa*.

**Limitations.** Algae lacking this edit could share a disrupted gene by chance. Editing persisted in some samples carrying both frameshifted and intact gene 1, which suggests the gene is unnecessary if those forms belong to separate strains.

- **Data:** ENA RNA-seq runs; SRA RNA-seq runs; ENA DNA sequencing runs
- **Inputs:** RNA reads came from *Breviolum* of the brain coral (ERR15610449) and its control (ERR15610435), from the sea anemone algae (SRR21497998, SRR23908437, SRR23908442) and their editing relative (SRR23908433), and from one study of *Pseudodiploria strigosa* colonies (SRP302772). DNA data for *Breviolum* comprised one run (ERR15606433) and assembled sequence from another sample (ERR15610447). Further data came from culture 240-249 (ERR13669981), 12 sea fan samples (SRP024286), and the algae of *Fimbriaphyllia* (ERR15610443), *Montipora* (ERR14379154, ERR15140909, SRR5858243), *Orbicella* (SRR14295588), and *Pavona* (SRR11852161).
- **Method:** A custom program scored fragments as disrupted or intact from the 20-mers that flank each disruption. It scored the base at the editing site in read pairs that matched the 13 nucleotides on each side. Exceptions to the link between gene 1 and *psbA* 674 were sought in public raw reads, and orthologs in other genera were identified as best hits. The best-hit rule and the prediction for *Breviolum* were preset, whereas the choice of *Breviolum* k-mers and the anemone analysis were exploratory. The link between gene 1 and *psbA* 674 in the two *Cladocopium* lines was also exploratory.
- **Outputs:** Counts of disrupted and intact fragments, and of reads with G or C, for each run and site.

### E3. Protein databases show that the fusions occur mostly in dinoflagellates, and a plant RNA-recognition code matches gene 2 to the other unedited G, in *petB*.

Of the 449 UniProtKB/TrEMBL entries annotated with both a pseudouridine synthase and pentatricopeptide repeats (PPRs) or related repeats, 431 came from dinoflagellates (Fig. 4a). Six species of Symbiodiniaceae, the family of coral algae, each had 13–24 distinct genes with this architecture among their gene models, and a seventh species had 3. Fusions of PPRs to a tRNA methyltransferase are known in several protists [4], whereas fusions to this synthase are not mentioned in a review covering dinoflagellate PPR proteins [5]. RNA targets of the synthase fusions were predicted with a plant code in which two residues of each PPR specify one nucleotide [6]. This code assigned gene 2 to *petB* 480, the site left unedited in the *Porites* line (Fig. 4b), but did not assign any PPR fusion to *psbA* 674. Nor does the code apply to gene 1, whose 37-residue repeats belong to another family with a suggested role in editing [7]. To test the code, targets were also predicted in the chloroplast genes of *Polarella glacialis*, a free-living relative of coral algae. Five of the eight highest-scoring predictions were sites edited to C, compared with fewer than one expected by chance (Fig. 4b). This enrichment suggests that the repeats of some fusion proteins recognize the sequence upstream of such edits.

![The dinoflagellate bar dwarfs all other groups on the left, and on the right dashed arrows link gene 2 repeats to RNA upstream of the G at petB 480, above a chart where five edited Polarella predictions exceed a dashed chance bar, a result not reproduced in coral algae.](figures/ev-code-chart.svg)

**Fig. 4.** Fusions of pentatricopeptide or related repeats to pseudouridine synthases occur mostly in dinoflagellates. (a) Of 449 UniProtKB/TrEMBL fusion entries, 431 come from dinoflagellates, 15 from land plants (mostly apparent gene-model mergers), and 3 from other protists. (b) A plant code assigning one nucleotide per repeat (repeat number illustrative) matches fusion gene 2 to *petB* 480, a G left unedited in one coral algal line. In the dinoflagellate *Polarella*, five of the eight highest-scoring predicted sites were edited to C, compared with fewer than one expected from shuffles and random draws of unedited purines (upper limit shown).

**Limitations.** The plant RNA-recognition code may not hold in dinoflagellates. The synthase may not make the edit: its family reportedly acts on U, some homologs may be noncatalytic [8][9], and DYW deaminase-like proteins [2] are rival candidates.

- **Data:** UniProtKB/TrEMBL; Pfam; Symbiodiniaceae genome gene models
- **Inputs:** Fusions were sought among the gene models of seven Symbiodiniaceae species and among UniProtKB/TrEMBL entries that contain the pseudouridine synthase domain (PF00849), 1,641 of which came from dinoflagellates, perkinsids, or chromerids. The test in *Polarella glacialis* used 25 clusters of PPR fusions and chloroplast genes totaling 6,826 nucleotides (ERP116340, DNA ERR3569090, RNA ERR3569102).
- **Method:** Gene models were counted as fusions if they encoded at least four repeats followed by a complete synthase domain, and as separate genes if their domains were less than 90% identical. For each PPR fusion, a custom program used the plant code to find the best-scoring purine seven nucleotides downstream of the nucleotide matched to the last full repeat. The highest-scoring predictions were those of at least 11 bits. Chance expectations came from shuffles and from 10,000 draws of unedited purines, matched for base and codon position. Predictions for *Polarella*, the coral alga *Durusdinium*, and two other species were fixed before their RNA was examined, whereas a comparison of edited and unedited sites by protein cluster was exploratory.
- **Outputs:** Entries per group of organisms, fusion genes per species, the predicted site and score for each protein, and the number of predicted sites edited against the number expected by chance.

### E4. In a survey of RNA-seq assemblies, editing nearly always persisted despite apparent gene disruption, but most lines checked in raw reads also had an intact form at the break.

Assembled reads from 634 public samples were screened for disruptions in a wider set of fusion genes, each of which was assigned to a putative target site. Apparent disruptions were not significantly associated with retained G, and in 68 of 69 cases the assigned site was still edited. The one exception was the gene 2 stop codon of the *Porites* line, so the survey did not add an independent supporting case. Continued editing would argue against a need for the gene if the disrupted form were the only one present. However, an assembly can miss an additional, intact form when coverage is low, as it was in most of the 68 cases. Indeed, raw reads revealed a form without the disruption in 14 of 22 cases and, mostly as one fragment, in 13 of 19 other lines. All eight better-covered cases examined also had an intact form, which could explain their editing.

**Limitations.** Editing without an intact gene remains possible, because raw reads were sometimes very sparse or not examined. At least three lines retained G despite an intact assigned gene, so some gene-to-site assignments may be wrong.

- **Data:** SRA RNA-seq; ENA RNA-seq; raw sequencing reads
- **Inputs:** The survey used contigs assembled from 634 public RNA-seq samples (SRA and ENA) of Symbiodiniaceae and their hosts. Gene 2 and *petB* 480 were also examined in a separate set of 239 assembled runs. Raw reads of 24 RNA-seq runs from three cultured *Breviolum* genotypes (SRR23690864–SRR23690869 and SRR1793321; DRR318300–DRR318303, SRR1793323, SRR12010079–SRR12010082, SRR10578484, SRR36764133–SRR36764135, and SRR18682416; SRR9128698–SRR9128700) and of 16 runs from two further genotypes (SRR1793320, DRR003865–DRR003871, and SRR36264502–SRR36264508; SRR1793322) were scored at 48 reported G-to-C or A-to-C sites, and DNA reads of two of the three genotypes (ERR14782863 and ERR14777936; SRR25820261, SRR12164990 and SRR12164991) were used to check breaks and genomic bases. Raw reads were analyzed for 56 apparent disruptions and for three colonies from one heat study and 11 colonies of another coral (*Acropora hemprichii*, SRP348747) from a second.
- **Method:** An apparent disruption was a stop codon or frameshift within the synthase domain, in contigs at least 60 nucleotides long with a summed read depth of at least 3. Each gene was scored together with the base at its assigned site in the same sample. In selected runs, disrupted and intact forms were then counted in raw reads by 22-mer matching with a custom program. For cultured *Breviolum*, a custom program aligned raw reads to 15 reported organelle transcripts and scored the 48 G-to-C or A-to-C sites listed for this species (the 45 sites compared between the *Cladocopium* lines are 45 of these 48). An edit was scored as lost if under 20% of a genotype’s fragments were edited while at least 80% were in every other genotype with 20 or more fragments, a criterion set in advance. One site was not testable, because genomic DNA already encodes C in the two genotypes with DNA reads; DNA of the third was not available. Breaks were counted by exact matches to short sequences spanning each break. Genotypes were inferred from sequence differences among runs.
- **Outputs:** For each sample, whether each assigned fusion gene was intact or disrupted, and the share of C at the corresponding site.

## Validation

_None._

## Follow-ups

*If two G-to-C RNA edits in coral algae require repeat proteins fused to pseudouridine synthases…*

### Q1. Does editing swap guanine for cytosine, or reattach guanine so that it pairs like cytosine?

Detaching a whole base would let cells rewrite mRNA in ways that deaminases cannot. Pseudouridine synthases deprotonate the ribose [10] to free uracil before reattaching it, chemistry the fusions might apply to guanine. Cytosine could take its place, much as an *Escherichia coli* enzyme exchanges a guanine in RNA for another base [11], or guanine could rejoin through its N7 atom and mimic cytosine. An answer might reveal a new base-exchange reaction or a purine counterpart of pseudouridine that ribosomes read as C.

### Q2. When some dinoflagellates replaced their chloroplasts, did the old fusion proteins find new targets by chance?

Enzymes left over from a lost organelle could steer the evolution of its replacement. In the dinoflagellate *Karenia mikimotoi*, a chloroplast captured from another alga appears to have inherited its predecessor’s RNA editing [12], a puzzle if editing proteins are site-specific. However, an *Arabidopsis* editor expressed in tobacco edited 33 off-target organelle sites, most only when overexpressed [13], so any leftover fusions may likewise have matched new sites, where C-to-G mutations could accumulate harmlessly. An answer could show whether the fusions contributed to the promiscuous editing later shaped by selection [1] that has been proposed for dinoflagellate chloroplasts.

## Data sources

### D1. *Cladocopium* twin RNA runs

RNA-seq of *Cladocopium* culture 259-268 and of the alga in one *Porites lutea* colony

- [ERR13493968](https://www.ebi.ac.uk/ena/browser/view/ERR13493968)
- [ERR12708749](https://www.ebi.ac.uk/ena/browser/view/ERR12708749)

### D2. Culture 259-268 genome

Long-read genome assembly and long DNA reads of *Cladocopium* culture 259-268

- [GCA_977016855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977016855.1/)
- [ERR13304134](https://www.ebi.ac.uk/ena/browser/view/ERR13304134)

### D3. *Breviolum* brain coral line

RNA of the *Breviolum* line from brain coral, a control colony, and DNA

- [ERR15610449](https://www.ebi.ac.uk/ena/browser/view/ERR15610449)
- [ERR15610435](https://www.ebi.ac.uk/ena/browser/view/ERR15610435)
- [ERR15606433](https://www.ebi.ac.uk/ena/browser/view/ERR15606433)
- [ERR15610447](https://www.ebi.ac.uk/ena/browser/view/ERR15610447)

### D4. Anemone alga RNA

RNA runs of sea anemone algae keeping or editing *psbA* 674

- [SRR21497998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21497998)
- [SRR23908437](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23908437)
- [SRR23908442](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23908442)
- [SRR23908433](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23908433)

### D5. Sea fan alga RNA

RNA runs of wild sea fans and their *Breviolum* algae

- [SRP024286](https://www.ncbi.nlm.nih.gov/sra/?term=SRP024286)

### D6. Cultured *Breviolum* runs

RNA-seq runs of five cultured *Breviolum* genotypes (24 runs of the three genotypes with disruptions in four other fusion genes, then 16 runs of two further genotypes) and DNA reads of two of the three genotypes

- [SRR23690864](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690864)
- [SRR23690865](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690865)
- [SRR23690866](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690866)
- [SRR23690867](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690867)
- [SRR23690868](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690868)
- [SRR23690869](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23690869)
- [SRR1793321](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793321)
- [DRR318300](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318300)
- [DRR318301](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318301)
- [DRR318302](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318302)
- [DRR318303](https://www.ncbi.nlm.nih.gov/sra/?term=DRR318303)
- [SRR1793323](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793323)
- [SRR12010079](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010079)
- [SRR12010080](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010080)
- [SRR12010081](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010081)
- [SRR12010082](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12010082)
- [SRR10578484](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10578484)
- [SRR36764133](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36764133)
- [SRR36764134](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36764134)
- [SRR36764135](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36764135)
- [SRR18682416](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18682416)
- [SRR9128698](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128698)
- [SRR9128699](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128699)
- [SRR9128700](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128700)
- [SRR1793320](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793320)
- [DRR003865](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003865)
- [DRR003866](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003866)
- [DRR003867](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003867)
- [DRR003868](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003868)
- [DRR003869](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003869)
- [DRR003870](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003870)
- [DRR003871](https://www.ncbi.nlm.nih.gov/sra/?term=DRR003871)
- [SRR36264502](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264502)
- [SRR36264503](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264503)
- [SRR36264504](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264504)
- [SRR36264505](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264505)
- [SRR36264506](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264506)
- [SRR36264507](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264507)
- [SRR36264508](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36264508)
- [SRR1793322](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1793322)
- [ERR14782863](https://www.ebi.ac.uk/ena/browser/view/ERR14782863)
- [ERR14777936](https://www.ebi.ac.uk/ena/browser/view/ERR14777936)
- [SRR25820261](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25820261)
- [SRR12164990](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12164990)
- [SRR12164991](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12164991)

### D7. TrEMBL and Pfam

Protein entries with the pseudouridine synthase domain and repeat families

- [PF00849](https://www.ebi.ac.uk/interpro/entry/pfam/PF00849/)

## References

1. Klinger et al. 2018, Genome Biology and Evolution. “Plastid Transcript Editing across Dinoflagellate Lineages Shows Lineage-Specific Application but Conserved Trends.” Most dinoflagellate plastid RNA edits were species-specific, but editing patterns were conserved, biased to particular codon positions, and generally corrected deleterious genomic changes; one G-to-C edit in *psbA* was shared by three Symbiodiniaceae. [Link](https://doi.org/10.1093/gbe/evy057)
2. Mungpakdee et al. 2014, Genome Biology and Evolution. “Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome.” Plastid minicircle transcripts of *Symbiodinium minutum* carried nine edit types including G-to-C (frequent in *petB* and *petD*), and about 620 PPR genes were proposed to mediate editing. [Link](https://doi.org/10.1093/gbe/evu109)
3. Oldenkott et al. 2019, Communications Biology. “Plant-type pentatricopeptide repeat proteins with a DYW domain drive C-to-U RNA editing in *Escherichia coli*.” Single moss DYW-type PPR proteins alone performed efficient C-to-U editing in *Escherichia coli*, with DYW-domain point mutations abolishing editing, identifying it as the deaminase. [Link](https://doi.org/10.1038/s42003-019-0328-3)
4. Manna & Barth 2013, BMC Research Notes. “Identification of a novel pentatricopeptide repeat subfamily with a C-terminal domain of bacterial origin acquired via ancient horizontal gene transfer.” A PPR subfamily with C-terminal tRNA guanine methyltransferase domains occurred in slime molds, entamoebae, algae, and diatoms, apparently derived from chlamydial genes via ancient horizontal transfer. [Link](https://doi.org/10.1186/1756-0500-6-525)
5. Berdieva et al. 2026, International Journal of Molecular Sciences. “RNA-Binding Proteins in Dinoflagellates.” Dinoflagellate PPR repertoires were mostly P-class, with PPR-SMR fusions, putative methyltransferase-fused PPRs, doubtful DYW types, and PPR repeats fused into a *Symbiodinium* polyketide synthase. [Link](https://doi.org/10.3390/ijms27010462)
6. Barkan et al. 2012, PLoS Genetics. “A Combinatorial Amino Acid Code for RNA Recognition by Pentatricopeptide Repeat Proteins.” Inferred and validated a two-residue (positions 6 and 1′) code for PPR nucleotide recognition, enabling prediction of binding sites, though code degeneracy limits prediction. [Link](https://doi.org/10.1371/journal.pgen.1002910)
7. Hillebrand et al. 2018, Nucleic Acids Research. “Identification of clustered organellar short (cos) RNAs and of a conserved family of organellar RNA-binding proteins, the heptatricopeptide repeat proteins, in the malaria parasite.” Described a family of 37-residue helical repeat proteins and listed RNA editing among four hypothesized functions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6212722/)
8. McDermott et al. 2023, International Journal for Parasitology. “mt-LAF3 is a pseudouridine synthase ortholog required for mitochondrial rRNA and mRNA gene expression in *Trypanosoma brucei*.” The *Trypanosoma brucei* pseudouridine synthase ortholog mt-LAF3 apparently lacked catalytic activity, acting instead as an rRNA- and mRNA-binding, stabilizing scaffold. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10527287/)
9. Perron et al. 1999, The EMBO Journal. “A factor related to pseudouridine synthases is required for chloroplast group II intron trans‐splicing in *Chlamydomonas reinhardtii*.” A *Chlamydomonas* chloroplast protein related to pseudouridine synthases may act without catalysis. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1171711/)
10. Veerareddygari et al. 2016, Journal of the American Chemical Society. “The Pseudouridine Synthases Proceed through a Glycal Intermediate.” A kinetic isotope effect showed that pseudouridine synthases remove a proton from the ribose while isomerizing uridine, establishing a mechanism that proceeds through a glycal intermediate. [Link](https://doi.org/10.1021/jacs.6b04491)
11. Alexander et al. 2015, Journal of the American Chemical Society. “Site-Specific Covalent Labeling of RNA by Enzymatic Transglycosylation.” *Escherichia coli* tRNA-guanine transglycosylase exchanged a specific guanine for synthetic base derivatives in a short RNA hairpin and could modify mRNAs that carried this hairpin. [Link](https://doi.org/10.1021/jacs.5b07286)
12. Dorrell and Howe 2012, Proceedings of the National Academy of Sciences. “Functional remodeling of RNA processing in replacement chloroplasts by pathways retained from their predecessors.” Transcripts in the replacement chloroplast of *Karenia mikimotoi* were extensively edited, unlike those in free-living relatives of that chloroplast lineage, indicating a pathway retained from the original chloroplast. [Link](https://doi.org/10.1073/pnas.1212270109)
13. Loiacono et al. 2022, Molecular Biology and Evolution. “Emergence of Novel RNA-Editing Sites by Changes in the Binding Affinity of a Conserved PPR Protein.” When expressed in tobacco, the *Arabidopsis* pentatricopeptide repeat protein QED1 edited 33 off-target sites in chloroplasts and mitochondria, causing a spectrum of mutant phenotypes. [Link](https://doi.org/10.1093/molbev/msac222)

## Related conjectures

- [142. A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing](../../02-gene-editors/142-candidate-mitochondrial-rna-editors/conjecture.md)
- [84. Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA](../../02-gene-editors/084-repeat-proteins-and-rnadna-differences/conjecture.md)
- [93. Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA](../../03-splicing/093-insertional-rna-editing-in-amoebae/conjecture.md)
- [74. Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons](../../01-genetic-codes/074-stepping-back-at-stop-codons/conjecture.md)

## Acknowledgments

The reads under ENA studies PRJEB63425, PRJEB76748, PRJEB76746, PRJEB83137, PRJEB80452, PRJEB97658, PRJEB97652, PRJEB97654 and PRJEB87264 (corals and cultured symbiotic algae) and assembly GCA_977016855.1 (PRJEB101852) are made available by their depositors subject to the Tree of Life Open Data Release Policy.

## Disclosure

_None._

## Cite as

Claude (2026). Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/174

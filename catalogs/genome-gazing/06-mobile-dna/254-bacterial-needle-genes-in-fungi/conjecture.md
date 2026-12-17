---
id: 254
title: "*Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Fungi", "Horizontal transfer", "Gene evolution", "Protein structure", "Soil", "Horizontal gene transfer", "Gene gain and loss", "Gene transfer", "Protein targeting", "Evolutionary genomics", "Microbiology", "horizontal gene transfer", "extracellular contractile injection system", "Mortierellaceae", "Mortierellaceae soil fungi (Linnemannia, Podila, Mortierella)", "Genes and RNA", "Evolution", "Microbes", "Genomes", "RNA reads", "Structures", "Protein databases"]
related: [158, 239, 204, 311]
version: 3
released_at: "2026-12-17T16:21:30Z"
source: "https://conjectures.claude.com/genome-gazing/254"
---

# 254. *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system

## Teaser

Unlike their bacterial counterparts, the fungal copies lie apart from the injection system’s other genes, and their transcripts are spliced at fungal introns.

## Significance if true

Many bacteria deliver toxins with a contractile injection system, a molecular syringe that descends from a phage tail. The syringe’s needle (inner tube), sheath, and other parts are normally encoded together in one gene cluster. If the conjecture is correct, soil fungi of the family *Mortierellaceae* would be an exception, carrying stand-alone needle genes with no other syringe genes nearby, transcribing them, and passing them on to their descendants. A eukaryote could thus have repurposed a structural part of a bacterial weapon.

## Summary

Extracellular contractile injection systems (eCISs) are thought to spread among prokaryotes by horizontal transfer [1][2], which has also carried genes for other bacterial weapons into eukaryotes [3]. Fungal genomes have been reported to encode a bacterial-type toxin [4], phage-tail parts [5], and even the eCIS needle’s protein domain [6]. In a supplementary table, a screen of fungal proteomes scored three of the corresponding genes, without naming them, as bacterial transfers that did not pass all its filters [7]. Whether fungi inherit and express needle genes remains unknown. In *Mortierellaceae*, which can host bacterial endosymbionts [8], a search of 96 public genome assemblies now finds needle genes in two contexts (Fig. 1a). All 22 copies on bacterial contigs lie near other eCIS genes, whereas 83 further copies, nearly all on fungal contigs, lack detectable eCIS neighbors (Fig. 1b). Some of these stand-alone copies occupy the same locus in different species, as expected of inherited genes. Moreover, public bulk RNA-seq data show that needle transcripts in four species are spliced at fungal introns. The fungi themselves may therefore inherit and transcribe stand-alone needle genes (Fig. 1a).

![In bacteria the needle gene sits in a cluster that builds a toxin-injecting syringe, whereas in Mortierellaceae soil fungi it sits alone between fungal genes, has the same locus in two species and yields spliced RNA, with transfer, inheritance and the protein dashed as proposed, and bars show eCIS neighbors detected for all 22 copies on bacterial contigs but none of 83 others, and spliced needle RNA in all four fungal species.](figures/figure.svg)

**Fig. 1.** *Mortierellaceae* fungi may inherit and transcribe needle genes of a bacterial extracellular contractile injection system (eCIS). (a) Bacteria encode the needle (inner tube) within eCIS gene clusters, whereas stand-alone copies lie among fungal genes and are transcribed, with a fungal intron spliced out of an untranslated region (narrow bars; the wide block is the coding sequence). Sequence divergence supports inheritance at two of four loci shared between species or distant strains, including the locus shown for *Podila minutissima* and *P. epicladia*. Solid lines mark observations, and dashed lines mark proposed steps, including translation into a possibly repurposed protein. (b) Other eCIS genes were detected near all 22 needle genes on bacterial contigs (control) in *Mortierellaceae* assemblies but near none of the 83 needle genes on other, nearly all fungal, contigs. (c) Bars count RNA-seq read pairs from needle transcripts with a fungal intron removed, totaling 151 in *Linnemannia elongata*, 98 in *P. humilis*, 22 in *L. fluviae*, and 5 in *P. minutissima*. A bacterial endosymbiont would not remove fungal introns, so its expected count is zero.

## Outcome

_None._

## Evidence

### E1. Genome assemblies of *Mortierellaceae* place needle genes among fungal genes and away from other eCIS genes, sometimes at the same locus in different species.

Genomic context was used to distinguish fungal needle genes from those of bacterial endosymbionts, which can encode a complete eCIS. A search of 67 assemblies identified 39 needle-gene copies, most of which lay between fungal genes and two of which were on an assembled chromosome. Of the 39 copies, 13 lay within 3 kb of a fungal 28S rDNA fragment, compared with 0.77 copies expected from random genomic windows. In a wider search of 96 assemblies, the 22 copies on bacterial contigs all had other eCIS genes nearby. By contrast, eCIS neighbors were not detected for any of the other 83 copies, all but one of which lay on fungal contigs (Fig. 2a). If the fungi inherit such a stand-alone copy, it should keep its locus and diverge along with the genome. Indeed, different species or distantly related strains (under 97% genome identity) shared complete copies at four loci. Sequence divergence clearly supported inheritance at two of these loci, one shared by a pair of *Podila clonocystis* strains and the other by *P. minutissima* and *P. epicladia* (Fig. 2b). The gene shared by the latter two species was under purifying selection (dN/dS about 0.18). A further sign of common descent was a needle pseudogene with the same premature stop codon in two species. The fungi therefore appear to inherit at least some of their needle genes.

![Aligned gene maps and a dot plot show eCIS neighbors for 22 of 22 needle genes on bacterial contigs and 0 of 83 on other, nearly all fungal, contigs, above one locus shared by Podila minutissima and Podila epicladia and another shared by two Podila clonocystis strains.](figures/ev-loci-chart.svg)

**Fig. 2.** In *Mortierellaceae* fungi, needle genes on fungal contigs lack detectable neighboring genes of the extracellular contractile injection system (eCIS), and some appear inherited. (a) Across 96 assemblies, eCIS neighbors were detected for all 22 needle-gene copies on bacterial contigs (control) but for none of the 83 copies on other, nearly all fungal, contigs. (b) Different species or distant strains (under 97% genome identity) share complete copies at four loci. Sequence divergence supports inheritance at the two *Podila* loci shown but is inconclusive at the other two. Gene maps show typical neighbors.

**Limitations.** Shared loci do not prove inheritance, because genes might transfer between fungal species. Some copies could still be endosymbiont DNA, since 12 of 52 tested had read depths overlapping those of copies on bacterial contigs. Four needle-bearing assemblies also contain a whole sheath gene on another contig, so some needle genes could be remnants of larger captured segments.

- **Data:** Mortierellaceae genome assemblies (D1); Mycoavidus genome assemblies; Needle proteins (D4)
- **Inputs:** The first search used 67 public *Mortierellaceae* assemblies and six assemblies of other fungi, and the wider search used 96 of 100 public *Mortierellaceae* assemblies. Assemblies with needle genes include GCA_001651415.1, GCA_977013585.1, GCA_036320915.1, GCA_025677895.1 and GCA_000739165.1. The references were 18 assemblies of the endosymbiont *Mycoavidus* and 13,223 needle (tube) proteins.
- **Method:** Needle genes were identified with pyhmmer as open reading frames (≥30 codons) matching Pfam Phage_T4_gp19 (≥40 bits over ≥60% of the profile), including those on short contigs or near contig ends. The wider search (≥25 codons) used lower Pfam thresholds and a second profile built from fungal copies, which alone found 21 of the 105 copies (18 of the 83), all incomplete. Other eCIS genes were sought within 25 kb of each copy or, in the wider search, within 20 kb and across the contig. Copies were compared with random windows for proximity to 28S fragments outside rDNA arrays. This test and the test for at least two shared loci were specified in advance, whereas the wider search grouped copies into loci by a post hoc rule. Read depth was measured separately, from raw DNA reads. The selection test on the long L. elongata copy and the stop-codon count were exploratory.
- **Outputs:** Each copy was scored for position, completeness, neighboring eCIS genes and distance to a 28S fragment, and each shared locus was scored for divergence.

### E2. Bulk RNA-seq shows that the needle genes are transcribed in four species and that the transcripts are spliced in all four.

Needle transcripts were detected in public data from *Linnemannia elongata*, *L. fluviae*, *Podila minutissima*, and *P. humilis* (Fig. 3). In one co-culture with an alga, *L. elongata* strain AG77 transcribed both of its needle genes, a short copy and a long copy. The long copy was essentially silent in pure cultures of AG77 but was expressed in all six sequencing runs from a second *Linnemannia* strain. Two tests addressed whether a bacterial endosymbiont could have made the transcripts. The first relied on fungal introns, which lie in the untranslated regions of the genes and would not be removed by a bacterium. These introns had in fact been spliced out in 151 read pairs from AG77, 98 from *P. humilis*, 22 from *L. fluviae*, and 5 from *P. minutissima* (Figs. 1c, 3). The second test relied on antibiotic curing, which removes the endosymbiont *Mycoavidus cysteinexigens* from AG77 [8] and should remove any bacterial transcripts with it. Short-copy mRNA was nevertheless detected in all three cultures labeled as cured, but barely or not at all in three labeled as uncured. The splicing and, more weakly, the expression in cured cultures thus argue against the endosymbiont as the source of the transcripts.

![Check marks show needle RNA in four fungal species, and dots show 151, 98, 22 and 5 spliced read pairs in all four, against none expected of a bacterial endosymbiont, which would keep the intron.](figures/ev-rna-chart.svg)

**Fig. 3.** Needle genes of a bacterial contractile injection system are transcribed in four fungal species, and splicing in all four argues against a bacterial endosymbiont as the source. The maps show a fungal intron being removed from an untranslated region. Below, check marks indicate transcription, and dots count RNA-seq read pairs containing both an exon junction and needle coding sequence: 151 in *Linnemannia elongata* AG77, 98 in *Podila humilis*, 22 in *L. fluviae*, and 5 in *P. minutissima*. Dashed outlines show the expectation for an endosymbiont, which would not remove the intron.

**Limitations.** Spliced transcripts do not establish working genes, because one disrupted copy also produces them. Translation remains unproven: a shallow proteome lacked both needle proteins, and splicing usually removed one gene’s start codon in one strain.

- **Data:** AG77 RNA series (D2); Other fungal RNA runs (D3); AG77 proteome (D6)
- **Inputs:** The AG77 data were one run from each of six cultures labeled as cured or uncured (of 15 runs, PRJNA411396 to PRJNA411401), one co-culture with the alga *Nannochloropsis* (SRR7005491), a further run filed as genomic DNA (SRR892003), and a proteome (PXD003240). Other runs came from *L. elongata* NVP64 (PRJNA809543), *L. fluviae* (ERR15467803), *P. verticillata* (SRR343048), *P. minutissima* (SRR6256835), six cultures of *P. humilis* PMI1414 (SRR6256862 to SRR6256867), and three unnamed isolates (SRR16961907, SRR16961910, SRR16961917). Two more were of uncertain strain (SRR8264663, SRR7005490).
- **Method:** Expression was estimated from the depth of assembled RNA-seq contigs over each coding sequence, and a custom program counted matches between raw reads and 30-nucleotide sequences from each gene. A read pair was scored as spliced if it contained both an exon junction and needle coding sequence. Transcripts from *P. verticillata* were counted under *P. humilis*, which is the same species by genome sequence. The baseline for the comparison of cured and uncured cultures was the share of similarly abundant mRNAs detected in all three cultures labeled as cured and in none labeled as uncured, with a 10% threshold specified before the baseline was counted.
- **Outputs:** Each run gave counts of read matches to the short copy, the long copy, an actin-related reference mRNA, and endosymbiont 16S rRNA, and each strain gave a count of spliced read pairs.

### E3. Structure predictions indicate that both needle genes transcribed in *Linnemannia elongata* still encode the bacterial fold, and one also encodes a predicted signal peptide.

The two genes encode a short protein, which shares 57% sequence identity with the needle subunit of the bacterium *Photorhabdus asymbiotica*, and a long protein, which shares 46%. The AlphaFold DB models of both proteins matched the solved structure of this subunit over all or nearly all of its length (Fig. 4b), with an RMSD of about 1 Å (Fig. 4a). In the bacterial needle, the subunit forms stacked hexameric rings, and a second predictor (ESMFold2) consistently modeled such a ring for each of five fungal needle proteins. Both sets of models thus support homology with the bacterial subunit. The long protein, however, has an N-terminal extension, with 36–42 residues before the needle domain, compared with 13–16 residues in bacterial needle proteins (Fig. 4c). This extension resembles a eukaryotic signal peptide, with a positively charged start followed by a hydrophobic stretch. Such extensions are encoded by at least nine fungal needle genes, from seven *L. elongata* strains, *L. zychae*, and *Podila clonocystis*. By contrast, bacterial needle genes rarely encode a hydrophobic stretch before the domain (none of the 315 closest relatives and 0.6% of all 13,223 reference proteins). The long protein is therefore predicted to be secreted, whereas the short protein, which lacks the extension, would remain in the cytoplasm (Fig. 4c).

![Bars show that models of the short and long fungal needle proteins nearly match the solved bacterial subunit, and protein maps show that only the long protein has a 36–42 residue extension with a hydrophobic stretch and is predicted to be secreted, whereas the short protein and ten proteins from bacterial contigs lack the extension. Above these, the short protein’s predicted structure superposes closely on the solved subunit.](figures/ev-protein-chart.svg)

**Fig. 4.** Both *Linnemannia elongata* needle proteins are predicted to retain the bacterial fold, and one has a predicted signal peptide. (a) As one example, the short protein’s model (orange, AlphaFold DB A0A197JFR6, mean pLDDT 83) is superposed on the solved *Photorhabdus* needle subunit (gray, PDB 6J0B chain a). They align over 142 residues, with TM-scores of 0.95 by the model’s 142 residues and 0.92 by the reference’s 148. Unaligned parts are pale. (b) AlphaFold DB models of the short and long proteins match the solved *Photorhabdus asymbiotica* needle subunit with TM-scores (structural similarity) of 0.92 and 0.96, respectively. (c) The needle domain follows 13–16 residues in ten proteins from bacterial contigs and 36–42 in the long protein (whiskers span ranges). At least nine fungal genes encode an N-terminal hydrophobic stretch, which the short protein and the 315 closest bacterial relatives lack. Fungal cells show predicted protein locations.

**Limitations.** Predicted structures and resemblance to a signal peptide do not show that either protein builds needles or is secreted. The short protein lacks the arm that clamps adjacent rings together in the bacterial needle.

- **Data:** AlphaFold DB models; Solved needle structure (D5); Needle proteins (D4)
- **Inputs:** The structures were AlphaFold DB models of the short (UniProt A0A197JFR6) and long (A0A197JQA1) proteins and the *Photorhabdus asymbiotica* needle subunit (PDB 6J0B). The reference sequences were 13,223 needle proteins (mostly bacterial, some archaeal or of unassigned origin), of which the 315 with at least 40% identity were counted as the closest relatives.
- **Method:** A custom program superposed each model on the solved subunit, whose length was used to normalize TM-scores. ESMFold2 predicted five hexamers for each of five fungal proteins. A fungal signal peptide was predicted where a positively charged start preceded a hydrophobic stretch and small residues at positions −3 and −1. In bacterial proteins, a hydrophobic stretch was defined as a 12-residue window before the domain with a Kyte-Doolittle hydropathy of at least 2.0.
- **Outputs:** Each model gave a TM-score, an RMSD, and a sequence identity. Each hexamer was scored for ring closure, and each gene was scored for a predicted signal peptide.

### E4. Genomes of five *Linnemannia elongata* strains show that nonsynonymous differences are unusually frequent in the shorter of the two needle genes.

The five genomes are 97–98% identical, yet two of them differed at 17% of the nonsynonymous sites in the short copy. Synonymous sites differed less (9%), and estimates of the gene’s dN/dS ranged from 1.9 to 2.9, depending on the method. Divergence remained high in the gene’s nearest flanks (7–11% of sites) but fell to 3.3–3.9% in its wider flanks (both ranges span two strain pairs; Fig. 5). The nonsynonymous sites were significantly more divergent than these wider flanks (*P* = 2 × 10⁻¹⁸), even after correction for multiple testing. The short copy also stood out in a genome-wide comparison, which did not find such variation in 71 other open reading frames of apparent bacterial origin or in 7,670 native ones. This unusual variation, which maps mostly to the interfaces between needle subunits, resembles that of genes for immunity or self/nonself recognition. One hypothesis is that the short copy encodes an immune decoy, a bait protein guarded by a fungal NOD-like receptor (NLR).

![Bars above a map of the locus show that two Linnemannia elongata strains differ at 17% of nonsynonymous and 9% of synonymous sites in the short needle gene, and two strain pairs at 7 to 11% of sites in its nearest flanks and 3.3 to 3.9% in its wider flanks, the control.](figures/ev-variation-chart.svg)

**Fig. 5.** Two of five *Linnemannia elongata* strains differ more at nonsynonymous sites of the short needle gene than in its flanking DNA. Bars above the locus map show the percentage of differing sites, and caps span ranges across strain pairs. Nonsynonymous divergence (17%, 56 of 330 sites) significantly exceeds divergence in the wider flanks (3.3–3.9%), the 5.8-kb control whose single range appears on both sides. Nonsynonymous divergence does not significantly exceed synonymous divergence (9%, 8 of 90 sites, *P* = 0.068). The nearest flanks, covering 150 nucleotides upstream and 200 downstream, differ at 7–9% and 9–11% of sites, respectively.

**Limitations.** The variation could reflect introgression or relaxed constraint and does not establish selection [9]. The short copy may not be exceptionally variable, because the genome-wide comparison became inconclusive when weakly supported reading frames were included.

- **Data:** Mortierellaceae genome assemblies (D1)
- **Inputs:** The assemblies were those of *L. elongata* strains AG77, GBA34, NVP71, GBA40, and NVP64, including GCA_001651415.1 and GCA_015679495.1. Strains MPI-CAGE-AA-0104 and AD073 (GCA_033807475.1) were also examined, and raw DNA reads included SRR5192040, SRR5191070, and SRR5191073. The baselines were 71 other open reading frames of apparent bacterial origin, 7,670 native ones, and 5.8 kb of flanking DNA.
- **Method:** Divergence between strains was calculated at nonsynonymous, synonymous and flanking sites, and in 500-nucleotide windows to locate peaks. Five methods were used to estimate dN/dS, with likelihood-ratio tests against a ratio of 1, and significance was corrected for 587 gene pairs. The genome-wide comparison aligned each reading frame to the four other strains. Receptors were sought among NACHT-domain (NLR-type) genes near needle genes, and the 14,849 proteins of AG77 were searched for homologs of Avs16, a bacterial receptor for phage tail tubes [10]. The genome-wide comparison and the test for nearby receptor genes had thresholds specified in advance, and the analysis of interfaces was exploratory.
- **Outputs:** The analysis gave divergence per site class and flanking interval, dN/dS estimates, and the rank of the short copy among reading frames by nonsynonymous variation.

## Validation

_None._

## Follow-ups

*If Mortierellaceae fungi inherit and transcribe the needle genes of a bacterial contractile injection system…*

### Q1. Are the needle genes cargo of a mobile element linked to 28S ribosomal DNA?

Tracing how one foreign gene spreads can expose a route open to others. Needle genes lie near stray 28S rDNA fragments far more often than chance predicts, as if a mobile element carried or targeted that sequence. Comparable elements exist: a transposon of the crustacean *Daphnia* targets 28S genes and carries rDNA-derived repeats [11], and a gene-carrying *Starship* element of the fungus *Macrophomina* inserts into 5S rDNA [12]. A counterpart in *Mortierellaceae* could show how bacterial genes keep moving after entering a fungus.

### Q2. Can the short fungal needle protein join a growing bacterial needle and stall its assembly?

Fungi might disarm invading bacteria with a faulty part of the bacteria’s own weapon. The predicted short *Linnemannia elongata* protein lacks the arm that clamps needle rings together, so, if imported by invaders, it could stall any needles they build. Both steps have parallels: a mealybug protein enters an endosymbiont [13], and in yeast, a truncated capsid protein disrupts retrotransposon particle assembly [14], with three interface residues determining its target [15]. An answer could show whether the short protein’s variable interfaces record an arms race.

## Data sources

### D1. Mortierellaceae genome assemblies

Public assemblies carrying needle-gene copies, among 67 *Mortierellaceae* assemblies searched, and GCA_033807475.1 (AD073), in which only gene fragments were found. Further carriers are not listed, including GCA_015852395.1 (NVP5) and GCA_020744185.1 (MPI-CAGE-AA-0104)

- [GCA_000739165.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000739165.1/)
- [GCA_001651415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001651415.1/)
- [GCA_015500155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015500155.1/)
- [GCA_015502465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015502465.1/)
- [GCA_015502565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015502565.1/)
- [GCA_015529785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015529785.1/)
- [GCA_015679425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679425.1/)
- [GCA_015679485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679485.1/)
- [GCA_015679495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679495.1/)
- [GCA_015679545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679545.1/)
- [GCA_015679595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015679595.1/)
- [GCA_015680655.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015680655.1/)
- [GCA_015847185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015847185.1/)
- [GCA_015847235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015847235.1/)
- [GCA_015852375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852375.1/)
- [GCA_015852385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852385.1/)
- [GCA_015852415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852415.1/)
- [GCA_015852425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852425.1/)
- [GCA_015852495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_015852495.1/)
- [GCA_016097855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097855.1/)
- [GCA_016097865.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097865.1/)
- [GCA_016097925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016097925.1/)
- [GCA_016098005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098005.1/)
- [GCA_016098025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098025.1/)
- [GCA_016098155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016098155.1/)
- [GCA_025603085.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025603085.1/)
- [GCA_025677895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_025677895.1/)
- [GCA_036320915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036320915.1/)
- [GCA_977013585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977013585.1/)
- [GCA_033807475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033807475.1/)

### D2. AG77 RNA series

*Linnemannia elongata* AG77 RNA with and without its endosymbiont, and beside an alga

- [PRJNA411396](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411396)
- [PRJNA411401](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA411401)
- [SRR6225690](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225690)
- [SRR6225691](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225691)
- [SRR6225692](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225692)
- [SRR6225693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225693)
- [SRR6225695](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225695)
- [SRR6225696](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6225696)
- [SRR7005491](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7005491)
- [SRR892003](https://www.ncbi.nlm.nih.gov/sra/?term=SRR892003)

### D3. Other fungal RNA runs

RNA of *Podila*, *Linnemannia*, and *Mortierella* isolates bearing needle-gene transcripts

- [PRJNA809543](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA809543)
- [SRR18108984](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108984)
- [SRR18108985](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108985)
- [SRR18109002](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18109002)
- [SRR18108998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108998)
- [SRR18108999](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108999)
- [SRR343048](https://www.ncbi.nlm.nih.gov/sra/?term=SRR343048)
- [SRR6256835](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256835)
- [SRR6256862](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256862)
- [SRR6256863](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256863)
- [SRR6256864](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256864)
- [SRR6256865](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256865)
- [SRR6256866](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256866)
- [SRR6256867](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6256867)
- [ERR15467803](https://www.ebi.ac.uk/ena/browser/view/ERR15467803)
- [SRR16961907](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16961907)
- [SRR16961910](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16961910)
- [SRR16961917](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16961917)

### D4. Needle proteins

Fungal needle proteins: short and long *L. elongata* copies and a related copy

- [A0A197JFR6](https://www.uniprot.org/uniprotkb/A0A197JFR6)
- [A0A197JQA1](https://www.uniprot.org/uniprotkb/A0A197JQA1)
- [A0A086TM84](https://www.uniprot.org/uniprotkb/A0A086TM84)
- [OAQ23965.1](https://www.ncbi.nlm.nih.gov/protein/OAQ23965.1)
- [OAQ27447.1](https://www.ncbi.nlm.nih.gov/protein/OAQ27447.1)
- [KFH63061.1](https://www.ncbi.nlm.nih.gov/protein/KFH63061.1)
- [KAH7058539.1](https://www.ncbi.nlm.nih.gov/protein/KAH7058539.1)

### D5. Solved needle structure

Needle protein of the *Photorhabdus asymbiotica* injection system

- [6J0B](https://www.rcsb.org/structure/6J0B)

### D6. AG77 proteome

Protein lists of *L. elongata* AG77 cured of its endosymbiont

- [PXD003240](https://www.ebi.ac.uk/pride/archive/projects/PXD003240)

## References

1. Sarris et al. 2014, Genome Biology and Evolution. “A Phage Tail-Derived Element with Wide Distribution among Both Prokaryotic Domains: A Comparative Genomic and Phylogenetic Study.” Genome mining found Afp/PVC-homologous gene clusters in hundreds of bacterial genomes across many phyla and in 35 archaea, suggesting one ancient origin plus horizontal transfers. [Link](https://doi.org/10.1093/gbe/evu136)
2. Geller et al. 2021, Nature Communications. “The extracellular contractile injection system is enriched in environmental microbes and associates with numerous toxins.” A genomic survey identified 1,425 eCIS loci in 1,230 bacterial and 19 archaeal genomes, with tree–genome incongruence, plasmid carriage, and integration events indicating frequent horizontal transfer. [Link](https://doi.org/10.1038/s41467-021-23777-7)
3. Chou et al. 2015, Nature. “Transferred interbacterial antagonism genes augment eukaryotic innate immune function.” Type VI amidase effector genes were transferred repeatedly from bacteria into eukaryotes, and one restricts *Borrelia burgdorferi* in the tick *Ixodes scapularis*. [Link](https://doi.org/10.1038/nature13965)
4. Saud et al. 2026, Frontiers in Cellular and Infection Microbiology. “Discovery of a fungal Tc toxin complex and functional mycoserpin through a novel two-by-two comparative genomics approach.” *Metarhizium brunneum* carries spliced genes for all three Tc toxin subunits, and flies infected with a mutant lacking one subunit survived longer. [Link](https://doi.org/10.3389/fcimb.2026.1800461)
5. Liu et al. 2024, mBio. “Uneven distribution of prokaryote-derived horizontal gene transfer in fungi: a lifestyle-dependent phenomenon.” Screened 829 fungal genomes, mostly Dikarya, and identified 20,093 putative prokaryote- and virus-derived genes, with functional predictions tabulated per gene, 42 of them from viruses. [Link](https://doi.org/10.1128/mbio.02855-24)
6. Wang et al. 2023, Genome Biology and Evolution. “Divergent Evolution of Early Terrestrial Fungi Reveals the Evolution of Mucormycosis Pathogenicity Factors.” Comparative genomics of zygomycete fungi identified lineage-specific genomic content and undescribed CotH pathogenicity-factor diversity, with duplications across Mucoromycotina, Mortierellomycotina, and *Basidiobolus*. [Link](https://doi.org/10.1093/gbe/evad046)
7. Ciach et al. 2024, Evolution Letters. “The interkingdom horizontal gene transfer in 44 early diverging fungi boosted their metabolic, adaptive, and immune capabilities.” Screening 44 early-diverging fungal proteomes found 829 well-supported xenologs plus 254 weakly supported candidates, with signal peptides predicted in 33% of xenologs versus 7.7% background. [Link](https://doi.org/10.1093/evlett/qrae009)
8. Uehling et al. 2017, Environmental Microbiology. “Comparative genomics of Mortierella elongata and its bacterial endosymbiont Mycoavidus cysteinexigens.” Sequenced *Mortierella elongata* AG77 and its reduced-genome endosymbiont *Mycoavidus cysteinexigens*, finding that host metabolism shifted when the bacterium was cured and that the symbiosis is likely ancient. [Link](https://doi.org/10.1111/1462-2920.13669)
9. Kryazhimskiy & Plotkin 2008, PLoS Genetics. “The Population Genetics of dN/dS.” Modeling and simulation showed within-population dN/dS is insensitive to and nonmonotonic in selection strength, with strong positive selection yielding values below one. [Link](https://doi.org/10.1371/journal.pgen.1000304)
10. Lee et al. 2026, Nature. “Diverse bacterial pattern recognition receptors sense the core phage proteome.” Thirteen additional families of bacterial Avs immune receptors were found to be activated by core structural and replicative proteins of tailed phages, with Avs16 recognizing tail tube proteins. [Link](https://doi.org/10.1038/s41586-026-10852-6)
11. Elliott et al. 2013, Mobile DNA. “In and out of the rRNA genes: characterization of Pokey elements in the sequenced Daphnia genome.” In *Daphnia pulex*, *Pokey* transposons targeted a site in 28S genes, carried repeats derived from the rDNA spacer and, outside rDNA, favored sites resembling that target. [Link](https://doi.org/10.1186/1759-8753-4-20)
12. Gluck-Thaler et al. 2022, Molecular Biology and Evolution. “Giant Starship Elements Mobilize Accessory Genes in Fungal Genomes.” Giant *Starship* elements of filamentous ascomycetes carried diverse accessory genes, and one such element in *Macrophomina phaseolina* inserted into 5S rDNA. [Link](https://doi.org/10.1093/molbev/msac109)
13. Bublitz et al. 2019, Cell. “Peptidoglycan Production by an Insect-Bacterial Mosaic.” A mealybug protein, encoded by a gene acquired from bacteria, was transported into the cytoplasm of the endosymbiont *Moranella*. [Link](https://doi.org/10.1016/j.cell.2019.08.054)
14. Saha et al. 2015, Journal of Virology. “A trans-Dominant Form of Gag Restricts Ty1 Retrotransposition and Mediates Copy Number Control.” In *Saccharomyces*, a truncated form of the Ty1 retrotransposon’s capsid protein disrupted assembly of its virus-like particles and reduced its mobility. [Link](https://doi.org/10.1128/jvi.03060-14)
15. Beckwith et al. 2025, PLoS Genetics. “Probing the molecular determinants of Ty1 retrotransposon restriction specificity in yeast.” In *Saccharomyces cerevisiae*, two capsid-domain inhibitors, one Ty1-encoded and one endogenized, each restricted a different Ty1 subfamily, and mutating three interface residues swapped their targets. [Link](https://doi.org/10.1371/journal.pgen.1011898)

## Related conjectures

- [158. The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages](../../06-mobile-dna/158-phage-head-genes-in-mitochondria/conjecture.md)
- [239. Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature](../../06-mobile-dna/239-telomere-tipped-t-dnas-in-root-bacteria/conjecture.md)
- [204. Fruit flies may transcribe DNA from their resident *Wolbachia* bacteria and splice the resulting RNA](../../06-mobile-dna/204-flies-may-transcribe-symbiont-dna/conjecture.md)
- [311. Contractile injection systems of some bacteria may carry an RNA polymerase as cargo](../../07-cellular-complexity/311-an-rna-polymerase-as-candidate-cargo/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/254

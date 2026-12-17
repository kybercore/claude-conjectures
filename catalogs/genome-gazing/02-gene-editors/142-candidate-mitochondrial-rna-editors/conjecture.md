---
id: 142
title: "A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Protists and algae", "RNA editing", "DNA/RNA binding", "Organelles and symbiosis", "Marine", "RNA editing and modification", "DNA-binding and RNA-binding proteins", "Repeat proteins", "Deaminases", "Mitochondria", "Algae", "Protein evolution", "PPR proteins", "Mitochondrial RNA editing", "Dinoflagellates", "Hematodinium, dinoflagellate parasites of crabs, and kin", "Microbes", "Genes and RNA", "Proteins", "Protein databases", "RNA reads", "DNA reads", "Structures"]
related: [174, 93, 84, 148]
version: 1
released_at: "2026-12-17T16:20:24Z"
source: "https://conjectures.claude.com/genome-gazing/142"
---

# 142. A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing

## Teaser

Under the RNA recognition code known from plants, the repeats of a few fusion proteins match the bases just upstream of edited adenosines.

## Significance if true

Dinoflagellates edit many adenosines in their mitochondrial RNA, but the enzymes responsible are unknown. Land plants instead edit cytidines, selecting them with pentatricopeptide repeat (PPR) proteins that read one RNA base per repeat according to a known code. If the conjecture is correct, a few PPR proteins in the parasitic dinoflagellate *Hematodinium* would select adenosines by this plant code and edit them with a fused deaminase. A single code would thus direct different kinds of RNA editing in distant lineages.

## Summary

The mitochondrial mRNAs of *Hematodinium* are extensively edited [1], but a proposed role for PPR proteins in dinoflagellate editing remains unresolved [2][3][4]. Such proteins have been implicated in adenosine editing in the protist *Diplonema* [5][6][7], and in plants their repeats specify the RNA sequence just upstream of the edit [8]. This plant code has now been applied to the PPR-deaminase fusion proteins in one *Hematodinium* transcriptome to predict which of about 1,100 mitochondrial adenosines each fusion would select. Public DNA and RNA reads show that at least 25 of the roughly 1,100 adenosines are edited (Fig. 1a). With one repeat-finding program, the predicted adenosine was an edited one for 3 of 17 fusions, compared with 0.56 fusions expected by chance (Fig. 1b). A few of the fusions may thus use the plant code to recognize a sequence that ends three nucleotides before an adenosine, and then edit that adenosine to G (Fig. 1a).

![A land plant protein reads RNA one base per repeat and edits C to U, while a Hematodinium PPR-deaminase fusion may use the same code to edit A to G, above bars showing that a few fusions match edited adenosines more often than chance predicts and that matched sites show G in 57% of RNA reads but 0.3% of DNA reads.](figures/figure.svg)

**Fig. 1.** A few pentatricopeptide repeat (PPR)–deaminase fusion proteins may edit *Hematodinium* mitochondrial adenosines. (a) Plant PPR proteins select cytidines by reading one upstream base per repeat, and the fusions may select adenosines by this plant code. A-to-G editing is seen at 25+ sites. Dashes mark proposed binding, spacing, and catalysis. Repeats and base shapes are illustrative. (b) A fusion matches when its code-predicted adenosine, the best fit among about 1,100, is edited. With three repeat-finding programs (n, fusions), 3, 7, and 5 fusions match, compared with 0.56, 1.0–1.5 (5.0 when redrawn sites keep their sequence context), and 0.37 expected by chance (from shuffled repeats or redrawn sites). However, seven of eight further predicted sites were unedited. (c) At eight fusion-matched sites, pooled over two *Hematodinium* species, G appears in 57% of RNA reads (81,489 of 142,118) and 0.3% of DNA reads (10, compared with 3,202 with A). In the random control, 32 randomly chosen adenosines each show G in at most 0.4% of RNA reads.

## Outcome

_None._

## Evidence

### E1. *Hematodinium* protein sequences show that, under the plant code, a few PPR-deaminase fusions match the bases upstream of edited adenosines better than chance predicts.

The repeats of each fusion in one *Hematodinium* sp. transcriptome were located with a Pfam-based program and decoded, one base per repeat, into a predicted RNA target (Fig. 2a). In plants, such targets end four nucleotides upstream of the edited base [8]. Each predicted target was therefore compared with the bases upstream of about 1,100 mitochondrial adenosines, at spacings that placed its end 0–10 nucleotides before the adenosine. As a group, the 23 edited adenosines in this test fit the targets best at a spacing of three nucleotides (*P* about 0.001, corrected for the 11 spacings), one fewer than in plants. These adenosines also fit better than did control sites of similar base composition (*P* = 0.001). To identify individual matches, all the adenosines were ranked by their fit to each fusion at the three-nucleotide spacing (Fig. 2a). An edited adenosine ranked first for 3 of 17 fusions and for 0 of 52 families of unfused PPR proteins (2 of 52 at their own best spacing), which lack the deaminase. The three matching fusions compare with 0.56 fusions expected by chance (*P* = 0.05 for this count, corrected for the 11 spacings). Under a rule for longer repeats, the fusions gave five matches (*P* = 0.001). Such matches also exceeded chance with a second and a third repeat-finding program. They occurred for 7 of 15 fusions with the second program, compared with 1.0–1.5 expected (5.0 under the context-preserving control), and for 5 of 16 with the third, compared with 0.37 (Fig. 2b). Moreover, the matches at *cox1* positions 427, 592, and 1048 recurred across programs. Together, the results suggest that a few fusions recognize edited sites.

![A fusion’s predicted target is compared with the bases upstream of ranked mitochondrial adenosines, and paired bars show an edited adenosine ranking first for 3 of 17, 7 of 15 and 5 of 16 fusions with three repeat-finding programs, against 0.56, 1.0–1.5 (5.0 with sequence context kept, not drawn) and 0.37 expected by chance.](figures/ev-code-chart.svg)

**Fig. 2.** Under the plant pentatricopeptide repeat (PPR) code, a few *Hematodinium* PPR–deaminase fusions match edited adenosines more often than chance predicts. (a) Each repeat specifies one base of a predicted RNA target. Mitochondrial adenosines are ranked by how well the sequence ending three nucleotides upstream fits this target (bases are illustrative, with mismatches hollow). A fusion matches when an edited adenosine ranks first. (b) Three repeat-finding programs gave 3, 7, and 5 matching fusions, compared with 0.56, 1.0–1.5 (5.0 with sequence context kept), and 0.37 expected by chance, as estimated by shuffling repeats or redrawing sites. Counts vary among analyses.

**Limitations.** Some matches could reflect local sequence context rather than recognition by the fusions. The fusions are not shown to match edited sites more often than unfused PPR proteins, some of which also matched.

- **Data:** EukProt; Pfam; Mitochondrial gene sequences (D5)
- **Inputs:** Proteins of *Hematodinium* sp. SG-2012 (EukProt v3 EP00397, from transcriptome GEMP01) gave 12–17 fusion families and 45–65 unfused PPR families, depending on the program. A further program scored only arrays of six or more contiguous repeats: 9 of 16 fusion families, and 34 unfused PPR proteins from the same culture’s transcripts. The 12–17 fusion and 45–65 unfused families were scored against 999–1,100 adenosines in *cox1*, *cob*, and *cox3* (1,095 for the Pfam-based program). The Pfam 37 profiles were PF01535, PF13041, PF12854, and PF13812.
- **Method:** Custom programs located the repeats, decoded residues 5 and 35 of each, and scored every adenosine. The Pfam-based program identified deaminases with jackhmmer, grouped proteins into families at 70% identity, and scored fusion families with at least four repeats. Two further analyses, including the one with the lowest count, used nucleotides inferred from proteins. Null models shuffled the repeats or redrew the sites, and the partly randomized control preserved codon position and nucleotides −4 to +1. Fusions and unfused proteins were compared by Fisher’s exact test, and the join between repeats and deaminase was checked in 17 RNA libraries. The Pfam-based test (corrected for 11 spacings) and the second program’s code table and spacings (3 or 4) were specified in advance. The analyses shared data, the second program’s repeat boundaries were chosen with the edit positions known, and three of its seven matches required an added last repeat. The rule for longer repeats was exploratory.
- **Outputs:** Every adenosine received a score and a rank for each family and spacing. Families for which an edited adenosine ranked first were counted, with *P* values under each null model.

### E2. Sequencing reads of *Hematodinium* sp. show that at least 25 mitochondrial positions, including sites matched by fusions, are A in DNA but appear as G in RNA.

A comparison of public DNA and RNA-seq reads located 23 A-to-G and 2 C-to-U edits in the *Hematodinium* sp. mitochondrial genes *cox1*, *cob*, and *cox3*. The comparison thus recovered only part of the 41 edits that an earlier study had counted without listing their positions [1], with the largest shortfall in *cox1* (12 edits compared with 20). Two more A-to-G sites, *cox3* 741 and 742, were identified separately, giving at least 25 edited adenosines in all (Fig. 3a). To test whether the G arises in RNA or is encoded in DNA, raw reads were then counted at eight of the sites that PPR-deaminase fusions had matched in at least one analysis. Across these sites, G appeared in 57% of RNA reads (81,489 of 142,118) but was rare in DNA (10 reads, compared with 3,202 with A; Fig. 1c). These counts pool *Hematodinium* sp. with its sister species *Hematodinium perezi*. In *Hematodinium* sp. alone, G appeared in 56% of RNA reads (70,352 of 124,899) and in 9 DNA reads, compared with 1,250 with A (Fig. 3b); in *H. perezi*, one of the eight sites, *cox3* 125, showed no G in 180 RNA reads. G was also rare at 32 randomly chosen control adenosines, where it never exceeded 0.4% of RNA reads (Fig. 3b). Both results support RNA editing as the source of the G at the matched sites.

![Two bar charts show at least 25 A-to-G against 2 C-to-U positions in Hematodinium sp., and G in 56% of RNA reads but 0.7% of DNA reads at eight fusion-matched sites, against at most 0.4% of RNA reads at 32 control adenosines.](figures/ev-map-chart.svg)

**Fig. 3.** At least 25 *Hematodinium* sp. mitochondrial positions are A in DNA but appear as G in RNA. (a) Bars count 25 A-to-G and 2 C-to-U edits in three genes. Fusion-matched sites are targets predicted from the repeats of pentatricopeptide repeat-deaminase fusion proteins in at least one analysis. (b) Across eight such sites, G appeared in 9 of 1,259 DNA reads (0.7%) and 70,352 of 124,899 RNA reads (56%). The control bar shows the highest percentage of RNA reads with G among 32 randomly chosen adenosines (0.4%). Letters below these bars mark the majority base.

**Limitations.** Some G could be encoded in DNA, because DNA and RNA reads could come from different isolates. Editing was often reduced or lost even when gene fragments were truncated downstream of the site, unexplained by upstream repeat binding alone.

- **Data:** SRA RNA-seq reads; SRA DNA reads; GenBank mitochondrial sequences
- **Inputs:** RNA reads came from three runs of the culture (SRR3405005, SRR3405006, SRR3405007) and five of infected Tanner crabs (SRR11548647, SRR11548660, SRR11548664, SRR11548669, SRR11548671). DNA reads came from Nanopore and Illumina runs, including SRR12689542, SRR36713201, and the *H. perezi* run SRR26699472. The eight-site count used the three culture runs; SRR12689542 and SRR36713201; and the *H. perezi* runs SRR26699473 (DNA), SRR26413768, SRR5814915, and SRR22965946 (RNA). The published mitochondrial sequences were GenBank HE610721 to HE610773 [1].
- **Method:** Custom programs aligned contigs to the three genes and called edits from read fractions or from DNA-RNA differences that recurred across runs. For the Pfam-based test of the code, an edited site required A in DNA, together with G in at least 5% of 20 or more RNA reads or in contigs of at least two RNA runs. This test used *H. perezi* DNA at *cob* 832 and 957, and some other tests added two sites inferred from published protein sequences. The eight sites counted in raw reads were the seven edited adenosines that ranked first with the second repeat-finding program, and *cob* 378, which ranked first for an *H. perezi* fusion and second for its *Hematodinium* sp. ortholog.
- **Outputs:** The DNA and RNA nucleotides and their read fractions were recorded at each position, and changes were counted by gene and by kind of substitution.

### E3. RNA sequences of related parasites show that several fusions are retained together with their edited sites, although the comparison is inconclusive.

If a PPR-deaminase fusion makes an edit, the two should be retained or lost together. Related parasites were therefore searched for the *Hematodinium* sp. fusions and for the edits that the plant code pairs with them. In the sister species *H. perezi*, RNA-seq contigs encode 15 fusions, all but one of which have a *Hematodinium* sp. ortholog. As expected, at least three of the 15 fusions matched an edited adenosine (up to eight, depending on the analysis). Another relative, a parasite of amphipods, appears to retain only some of the fusions. In this parasite, five sites whose fusion was undetected, fragmentary, or altered were unedited, with G in only 1 of 3,000 pooled RNA reads (Fig. 4a). By contrast, seven sites paired with six retained fusions were edited, with G in 20–82% of RNA reads. Likewise, in three further relatives, sites paired with 20 clearly identified fusion genes had G in 15% to over 99% of RNA reads. However, when the *Hematodinium* sp. repeats were used to forecast editing at eight additional sites, only one was edited in *Hematodinium* (Fig. 4b). This site, *cox3* 741, was edited in most reads from *Hematodinium* sp. in infected Tanner crabs, but only weakly in the culture that supplied the fusion sequences (12% of sense-strand read pairs) and in *H. perezi* (1.4–18%, depending on the count).

![A range plot shows G in 20–82% and 15% to over 99% of RNA reads at sites whose fusion is retained in related parasites, against 1 of 3,000 reads at five sites whose fusion is undetected, fragmentary or altered, and two bars show that only one of eight forecast Hematodinium sites was edited.](figures/ev-relatives-chart.svg)

**Fig. 4.** Several pentatricopeptide repeat (PPR)-deaminase fusions are retained with their edited sites in *Hematodinium* relatives, although the comparison is inconclusive. (a) A-to-G editing is shown at mitochondrial sites predicted from each fusion’s repeats. Sites paired with retained fusions had G in 20–82% of RNA reads in an amphipod parasite and 15% to over 99% in three further relatives. The single point pools five sites whose fusion was not seen intact. (b) Of eight additional sites forecast from *Hematodinium* sp. repeats, seven were unedited in *Hematodinium* and one (*cox3* 741) was edited, although that forecast was not blind.

**Limitations.** Shared retention in related parasites does not show that the edits depend on the fusions. In *Hematodinium* itself, seven of eight predicted editing sites were unedited, and the one successful prediction was not blind.

- **Data:** SRA RNA-seq reads; SRA DNA reads; BioSample
- **Inputs:** The *H. perezi* data were DNA run SRR26699473; RNA runs SRR26413768, SRR5814915, SRR22965946, and SRR35964978; and the RNA runs of PRJNA1358244. DNA and RNA were compared in one run of each kind from mud crab BioSample SAMN32236953. The parasite of the amphipod *Pseudorchomene* was examined in RNA runs SRR19909456, SRR19909451, and SRR19909449 (PRJNA852079). RNA of the three further relatives came from plankton and from two crustaceans. The genome of *Amoebophrya* sp. ex *Karlodinium veneficum* (GCA_047430905.1) was used with DNA run SRR1610334 and RNA runs SRR1610332 and SRR1610333. For the second count in coral symbionts and *Polarella*, plastid edits were called against DNA runs SRR2924973, DRR253187, ERR3711294, ERR3569089, and ERR4501174, and fusions came from contigs of public RNA runs.
- **Method:** Open reading frames with a deaminase and at least five repeats were selected from joined contigs, orthologs were identified as reciprocal best matches, and adenosines were ranked at the three-nucleotide spacing. In the amphipod parasite, reads of both strands were pooled, and sites were counted as unedited below 2% G and as edited at 3% or more. These thresholds were chosen before the reads were counted, but after contigs had shown the five unedited sites. Editing in *Hematodinium* was compared with fusion RNA levels by correlation and by slope, and edited sites in *Amoebophrya* were called from DNA-RNA differences. The *H. perezi* test (at least three matches, p below 0.01) and the forecasts, which used *Hematodinium* sp. repeats, were specified in advance.
- **Outputs:** The ortholog, percent identity, base-specifying residues, and first-ranked adenosine were recorded for each gene, and reads with A and G were counted at each site.

### E4. The predicted structure of a related protein suggests that the domain proposed to make these edits resembles bacterial toxin-type deaminases.

The C-terminal domain of the PPR-deaminase fusions was compared with known deaminases by sequence and, for a related protein, by predicted structure. In all 16 *Hematodinium* fusions that were aligned, the domain retains H-x-E and C-x-x-C, the motifs that form the zinc site of deaminases. An earlier survey, which did not describe the repeats, grouped the domains of six fusions with the DYW deaminases that edit cytidine in plants and suggested that such dinoflagellate deaminases may edit chloroplast RNA, perhaps gene-specifically [9]. However, the Pfam DYW profile did not recognize any of the 1,593 sequences in the domain’s family. Instead, the AlphaFold model of one family member, from the dinoflagellate *Polarella*, most closely resembled bacterial toxin-type deaminases (Fig. 5). Bacterial toxins, in turn, are thought to have given rise to other eukaryotic editing deaminases [10]. Moreover, other kinds of repeat-deaminase fusion, including engineered PUF fusions [11] and a PPR-DYW protein of *Diplonema*, participate in adenosine editing, although the plant code does not readily explain the *Diplonema* sites, which other partner proteins are proposed to specify, and the PPR-DYW protein’s deaminase domain has not yet shown activity in assays [5]. Nevertheless, the only evidence that the *Hematodinium* domain may deaminate adenosine is that all the edits paired with fusions are A-to-G, which is partly by construction, because the tests that paired them ranked adenosines alone. When every nucleotide was ranked, an edited adenosine still came first for three to five fusions, depending on the program (about 0.1 expected by chance).

![Predicted structures of a Polarella domain and a bacterial toxin-type deaminase are superposed, showing similar folds with a TM-score of 0.81.](figures/ev-fold-structure.svg)

**Fig. 5.** The predicted fold of a *Polarella* domain resembles a toxin-type deaminase. The model (orange, AlphaFold DB A0A813FCG5, residues 62–262, mean pLDDT 74) is superposed on a predicted bacterial deaminase (gray, AlphaFold DB A0A1Q4R5D6, mean pLDDT 91), with 124 residues aligned. Unaligned parts are pale. The TM-score is 0.81 normalized by the reference’s length and 0.55 by the 201-residue domain’s length. The *Polarella* protein is a relative of the *Hematodinium* fusions, not one of them.

**Limitations.** Predicted resemblance to toxin-type deaminases does not establish adenosine editing, because some target cytidine [12]. The fusions, untested for binding or catalysis, may only mark sites for a partner enzyme, such as the parasite’s predicted ADAR-like deaminase.

- **Data:** AlphaFold Database; UniProt; Pfam
- **Inputs:** The structures were the AlphaFold model of *Polarella* protein A0A813FCG5 (UniProt) and about 2.3 million other AlphaFold models. The sequences were the C-terminal regions of the 16 *Hematodinium* fusions scored by the third repeat-finding program (EukProt v3 EP00397) and 1,593 members of the deaminase family. The Pfam families were PF14424 (toxin-type deaminases), PF14437, PF24120, PF18774, PF14431, PF14432, PF02137, and PF00383. Models with RNA used nine *Hematodinium* sp. fusions, their nine *H. perezi* orthologs (from contigs assembled from the public reads of SRR35964978 with a custom program), and the moss editing factors PPR56, PPR78, and PPR79.
- **Method:** A custom program compared the AlphaFold models and ranked the best match in each Pfam family, including the TadA-like, SsdA, DYW, and ADAR families, by the DALI Z-score formula. The deaminase family was searched with the Pfam DYW profile, and the fusions were searched with the PF14424 profile. Three C-terminal regions were also used as phmmer queries, with reversed sequences as controls. ESMFold2 modeled each fusion with zinc and its predicted target RNA, and a base was counted as lying in the zinc site if it was within 4.5 Å of the zinc with at most 20 clashes.
- **Outputs:** The analyses gave the best structural match in each Pfam family, the sequence matches of each query, and the zinc-site motif of each fusion.

## Validation

_None._

## Follow-ups

*If the dinoflagellate Hematodinium uses pentatricopeptide repeat (PPR)–deaminase fusions to edit adenosines in mitochondrial RNA…*

### Q1. Did chance binding by similar fusions start RNA editing in chloroplasts newly captured by dinoflagellates?

Captured chloroplasts offer a rare view of how genomes come to depend on RNA editing. The dinoflagellate *Karenia mikimotoi* apparently applies its ancestral editing pathway [13] to one such chloroplast, and comparisons among dinoflagellate chloroplasts suggest promiscuous editing followed by selection [14]. Fusions binding foreign RNA by chance could supply that promiscuity, much as an *Arabidopsis* PPR protein edited 33 off-target sites in tobacco [15]. An answer might show whether the inherited editors included fusions that, by masking later G-to-A mutations, became indispensable.

### Q2. Do relatives of this deaminase add amino groups instead, making the U-to-C edits of other dinoflagellates?

Many enzymes remove amino groups from RNA bases, but few are known to add them. Adding one turns U into C, a change that made up 23% of edits [16] in two mitochondrial mRNAs of *Pfiesteria* and two other dinoflagellates. Some plants may use variants of their C-to-U editing domain [17], a deaminase, for this reaction, and designed versions can convert U to C [18] in bacteria. Dinoflagellate fusions whose repeats match U-to-C sites could show whether this chemistry evolved independently in distant lineages.

## Data sources

### D1. *Hematodinium* proteins

Predicted proteins of *Hematodinium* sp. SG-2012 from a culture transcriptome, in EukProt (EP00397)

- [GEMP01](https://www.ncbi.nlm.nih.gov/Traces/wgs/GEMP01)

### D2. *Hematodinium* sp. reads

RNA reads of the *Hematodinium* culture and infected Tanner crabs, and DNA reads of infected crabs (SRR26699472 contains the sister species *H. perezi*)

- [SRR3405005](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405005)
- [SRR3405006](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405006)
- [SRR3405007](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3405007)
- [SRR11548647](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548647)
- [SRR11548660](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548660)
- [SRR11548664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548664)
- [SRR11548669](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548669)
- [SRR11548671](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548671)
- [SRR12689542](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12689542)
- [SRR26699472](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26699472)
- [SRR36713201](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36713201)

### D3. *H. perezi* reads

DNA and RNA reads of *Hematodinium perezi* from infected crabs

- [SAMN32236953](https://www.ncbi.nlm.nih.gov/biosample/SAMN32236953)
- [SRR26699473](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26699473)
- [SRR26413768](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26413768)
- [SRR5814915](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5814915)
- [SRR22965946](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22965946)
- [SRR35964978](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35964978)

### D4. Amphipod parasite reads

RNA of the amphipod *Pseudorchomene* containing a *Hematodinium* relative, and DNA runs sharing its sequences

- [PRJNA852079](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA852079)
- [SRR19909456](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909456)
- [SRR19909451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909451)
- [SRR19909449](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19909449)
- [SRR25569790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25569790)
- [SRR17774020](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17774020)
- [SRR29419580](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29419580)
- [SRR8862801](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8862801)
- [SRR8862654](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8862654)
- [SRR12147761](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12147761)

### D5. Mitochondrial gene sequences

Published DNA and cDNA sequences of *cox1*, *cob*, and *cox3* of *Hematodinium* sp. (HE610721-HE610773)

### D6. Deaminase structure model

AlphaFold model of a *Polarella* member of the deaminase family

- [A0A813FCG5](https://www.uniprot.org/uniprotkb/A0A813FCG5)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [AF-A0A1Q4R5D6](https://alphafold.ebi.ac.uk/entry/A0A1Q4R5D6)

## References

1. Jackson et al. 2012, Genome Biology and Evolution. “The Mitochondrial Genome and Transcriptome of the Basal Dinoflagellate *Hematodinium* sp.: Character Evolution within the Highly Derived Mitochondrial Genomes of Dinoflagellates.” Sequencing of *Hematodinium* sp. mitochondrial DNA and transcripts revealed an amplified, recombined multicopy genome, missing stop codons in *cox1* and *cob*, and extensive mRNA editing. [Link](https://doi.org/10.1093/gbe/evr122)
2. Mungpakdee et al. 2014, Genome Biology and Evolution. “Massive Gene Transfer and Extensive RNA Editing of a Symbiotic Dinoflagellate Plastid Genome.” Sequencing of *Symbiodinium minutum* found nine plastid RNA editing types, one ADAR gene, and about 620 PPR genes, two with DYW deaminase motifs proposed as editing factors. [Link](https://doi.org/10.1093/gbe/evu109)
3. Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” Sequence-similarity searches of *Symbiodinium microadriaticum* and *S. minutum* transcriptomes identified two PPR-like and three ADAR-like candidate RNA editing proteins, unverified in vivo and not stress-regulated. [Link](https://doi.org/10.1371/journal.pgen.1006619)
4. Berdieva et al. 2026, International Journal of Molecular Sciences. “RNA-Binding Proteins in Dinoflagellates.” Reviewing dinoflagellate RNA-binding proteins, putative DYW-type PPRs of *Symbiodinium* and *Breviolum* retained the deaminase zinc motif but lacked the terminal DYW signature, leaving their function unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12787238/)
5. Valach et al. 2026, bioRxiv. “A microeukaryotic PPR-DYW protein supports multisite C- and A-deamination RNA editing.” Silencing the sole *Diplonema papillatum* PPR-DYW protein PPRD1 or its partner DAPX1 reduced C-to-U and A-to-I mitochondrial RNA editing across 110 sites. [Link](https://doi.org/10.64898/2026.09.04.749523)
6. Gray et al. 2025, BMC Genomics. “The mitochondrial proteome of diplonemids: from conventional pathways to eccentric RNA editing and transcript processing.” The *Diplonema* mitochondrial proteome pointed to its sole PPR-DYW protein as a candidate for both C-to-U and A-to-I editing, with other proteins, such as PPR proteins, recognizing the sites. [Link](https://doi.org/10.1186/s12864-025-12233-1)
7. Moreira et al. 2016, Nucleic Acids Research. “Novel modes of RNA editing in mitochondria.” Found 114 C-to-U and A-to-I substitutions in *Diplonema papillatum* mitochondrial transcripts and suggested proteins such as PPR factors for site recognition. [Link](https://doi.org/10.1093/nar/gkw188)
8. Yagi et al. 2013, PLoS ONE. “Elucidation of the RNA Recognition Code for Pentatricopeptide Repeat Proteins Involved in Organelle RNA Editing in Plants.” Analyzing *Arabidopsis* editing PPR proteins, it found residues 1, 4, and ii specify bases one motif per nucleotide, with the last motif four nucleotides upstream of edited C. [Link](https://doi.org/10.1371/journal.pone.0057286)
9. Krishnan et al. 2018, Proceedings of the National Academy of Sciences. “Diversification of AID/APOBEC-like deaminases in metazoa: multiplicity of clades and widespread roles in immunity.” Sequence analysis traced AID/APOBEC-like deaminases across metazoa, dictyosteliids, and algae, inferring early clade division, rapid diversification, and lateral transfer to various algae. [Link](https://doi.org/10.1073/pnas.1720897115)
10. Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Comparative sequence and structure analysis suggested that eukaryotic editing and mutagenic deaminases, including AID/APOBEC-like enzymes, arose through multiple independent acquisitions of bacterial toxin deaminase domains. [Link](https://doi.org/10.1093/nar/gkr691)
11. Han et al. 2022, Nucleic Acids Research. “Programmable RNA base editing with a single gRNA-free enzyme.” A guide-RNA-free editor fusing a programmable human PUF domain to deaminase domains achieved 60–80% A-to-I or C-to-U editing in human cells and worked in mice. [Link](https://doi.org/10.1093/nar/gkac713)
12. Huang et al. 2023, Cell. “Discovery of deaminase functions by structure-based protein clustering.” Clustering deaminases by AlphaFold2-predicted structure and testing them in rice cells found cytidine deamination of single-stranded DNA in five clades, including toxin-type deaminases (PF14424). [Link](https://doi.org/10.1016/j.cell.2023.05.041)
13. Dorrell and Howe 2012, Proceedings of the National Academy of Sciences. “Functional remodeling of RNA processing in replacement chloroplasts by pathways retained from their predecessors.” Transcripts were extensively edited in the replacement chloroplast of *Karenia mikimotoi* but not in that chloroplast’s free-living relatives, indicating a pathway retained from the original chloroplast. [Link](https://doi.org/10.1073/pnas.1212270109)
14. Klinger et al. 2018, Genome Biology and Evolution. “Plastid Transcript Editing across Dinoflagellate Lineages Shows Lineage-Specific Application but Conserved Trends.” A comparison of chloroplast editing across dinoflagellate species supported a model in which editing was applied promiscuously and subsequently shaped by purifying selection. [Link](https://doi.org/10.1093/gbe/evy057)
15. Loiacono et al. 2022, Molecular Biology and Evolution. “Emergence of Novel RNA-Editing Sites by Changes in the Binding Affinity of a Conserved PPR Protein.” When expressed in tobacco, the *Arabidopsis* PPR protein QED1 edited 33 off-target sites in chloroplasts and mitochondria, causing a range of mutant phenotypes. [Link](https://doi.org/10.1093/molbev/msac222)
16. Lin et al. 2002, Journal of Molecular Biology. “Widespread and Extensive Editing of Mitochondrial mRNAS in Dinoflagellates.” In *cox1* and *cob* mRNAs of *Pfiesteria piscicida*, *Prorocentrum minimum*, and *Crypthecodinium cohnii*, 47% of edits were A-to-G, 23% U-to-C, and 17% C-to-U. [Link](https://doi.org/10.1016/s0022-2836%2802%2900468-0)
17. Gutmann et al. 2019, Molecular Plant. “The Expansion and Diversification of Pentatricopeptide Repeat RNA-Editing Factors in Plants.” A survey of plant PPR proteins identified a clade of variants of the C-to-U editing domain, DYW, as strong candidates for U-to-C editing factors. [Link](https://doi.org/10.1016/j.molp.2019.11.002)
18. Ichinose et al. 2022, Communications Biology. “U-to-C RNA editing by synthetic PPR-DYW proteins in bacteria and human culture cells.” Three of seven designed DYW domains, modeled on proteins of seedless plants and fused to PPR repeats, converted targeted uridine to cytidine in bacteria and human cells. [Link](https://doi.org/10.1038/s42003-022-03927-3)

## Related conjectures

- [174. Pseudouridine synthase fusion proteins may mediate site-specific G-to-C editing of chloroplast mRNAs in coral algae](../../02-gene-editors/174-g-to-c-rna-editing-in-coral-algae/conjecture.md)
- [93. Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA](../../03-splicing/093-insertional-rna-editing-in-amoebae/conjecture.md)
- [84. Hundreds of helical-repeat proteins may each specify one T-to-G change in a peat protist’s mitochondrial RNA](../../02-gene-editors/084-repeat-proteins-and-rnadna-differences/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/142

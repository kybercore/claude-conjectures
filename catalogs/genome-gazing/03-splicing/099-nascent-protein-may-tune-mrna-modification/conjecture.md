---
id: 99
title: "Nascent proteins of some dinoflagellates may influence which guanines are modified in their own mRNAs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "Code and translation", "Marine", "RNA editing and modification", "Genetic code and translation", "Modified bases", "Algae", "RNA modification", "Translation", "nascent chain", "reverse-transcriptase signature", "dinoflagellates", "dinoflagellates (chiefly Effrenium voratum, Karlodinium ballantinum)", "Plants and algae", "Genes and RNA", "Proteins", "RNA reads", "DNA reads"]
related: [142, 90, 86, 11]
version: 3
released_at: "2026-12-17T16:19:52Z"
source: "https://conjectures.claude.com/genome-gazing/99"
---

# 99. Nascent proteins of some dinoflagellates may influence which guanines are modified in their own mRNAs

## Teaser

In three dinoflagellates, RNA-seq reads occasionally skip certain guanines, a possible sign of modification, especially when upstream codons specify arginine and aromatic residues.

## Significance if true

The genetic code carries information in one direction, from mRNA to protein, and a nascent protein is not known to alter the bases that encode it. If the conjecture is correct, the amino acids of a nascent soluble protein in some dinoflagellates would promote or suppress the modification of certain guanines farther along its mRNA. The mRNA would then acquire a partial chemical record of the protein being made. A second code could therefore run from protein back to RNA.

## Summary

Nascent proteins can trigger the decay of their mRNAs [1][2][3], but protein sequence is not known to be copied into nucleic acid [4], except by a few enzymes whose residues select nucleotides [5]. RNA-seq reads from three dinoflagellates now link protein composition to a possible sign of mRNA modification. These reads occasionally skip the final guanine of certain codons, as can happen when reverse transcriptase meets a modified base. In mRNAs of soluble proteins, skipping increased with arginine and aromatic residues encoded far enough upstream to have left the ribosome. A score that sums such effects, fitted in *Effrenium voratum*, strongly predicted skipping in *Karenia brevis* and *Karlodinium ballantinum*. In the later parts of *K. ballantinum* genes, the top-scoring 5% of AUG sites were skipped 22 to 25 times as often as the bottom 5%. In these dinoflagellates, the amino acids of a nascent soluble protein may thus tune a chemical modification of guanine in its own mRNA (Fig. 1a).

![Three ribosomes compare a typical cell, where mRNA encodes protein, with dinoflagellates, where nascent arginine and aromatic residues may also promote, and acidic residues and glutamine may suppress, modification of a guanine that RNA-seq reads occasionally skip, above bar charts showing that skips mainly track upstream residues and concentrate in the translated frame.](figures/figure.svg)

**Fig. 1.** In some dinoflagellates, nascent soluble proteins may tune guanine (G) modification in their own mRNAs. (a) RNA-seq reads occasionally (about 1% in the top-scoring class) lack the final G of internal AUG or GUG codons followed by G. These G skips may signal a modification that would be promoted (arginine, aromatic) or suppressed (acidic, glutamine) by residues (circles) encoded upstream (blue arrows). Dashed elements are proposed. (b) *Karlodinium ballantinum* mRNA sites are scored by summing the fitted effects of upstream residues on skipping. The highest-scoring (arginine, aromatic) and lowest-scoring (acidic, glutamine) classes have 8,779 and 107 skips per million reads, respectively. Scoring downstream residues, which are not yet translated and serve as a control, gives 3,059 and 1,632 skips per million reads. Upstream base composition remains a strong rival explanation. (c) Past codon 400, *Effrenium voratum* sites in the translated frame have 4,761 skips per million reads, compared with 23 and 38 for the same triplets in the other two frames (control), so skipping appears to require translation.

## Outcome

_None._

## Evidence

### E1. RNA-seq reads from *Effrenium voratum* occasionally skip a guanine that its DNA reads retain, and these skips depend on the reading frame.

Some RNA-seq reads lack the final G of AUG and GUG triplets followed by another G (Fig. 1a), as can happen when reverse transcriptase skips a modified base. At in-frame triplets of this kind in one *E. voratum* isolate, the G was missing from 407 RNA reads per million but from only 7 DNA reads per million. DNA reads from another culture and from deeper Illumina sequencing also retained the G, arguing against a genomic deletion in these samples. In other RNA-seq runs, skips were concentrated where the triplet is translated as a codon. Past codon 400, these in-frame sites had 4,761 skips per million reads, compared with 23 and 38 in the other two frames (Fig. 1c). A modified base can also stop reverse transcriptase, so that reads start just downstream of it, as rRNA controls showed. In eight datasets, the most-skipped in-frame sites had a 1.19- to 1.41-fold excess of such read starts, whereas out-of-frame sites did not. The frame bias could arise if Gs were modified everywhere but then cleared wherever they block ribosomes. In that case, skips should persist in untranslated regions, yet they stayed near background in the 3′ untranslated regions of both *E. voratum* and *Karlodinium ballantinum*. Skipping therefore appears to require translation of the site.

**Limitations.** Skips alone do not establish guanine modification, because they could reflect RNA damage or library artifacts. Untranslated regions in *E. voratum* showed excess skips unless strain-specific alleles were removed, and DNA–RNA sample matching was uncertain.

- **Data:** *Effrenium voratum* genomic DNA (D3)
- **Inputs:** Isolate rt-383, matched by sample title (5,164 sites): DNA run ERR11217402, whose description names isolate RCC1521, and parts of RNA-seq runs ERR11217403 and ERR11217404. Presumed matched culture: Hi-C run ERR15799815 and RNA-seq run ERR15799816 (filed as *Cladocopium goreaui* but matching *E. voratum*). Deeper DNA data (4,237 sites with top upstream amino acid scores): ERR11217397, ERR11217401, and ERR11217402 (Illumina, two isolates) and ERR13917242–44, ERR15772542–46, and DRR658381 (PacBio), with RNA-seq run SRR11855725. Further runs: ERR13925965 (Hi-C) and SRR10426051 (RNA-seq).
- **Method:** A custom program counted DNA and RNA reads with and without the G at in-frame sites. In-frame and untranslated-region sites were counted in the same mRNAs, in 12 RNA-seq runs each from *E. voratum* and *K. ballantinum*. Read starts were counted in both species, 8–20 nucleotides downstream of each site, in a window set from rRNA controls after two datasets were seen. The removal of strain-specific alleles was exploratory.
- **Outputs:** Numbers of DNA reads with and without the G, skips per million RNA-seq reads in each reading frame and in untranslated regions, and the fold excess of read starts.

### E2. RNA-seq reads show that upstream amino acids, or the bases that encode them, predict skipping similarly in two dinoflagellates from different orders.

To test whether the encoded protein predicts skipping, each amino acid was given a weight, its fitted effect on skips downstream. In mRNAs of soluble proteins, skipping increased with arginine and aromatic residues and decreased with acidic residues and glutamine (Fig. 2a). The weights agreed between *E. voratum* and *K. ballantinum* (r = 0.90) and resembled stickiness, the tendency of each residue to promote phase separation [6]. Each site was then scored by summing the weights of the residues encoded upstream of it. When *E. voratum* weights were applied to the later parts of *K. ballantinum* genes, the top-scoring 5% of AUG sites were skipped 22 to 25 times as often as the bottom 5% (interval 11–56; Fig. 2b). The difference was 10- to 14-fold with at most two molecules per site, and 6.6-fold between sites of the same mRNA. Even so, skips reached only about 1% of reads at top-scoring AUG sites. The association between score and skipping was largely confined to in-frame sites, arguing against a sequencing fault. This association could still stem from the codons themselves, which are linked to mRNA stability in other organisms [7][8]. In held-out mRNAs, however, amino acid scores outperformed scores built from bases or from shifted reading frames. Each species’ weights also predicted skips in the other after adjustment for codon bases, codon translation speed, and RNA folding.

![Matching arrows under two dinoflagellates (r = 0.90) show more G skips after arginine and aromatic residues and fewer after acidic residues and glutamine, and two bars show that the top 5% of Karlodinium ballantinum AUG sites, scored with Effrenium voratum weights, are skipped 22 to 25 times as often as the bottom 5%.](figures/ev-transfer-chart.svg)

**Fig. 2.** Upstream amino acids, or their encoding bases, predict G skips (guanines missing from RNA-seq reads) in two dinoflagellates. (a) Weights, each residue’s fitted effect on skipping in mRNAs of soluble proteins, agree between *Effrenium voratum* and *Karlodinium ballantinum*. Arrows show each effect’s direction. (b) AUG sites late in *K. ballantinum* genes were scored by summing the *E. voratum* weights of upstream residues (circles). The top-scoring 5% were skipped 22 to 25 times as often (bracket, with uncertainty interval 11–56) as the bottom-scoring 5% (reference, 1×), although skips reached only about 1% of reads at top-scoring sites.

**Limitations.** Upstream bases, rather than amino acids, could explain skipping, because scores built from bases fit nearly as well. The amino acid effect did not survive adjustment for base composition among sites with identical flanking sequence.

- **Data:** *Effrenium* RNA-seq runs (D1); *Karlodinium ballantinum* RNA-seq (D2); *Karenia mikimotoi* RNA-seq runs
- **Inputs:** *E. voratum*: 167,534 reads with a skip at 50,147 sites in 4,184 mRNAs, from five laboratories. Runs filed as *Karenia mikimotoi* but matching *E. voratum* contigs supplied about 34% of these reads. Further *E. voratum* analyses used SRR11855725–28, SRR11855730–33, and ERR11217399 (refit from raw reads) and PRJDB20335 (strain NIES-2908). *Karlodinium ballantinum*: 53,284 reads with a skip at 22,060 sites in 2,631 mRNAs (SRR33450185–96).
- **Method:** Reads with and without the G were counted by a custom program, as exact matches of about 30 nucleotides. The analysis used sites past codon 200 with at least 20 reads, in mRNAs that encode neither a signal peptide nor a membrane helix. Weights came from a negative binomial regression with terms for position, neighboring codons, upstream AUG sites, and mRNA, and they were summed with distance weighting or, in refits, over a fixed window. The regression used all reads, whereas the 22- to 25-fold comparison counted distinct molecules at AUG sites past codon 440 in three runs. In *E. voratum*, the model with RNA folding and codon translation speed used five runs from three projects. Base composition comprised nine base frequencies by codon position, and sites with identical flanks were unrelated sites, mostly in *E. voratum*, that share 16 nucleotides. Long-read mismatches were modeled within mRNAs (post hoc), and stickiness was selected in an exploratory comparison of 168 scales.
- **Outputs:** Twenty amino acid weights with standard errors for each species, and skips per million reads by score class.

### E3. RNA-seq reads from both dinoflagellates show, most firmly in *E. voratum*, that skipping tracks residues more than about 60 codons upstream, which would have left the ribosome.

By the time a ribosome reaches a site, it has added only the residues encoded upstream, so downstream residues serve as a control. When *K. ballantinum* sites were scored on upstream residues, skips rose from 107 per million reads in the lowest score class to 8,779 in the highest (Fig. 1b). With downstream residues, skips rose only from 1,632 to 3,059 per million, so skipping in this species mainly tracks upstream sequence (Fig. 3b). In both *E. voratum* and *K. ballantinum*, the effect of upstream residues also depended on their distance from the site (Fig. 3a). Residues within about 60 codons had no net effect, whereas those about 155–171 codons away had the strongest effect. Because the exit tunnel holds only 30–35 residues, these distant residues would already lie outside the ribosome. The sensing of emerged residues has a precedent in yeast, where Ssb, an Hsp70 chaperone on the ribosome, binds stretches of nascent protein that are rich in basic and aromatic residues [9].

![A map of a nascent protein leaving a ribosome shows that residues within about 60 codons upstream of the skipped G have no net effect on skipping, whereas those about 155–171 codons upstream, far beyond the 30–35-residue exit tunnel, have the strongest effect, and a slope chart shows that Karlodinium ballantinum skips rise from 107 to 8,779 per million reads with the upstream score but only from 1,632 to 3,059 with the downstream control.](figures/ev-window-chart.svg)

**Fig. 3.** In two dinoflagellates, most firmly in *Effrenium voratum*, G skips (guanines missing from RNA-seq reads) track residues that would have left the ribosome. (a) Zones mark how residues encoded at each distance upstream affect skipping. (b) The residue score sums the fitted effects of residues encoded 80–300 codons upstream or, as a control, equally far downstream, in sequence not yet translated. From the lowest to the highest score class, *Karlodinium ballantinum* skips rose from 107 to 8,779 per million reads with upstream residues, but only from 1,632 to 3,059 with the downstream control.

**Limitations.** The pattern could reflect upstream bases or translation speed [10] rather than direct sensing of nascent protein. Residues 5–79 codons downstream, not yet added by the ribosome, also predicted skips in one *K. ballantinum* count.

- **Data:** *Effrenium* RNA-seq runs (D1); *Karlodinium ballantinum* RNA-seq (D2); *Effrenium* heat runs (D6)
- **Inputs:** Skip counts at 50,147 sites in *E. voratum* and 22,060 sites in *K. ballantinum*, and *E. voratum* RNA-seq from two heat-treatment studies (PRJNA682240 and PRJNA699996).
- **Method:** Residue effects were estimated at each codon distance, in a model that also accounted for the nearest upstream in-frame AUG followed by G. Related genes were compared as orthologs or when they differed upstream of a site flanked by the same three or six nucleotides, and the effect of the score on skipping had to reach z ≥ 4. Each site’s score was also fitted jointly, by Poisson regression, with that of the closest proteins in two other species. Protein structures came from AlphaFold DB and ESMFold2 models. The six-nucleotide rule and the predictions for onset, membrane helices, and surface exposure were specified in advance.
- **Outputs:** Effect of residues on skipping by codon distance in each species, and skips per million reads by score class for the upstream and downstream windows.

### E4. Assembled contigs from nine species encode a candidate G-modifying enzyme with an extra N-terminal region that might sense nascent protein, but upstream residues strongly predict skipping in only three.

Across 470 RNA-seq runs, skipping correlated best with the expression of one gene, whose product is the candidate enzyme. As predicted, a *Symbiodinium linucheae* strain that lacks this gene showed no in-frame excess of skips, unlike a separately sequenced strain that expresses it. Strains of *Karenia brevis* that differ in the gene’s expression showed a similar contrast. The effect of upstream amino acids, in turn, was associated with an extra N-terminal region that the enzyme carries in 9 of 15 species (Fig. 4). Among these nine, skipping in *E. voratum* (z = 14) and *Karlodinium ballantinum* (z = 13) rose strongly with the stickiness of upstream residues, their tendency to promote phase separation [6]. In one *Karenia brevis* run, amino acid weights from *E. voratum* also strongly predicted skips and agreed with weights refitted to that run (r = 0.93). The effect was modest and model-dependent in two more species, rested on few reads in another, and was weak or absent in the remaining three. In the six species where an intact region was not found, adjusted analyses did not detect the effect, even in *Cladocopium goreaui*, which had frequent skips. The region’s presence or absence also predicted the effect correctly in 10 of 11 new datasets. These associations raise a second, more tentative conjecture, that the enzyme senses the nascent protein through its extra region.

![Two stacked bars, beside drawings of a candidate enzyme whose extra region might sense nascent protein, count species by the effect of upstream residues on G skips: of nine species with the extra N-terminal region, the effect is strong in three (Effrenium voratum, Karlodinium ballantinum and one Karenia brevis run), modest in two, rests on few reads in one and is weak or absent in three, and it was not detected in six control species with no intact region found.](figures/ev-enzyme-chart.svg)

**Fig. 4.** Residues encoded upstream strongly predict G skips, guanines missing from RNA-seq reads, in only three dinoflagellate species. The upper bar counts nine species whose candidate G-modifying enzyme has an extra N-terminal region that might sense nascent protein. The effect of upstream residues was strong in three, was modest and model-dependent in two, rested on few reads in one, and was weak or absent in three. The lower bar counts six control species, in which no intact region was found. Adjusted analyses detected no effect in these species, although five had too few reads to exclude weak effects.

**Limitations.** The unassayed enzyme could protect sites that have lost guanine [11] rather than modify the base. The gene’s link to skipping is loose: the correlation ranked 33rd in held-out runs, and some runs or strains contradicted it.

- **Data:** Dinoflagellate RNA-seq runs; *Symbiodinium* sp. D2 (D5); Shared-sample RNA-seq (D4)
- **Inputs:** Species with the region (reads with a skip): *E. voratum* (167,534), *K. ballantinum* (53,284), *K. veneficum* (21,457), *Karenia brevis* strain SP1 (12,331; SRR22732611), *S. linucheae* (3,488), a culture filed as *Karenia papilionacea* (2,602), *Freudenthalidium endolithicum* (1,810), *Durusdinium* (703), and *Paragymnodinium* (81). Species without it: *C. goreaui* (78,554), *Fugacium* (809), *Freudenthalidium heronense* (770), *Polarella* (732), and two *Amoebophrya* (751 and 1,960). Further data: *Symbiodinium* sp. D2 (388; ERR14792885) and 12 samples containing both *C. goreaui* and *Durusdinium* (PRJNA1380963).
- **Method:** Public contig assemblies were searched for the region by local alignment, and the dual OB-fold domain in the enzyme’s core was predicted with ESMFold2. A truncated contig suggested that *S. linucheae* lacks the region, but this species was counted as encoding it after its skips were examined. In each species, skips within mRNAs were regressed on the summed stickiness of upstream residues, adjusting for reading frame and nucleotides. Correlates of skipping were ranked in 470 runs and again in 137 held-out runs. Predictions for new datasets were made from contigs and specified in advance.
- **Outputs:** For each species, the presence or absence of an intact region, and the slope and z value of the upstream score within mRNAs.

## Validation

_None._

## Follow-ups

*If nascent soluble proteins of some dinoflagellates tune guanine modification in their own mRNAs…*

### Q1. Does a nascent protein that misfolds trigger more modification of its own mRNA?

An mRNA that is translated smoothly but yields a misfolded protein is hard for a cell to identify. Folding buries many of the aromatic residues that appear to promote modification, whereas misfolding could leave them exposed. In fission yeast, the unfolded protein response degrades selected mRNAs instead of driving transcription [12], and acting on mRNA might also suit dinoflagellates, which show minimal transcriptional regulation [13]. An answer could reveal a surveillance system that judges each mRNA by whether its own protein folds.

## Data sources

### D1. *Effrenium* RNA-seq runs

Public RNA-seq runs of *Effrenium* used for G-skip counts (SRR11855725-28, SRR11855730-33)

- [ERR11217399](https://www.ebi.ac.uk/ena/browser/view/ERR11217399)

### D2. *Karlodinium ballantinum* RNA-seq

Twelve polyA RNA-seq runs of *Karlodinium ballantinum* (SRR33450185-96)

### D3. *Effrenium voratum* genomic DNA

Whole-genome and Hi-C (ERR15799815) DNA reads of *Effrenium voratum*

- [ERR11217402](https://www.ebi.ac.uk/ena/browser/view/ERR11217402)
- [ERR15799815](https://www.ebi.ac.uk/ena/browser/view/ERR15799815)
- [ERR11217397](https://www.ebi.ac.uk/ena/browser/view/ERR11217397)
- [ERR11217401](https://www.ebi.ac.uk/ena/browser/view/ERR11217401)

### D4. Shared-sample RNA-seq

Twelve runs containing both *Durusdinium* and *Cladocopium goreaui*

- [PRJNA1380963](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1380963)

### D5. *Symbiodinium* sp. D2

RNA-seq run of *Symbiodinium* sp. D2 used for a forecast test

- [ERR14792885](https://www.ebi.ac.uk/ena/browser/view/ERR14792885)

### D6. *Effrenium* heat runs

*Effrenium* RNA-seq from two heat-treatment studies (PRJNA699996 at 32 and 26 °C)

- [PRJNA682240](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA682240)
- [PRJNA699996](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA699996)

## References

1. Lin et al. 2019, Science. “TTC5 mediates autoregulation of tubulin via mRNA degradation.” Identified TTC5 as a ribosome-associated factor that recognizes nascent tubulin N-termini and, when free tubulin is in surplus, causes the encoding mRNAs to decay during translation. [Link](https://doi.org/10.1126/science.aaz4352)
2. Karamyshev et al. 2014, Cell. “Inefficient SRP Interaction with a Nascent Chain Triggers a mRNA Quality Control Pathway.” Secretory proteins whose mutant signal sequences failed to bind SRP had nascent chains contact Ago2, triggering specific degradation of their mRNAs (RAPP) in human cells. [Link](https://pubmed.ncbi.nlm.nih.gov/24439374/)
3. Burke et al. 2022, Nature Communications. “A nascent peptide code for translational control of mRNA stability in human cells.” A massively parallel dipeptide-repeat assay in human cells showed mRNA destabilization was driven mainly by combinations of bulky and positively charged residues, with beta-strand peptides slowing ribosomes and lowering mRNA. [Link](https://doi.org/10.1038/s41467-022-34664-0)
4. Koonin 2012, Biology Direct. “Does the central dogma still stand?” Found no known reverse translation system in any organism, yet argued that prion-mediated and look-ahead assimilation of protein variation transfers information stochastically to the genome. [Link](https://doi.org/10.1186/1745-6150-7-27)
5. Wang et al. 2026, bioRxiv. “Coordinated synthesis of double-stranded DNA by a dual reverse transcriptase immune system.” Reported RNA- and protein-templated DNA synthesis by a bacterial reverse transcriptase system. [Link](https://doi.org/10.64898/2026.05.04.722794)
6. Tesei et al. 2021, bioRxiv. “Accurate model of liquid-liquid phase behaviour of intrinsically-disordered proteins from optimization of single-chain properties.” Optimizing residue stickiness (λ) parameters against single-chain properties yielded models assigning arginine and tyrosine larger λ values than earlier HPS-type scales, consistent with their role in phase separation. [Link](https://doi.org/10.1101/2021.06.23.449550)
7. Koutmou et al. 2015, eLife. “Ribosomes slide on lysine-encoding homopolymeric A stretches.” Identical polylysine encoded by AAA rather than AAG codons cut protein output and, via ribosome sliding on poly(A), triggered Upf1-dependent mRNA decay in *S. cerevisiae*. [Link](https://doi.org/10.7554/elife.05534)
8. Forrest et al. 2020, PLoS ONE. “Codon and amino acid content are associated with mRNA stability in mammalian cells.” Codon and amino acid content were associated with mRNA stability in mammalian cells. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7018022/)
9. Döring et al. 2017, Cell. “Profiling Ssb-Nascent Chain Interactions Reveals Principles of Hsp70-Assisted Folding.” Profiling of the ribosome-associated Hsp70 Ssb on nascent chains showed repeated binding-release cycles at degenerate motifs enriched in positively charged and aromatic residues. [Link](https://doi.org/10.1016/j.cell.2017.06.038)
10. Charneski & Hurst 2013, PLoS Biology. “Positively Charged Residues Are the Major Determinants of Ribosomal Velocity.” Reanalyzing *Saccharomyces cerevisiae* ribosome footprints, positively charged nascent residues slowed ribosomes additively with cluster size, whereas rare codons did not and mRNA structure contributed marginally. [Link](https://doi.org/10.1371/journal.pbio.1001508)
11. Pfam entry PF22557 (DuOB), after Burroughs & Aravind 2023, NAR Genomics and Bioinformatics 5:lqad029. The domain is suggested to cross-link to abasic sites in DNA through its conserved cysteine. [Link](https://www.ebi.ac.uk/interpro/entry/pfam/PF22557/)
12. Kimmig et al. 2012, eLife. “The unfolded protein response in fission yeast modulates stability of select mRNAs to maintain protein homeostasis.” In *Schizosaccharomyces pombe*, which lacked a transcriptional unfolded protein response, the stress sensor Ire1 initiated selective decay of a subset of mRNAs at the endoplasmic reticulum. [Link](https://doi.org/10.7554/elife.00048)
13. Li et al. 2024, EMBO Reports. “Abundant mRNA m1A modification in dinoflagellates: a new layer of gene regulation.” In dinoflagellates, noted for minimal transcriptional regulation, levels of another mRNA modification, N1-methyladenosine, correlated negatively with translation efficiency. [Link](https://doi.org/10.1038/s44319-024-00234-2)

## Related conjectures

- [142. A parasitic dinoflagellate may use the plant PPR code to select adenosines for mitochondrial RNA editing](../../02-gene-editors/142-candidate-mitochondrial-rna-editors/conjecture.md)
- [90. Some gut phages may use codon choice to space chemical marks along one DNA strand](../../01-genetic-codes/090-strand-specific-phage-dna-modification/conjecture.md)
- [86. *Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide](../../01-genetic-codes/086-uag-as-alanine-with-a-1-shift/conjecture.md)
- [11. Some *Bacteroides* with a predicted defense cassette may bear an unidentified DNA modification at RGATCY sites](../../01-genetic-codes/011-dna-modification-in-bacteroides/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Nascent proteins of some dinoflagellates may influence which guanines are modified in their own mRNAs (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/99

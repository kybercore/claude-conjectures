---
id: 319
title: "Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Invertebrates", "Chromosome biology", "Mobile elements", "DNA/RNA binding", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "DNA-binding proteins", "Transposons", "Chromosomes", "Molecular evolution", "Protein–DNA recognition", "transposase", "residue-to-base code", "nucleosome", "hATm DNA transposons of animals; sponge P, Chapaev and Kolobok elements", "Animals", "Proteins", "Evolution", "Genomes", "Structures", "DNA reads"]
related: [262, 135, 21, 301]
version: 1
released_at: "2026-12-17T16:22:12Z"
source: "https://conjectures.claude.com/genome-gazing/319"
---

# 319. Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome

## Teaser

Across 5,408 transposon families, residues at opposite ends of the helix covary with bases 80 bp apart, the length of one turn around a nucleosome.

## Significance if true

A DNA-binding domain is usually thought to read one continuous stretch of bases. Wrapping DNA into nucleosomes can hinder such reading, but it also places distant sequences side by side, an arrangement already proposed as a recognition platform for a single DNA-binding ligand and bound by a synthetic one [1]. If the conjecture is correct, the transposases of hATm, a group of animal transposons, would read two such sequences with a single α-helix. The nucleosome would thus assemble the binding site rather than obstruct it. More generally, chromatin could contain protein-binding sites that assays on naked DNA miss.

## Summary

DNA makes about 1.7 turns around a nucleosome, so sequences about 80 bp apart become neighbors [1]. Many human transcription factors recognize nucleosome-specific motifs [2], and some read both turns, using two subunits [3] or, in simulations, two domains [4]. Such long-spaced motifs were proposed as targets for experimental search [4]. Long recognition helices were proposed as possible binders of both turns [3], but whether one domain can read bases on both turns is unknown. Alignments of 5,408 animal hATm transposon families now reveal a candidate, a predicted α-helix of the transposase. Residues at opposite ends of this helix covary with bases in two DNA motifs, and the residue–base pairings resemble those of zinc fingers. Such covariation can indicate direct contact, yet the two motifs lie a full 80 bp apart. This spacing, conserved in 192 of 224 hATm clades, would place the motifs on adjacent turns of a nucleosome. Structural models suggest that the helix can span these turns. This single helix may therefore read two distant motifs that a nucleosome brings side by side (Fig. 1a).

![A typical domain reads one DNA motif, whereas the two ends of one hATm transposase helix covary with motifs 80 bp apart that a proposed nucleosome brings side by side under the helix, above bars for residue–base covariation and the conserved 80-bp spacing.](figures/figure.svg)

**Fig. 1.** One predicted α-helix of animal hATm transposases may read two DNA motifs that a nucleosome brings together. (a) Whereas a typical DNA-binding domain reads one motif, helix residues 70 and 88 covary (change together in evolution) with bases in two motifs 80 bp (one nucleosomal turn) apart. The same DNA may wrap around histones (dashed arrow). Dashed outlines mark proposed structures. Binding has not been measured, and most tests of histone involvement failed. (b) Bars show how often changes in both residue and base between sister transposon families fit pairing rules, such as asparagine (Asn) with adenine (A). Only changes that unambiguously follow or break a rule are counted. Rules learned at the covarying bases fit 494 of 589 changes (84%), whereas control rules learned at adjacent bases fit 64%. (c) A motif spacing of 80 bp (one turn) fits best in 192 of 224 hATm clades, and other spacings fit best in the remaining 32.

## Outcome

_None._

## Evidence

### E1. Alignments of 5,408 hATm families show that residues at opposite ends of one predicted transposase α-helix covary with bases in two motifs 80 bp apart.

To identify possible protein–DNA contacts, hATm transposases and the transposon ends that they bind were searched for residues and bases that change together in evolution. After correction for shared ancestry, residue 70 at one end of a predicted α-helix covaried with a base in one DNA motif, and residue 88 at the other end of the helix covaried with a base in a second motif (Fig. 2a). These two associations followed a code that combines three residue–base pairings known from zinc fingers (Asn–A, His–G, and Asp–C) with a fourth (Ser88–C). This code fit 720 of the 846 cases in which sister families differed in both residue and base (paired changes; Fig. 2b). In a blind reanalysis of the same alignments, a program given neither the code nor the positions ranked the two associations highest among 8,810 residue–base combinations. Trained on half of the host genera, the program also learned rules that included all four pairings, and these rules fit 494 of 589 unambiguous paired changes (84%) in the other half (Figs. 1b, 2b). This fit was motif-specific, falling to chance when each residue was tested against the other motif (Fig. 2a). Each end of the helix may therefore contact a different motif.

![Arrows link residues 70 and 88 of a predicted hATm transposase helix to bases in two DNA motifs 80 bp apart, with only a chance fit to the other motif, beside bars in which a code of Asn–A, His–G, Asp–C and Ser88–C fits 85% of unambiguous paired changes and rules learned blind fit 84%, against 64% for control rules at adjacent bases.](figures/ev-covariation-chart.svg)

**Fig. 2.** Residues at opposite ends of a predicted hATm transposase α-helix covary with bases 80 bp apart. (a) Arrows link covarying positions. Crossed lines mark controls testing each residue against the other motif. (b) In paired changes, sister families (paired without reuse, closest first) differ in both residue and base. The four-pairing code fits 720 of 846 changes. Rules learned blind, given neither code nor positions, fit 494 of 589 changes in held-out host genera, whereas control rules learned at adjacent bases fit 149 of 233. All bars count only changes that unambiguously follow or break the code or rules.

**Limitations.** Covariation alone does not show protein–DNA contact and could partly reflect shared ancestry. Nonautonomous elements not derived from their host’s hATm transposon fit the code no better than chance, and distant hATm relatives showed no clear covariation.

- **Data:** NCBI GenBank and RefSeq (D1); Animal genome assemblies
- **Inputs:** The alignments covered the transposon ends and the transposase’s N-terminal helical domain (residues 11–125) in 5,408 families of hATm, a group within the hAT superfamily. These families came from 703 of the 2,503 animal assemblies searched in NCBI GenBank and RefSeq and spanned 660 host genera. The blind reanalysis paired families without reuse, closest pairs first: 2,704 pairs in its first test, and pairs formed anew within each half of the genera (2,651 and 2,757 families) for the ranking and the rule counts. The distant relatives were 92 hAT families that retain two motifs (29 genera; genomes released by February 2026).
- **Method:** Transposases were clustered into families at 90% protein identity, and mutual closest homologs were treated as sister families. Custom programs scored covariation between residues and bottom-strand bases. The blind reanalysis accepted a rule if at least 30 families had the amino acid and at least half of them shared one base. A change followed the rules if swapping the two families’ bases worsened the fit, broke them if swapping improved the fit, and was otherwise ambiguous. Residue–base combinations with at least 40 unambiguous changes were ranked by a post hoc statistic, (following − breaking)/√(following + breaking). The other criteria were preset, although the positions and counts were already known; the separate counts among close homologs and the analysis of the new collection had no preset criteria. In the distant relatives, the equivalent residues had to give two of the five strongest associations.
- **Outputs:** For each residue–base combination and control, changes were counted as following the learned rules, breaking them, or being ambiguous.

### E2. Aligned transposon ends show that the 80-bp spacing is conserved in most hATm clades and that some other transposon groups have similar spacings.

Because a nucleosome would fix the distance between the two covarying DNA motifs, their spacing was compared among 224 hATm clades. In 192 of them, the best-fitting spacing was 80 bp, the length of one nucleosomal turn (Figs. 1c, 3a). This value was not imposed by the search method, as it also emerged when each motif was aligned separately. In keeping with a fixed spacing, insertions and deletions were less frequent between the motifs than beside them (0.64 versus 1.2–2.0 per 100 bp; Fig. 3b). Such conservation argues against binding of naked DNA by two protein modules on a flexible tether, which would allow the spacing to vary. Similar spacings also occurred in other transposon groups, including selected Kolobok elements (15 of 24 clades), P elements, and Chapaev elements. In sponge P elements, one basic peptide within the transposase covaried with motifs 78 bp apart, and in Chapaev elements, two domains covaried with motifs 76 bp apart (Fig. 3a). In both cases, the DNA around the motifs matched the sequence preferences of the histone octamer (correlations of 0.72 and 0.62, versus at most 0.23 at other positions). Covariation with two motifs about one nucleosomal turn apart is thus not unique to hATm.

![Under one 80-bp nucleosomal turn, maps show two motifs 80 bp apart in 192 of 224 hATm clades, 78 bp apart in sponge P elements and 76 bp apart in Chapaev elements, and bars show fewer indels between the hATm motifs than beside them.](figures/ev-spacing-chart.svg)

**Fig. 3.** Most hATm transposon clades conserve an 80-bp spacing between two DNA motifs that covary with transposase residues. (a) Motif spacings in hATm transposons, sponge P elements, and Chapaev elements, shown between box centers, are compared with one turn of DNA around a nucleosome. The hATm spacing is the best fit in 192 of 224 clades, although individual transposon ends often deviate from it. (b) In hATm, insertions and deletions (indels) number 0.64 per 100 bp between the motifs, compared with a range of 1.2–2.0 in the DNA beside them (control).

**Limitations.** A conserved spacing need not reflect a nucleosome, because a rigid protein bridge would also fix the distance. The hATm sequence lacked expected nucleosome signatures, such as 10-bp A/T periodicity between the motifs.

- **Data:** NCBI GenBank and RefSeq (D1); Prokaryotic insertion sequences; NCBI Gene (D5)
- **Inputs:** The hATm data were 7,836 aligned transposon ends and 224 clades of six or more families (clustered from an extended set of 5,943 families). The comparisons used sponge relatives of the structurally characterized *Drosophila* P element [5], Chapaev families, 2,931 Kolobok families selected by sequence pattern and 4,838 prokaryotic insertion sequences. The five further transposon groups were Tc1, mariner, pogo, piggyBac, and Sola2 (17,136 families; genomes released by February 2026). In birds and reptiles, the host genes with a hATm-related domain included LOC424740, LOC100218598, LOC103278222, and LOC102946037.
- **Method:** Custom programs looked for the base predicted from residue 70 at each distance from base +56. The spacing in individual ends was measured by aligning the first motif alone (5,108 ends), and again by aligning each motif alone at any separation of 40–120 bp (2,187 ends). Enrichment of motif pairs 72–81 bp apart was tested against four neighboring distance bins (for Kolobok, 70–81 bp and two bins). The expectations for spacing, A/T periodicity and enrichment were preset. In an exploratory analysis without a threshold, DNA sequence was correlated with octamer preference matrices at each candidate nucleosome center.
- **Outputs:** The analyses gave motif spacing per end and clade, fit to the code per distance, insertion and deletion rates per DNA segment, and motif-pair counts per transposon group.

### E3. Structural models suggest that the transposase helix can span both DNA turns of a nucleosome, although unrestrained models rarely place it on both covarying bases.

Two kinds of modeling tested whether the helix can span both DNA turns, as some proteins do [6][7][8][9] and long helices were proposed to do [3]. First, structures of the helix-containing domain bound to a nucleosome were predicted without restraints. When the nucleosome carried the Widom 601 positioning sequence, the helix spanned the turns in 84 of 90 models, whereas control DNA-binding domains did so in only 2 of 15 (Fig. 4). In 59 of the 90 models, the helix lay in the major grooves proposed for the two motifs. When the nucleosome instead carried the domain’s cognate transposon end, the helix spanned the turns in 15 of 18 models, versus 8 of 18 with another family’s end. However, the helix never contacted both covarying bases of the cognate end (Fig. 4). Second, an AlphaFold model of the domain was fitted rigidly to nucleosome structures, with the covarying residues restrained to bases at a range of positions and spacings. Of these placements, the proposed one (±1 bp) ranked among the best 5% in both of the structures in which placements were ranked. The other six structures favored a spacing of 80 or 81 bp, in line with that of the motifs. Together, these models suggest that nucleosome geometry would allow one helix to reach both motifs.

![Bars on one scale, beside two nucleosome drawings, show that the hATm transposase helix spans both DNA turns in 84 of 90 models on Widom 601 DNA, plain (18) or with hATm motifs written in (72), versus 2 of 15 for control domains on plain 601, and in 15 of 18 on its own transposon end (another family’s end, 8 of 18). Residues 70 and 88 both touch exactly their covarying bases, or their positions, in only 8 of 90 (within one base, 40) and 0 of 18.](figures/ev-structures-chart.svg)

**Fig. 4.** Unrestrained, low-confidence models suggest that the hATm transposase helix can span both DNA turns of a nucleosome. At top, the helix spans both turns in 84 of 90 models on Widom 601 positioning DNA, plain (18) or with hATm motifs written in (72), and in 15 of 18 on its own transposon end (another family’s end, 8 of 18). On plain 601, the helix spans both turns in 17 of 18 (other DNA-binding domains, 2 of 15). The bottom panel counts models with residues 70 and 88 both touching their covarying bases, which vary with helix residues across transposon families. These two residues both touch exactly their bases’ positions in 8 of the same 90 models (within one base, 40), including 3 of 18 on plain 601, and in none of 18 on the helix’s own end.

**Limitations.** Low-confidence structural models alone do not show that the transposase binds nucleosomes. The helix-containing domain also bridged two naked DNA duplexes in most predictions and fit them as well as it fit a nucleosome.

- **Data:** AlphaFold DB (D2); Protein Data Bank (D3)
- **Inputs:** Structure predictions used ten homologous hATm domains (six of them on nucleosomes) and five control DNA-binding domains. The nucleosomes were built from histone cores and either Widom 601 DNA or 145 bp of transposon end. For the hATm domains, 601 was used unmodified or with two stretches of transposon end, 13 and 14 bp, one over each motif, written into it (the domain’s own, another family’s, or its own with one or both stretches shifted by 5 bp); the control domains were modeled on unmodified 601. AlphaFold DB model A0A6G0TTW6 was fitted to eight nucleosome structures (PDB entries 3LZ0, 3UT9, 3AFA, 7OHC, 6T79, 2NZD, 5AV9, and 1KX5).
- **Method:** Domains were co-folded in OpenDDE with nucleosomes (three seeds per input) or naked duplexes, and a custom program recorded their contacts. The helix was counted as spanning if its two ends lay within 10 Å of major grooves on different turns. The proposed grooves were those of bases −26 to −22 and +54 to +58. Rigid fits were scored at each spacing, with displaced restraints and right-handed wrapping as controls. Side chains were fixed in the initial fit, and a second program then fitted all eight structures, with restraint lengths and strands chosen post hoc. Criteria were preset for the initial fit, for base contacts and for the Widom 601 models, whereas the count of spanning models on transposon ends was exploratory.
- **Outputs:** Each predicted model was scored for spanning, groove pair, base contacts, histone contacts, and confidence. The rigid fits gave a deviation for each position and spacing of the bases.

### E4. Chromatin and whole-genome sequencing data show periodic nuclease cuts and fragment ends at hATm ends, as on wrapped DNA, but do not show a nucleosome positioned on the motifs.

Public chromatin and whole-genome libraries were examined for signs of a nucleosome at hATm transposon ends. One possible sign is periodic cutting, because wrapped DNA is cut on its exposed face about every 10 bp. In mosquitoes, micrococcal nuclease cuts recurred every 10.2 bp at hATm ends and in the flanking host DNA, as did fragment ends in whole-genome libraries whose nucleosomal ladder is inferred to reflect cutting of chromatin before DNA extraction. This periodicity was stronger than in controls such as naked DNA (amplitude 0.14–0.29 versus 0.02–0.06). The position (phase) of the periodic cuts and fragment ends also indicates which face of the DNA is exposed. Averaged over 23 related hATm families from three mosquito species, this phase matched the one expected for the proposed nucleosome. In these families, the major grooves at both covarying bases thus appear to face outward, where the transposase helix could reach them. A nucleosome positioned on the motifs should also leave an excess of nucleosome-sized fragments there. However, such fragments reached only 1.0–1.8 times background in mosquitoes, were depleted in ctenophores, and were not enriched in cuttlefish, squid, or silkworm. Libraries from three phyla therefore did not show a positioned nucleosome.

**Limitations.** Periodic cutting does not identify any bound protein, because other repeat ends show it too. Only two of nine histone-involvement tests, both merely geometric fits, gave the predicted result, and none of five further tests did.

- **Data:** Sequence Read Archive (D4); Micro-C chromatin data
- **Inputs:** The 82 Sequence Read Archive runs came from five mosquito species and six other animals. The mosquitoes were *Aedes aegypti* (23 runs), *A. albopictus* (5), *A. japonicus* (3), *Culiseta annulata* (6), and *Culex pipiens* (3). The others were *Hydra vulgaris* (14), *Schmidtea mediterranea* (12), *Ephydatia muelleri* (7, including SRR28164559 to SRR28164562), *Sepia officinalis* (4), *Euprymna scolopes* (3), and *Octopus bimaculoides* (2). Silkworm runs and Micro-C data from the ctenophores *Hormiphora* and *Mnemiopsis* were also used.
- **Method:** Read starts (cuts and fragment ends) and fragment midpoints were counted around hATm ends and in flanking DNA. The period and phase of the cuts and fragment ends were fitted after detrending, with the phase calibrated to ±2.5 bp on Widom 601 spike-ins. Micrococcal nuclease digests (*A. aegypti* CUT&RUN) and whole-genome libraries with a nucleosomal ladder (*A. albopictus* and *Culiseta annulata*) were compared with naked DNA, sheared DNA and whole-genome libraries without a ladder (from the same study as those with one). Flank composition and the ends of other repeat families served as further controls. The periodicity was found in an exploratory analysis and then tested on further runs against preset thresholds.
- **Outputs:** Each run and family yielded an amplitude, period and phase for the cuts or fragment ends. Nucleosome-sized fragments were scored for enrichment of their midpoints at the center of the proposed nucleosome.

## Validation

_None._

## Follow-ups

*If one helix of hATm transposases reads two DNA motifs brought together by a nucleosome…*

### Q1. Do silenced hATm transposons jump more readily than expressed ones because their ends stay wrapped?

Hosts silence transposons by packing them into heterochromatin, a defense that a nucleosome-reading transposase could exploit. In *Drosophila* cells, transcription can partly unwrap nucleosomes [10] near gene starts, and similar unwrapping at a hATm end might pull its two motifs apart. Silenced copies may therefore be better substrates where methylation permits binding: methylated *Sleeping Beauty* jumped at least 100-fold more efficiently [11] than the unmethylated transposon in mouse cells, but fully methylated *Ds*, from hATm’s superfamily, could not excise without replication [12] in petunia cells. An answer could reveal a division of labor in which expressed copies supply transposase and silenced copies move.

### Q2. Have birds and reptiles turned the hATm helix into a clamp that holds specific nucleosomes shut?

Nucleosome-binding transcription factors are best known for opening chromatin, but one gripping both DNA turns could do the opposite. A transposase domesticated in primates retains its ancestral DNA-binding specificity [13], as might the hATm-related domain encoded by some bird and reptile genes. If this domain includes the helix, it may act like the synthetic molecule that bridged both turns and stabilized a nucleosome [1] in vitro. An answer might reveal repressors that recognize motifs 80 bp apart and keep the intervening DNA wrapped.

## Data sources

### D1. NCBI GenBank and RefSeq

2,503 animal assemblies searched; 703 hold the 5,408 hATm families; listed is a *Candelabrum cocksii* scaffold with a hATm element

- [OZ005670.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ005670.1)

### D2. AlphaFold DB

Predicted model of the hATm N-terminal helical domain used for the rigid nucleosome fit

- [A0A6G0TTW6](https://www.uniprot.org/uniprotkb/A0A6G0TTW6)

### D3. Protein Data Bank

Eight nucleosome structures (six X-ray, two cryo-EM) used for rigid fits of the helix

- [3LZ0](https://www.rcsb.org/structure/3LZ0)
- [3UT9](https://www.rcsb.org/structure/3UT9)
- [3AFA](https://www.rcsb.org/structure/3AFA)
- [7OHC](https://www.rcsb.org/structure/7OHC)
- [6T79](https://www.rcsb.org/structure/6T79)
- [2NZD](https://www.rcsb.org/structure/2NZD)
- [5AV9](https://www.rcsb.org/structure/5AV9)
- [1KX5](https://www.rcsb.org/structure/1KX5)

### D4. Sequence Read Archive

Public chromatin and whole-genome runs of 11 animal species, plus silkworm and ctenophore runs; listed are *Ephydatia muelleri* Micro-C runs

- [SRR28164559](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164559)
- [SRR28164560](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164560)
- [SRR28164561](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164561)
- [SRR28164562](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28164562)

### D5. NCBI Gene

Host genes retaining the domain in chicken, a finch, an anole and a turtle

- [LOC424740](https://www.ncbi.nlm.nih.gov/gene/?term=LOC424740)
- [LOC100218598](https://www.ncbi.nlm.nih.gov/gene/?term=LOC100218598)
- [LOC103278222](https://www.ncbi.nlm.nih.gov/gene/?term=LOC103278222)
- [LOC102946037](https://www.ncbi.nlm.nih.gov/gene/?term=LOC102946037)

### D6. Pfam

Pfam 39.0 family matching a region beyond the N-terminal domain in some members

- [PF38159](https://www.ebi.ac.uk/interpro/entry/pfam/PF38159/)

## References

1. Edayathumangalam et al. 2004, Proceedings of the National Academy of Sciences. “Molecular recognition of the nucleosomal “supergroove”.” A designed hairpin polyamide dimer bound a nucleosomal supergroove, crosslinking DNA sites about 80 bp apart on adjacent gyres in a 2-Å crystal structure and stabilizing the nucleosome. [Link](https://doi.org/10.1073/pnas.0401743101)
2. Zheng et al. 2026, bioRxiv. “Transcription factors read a second regulatory code in chromatin.” NCAP-SELEX mapping of 269 human transcription factors found many recognizing nucleosome-specific motifs distinct from their naked-DNA sites, read through DNA deformation and histone contacts. Its supplementary motif tables might include a two-part motif. [Link](https://doi.org/10.64898/2026.09.23.753737)
3. Zhu et al. 2018, Nature. “The interaction landscape between transcription factors and the nucleosome.” Screening 220 transcription factors against nucleosomes showed that some preferred sites spanning two DNA gyres, binding each gyre specifically, while others bound the dyad. [Link](https://doi.org/10.1038/s41586-018-0549-5)
4. Tan and Takada 2020, Proceedings of the National Academy of Sciences. “Nucleosome allostery in pioneer transcription factor binding.” In molecular simulations, the two POU domains of Oct4 bound sites about 80 bp apart on adjacent nucleosomal gyres, and such long-spaced motifs were proposed for experimental search. [Link](https://doi.org/10.1073/pnas.2005500117)
5. Ghanim et al. 2019, Nature Structural & Molecular Biology. “Structure of a P element transposase–DNA complex reveals unusual DNA structures and GTP-DNA contacts.” Determined the structure of a P element transposase–DNA complex, revealing unusual DNA structures and contacts between GTP and DNA. [Link](https://doi.org/10.1038/s41594-019-0319-6)
6. Wilson et al. 2019, Nature Communications. “Retroviral integration into nucleosomes through DNA looping and sliding along the histone octamer.” A 3.9 Å cryo-EM structure showed the prototype foamy virus intasome contacting nucleosomal DNA at the integration site and at the opposing gyre, plus the H2A N-terminal tail and the H2B C-terminal helix. [Link](https://doi.org/10.1038/s41467-019-12007-w)
7. Du et al. 2026, bioRxiv. “Transcription factor interactions promote binding to non-cognate DNA sites.” Structural and biochemical work showed Sox2–Sox2 and Sox2–Oct4 interactions bridge nucleosomal DNA gyres, though Sox2 alone could also span gyres via loops or disordered segments. [Link](https://doi.org/10.64898/2026.10.08.757710)
8. Bridges et al. 2026, Acta Crystallographica D. “Cryo-EM structure of ALC1 in an open conformation bound to a PARylated nucleosome.” A 6.6 Å cryo-EM reconstruction of ALC1 on a PARylated nucleosome showed a basic single α-helix spanning both DNA gyres along a super-groove, with DNA interactions unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13224931/)
9. Hicks et al. 2025, Nature Structural & Molecular Biology. “Haspin kinase binds to a nucleosomal DNA supergroove.” Haspin was shown to contact only the DNA of the nucleosome, inserting into a cavity formed by apposed major grooves of two adjacent gyres. [Link](https://doi.org/10.1038/s41594-025-01502-y)
10. Ramachandran et al. 2017, Molecular Cell. “Transcription and Remodeling Produce Asymmetrically Unwrapped Nucleosomal Intermediates.” In *Drosophila* cells, the first nucleosome downstream of transcription start sites formed partly unwrapped intermediates, and reducing RNA polymerase II elongation decreased unwrapping. [Link](https://doi.org/10.1016/j.molcel.2017.11.015)
11. Yusa et al. 2004, Molecular and Cellular Biology. “Enhancement of Sleeping Beauty Transposition by CpG Methylation: Possible Role of Heterochromatin Formation.” In mouse erythroleukemia cells, a CpG-methylated *Sleeping Beauty* transposon was enriched in a heterochromatin mark and moved at least 100-fold more efficiently than an unmethylated one. [Link](https://doi.org/10.1128/mcb.24.9.4004-4018.2004)
12. Ros and Kunze 2001, Genetics. “Regulation of Activator/Dissociation Transposition by Replication and DNA Methylation.” In petunia cells, a fully methylated *Ds* transposon could not excise from a nonreplicating vector, and replication restored excision. [Link](https://doi.org/10.1093/genetics/157.4.1723)
13. Cordaux et al. 2006, Proceedings of the National Academy of Sciences. “Birth of a chimeric primate gene by capture of the transposase gene from a mobile element.” In vitro, the transposase-derived DNA-binding domain of primate SETMAR retained its ancestral specificity for a 19-bp motif in the ends of *Hsmar1* transposons. [Link](https://doi.org/10.1073/pnas.0601161103)

## Related conjectures

- [262. A single histone octamer may bridge the ends of Sola1 transposons through a split nucleosome-positioning sequence](../../06-mobile-dna/262-a-nucleosome-in-two-parts/conjecture.md)
- [135. Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code](../../02-gene-editors/135-a-possible-dna-recognition-code-in-insect/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [301. Bacterial DUF6261 proteins of unknown function may bind the tandem DNA repeats beside their genes](../../02-gene-editors/301-candidate-repeat-binding-proteins-in-bacteria/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some animal transposases may use a single α-helix to read both DNA turns of a nucleosome (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/319

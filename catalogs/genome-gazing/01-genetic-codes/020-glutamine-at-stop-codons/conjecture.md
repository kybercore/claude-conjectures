---
id: 20
title: "Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Invertebrates", "Code and translation", "Freshwater", "Genetic code and translation", "Stop codons", "Codon reassignment", "Germline", "Genetic code", "Translation", "Stop codon readthrough", "Proteogenomics", "Crustaceans", "The amphipod Gammarus fossarum (male testis)", "Animals", "Proteins", "Genes and RNA", "Mass spectra", "RNA reads", "DNA reads"]
related: [182, 74, 86, 224]
version: 6
released_at: "2026-12-17T16:18:54Z"
source: "https://conjectures.claude.com/genome-gazing/20"
---

# 20. Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs

## Teaser

In *Gammarus fossarum* testes, peptides from 18 genes span internal TAA or TAG stops, although the same codons end ordinary proteins.

## Significance if true

The stop codons TAA and TAG normally end translation, although some ciliates read them as glutamine in all their genes. Animal ribosomes can also read through stop codons, but mostly at a single site per mRNA. If the conjecture is correct, the same two codons that end ordinary proteins would be read as glutamine at several sites along certain mRNAs in the testis of an amphipod crustacean. Some animal genes that appear broken by stop codons would thus make proteins longer than the standard genetic code predicts.

## Summary

In flies, readthrough of a single stop can be tissue-specific [1] and can insert glutamine [2]. Readthrough of several stops has been predicted in insects [3], shown (as selenocysteine at TGA) for an oyster selenoprotein [4], and reported (with glutamine insertion) for one sponge gene [5]. The transcriptome of the amphipod *Gammarus fossarum* also includes genes with multiple in-frame TAA or TAG codons (stop-rich genes). A thesis using an earlier *G. fossarum* transcriptome noted that peptides at frame changes or predicted stop codons could not be interpreted [6]. Testis mass spectra from 20 males now reveal peptides that cross these codons, with a residue of glutamine’s mass in place of the stop (Fig. 1a). Such peptides were found for 18 of 119 stop-rich genes, sometimes at more than one stop per gene, but not for any of 1,390 ordinary proteins (Fig. 1b). Testis ribosomes of this species may thus insert glutamine at several successive TAA and TAG stops along one stop-rich mRNA (Fig. 1a).

![In amphipod testis, a ribosome ends an ordinary protein at a stop codon but may pass several TAA and TAG stops on a stop-rich mRNA, adding glutamine at each, above charts of stop-crossing peptides for 18 of 119 stop-rich genes against none of 1,390 ordinary proteins and of a residue mass at the stop that matches glutamine rather than lysine.](figures/figure.svg)

**Fig. 1.** Testis ribosomes of the amphipod *Gammarus fossarum* may insert glutamine at several stop codons along one mRNA. (a) Translation of an ordinary testis mRNA ends at TAA or TAG (octagons), whereas stop-rich testis mRNAs contain several such codons in frame (positions are illustrative). Separate detected peptides (solid) cross these stops with a residue of glutamine’s mass (Gln), suggesting that a ribosome reads through them to make one protein (dashed). (b) Testis mass spectra from 20 males revealed stop-crossing peptides for 18 of 119 stop-rich genes (15.1%) and 0 of 1,390 ordinary genes, which are controls from the same samples and have a well-defined terminal TAA or TAG. (c) In the 11 of 39 candidate spectra from three males that passed the strictest fragment-ion annotation, the residue at the stop measured 128.055–128.062 Da. This range matches glutamine (128.059 Da) rather than lysine (128.095 Da), a possible mimic of similar mass.

## Outcome

_None._

## Evidence

### E1. Mass spectra of *Gammarus fossarum* testes reveal stop-crossing peptides in which a residue of glutamine’s mass replaces TAA or TAG.

A search of public spectra from the whole testes of 20 males identified 47 peptides that cross an in-frame stop. These peptides covered 41 stops in 18 of the 119 stop-rich genes examined (Fig. 2a). By contrast, the search did not detect readthrough in 1,390 ordinary proteins from the same samples. Accepted peptides had to outscore every reversed decoy, as 89 candidates did. Stop-crossing peptides were found in all but two of the males, and those at 21 stops recurred among males of one genetic lineage. These 21 stops lay in nine genes, five of which had recurring peptides at two or more stops. Four stop-crossing peptides also reappeared in a second testis study from the same laboratory. Because lysine or a glycine–alanine pair can mimic glutamine, the residue at the stop was examined more closely. In the 11 spectra (of 39 candidates) that passed the strictest annotation, this residue measured 128.055–128.062 Da (Figs. 1c, 2b). That range matches glutamine (128.059 Da) rather than lysine (128.095 Da). Glycine–alanine has the same mass as glutamine but usually yields an extra fragment ion, which appeared in only 7 of 297 spectra. Together, these results suggest that testis ribosomes can insert glutamine at several stops along one mRNA.

![Bars show 47 stop-crossing peptides from stop-rich genes in amphipod testes against none from ordinary proteins, and an arrow leads from the residue at the stop to its measured mass range, which contains glutamine and lies far from lysine.](figures/ev-spectra-chart.svg)

**Fig. 2.** In *Gammarus fossarum* testis peptides, a residue of glutamine’s mass replaces TAA or TAG stops. (a) Mass spectra revealed 47 peptides crossing 41 stops in 18 of 119 stop-rich genes, which contain multiple in-frame TAA or TAG codons. None were found for ordinary proteins, whose genes have a well-defined terminal TAA or TAG. (b) In the 11 of 39 spectra from three males that passed the strictest annotation, the residue at the stop (question mark) measured 128.055–128.062 Da, matching glutamine rather than lysine.

**Limitations.** Some peptides could come from glutamine codons in paralogs or a cryptic lineage, because the sampled males were not sequenced. Fewer genes than predicted gave peptides across or beyond a stop (26 rather than 36).

- **Data:** PRIDE proteomics spectra; Transcriptome assembly GHDA01.1
- **Inputs:** The main study (PRIDE PXD008622) supplied 1,106,968 spectra in 20 testis runs, one per male. Ten males had been exposed to the insecticide pyriproxyfen and ten had not (nine males in each group gave stop-crossing peptides). Transcriptome GHDA01.1 provided the sequences searched, including the 119 stop-rich genes and 1,390 ordinary proteins with a well-defined terminal TAA or TAG. Further spectra came from 7 of the 35 testes in the second study (PXD000576 [7]), 11 ovaries (PXD001002), and gut cecum and gill (PXD040344).
- **Method:** A custom program matched the spectra to sequences in which each stop was replaced first by glutamine and then by any residue. Reversed sequences and TGA-crossing candidates from other reading frames served as decoys, and sensitivity was measured by the recovery of control peptides placed in 400 genes. Assignments were checked by blinded annotation of fragment ions and by a wider, open-modification search. Males were assigned to lineages from their variant peptides. Recurrence was counted at stops also examined in pooled RNA, omitting three males of unclear lineage and the five stops at which some alleles encode glutamine. The acceptance criteria, expected sensitivity and expected gene counts were specified in advance.
- **Outputs:** For each gene and male, peptides and spectra were counted upstream of, across, and downstream of stops. For each crossed stop, the assigned residue, its mass, and its recurrence among males were recorded.

### E2. Bulk RNA-seq reads from other *G. fossarum* individuals show that most of the crossed positions examined are stop codons rather than glutamine codons.

Stop-crossing peptides could arise without readthrough if allelic variation or U-to-C editing replaced the stop in the mRNA with a glutamine codon (CAA or CAG). To test this possibility, the codons at the crossed positions were counted in pooled RNA of animals from the same river as the 20 males that gave the testis spectra. In this pool, glutamine codons were rare at each of the 21 stops whose peptides recurred among males of one lineage, exceeding 0.2% of reads at only two (0.5% and 1.9%). Alleles are therefore an unlikely source of the peptides at these 21 stops. In a wider set of 91 RNA-seq runs, TAA or TAG appeared in at least 20 runs at 36 of the 41 crossed stops, although this search of assembled contigs missed two glutamine alleles seen in the pool. Editing was tested in RNA from one other male, at the in-frame stops of a separate set of 13 genes. After two outlying stops were excluded, the C that editing would produce appeared in only 1 of 2,439 reads, compared with 1 of 786 reads at control sites. For most of the stops examined, the counts thus argue against both alleles and editing in the sampled animals.

**Limitations.** RNA from other animals may miss glutamine alleles in the males that gave the peptides. The presumed stop with the best-scoring peptide match is a glutamine codon in DNA from 10 of 11 animals.

- **Data:** ENA RNA-seq runs; SRA RNA-seq runs
- **Inputs:** The RNA pool was one library (ENA PRJEB5098, run ERR386132 [7]) that combined four tissues, including the testes of 173 males, from animals of several lineages of the *G. pulex*–*G. fossarum* species complex, *G. pulex* among them [7]. The wider set of 91 *G. fossarum* RNA-seq runs (PRJEB56296, PRJNA497972, PRJNA556212, and PRJEB5098) included this pool. The editing test used one stranded library (SRR8089722) from the male that gave the reference transcriptome.
- **Method:** Custom programs located each stop by its flanking sequences and counted the codons at that position. The pool and the stranded library were searched as raw reads, whereas the 91 runs were searched as assembled contigs, by exact matching. Editing was measured in 13 male-specific genes as the fraction of sense reads with C at the first position of a stop. The editing thresholds and the tests of whether the 20 males share the pool’s alleles were specified in advance. The exclusion of two outlying stops from the editing test was exploratory.
- **Outputs:** Codon frequencies at each crossed stop were recorded for the pool and for each run.

### E3. DNA sequences from wild *G. fossarum* and its relatives suggest that the stop-rich genes belong to the amphipod rather than to a symbiont.

DNA reads from 227 animals covered 948 stop positions in the stop-rich genes. As in the RNA, most of these positions (92.8%) were TAA or TAG, and only 1.9% were glutamine codons. These genes could nonetheless belong to a resident protist, as did stop-rich transcripts sequenced from an insect [8]. Ciliates are candidates, because some read TAA and TAG as glutamine, and a ciliate is known from the hemolymph around the *G. fossarum* testis [9]. The amphipod’s transcriptome does include ciliate sequences, but these differed from the stop-rich genes in two ways. First, the ciliate sequences had TAA and TAG mainly where homologous proteins have glutamic acid, not glutamine, as in ciliates that read both codons as glutamic acid [10]. Second, the ciliate sequences’ few DNA reads were spread unevenly among animals, as expected for a symbiont, whereas the stop-rich genes were spread evenly, at 0.65–0.9 times the dosage of ordinary amphipod genes. Related amphipods also have stop-rich genes: all nine genes with recurring stop-crossing peptides have stop-containing homologs in *G. oceanicus* and *Niphargus gammariformis*, although most crossed stops are not shared. Moreover, six of the nine genes occupy conserved locations, beside ordinary spliced genes, in *N. gammariformis* and a third relative, *G. nekkensis*. Together, these comparisons argue against a resident ciliate as the source of the genes.

**Limitations.** The stop-rich genes could still belong to a symbiont spread evenly among animals. These genes were scarcer in DNA than expected, at 0.5–0.75 times the dosage of ordinary genes with similar base composition.

- **Data:** SRA ddRAD reads; HiFi genome reads
- **Inputs:** Reduced-representation (ddRAD) DNA reads from 227 *G. fossarum* individuals (PRJNA1163041) were searched for the 119 stop-rich genes, with ordinary amphipod genes and ciliate sequences for comparison. Homologs were sought in raw and assembled HiFi reads of one *G. nekkensis* (SRR35649715) and in DNA of *G. oceanicus* and *N. gammariformis*.
- **Method:** Custom programs matched the sequences flanking each stop to ddRAD reads (at least 94% identity) and counted codons without using base qualities. Dosage was estimated in each animal from DNA fragment counts relative to ordinary amphipod genes. To identify spliced genes, transcripts were aligned to single *G. nekkensis* long reads, and gaps bounded by GT and AG were counted as introns. The search for neighboring genes was partly exploratory.
- **Outputs:** The searches gave each animal’s codons at the stop positions and each gene’s DNA fragment count, location, and neighbors.

### E4. Whole-body mass spectra of a second crustacean, the woodlouse *Porcellio laevis*, also contain recurring peptides with glutamine’s mass in place of TAA or TAG.

Stop-rich genes also occur in woodlice, members of another crustacean order (the isopods). To test whether their stops are crossed as in the amphipod, three *P. laevis* mass spectrometry runs from a different laboratory were searched against 242 such genes. The first run yielded a set of candidate stop-crossing peptides, of which four (from three genes) were accepted, including one that crossed two consecutive stops. Of all the candidates from this run, accepted or not, five recurred in the second run and six in the third. By contrast, readthrough was not detected in the 690–879 ordinary proteins examined per run. The stop-crossing peptides had the masses expected for glutamine (or a glycine–alanine pair) at the stop, to within 2.6 parts per million (ppm), whereas lysine would give errors of 22–83 ppm. Alleles encoding glutamine could give the same masses without readthrough. However, across 53 RNA-seq runs of the woodlouse, glutamine codons did not exceed 1.3% of reads at any crossed stop (apart from one duplicated sequence fragment). The stops therefore appear to be fixed in the sequenced animals.

**Limitations.** The peptides come from ungenotyped animals, so glutamine-encoding alleles are not excluded. The first run’s result was marginal: one peptide barely passed a threshold set by a flawed control, and the later runs added little independent support.

- **Data:** PRIDE proteomics spectra; RNA-seq runs
- **Inputs:** Three whole-body runs with ion-trap fragment spectra (PRIDE PXD064337), deposited as *P. scaber* but matching *P. laevis* in sequence, were searched against 242 stop-rich genes. Further spectra came from the sea slater (*Ligia oceanica*; three runs in the same project) and from whole *G. fossarum* and *G. pulex* (PXD017017, PXD013656, PXD013712). Codons were counted in raw reads from 53 RNA-seq runs of *P. laevis*.
- **Method:** A custom program matched the spectra to sequences in which each stop was replaced first by glutamine and then by any residue. Matches were filtered to a 1% false discovery rate among ordinary proteins, whose terminal stops served as negative controls. Sensitivity was measured by the recovery of control peptides. Because fragment ions were measured at low resolution, glutamine was distinguished from lysine by the masses of whole peptides. The gene list, the expected sensitivity and the acceptance and recurrence criteria were specified in advance, but the score threshold was not.
- **Outputs:** Stop-crossing peptides were recorded for each gene and run, and codon frequencies were recorded for each crossed stop.

## Validation

_None._

## Follow-ups

*If testis ribosomes of an amphipod insert glutamine at several stop codons along one mRNA…*

### Q1. Can nonsense mutations make a duplicated gene testis-specific instead of destroying it?

Tissue specificity usually evolves through regulatory DNA, but stop codons may offer another route. Glutamine codons are one mutation from TAA or TAG, so if amphipods read through new stops only in testes, a mutated duplicate could work in that tissue alone. In *Drosophila*, rare codons can similarly confine reporter proteins to testis and brain [11], and in the fungus *Fusarium graminearum*, stops corrected by sexual-stage RNA editing are favored by selection [12]. An answer might show whether stops create testis-specific genes or merely accumulate in them.

### Q2. What factor enables this decoding in testis, and how do ribosomes there distinguish glutamine from stop?

Decoding confined to certain mRNAs would mean that an animal can regulate its genetic code. Specialized translation machinery may set that boundary, since mouse male germ cells build a distinct ribosome [13]. Position may then distinguish glutamine from stop, as stop codons appear to terminate only near mRNA ends [14] in the ciliate *Condylostoma magnum*. Identifying a specialized ribosome, release factor, or tRNA could connect both mechanisms and might show how one codon carries two meanings in the same tissue.

## Data sources

### D1. Testis proteomes

Testis mass spectra of 20 single *Gammarus fossarum* males from one study

- [PXD008622](https://www.ebi.ac.uk/pride/archive/projects/PXD008622)

### D2. Other *G. fossarum* proteomes

Older testis and ovary runs, gut cecum and gill runs of *G. fossarum*, and whole *G. fossarum* and *G. pulex*

- [PXD000576](https://www.ebi.ac.uk/pride/archive/projects/PXD000576)
- [PXD001002](https://www.ebi.ac.uk/pride/archive/projects/PXD001002)
- [PXD040344](https://www.ebi.ac.uk/pride/archive/projects/PXD040344)
- [PXD017017](https://www.ebi.ac.uk/pride/archive/projects/PXD017017)
- [PXD013656](https://www.ebi.ac.uk/pride/archive/projects/PXD013656)
- [PXD013712](https://www.ebi.ac.uk/pride/archive/projects/PXD013712)

### D3. Transcriptome assembly

De novo transcriptome of *G. fossarum* used as search database

- [GHDA01](https://www.ncbi.nlm.nih.gov/Traces/wgs/GHDA01)

### D4. Population RNA

Pooled tissue RNA of the *G. fossarum* population of the testis study’s river, which included *G. pulex* lineages, and RNA of other animals, single or pooled

- [PRJEB5098](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB5098)
- [ERR386132](https://www.ebi.ac.uk/ena/browser/view/ERR386132)
- [PRJNA497972](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA497972)
- [PRJEB56296](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB56296)
- [PRJNA556212](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA556212)

### D5. DNA reads

ddRAD reads of 227 wild *G. fossarum*, and reads or assemblies of four other amphipods and one ciliate (ERR17889310 is a genome library deposited as the isopod *Proasellus anophtalmus*)

- [PRJNA1163041](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1163041)
- [SRR35649715](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35649715)
- [GCA_980912865.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_980912865.2/)
- [ERR15492831](https://www.ebi.ac.uk/ena/browser/view/ERR15492831)
- [ERR15133388](https://www.ebi.ac.uk/ena/browser/view/ERR15133388)
- [SDVV01](https://www.ncbi.nlm.nih.gov/Traces/wgs/SDVV01)
- [ERR17889310](https://www.ebi.ac.uk/ena/browser/view/ERR17889310)

### D6. Woodlouse proteomes

Whole-body mass spectra of the woodlouse *Porcellio laevis* and the sea slater *Ligia oceanica*, with RNA reads of both species and DNA reads of the woodlouse

- [PXD064337](https://www.ebi.ac.uk/pride/archive/projects/PXD064337)
- [PRJEB108695](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB108695)
- [PRJEB108694](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB108694)
- [PRJEB121234](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB121234)

## References

1. Hudson et al. 2021, Proceedings of the National Academy of Sciences. “Tissue-specific dynamic codon redefinition in *Drosophila*.” Readthrough of the *kelch* ORF1 UGA stop codon in *Drosophila* was developmentally regulated and most efficient in central nervous system neurons, stimulated by a nearby short sequence. [Link](https://doi.org/10.1073/pnas.2012793118)
2. Zhao et al. 2021, BMC Biology. “Stop codon readthrough alters the activity of a POU/Oct transcription factor during *Drosophila* development.” Mass spectrometry of a Myc-tagged readthrough product expressed in S2 cells detected only glutamine decoded at the first UAG stop of *Drosophila* *dfr*/*vvl*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8417969/)
3. Jungreis et al. 2016, Molecular Biology and Evolution. “Evolutionary Dynamics of Abundant Stop Codon Readthrough.” Comparing *Anopheles* and *Drosophila* genomes found double, triple, and double-stop readthrough candidates, abundant readthrough in *Daphnia pulex*, and readthrough more often lost at TAA/TAG than TGA. [Link](https://doi.org/10.1093/molbev/msw189)
4. Baclaocos et al. 2019, Journal of Molecular Biology. “Processive Recoding and Metazoan Evolution of Selenoprotein P: Up to 132 UGAs in Molluscs.” Oyster *Magallana gigas* selenoprotein P mRNA with 46 UGAs was translated full-length; selenocysteine insertion efficiency rose from about 5% at UGA1 to near 100% distally. [Link](https://doi.org/10.1016/j.jmb.2019.08.007)
5. Robitzki et al. 1990, European Journal of Biochemistry. “Regulated expression and phosphorylation of the 23–26‐kDa ras protein in the sponge *Geodia cydonium*.” A ras cDNA from the sponge *Geodia cydonium* was reported to contain five TAG codons suppressed by a glutamine tRNA. [Link](https://doi.org/10.1111/j.1432-1033.1990.tb19253.x)
6. Trapp 2014, doctoral thesis, Université Lyon 1 (in French). “Approches protéomiques pour le développement de biomarqueurs chez l'amphipode d'eau douce *Gammarus fossarum*: découverte et caractérisation de protéines impliquées dans la fonction reproductrice.” Noted peptides at frame changes or predicted stop codons of a *G. fossarum* transcriptome that could not be interpreted. [Link](https://theses.fr/2014LYO10337)
7. Trapp et al. 2014, Molecular & Cellular Proteomics. “Proteogenomics of *Gammarus fossarum* to Document the Reproductive System of Amphipods.” Combined RNA sequencing of wild *G. fossarum* with shotgun proteomics to describe the proteins of the amphipod reproductive system. [Link](https://doi.org/10.1074/mcp.M114.038851)
8. Pánek et al. 2017, BMC Biology. “Nuclear genetic codes with a different meaning of the UAG and the UAA codon.” Contigs with in-frame UAG codons in a *Lygus hesperus* transcriptome came from a novel rhizarian reading UAG as leucine; PCR on wild bugs suggested a natural inhabitant rather than contamination. [Link](https://doi.org/10.1186/s12915-017-0353-y)
9. Prati et al. 2024, bioRxiv. “*Metacollinia emscheri* n. sp., a novel sanguicolous apostome ciliate of freshwater amphipods (*Gammarus* spp.).” Described an apostome ciliate in the hemocoel of *Gammarus fossarum* and *G. pulex*, surrounding the testis, with no evidence that it entered the organ. [Link](https://doi.org/10.1101/2024.07.10.602951)
10. McGowan et al. 2023, PLoS Genetics. “Identification of a non-canonical ciliate nuclear genetic code where UAA and UAG code for different amino acids.” Reported a ciliate that reads UAA as lysine and UAG as glutamic acid, and reviewed ciliate codes, including *Campanella umbellaria* and *Carchesium polypinum*, which read both UAA and UAG as glutamic acid. [Link](https://doi.org/10.1371/journal.pgen.1010913)
11. Allen et al. 2022, eLife. “Distinct responses to rare codons in select Drosophila tissues.” In *Drosophila*, only testis and brain expressed certain reporters rich in rare codons, and optimizing the codons of the young testis-specific gene *RpL10Aa* disrupted female fertility. [Link](https://doi.org/10.7554/elife.76893)
12. Qi et al. 2024, Science Advances. “Adaptive advantages of restorative RNA editing in fungi for resolving survival-reproduction trade-offs.” In *Fusarium graminearum*, premature stops corrected by RNA editing specifically during sexual reproduction were selectively favored over the ancestral amino acid codons. [Link](https://doi.org/10.1126/sciadv.adk6130)
13. Li et al. 2022, Nature. “A male germ-cell-specific ribosome controls male fertility.” Mouse male germ cells assembled a specialized ribosome containing RPL39L, which regulated the folding of a subset of proteins essential for sperm formation. [Link](https://doi.org/10.1038/s41586-022-05508-0)
14. Heaphy et al. 2016, Molecular Biology and Evolution. “Novel Ciliate Genetic Code Variants Including the Reassignment of All Three Stop Codons to Sense Codons in Condylostoma magnum.” Transcriptome analysis suggested that all three stop codons of the ciliate *Condylostoma magnum* specified amino acids at internal positions but terminated translation near mRNA 3′ ends. [Link](https://doi.org/10.1093/molbev/msw166)

## Related conjectures

- [182. A freshwater giant virus may use two genetic codes with mutually exclusive stop codons](../../01-genetic-codes/182-giant-virus-genetic-codes/conjecture.md)
- [74. Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons](../../01-genetic-codes/074-stepping-back-at-stop-codons/conjecture.md)
- [86. *Amoebophrya*-like protists may read some UAG stop codons as alanine and skip the next nucleotide](../../01-genetic-codes/086-uag-as-alanine-with-a-1-shift/conjecture.md)
- [224. Mitochondrial ribosomes of foraminifer-like protists may bypass up to about 50 unspliced inserts in one gene](../../01-genetic-codes/224-unspliced-mitochondrial-inserts/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Ribosomes in amphipod testes may insert glutamine at several stop codons along certain mRNAs (Version 6). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/20

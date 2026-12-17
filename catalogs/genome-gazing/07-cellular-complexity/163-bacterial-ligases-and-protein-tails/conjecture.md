---
id: 163
title: "Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Enzymes and metabolism", "Enzymes", "Microbial comparative genomics", "Protein post-translational modification", "ATP-grasp ligases", "C-terminal tails", "gene neighborhoods", "Bacteria (GTDB r232 representatives); Escherichia coli", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases", "Mass spectra"]
related: [136, 137, 280, 180]
version: 2
released_at: "2026-12-17T16:20:36Z"
source: "https://conjectures.claude.com/genome-gazing/163"
---

# 163. Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes

## Teaser

Bacterial genomes often encode YgiC/YjfC-type ligases beside proteins with a Gly-Gly-aromatic-Gly C-terminal tail, and public mass spectra show unidentified added mass on some tails.

## Significance if true

Some bacterial ligases attach the polyamine spermidine to small peptides. The *Escherichia coli* ligases YgiC and YjfC do so in vitro, but their natural substrates are unknown. If the conjecture is correct, the substrate of these and many related enzymes in cells would be a protein encoded by a neighboring gene. The ligase would add a chemical group, which could be a spermidine-containing chain, to this protein’s C-terminal tail. An enzyme family known for making small molecules would thus also modify proteins.

## Summary

Other enzymes attach spermidine [1] or glutamates [2] to a protein’s C terminus, and relatives of YgiC are predicted to tag proteins [3]. YgiC itself is encoded beside the protein YgiB [4], a pairing that recurs in other bacteria [5][6]. A survey of the Genome Taxonomy Database (GTDB) now shows that YgiB and many other neighbors of YgiC/YjfC-type ligases share a C-terminal tail with the motif Gly-Gly-aromatic-Gly. This tail is encoded beside 56.5% of the ligase genes but only about 2% of random genes. As expected if ligation constrains the last residue, tails encoded beside the ligases usually end in glycine or serine, a preference not seen in genomes without these enzymes. Ligation would also add mass, and in public mass spectra from more than 30 strains, the tail appears 856.62 or 1,099.78 Da heavier than its sequence predicts. These tail-bearing neighbors may thus be substrates that the ligases modify at the C terminus (Fig. 1a).

![YgiC adds spermidine to a small peptide in vitro and may add a heavier group to the tail of YgiB, the neighboring gene’s protein, with bars showing that such tails are often encoded near these ligases and there usually end in glycine or serine.](figures/figure.svg)

**Fig. 1.** Many YgiC/YjfC-type ligases may modify a neighboring gene’s protein at its C-terminal tail, defined by a Gly-Gly-aromatic-Gly motif within the last 60 residues. (a) YgiC ligates spermidine to triglycine in vitro (left). In bacteria such as *Escherichia coli* (right), YgiC may add an unidentified group to the YgiB tail, which appears 1,099.78 Da heavier in mass spectra than its sequence predicts. The *E. coli* spectra place this mass within the last four residues. Solid lines mark observations, and dashed lines mark proposals. (b) A tail-bearing protein is encoded within three genes of 56.5% of ligase genes, compared with 2.05% of random control genes from the same genomes. (c) As expected if ligation constrains the last residue, 87.8% of tails encoded near a ligase gene end in glycine or serine, compared with 13.2% of control tails, which have the same motif but come from genomes lacking these ligases. Percentages give equal weight to each genus, and n counts genes (b) or tails (c).

## Outcome

_None._

## Evidence

### E1. Gene neighborhoods in GTDB genomes show that about half of putative YgiC/YjfC-type ligases are encoded beside a protein with a GG-aromatic-G tail.

GTDB r232 genomes were searched for proteins with a GG-aromatic-G tail, defined by the motif Gly-Gly-(Phe/Tyr/Trp)-Gly within the last 60 residues. In *E. coli*, two such proteins, YgiB and YjfM of the DUF1190 family, are encoded just upstream of the ligases YgiC and YjfC, respectively. Similar pairings were common among 16,842 ligase genes classified as YgiC/YjfC-type. Of these genes, 56.5% had a tail-bearing neighbor no more than three genes away, compared with only 2.05% of random genes (Figs. 1b, 2a). This enrichment was both widespread, reaching at least fivefold in 26 phyla, and specific, in that it did not extend to genes for glutathionylspermidine synthetase (Gss), a relative of YgiC with a different activity [7][8]. Moreover, homologs of the tail-bearing neighbors were rare where the ligase was absent, occurring in only 0.6% of related, ligase-free genomes, compared with 57% of genomes with a match to the ligase family (PF03738, Gss included; Fig. 2b). Together, adjacency and co-occurrence suggest that the ligases and their tail-bearing neighbors are functional partners.

![Bars under a gene map show a neighbor with a GG-aromatic-G tail within three genes of 56.5% of ligase genes, against 2.1% of Gss genes and 2.05% of random genes, and bars under a circular genome show homologs of that neighbor in 57% of sampled genomes with a PF03738 match (Gss included) but 0.6% of related, ligase-free genomes.](figures/ev-neighbourhood-chart.svg)

**Fig. 2.** Putative YgiC/YjfC-type ligases are often encoded beside a protein with a GG-aromatic-G tail, defined by Gly-Gly-(Phe/Tyr/Trp)-Gly within the last 60 residues. (a) With genera weighted equally, 56.5% of ligase genes have such a tail-bearing neighbor within three genes. In the two controls, this frequency is 2.1% for genes encoding the related enzyme glutathionylspermidine synthetase (Gss) and 2.05% for random genes. (b) Homologs of these neighbors, counted anywhere in the genome, occur in 57% of sampled genomes with a PF03738 match (Gss included) but in only 0.6% of their ligase-free relatives, which serve as the control.

**Limitations.** A functional partner need not be a substrate, because its tail could dock without reacting. Tails were expected to degenerate beside putatively inactive ligases but persisted in six of seven testable genera, too few to judge.

- **Data:** GTDB genomes; Pfam family models (D2); Swiss-Prot entries (D3)
- **Inputs:** Proteins from 93,402 representative genomes in GTDB r232 (all representatives of genera with a ligase, and up to three of each remaining genus). Neighbors could be scored for 16,842 ligases from 2,438 genera. The controls were 328,447 random genes, 27,766 other ATP-grasp genes, and 820 Gss genes. Pfam models included PF03738 (ligase), PF05257 (CHAP domain), and PF06693 (DUF1190). Genomes checked for a missed ligase gene included GCA_043771315.1 and *Thermobispora bispora* (NC_014165).
- **Method:** Proteins of 300–520 residues were classified as YgiC/YjfC-type ligases if they matched PF03738 (pyhmmer 0.12.3, E ≤ 1e−10, coverage ≥70%) and lacked a CHAP domain. Custom programs searched their neighbors for the motif, which had to end at least three residues before the C terminus, and homologs of these neighbors were identified with profiles that excluded the tail. Percentages gave equal weight to each genus or, in a subsample of 1,195 ligases, to each sequence cluster. Inactive ligases were predicted from nonconservative substitutions at R100, D102, E115, or N117 of YgiC (Swiss-Prot P0ADT5), and a tail was counted as persisting if it kept the motif and a terminal glycine or serine. The tests of enrichment, ligase absence, and inactivation were specified in advance, whereas the comparison of ligases by profile score was exploratory. The third gene in the separate analysis of gains and losses encoded a DUF350 protein.
- **Outputs:** Percentage of loci with a tail-bearing neighbor by gene set, phylum, and ligase profile score, and persistence of the tail where the ligase is absent or inactive.

### E2. Protein sequences show that tails encoded beside a ligase usually end in glycine or serine, whereas those in ligase-free genomes seldom do.

The last residue of each tail was examined, because ligation at the C terminus should constrain this position. In *E. coli*, the tails of YgiB and YjfM continue past the GG-aromatic-G motif and end in Gly-Gly, like triglycine, the model substrate of YgiC and YjfC [7]. Similarly, across GTDB genomes, 87.8% of the 9,719 tails encoded beside a ligase ended in glycine or serine. By contrast, only 13.2% of tails with the same motif did so in ligase-free genomes (Figs. 1c, 3a). This difference could arise simply because tails beside ligases are rich in glycine and serine throughout. However, these amino acids were less common farther from the end, averaging only 51.3% of the residues at positions −4 to −12 from the C terminus (Fig. 3b). Furthermore, in ligase-free genomes, even tails rich in glycine and serine seldom ended in either residue (4.5–25% of such tails, depending on the analysis; Fig. 3a). Tails beside ligases thus have a preferred ending that amino acid composition alone does not explain.

![Under drawings of a protein tail, bars show that 87.8% of tails beside a ligase end in glycine or serine, against 13.2% of all tails and 4.5–25% of Gly/Ser-rich tails in ligase-free genomes, and that these amino acids average 51.3% at positions −12 to −4 of tails beside a ligase.](figures/ev-tails-chart.svg)

**Fig. 3.** Protein tails with the motif Gly-Gly-aromatic-Gly usually end in glycine or serine (Gly/Ser) when encoded beside a YgiC/YjfC-type ligase. (a) With genera weighted equally, 87.8% of these tails end in Gly/Ser, compared with 13.2% of control tails with the same motif from ligase-free genomes. Among Gly/Ser-rich control tails (at least 45% Gly/Ser), 4.5–25% end in either residue, depending on the analysis. (b) In tails encoded beside a ligase, Gly/Ser makes up 87.8% of last residues but averages 51.3% of residues at control positions −12 to −4, counted from the C terminus.

**Limitations.** The conserved ending could reflect docking on the ligase rather than ligation. In most genera examined, the tail-bearing proteins are predicted to be exported or membrane-anchored, so a cytoplasmic ligase might not reach them.

- **Data:** GTDB genomes; Pfam family models (D2); Swiss-Prot entries (D3)
- **Inputs:** GG-aromatic-G tails from GTDB r232, of which 9,719 were encoded beside a ligase (1,528 genera) and 318,775 came from ligase-free genomes (33,957 genera). The known reactive and docking tails were those of 1,843 ThiS proteins (PF02597) and 1,739 single-stranded DNA-binding proteins (PF00436), taken from one random genome in each sampled taxonomic family. The *E. coli* sequences were YgiB (Swiss-Prot P0ADT2) and YjfM (P39295).
- **Method:** Custom programs computed the frequency of glycine or serine at each position, with genera weighted equally. The test specified in advance required this frequency to reach 85% at the last residue and to exceed the frequencies at positions −4 to −12 and in ligase-free genomes by at least 25 percentage points. In an exploratory comparison, a tail was counted as rich in glycine and serine if they made up at least 45% of residues. This comparison was repeated with richness measured over different stretches and with protein families weighted equally. Export signals and membrane anchors were predicted in a separate set of tail-bearing proteins from 670 genera.
- **Outputs:** Frequency of glycine or serine by tail position, and distribution of last residues in each protein set.

### E3. Public mass spectra show extra mass on the tail of *E. coli* YgiB and on tails from more than 30 other bacterial strains.

To distinguish ligation from mere docking on the ligase, public proteomics data were searched for the extra mass that ligation would add to a tail. In one laboratory’s data from *E. coli* ATCC 25922, the C-terminal peptide of YgiB appeared 1,099.78 Da heavier than its sequence predicts (Fig. 1a). Thirteen spectra were assigned to this modified peptide, and 11 of them matched it better than they matched any other peptide encoded by the strain. The added group fragmented in steps of 243.158 Da, each interpreted as one repeat of a chain in which spermidines alternate with diacids. The same group was also sought in other bacteria, in a reanalysis of tryptic digests from a different laboratory [9]. In these digests, tails from more than 30 strains, mostly Enterobacterales, carried either the full 1,099.78 Da or one step less. Spectra from some of these strains placed the extra mass on the last residue, so the tails appear to be modified at the C terminus. In *E. coli*, the enzyme responsible is inferred to be the peptidylpolyamine synthetase YgiC [10], which is encoded beside YgiB and ligates spermidine in vitro [7] (Fig. 1a).

**Limitations.** Extra mass on the tail does not show that YgiC added it. The modification YgiC makes in vitro, a single added spermidine, did not stand out in any of five datasets searched for YgiB.

- **Data:** MassIVE and PRIDE proteomics spectra; Swiss-Prot entries (D3)
- **Inputs:** Five public proteomics datasets searched for YgiB (Swiss-Prot P0ADT2): MSV000091610 (*E. coli* ATCC 25922), MSV000085258, PXD017265, PXD071282 and PXD018248. A sixth dataset, MSV000096603 [9], provided 318 tryptic runs from 296 agar-grown strains in its 38-samples-per-day set.
- **Method:** Spectra were searched for modified and unmodified C-terminal peptides, in tests that were mostly specified in advance, with other protein ends and 400 arbitrary masses as controls. The 13 YgiB spectra came from undigested protein in four acetate cultures and covered two overlapping forms of the peptide (38 and 44 residues). Alternative peptides were sought in all reading frames of ATCC 25922, and candidate compositions were inferred from mass differences between fragments. The first 2.5 min of each tryptic run were searched for tail ends with the extra mass, and fragment spectra were examined in four runs.
- **Outputs:** Detection of the C-terminal peptides in each laboratory’s data, and the mass, fragment series, and candidate compositions of the group added to YgiB.

## Validation

_None._

## Follow-ups

*If many bacterial YgiC/YjfC-type ligases modify a C-terminal tail on proteins encoded by neighboring genes…*

### Q1. Is YgiC a polymerase that builds a nylon-like spermidine chain and sets its length?

Even well-studied bacteria may make an overlooked polymer, built like nylon from alternating amines and acids. *Escherichia coli* YgiC joins spermidine to a peptide [7] in vitro, and mass spectra suggest that the tails carry short chains of spermidines and diacids. YgiC might make every link, since a relative in *Trypanosoma cruzi* modifies both ends of spermidine [11] and the protein-modifying *E. coli* ligase RimK can polymerize glutamate [12]. An answer could show how one enzyme combines two building blocks and counts repeats without a template.

### Q2. Is the modified tail a tethered polyamine that binds acidic lipids and protects stressed membranes?

Polyamines are usually studied as free molecules, but tethering would let cells control where the polyamines act. Many tail-bearing proteins are predicted to be exported or membrane-anchored and could hold positively charged spermidines against acidic lipids. Losing two tail-bearing proteins and their ligases worsens the growth defect [4] of an *Escherichia coli* mutant with NAD+ depletion and signs of membrane stress, and a surface polyamine protects the outer membrane [13] of *Pseudomonas aeruginosa*. An answer might reveal how bacteria reinforce membranes locally without altering lipid composition.

## Data sources

### D1. GTDB r232 genomes

Bacterial and archaeal representative genomes with protein calls, release r232 (Apr 2026)

- [GCA_043771315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_043771315.1/)
- [GCF_000092645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000092645.1/)

### D2. Pfam family models

Profile models for GSP_synth, CHAP, DUF1190, ThiS, SSB, and other ATP-grasp families

- [PF03738](https://www.ebi.ac.uk/interpro/entry/pfam/PF03738/)
- [PF05257](https://www.ebi.ac.uk/interpro/entry/pfam/PF05257/)
- [PF06693](https://www.ebi.ac.uk/interpro/entry/pfam/PF06693/)
- [PF02597](https://www.ebi.ac.uk/interpro/entry/pfam/PF02597/)
- [PF00436](https://www.ebi.ac.uk/interpro/entry/pfam/PF00436/)
- [PF02222](https://www.ebi.ac.uk/interpro/entry/pfam/PF02222/)
- [PF02655](https://www.ebi.ac.uk/interpro/entry/pfam/PF02655/)
- [PF13535](https://www.ebi.ac.uk/interpro/entry/pfam/PF13535/)
- [PF02786](https://www.ebi.ac.uk/interpro/entry/pfam/PF02786/)
- [PF07478](https://www.ebi.ac.uk/interpro/entry/pfam/PF07478/)
- [PF01071](https://www.ebi.ac.uk/interpro/entry/pfam/PF01071/)
- [PF08443](https://www.ebi.ac.uk/interpro/entry/pfam/PF08443/)

### D3. Swiss-Prot entries

*Escherichia coli* Gss, YgiC, YjfC, YgiB, and YjfM sequences and annotated sites

- [P0AES0](https://www.uniprot.org/uniprotkb/P0AES0)
- [P0ADT5](https://www.uniprot.org/uniprotkb/P0ADT5)
- [P33222](https://www.uniprot.org/uniprotkb/P33222)
- [P0ADT2](https://www.uniprot.org/uniprotkb/P0ADT2)
- [P39295](https://www.uniprot.org/uniprotkb/P39295)

### D4. NCBI genome record

*Thermobispora bispora* complete genome with a ligase missed by gene calling

- [NC_014165](https://www.ncbi.nlm.nih.gov/nuccore/NC_014165)

## References

1. Shao et al. 2025, Molecular & Cellular Proteomics. “Global Analysis of Protein and Small-Molecule Substrates of Ubiquitin-Like Proteins.” Antibody enrichment and mass spectrometry showed fission yeast SUMO Pmt3’s C-terminus conjugated to spermidine via E1, E2 and ATP, reversible by Ulp1, also detected in mice and humans. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270671/)
2. Little et al. 2025, Journal of Biological Chemistry. “A retropepsin-like bacterial protease regulates ribosome modification and polypeptide production.” Working in *Pseudomonas fluorescens*, the study showed RimK glutamylated the ribosomal protein S6 (RpsF) C-terminus, while RimB protease removed these tails and stimulated RimK poly-α-L-glutamate synthesis. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11957791/)
3. Iyer et al. 2009, Molecular BioSystems. “Amidoligases with ATP-grasp, glutamine synthetase-like and acetyltransferase-like domains: synthesis of novel metabolites and peptide modifications of proteins.” Gene-neighborhood and domain-architecture analysis predicted potential bacterial peptide-tagging systems, including one with circularly permuted ATP-grasp and glutamine synthetase-like ligases plus an NTN-hydrolase peptidase. [Link](https://doi.org/10.1039/b917682a)
4. Dhamdhere & Zgurskaya 2010, Molecular Microbiology. “Metabolic shutdown in *Escherichia coli* cells lacking the outer membrane channel TolC.” Reported the *ygiB*–*ygiC* pairing in *Escherichia coli*. [Link](https://doi.org/10.1111/j.1365-2958.2010.07245.x)
5. Ravi et al. 2024, mSystems. “The phage shock protein (PSP) envelope stress response: discovery of novel partners and evolutionary history.” Comparative genomics identified bacterial operons coupling a CesT/Tir-PspA dyad with an ATP-grasp ligase related to glutathionylspermidine synthetase, polyamine genes, and a DUF1190 lipoprotein. [Link](https://doi.org/10.1128/msystems.00847-23)
6. Li et al. 2019, Biochemical Journal. “A polyamine-independent role for S-adenosylmethionine decarboxylase.” Reported gene clusters encoding YgiC and DUF1190 homologs. [Link](https://doi.org/10.1042/BCJ20190561)
7. Pederick et al. 2023, Biochemistry. “*Escherichia coli* YgiC and YjfC Possess Peptide─Spermidine Ligase Activity.” Crystal structures of *Escherichia coli* YgiC and YjfC were solved; both ligated spermidine, but not other polyamines, to model triglycine, with physiological substrates unknown. [Link](https://doi.org/10.1021/acs.biochem.2c00592)
8. de Crécy-Lagard et al. 2025, G3: Genes, Genomes, Genetics. “Limitations of current machine learning models in predicting enzymatic functions for uncharacterized proteins.” Curators judged the DeepECTF glutathionylspermidine synthase (EC 6.3.1.8) prediction for *E. coli* YgiC incorrect, noting Gss catalyzes it and YgiC lacks that activity. [Link](https://doi.org/10.1093/g3journal/jkaf169)
9. Abele et al. 2025, Molecular & Cellular Proteomics. “Proteomic Diversity in Bacteria: Insights and Implications for Bacterial Identification.” Tryptic proteomes of 318 strains from 303 bacterial species, lysed in trifluoroacetic acid (MSV000096603). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11919601/)
10. Liu et al. 2025, Nature Chemical Biology. “Enzymatic combinatorial synthesis of E-64 and related cysteine protease inhibitors.” Structural searches found the fungal ATP-grasp enzymes Cp1B/Cp2B resembled homoglutathione synthetase and the bacterial peptidylpolyamine synthetases YgiC and YjfC. [Link](https://doi.org/10.1038/s41589-025-01907-2)
11. Oza et al. 2002, Journal of Biological Chemistry. “A Single Enzyme Catalyses Formation of Trypanothione from Glutathione and Spermidine in Trypanosoma cruzi.” A single *Trypanosoma cruzi* enzyme, related in sequence to glutathionylspermidine synthetase, made trypanothione, which carries a glutathione on each end of spermidine. [Link](https://doi.org/10.1074/jbc.m204403200)
12. Kino et al. 2011, Applied and Environmental Microbiology. “Poly-α-Glutamic Acid Synthesis Using a Novel Catalytic Activity of RimK from Escherichia coli K-12.” *Escherichia coli* RimK added glutamates to ribosomal protein S6 and also polymerized free glutamate into chains whose length varied with pH. [Link](https://doi.org/10.1128/aem.02043-10)
13. Johnson et al. 2011, Journal of Bacteriology. “Surface-Localized Spermidine Protects the Pseudomonas aeruginosa Outer Membrane from Antibiotic Treatment and Oxidative Stress.” A *Pseudomonas aeruginosa* mutant lacking surface spermidine was more susceptible to outer membrane damage, and added polyamines protected its membranes. [Link](https://doi.org/10.1128/jb.05230-11)

## Related conjectures

- [136. Some bacteria may iodinate specific tryptophan and phenylalanine residues in their proteins](../../07-cellular-complexity/136-iodinated-bacterial-proteins/conjecture.md)
- [137. Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes](../../07-cellular-complexity/137-archaeal-peptide-and-repeat-protein-gene-pairs/conjecture.md)
- [280. Some bacteria may use a homolog of phage PurZ to make 2-aminoadenine nucleotides for antiphage defense](../../01-genetic-codes/280-bacteria-may-make-z/conjecture.md)
- [180. The threonine codon ACA may encode the noncanonical amino acid cysteate in some peat bacteria](../../01-genetic-codes/180-cysteate-and-the-genetic-code/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/163

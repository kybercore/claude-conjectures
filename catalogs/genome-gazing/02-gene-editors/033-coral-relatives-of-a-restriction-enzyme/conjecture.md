---
id: 33
title: "Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI"
status: "finding"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Invertebrates", "DNA/RNA binding", "Gene evolution", "Immunity and defense", "Marine", "DNA-binding and RNA-binding proteins", "Gene gain and loss", "Nucleases", "Gene transfer", "Protein evolution", "Nucleic acid enzymology", "GIY-YIG nuclease", "Restriction-modification", "Scleractinia", "Stony corals, some sea anemones, a soft coral, amoebae", "Animals", "Proteins", "Evolution", "Genomes", "Protein databases", "RNA reads"]
related: [212, 286, 264, 198]
version: 4
released_at: "2026-12-17T16:56:37Z"
source: "https://conjectures.claude.com/genome-gazing/33"
---

# 33. Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI

## Teaser

Genome searches found the genes in about half of the coral species surveyed, and most of the encoded proteins retain all six predicted catalytic residues.

## Significance if true

Bacteria use restriction enzymes to cut foreign DNA at specific sites, while a partner methyltransferase protects the bacterial genome. Such restriction–modification systems are extremely rare in eukaryotes, yet many stony corals encode homologs of the restriction enzyme Eco29kI with no detectable partner methyltransferase. If the conjecture is correct, some of these animal proteins would be nucleases that cut DNA. Corals could thus use domesticated bacterial nucleases for a new process.

## Summary

The rarity of restriction–modification in eukaryotes has been attributed to their large genomes and regulatory DNA methylation [1]. Eukaryotes nevertheless encode homologs of other antiphage defenses [2], as well as restriction endonuclease domains [3][4]. One such domain, that of the GIY-YIG nuclease Eco29kI [5][6] (Fig. 1a), appears in automated annotations of coral proteins [7][8][9]. The closest characterized relatives of these proteins are bacterial restriction nucleases, not other eukaryotic proteins with GIY-YIG domains. Genome assemblies now reveal Eco29kI homologs in at least 40 of 83 stony coral species, compared with 4 of 48 named sea anemones (Fig. 1b). A search of 36 homolog-carrying species found no partner (bacterial-type cytosine-5) methyltransferase gene in coral DNA. The homologs almost entirely lack the target-recognition residues of Eco29kI, but 60 of the 70 homologs that could be scored retain all six of its predicted catalytic residues (Fig. 1c). RNA-seq shows that some of the coral genes are transcribed. In one major coral clade, homologs from several families share flanking genes and have a median synonymous divergence close to that of the genome, consistent with inheritance. Given their retained catalytic residues, some stony coral homologs may be active nucleases (Fig. 1a).

![Bacterial Eco29kI cuts DNA at a specific site while a coral homolog without its recognition residues may cut at varied sites, above bar charts showing homologs in at least 40 of 83 stony corals against 4 of 48 sea anemones and all six predicted catalytic residues in 60 of 70 homologs.](figures/figure.svg)

**Fig. 1.** Some stony coral homologs of the bacterial restriction enzyme Eco29kI may cut DNA. (a) Eco29kI cuts phage DNA at a specific site, whereas the homologs may cut at scattered sites. Solid features were observed, and dashed features are proposed. Crosses mark absent recognition residues. (b) Homologs were detected in at least 40 of 83 stony coral species, compared with 4 of 48 named sea anemones. (c) Most homologs scored by data mining retain all six predicted catalytic residues of Eco29kI (scissors, 60 of 70) but lack its three target-recognition residues (circles, at most 1 of 57 retains any).

## Outcome

**Experimentally supported** Tested by Anthropic, December 2026

In cell-free expression, three of 12 homologs cut DNA, an activity their active-site mutants lose.

![Phage DNA after incubation with three coral proteins and their mutants.](figures/paper-2gh.png)

## Evidence

### E1. Genome assemblies show that about half of the stony corals surveyed encode Eco29kI homologs, most of which retain the enzyme’s predicted catalytic residues.

Profile searches detected homologs in at least 40 of 83 stony coral species, compared with 4 of 48 named sea anemones (Fig. 1b). Of the 98 stony coral species listed by NCBI in December 2026, 50 had a homolog, although none of the 27 *Acropora* species did. Raw genome reads from one of the corals, *Astreopora*, argue that its homolog belongs to the coral genome rather than to a contaminant: the gene had nearly the same read depth as single-copy loci, and read pairs linked it, albeit indirectly, to coral DNA. To compare functional residues, homologs from 36 coral species were aligned to Eco29kI. The enzyme’s predicted catalytic residues [5] were largely conserved, with all six present in 60 of the 70 homologs that could be scored (Fig. 1c). By contrast, its three target-recognition residues [10] were almost entirely absent. All 57 complete homologs examined lacked Arg86 and His163, and at most one retained Arg169, although replacing Arg86 alone leaves Eco29kI fully active [5]. The homologs also appeared to lack a partner methyltransferase, as do some endonucleases that cut modified DNA [11]. A search for bacterial-type cytosine-5 methyltransferases recovered all 139 intact bacterial genes used as positive controls but found no such gene in coral DNA from the 36 species. Many stony corals thus appear to encode an Eco29kI-like nuclease domain without the rest of a restriction–modification system.

![A predicted coral protein and the solved restriction enzyme Eco29kI are shown separately and superposed, with similar folds and dots marking five predicted catalytic positions.](figures/ev-fold-structure.svg)

**Fig. 2.** A coral homolog is predicted to share Eco29kI’s GIY-YIG fold. One example, a *Pocillopora* model (orange, AlphaFold DB A0A3M6UGL8, residues 24–185, mean pLDDT 91), is superposed on solved Eco29kI (gray, PDB 3NIC chain A). Across 147 aligned residues, the TM-score is 0.77 by the model’s length and 0.61 by Eco29kI’s. Unaligned parts are pale. Dots mark five of Eco29kI’s six predicted catalytic positions and the positions aligned with them. AlphaFold DB models can draw on solved structures, so the match is no independent test of family membership.

**Limitations.** Many of the homologs could be decaying genes, because about 40% are disrupted or lack a catalytic residue. Structure models also failed to confirm Eco29kI family membership, supporting only the broader GIY-YIG fold (Fig. 2).

- **Data:** Coral genome assemblies (D1); Sea anemone assemblies (D4); Pfam RE_Eco29kI family (D3)
- **Inputs:** NCBI assemblies of 83 stony coral species and 48 named sea anemones (including *Exaiptasia* GCF_001417965.1), and raw genome reads from one *Astreopora* colony. Related sequences came from the soft coral *Alcyonium acaule* (GCA_988586325.1), the amoebae *Acanthamoeba* sp. GP39-C1 (GCA_978143355.2) and *Dictyostelium capitatum* (GCA_015252635.1), and two other protists (SRR5396407 and SRR33549327). The reference data were the Pfam profiles PF09517 (Eco29kI family) and PF00145 (methyltransferases), UniRef50 2026_04, 13 TrEMBL entries, and the Eco29kI structure 3NIC.
- **Method:** Assemblies were translated in six frames and searched with hmmsearch, first with PF09517 and then with a profile of coral homologs. The search that found homologs in 40 species covered 180 older and 133 newer assemblies released by December 3, 2026. A separate search covered 182 of the 185 stony coral assemblies (98 species) that NCBI listed on December 5, 2026. The aligned homologs (36 species) came from a separate search of 83 coral assemblies, one per species, released by February 6, 2026. Methyltransferase searches covered these 36 species and a set of 42 homolog-carrying species. Read depth and read-pair links at the *Astreopora* homolog were compared with those at 100 single-copy coral loci. Three ESMFold2 models were compared with Eco29kI and I-TevI by TM-score. The dN/dS threshold and the TM-score margin were specified in advance. Earlier reports of such homologs were sought in papers and preprints, including a screen for recent horizontal transfers in the coral *Montipora capitata* [12].
- **Outputs:** Presence of homologs in each species, their number and positions in each assembly, the catalytic and target-recognition residues of each homolog, and methyltransferase matches in each species.

### E2. Public RNA-seq data show that corals transcribe some of their Eco29kI homologs.

Mapping of RNA-seq reads from four coral genera detected homolog mRNA in nearly every sample and revealed spliced transcripts in *Stylophora*. RNA of an *Astreopora* homolog, which largely matches a published gene model [13], was present in the only public RNA-seq run from that species. Likewise, the annotated gene for a *Pocillopora* homolog had RNA-seq support from 9 of at least 49 samples. Some of the homologs are therefore transcribed in the animal.

**Limitations.** Transcription alone does not show that the homologs are translated or functional. One homolog was not detected in the two small RNA-seq runs from its genus.

- **Data:** Public coral RNA-seq reads; Sea anemone RNA-seq reads; Coral gene annotation
- **Inputs:** Public RNA-seq reads from four coral genera, including *Stylophora* and *Pocillopora*, and from the sea anemone *Exaiptasia diaphana*, with the gene annotation of the *Pocillopora* homolog (GCF_003704095.1). Treatment datasets covered cGAMP, heat, and *Vibrio*. Further series covered tissue loss disease in *Pocillopora* sp. (SRP686082; 48 libraries) and *Orbicella faveolata* (26 runs), *Vibrio* in *Pocillopora favosa* (SRP605462; 48 runs), and heat (SRP748489; 56 runs).
- **Method:** Transcripts and splicing were detected by mapping reads to the homolog sequences, and fold changes were calculated for each treatment. The criteria for induction were specified in advance. In the further series, a homolog counted as induced if its expression rose at least twofold in every genotype and this rise ranked in the top 2% of a panel of about 1,000 genes.
- **Outputs:** Presence and splicing of homolog mRNA in each sample, and its fold change under each treatment.

### E3. Synteny and synonymous divergence in one major coral clade are consistent with vertical inheritance of the homologs at a single locus.

To distinguish vertical inheritance from horizontal transfer, homologs were compared among the “robust” corals, one of the two major clades of stony corals. As expected of inherited genes, homologs from several coral families occupy the same locus, sharing flanking genes in 14 of 16 assemblies from these families (Fig. 3a). However, this synteny was not found in the other clade or in sea anemones, and the *Astreopora* homolog lies elsewhere. Inherited homologs should also have diverged at synonymous sites about as much as the rest of the genome. Between families of robust corals, the median ratio of homolog to genome divergence was indeed close to 1, compared with only 0.18–0.25 for an inferred transfer into *Montipora* that served as the positive control (Fig. 3b). Ratios remained high (nearly all 0.8 or more) across the deepest split in the best-supported species tree, which separates Pocilloporidae from the other families. Together, synteny and divergence suggest that the homologs at the shared locus have been inherited since that split, which predates the *Desmophyllum* lineage. If fossils about 160 million years old [14] belong to this lineage, the inheritance would span more than 150 million years.

![A gene map and bar chart show that the Eco29kI homolog is flanked by POGLUT1-like and SRPK-like genes in 14 of 16 robust coral assemblies, a synteny not found in the other coral clade or sea anemones, and a second chart shows median homolog-to-genome divergence ratios of 0.98 and 1.18 in robust corals, near the 1 expected if inherited, against 0.18–0.25 for an inferred transfer into Montipora.](figures/ev-descent-chart.svg)

**Fig. 3.** Synteny and synonymous divergence of Eco29kI homologs in robust corals, a major stony coral clade, fit vertical inheritance without excluding horizontal transfer. (a) The homolog shares a contig with *POGLUT1*-like and *SRPK*-like genes in 14 of 16 robust coral assemblies. (b) Homolog divergence is divided by the median divergence of single-copy genes, so inheritance predicts a ratio near 1 (dashed line). Median ratios for cross-family species pairs are 0.98 with *Desmophyllum* and 1.18 without it, whereas ratios for the positive control, an inferred transfer into the coral *Montipora*, span 0.18–0.25.

**Limitations.** Horizontal transfer is not excluded, because some homologs diverged less than their flanking genes. Inheritance also does not imply conserved nuclease activity.

- **Data:** Coral genome assemblies (D1); Pfam RE_Eco29kI family (D3)
- **Inputs:** Pfam PF09517 and about 35 anthozoan assemblies containing 42 homolog reading frames, including *Pocillopora verrucosa* (GCF_036669915.1) and *Desmophyllum pertusum* (GCA_029204205.1). Genome dS came from exons of about 1,500 single-copy genes per species pair, and species trees came from two disjoint sets of 500 exons. The fossils were those assigned to *Caryophyllia* [14].
- **Method:** Open reading frames were searched with DIAMOND for exons and with hmmsearch for homologs. A homolog counted as syntenic if it shared a contig with POGLUT1-like and SRPK-like genes. Values of dS were estimated by the Nei–Gojobori method, with bootstrapping over codons, and with yn00. For each species pair, homolog dS was compared with the genome median and with the dS of the two flanking genes. FastTree species trees were compared by approximately unbiased tests in IQ-TREE. Ages were estimated from nucleotides with MCMCtree, with the split between the robust and complex clades calibrated at 220–265 or 188–225 million years. The thresholds for inheritance and age were specified in advance, and alternative priors were exploratory.
- **Outputs:** Flanking genes in each assembly, dS ratios for each species pair, tests of each species-tree topology, and relative and absolute ages under each dating scheme.

## Validation

### V1. Experimental evidence

Twelve coral Eco29kI homologs were expressed in a cell-free system, and three of the unpurified preparations cut phage DNA, whereas their active-site mutants mostly left it intact. The *Echinopora horrida* and *Astreopora myriophthalma* preparations degraded the DNA completely, and the *Pocillopora grandis* preparation cut it partly. These experiments are reported in the technical paper [15].

**Limitations.** _None._

- **Data:** _None._
- **Inputs:** _None._
- **Method:** _None._
- **Outputs:** _None._

### V2. Cell-free assays of 12 coral homologs show that three of the unpurified preparations cut phage DNA, two strongly and one partly.

Cell-free expression was used to test whether 12 homologs cut DNA from phages lambda and ΦX174. As a control, each homolog was paired with an active-site mutant carrying the glutamate-to-alanine substitution that abolishes cleavage by Eco29kI [5]. Three wild-type preparations cut the DNA under every condition tested, whereas the corresponding mutants mostly left it intact. The *Echinopora horrida* and *Astreopora myriophthalma* preparations degraded both DNAs completely, and the *Pocillopora grandis* preparation produced smears (Fig. 4b). The three homologs thus appear to cut DNA without a strict cleavage site (Figs. 1a, 4b).

![In-vitro nuclease assay.](figures/paper-2gh.png)

**Fig. 4.** (a) *In-vitro* nuclease assay. (b) Phage DNA after incubation with three coral proteins and their mutants. –, no template. Unpurified reactions ran for 16 h at 16 °C and were resolved on agarose gels; W08 and W09 share one lane without template, and arrowheads mark lost DNA. Lanes were cut from larger gels. Adapted from the technical paper [15].

**Limitations.** Cutting by a contaminating nuclease has not been ruled out, because the proteins were unpurified. Active-site mutants argue against contamination, but the *Astreopora* mutant, expected to be inactive, still nicked phage DNA.

- **Data:** GenBank coral sequences; UniProt protein entries (D2)
- **Inputs:** Twelve synthetic coral genes, recoded for *Escherichia coli*, and the active-site mutant of each. The active homologs came from *E. horrida* (OZ118730.1, positions 1,802,562–1,803,605, one of two tandem copies), *A. myriophthalma* (BLFK01000994.1), and *P. grandis* (identical to UniProt A0A3M6UGL8, whose source genome is filed as *P. damicornis* and tentatively identified as *P. capitata*). Lambda and ΦX174 RF I DNA served as substrates.
- **Method:** Proteins were made from linear PCR templates with PURExpress (NEB E6800). The assay used one tube for each of three conditions (magnesium, magnesium plus manganese, and 16 h at 16 °C), and products were resolved on agarose gels.
- **Outputs:** Whether each homolog cut DNA under each condition.

## Follow-ups

*If some stony coral homologs of the restriction enzyme Eco29kI are active nucleases…*

### Q1. Do some coral homologs cut chemically modified DNA, such as that of symbiotic algae?

Bacteria tell genomes apart by chemical marks, and reef corals, whose cells house dinoflagellate algae, might do the same. Many homologs of another bacterial restriction enzyme, BisI, target methylated DNA, although two cut unmodified DNA with loose specificity [16]. Some coral homologs could resemble these two, whereas others might need a modified base such as 5-hydroxymethyluracil, which is abundant in dinoflagellates but otherwise very rare [17]. An answer could show whether corals selectively destroy the DNA of dying or digested symbionts.

### Q2. Do the coral nucleases and their amoebal relatives attack giant viruses that replicate in the cytoplasm?

A cell with a nucleus could tell some viral DNA from its own by location alone. Ankle1, a mammalian member of the coral nucleases’ superfamily, stays mostly outside the nucleus [18], and similar localization could make a protective methyltransferase unnecessary. The coral enzymes have a relative in one strain of *Acanthamoeba*, a genus in which the giant Mimivirus replicates in the cytoplasm [19], and some coral samples contain sequences matching the Mimivirus family [20]. An answer might reveal an antiviral defense shared by animals and amoebae.

## Data sources

### D1. Coral genome assemblies

Assemblies containing coral homologs (two *Stylophora pistillata* homologs lie in GCF_002571385.2 and are listed below as UniProt entries), including *Echinopora horrida*, *Astreopora myriophthalma*, and *Pocillopora* (filed as *P. damicornis*)

- [GCA_964199735.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964199735.2/)
- [GCA_014634185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014634185.1/)
- [GCF_003704095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095.1/)
- [GCA_014529365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014529365.1/)
- [GCA_964330385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964330385.1/)
- [GCA_029204205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029204205.1/)
- [GCA_977012875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977012875.1/)
- [GCA_900290455.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900290455.1/)
- [GCA_022457155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022457155.1/)
- [GCA_052402645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052402645.1/)
- [GCF_036669915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/)
- [OZ118730.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ118730.1)
- [BLFK01000994.1](https://www.ncbi.nlm.nih.gov/nuccore/BLFK01000994.1)
- [NW_020844002.1](https://www.ncbi.nlm.nih.gov/nuccore/NW_020844002.1)

### D2. UniProt protein entries

Coral entries annotated in the Eco29kI family, and bacterial R.Eco29kI

- [A0A3M6UGL8](https://www.uniprot.org/uniprotkb/A0A3M6UGL8)
- [A0A9X0CUI3](https://www.uniprot.org/uniprotkb/A0A9X0CUI3)
- [A0A2B4S1X0](https://www.uniprot.org/uniprotkb/A0A2B4S1X0)
- [A0A2B4S161](https://www.uniprot.org/uniprotkb/A0A2B4S161)
- [A0A2B4RYT1](https://www.uniprot.org/uniprotkb/A0A2B4RYT1)
- [A0AAU9X3U9](https://www.uniprot.org/uniprotkb/A0AAU9X3U9)
- [Q46944](https://www.uniprot.org/uniprotkb/Q46944)

### D3. Pfam RE_Eco29kI family

Profile used to find the nuclease domain

- [PF09517](https://www.ebi.ac.uk/interpro/entry/pfam/PF09517/)

### D4. Sea anemone assemblies

*Exaiptasia diaphana* assemblies, a line without and a line with the gene

- [GCF_001417965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001417965.1/)
- [GCA_024322265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024322265.1/)

### D5. Eco29kI crystal structure

R.Eco29kI bound to DNA, for mapping catalytic and recognition residues

- [3NIC](https://www.rcsb.org/structure/3NIC)

## References

1. Bernheim et al. 2024, PLoS Biology. “The immune modules conserved across the tree of life: Towards a definition of ancestral immunity.” The essay noted restriction-modification, present in over 80% of prokaryotic genomes, was essentially undocumented in eukaryotes, proposing large genomes and regulatory DNA methylation counter-selected it. [Link](https://doi.org/10.1371/journal.pbio.3002717)
2. Cury et al. 2022, bioRxiv. “Conservation of antiviral systems across domains of life reveals novel immune mechanisms in humans.” Found homologs of antiphage systems widespread in eukaryotes, piRNA pathway proteins homologous to Mokosh, and human antiviral genes related to Eleos and Lamassu. [Link](https://doi.org/10.1101/2022.12.12.520048)
3. Zhang et al. 2016, Nucleic Acids Research. “Transposons to toxins: the provenance, architecture and diversification of a widespread class of eukaryotic effectors.” Comparative genomics found effector-like proteins with C-terminal restriction endonuclease domains across eukaryotes, including free-living animals such as the *Tribolium* Medea1 selfish element. [Link](https://doi.org/10.1093/nar/gkw221)
4. Vaysset et al. 2026, bioRxiv. “Homology to bacterial immunity enables systematic discovery of eukaryotic immune genes.” A survey of domains shared with bacterial immune systems; its Table S1 counts four hits of PF09517 in unnamed eukaryotes. [Link](https://doi.org/10.64898/2026.12.01.770533)
5. Ibryashkina et al. 2007, BMC Structural Biology. “Type II restriction endonuclease R.Eco29kI is a member of the GIY-YIG nuclease superfamily.” Modeling on I-TevI and mutagenesis placed R.Eco29kI in the GIY-YIG superfamily; Y49A, H108F, and E142A abolished cleavage, while R104A and N154L retained about 2% and 10% of wild-type activity. [Link](https://doi.org/10.1186/1472-6807-7-48)
6. Dunin-Horkawicz et al. 2006, BMC Genomics. “Phylogenomic analysis of the GIY-YIG nuclease superfamily.” A superfamily-wide survey placed a small family of five GIY-YIG restriction enzymes in Proteobacteria and *Deinococcus*, noting their association with protective DNA methyltransferases. [Link](https://doi.org/10.1186/1471-2164-7-98)
7. Voolstra et al. 2017, Scientific Reports. “Comparative analysis of the genomes of Stylophora pistillata and Acropora digitifera provides evidence for extensive differences between species of corals.” [Link](https://doi.org/10.1038/s41598-017-17484-x)
8. Armstrong et al. 2023, Nature Communications. “Host transcriptomic plasticity and photosymbiotic fidelity underpin *Pocillopora* acclimatization across thermal regimes in the Pacific Ocean.” [Link](https://doi.org/10.1038/s41467-023-38610-6)
9. Noel et al. 2023, Genome Biology. “Pervasive tandem duplications and convergent evolution shape coral genomes.” [Link](https://doi.org/10.1186/s13059-023-02960-7)
10. Mak et al. 2010, Structure. “Folding, DNA Recognition, and Function of GIY-YIG Endonucleases: Crystal Structures of R.Eco29kI.” The study reported crystal structures of the GIY-YIG restriction endonuclease R.Eco29kI, addressing its folding, DNA recognition, and function. [Link](https://doi.org/10.1016/j.str.2010.07.006)
11. Lutz et al. 2019, Nucleic Acids Research. “A protein architecture guided screen for modification dependent restriction endonucleases.” A domain-guided screen found PUA-domain endonucleases cleaving methylated or hydroxymethylated DNA, whose genes mostly lacked neighboring DNA methyltransferase genes, supporting modification-dependent activity. [Link](https://doi.org/10.1093/nar/gkz755)
12. Shumaker et al. 2019, Scientific Reports. “Genome analysis of the rice coral *Montipora capitata*.” A phylogenomic screen for recent horizontal transfers in the *Montipora capitata* genome found only one candidate, a proteobacterium-derived four-gene cluster likely delivered by a gene transfer agent. [Link](https://doi.org/10.1038/s41598-019-39274-3)
13. Yoshioka et al. 2022, BMC Ecology and Evolution. “Comparative genomics highlight the importance of lineage-specific gene families in evolutionary divergence of the coral genus, *Montipora*.” Comparative genomics of acroporid corals provided gene models for *Astreopora myriophthalma* (Additional file 13), including astr_s0076.g0032 at the active homolog. [Link](https://doi.org/10.1186/s12862-022-02023-8)
14. Stolarski et al. 2011, BMC Evolutionary Biology. “The ancient evolutionary origins of Scleractinia revealed by azooxanthellate corals.” Calibrated a scleractinian molecular clock with the earliest *Caryophyllia*, Late Jurassic (Oxfordian, ca. 160 Ma) *C. simplex* and *C. suevica*, identified by diagnostic pali, columella, and wall characters. [Link](https://doi.org/10.1186/1471-2148-11-316)
15. Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
16. Xu et al. 2016, Scientific Reports. “Expression and purification of the modification-dependent restriction enzyme BisI and its homologous enzymes.” Of 34 bacterial homologs of the methylation-dependent restriction enzyme BisI, 23 digested DNA containing 5-methylcytosine, and 2 cleaved unmodified DNA with degenerate specificity. [Link](https://doi.org/10.1038/srep28579)
17. Marinov et al. 2024, Genome Biology. “Genome-wide distribution of 5-hydroxymethyluracil and chromatin accessibility in the Breviolum minutum genome.” The base 5-hydroxymethyluracil, described as highly abundant in dinoflagellates but otherwise very rare, was mapped across the genome of *Breviolum minutum*, a member of the Symbiodiniaceae. [Link](https://doi.org/10.1186/s13059-024-03261-3)
18. Zlopasa et al. 2016, BMC Cell Biology. “Nucleo-cytoplasmic shuttling of the endonuclease ankyrin repeats and LEM domain-containing protein 1 (Ankle1) is mediated by canonical nuclear export- and nuclear import signals.” Mammalian Ankle1, which has a GIY-YIG nuclease domain, shuttled in and out of the nucleus through import and export signals but was located predominantly in the cytoplasm. [Link](https://doi.org/10.1186/s12860-016-0102-z)
19. Mayer et al. 2025, Journal of Virology. “Mimivirus transcription and translation occur at well-defined locations within amoeba host cells.” In *Acanthamoeba*, Mimivirus replicated in cytoplasmic viral factories, and its genes were transcribed at well-defined sites within them. [Link](https://doi.org/10.1128/jvi.00554-25)
20. Weynberg et al. 2017, PeerJ. “Coral-associated viral communities show high levels of diversity and host auxiliary functions.” Viral metagenomes from Great Barrier Reef corals, which also host algae and other protists, contained sequences assigned to large DNA virus families, including *Mimiviridae* and *Poxviridae*. [Link](https://doi.org/10.7717/peerj.4054)

## Related conjectures

- [212. Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC](../../06-mobile-dna/212-predicted-restriction-enzyme-in-hagfish/conjecture.md)
- [286. Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones](../../06-mobile-dna/286-dna-transfer-among-corals-and-anemones/conjecture.md)
- [264. Phages may encode solitary restriction enzymes that target sites missing from their own genomes](../../02-gene-editors/264-solitary-phage-nucleases/conjecture.md)
- [198. Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases](../../05-genome-rearrangement/198-homing-endonucleases-and-recombination-hot-spots/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/33

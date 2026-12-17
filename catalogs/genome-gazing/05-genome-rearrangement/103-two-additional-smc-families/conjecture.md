---
id: 103
title: "Some algae, protists, ferns, and conifers may have two additional SMC families that form a complex"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Protists and algae", "Plants", "Chromosome biology", "Gene evolution", "Protein structure", "Land plants", "Gene gain and loss", "Chromosomes", "Algae", "Protists", "Molecular evolution", "SMC complexes", "kleisins", "comparative genomics", "Algae, oomycetes, ferns, conifers, and other protists", "Plants and algae", "Proteins", "Evolution", "Genomes", "DNA reads", "RNA reads", "Structures"]
related: [156, 315, 53, 229]
version: 3
released_at: "2026-12-17T16:19:56Z"
source: "https://conjectures.claude.com/genome-gazing/103"
---

# 103. Some algae, protists, ferns, and conifers may have two additional SMC families that form a complex

## Teaser

SMC7 and SMC8, relatives of the ATPases that organize chromosomes, usually occur together, and a kleisin-like protein could close the pair into a ring.

## Significance if true

Structural maintenance of chromosomes (SMC) proteins pair to form rings that hold sister chromatids together, condense chromosomes, and help repair DNA. Across eukaryotes, these rings are thought to be built from the same ancient set of SMC families. If the conjecture is correct, SMC7 and SMC8 would be additional families, shared by organisms as distantly related as kelps and conifers, and could form a new kind of ring. Eukaryotic chromosome machinery would thus be more diverse than studies of yeast, animals, and flowering plants suggest.

## Summary

Eukaryotes have six canonical SMC families, SMC1–6 [1][2], which pair to form cohesin, condensin, and the SMC5/6 complex [3][4]. In each complex, a kleisin subunit bridges the two SMCs to close the ring [5]. A search of 270 predicted proteomes, supplemented with genomic DNA, has now uncovered two further SMC proteins, SMC7 and SMC8, which occur in distantly related eukaryotes but were not detected in the animals, fungi, or flowering plants examined (Fig. 1a). Phylogenies are compatible with a single origin for each protein, and SMC7 and SMC8 appear together in 36 proteomes but singly in only 8 when genes recovered from DNA are counted, and they are often accompanied by a kleisin-like protein that is rarely found without them (Fig. 1c). Some algae, protists, ferns, and conifers may therefore have eight SMC families rather than six, with SMC7, SMC8, and the kleisin-like protein forming an unstudied complex (Fig. 1a).

![The animals, fungi, and flowering plants examined have six SMC families that pair into three rings, while some algae, protists, ferns, and conifers also have SMC7, SMC8, and a kleisin-like protein that may form another ring, drawn dashed, above bars showing that SMC7 and SMC8 tend to occur together and that the kleisin-like protein is rarely found without them.](figures/figure.svg)

**Fig. 1.** Some algae, protists, ferns, and conifers may have two additional structural maintenance of chromosomes (SMC) families that form a complex. (a) SMC1–6 pair into three rings, each closed by a bridging subunit called a kleisin. SMC7, SMC8, and a kleisin-like protein have been found as sequences (solid), whereas their ring is only proposed (dashed). The upper row represents the 820 animal, 129 fungal, and 132 flowering plant proteomes searched, in which neither SMC7 nor SMC8 was detected. (b) In genome assemblies, 37 of 118 genera have both SMC7 and SMC8, compared with 23 expected from the shuffled control, in which the two families were randomly reassigned among genera within major eukaryotic groups. (c) The kleisin-like protein was detected in 28 of 44 predicted proteomes with SMC7 or SMC8 (64%) but in only 1 of 226 control proteomes, which were scored as having neither family.

## Outcome

_None._

## Evidence

### E1. Predicted proteomes and genome assemblies reveal two additional SMC families, SMC7 and SMC8, that are patchily distributed among eukaryotes but usually occur in the same genomes.

Profile searches of 270 predicted proteomes from the EukProt v3 database distinguished SMC7 and SMC8 from the six canonical families. Carriers of either new family were found among green, brown, and golden algae and among land plants (ferns, conifers, and a clubmoss; Fig. 2a). Other carriers were protists, including *Naegleria*, the alveolate *Vitrella*, and some oomycetes, haptophytes, and diplonemids. DNA of two unicellular relatives of animals (*Ichthyophonus* and *Amoebidium*) also showed both families. Although the two families were not detected in the proteomes examined from animals, fungi, or flowering plants, the breadth of their distribution sets them apart from lineage-specific duplicates, such as the extra *SMC1* and *SMC6* genes of *Daphnia pulex* [6]. If SMC7 and SMC8 act as a pair, they should also occur in the same species. Indeed, 36 of the 270 proteomes showed both families, whereas only 8 showed one, counting unannotated genes recovered from the genomic DNA of some species (Fig. 2a). Other DNA searches found both families in 1 of these 8 and in 2 of the remaining 226. In a separate search of DNA alone, 37 of 118 genera had both families, compared with 23 predicted by random shuffling of the families within major eukaryotic groups (*P* = 0.00005; Figs. 1b, 2b). SMC7 and SMC8 therefore co-occur more often than expected by chance.

![Algae, protists, ferns, and conifers, which include carriers, stand above animals, fungi, and flowering plants (0 of 820, 129, and 132 proteomes), next to two bars in which more genera carry both SMC7 and SMC8 (37 of 118) than shuffling predicts (23, p = 0.00005).](figures/ev-census-chart.svg)

**Fig. 2.** The SMC7 and SMC8 families are patchily distributed among eukaryotes but co-occur more often than expected by chance. (a) The upper lineages include carriers of either family. Of 270 EukProt predicted proteomes, 36 showed both families and 8 showed only one, counting unannotated genes recovered from genomic DNA. Neither family was detected in RefSeq proteomes of the lower lineages. (b) In a separate search of genome assemblies, 37 of 118 genera had both families, compared with 23 expected from random shuffling of the families within major eukaryotic groups.

**Limitations.** The searches could miss fast-evolving members of both families together, inflating co-occurrence. SMC7 and SMC8 co-occurred less consistently than known SMC pairs: in a wider collection, 73 proteomes had both annotated, but 71 had only one.

- **Data:** EukProt v3 (D1); RefSeq genomes (D2); UniProt
- **Inputs:** 270 predicted proteomes from EukProt v3, and others from RefSeq (820 animals, 129 fungi, and 132 flowering plants). NCBI genome assemblies of 118 genera (searched with profiles trained on the seed sequences), and further assemblies including that of *Chlamydomonas reinhardtii* (GCF_000002595.2). In this alga, SMC8 is Cre07.g352950 (UniProt A0A2K3DLE8) and SMC7 is Cre14.g627477/g627500, which is distinct from the pyrenoid protein also named SMC7 [7].
- **Method:** In the RefSeq proteomes, candidates were gathered with DIAMOND (queries: members of SMC7 and SMC8 and human SMC1–6) and scored on the profiles below. Each EukProt proteome was searched with pyhmmer hmmsearch (profiles of SMC7 and SMC8, E-value 1e-3, bias filter off, hits of at least 50 bits), and the hits were compared with 14 SMC-type profiles, among them SMC1–6 and Rad50. A protein was assigned to a family if it scored at least 150 bits, with a 50-bit margin over every other profile. The cutoff for genes recovered from genomic DNA was 80 bits. For the 118 genera, the 10% limit on carriers with only one family was specified in advance, and MCM8 and MCM9 were counted for comparison.
- **Outputs:** Detection of each family in each proteome, before and after recovery of genes from DNA. Number of carriers in each major group.

### E2. Protein phylogenies are compatible with SMC7 and SMC8 each having a single origin, and the two families’ dimerization hinges covary moderately in protists.

SMC7 and SMC8 could have arisen separately in every major eukaryotic group, as late duplicates of known SMCs. If so, each duplicate should branch beside its parent gene from the same group. However, trees constrained in this way were rejected for all three parents tested (SMC1 or SMC4 for SMC7, and SMC2 for SMC8; *P* < 0.001; Fig. 3a). By contrast, a tree that gave each family a single origin was not rejected (*P* = 0.48). The sequences were also examined for signs that the two proteins pair. SMCs dimerize at their hinge domains [5], so the hinges of partners should covary, fitting each other better within a species than between species. Across 37 genera, SMC7 and SMC8 hinges from the same species did fit each other better than hinges shuffled between species, by a median of 3.2 standard deviations (SD; Fig. 3b). The cohesin and condensin pairs scored higher, at 4.7–5.1 SD. The SMC7–SMC8 signal came from protists and was absent in green algae and plants, which include most carrier species, although condensin also scored low there. Shared ancestry alone can produce covariation [8], but only 4 of 2,700 simulations along the families’ trees reached the SMC7–SMC8 score, which argues against ancestry as the cause.

![A rejected tree with a new SMC7 or SMC8 origin in every major eukaryotic group (p < 0.001 for three parent SMCs) sits above an unrejected tree with one origin per family (p = 0.48), next to bars that place the SMC7–SMC8 hinge fit (3.2 SD above shuffled) between the best control pairing (1.8) and the known pairs cohesin (4.7) and condensin (5.1).](figures/ev-trees-chart.svg)

**Fig. 3.** Phylogenies reject three repeated-origin scenarios for SMC7 or SMC8, whose hinges (dimerization domains) covary moderately in protists. (a) Trees were constrained so that a family arose either from a known SMC in every major eukaryotic group or only once. (b) Bars show the median fit of same-species hinges in 33–37 genera, in standard deviations (SD) above hinges shuffled between species. Condensin scored 5.1, cohesin 4.7, and SMC7–SMC8 3.2, although green algae and plants showed no SMC7–SMC8 signal. The control, the best of 12 other SMC pairings, scored 1.8 and excludes SMC5–SMC6, a known pair that the test missed.

**Limitations.** Each family could be an artifact of long-branch attraction among fast-evolving sequences. The hinge covariation test for pairing missed the known SMC5–SMC6 pair and sometimes scored nonpartners at least as highly as SMC7–SMC8.

- **Data:** UniProt; Pfam; PDB
- **Inputs:** For the main trees, an alignment of the ATPase heads and hinges (325 columns) of 238 proteins, including 31 SMC7 (seven major groups), 35 SMC8 (six major groups), SMC1–6, nine Rad50, and 76 prokaryotic Smc sequences. For covariation, hinges from one species in each of 37 eukaryote genera, 7,386 prokaryotic hinges (UniProt, PF06470), and 47, 76, or 102 contacts (within 4, 5, or 6 Å) across a bacterial hinge dimer (PDB 1GXL).
- **Method:** Each constrained tree was the best of six searches in IQ-TREE 3.1.4 (LG+F+G4) and was also rescored under a mixture model (LG+C60+F+G4). Trees were compared by approximately unbiased tests (100,000 replicates), and 25 duplicates of known SMCs served as controls. Recurrence of intron positions across major groups was compared within and between families. For covariation, a custom program (two implementations) was trained on prokaryotic hinges, which form homodimers, and then scored the contacting residues of same-species and shuffled pairings. Thresholds were specified in advance for tree rejection, intron recurrence, and three family-level hinge tests. The covariation test, one of at least five hinge analyses, used a threshold set before its run.
- **Outputs:** For each constrained tree and substitution model, the loss in log-likelihood and the *P*-value. For each pairing of SMC families, the fit of same-species hinges in SD above shuffled pairings.

### E3. Predicted proteomes and genome assemblies also reveal a kleisin-like protein that often accompanies SMC7 and SMC8, but structural models do not yet support a complex of the three.

Because an SMC ring needs a kleisin, green algae and plants were screened for genes that co-occur with SMC7 and SMC8. One such gene encodes a protein whose C-terminal winged-helix domain resembles those of some kleisins, including the condensin subunit CAP-H (Fig. 4a). Across eukaryotes, this protein was detected in 28 of 44 proteomes with SMC7 or SMC8 but in only 1 of the other 226 (*Ginkgo*, which has a fragmented SMC7; Fig. 4b). A separate search also found the kleisin-like gene in *Isochrysis*, another of the 226, whose DNA has both SMC families. The protein could be a divergent copy of CAP-H, like one in *Tetrahymena* [9], but three observations favor a distinct family. The protein lacks the Pfam match that identifies CAP-H, coexists with ordinary CAP-H in 18 of 20 proteomes, and spans 11 major eukaryotic groups. To close the proposed ring, the protein would have to bind SMC8 with one terminus and SMC7 with the other. In structural models, it did so only inconsistently: one terminus sometimes contacted SMC8, but the other preferred SMC4 to SMC7 (Fig. 4c). The inclusion of SMC7 in this ring therefore rests on co-occurrence and hinge covariation.

![A kleisin-like protein’s predicted C terminus is superposed on the solved CAP-H winged helix, with a TM-score of 0.59. Bars show the kleisin-like protein in 28 of 44 proteomes with SMC7 or SMC8 and in 1 of the other 226, and bars under a drawing of the proposed ring show its C terminus on SMC7, as the ring needs, in 20 modeled cases but on SMC4 in 56.](figures/ev-kleisin-chart.svg)

**Fig. 4.** A protein resembling kleisins, which close SMC rings, often accompanies SMC7 and SMC8, but structural models do not yet support a complex. (a) One example of its predicted C terminus (orange, AlphaFold DB A0A9D4UA15, residues 812–905, mean pLDDT 76) is superposed on the yeast CAP-H winged helix (gray, PDB 7Q2X, residues 643–747), with unaligned parts pale. Over 75 aligned residues, the TM-score is 0.59 by the model’s length and 0.62 by the reference’s. A non-kleisin winged helix scores 0.52, so the likeness is not specific to kleisins. (b) The protein was detected in 64% of predicted proteomes with SMC7 or SMC8 and 0.4% of those with neither (control). (c) The proposed ring requires its N terminus to bind SMC8 and its C terminus to bind SMC7. The N terminus contacted SMC8 in 43% of models, compared with 5% for scrambled termini. However, the C terminus preferred the condensin subunit SMC4 to SMC7 in models containing both (bars, 56 cases vs. 20).

**Limitations.** Co-occurrence and resemblance to kleisins do not show that the proteins interact. Tests of the kleisin-like protein did not support SMC7–SMC8 pairing, and every structural model is compatible with SMC8 pairing with SMC4 instead.

- **Data:** EukProt v3 (D1); Genome assemblies; UniProt
- **Inputs:** For the screen, 15,626 gene families of *Klebsormidium nitens*, with 7 genera of green algae and plants that carry the two SMCs and 18 that do not. For the protein’s distribution, 270 predicted proteomes from EukProt v3, a wider collection of 34.2 million proteins, and genome assemblies of 27 carriers and 29 noncarriers. Examples of the protein are Cre01.g031951 (*C. reinhardtii*), A0A9D4UA15 (*Adiantum*), CEM05197.1 (*Vitrella*), A0A8K1CAN1 (*Pythium oligandrum*), and A0AA88GNU5 (*Naegleria lovaniensis*).
- **Method:** The co-occurrence screen was exploratory. A sequence profile of each terminus was built over four search rounds (cutoff of 30 bits, with reversed seeds as controls), and a match to either profile counted as detection. Major groups were counted in the wider collection, and CAP-H was recognized by a Pfam Cnd2 match of at least 25 bits. In the independent test, which was not blinded, UniProt proteomes from outside green algae and plants were searched with profiles that excluded the target’s major group. Structures were predicted with ESMFold2, without alignments, and scrambled termini and known kleisins served as controls. The eight pairing criteria were specified in advance.
- **Outputs:** For each proteome or genome, detection of each terminus and of the known kleisins. For each structural model, the site of each terminus on the SMC heads.

### E4. Bulk RNA-seq data from one conifer, Japanese cedar, show that *SMC7*, *SMC8*, and the kleisin-like gene are all more highly expressed in meiotic than in dividing tissue.

Japanese cedar (*Cryptomeria japonica*) has all three candidate genes for the proposed complex. Their expression was compared in public RNA-seq runs that were classified by marker genes as meiotic or dividing (nonmeiotic) tissue. In meiotic tissue, RNA levels were 14-fold higher for *SMC7*, 5.6-fold higher for *SMC8*, and 17-fold higher for the kleisin-like gene (Fig. 5). By comparison, the known meiotic kleisin gene *REC8* rose 14-fold, whereas condensin I genes rose at most 3.1-fold. Across 42 runs from male cones, the candidates also tracked the meiotic marker *HOP1* (Spearman correlations of 0.91–0.95). Condensin I genes tracked it less closely (0.50–0.83), although one reached 0.94 within a single study. In some other species, individual candidates were likewise more highly expressed in meiotic than in dividing tissue. The difference was 79-fold for *SMC8* in pine and 107-fold for *SMC7* in the sporophylls of the kelp *Undaria* (the blades in which meiosis takes place). The joint rise of all three genes in cedar hints at a meiotic role in this conifer, although the function of the proteins has not been tested.

![Five bars, based on 18 meiotic and 82 dividing RNA-seq runs, show that SMC7 (14-fold), SMC8 (5.6-fold), and kleisin-like (17-fold) RNAs each rise further from dividing to meiotic Japanese cedar tissue than the condensin I control (at most 3.1-fold), with the known meiotic gene REC8 at 14-fold.](figures/ev-rna-chart.svg)

**Fig. 5.** In Japanese cedar, three candidate SMC complex genes are more highly expressed in meiotic than in dividing (nonmeiotic) tissue. Bulk RNA-seq runs were classified by marker genes (left). Bars (right) show that RNA levels in meiotic tissue were 14-fold higher for *SMC7*, 5.6-fold higher for *SMC8*, and 17-fold higher for the kleisin-like gene. By comparison, the known meiotic kleisin gene *REC8* rose 14-fold, whereas the control genes, which encode the known SMC complex condensin I, rose at most 3.1-fold. For each candidate, 5–7% of random genes with equally low expression rose as much.

**Limitations.** The genes could simply mark fertile tissue, because bulk RNA-seq cannot resolve meiocytes. *SMC7* and *SMC8* were expressed discordantly in a fern and two algae, arguing against their pairing in a complex.

- **Data:** RNA-seq runs (SRA); RefSeq genomes (D2)
- **Inputs:** 2,938 RNA-seq runs from 24 taxa, among them Japanese cedar (DRP006666 and others) and *Undaria pinnatifida* (SRP362772). The cedar genome (GCF_030272615.1) and its SMC7 (XP_057866980), SMC8 (XP_057851866), and kleisin-like (XP_057858609) proteins. For co-expression, separate data from a fern, the brown alga *Ectocarpus*, and 142 *Chlamydomonas* samples.
- **Method:** For the 24 taxa, protein sequences were derived from Logan contigs, and RNA levels were estimated from exact 11-amino-acid matches in raw reads, relative to *RPB2* plus *PRP8*. Runs were classified by marker genes (*HOP1*, *DMC1*, and condensin) or, for pine, *Undaria*, and the comparison across genera, by submitters’ labels. Random genes of matched expression served as controls, and Spearman and Pearson correlations measured co-expression. The comparison across genera (up to five candidate subunit genes each) and the expected time course (a threefold decline across dated male cones) were specified in advance. The interpretation of individual induced genes was exploratory.
- **Outputs:** For each gene and taxon, the fold change from dividing to meiotic tissue. For each pair of genes, the correlation of RNA levels.

## Validation

_None._

## Follow-ups

*If some algae, protists, ferns, and conifers have an additional SMC ring, SMC7–SMC8…*

### Q1. Does SMC7–SMC8 work alongside cohesin to fold meiotic chromosomes and set crossover number?

Chromosome folding during meiosis helps decide how thoroughly crossovers reshuffle parental genes. In *Caenorhabditis elegans*, cohesins help arrange meiotic chromosomes as loops along an axis [10], whereas a condensin limits axis length and controls crossover number [11]. SMC7–SMC8 might likewise adjust axis length, since its genes are upregulated in meiotic tissue of Japanese cedar and since a co-occurring protein partly resembles some kleisin subunits, including condensin’s. An answer could reveal a regulator of recombination that animals, fungi, and flowering plants appear to lack.

## Data sources

### D1. EukProt v3

Predicted proteins of 270 eukaryote gene sets; sets containing SMC7 or SMC8 listed (EP00390, EP00198, EP00202, EP00203, EP00210, EP00741, EP00775, EP00798, EP00799, EP00851, EP00852, EP00853, EP00874, EP00875, EP00876, EP00880, EP00881, EP00883, EP00884, EP00886, EP00887, EP00888, EP00891, EP00892, EP00895, EP00896, EP00899, EP00955, EP00659, EP00686, EP01080, EP00249, EP00314, EP00323, EP00900, EP00504, EP00609, EP00641, EP00642, EP00654, EP00655, EP00813, EP00904, EP01041)

### D2. RefSeq genomes

Gene models of 820 animal, 129 fungal, 132 flowering-plant genomes; *Chlamydomonas* and *Cryptomeria* assemblies

- [GCF_000002595.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002595.2/)
- [GCF_030272615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030272615.1/)

### D3. Cedar and kelp RNA

RNA reads of *Cryptomeria japonica* trees and *Undaria pinnatifida* sporophylls and meristems

- [DRP006666](https://www.ncbi.nlm.nih.gov/sra/?term=DRP006666)
- [SRP362772](https://www.ncbi.nlm.nih.gov/sra/?term=SRP362772)

### D4. SMC hinge structure

Crystal structure of a bacterial SMC hinge dimer, source of interface contacts

- [1GXL](https://www.rcsb.org/structure/1GXL)

### D5. Member proteins

SMC7, SMC8, and kleisin-like proteins of *Chlamydomonas*, *Cryptomeria*, *Adiantum*, *Vitrella*, *Pythium*, and others

- [A0A2K3DLE8](https://www.uniprot.org/uniprotkb/A0A2K3DLE8)
- [XP_057866980](https://www.ncbi.nlm.nih.gov/protein/XP_057866980)
- [XP_057851866](https://www.ncbi.nlm.nih.gov/protein/XP_057851866)
- [XP_057858609](https://www.ncbi.nlm.nih.gov/protein/XP_057858609)
- [A0A9D4UA15](https://www.uniprot.org/uniprotkb/A0A9D4UA15)
- [CEM05197.1](https://www.ncbi.nlm.nih.gov/protein/CEM05197.1)
- [A0A8K1CAN1](https://www.uniprot.org/uniprotkb/A0A8K1CAN1)
- [A0AA88GNU5](https://www.uniprot.org/uniprotkb/A0AA88GNU5)
- [A0A9Q0L7L4](https://www.uniprot.org/uniprotkb/A0A9Q0L7L4)

### D6. Structures shown

Experimental structures and predicted models drawn in the figures

- [7Q2X](https://www.rcsb.org/structure/7Q2X)

## References

1. Yoshinaga & Inagaki 2021, Genome Biology and Evolution. “Ubiquity and Origins of Structural Maintenance of Chromosomes (SMC) Proteins in Eukaryotes.” Surveyed the ubiquity and evolution of SMC proteins across eukaryotes, which possess six SMC subfamilies forming cohesin, condensin, and the SMC5/6 complex. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8665677/)
2. Cobbe & Heck 2004, Molecular Biology and Evolution. “The Evolution of SMC Proteins: Phylogenetic Analysis and Structural Implications.” Maximum-likelihood phylogenies traced six eukaryotic SMC subfamilies to ancient duplications, with condensins evolving faster than cohesins and SMC5 and SMC6 both evolving rapidly. [Link](https://doi.org/10.1093/molbev/msh023)
3. Wells et al. 2017, Current Biology. “Evolution of condensin and cohesin complexes driven by replacement of Kite by Hawk proteins.” Homology network analysis of HEAT proteins showed that cohesin and condensin share Hawk regulators, whereas Smc5–6 alone among eukaryotic Smc–kleisin complexes retained Kites. [Link](https://doi.org/10.1016/j.cub.2016.11.050)
4. van Hooff et al. 2025, Cell Reports. “Repeated duplications and losses shaped SMC complex evolution from archaeal ancestors to modern eukaryotes.” Reconstructed eukaryotic SMC complex evolution, finding that the last eukaryotic common ancestor had cohesin, condensin I, condensin II, and SMC5/6, with condensin II lost repeatedly. [Link](https://doi.org/10.1016/j.celrep.2025.115855)
5. Gligoris & Löwe 2016, Trends in Cell Biology. “Structural Insights into Ring Formation of Cohesin and Related Smc Complexes.” This review described Smc dimers joined at the hinge and bridged at their ATPase heads by a kleisin into a ring, with α-, β-, γ-, and likely δ-kleisin classes. [Link](https://doi.org/10.1016/j.tcb.2016.04.002)
6. Schurko et al. 2009, BMC Evolutionary Biology. “Meiosis genes in *Daphnia pulex* and the role of parthenogenesis in genome evolution.” Genome inventory of meiotic genes in *Daphnia pulex* found two copies each of *SMC1*, *SMC3*, and *SMC6*, the *SMC1* duplication arising independently of the vertebrate one. [Link](https://doi.org/10.1186/1471-2148-9-78)
7. Lau et al. 2023, The Plant Cell. “A phase-separated CO2-fixing pyrenoid proteome determined by TurboID in *Chlamydomonas reinhardtii*.” TurboID proximity labeling of the *Chlamydomonas* pyrenoid identified SMC7 (Cre17.g720450), a coiled-coil protein lacking ATP-binding and hinge domains that formed puncta around the pyrenoid matrix. [Link](https://doi.org/10.1093/plcell/koad131)
8. Marmier et al. 2019, PLoS Computational Biology. “Phylogenetic correlations can suffice to infer protein partners from sequences.” Using synthetic sequences evolved only along trees, DCA accurately paired partners from shared ancestry alone, though physical interactions uniquely produced outlier DCA coupling scores. [Link](https://doi.org/10.1371/journal.pcbi.1007179)
9. Howard-Till et al. 2019, Molecular Biology of the Cell. “A specialized condensin complex participates in somatic nuclear maturation in *Tetrahymena thermophila*.” In *Tetrahymena thermophila*, condensin D combined core Smc2 and Smc4 with a unique kleisin Cph5 and Cpd2, and was required for somatic nuclear maturation. [Link](https://doi.org/10.1091/mbc.e18-08-0487)
10. Woglar et al. 2020, PLoS Biology. “Quantitative cytogenetics reveals molecular stoichiometry and longitudinal organization of meiotic chromosome axes and loops.” In *Caenorhabditis elegans*, two functionally distinct cohesin complexes helped organize the meiotic chromosome axis, from which DNA loops extended. [Link](https://doi.org/10.1371/journal.pbio.3000817)
11. Mets and Meyer 2009, Cell. “Condensins Regulate Meiotic DNA Break Distribution, thus Crossover Frequency, by Controlling Chromosome Structure.” In *Caenorhabditis elegans*, a condensin controlled crossover number and distribution, and disrupting any of its subunits lengthened meiotic chromosome axes and changed where DNA breaks formed. [Link](https://doi.org/10.1016/j.cell.2009.07.035)

## Related conjectures

- [156. The small noncoding RNA Arisong may form a ribonucleoprotein with a ubiquitin-conjugating enzyme homolog](../../07-cellular-complexity/156-candidate-partner-of-arisong-rna/conjecture.md)
- [315. Some bacteria may encode a homolog of p52, the TFIIH subunit that anchors XPB in eukaryotes](../../07-cellular-complexity/315-a-candidate-bacterial-p52/conjecture.md)
- [53. In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences](../../02-gene-editors/053-meiotic-crossovers-in-brown-algae/conjecture.md)
- [229. Spadefoots and mustache toads may have lost *BRCA1*, a DNA repair gene essential in mice](../../08-animals-and-humans/229-frogs-that-may-lack-brca1/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some algae, protists, ferns, and conifers may have two additional SMC families that form a complex (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/103

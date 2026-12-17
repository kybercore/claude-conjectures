---
id: 139
title: "Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Horizontal transfer", "Gene evolution", "Enzymes and metabolism", "Soil", "Horizontal gene transfer", "Gene gain and loss", "Enzymes", "Eukaryote origins", "Glycobiology", "Microbial genomics", "Notch O-glycosylation", "horizontal gene transfer", "GT8 glycosyltransferase", "Soil acidobacterium (family UBA5704) and relatives", "Microbes", "Proteins", "Evolution", "Metabolism", "Genomes", "Protein databases", "Structures", "DNA reads"]
related: [279, 36, 32, 275]
version: 3
released_at: "2026-12-17T16:20:21Z"
source: "https://conjectures.claude.com/genome-gazing/139"
---

# 139. Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria

## Teaser

A sugar chain on Notch has been described only in animals, yet some bacteria carry candidate genes for all three enzymes that build it.

## Significance if true

Notch receptors carry a short sugar chain on their epidermal growth factor-like (EGF) repeats. This chain tunes Notch signaling and is built by an enzymatic pathway described only in animals, although some of their single-celled relatives encode homologs of its three enzymes. If the conjecture is correct, a soil acidobacterium and some of its relatives would also carry this pathway. They encode candidates for all three enzymes, the clearest being the final one, XXYLT1, and could use them to build the same chain on bacterial EGF repeats. This form of protein glycosylation would then span two domains of life.

## Summary

One of the sugar chains on Notch begins with a glucose, which the enzyme POGLUT1 attaches to EGF repeats at a consensus sequence, the O-glucosylation motif [1][2]. GXYLT then adds a xylose [1][3], and XXYLT1 completes the chain with a second xylose [4][5] (Fig. 1a). The genome assembly of a soil acidobacterium, DASYKS01 sp040005235, now reveals part of a gene whose predicted product is 52–54% identical to three vertebrate XXYLT1 proteins (Fig. 1b). Although this gene resembles animal genes, its neighbors and codon composition indicate that it lies in bacterial DNA. Moreover, raw sequencing reads place the gene in a cassette with POGLUT1-like, GXYLT-like and EGF-repeat genes, and some related bacteria carry similar cassettes. The EGF repeats encoded by such cassettes are candidate substrates, because 31 of 35 contain the O-glucosylation motif, compared with 7 of 72 repeats encoded elsewhere (Fig. 1c). The acidobacterium may therefore encode the whole pathway, building a glucose–xylose–xylose chain on bacterial EGF-repeat proteins, with the strongest sequence support for its XXYLT1 ortholog (Fig. 1a).

![Animal XXYLT1 adds the final xylose of a three-sugar chain on Notch EGF repeats, and a soil acidobacterium with a cassette of similar genes may build the same chain (dashed) on its own EGF repeats, above bars of protein identity and of how often the repeats carry the O-glucosylation motif.](figures/figure.svg)

**Fig. 1.** A soil acidobacterium may encode an ortholog of XXYLT1, the animal enzyme that completes a sugar chain on Notch epidermal growth factor-like (EGF) repeats. (a) In animals, POGLUT1 attaches glucose (circle), and then GXYLT and XXYLT1 each add a xylose (star). Raw DNA reads place the acidobacterium’s partly assembled *XXYLT1*-like gene in a cassette whose products may build the same chain. Pointed boxes are genes. One fused gene encodes a GXYLT-like and POGLUT1-like protein (699 residues), and a second EGF gene (219 residues) lies between the fused gene and the *XXYLT1*-like gene. Solid lines mark observed features, and dashed lines mark proposed ones. Repeat numbers and, in part, gene order are illustrative. (b) The predicted bacterial protein fragment is 54% identical to chicken XXYLT1 and 52% to shrew and shark XXYLT1, compared with 24% (over 145 residues) to the control, the related enzyme mouse GXYLT2. (c) The O-glucosylation motif is the sequence in which POGLUT1 attaches glucose (circle) to serine (S), with x denoting any residue. This motif occurs in 31 of 35 EGF repeats encoded near cassettes in related bacteria, compared with 7 of 72 control repeats encoded elsewhere in Acidobacteriota genomes.

## Outcome

_None._

## Evidence

### E1. Sequence alignments show that a predicted protein fragment from a soil acidobacterium is closer to animal XXYLT1 than to any other known enzyme.

The genome assembly of the soil acidobacterium DASYKS01 sp040005235 contains a gene that is cut short by the end of a contig and encodes a 273-residue protein fragment. This fragment appears to be the C-terminal part of a longer protein, because a metagenome encodes a complete, 339-residue counterpart (98% identical where they overlap). Among proteins of known structure, the fragment’s best sequence match by far was mouse XXYLT1, to which it aligned across almost the entire catalytic domain (E = 5.2 × 10⁻⁹³, compared with 4.3 × 10⁻⁸ for the next match, LARGE1; Fig. 2b). In pairwise alignments, the fragment was 52–54% identical to three vertebrate XXYLT1 proteins (a separate comparison gave 50.7% identity to the mouse and human enzymes). By contrast, mouse GXYLT2, a relative of XXYLT1 in glycosyltransferase family GT8 [6], aligned over only 145 residues and was 24% identical (Fig. 2a). The resemblance to XXYLT1 also held at the active site, where the DxD motif and other presumed catalytic residues were conserved. Likewise, XXYLT1-like proteins from the acidobacterium’s taxonomic family shared 7 of 8 tested active-site residues with mouse XXYLT1. Both the overall sequence and the active site therefore point to the bacterial protein as a candidate XXYLT1 ortholog.

![Two bar charts show that the bacterial fragment is 52 to 54% identical to chicken, shrew and shark XXYLT1, against 24% for the control, mouse GXYLT2, and that it matches mouse XXYLT1 far more strongly than the next match, LARGE1.](figures/ev-homology-chart.svg)

**Fig. 2.** A predicted protein fragment from a soil acidobacterium most closely resembles the animal xylosyltransferase XXYLT1. (a) The 273-residue fragment is 54% identical to chicken XXYLT1 and 52% identical to shrew and shark XXYLT1. The control, the related enzyme mouse GXYLT2, aligns over only 145 residues with 24% identity. (b) Among proteins of known structure, the fragment’s best sequence match is mouse XXYLT1 (E = 5.2 × 10⁻⁹³), followed by LARGE1 (E = 4.3 × 10⁻⁸). The E-value is the number of equally good matches expected by chance, and taller bars indicate smaller E-values and thus stronger matches.

**Limitations.** A best match alone cannot establish orthology, because the GT8 family has many bacterial members. A GT8 tree grouped the bacterial XXYLT1-like proteins with animal XXYLT1, but only one of two branch-support measures upheld this.

- **Data:** GenBank genome assembly; Protein Data Bank; Pfam and NCBIfam
- **Inputs:** The open reading frame at nucleotides 10,872–11,693 (minus strand) of contig JBDTZG010000109.1 in genome GCA_040005235.1, and a 339-residue protein from a metagenomic contig. Protein Data Bank (PDB) sequences, including mouse XXYLT1 (4wlg). XXYLT1 homologs from chicken, shrew, shark, brachiopod, coral, rotifer and jellyfish, together with mouse GXYLT2. The Pfam GT8 model (PF01501) and NCBIfam models.
- **Method:** The translated fragment was searched against PDB sequences with phmmer, and pairwise identities were calculated with BLASTP. The fragment was also scored against NCBIfam and the Pfam GT8 model (gathering cutoff, 24.3 bits). Its conservation was inspected at presumed metal-binding and donor-binding positions (mouse D225, D227, L327, Q330 and H382).
- **Outputs:** E-value, bit score and aligned range for each match, percent identity for each protein pair, and conservation of each inspected residue.

### E2. Genome assemblies indicate that the XXYLT1-like gene lies in bacterial DNA, despite its resemblance to animal genes.

To test for contamination with animal DNA, the XXYLT1-like gene of the soil acidobacterium was compared with its neighbors and was sought in other genomes. The gene is free of introns, and the GC content of its third codon positions (0.87) lies within the range of four neighboring genes (0.73–0.92). Human XXYLT1 has a similar value (0.88), so this measure alone does not exclude a vertebrate source, but in separate counts the gene’s choices among synonymous codons matched its own genome and not human genes. The neighbors are themselves typical bacterial genes, with products that include an IS200-like transposase, an M14 carboxypeptidase and a hydrolase (Fig. 3a). The carboxypeptidase and hydrolase genes also accompany the XXYLT1-like gene in another member of the acidobacterium’s genus, where their order and orientation are conserved (Fig. 3a). A wider search, covering one genome from each prokaryotic species, found ten close homologs of the XXYLT1-like gene (81–95% amino acid identity; Fig. 3b). All ten lie in metagenome-assembled genomes of Acidobacteriota, and two are embedded in long sequences (a 7.66-Mb chromosome and an 8.38-Mb contig). Thus, the codon composition, neighbors and distribution of the gene all argue against contamination.

![Two gene maps show the XXYLT1-like gene with the same bacterial carboxypeptidase and hydrolase genes in the soil acidobacterium and a relative from its genus, and columns show ten close homologs in Acidobacteriota and none in other prokaryotes.](figures/ev-dna-chart.svg)

**Fig. 3.** The neighbors and distribution of a soil acidobacterium’s *XXYLT1*-like gene argue against contamination with animal DNA. (a) The gene lies beside typical bacterial genes (three of the five named are shown, and seven frames were scanned). Bands join genes whose order and orientation are conserved in a relative from the same genus. Only these shared genes are shown for the relative. (b) A search of one genome per prokaryotic species found ten close homologs of the *XXYLT1*-like gene (81–95% amino acid identity) in Acidobacteriota and none in other prokaryotes. All ten lie in metagenome-assembled genomes.

**Limitations.** An assembly error could still have joined the gene to its bacterial neighbors at a stretch of repetitive DNA. Most read pairs at the gene’s truncated end contradict the contig’s last 201 nucleotides.

- **Data:** GenBank genome assembly; Logan metagenome contigs; Plasmid and phage collections
- **Inputs:** Contig JBDTZG010000109.1 and the other contigs of genome GCA_040005235.1. One genome per prokaryotic species, and collections of plasmid and phage sequences. Logan contigs [7] from two metagenomes labeled as root and soil, and raw reads of SRR26386603 (soil) and SRR26386604 (root).
- **Method:** A custom program calculated GC content at each codon position, and neighboring genes were annotated with Pfam [8]. Homologs were sought in the genomes, plasmids and phages, and gene order was compared with that of a relative from the same genus. Direct and inverted repeats were located near the gene, and continuity across them was checked with metagenomic contigs and read pairs.
- **Outputs:** GC content by gene and codon position, domain matches of neighboring genes, protein identity and contig length for each homologous locus, and the aligned span of each metagenomic contig.

### E3. Genomes of related bacteria show that the XXYLT1-like gene usually lies in a cassette with candidate genes for the rest of the animal pathway.

Because XXYLT1 acts on EGF repeats that POGLUT1 and GXYLT have already modified, genes for these two enzymes and for EGF-repeat proteins were sought near the bacterial XXYLT1-like gene. Of 12 loci in related bacteria, all but one encoded a POGLUT1-like domain upstream (directly upstream at six loci; another gene lies in between at five loci), and most also encoded a GXYLT-like domain (nine loci) and EGF-repeat proteins (ten loci; Fig. 4). In several genomes, the three enzyme domains are fused into one predicted protein. By contrast, the assembly of the soil acidobacterium itself, although 100% complete as judged by marker genes, did not yield the POGLUT1-like, GXYLT-like or EGF-repeat genes. Raw DNA reads from two samples nevertheless placed all three just upstream of the XXYLT1-like gene (Fig. 1a), and 30 read pairs joined this gene to the rest of the cassette. Across the acidobacterium’s taxonomic family (UBA5704), the cassette is patchily distributed, with the XXYLT1-like gene found in only 11 of 92 species. Where the cassette does occur, its EGF repeats usually contain the O-glucosylation motif, at which animals attach the sugar chain [1]. This motif was present in 31 of 35 repeats encoded near cassette genes in 12 genomes, compared with only 7 of 72 repeats not encoded near such genes (Fig. 1c). The latter repeats were sought across Acidobacteriota, and all seven with the motif lie in family UBA5704. The 12 genomes do not include that of the soil acidobacterium itself, and two of them lack the XXYLT1-like gene. The cassettes thus encode candidates both for the three enzymes and for their substrates.

![Columns standing on a map of the gene cassette show EGF-repeat, GXYLT-like and POGLUT1-like genes at 10, 9 and 11 of 12 XXYLT1-like loci in related bacteria.](figures/ev-cassette-chart.svg)

**Fig. 4.** In relatives of the soil acidobacterium, the *XXYLT1*-like gene usually lies in a cassette with candidate genes for the rest of the animal pathway that glycosylates epidermal growth factor (EGF) repeats. Bars count how many of 12 *XXYLT1*-like loci (horizontal line) also carry EGF-repeat (10 loci), *GXYLT*-like (9), and *POGLUT1*-like (11) genes. The cassette map below marks the genes encoding the candidate substrate and the three candidate enzymes. Gene sizes and order are illustrative. The *POGLUT1*-like gene lies directly upstream of the *XXYLT1*-like gene at 6 of 12 loci, and another gene lies between them at 5.

**Limitations.** Gene clustering alone does not show that the bacterial EGF repeats are glycosylated, because the cassette could have another function. The POGLUT1-like domains of two myxobacteria, outside the acidobacterium’s family, lack the catalytic aspartate.

- **Data:** GTDB taxonomy (D5); Protein Data Bank; Pfam
- **Inputs:** Twelve related loci, the assembly of the soil acidobacterium, and the 92 genomes that represent the species of family UBA5704. Protein Data Bank (PDB) entries for human POGLUT1 (5l0r), fly Rumi (5f84) and EOGT (9wjk). Pfam [8] models for GT90, GT61, EGF and MFS domains. The published O-glucosylation motif, C1-x-S-x-[PA]-C2 [1].
- **Method:** A custom program predicted genes from GC content at third codon positions. Domains were assigned by Pfam and PDB searches, and EGF repeats were scored for the motif. The assembly of the soil acidobacterium was searched for cassette genes with protein queries, the Pfam GT90 model, TBLASTN and six-frame motif scans. Species were counted with release 232 of the Genome Taxonomy Database [9].
- **Outputs:** Gene content of each locus, best matches for each domain, presence of the motif in each EGF repeat, and the number of species with the gene.

### E4. Gene trees place the bacterial homologs within the XXYLT1 clade but leave their origin unresolved.

To trace the origin of the bacterial XXYLT1-like proteins, a maximum-likelihood tree of 48 sequences was built and rooted on the related enzyme GXYLT. In this tree, all 13 bacterial proteins formed a single group within the XXYLT1 clade (100/100 on two measures of branch support). An ancient bacterial lineage should branch outside the animal sequences, but this group was instead sister to the vertebrate enzymes (support 100/99) and nested among bilaterian sequences (95/89), as expected for a gene acquired from an animal. Database searches likewise suggested a eukaryotic source, because the closest matches from named species were animal proteins, and the nearest protein clusters in the ESM Metagenomic Atlas [10] were entirely eukaryotic. However, the gene does not appear to be a recent acquisition, given that the bacterial proteins have diverged into two subclades that share only about 60% amino acid identity. The position and divergence of the bacterial group are therefore consistent with an old transfer from an animal.

**Limitations.** The gene could instead be ancient in bacteria or come from an unsampled single-celled relative of animals. A topology test did not reject a tree placing the bacterial proteins outside all animals (*P* = 0.106).

- **Data:** XXYLT1 homolog sequences; ESM Metagenomic Atlas
- **Inputs:** An alignment of 48 sequences over the XXYLT1 domain (13 bacterial, 11 vertebrate, 14 named invertebrate, 3 eukaryote-like metagenomic and 7 GXYLT outgroup sequences). An alignment of 35 sequences over the GXYLT domain. Protein clusters from the ESM Metagenomic Atlas [10].
- **Method:** Invertebrate sequences were chosen for taxonomic spread from 120 search matches. Near-duplicate bacterial sequences, partial or redundant metagenomic sequences and three vertebrate sequences were excluded. Maximum-likelihood trees were inferred under the LG+C20+F+G4 model, with nesting within Metazoa as the preset test of transfer from an animal. The approximately unbiased (AU) topology test was used to compare the best XXYLT1 tree with one in which the animal sequences were constrained to form a clade.
- **Outputs:** The topology of each tree, two support values for each branch, and the log-likelihood difference and AU p-value of the constrained tree.

## Validation

_None._

## Follow-ups

*If a soil acidobacterium’s XXYLT1 ortholog completes a Notch-type sugar chain on bacterial EGF repeats…*

### Q1. Does the acidobacterium export nucleotide sugars to its periplasm to glycosylate folded EGF repeats?

To run an animal glycosylation pathway, a bacterium may have to use its periplasm like an endoplasmic reticulum. Mammalian POGLUT1, which starts the chain, distinguishes folded from unfolded EGF repeats [11], so the bacterial enzymes may work in the periplasm, where these disulfide-bonded repeats should fold. Bacteria normally deliver sugars there on lipid carriers, but human XXYLT1 uses the nucleotide sugar UDP-xylose [5]. An answer could reveal a bacterial counterpart of the human transporter that moves UDP-xylose into a different compartment, the Golgi [12].

### Q2. Does the sugar chain stand in for stabilizing amino acids in the bacterial EGF repeats?

A sugar chain that tunes signaling in animals may have a structural role in bacteria. Individual sugars on mammalian Notch1 can act as surrogate amino acids [13] in ligand binding, and the three-sugar chain fills a groove on an animal EGF repeat [14], apparently stabilizing the repeat. Acidobacterial repeats that lack the chain’s attachment motif may instead fill that groove with bulky amino acids. Comparing repeats with and without the motif could show how evolution trades amino acids for sugars.

## Data sources

### D1. Acidobacterial genome

Genome of the soil acidobacterium DASYKS01 sp040005235 containing the 273-codon XXYLT1-like fragment

- [GCA_040005235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_040005235.1/)
- [JBDTZG010000109.1](https://www.ncbi.nlm.nih.gov/nuccore/JBDTZG010000109.1)

### D2. Mouse XXYLT1 structure

Crystal structure of *Mus musculus* XXYLT1, the best match to the bacterial fragment

- [4wlg](https://www.rcsb.org/structure/4WLG)

### D3. Partner enzyme structures

Human POGLUT1, *Drosophila* Rumi and EOGT structures matched by cassette domains

- [5l0r](https://www.rcsb.org/structure/5L0R)
- [5f84](https://www.rcsb.org/structure/5F84)
- [9wjk](https://www.rcsb.org/structure/9WJK)

### D4. Pfam GT8 family

Glycosyltransferase family 8 profile; the bacterial fragment scores below its cutoff

- [PF01501](https://www.ebi.ac.uk/interpro/entry/pfam/PF01501/)

### D5. GTDB taxonomy

Genome taxonomy placing the acidobacterium in family UBA5704, release 232

## References

1. Lee et al. 2013, PLoS Genetics. “Negative Regulation of Notch Signaling by Xylose.” Studied xylosylation of *Drosophila* Notch, using the C1-X-S-X-(P/A)-C2 *O*-glucosylation consensus; *O*-glucose occupied predicted sites, while Shams-added xylose on EGF16–20 inhibited signaling. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3675014/)
2. Li et al. 2017, Nature Communications. “Structural basis of Notch O-glucosylation and O–xylosylation by mammalian protein–O-glucosyltransferase 1 (POGLUT1).” POGLUT1 recognized and glucosylated Notch EGF repeats, and it co-evolved with them in animals. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5543122/)
3. Sethi et al. 2010, Journal of Biological Chemistry. “Identification of Glycosyltransferase 8 Family Members as Xylosyltransferases Acting on O-Glucosylated Notch Epidermal Growth Factor Repeats.” Identified the human GT8 enzymes GXYLT1 and GXYLT2 as xylosyltransferases that add the first xylose to O-glucose, including on a Notch fragment in vitro and in insect cells. [Link](https://doi.org/10.1074/jbc.C109.065409)
4. Yu et al. 2015, Nature Chemical Biology. “Notch-modifying xylosyltransferase structures support an SNi-like retaining mechanism.” Structures of a Notch-modifying xylosyltransferase were determined and interpreted as supporting an SNi-like retaining catalytic mechanism. [Link](https://doi.org/10.1038/nchembio.1927)
5. Sethi et al. 2012, Journal of Biological Chemistry. “Molecular Cloning of a Xylosyltransferase That Transfers the Second Xylose to O-Glucosylated Epidermal Growth Factor Repeats of Notch.” Identified human XXYLT1 as the xylosyltransferase that adds the second xylose to xylose–glucose on Notch EGF repeats, and located it in the endoplasmic reticulum. [Link](https://doi.org/10.1074/jbc.M111.302406)
6. Drula et al. 2021, Nucleic Acids Research. “The carbohydrate-active enzyme database: functions and literature.” Described the curated CAZy database, which classifies carbohydrate-active enzymes into sequence-based families, assigns newly released sequences, and records functional information for each family. [Link](https://doi.org/10.1093/nar/gkab1045)
7. Chikhi et al. 2024, bioRxiv. “Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity.” Assembled the Sequence Read Archive’s 27.3 million datasets into searchable contigs, which greatly expanded known protein, plasmid, and mobile-element diversity, including enzyme homologs. [Link](https://doi.org/10.1101/2024.07.30.605881)
8. Mistry et al. 2020, Nucleic Acids Research. “Pfam: The protein families database in 2021.” Described Pfam 33.1, a resource classifying protein sequences into families and domains, with over 350 new families and a reintroduced Pfam-B supplement. [Link](https://doi.org/10.1093/nar/gkaa913)
9. Parks et al. 2021, Nucleic Acids Research. “GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy.” Described the Genome Taxonomy Database R06-RS202, a rank-normalized genome-based taxonomy of 254,090 bacterial and 4316 archaeal genomes, including alphanumeric placeholder taxon names. [Link](https://doi.org/10.1093/nar/gkab776)
10. Lin et al. 2023, Science. “Evolutionary-scale prediction of atomic-level protein structure with a language model.” Built the ESM Metagenomic Atlas of over 617 million language-model-predicted metagenomic protein structures, 225 million high confidence, many structurally novel. [Link](https://doi.org/10.1126/science.ade2574)
11. Williamson et al. 2021, Journal of Biological Chemistry. “POGLUT2 and POGLUT3 O-glucosylate multiple EGF repeats in fibrillin-1, -2, and LTBP1 and promote secretion of fibrillin-1.” Like their homolog POGLUT1, mammalian POGLUT2 and POGLUT3 distinguished folded from unfolded EGF repeats, suggesting a role in protein folding. [Link](https://doi.org/10.1016/j.jbc.2021.101055)
12. Ashikov et al. 2005, Journal of Biological Chemistry. “The Human Solute Carrier Gene SLC35B4 Encodes a Bifunctional Nucleotide Sugar Transporter with Specificity for UDP-Xylose and UDP-N-Acetylglucosamine.” Human SLC35B4, one of the transporters that move nucleotide sugars from the cytoplasm into the Golgi, carried UDP-xylose when expressed in yeast. [Link](https://doi.org/10.1074/jbc.m504783200)
13. Luca et al. 2015, Science. “Structural basis for Notch1 engagement of Delta-like 4.” In a crystal structure of Notch1 bound to its ligand DLL4, O-fucose and O-glucose acted as surrogate amino acids, making specific and essential contacts with the ligand. [Link](https://doi.org/10.1126/science.1261093)
14. Takeuchi et al. 2017, Journal of Biological Chemistry. “O-Glycosylation modulates the stability of epidermal growth factor-like repeats and thereby regulates Notch trafficking.” O-glucose stabilized a single EGF repeat against unfolding, and a crystal structure showed the full trisaccharide filling a surface groove and making multiple contacts with the protein. [Link](https://doi.org/10.1074/jbc.m117.800102)

## Related conjectures

- [279. The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria](../../07-cellular-complexity/279-origin-of-immunity-related-gtpases/conjecture.md)
- [36. Some bdelloid rotifers may make chorismate through a complete shikimate pathway encoded in their own genomes](../../08-animals-and-humans/036-shikimate-pathway-in-rotifers/conjecture.md)
- [32. The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen](../../07-cellular-complexity/032-a-candidate-substrate-for-ebg/conjecture.md)
- [275. Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis](../../07-cellular-complexity/275-bacterial-sterol-synthesis/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/139

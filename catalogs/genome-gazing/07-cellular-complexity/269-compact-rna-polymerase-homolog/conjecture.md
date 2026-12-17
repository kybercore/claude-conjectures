---
id: 269
title: "A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Gene evolution", "Protein structure", "Gene regulation", "Gene gain and loss", "Protein folds", "Microbial genomics", "Transcription biology", "RNA polymerase", "ECF sigma factor", "metagenome-assembled genomes", "Mostly uncultured bacteria of at least nine phyla", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "Protein databases", "Structures", "RNA reads"]
related: [311, 315, 151, 307]
version: 3
released_at: "2026-12-17T16:21:39Z"
source: "https://conjectures.claude.com/genome-gazing/269"
---

# 269. A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase

## Teaser

A pared-down fusion of the two largest RNA polymerase subunits occurs in about 240 bacterial species and may make short or largely untemplated RNAs.

## Significance if true

Bacteria transcribe their genes with a multisubunit RNA polymerase, whose catalytic core is formed by two large subunits, β and β′. Alongside this ordinary polymerase, some species encode a much smaller version of the core as a single protein. If the conjecture is correct, this protein would be a miniature polymerase that, instead of transcribing genes, makes short RNAs or builds RNA largely without a template. Either role would add to the known uses of the polymerase core beyond transcribing genes, such as RNA silencing.

## Summary

Single-protein relatives of the multisubunit polymerase are known [1], and one of them, the prophage enzyme YonO, transcribes phage genes [2]. Genome searches now reveal that about 240 bacterial species, mostly uncultured, encode a compact, fused homolog of β and β′ in addition to the ordinary subunits (Fig. 1a). This homolog is usually encoded just downstream of a sigma factor from the extracytoplasmic function (ECF) family. In a scan of eight whole phyla, 161 of 167 full-length homologs had an ECF sigma gene within three genes upstream, compared with 0.8% of similar-sized genes (Fig. 1b). Protein alignments show that the homolog itself nearly always retains the catalytic aspartates and is conserved at the positions where the multisubunit polymerase contacts RNA. Unlike YonO, however, the homolog is no more conserved than expected by chance at the positions that contact the DNA template. The homolog may therefore be a miniature RNA polymerase that makes short or largely untemplated RNAs.

![Two large genes encode the ordinary RNA polymerase, which transcribes DNA, while an extra fused gene beside a sigma gene encodes a proposed miniature polymerase, with conserved catalytic aspartates and RNA contacts but poorly conserved template contacts, that may make short or largely untemplated RNAs, above bar charts of sigma pairing and contact conservation.](figures/figure.svg)

**Fig. 1.** A fused homolog of RNA polymerase subunits β and β′ may be a miniature polymerase that makes short or largely untemplated RNAs. (a) About 240 bacterial species encode the homolog (about 1,040 residues) alongside the ordinary polymerase (β and β′ total 2,749 residues in E. coli). Triangles mark positions where the ordinary polymerase contacts RNA or template DNA, and D marks catalytic aspartates. Dashes indicate proposals, as RNA synthesis is untested. (b) An extracytoplasmic function (ECF) sigma factor gene lies within three genes upstream of 161 of 167 homolog genes, compared with 0.8% of similar-sized control genes. (c) Bars give the percentage of random sets of equally buried residues that are less conserved than the contacts (50% is chance). The homolog’s RNA contacts rank above 100% of sets, and its template contacts (19 positions) rank above only 23%, although template use is not excluded. The template contacts of the positive control YonO, a phage polymerase that transcribes phage genes, rank above 99.8%.

## Outcome

_None._

## Evidence

### E1. Genomes of 241 bacterial species encode a fused homolog of RNA polymerase β and β′, nearly always downstream of a distinct type of ECF sigma gene.

In the Genome Taxonomy Database (GTDB), the homolog occurred in at least nine phyla, mostly in metagenome-assembled genomes. The full-length protein has about 1,040 residues, whereas *Escherichia coli* β and β′ together have 2,749 (Fig. 1a). It does not replace the ordinary subunits, which were also encoded in all 53 single-contig genomes examined. Upstream of the homolog, 207 of the 212 species in which this region was assembled had an extracytoplasmic function (ECF) sigma gene, usually as the adjacent gene (Fig. 2a). Conversely, when one of these sigma factors was used as a search query, all 146 matches were encoded beside the homolog, as were most matches to a second query. The sigma genes paired with the homolog also differed in two ways from their closest unpaired relatives. First, a candidate promoter motif (GAAC-N15–17-GTGTC) preceded 21 of 22 paired genes but none of 57 unpaired ones (Fig. 2b). Second, most of the unpaired genes examined (39 of 47) were followed not by the homolog but by a known or inferred gene for an inhibitory anti-sigma factor (Fig. 2b). Together, these results indicate a dedicated ECF group that is rarely found without the homolog, whose gene takes the usual place of the anti-sigma gene.

![Gene maps and bars show an ECF sigma gene upstream of the RNA polymerase homolog in 207 of 212 species, an anti-sigma gene after 39 of 47 unpaired sigma genes, and a candidate promoter motif before 21 of 22 paired but none of 57 unpaired sigma genes.](figures/ev-pairing-chart.svg)

**Fig. 2.** A fused homolog of RNA polymerase β and β′ is nearly always encoded downstream of a distinct type of extracytoplasmic function (ECF) sigma gene. (a) An ECF sigma gene lies upstream in 207 of 212 species with this region assembled. (b) Paired sigma genes precede the homolog, whereas their closest unpaired relatives (control) usually precede a known or inferred anti-sigma gene. A candidate promoter motif (N, any nucleotide) precedes 21 of 22 paired and 0 of 57 unpaired genes, although strict matches were rare in another set of homologs. Genes are not to scale.

**Limitations.** Pairing does not establish polymerase function, because the homolog’s position also fits an anti-sigma-like protein. In another set, 160 of 169 homologs lacked a strict match to the candidate promoter motif (90 had a variant).

- **Data:** GTDB r232 genomes; Prokaryotic genome assemblies
- **Inputs:** 257 homologs from 241 of 199,923 GTDB r232 representative genomes; 12,182 genomes for the scan of eight whole phyla; and 180,630 sigma genes of ECF size from 19,976 prokaryotic genomes.
- **Method:** Homologs and sigma factors were sought with pyhmmer, using profile HMMs or single sigma factors as queries (E-value 1e−10 for the latter). Homolog searches were capped at 250 or 500 matches, and the eight-phylum scan counted only sigma genes on the same strand. Unpaired sigma factors were ranked by similarity to a profile of 206 paired ones. Target genes were sought by motif in 16 lineages (specified in advance) and in 105 genera, with SigL, sigma-W, and sigma-E as positive controls. A motif-free search used SigL, YonO, and T7 as positive controls.
- **Outputs:** Presence of an upstream ECF sigma gene for each homolog; profile score, promoter motif, and downstream neighbor for each sigma gene.

### E2. Protein alignments show that the homolog nearly always retains the catalytic aspartates and is conserved above chance at RNA contacts but not at template contacts.

Homologs from GTDB lacked the flap, lobe 2, and trigger loop but retained the bridge helix and both double-psi β-barrels of the polymerase active site. Nearly all full-length homologs had the three catalytic aspartates, including the metal-binding D462 and D464, both present in 2,054 of 2,072 homologs from a wider set (Fig. 3a). In retaining these residues, the homolog resembles divergent two-barrel polymerases [3] rather than a possibly nonfunctional β′-like protein of *Beggiatoaceae* [4]. The homolog is also under purifying selection in the five phyla tested (dN/dS 0.12–0.23 in 18 genera and 0.53 in one other), which argues against gene decay. The positions that contact RNA or the DNA template in the multisubunit polymerase were then ranked by conservation against random sets of equally buried residues. In the homolog, the RNA contacts ranked above every random set (Figs. 1c, 3b). A polymerase that travels along DNA should also conserve its template contacts, and those of the prophage polymerase YonO ranked above 99.8% of the sets. The homolog’s template contacts, however, ranked above only 23% and were not conserved above chance in any of six alignments (Figs. 1c, 3b). This contrast between RNA and template contacts is more consistent with short or largely untemplated products than with gene transcripts.

![A bar under a small alignment shows both metal-binding aspartates in 2,054 of 2,072 homologs, and columns under drawings of the two contact sites show the homolog's RNA contacts ranking above every random residue set and its template contacts above only 23%, against 50% by chance and 99.8% for the template contacts of the phage polymerase YonO.](figures/ev-conservation-chart.svg)

**Fig. 3.** A compact homolog of RNA polymerase β and β′ nearly always retains the catalytic aspartates (D) and is conserved above chance at RNA contacts but not at template contacts, although template use remains possible. (a) Of 2,072 homologs, 2,054 (99.1%) retain both metal-binding aspartates (*E. coli* numbering). (b) Contacts are positions where the multisubunit polymerase touches RNA or template DNA. The homolog’s RNA and template contacts are more conserved than 100% and 23%, respectively, of random sets of equally buried residues (chance, 50%). Template contacts of the positive control YonO, a polymerase that transcribes phage genes, outrank 99.8% of such sets.

**Limitations.** Conservation does not establish RNA synthesis, because even clades lacking the catalytic aspartates show purifying selection. Fewer than half of homologs keep every active-site residue, and the trigger loop is missing, so activity may be slow.

- **Data:** GTDB r232 genomes; PDB and UniProt references; SRA RNA-seq libraries
- **Inputs:** 192 full-length homologs (900–1,200 residues) from GTDB r232 and, for the aspartate counts, up to 2,072 from public genomes and metagenomes. *E. coli* β and β′ (PDB 6ALH) and YonO (UniProt O31945) served as references. RNA-seq libraries included four from project PRJNA743546.
- **Method:** Aligned homologs were scored for structural elements and 12 active-site residues (β E813, D814, K1065, K1073, R1106, and H1237; β′ R425, N458, D460, D462, D464, and R780; *E. coli* numbering). Each class of contact was compared with random residue sets matched for burial. Substitution rates at contacts were compared with those at equally buried residues within close clades and, without a codon model, across 168 further lineages. Selection was estimated as dN/dS within genera.
- **Outputs:** Active-site residues and structural elements for each homolog; conservation percentile for each class of contact and polymerase family; dN/dS for each genus.

### E3. Structural models of the homolog reproduce the arrangement of catalytic aspartates in *E. coli* RNA polymerase but do not confidently predict sigma binding.

The AlphaFold DB model of one homolog closely matched the β and β′ subunits of *E. coli* (TM-score 0.94), with an aspartate at each of the three catalytic positions. By contrast, the two surfaces through which these subunits bind a sigma factor were less well preserved. One, the β flap, was missing from every homolog whose sequence spans the region. The other, the β′ coiled coil, lacked the sigma-facing residues R275 and E295 in all 191 homologs examined, although it usually retained R278. The prediction program OpenDDE was then used to model three of the paired sigma factors with each possible partner, the homolog or the multisubunit polymerase. In all 45 models with the homolog, the sigma factor docked on the coiled coil, but less confidently than on the multisubunit polymerase (predicted error 8.3–15.7 Å, compared with 3.5–4.8 Å). Together with the altered surfaces, these models suggest that the sigma factor more likely works with the multisubunit polymerase than with the homolog.

**Limitations.** The match to *E. coli* is not independent evidence, because AlphaFold may have based its model on related polymerase subunits. The predicted sigma docking was nonspecific, as 3 of 9 negative controls also docked.

- **Data:** AlphaFold DB model; PDB RNA polymerase structure; GTDB sigma sequences
- **Inputs:** AlphaFold DB model A0A1F6CQV8; *E. coli* RNA polymerase (PDB 6ALH); sigma–homolog pairs, with the multisubunit polymerase and other ECF sigma factors from their genomes; and two natural sigma–homolog fusions.
- **Method:** TM-align was used for the superposition, with the score normalized to the model. OpenDDE 0.17.1 was run with alignments. ESMFold2 (public weights) was run on three pairs without alignments and, in a second test, five times on each fusion. Docking criteria were specified in advance. The negative controls were the other ECF sigma factors and, for OpenDDE, an archaeal coiled coil. Covariation was measured in two alignments of 1,651 sequence pairs.
- **Outputs:** TM-score and matched residues for the superposition; sigma position, predicted error and interface score (ipSAE) for each predicted complex.

### E4. Single-contig genomes of 53 species place the homolog gene on the chromosome, with the sigma gene upstream in 51, but leave open whether the pair is mobile.

Recombinase and conjugation genes, which can mark integrated elements such as the prophage that encodes the polymerase YonO [2], were not found in the DNA around the homolog at any of the 53 loci (Fig. 4a). Database searches likewise did not find the homolog on plasmids or in viruses. In a combined search of GTDB and the viral database IMG/VR [5], for example, none of 255 high-scoring homologs was viral, compared with 428 of 500 matches to YonO (Fig. 4a). Within genera, the pair usually occupied the same position, and synonymous divergence indicated vertical inheritance of the homolog in all 20 genera that could be assessed. Between bacterial families, however, the homolog’s phylogeny indicated horizontal transfer, in at least one case together with the sigma gene. In 11 of 13 genera, gene order was also less conserved around the pair than around other ECF sigma genes (*P* = 0.022), which does not support stable residence in the chromosome. By this measure, the homolog (median 36th percentile of shared genes) ranked below even recombinase, conjugation, and phage genes (46th), although above mobile-element genes as a whole (14th; Fig. 4b). The pair thus shows signs of movement, but no element that carries it was found.

![An enlarged stretch of bacterial chromosome shows the ECF sigma and homolog genes of 53 species with no recombinase or conjugation genes found within 20 kb, bars show that 0 of 255 homologs are viral against 428 of 500 matches to phage YonO, and a second bar chart places gene-order conservation around the homolog at the 36th percentile, below other ECF sigma genes (50th) and recombinase, conjugation and phage genes (46th) but above mobile-element genes as a whole (14th).](figures/ev-residence-chart.svg)

**Fig. 4.** The RNA polymerase β–β′ homolog and extracytoplasmic function (ECF) sigma genes are chromosomal, but their mobility remains unresolved. (a) No recombinase or conjugation genes were found within 20 kb (not to scale), a result compatible with chance. None of 255 homologs was viral, compared with 428 of 500 matches to the phage polymerase YonO. (b) Among genes shared by related genomes, the median percentile of surrounding gene-order conservation is 36 for the homolog, vs. 50 for other ECF sigma genes (sign test, *P* = 0.022), 46 for recombinase, phage, and conjugation genes, and 14 for all mobile-element genes.

**Limitations.** Finding no recombinase or conjugation genes nearby does not exclude mobility, because the scan misses most known mobile elements. Transposase-rich neighborhoods, a possible sign of mobility, were overrepresented around the gene pair in one phylum.

- **Data:** GTDB and NCBI genomes; IMG/VR v4.1 (D4); PLSDB and IMG/PR plasmids
- **Inputs:** 53 single-contig GTDB r232 genomes from 15 genera, with same-genus relatives and six newer genomes (including GCA_977926405.1); 134 genomes for the scoring of mobile regions; 119 loci from 47 genera for the defense scan; IMG/VR v4.1, queried with 17 homologs from 13 phyla; and plasmids from PLSDB and part of IMG/PR. YonO (O31945), *E. coli* K-12 (GCF_000005845.2) and *Bacillus subtilis* 168 (GCF_000009045.1) served as controls.
- **Method:** Sequence within 20 kb of each pair was scanned for defense systems and Pfam mobile-element domains, and domain counts were tested against the genome’s background rate (Poisson-binomial test). The combined IMG/VR and GTDB search was capped at 500 matches and counted homologs scoring at least 300 bits. Synteny scores were based on reciprocal best hits (DIAMOND) within 15 genes, and a sign test compared them across genera. A site was counted as an island if the shortest interval between shared flanking genes (a post hoc choice) contained eight or more extra genes. Inheritance was counted as vertical if synonymous divergence lay between the 5th and 95th percentiles of other shared genes.
- **Outputs:** Observed and expected loci for each class of mobile-element gene; viral or plasmid matches for each query; synteny percentile for each genus; extra genes at each site.

## Validation

_None._

## Follow-ups

*If a miniature polymerase encoded beside a sigma factor makes short or largely untemplated RNAs…*

### Q1. Does the miniature polymerase make primers that start transcription at its partner sigma factor’s promoters?

A polymerase could regulate genes without transcribing them, by supplying the first nucleotides of their transcripts. In *Escherichia coli*, RNAs a few nucleotides long can alter gene expression by priming transcription [6], preferentially at particular start-site sequences [7]. The partner sigma factor rarely occurs without the miniature polymerase yet seems to guide the ordinary polymerase, so the small enzyme might prime the large one. An answer could reveal promoters controlled by a dedicated primer supply instead of an inhibitory anti-sigma factor.

### Q2. Do the miniature polymerase’s own amino acids dictate the sequence of the RNA it makes?

Some bacterial RNAs may have a defined sequence but no gene of their own. The miniature polymerase conserves the usual contacts with RNA but not with template DNA, so something else may choose each base. Proteins can take this role, as when a *Bacillus stearothermophilus* enzyme adds CCA to tRNA ends [8] or when yeast DNA polymerase Rev1 pairs its incoming nucleotide with an arginine [9]. Finding a protein template could show how a transcription enzyme evolves from copying sequences to dictating one.

## Data sources

### D1. Carrier genome assemblies

GTDB r232 and NCBI assemblies of mostly uncultured carriers of the homolog and its sigma

- [GCA_029553475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029553475.1/)
- [GCF_003574315.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003574315.2/)
- [NZ_AP025739.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AP025739.1)
- [GCA_965248435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965248435.1/)
- [GCA_984121245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_984121245.1/)
- [GCA_977926405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977926405.1/)
- [GCA_057547955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057547955.1/)
- [GCA_021371935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021371935.1/)
- [GCA_039679645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_039679645.1/)

### D2. UniProt chain proteins

Homolog and sigma proteins of the modeled uncultured carrier (A0A1F6CQV8) and of cultured *Capsulimonas* and *Dictyobacter* carriers, and the YonO comparator

- [A0A1F6CQV8](https://www.uniprot.org/uniprotkb/A0A1F6CQV8)
- [A0A402D2U4](https://www.uniprot.org/uniprotkb/A0A402D2U4)
- [A0A402D305](https://www.uniprot.org/uniprotkb/A0A402D305)
- [A0ABQ3VIF9](https://www.uniprot.org/uniprotkb/A0ABQ3VIF9)
- [A0ABQ6FUT1](https://www.uniprot.org/uniprotkb/A0ABQ6FUT1)
- [A0A402AHS6](https://www.uniprot.org/uniprotkb/A0A402AHS6)
- [A0A402AHS5](https://www.uniprot.org/uniprotkb/A0A402AHS5)
- [A0ABQ3VHE2](https://www.uniprot.org/uniprotkb/A0ABQ3VHE2)
- [A0ABQ6FXS1](https://www.uniprot.org/uniprotkb/A0ABQ6FXS1)
- [A0A402AHR1](https://www.uniprot.org/uniprotkb/A0A402AHR1)
- [WP_165864517.1](https://www.ncbi.nlm.nih.gov/protein/WP_165864517.1)
- [WP_119323856.1](https://www.ncbi.nlm.nih.gov/protein/WP_119323856.1)
- [O31945](https://www.uniprot.org/uniprotkb/O31945)

### D3. RNA polymerase structure

*Escherichia coli* RNA polymerase structure used to map β and β′ residues

- [6ALH](https://www.rcsb.org/structure/6ALH)

### D4. IMG/VR v4.1

Collection of viral genomes and fragments searched for family members

### D5. Sediment RNA libraries

Public RNA libraries of lagoon sediment microcosms containing reads from both genes of one carrier

- [PRJNA743546](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA743546)

### D6. Control genomes

*Escherichia coli* K-12 and *Bacillus subtilis* 168 references with known mobile elements

- [GCF_000005845.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000005845.2/)
- [GCF_000009045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000009045.1/)

## References

1. Iyer & Aravind 2012, Journal of Structural Biology. “Insights from the architecture of the bacterial transcription apparatus.” Single-polypeptide RNA polymerases of fungal killer plasmids and bacterial proteins typified by *Corynebacterium glutamicum* NCgl1702 were closer to cellular DNA-dependent RNA polymerases. [Link](https://doi.org/10.1016/j.jsb.2011.12.013)
2. Forrest et al. 2017, Nature Communications. “Single-peptide DNA-dependent RNA polymerase homologous to multi-subunit RNA polymerase.” The *Bacillus subtilis* SPβ prophage single-chain RNAP YonO transcribed 37 late phage genes, and chromosomal YonO-like homologs were speculated to transcribe stress-responsive gene sets. [Link](https://doi.org/10.1038/ncomms15774)
3. Ruprich-Robert & Thuriaux 2010, Nucleic Acids Research. “Non-canonical DNA transcription enzymes and the conservation of two-barrel RNA polymerases.” Viral and phage genomes encoded divergent putative two-barrel polymerases sharing eight invariant catalytic residues, with funnel and switch 2 conserved among DNA-dependent RNA polymerases. [Link](https://doi.org/10.1093/nar/gkq201)
4. MacGregor 2015, Frontiers in Microbiology. “Abundant Intergenic TAACTGA Direct Repeats and Putative Alternate RNA Polymerase β′ Subunits in Marine Beggiatoaceae Genomes: Possible Regulatory Roles and Origins.” A second beta prime-like ORF in marine *Beggiatoaceae* retained subunit-interaction domains but lacked most catalytic residues, suggesting a possibly nonfunctional, regulatory RNA polymerase subunit, untested experimentally. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4679880/)
5. Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Provided a searchable collection of over 15 million uncultivated virus genomes and fragments in 8.7 million vOTUs, with taxonomic classification and sequence-similarity search. [Link](https://doi.org/10.1093/nar/gkac1037)
6. Vvedenskaya et al. 2012, Genes & Development. “Growth phase-dependent control of transcription start site selection and gene expression by nanoRNAs.” In *Escherichia coli*, RNAs of two to about four nucleotides primed transcription in a growth phase-dependent manner, altering start-site selection and gene expression. [Link](https://doi.org/10.1101/gad.192732.112)
7. Druzhinin et al. 2015, PLoS Genetics. “A Conserved Pattern of Primer-Dependent Transcription Initiation in Escherichia coli and Vibrio cholerae Revealed by 5′ RNA-seq.” In *Escherichia coli* and *Vibrio cholerae*, primer-dependent initiation was detected in stationary phase, preferentially at promoters carrying TA or GG at positions −1 and +1. [Link](https://doi.org/10.1371/journal.pgen.1005348)
8. Cho et al. 2006, Proceedings of the National Academy of Sciences. “Reengineering CCA-adding enzymes to function as (U,G)- or dCdCdA-adding enzymes or poly(C,A) and poly(U,G) polymerases.” Mutating the protein template of the *Bacillus stearothermophilus* CCA-adding enzyme made it incorporate UTP and GTP instead of CTP and ATP. [Link](https://doi.org/10.1073/pnas.0606961104)
9. Nair et al. 2005, Science. “Rev1 Employs a Novel Mechanism of DNA Synthesis Using a Protein Template.” In a crystal structure of yeast Rev1, the template G was evicted from the DNA helix and the incoming dCTP paired with an arginine instead. [Link](https://doi.org/10.1126/science.1116336)

## Related conjectures

- [311. Contractile injection systems of some bacteria may carry an RNA polymerase as cargo](../../07-cellular-complexity/311-an-rna-polymerase-as-candidate-cargo/conjecture.md)
- [315. Some bacteria may encode a homolog of p52, the TFIIH subunit that anchors XPB in eukaryotes](../../07-cellular-complexity/315-a-candidate-bacterial-p52/conjecture.md)
- [151. Some Patescibacteria may replicate their chromosomes with a family A DNA polymerase instead of DnaE](../../05-genome-rearrangement/151-a-candidate-bacterial-replicase/conjecture.md)
- [307. Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements](../../06-mobile-dna/307-predicted-reppolymerase-fusion/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A protein encoded beside a sigma factor in diverse bacteria may be a miniature RNA polymerase (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/269
